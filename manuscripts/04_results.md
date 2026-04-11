# Results

## Tail Amplification

The clearest empirical result is that total connectedness rises sharply in the tails. The bootstrap summary reports:

- `TCI(tau=0.05) = 95.55%`
- `TCI(tau=0.50) = 78.47%`
- delta = `17.08` percentage points
- bootstrap p-value = `0.0000`

This strongly supports a state-dependent connectedness interpretation.

Given the size of the tail values, the result is best framed as evidence that the estimated system becomes highly synchronized in extreme states. In a broad rolling `QVAR`/`GFEVD` design, very high connectedness should be interpreted with some care as a dense-network statistic rather than as a literal mechanical measure of causal force.

## U-Shaped Extreme-State Connectedness

Quantile robustness shows that connectedness is elevated not only in the lower tail but also in the upper tail:

| Quantile | Mean TCI |
|---|---:|
| 0.01 | 97.03 |
| 0.05 | 95.56 |
| 0.50 | 78.45 |
| 0.95 | 95.79 |
| 0.99 | 97.62 |

The result is therefore better described as extreme-state amplification than as a purely downside phenomenon.

## Network Structure

The directional spillover table shows that the network has interpretable hierarchy rather than random dispersion. EPU is the strongest net transmitter in the reported crisis network, while several emerging-market and stress-linked nodes appear among major receivers. This suggests that policy and uncertainty channels are structurally important, but these ranks should be read as directional network position and centrality rather than as standalone causal arrows.

## Community Structure

The Louvain analysis detects non-random communities. The community report finds:

- mean jitter NMI around `0.70`,
- permutation p-value `0.000000`.

This supports the claim that the network contains real meso-structure rather than arbitrary clustering noise.

## Regime Dynamics

The Markov regime model separates a lower-amplification regime from a higher-amplification crisis regime. The crisis regime mean is far larger than the tranquil regime mean, implying that tail amplification is not just a local fluctuation but a persistent system state.

## Robustness

The core connectedness result survives multiple tests.

- Removing crypto lowers TCI only modestly.
- Removing energy also lowers TCI modestly.
- Removing policy variables lowers TCI much more sharply.
- Changing the forecast horizon produces almost no meaningful change in TCI.

Taken together, these patterns support a strong structural interpretation of the climate-policy and macro-uncertainty block. They do not by themselves convert the connectedness outputs into a clean causal identification result.
