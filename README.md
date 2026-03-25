# Dissertation_BASE

Climate Policy Shocks and Financial Market Fragmentation: A Quantile Network Analysis

## Project Structure

```
.
├── data/               # Data files
│   ├── processed/      # Processed datasets
│   └── raw/            # Raw input data
├── src/                # Python analysis scripts
│   ├── 01_data_pipeline.py
│   ├── 02_network_analysis.py
│   ├── 03_causal_inference.py
│   ├── 04_robustness.py
│   ├── 05_visualize.py
│   ├── 06_composite_figures.py
│   └── 07_nexus_digital_frontier.py
├── qvar_engine/        # Rust QVAR computation engine
├── results/            # Analysis outputs and figures
├── reports/            # Methodology and status reports
├── graphs/             # Generated graphs
└── manuscripts/        # Dissertation documents
```

## Setup

### Python Dependencies
```bash
pip install pandas numpy matplotlib networkx scipy statsmodels

### Rust QVAR Engine
```bash
cd qvar_engine
cargo build --release
```

## Usage

1. Run data pipeline: `python src/01_data_pipeline.py`
2. Network analysis: `python src/02_network_analysis.py`
3. Generate visualizations: `python src/05_visualize.py`
