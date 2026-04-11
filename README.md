# Dissertation Workspace

This repository studies climate-policy shocks, energy volatility, sovereign FX spillovers, and digital-asset linkages through a high-dimensional rolling Quantile VAR network.

## Current Structure

```text
.
├── data/
│   ├── raw/                    # Original macro source files
│   └── processed/              # Cleaned return and volatility matrices
├── docs/
│   ├── narrative/              # 7-file dissertation explanation pack
│   ├── project_audit/          # Historical research notes and technical audits
│   └── project_status/         # Status and gap-analysis documents
├── qvar_engine/
│   ├── src/                    # Rust estimation engine
│   └── *.csv / *.bin           # Core network outputs from the engine
├── results/                    # Static figures, reports, robustness outputs
├── src/                        # Python pipeline, analysis, robustness, figures
└── reports/                    # Redirect folder kept for compatibility
```

## Where To Start

- Read `docs/narrative/01_project_map_and_reframed_story.md` for the clean project narrative.
- Read `docs/narrative/03_main_findings_economic_and_financial_effects.md` for the core results.
- Read `docs/narrative/05_basis_of_claims_and_identification_limits.md` for what is and is not defensible.
- Read `results/MASTER_RESULTS.md` for the consolidated empirical output.

## Core Pipeline

1. `src/01_data_pipeline.py`
   Builds the return and volatility datasets and validates stationarity.
2. `qvar_engine/src/main.rs`
   Estimates the rolling quantile network and exports dynamic spillover metrics.
3. `src/02_network_analysis.py`
   Runs bootstrap, centrality, community, and Markov regime analysis.
4. `src/04_robustness.py`
   Runs exclusion, horizon, quantile, and sanity checks.
5. `src/05_visualize.py`
   Produces the static dissertation figures.

## Important Interpretation Note

The strongest results in this repository are about:

- tail amplification of connectedness,
- network structure and transmission roles,
- regime persistence,
- robustness of the spillover system.

The weakest area is causal identification. The archival causal module remains in the repo for transparency, but it should not be treated as the main evidentiary base.

The directional outputs in this repository should be interpreted as structural network statistics, not as literal causal arrows. In particular, very high tail `TCI` values in a broad rolling `QVAR`/`GFEVD` system are best read as evidence of dense extreme-state synchronization and centrality, with sensitivity checks over normalization, lag length, window length, and variable grouping remaining important for interpretation.
