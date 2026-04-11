# Data and Methodology

## Data Design

The modeled system combines four broad blocs:

- climate, policy, and energy variables,
- Global North anchor currencies,
- Global South and emerging-market currencies,
- digital assets.

The data engineering pipeline is implemented in `src/01_data_pipeline.py`. Raw market data and macro series are transformed into business-day aligned matrices of log returns and Parkinson volatility. This avoids direct use of non-stationary price levels and reduces the dimensionality burden that would arise from raw OHLC inputs.

## Econometric Transformations

Log returns are defined as:

```math
r_t = \ln(P_t/P_{t-1})
```

Parkinson volatility is defined as:

```math
\sigma^2_{P,t} = \frac{1}{4 \ln 2}\left(\ln\frac{H_t}{L_t}\right)^2
```

The project validates stationarity using Augmented Dickey-Fuller tests before estimation.

## Rolling Quantile VAR

The core model is a rolling Quantile VAR estimated over moving windows. The quantile objective is:

```math
\rho_\tau(u) = u(\tau - \mathbf{1}(u < 0))
```

This is solved iteratively rather than by closed-form OLS. The custom Rust engine in `qvar_engine/src/main.rs` handles the repeated optimization and GFEVD construction.

## Connectedness Metrics

Total connectedness is measured as:

```math
TCI_{\tau,t} = \frac{\sum_{i \neq j} \theta_{ij,t}(\tau)}{\sum_{i,j} \theta_{ij,t}(\tau)} \times 100
```

Directional influence is separated through outgoing, incoming, and net spillovers:

```math
Net_i(\tau) = To_i(\tau) - From_i(\tau)
```

The project then layers:

- bootstrap inference,
- PageRank and strength-based centrality,
- community detection,
- regime-switching analysis,
- robustness across exclusions, horizons, and quantiles.

## Computational Architecture

The scale of the project is one of its methodological distinctions. The rolling quantile engine is implemented in Rust to handle:

- repeated local quantile optimization,
- high-dimensional matrix operations,
- parallel rolling windows,
- efficient memory use.

That architecture makes the dissertation empirically broader than a conventional off-the-shelf econometrics script.
