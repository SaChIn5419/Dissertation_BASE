use polars::prelude::*;
use ndarray::prelude::*;
use rayon::prelude::*;
use rayon::ThreadPoolBuilder;
use std::time::Instant;
use std::thread;
use std::fs::File;
use std::io::Write;

/// Global South (EM/FX receiver block) resolved by column name at load time.
/// Membership is by name so reduced panels adapt automatically.
const GLOBAL_SOUTH_NODES: &[&str] = &[
    "BRL", "CLP", "CNY", "COP", "CZK", "HKD", "HUF", "IDR", "ILS", "INR", "KRW",
    "MXN", "MYR", "PEN", "PHP", "PLN", "SAR", "SGD", "THB", "TRY", "TWD", "ZAR",
];

/// Per-window summary metrics exported to the CSV.
#[derive(Clone)]
pub struct WindowMetrics {
    tci: f64,
    eua_to_south: f64,
    eur_to_south: f64,
    lambda: f64,
    ess: f64,
    converged: f64,
}

pub struct MidasQvarEngine {
    pub data_matrix: Array2<f64>,
    pub k_dimensions: usize,
    pub tau: f64,
    pub window_size: usize,
    pub column_names: Vec<String>,
    pub eua_idx: usize,
    pub eur_idx: usize,
    pub global_south: Vec<usize>,
}

impl MidasQvarEngine {
    pub fn new(parquet_path: &str, tau: f64, window_size: usize) -> Self {
        let mut df = LazyFrame::scan_parquet(parquet_path, Default::default())
            .expect("Failed to locate Parquet file")
            .collect()
            .expect("Failed to read Parquet data");

        let mut column_names: Vec<String> = df
            .get_column_names()
            .into_iter()
            .map(|c| c.to_string())
            .collect();

        // Keep only Float64 columns so a date/identifier column never enters
        // the VAR (parquet may carry Date as Utf8/Date32/Date64).
        let keep: Vec<String> = df
            .get_columns()
            .iter()
            .filter(|s| matches!(s.dtype(), DataType::Float64))
            .map(|s| s.name().to_string())
            .collect();
        if keep.len() < column_names.len() {
            println!(
                "NOTE: excluded {} non-Float64 column(s)",
                column_names.len() - keep.len()
            );
            df = df
                .lazy()
                .select(keep.iter().map(|c| col(c.as_str())).collect::<Vec<_>>())
                .collect()
                .expect("Failed to select numeric columns");
            column_names = keep;
        }

        let k_cols = df.width();
        let data_matrix = df
            .to_ndarray::<Float64Type>(IndexOrder::C)
            .expect("Failed to cast to ndarray Matrix");

        let eua_idx = column_names.iter().position(|c| c == "EUA").unwrap_or(0);
        let eur_idx = column_names.iter().position(|c| c == "EUR").unwrap_or(0);
        let global_south: Vec<usize> = GLOBAL_SOUTH_NODES
            .iter()
            .filter_map(|name| column_names.iter().position(|c| c == *name))
            .collect();

        MidasQvarEngine {
            data_matrix,
            k_dimensions: k_cols,
            tau,
            window_size,
            column_names,
            eua_idx,
            eur_idx,
            global_south,
        }
    }

    pub fn set_tau(&mut self, new_tau: f64) {
        self.tau = new_tau;
    }

    fn design_width(&self, lags: usize, intercept: bool) -> usize {
        self.k_dimensions * lags + usize::from(intercept)
    }

    /// Build the design matrix for target times `s` (y rows are data[s]).
    /// Regressors: data[s-1], data[s-2], ..., data[s-lags] concatenated, then an
    /// optional intercept column. Caller must ensure every s >= lags.
    fn build_design(&self, target_times: &[usize], lags: usize, intercept: bool) -> Array2<f64> {
        let n = target_times.len();
        let dw = self.design_width(lags, intercept);
        let mut x = Array2::<f64>::zeros((n, dw));
        for (r, &s) in target_times.iter().enumerate() {
            for lag in 1..=lags {
                let base = (lag - 1) * self.k_dimensions;
                for c in 0..self.k_dimensions {
                    x[[r, base + c]] = self.data_matrix[[s - lag, c]];
                }
            }
            if intercept {
                x[[r, dw - 1]] = 1.0;
            }
        }
        x
    }

