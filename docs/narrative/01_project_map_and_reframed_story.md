# 01. Project Map and Reframed Story

## What This Project Actually Is

This project is a high-dimensional rolling **Quantile Vector Autoregression** study of how climate-policy stress, energy volatility, macro uncertainty, sovereign foreign exchange markets, and digital assets move together under extreme conditions.

The repository already contains a full empirical workflow:

| Layer | What was built | Main files |
|---|---|---|
| Data engineering | Raw macro ingestion, market downloads, cleaning, alignment, transformations | `src/01_data_pipeline.py`, `data/raw/`, `data/processed/` |
| Estimation engine | Custom Rust rolling QVAR and GFEVD spillover engine | `qvar_engine/src/main.rs` |
| Network inference | Bootstrap, centrality, communities, directional spillovers, regime switching | `src/02_network_analysis.py` |
| Robustness | Exclusion, horizon, quantile, sanity checks | `src/04_robustness.py` |
| Visualization | Static dissertation figures | `src/05_visualize.py`, `results/*.png` |
| Synthesis | Master result documents and project audits | `results/MASTER_RESULTS.md`, `docs/project_audit/`, `docs/project_status/` |

## Reframed Narrative

The original project idea leaned toward a **fragmentation** story: climate policy and geopolitical stress would split markets apart. The actual evidence in the repo points to something different and more interesting:

> Under extreme conditions, the system does not fragment cleanly. It becomes more synchronized.

This is the revised core thesis:

1. Climate-finance spillovers intensify sharply in the tails.
2. The global system exhibits **hyper-connectedness** under both crash and boom extremes.
3. Policy, macro-uncertainty, and energy-related nodes are structurally important in that amplification process.
4. Once the tail-amplification state appears, it tends to persist.

That thesis is strongest as a **descriptive structural connectedness** claim. The repository does not justify a treatment-style claim that climate policy mechanically causes all downstream movements in the system.

## Core Empirical Objects

The project revolves around three central quantities.

### Total Connectedness Index

```math
TCI_{\tau,t} = \frac{\sum_{i \neq j} \theta_{ij,t}(\tau)}{\sum_{i,j} \theta_{ij,t}(\tau)} \times 100
```

Where `theta_ij,t(tau)` is the GFEVD share of forecast error variance in node `i` explained by shocks from node `j` at quantile `tau` in window `t`.

### Tail Amplification Spread

```math
Spread_t = TCI_{0.05,t} - TCI_{0.50,t}
```

This measures how much more connected the system is in stress than in normal conditions.

### Net Directional Spillover

```math
Net_i(\tau) = To_i(\tau) - From_i(\tau)
```

This separates shock exporters from shock absorbers.

These directional rankings should be read as relative network position and dependence within the estimated `GFEVD` system, not as standalone proof of one-way causal mechanisms.

## What To Read Next

- `02_data_model_and_computational_architecture.md`
- `03_main_findings_economic_and_financial_effects.md`
- `05_basis_of_claims_and_identification_limits.md`

## Static Figures To Use

These are the key non-interactive figures worth citing:

- ![Master Summary](../../results/master_summary_figure.png)
- ![TCI Dual Visualization](../../results/midas_qvar_tci_dual_visualization.png)
- ![Green Wedge Panel](../../results/fig3_green_wedge.png)
- ![Markov Regimes](../../results/markov_regime_analysis.png)
