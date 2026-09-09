# Tables — Bloc7 main paper + appendix

Standalone extraction copy. Mechanically identical to Tables 1–5 embedded in
`Manuscript_Bloc7_Full.md`. Display convention throughout: values shown to
two decimals by truncation; calculations use unrounded values.

## Table 1 — Factor construction (K=7)

| Factor | Construction | Role | Frequency | Standardization |
|---|---|---|---|---|
| North FX | Mean of 7 G10 log-returns (EUR, GBP, JPY, AUD, CAD, CHF, SEK), `{C}USD=X` | Candidate source | Daily | z-scored, re-standardized |
| South FX | Mean of 7 EM log-returns (BRL, MXN, ZAR, TRY, KRW, INR, PLN), `{C}USD=X` | Receiver | Daily | z-scored, re-standardized |
| Brent | `BZ=F` log-return | Transmitter | Daily | z-scored |
| EUA | `KE=F` log-return | Transmitter | Daily | z-scored |
| Policy | Mean of EPU, GCPU after Δlog(x+1) | Transmitter (weakest-measured) | Monthly → daily ffill | re-standardized |
| ICLN | Global Clean Energy ETF log-return | Transmitter | Daily | z-scored |
| XLE | Energy SPDR log-return | Transmitter | Daily | z-scored |

Sample: 2010-01-05–2025-10-31, T=4129 common dates. Estimation: W=250, step 5, 776 windows, H=20, lags=1, intercept. All FX are USD per foreign currency; a positive return is foreign appreciation (see §4.1).

## Table 2 — Nine-quantile TCI profile (K=7, W=250, H=20)

| τ | TCI (%) |
|---:|---:|
| 0.05 | 78.16 |
| 0.10 | 71.62 |
| 0.15 | 63.64 |
| 0.25 | 45.89 |
| 0.50 | 28.78 |
| 0.75 | 46.82 |
| 0.85 | 63.19 |
| 0.90 | 70.58 |
| 0.95 | 77.12 |
| Lower-tail − median | 49.37 |
| Upper-tail − median | 48.33 |
| Lower − upper | 1.04 |

Source: `results/quantile_smile_bloc7.csv`. Tail similarity is descriptive; no formal equality test is performed.

## Table 3 — Lower-tail directional wedges (τ=0.05, W=250, H=20)

| Source | Wedge (pp) | 95% CI | p (one-sided H0: ≤0) | Bootstrap |
|---|---:|---|---|---|
| ICLN | +2.30 | [1.86, 2.66] | <0.001 | B=1000, block 50 |
| XLE | +1.94 | [1.50, 2.39] | <0.001 | B=1000, block 50 |
| Brent | +0.80 | [0.42, 1.15] | <0.001 | B=1000, block 50 |
| North | −0.97 | [−1.43, −0.67] | 1.000 | B=1000, block 50 |
| Policy | −1.97 | [−2.47, −1.37] | 1.000 | B=1000, block 50 |
| EUA | −0.28 | [−0.62, 0.10] | 0.922 | B=1000, block 50 |

Source: `results/wedge_bloc7_summary.csv`. Wedge = window mean of θ_{South,A} − θ_{A,South} over 776 windows; CIs are percentile intervals over block-bootstrapped means. p is the share of non-positive resampled means (resolution 1/1001). Order-invariant generalized FEVD; no Cholesky step.

## Table 4 — Robustness and dimensionality

(a) Localization and horizon (tail τ=0.05; median τ=0.50):

| Specification | τ=0.05 | τ=0.50 |
|---|---:|---:|
| Rolling W=250 | 78.16 | 28.78 |
| One-sided kernel h=150 | 78.19 | 30.16 |

| H | 1 | 5 | 10 | 20 | 30 |
|---|---:|---:|---:|---:|---:|
| TCI τ=0.05 | 76.00 | 78.07 | 78.11 | 78.16 | 78.12 |

The horizon grid covers headline tail levels; it does not test the tail–median spread at each horizon.

(b) Dimensionality (lower-tail TCI):

| System | Observed | Column-permuted | Uniform-share benchmark |
|---|---:|---:|---:|
| K=5 | 68.99 | Not computed | 80.00 |
| K=7 | 78.16 | ≈60 | 85.71 |
| K=38 | 92.56 | 88.88 | 97.37 |

