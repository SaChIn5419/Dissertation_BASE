use polars::prelude::*;
use ndarray::prelude::*;
use rayon::prelude::*;
use rayon::ThreadPoolBuilder;
use std::time::Instant;
use std::thread;
use std::fs::File;
use std::io::Write;

pub struct MidasQvarEngine {
    pub data_matrix: Array2<f64>,
    pub k_dimensions: usize,
    pub tau: f64,
    pub window_size: usize,
}

impl MidasQvarEngine {
    pub fn new(parquet_path: &str, tau: f64, window_size: usize) -> Self {
        let mut df = LazyFrame::scan_parquet(parquet_path, Default::default())
            .expect("Failed to locate Parquet file")
            .collect()
            .expect("Failed to read Parquet data");
            
        let _ = df.drop_in_place("Date");
        let k_cols = df.width();
        let data_matrix = df.to_ndarray::<Float64Type>(IndexOrder::C)
            .expect("Failed to cast to ndarray Matrix");

        MidasQvarEngine { data_matrix, k_dimensions: k_cols, tau, window_size }
    }

    pub fn set_tau(&mut self, new_tau: f64) {
        self.tau = new_tau;
    }

    pub fn optimize_quantile_equation(&self, x_matrix: &Array2<f64>, y_vector: &Array1<f64>) -> Array1<f64> {
        let (n_obs, k_vars) = x_matrix.dim();
        let mut beta = Array1::<f64>::zeros(k_vars);
        let learning_rate = 0.005; 
        let max_epochs = 2000;
        
        for _ in 0..max_epochs {
            let mut gradient = Array1::<f64>::zeros(k_vars);
            let residuals = y_vector - &x_matrix.dot(&beta);
            
            for i in 0..n_obs {
                let u = residuals[i];
                let x_i = x_matrix.row(i);
                let derivative_factor = if u > 0.0 { -self.tau } else { 1.0 - self.tau };
                
                // Accumulate the gradient without allocating memory
                for (g, &x_element) in gradient.iter_mut().zip(x_i) {
                    *g += x_element * derivative_factor;
                }
            }
            gradient = gradient / (n_obs as f64);
            beta = beta - &(gradient * learning_rate);
        }
        beta
    }

    /// THE GFEVD MATHEMATICS
    pub fn calculate_gfevd(&self, phi_matrix: &Array2<f64>, residuals: &Array2<f64>, horizon: usize) -> Array2<f64> {
        let k = self.k_dimensions;
        let t_obs = residuals.nrows() as f64;
        
        // 1. Covariance Matrix (Σ)
        let sigma = residuals.t().dot(residuals) / t_obs;
        let sigma_diag = sigma.diag().to_owned();

        // 2. VMA Inversion (Ψ_h = Φ^h)
        let mut psi_matrices = Vec::with_capacity(horizon);
        let mut current_psi = Array2::<f64>::eye(k);
        psi_matrices.push(current_psi.clone());
        
        for _ in 1..horizon {
            current_psi = current_psi.dot(phi_matrix);
            psi_matrices.push(current_psi.clone());
        }

        // 3. Pre-calculate Ψ_h * Σ for each h to avoid redundant dot products in the double loop
        let mut psi_sigma_matrices = Vec::with_capacity(horizon);
        for h in 0..horizon {
            psi_sigma_matrices.push(psi_matrices[h].dot(&sigma));
        }

        // 4. Compute Spillovers
        let mut theta = Array2::<f64>::zeros((k, k));
        
        for i in 0..k {
            // Pre-calculate the denominator for row i (sum of variances over horizon)
            let mut den_sum = 0.0;
            for h in 0..horizon {
                // Denominator is (Ψ_h * Σ * Ψ_h')_{i,i} which is row_i(Ψ_h * Σ) . row_i(Ψ_h)
                den_sum += psi_sigma_matrices[h].row(i).dot(&psi_matrices[h].row(i));
            }

            for j in 0..k {
                let mut num_sum = 0.0;
                for h in 0..horizon {
                    // Numerator is (Ψ_h * Σ)_{i,j}^2
                    num_sum += psi_sigma_matrices[h][[i, j]].powi(2);
                }
                
                if sigma_diag[j] > 1e-10 && den_sum > 1e-10 {
                    theta[[i, j]] = (1.0 / sigma_diag[j]) * num_sum / den_sum;
                }
            }
        }

        // 5. Row-Standardization (Rows sum to 1.0)
        let mut normalized_theta = Array2::<f64>::zeros((k, k));
        for i in 0..k {
            let row_sum = theta.row(i).sum();
            if row_sum > 1e-10 {
                for j in 0..k {
                    normalized_theta[[i, j]] = theta[[i, j]] / row_sum;
                }
            }
        }
        normalized_theta
    }

