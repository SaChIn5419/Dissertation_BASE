# 03. Main Findings, Economic Effects, and Financial Effects

## Executive Result

The most defensible finding in the repository is:

> The global climate-finance network becomes dramatically more connected in the tails than in normal states.

That result is not anecdotal. It is supported by the master results, bootstrap inference, and multiple robustness checks.

## Headline Metrics

| Metric | Estimated value | Source |
|---|---:|---|
| Mean `TCI` at `tau = 0.05` | `95.55%` | `results/bootstrap_summary.txt` |
| Mean `TCI` at `tau = 0.50` | `78.47%` | `results/bootstrap_summary.txt` |
| Tail-minus-median delta | `17.08 pp` | `results/bootstrap_summary.txt` |
| Bootstrap p-value | `0.0000` | `results/bootstrap_summary.txt` |
| Mean `TCI` at `tau = 0.95` | `95.79%` | `results/robustness_quantile_report.txt` |

## Financial Meaning

When connectedness rises from roughly `78%` to `95%+`, diversification quality deteriorates. Shocks that would normally stay local begin to propagate through the whole system.

Because those tail values are very high, the safest interpretation is that the estimated system becomes extremely dense and synchronized in extreme states. That is substantively important, but it also means the directional outputs should be read as network statistics in a large normalized `QVAR`/`GFEVD` system rather than as literal mechanical spillover magnitudes.

### Interpretation

- Currency markets stop behaving like isolated national assets.
- Climate and macro-uncertainty variables become deeply entangled with FX and digital assets.
- Tail states reduce the practical value of naive diversification.
- The system behaves less like many markets and more like one stressed network.

## Economic Effects Observed

The repo supports several concrete economic implications.

| Observed pattern | Economic reading |
|---|---|
| Extreme tail connectedness | Stress transmits broadly rather than staying local |
| Strong role of policy nodes | Policy-related uncertainty is systemically important |
| Persistence of the crisis regime | Crisis conditions are not one-day anomalies |
| Limited effect of removing crypto or energy alone | The structure is not driven by a single speculative edge sector |
| Large effect of removing policy variables | Policy and uncertainty channels are central to the network |

## Directional Spillovers

The directional spillover table shows which nodes are net exporters and absorbers of shock in the `tau = 0.05` network.

### Leading net transmitters

| Rank | Node | Net spillover |
|---|---|---:|
| 1 | `EPU` | `19.16` |
| 2 | `AUD` | `15.15` |
| 3 | `PLN` | `13.53` |
| 4 | `NOK` | `12.76` |
| 5 | `HUF` | `11.76` |

### Large net receivers

| Rank | Node | Net spillover |
|---|---|---:|
| 1 | `CCI` | `-39.11` |
| 2 | `ADA` | `-24.15` |
| 3 | `SAR` | `-23.68` |
| 4 | `VIX` | `-22.34` |
| 5 | `MYR` | `-20.32` |

This is evidence that the system is structured, not random. It is safer to describe these ranks as **relative centrality and directional dependence** inside the estimated network than as proof of causal one-way transmission.

## Tail Shape Across Quantiles

The quantile robustness file is especially important because it shows the full tail geometry.

| Quantile | Mean TCI |
|---|---:|
| `0.01` | `97.03` |
| `0.05` | `95.56` |
| `0.10` | `93.04` |
| `0.50` | `78.45` |
| `0.90` | `93.22` |
| `0.95` | `95.79` |
| `0.99` | `97.62` |

The repo therefore supports a **U-shaped connectedness** story, not just a left-tail crash story. That pattern aligns with the broader quantile-connectedness literature, where propagation is often stronger in both tails than around the median.

## Figures To Cite

- ![TCI Dual](../../results/midas_qvar_tci_dual_visualization.png)
- ![Master Figure](../../results/master_summary_figure.png)
- ![Robustness Figure](../../results/fig5_robustness.png)
- ![Hierarchy Figure](../../results/fig2_hierarchy.png)

## Bottom Line

The economic and financial message is that climate-finance stress is best understood as a **systemic network amplification problem**, not as a set of isolated bilateral shocks or a cleanly identified causal chain.