Observed-minus-permuted gap: ≈18pp at K=7 vs 3.67pp at K=38.

## Table 5 — Post-2021 directional persistence (τ=0.05, 202 windows from 2021-01-01)

| Source | Full (776) | Post-2021 (202) | Difference (post − full) | Post 95% CI |
|---|---:|---:|---:|---|
| ICLN | +2.30 | +2.47 | +0.17 | [1.87, 3.01] |
| XLE | +1.94 | +1.75 | −0.19 | [1.18, 2.31] |
| Brent | +0.80 | +0.73 | −0.07 | [0.04, 1.53] |
| North | −0.97 | −0.22 | +0.75 | [−0.78, −0.02] |
| Policy | −1.97 | −1.62 | +0.35 | [−1.93, −1.08] |
| EUA | −0.28 | −0.31 | −0.03 | [−0.79, 0.20] |

Post CIs from the same B=1000 block-50 procedure on the subsample wedge series. Displayed estimates and confidence limits are truncated to two decimals; calculations use unrounded values. Differences computed from displayed values. Policy estimates should be interpreted subject to the monthly-to-daily construction described in manuscript §4.5 and §7.4. Read as persistence, not a structural-break test.

---

# Appendix tables

## Table A1 — Underlying 38-variable panel (groups)

| Group | Series | Source |
|---|---|---|
| G10 FX (10) | EUR, GBP, JPY, CHF, AUD, CAD, NZD, SEK, NOK, DKK log-returns | Yahoo `{C}USD=X` |
| EM FX (20) | INR, BRL, ZAR, IDR, MXN, TRY, CNY, SGD, KRW, TWD, MYR, THB, PHP, CLP, COP, PEN, HUF, PLN, CZK, ILS (pegs excluded) | Yahoo `{C}USD=X` |
| Energy | Brent, NatGas log-returns | `BZ=F`, `NG=F` |
| Carbon/vol | EUA log-return, VIX | `KE=F`, `^VIX` |
| Policy (monthly) | CCI, GCPU, EPU, GPR, Δlog(x+1) | Excel vintages |

Built by `src/22_build_extended_panel.py`. Bloc7 uses the 14 FX + Brent + EUA + EPU/GCPU + ICLN + XLE subset listed in Table 1.

## Table A2 — Stationarity

ADF tests on all 38 extended-panel log-returns (`results/adf_test_ext2010_log_returns.csv`): unit root rejected at 5% for 38/38 series (maximum reported p-value < 0.001, N≈4190). Bloc7 factors are cross-sectional means of stationary inputs (FX/equity/commodity log-returns; Δlog policy indices).

## Table A7 — Numerical reproducibility audit

| Object | Code | K/W/H/τ | Headline | Output file |
|---|---|---|---|---|
| Smile 9 taus | `scripts/R/run_bloc7.R` | 7/250/20, 9 taus | 78.16/28.78/77.12 | `results/bloc7_bloc7_t*_h20.csv`, `quantile_smile_bloc7.csv` |
| Wedges | `src/40_wedge_bloc7.R` | 7/250/20, τ=.05 | ICLN +2.30, Policy −1.97 | `results/wedge_bloc7_summary.csv` |
| Spread bootstrap | `src/38_bootstrap_bloc7.R` | B=300, block 250, step 50 | 49.239 [46.22,51.99] | `results/bootstrap_bloc7.csv` |
| Permutation null | `src/39_null_bloc7.R` | K=7, τ=.05 | ≈60 | record |
| One-sided kernel | `scripts/R/run_bloc7_kernel.R` | h=150, τ=.05 | 78.19 | `results/kernel_bloc7_one_*_one.csv` |
| Horizon grid | record | H=1…30 | plateau H≥5 | `results/comprehensive_master_results.md:64` |

Display convention: two decimals by truncation; calculations use unrounded values.

## Deferred (A3–A6)

Additional empirical sensitivity analyses; not computed for the present manuscript: alternative standardization (A3), window-length grid W500/750/1000 (A4), policy-factor aggregation sensitivity (A5), five-factor ICLN-minus-XLE robustness (A6).