    /// STEP 5: DYNAMIC GREEN WEDGE EXTRACTION (Optimized)
    /// Returns a tuple: (Metrics Vec, Matrices Vec)
    pub fn execute_dynamic_network(&self, step_size: usize) -> (Vec<(f64, f64, f64)>, Vec<Array2<f64>>) {
        let total_days = self.data_matrix.nrows();
        let num_windows = total_days - self.window_size; 

        println!(">> Estimating networks (Step: {}) at tau = {}...", step_size, self.tau);
        let start_time = Instant::now();

        // EUA: 15, EUR: 16
        let eua_idx = 15;
        let eur_idx = 16;
        let global_south = [2, 8, 9, 10, 11, 20, 21, 22, 23, 24, 26, 27, 28, 32, 33, 34, 35, 37, 38, 39, 40, 42];

        // Combine metrics and matrices into a single parallel collection
        let results: Vec<((f64, f64, f64), Array2<f64>)> = (0..num_windows)
            .into_par_iter()
            .step_by(step_size)
            .map(|t| {
                let window_slice = self.data_matrix.slice(s![t..t + self.window_size, ..]);
                let y_matrix = window_slice.slice(s![1.., ..]);
                let x_matrix = window_slice.slice(s![..self.window_size - 1, ..]);

                let mut phi_matrix = Array2::<f64>::zeros((self.k_dimensions, self.k_dimensions));
                let mut residuals_matrix = Array2::<f64>::zeros((self.window_size - 1, self.k_dimensions));

                for i in 0..self.k_dimensions {
                    let y_vector = y_matrix.column(i).to_owned();
                    let beta = self.optimize_quantile_equation(&x_matrix.to_owned(), &y_vector);
                    phi_matrix.row_mut(i).assign(&beta);
                    
                    let res = &y_vector - &x_matrix.dot(&beta);
                    residuals_matrix.column_mut(i).assign(&res);
                }

                // STEP 5: FEVD Horizon H=20 (was 10)
                let gfevd_network = self.calculate_gfevd(&phi_matrix, &residuals_matrix, 20);
                
                // 1. TCI Calculation
                let mut off_diagonal_sum = 0.0;
                for i in 0..self.k_dimensions {
                    for j in 0..self.k_dimensions {
                        if i != j { off_diagonal_sum += gfevd_network[[i, j]]; }
                    }
                }
                let tci = (off_diagonal_sum / self.k_dimensions as f64) * 100.0;

                // 2. Green Wedge Calculation
                let mut eua_to_south = 0.0;
                let mut eur_to_south = 0.0;
                for &s_idx in &global_south {
                    eua_to_south += gfevd_network[[s_idx, eua_idx]] - gfevd_network[[eua_idx, s_idx]];
                    eur_to_south += gfevd_network[[s_idx, eur_idx]] - gfevd_network[[eur_idx, s_idx]];
                }

                let eua_net_avg = (eua_to_south / global_south.len() as f64) * 100.0;
                let eur_net_avg = (eur_to_south / global_south.len() as f64) * 100.0;

                ((tci, eua_net_avg, eur_net_avg), gfevd_network)
            }).collect();

        println!(">> Extraction complete in {:?}", start_time.elapsed());
        
        let (metrics, matrices): (Vec<_>, Vec<_>) = results.into_iter().unzip();
        (metrics, matrices)
    }
}

use std::env;

