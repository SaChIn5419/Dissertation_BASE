# 02. Data, Model, and Computational Architecture

## Data Universe

The final modeled system covers four interacting blocs:

| Bloc | Contents | Economic role |
|---|---|---|
| Policy and energy nexus | `EUA`, `Brent`, `NatGas`, `VIX`, `GPR`, `EPU`, `GCPU`, `CCI` | Climate, geopolitical, and macro stress channels |
| Global North anchors | Major advanced-economy FX nodes | Policy-setting and reserve-currency influence |
| Global South receivers | Emerging-market and trade-exposed FX nodes | Transition exposure and external vulnerability |
| Digital frontier | `BTC`, `ETH`, `ADA` | Crypto spillover and decentralised capital channel |

The processed matrices are built from price and macro sources after business-day alignment and transformation.

## Why the Transformations Were Needed

The raw OHLC data cannot be inserted directly into a large VAR-like system because:

- price levels are non-stationary,
- open/high/low/close are highly collinear,
- a high-dimensional unrestricted system becomes unstable quickly.

The project therefore compresses raw prices into economically meaningful 1D series.

### Log Returns

```math
r_t = \ln\left(\frac{P_t}{P_{t-1}}\right)
```

### Parkinson Volatility

```math
\sigma^2_{P,t} = \frac{1}{4 \ln 2}\left(\ln \frac{H_t}{L_t}\right)^2
```

These transformations are implemented in `src/01_data_pipeline.py`.

## Stationarity Validation

The repository validates stationarity with asset-by-asset ADF tests before running the network model.

| Dataset | Result |
|---|---|
| Log returns | 40 out of 40 stationary in the master results summary |
| Parkinson volatility | 36 out of 36 stationary in the master results summary |

That matters because the spillover system depends on stable local dynamics rather than drifting price levels.

## Rolling QVAR Design

At the estimation core, the project fits a rolling quantile autoregressive network rather than a mean-based VAR.

### Quantile loss

```math
\rho_\tau(u) = u\left(\tau - \mathbf{1}(u < 0)\right)
```

The Rust engine solves this by iterative subgradient descent across rolling windows.

### Why quantiles instead of the mean

Mean-based systems are weak at representing crisis states because crisis comovement is a tail phenomenon. QVAR asks:

> How does the network behave when we condition directly on unusually bad or unusually extreme states?

## GFEVD and Network Construction

After fitting each local QVAR, the project constructs the generalized forecast error variance decomposition and then converts that into directional network weights.

```math
\theta_{ij} = \text{share of variance in node } i \text{ attributable to shocks from node } j
```

Those directional weights become the basis for:

- `TCI`,
- transmitter and receiver rankings,
- bloc-to-bloc heatmaps,
- community detection,
- regime-dependent summaries.

## Why the Rust Engine Matters

The computational contribution is non-trivial.

| Challenge | Why it is hard | How the repo solves it |
|---|---|---|
| High dimensionality | 43-node rolling system across hundreds of windows | Custom Rust implementation |
| Quantile optimization | No closed-form OLS shortcut | Subgradient descent |
| Repeated windows | Estimation repeated across rolling slices | Parallel execution with `rayon` |
| Large matrix workload | GFEVD over many windows and horizons | Contiguous arrays and compiled execution |

## Code Snippet

The basic engine loop is visible in `qvar_engine/src/main.rs`:

```rust
let results: Vec<((f64, f64, f64), Array2<f64>)> = (0..num_windows)
    .into_par_iter()
    .step_by(step_size)
    .map(|t| {
        let window_slice = self.data_matrix.slice(s![t..t + self.window_size, ..]);
        let y_matrix = window_slice.slice(s![1.., ..]);
        let x_matrix = window_slice.slice(s![..self.window_size - 1, ..]);
        // fit local quantile equations, build residuals, compute GFEVD
    }).collect();
```

This is one of the places where the project clearly goes beyond a standard classroom econometrics implementation.