    /// Cholesky decomposition A = L L^T (lower-triangular L). A must be SPD.
    fn cholesky_factor(a: &Array2<f64>) -> Array2<f64> {
        let n = a.nrows();
        let mut l = Array2::<f64>::zeros((n, n));
        for i in 0..n {
            for j in 0..=i {
                let mut sum = a[[i, j]];
                for k in 0..j {
                    sum -= l[[i, k]] * l[[j, k]];
                }
                if i == j {
                    l[[i, j]] = sum.sqrt();
                } else {
                    l[[i, j]] = sum / l[[j, j]];
                }
            }
        }
        l
    }

    /// Solve L L^T x = b where L is a lower Cholesky factor.
    fn cholesky_solve(l: &Array2<f64>, b: &Array1<f64>) -> Array1<f64> {
        let n = l.nrows();
        let mut y = Array1::<f64>::zeros(n);
        for i in 0..n {
            let mut s = b[i];
            for k in 0..i {
                s -= l[[i, k]] * y[k];
            }
            y[i] = s / l[[i, i]];
        }
        let mut x = Array1::<f64>::zeros(n);
        for i in (0..n).rev() {
            let mut s = y[i];
            for k in (i + 1)..n {
                s -= l[[k, i]] * x[k];
            }
            x[i] = s / l[[i, i]];
        }
        x
    }

    /// ADMM quantile-regression fit: minimizes sum_i w_i rho_tau(y_i - x_i'beta).
    ///
    /// `l_chol` is the Cholesky factor of (X'X + 1e-8 I), shared across all
    /// equations of a window. `weights` is all-ones for the unweighted case.
    /// Returns (beta, converged) where `converged` means the relative primal
    /// residual met the tolerance within the iteration budget.
    fn optimize_qr_admm(
        x_matrix: &Array2<f64>,
        y_vector: &Array1<f64>,
        weights: &Array1<f64>,
        tau: f64,
        l_chol: &Array2<f64>,
        initial_beta: Option<Array1<f64>>,
    ) -> (Array1<f64>, bool) {
        let (n_obs, k_vars) = x_matrix.dim();
        let y_scale = y_vector.mapv(|v| v * v).mean().unwrap_or(0.0).sqrt().max(1e-10);
        let rho = 1.0 / y_scale;
        let max_iter = 300usize;
        let tol = 1e-2;
        let xt = x_matrix.t();
        let x_t_y = xt.dot(y_vector);

        let mut beta = initial_beta.unwrap_or_else(|| Array1::<f64>::zeros(k_vars));
        let mut r = Array1::<f64>::zeros(n_obs);
        let mut u = Array1::<f64>::zeros(n_obs);

        for _ in 0..max_iter {
            let mut d = r.clone();
            for (d_i, &u_i) in d.iter_mut().zip(u.iter()) {
                *d_i -= u_i / rho;
            }
            let rhs = &x_t_y - &xt.dot(&d);
            beta = Self::cholesky_solve(l_chol, &rhs);

            let xb = x_matrix.dot(&beta);
            let hi = tau / rho;
            let lo = -(1.0 - tau) / rho;
            for i in 0..n_obs {
                let w = weights[i];
                let v = y_vector[i] - xb[i] + u[i] / rho;
                let w_hi = w * hi;
                let w_lo = w * lo;
                r[i] = if v > w_hi {
                    v - w_hi
                } else if v < w_lo {
                    v - w_lo
                } else {
                    0.0
                };
                u[i] += rho * (y_vector[i] - xb[i] - r[i]);
            }
        }

        let xb = x_matrix.dot(&beta);
        let mut prim = 0.0;
        for i in 0..n_obs {
            let e = (y_vector[i] - xb[i] - r[i]).abs();
            if e > prim {
                prim = e;
            }
        }
        let converged = prim / y_scale <= tol;
        (beta, converged)
    }

    /// Cholesky factor of (X'X + ridge*I), shared by all equations in a window.
    fn design_cholesky(x_matrix: &Array2<f64>) -> Array2<f64> {
        let mut xtx = x_matrix.t().dot(x_matrix);
        for i in 0..xtx.nrows() {
            xtx[[i, i]] += 1e-8;
        }
        Self::cholesky_factor(&xtx)
    }