fn main() {
    let args: Vec<String> = env::args().collect();
    
    // Default values
    let mut tau = 0.05;
    let mut horizon = 20;
    let mut step = 5;
    let mut window = 250;
    let mut exclude_indices: Vec<usize> = Vec::new();
    let mut output_prefix = String::from("qvar");

    // Simple arg parsing
    let mut i = 1;
    while i < args.len() {
        match args[i].as_str() {
            "--tau" => { tau = args[i+1].parse().unwrap(); i += 2; }
            "--horizon" => { horizon = args[i+1].parse().unwrap(); i += 2; }
            "--step" => { step = args[i+1].parse().unwrap(); i += 2; }
            "--window" => { window = args[i+1].parse().unwrap(); i += 2; }
            "--output" => { output_prefix = args[i+1].clone(); i += 2; }
            "--exclude" => {
                exclude_indices = args[i+1].split(',')
                    .filter(|s| !s.is_empty())
                    .map(|s| s.parse().unwrap())
                    .collect();
                i += 2;
            }
            _ => i += 1,
        }
    }

    let total_cores = thread::available_parallelism().unwrap().get();
    let allocated_threads = if total_cores > 2 { total_cores - 2 } else { 1 };
    
    ThreadPoolBuilder::new().num_threads(allocated_threads).build_global().unwrap();

    println!("==================================================");
    println!("MIDAS-QVAR ENGINE: PERSISTENT CONNECTEDNESS PIPELINE");
    println!("Cores: {} | Window: {} | Horizon: {} | Step: {} | Tau: {}", allocated_threads, window, horizon, step, tau);
    if !exclude_indices.is_empty() {
        println!("Excluding Indices: {:?}", exclude_indices);
    }
    println!("==================================================");

    let mut engine = MidasQvarEngine::new("data/processed/qvar_log_returns.parquet", tau, window);
    
    // Apply exclusion mask if provided
    if !exclude_indices.is_empty() {
        // We Zero-out the excluded columns in the data_matrix to "remove" them from the system
        // while maintaining the index integrity for other variables
        for &idx in &exclude_indices {
            if idx < engine.k_dimensions {
                engine.data_matrix.column_mut(idx).fill(0.0);
                println!(">> Masked index {} (set to zero)", idx);
            }
        }
    }

    // execute_dynamic_network needs to be updated to accept horizon
    // (I will modify the function signature in the next step or here)
    let (metrics, _matrices) = engine.execute_dynamic_network_ext(step, horizon);
    
    // Export Results
    let csv_path = format!("{}_results_t{}_h{}.csv", output_prefix, (tau * 100.0) as i32, horizon);
    let mut file = File::create(&csv_path).expect("Failed to create CSV");
    writeln!(file, "Window,TCI,EUA_to_South,EUR_to_South").unwrap();
    
    for i in 0..metrics.len() {
        writeln!(file, "{},{:.6},{:.6},{:.6}", 
            i * step,
            metrics[i].0, 
            metrics[i].1,
            metrics[i].2
        ).unwrap();
    }

    println!("==================================================");
    println!("SUCCESS: Results saved to '{}'", csv_path);
    println!("==================================================");
}

// Add an extended version of execute_dynamic_network that respects the horizon
impl MidasQvarEngine {
    pub fn execute_dynamic_network_ext(&self, step_size: usize, horizon: usize) -> (Vec<(f64, f64, f64)>, Vec<Array2<f64>>) {
        let total_days = self.data_matrix.nrows();
        let num_windows = total_days - self.window_size; 

        println!(">> Estimating networks (Step: {}) at tau = {} | Horizon = {}...", step_size, self.tau, horizon);
        let start_time = Instant::now();

        let eua_idx = 15;
        let eur_idx = 16;
        let global_south = [2, 8, 9, 10, 11, 20, 21, 22, 23, 24, 26, 27, 28, 32, 33, 34, 35, 37, 38, 39, 40, 42];

        let results: Vec<((f64, f64, f64), Array2<f64>)> = (0..num_windows)
            .into_par_iter()
            .step_by(step_size)
            .map(|t| {
                let window_slice = self.data_matrix.slice(s![t..t + self.window_size, ..]);
                let y_matrix = window_slice.slice(s![1.., ..]);
                let x_matrix = window_slice.slice(s![..self.window_size - 1, ..]);

                let mut phi_matrix = Array2::<f64>::zeros((self.k_dimensions, self.k_dimensions));
                let mut residuals_matrix = Array2::<f64>::zeros((self.window_size - 1, self.k_dimensions));

                for i in 0..self.k_dimensions {
                    let y_vector = y_matrix.column(i).to_owned();
                    let beta = self.optimize_quantile_equation(&x_matrix.to_owned(), &y_vector);
                    phi_matrix.row_mut(i).assign(&beta);
                    
                    let res = &y_vector - &x_matrix.dot(&beta);
                    residuals_matrix.column_mut(i).assign(&res);
                }

                let gfevd_network = self.calculate_gfevd(&phi_matrix, &residuals_matrix, horizon);
                
                let mut off_diagonal_sum = 0.0;
                for i in 0..self.k_dimensions {
                    for j in 0..self.k_dimensions {
                        if i != j { off_diagonal_sum += gfevd_network[[i, j]]; }
                    }
                }
                let tci = (off_diagonal_sum / self.k_dimensions as f64) * 100.0;

                let mut eua_to_south = 0.0;
                let mut eur_to_south = 0.0;
                for &s_idx in &global_south {
                    eua_to_south += gfevd_network[[s_idx, eua_idx]] - gfevd_network[[eua_idx, s_idx]];
                    eur_to_south += gfevd_network[[s_idx, eur_idx]] - gfevd_network[[eur_idx, s_idx]];
                }

                let eua_net_avg = (eua_to_south / global_south.len() as f64) * 100.0;
                let eur_net_avg = (eur_to_south / global_south.len() as f64) * 100.0;

                ((tci, eua_net_avg, eur_net_avg), gfevd_network)
            }).collect();

        println!(">> Extraction complete in {:?}", start_time.elapsed());
        
        let (metrics, matrices): (Vec<_>, Vec<_>) = results.into_iter().unzip();
        (metrics, matrices)
    }
}

