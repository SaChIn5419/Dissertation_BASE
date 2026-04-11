# 04. Correlates, Conditions, and Transmission Channels

## What Tends To Coincide With Stronger Spillovers

The repository does not prove strict causality for every mechanism, but it does show robust associations between extreme connectedness and specific conditions.

## Condition 1: Tail States

The first and strongest condition is simply being in the tail.

```math
TCI_{0.05} - TCI_{0.50} \approx 17.08 \text{ percentage points}
```

This is the cleanest signal in the repository. Connectedness is a state-dependent phenomenon.

## Condition 2: Energy Volatility Background

The figure code explicitly overlays elevated Brent volatility regimes against connectedness spikes. The practical interpretation is:

- when the energy background is unstable,
- pricing, trade, and macro-financial expectations align faster,
- spillovers become easier to transmit.

That is why the project repeatedly treats the energy block as a transmission canvas rather than just another commodity series.

## Condition 3: Policy and Uncertainty Centrality

The exclusion robustness results are revealing.

| Scenario | Mean TCI | Change from baseline |
|---|---:|---:|
| Baseline | `95.56` | `0.0%` |
| No energy | `91.39` | `-4.4%` |
| No crypto | `91.40` | `-4.4%` |
| No policy | `62.28` | `-34.8%` |

This means the strongest drop in systemic connectedness occurs when the policy and uncertainty block is removed. That is a much stronger structural statement than a simple visual graph.

## Condition 4: Fast Transmission

The horizon sensitivity file shows almost no meaningful change in TCI from `H = 1` to `H = 30`.

| Horizon | Mean TCI |
|---|---:|
| `1` | `95.16` |
| `5` | `95.51` |
| `10` | `95.55` |
| `20` | `95.56` |
| `30` | `95.57` |

The total range is only `0.41 pp`. The practical reading is that the network saturates quickly once the shock state exists.

## Condition 5: Regime Persistence

The Markov output shows two distinct asymmetry regimes:

| Regime | Mean asymmetry | Interpretation |
|---|---:|---|
| Regime 0 | `4.80` | Lower amplification / more tranquil |
| Regime 1 | `18.28` | Crisis amplification regime |

The crisis regime is not just larger. It is sticky.

## Climate-Policy to Financial-System Channel

The broad project mechanism can be explained as:

1. Climate, policy, geopolitical, and macro uncertainty raise system stress.
2. Energy and policy nodes alter expected costs, trade exposure, and financial risk pricing.
3. FX and digital-asset spillovers intensify under that stress.
4. Once the tail state appears, market segments move in a more synchronized way.

## Code Snippet: The Key Dynamic Measures

The Python visualization logic makes the mechanism explicit:

```python
cum_spillover = df['EUA_to_South_05'].cumsum()
spread = df['TCI_05'] - df['TCI_50']
```

Those two objects are doing a lot of the narrative work:

- cumulative directional net flow,
- and the tail amplification spread.

## Static Figures To Use

- ![Green Wedge A](../../results/green_wedge_a_tci.png)
- ![Green Wedge B](../../results/green_wedge_b_carbon.png)
- ![Green Wedge C](../../results/green_wedge_c_fiat.png)
- ![Regression Coefficients](../../results/regression_coefficients.png)
