# 06. Literature Contribution, Methodological Novelty, and Special Value

## What This Project Contributes

The repo is not just another standard connectedness paper. Its distinct contribution comes from the combination of scope, computation, and cross-market design.

## Contribution 1: A Large Integrated Climate-Finance Network

Most related studies isolate a narrower block:

- only currencies,
- only commodities,
- only climate policy uncertainty,
- or only crypto.

This project integrates all of the following in one system:

- climate-policy and uncertainty proxies,
- energy variables,
- advanced-economy FX,
- emerging-market FX,
- digital assets.

That gives the work broader systemic relevance than a single-market spillover paper.

## Contribution 2: High-Dimensional Rolling QVAR at Scale

The computational engine is a real contribution.

| Feature | Why it matters |
|---|---|
| Custom Rust backend | Makes the large rolling QVAR feasible |
| Quantile estimation instead of mean estimation | Focuses directly on stress states |
| Rolling window design | Captures time variation rather than a single static estimate |
| GFEVD network extraction | Converts local dynamics into interpretable systemic structure |

## Contribution 3: Two-Tail View of Connectedness

The current repo now contains evidence not only for the left tail but for the right tail as well.

| Quantile | Mean TCI |
|---|---:|
| `0.05` | `95.56` |
| `0.50` | `78.45` |
| `0.95` | `95.79` |

That means the project can speak to **extreme-state symmetry in systemic alignment**, not only downside panic.

This places the repo squarely in the quantile-connectedness literature that finds stronger propagation in the tails than around the center of the distribution. The main novelty here is less the existence of tail amplification by itself than the breadth of the asset universe and the integrated architecture used to estimate it.

## Contribution 4: Regime Thinking Applied to Tail Amplification

The Markov layer adds something more than a descriptive chart. It asks whether tail amplification is:

- temporary noise, or
- a persistent system state.

The answer in the repo is clearly the second.

## Contribution 5: Practical Research Engineering

What is special here is not only the econometrics, but the way the whole pipeline is built:

- raw-data ingestion,
- transformation and validation,
- compiled estimation,
- robustness and archival transparency,
- figure generation,
- master result synthesis.

That level of end-to-end reproducible research engineering is itself uncommon in dissertation-scale work.

## What Is Genuinely Special

The special value of the research is the combination of these elements:

1. It studies climate-finance stress as a **network state problem**.
2. It handles that problem in the **tails**, where crises live.
3. It does so on a **broad, mixed asset universe**.
4. It adds a **compiled high-performance engine** instead of relying only on off-the-shelf routines.
5. It produces evidence that the system becomes **more synchronized**, which is more subtle and arguably more important than a simple fragmentation story.

## A Defensible Contribution Statement

> The project contributes a high-dimensional rolling quantile connectedness framework for the climate-finance nexus, shows that extreme states sharply amplify cross-market alignment, and demonstrates that policy and uncertainty variables occupy a central structural position in that amplification process.

The careful qualifier is that these contributions are **descriptive and structural**. The directional network statistics identify relative centrality and dependence, not a clean treatment-effect mechanism.

## Figures To Use

- ![Digital Energy Figure](../../results/fig4_digital_energy.png)
- ![Network Figure](../../results/directional_climate_network.png)
- ![PageRank Figure](../../results/pagerank_apex_predators.png)