    /// Core generalized FEVD given VMA matrices and a covariance matrix.
    fn gfevd_core(&self, psi_matrices: &[Array2<f64>], sigma: &Array2<f64>) -> Array2<f64> {
        let k = self.k_dimensions;
        let horizon = psi_matrices.len();
        let sigma_diag = sigma.diag().to_owned();

        let mut psi_sigma_matrices = Vec::with_capacity(horizon);
        for h in 0..horizon {
            psi_sigma_matrices.push(psi_matrices[h].dot(sigma));
        }

        let mut theta = Array2::<f64>::zeros((k, k));

        for i in 0..k {
            let mut den_sum = 0.0;
            for h in 0..horizon {
                den_sum += psi_sigma_matrices[h].row(i).dot(&psi_matrices[h].row(i));
            }

            for j in 0..k {
                let mut num_sum = 0.0;
                for h in 0..horizon {
                    num_sum += psi_sigma_matrices[h][[i, j]].powi(2);
                }

                if sigma_diag[j] > 1e-10 && den_sum > 1e-10 {
                    theta[[i, j]] = (1.0 / sigma_diag[j]) * num_sum / den_sum;
                }
            }
        }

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

    pub fn calculate_gfevd(&self, phi_matrix: &Array2<f64>, residuals: &Array2<f64>, horizon: usize) -> Array2<f64> {
        let t_obs = residuals.nrows() as f64;
        let sigma = residuals.t().dot(residuals) / t_obs;
        self.calculate_gfevd_with_sigma(phi_matrix, &sigma, horizon)
    }

    /// VAR(1) fast path: psi_0 = I, psi_h = psi_{h-1} * phi.
    pub fn calculate_gfevd_with_sigma(&self, phi_matrix: &Array2<f64>, sigma: &Array2<f64>, horizon: usize) -> Array2<f64> {
        let k = self.k_dimensions;

        let mut psi_matrices = Vec::with_capacity(horizon);
        let mut current_psi = Array2::<f64>::eye(k);
        psi_matrices.push(current_psi.clone());

        for _ in 1..horizon {
            current_psi = current_psi.dot(phi_matrix);
            psi_matrices.push(current_psi.clone());
        }

        self.gfevd_core(&psi_matrices, sigma)
    }

    /// VAR(L) via companion form: psi_h = top-left K x K block of C^h.
    pub fn calculate_gfevd_lags(
        &self,
        phi_blocks: &[Array2<f64>],
        sigma: &Array2<f64>,
        horizon: usize,
        lags: usize,
    ) -> Array2<f64> {
        let k = self.k_dimensions;
        let km = k * lags;

        let mut comp = Array2::<f64>::zeros((km, km));
        for j in 0..lags {
            for i in 0..k {
                for jj in 0..k {
                    comp[[i, j * k + jj]] = phi_blocks[j][[i, jj]];
                }
            }
        }
        for idx in 0..(lags - 1) * k {
            comp[[k + idx, idx]] = 1.0;
        }

        let mut psi_matrices = Vec::with_capacity(horizon);
        psi_matrices.push(Array2::<f64>::eye(k));
        let mut power = Array2::<f64>::eye(km);
        for _ in 1..horizon {
            power = comp.dot(&power);
            let mut psi = Array2::<f64>::zeros((k, k));
            for i in 0..k {
                for jj in 0..k {
                    psi[[i, jj]] = power[[i, jj]];
                }
            }
            psi_matrices.push(psi);
        }

        self.gfevd_core(&psi_matrices, sigma)
    }

    fn green_wedge(&self, gfevd_network: &Array2<f64>) -> (f64, f64) {
        let mut eua_to_south = 0.0;
        let mut eur_to_south = 0.0;
        for &s_idx in &self.global_south {
            eua_to_south += gfevd_network[[s_idx, self.eua_idx]] - gfevd_network[[self.eua_idx, s_idx]];
            eur_to_south += gfevd_network[[s_idx, self.eur_idx]] - gfevd_network[[self.eur_idx, s_idx]];
        }
        let denom = (self.global_south.len() as f64).max(1.0);
        ((eua_to_south / denom) * 100.0, (eur_to_south / denom) * 100.0)
    }

    pub fn execute_dynamic_network_ext(
        &self,
        step_size: usize,
        horizon: usize,
        lags: usize,
        intercept: bool,
    ) -> (Vec<WindowMetrics>, Vec<Array2<f64>>) {
        let total_days = self.data_matrix.nrows();
        let num_windows = total_days - self.window_size;

        println!(
            ">> Estimating networks (Step: {}) at tau = {} | Horizon = {} | Lags = {} | Intercept = {}...",
            step_size, self.tau, horizon, lags, intercept
        );
        let start_time = Instant::now();

        let results: Vec<(WindowMetrics, Array2<f64>)> = (0..num_windows)
            .into_par_iter()
            .step_by(step_size)
            .map(|t| {
                let k = self.k_dimensions;
                let target_times: Vec<usize> = (t + lags..t + self.window_size).collect();
                let n_obs = target_times.len();

                let x_matrix = self.build_design(&target_times, lags, intercept);
                let l_chol = Self::design_cholesky(&x_matrix);
                let ones_w = Array1::<f64>::ones(n_obs);
                let mut y_matrix = Array2::<f64>::zeros((n_obs, k));
                for (r, &s) in target_times.iter().enumerate() {
                    y_matrix.row_mut(r).assign(&self.data_matrix.row(s));
                }

                let mut phi_blocks = vec![Array2::<f64>::zeros((k, k)); lags];
                let mut residuals_matrix = Array2::<f64>::zeros((n_obs, k));
                let mut converged_count = 0usize;

                for i in 0..k {
                    let y_vector = y_matrix.column(i).to_owned();
                    let (beta, converged) =
                        Self::optimize_qr_admm(&x_matrix, &y_vector, &ones_w, self.tau, &l_chol, None);
                    for lag in 1..=lags {
                        for c in 0..k {
                            phi_blocks[lag - 1][[i, c]] = beta[(lag - 1) * k + c];
                        }
                    }
                    let res = &y_vector - &x_matrix.dot(&beta);
                    residuals_matrix.column_mut(i).assign(&res);
                    if converged {
                        converged_count += 1;
                    }
                }

                let sigma = residuals_matrix.t().dot(&residuals_matrix) / (n_obs as f64);
                let gfevd_network = if lags == 1 {
                    self.calculate_gfevd_with_sigma(&phi_blocks[0], &sigma, horizon)
                } else {
                    self.calculate_gfevd_lags(&phi_blocks, &sigma, horizon, lags)
                };

                let mut off_diagonal_sum = 0.0;
                for i in 0..k {
                    for j in 0..k {
                        if i != j {
                            off_diagonal_sum += gfevd_network[[i, j]];
                        }
                    }
                }
                let tci = (off_diagonal_sum / k as f64) * 100.0;
                let (eua_net_avg, eur_net_avg) = self.green_wedge(&gfevd_network);

                let metrics = WindowMetrics {
                    tci,
                    eua_to_south: eua_net_avg,
                    eur_to_south: eur_net_avg,
                    lambda: 0.0,
                    ess: n_obs as f64,
                    converged: converged_count as f64 / k as f64,
                };

                (metrics, gfevd_network)
            })
            .collect();

        println!(">> Extraction complete in {:?}", start_time.elapsed());

        let (metrics, matrices): (Vec<_>, Vec<_>) = results.into_iter().unzip();
        (metrics, matrices)
    }

    pub fn execute_kernel_network_ext(
        &self,
        step_size: usize,
        horizon: usize,
        bandwidth: usize,
        lags: usize,
        intercept: bool,
        shrinkage: &str,
        fixed_lambda: f64,
    ) -> (Vec<WindowMetrics>, Vec<Array2<f64>>) {
        let total_days = self.data_matrix.nrows();
        let k = self.k_dimensions;

        let target_times: Vec<usize> = (lags..total_days).step_by(step_size).collect();

        println!(
            ">> Estimating kernel networks (Step: {}) at tau = {} | Horizon = {} | Bandwidth = {} | Lags = {} | Intercept = {} | Shrinkage = {}...",
            step_size, self.tau, horizon, bandwidth, lags, intercept, shrinkage
        );
        let start_time = Instant::now();

        let max_dist = (3.0 * (bandwidth as f64)) as usize;
        let h_f = bandwidth as f64;
        let mut weight_cache = vec![0.0; max_dist + 1];
        for d in 0..=max_dist {
            let dist = d as f64;
            weight_cache[d] = (-dist * dist / (2.0 * h_f * h_f)).exp();
        }

        let dw = self.design_width(lags, intercept);
        let mut previous_betas = vec![Array1::<f64>::zeros(dw); k];
        let mut results = Vec::with_capacity(target_times.len());

        for &t in &target_times {
            let mut active_indices = Vec::new();
            let mut weights = Vec::new();
            let mut weights_sum = 0.0;

            let s_start = if t >= 3 * bandwidth { t - 3 * bandwidth } else { lags };
            let s_end = std::cmp::min(total_days - 1, t + 3 * bandwidth);

            for s in s_start..=s_end {
                if s >= lags {
                    let dist = if s > t { s - t } else { t - s };
                    let w = if dist <= max_dist { weight_cache[dist] } else { 0.0 };
                    active_indices.push(s);
                    weights.push(w);
                    weights_sum += w;
                }
            }

            let normalized_weights = if weights_sum > 1e-10 {
                weights.iter().map(|&w| w / weights_sum).collect::<Vec<f64>>()
            } else {
                vec![1.0; weights.len()]
            };

            let n_obs = active_indices.len();
            let weights_array = Array1::from(normalized_weights);
            let ess = 1.0 / weights_array.mapv(|w| w * w).sum();

            let x_matrix = self.build_design(&active_indices, lags, intercept);
            let l_chol = Self::design_cholesky(&x_matrix);
            let mut y_matrix = Array2::<f64>::zeros((n_obs, k));
            for (idx, &s) in active_indices.iter().enumerate() {
                y_matrix.row_mut(idx).assign(&self.data_matrix.row(s));
            }

            let mut phi_blocks = vec![Array2::<f64>::zeros((k, k)); lags];
            let mut residuals_matrix = Array2::<f64>::zeros((n_obs, k));
            let mut converged_count = 0usize;

            let current_betas_and_residuals: Vec<(Array1<f64>, Array1<f64>, bool)> = (0..k)
                .into_par_iter()
                .map(|i| {
                    let y_vector = y_matrix.column(i).to_owned();
                    let initial_beta = previous_betas[i].clone();
                    let (beta, converged) = Self::optimize_qr_admm(
                        &x_matrix,
                        &y_vector,
                        &weights_array,
                        self.tau,
                        &l_chol,
                        Some(initial_beta),
                    );
                    let res = &y_vector - &x_matrix.dot(&beta);
                    (beta, res, converged)
                })
                .collect();

            for i in 0..k {
                let (beta, res, converged) = &current_betas_and_residuals[i];
                for lag in 1..=lags {
                    for c in 0..k {
                        phi_blocks[lag - 1][[i, c]] = beta[(lag - 1) * k + c];
                    }
                }
                residuals_matrix.column_mut(i).assign(res);
                previous_betas[i] = beta.clone();
                if *converged {
                    converged_count += 1;
                }
            }

            let mut sigma = Array2::<f64>::zeros((k, k));
            for r in 0..k {
                for c in 0..k {
                    let mut sum = 0.0;
                    for idx in 0..n_obs {
                        sum += residuals_matrix[[idx, r]] * residuals_matrix[[idx, c]] * weights_array[idx];
                    }
                    sigma[[r, c]] = sum;
                }
            }

            // Ledoit-Wolf Shrinkage for Weighted Data
            let mut d_squared = 0.0;
            for r in 0..k {
                for c in 0..k {
                    if r != c {
                        d_squared += sigma[[r, c]] * sigma[[r, c]];
                    }
                }
            }

            let mut b_squared = 0.0;
            for idx in 0..n_obs {
                let w = weights_array[idx];
                let mut sum_var = 0.0;
                for r in 0..k {
                    for c in 0..k {
                        if r != c {
                            let c_rc = residuals_matrix[[idx, r]] * residuals_matrix[[idx, c]];
                            let diff = c_rc - sigma[[r, c]];
                            sum_var += diff * diff;
                        }
                    }
                }
                b_squared += w * w * sum_var;
            }

            let auto_lambda = if d_squared > 1e-10 {
                (b_squared / d_squared).clamp(0.0, 1.0)
            } else {
                1.0
            };
            let lambda = match shrinkage {
                "none" => 0.0,
                "fixed" => fixed_lambda.clamp(0.0, 1.0),
                _ => auto_lambda,
            };

            let mut sigma_shrunk = Array2::<f64>::zeros((k, k));
            for r in 0..k {
                for c in 0..k {
                    if r == c {
                        sigma_shrunk[[r, c]] = sigma[[r, c]];
                    } else {
                        sigma_shrunk[[r, c]] = (1.0 - lambda) * sigma[[r, c]];
                    }
                }
            }

            let gfevd_network = if lags == 1 {
                self.calculate_gfevd_with_sigma(&phi_blocks[0], &sigma_shrunk, horizon)
            } else {
                self.calculate_gfevd_lags(&phi_blocks, &sigma_shrunk, horizon, lags)
            };

            let mut off_diagonal_sum = 0.0;
            for i in 0..k {
                for j in 0..k {
                    if i != j {
                        off_diagonal_sum += gfevd_network[[i, j]];
                    }
                }
            }
            let tci = (off_diagonal_sum / k as f64) * 100.0;
            let (eua_net_avg, eur_net_avg) = self.green_wedge(&gfevd_network);

            results.push((
                WindowMetrics {
                    tci,
                    eua_to_south: eua_net_avg,
                    eur_to_south: eur_net_avg,
                    lambda,
                    ess,
                    converged: converged_count as f64 / k as f64,
                },
                gfevd_network,
            ));
        }

        println!(">> Extraction complete in {:?}", start_time.elapsed());

        let (metrics, matrices): (Vec<_>, Vec<_>) = results.into_iter().unzip();
        (metrics, matrices)
    }
}

impl MidasQvarEngine {
    pub fn execute_cv(
        &self,
        step_size: usize,
        bandwidths: Vec<usize>,
        lags: usize,
        intercept: bool,
    ) {
        let total_days = self.data_matrix.nrows();
        let val_size = 1000.min(total_days / 3);
        let start_t = total_days - val_size;

        println!(">> Starting Rolling Origin Time Series CV");
        println!(">> Validation period: {} to {} (Step: {})", start_t, total_days - 1, step_size);
        println!(">> Bandwidths to test: {:?}", bandwidths);

        let target_times: Vec<usize> = (start_t..total_days).step_by(step_size).collect();

        for &h in &bandwidths {
            let start_time = Instant::now();
            let mut total_loss = 0.0;

            let losses: Vec<f64> = target_times.par_iter().map(|&t| {
                let h_f = h as f64;
                let mut active_indices = Vec::new();
                let mut weights = Vec::new();
                let mut weights_sum = 0.0;

                let s_start = if t >= 3 * h { t - 3 * h } else { lags };
                let s_end = t - 1;

                if s_end < s_start {
                    return 0.0;
                }

                for s in s_start..=s_end {
                    if s >= lags {
                        let dist = (s as f64) - (t as f64);
                        let w = (-dist * dist / (2.0 * h_f * h_f)).exp();
                        active_indices.push(s);
                        weights.push(w);
                        weights_sum += w;
                    }
                }

                let normalized_weights = if weights_sum > 1e-10 {
                    weights.iter().map(|&w| w / weights_sum).collect::<Vec<f64>>()
                } else {
                    vec![1.0; weights.len()]
                };

                let weights_array = Array1::from(normalized_weights);
                let x_matrix = self.build_design(&active_indices, lags, intercept);
                let l_chol = Self::design_cholesky(&x_matrix);
                let n = active_indices.len();
                let mut y_matrix = Array2::<f64>::zeros((n, self.k_dimensions));
                for (idx, &s) in active_indices.iter().enumerate() {
                    y_matrix.row_mut(idx).assign(&self.data_matrix.row(s));
                }
                let pred_x = self.build_design(&[t], lags, intercept).row(0).to_owned();
                let y_t = self.data_matrix.row(t);
                let mut step_loss = 0.0;

                for i in 0..self.k_dimensions {
                    let y_vector = y_matrix.column(i).to_owned();
                    let (beta, _) = Self::optimize_qr_admm(
                        &x_matrix,
                        &y_vector,
                        &weights_array,
                        self.tau,
                        &l_chol,
                        None,
                    );
                    let pred = pred_x.dot(&beta);
                    let u = y_t[i] - pred;
                    step_loss += if u > 0.0 { self.tau * u } else { (self.tau - 1.0) * u };
                }

                step_loss
            })
            .collect();

            total_loss = losses.iter().sum();
            println!(">> Bandwidth: {:>3} | Total Quantile Loss: {:.4} | Time: {:?}", h, total_loss, start_time.elapsed());
        }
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
    let mut lags = 1;
    let mut intercept = false;
    let mut shrinkage = String::from("auto");
    let mut fixed_lambda = 0.0;
    let mut exclude_indices: Vec<usize> = Vec::new();
    let mut output_prefix = String::from("qvar");
    let mut estimator = String::from("rolling");
    let mut bandwidth = 100;

    let mut input_file = String::from("data/processed/qvar_log_returns.parquet");
    let mut i = 1;
    while i < args.len() {
        match args[i].as_str() {
            "--tau" => { tau = args[i + 1].parse().unwrap(); i += 2; }
            "--horizon" => { horizon = args[i + 1].parse().unwrap(); i += 2; }
            "--step" => { step = args[i + 1].parse().unwrap(); i += 2; }
            "--window" => { window = args[i + 1].parse().unwrap(); i += 2; }
            "--lags" => { lags = args[i + 1].parse().unwrap(); i += 2; }
            "--intercept" => { intercept = true; i += 1; }
            "--shrinkage" => { shrinkage = args[i + 1].clone(); i += 2; }
            "--shrink-lambda" => { fixed_lambda = args[i + 1].parse().unwrap(); i += 2; }
            "--output" => { output_prefix = args[i + 1].clone(); i += 2; }
            "--estimator" => { estimator = args[i + 1].clone(); i += 2; }
            "--bandwidth" => { bandwidth = args[i + 1].parse().unwrap(); i += 2; }
            "--input" => { input_file = args[i + 1].clone(); i += 2; }
            "--exclude" => {
                exclude_indices = args[i + 1]
                    .split(',')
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
    println!("QVAR ENGINE: PERSISTENT CONNECTEDNESS PIPELINE");
    println!(
        "Cores: {} | Estimator: {} | Window/Bandwidth: {}/{} | Horizon: {} | Step: {} | Tau: {} | Lags: {} | Intercept: {} | Shrinkage: {}",
        allocated_threads, estimator, window, bandwidth, horizon, step, tau, lags, intercept, shrinkage
    );
    println!("Input: {}", input_file);
    if !exclude_indices.is_empty() {
        println!("Excluding Indices: {:?}", exclude_indices);
    }
    println!("==================================================");

    let engine = MidasQvarEngine::new(&input_file, tau, window);

    if estimator == "cv" {
        let cv_bandwidths = vec![25, 50, 75, 100, 125, 150, 200];
        engine.execute_cv(step, cv_bandwidths, lags, intercept);
        return;
    }

    // Apply exclusion mask if provided (after engine construction)
    let mut engine = engine;
    if !exclude_indices.is_empty() {
        for &idx in &exclude_indices {
            if idx < engine.k_dimensions {
                engine.data_matrix.column_mut(idx).fill(0.0);
                println!(">> Masked index {} (set to zero)", idx);
            }
        }
    }

    let (metrics, matrices) = if estimator == "kernel" {
        engine.execute_kernel_network_ext(step, horizon, bandwidth, lags, intercept, &shrinkage, fixed_lambda)
    } else {
        engine.execute_dynamic_network_ext(step, horizon, lags, intercept)
    };

    // Export Metrics Results
    let csv_path = format!("{}_results_t{}_h{}.csv", output_prefix, (tau * 100.0) as i32, horizon);
    let mut file = File::create(&csv_path).expect("Failed to create CSV");
    writeln!(file, "Window,TCI,EUA_to_South,EUR_to_South,Lambda,ESS,Converged").unwrap();

    for (idx, m) in metrics.iter().enumerate() {
        writeln!(
            file,
            "{},{:.6},{:.6},{:.6},{:.6},{:.4},{:.4}",
            idx * step,
            m.tci,
            m.eua_to_south,
            m.eur_to_south,
            m.lambda,
            m.ess,
            m.converged
        )
        .unwrap();
    }

    // Export FEVD Tensor as raw binary bytes (f64)
    let bin_path = format!("{}_fevd_tensor_t{}_h{}.bin", output_prefix, (tau * 100.0) as i32, horizon);
    let mut bin_file = File::create(&bin_path).expect("Failed to create BIN file");
    for matrix in matrices {
        for &val in matrix.iter() {
            bin_file.write_all(&val.to_ne_bytes()).unwrap();
        }
    }

    println!("==================================================");
    println!("SUCCESS: Metrics saved to '{}'", csv_path);
    println!("SUCCESS: FEVD Tensor saved to '{}'", bin_path);
    println!("==================================================");
}