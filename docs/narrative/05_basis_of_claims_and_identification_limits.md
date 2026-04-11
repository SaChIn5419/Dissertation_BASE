# 05. Basis of Claims and Identification Limits

## What We Can Defend Strongly

The claims below are well supported by the current repository.

| Claim | Basis |
|---|---|
| Tail connectedness is far above median connectedness | Bootstrap inference and master results |
| The connectedness pattern is robust across quantiles | Quantile robustness file |
| The connectedness pattern is not driven only by crypto or energy | Exclusion robustness file |
| The system saturates quickly across horizons | Horizon robustness file |
| Community structure is non-random | Louvain stability and permutation test |
| Crisis amplification is regime-like and persistent | Markov regime results |
| Policy and uncertainty nodes are structurally central | Directional rankings and centrality reports, interpreted descriptively |

## What The Evidence Looks Like

### Bootstrap basis

The main statistical test is:

```math
H_0: TCI_{0.05} \leq TCI_{0.50}
```

```math
H_1: TCI_{0.05} > TCI_{0.50}
```

The repo reports:

- observed delta: `17.0796`
- 95% CI: `[15.2435, 18.8416]`
- p-value: `0.000000`

That is the cleanest formal basis for the central tail-amplification claim.

### Community basis

The community report adds structural support:

- observed NMI: `0.7034`
- null mean: `0.4212`
- null max: `0.5213`
- permutation p-value: `0.000000`

This means the network is not a random cloud of edges.

## What We Must Not Overclaim

This project is strongest on **state dependence**, **network structure**, and **robustness**. It is weaker on strict causal identification.

The dissertation should also be careful with the interpretation of very high connectedness levels. Tail `TCI` near `95%` is consistent with extreme-state synchronization, but in a large dense system it can also reflect the broad scope of the network and the properties of normalized `GFEVD` decomposition. That does not invalidate the result, but it does mean the measures are best treated as relative connectedness and centrality statistics.

### The causal module is not the foundation

`src/03_causal_inference.py` explicitly states that the causal suite was archived because:

- results were statistically insignificant,
- event windows were misaligned with 250-day rolling metrics,
- and some earlier versions had implementation flaws.

That means the dissertation should not rely on the causal module as the main proof of mechanism.

## Safe Claim vs Unsafe Claim

| Safe claim | Unsafe claim |
|---|---|
| Climate-finance connectedness intensifies sharply in the tails | Climate policy alone mechanically causes every observed FX move |
| Policy and uncertainty nodes are structurally central in the network | The project cleanly identifies a single exogenous policy treatment effect |
| Crisis amplification is persistent once entered | The repo has fully solved the causal identification problem |
| Transmitter and receiver rankings describe directional network position | Transmitter and receiver rankings are literal causal arrows |

## Why the Current Claims Still Matter

Even without a perfect causal design, the current evidence is still meaningful because:

- the network results are internally consistent,
- the same story survives multiple robustness checks,
- the main numerical patterns are large rather than marginal,
- the structural outputs are statistically non-random.

## Recommended Framing

The safest and strongest wording is:

> The repository documents robust state-dependent connectedness and transmission structure in the climate-finance nexus, with especially strong amplification under extreme quantile conditions.

That is a strong claim and it is supported.
