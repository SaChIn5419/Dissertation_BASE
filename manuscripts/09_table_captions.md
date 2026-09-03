# Table Captions

Mirrors the manuscript's Tables 1–6 (`manuscripts/DRAFT_paper_corrected.md`) and the corrected machine-readable tables (`results/publication/appendix_tables.csv/.tex`). Legacy captions from the uncorrected pipeline are superseded.

## Table 1. Baseline Connectedness (Extended Panel, H = 20)

Reports the window-mean tail TCI (τ = 0.05), median TCI (τ = 0.50), the tail-amplification spread (t5 − t50), and the 300-replication block-bootstrap sampling distribution (mean, SD, 95% CI, P(spread ≤ 0)). Main statistical basis for the tail-amplification claim. Note: the CI brackets the bootstrap distribution (mean 32.45 pp); the empirical spread is +29.6 pp on the step-200-aligned series and +30.08 pp on the step-5 series.

## Table 2. Quantile Smile (Descriptive TCI and Excess over the Mechanical Null)

For each tested quantile τ (0.05, 0.10, 0.15, 0.25, 0.50, 0.75, 0.85, 0.90, 0.95): step-5 descriptive TCI, column-permutation null TCI where tested, excess in pp, MC p-value, verdict, and the ESS/K identification ratio. Establishes the symmetric U-shaped smile and significant positive excess at every tested quantile.

## Table 3. Tail TCI Regime Model (τ = 0.05)

3-state Markov model on the weekly tail TCI: regime means, occupancies, expected durations, and persistence of the elevated regime (0.996). Shows amplification is a persistent regime (~82% occupancy, 272-week duration) rather than a transient spike.

## Table 4. Climate-Energy Wedge Tests (τ = 0.05)

Per-window net directional wedge from EUA (carbon) and EUR toward the Global-South emerging-FX block: mean wedge, Newey–West HAC t-statistic, p-value, block-bootstrap 95% CI, and verdict, for the full sample and the post-2019 / 2021+ sub-samples. Documents the time-varying, attenuating nature of the channel.

## Table 5. Crypto-Hedging Experiment (Overlap Panel)

TCI with and without BTC/ETH/ADA at τ = 0.05/0.50, the Δ in pp, and crypto's net directional role. Shows crypto is a semi-detached, internally-driven cluster that is not a tail driver.

## Table 6. Horizon Re-validation (Corrected Engine)

TCI at τ = 0.05/0.50 across forecast horizons H ∈ {1, 5, 10, 20, 30}, with convergence and ESS notes (ADMM converged in 99.6% of τ=0.05 and 100% of τ=0.50 windows; window ESS = 249; tail ESS ≈ 19 at τ=0.05). Shows the median is flat for H ≥ 5 while the tail converges by H = 20.

---

## Appendix tables (corrected pipeline)

`results/publication/appendix_tables.csv/.tex` report the headline statistics: tail/median TCI, spread, bootstrap mean/CI/p, null excesses (+3.67/+40.29 pp), monthly TCI, macro source shares (daily vs monthly), and the crypto Δ. These are the machine-readable equivalents of Tables 1–6 and supersede any legacy table artifacts under `tables/`.