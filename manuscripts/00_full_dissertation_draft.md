# Full Dissertation Draft

## Abstract

This dissertation examines the climate-finance nexus as a state-dependent network linking climate-policy variables, energy-market conditions, macro-financial uncertainty, sovereign foreign exchange markets, and digital assets. The empirical strategy combines a high-dimensional rolling Quantile Vector Autoregression with generalized forecast error variance decomposition in order to estimate time-varying spillover structure across a 43-node system. The use of quantile methods is central to the design because the phenomenon of interest is not average comovement but amplification under extreme conditions.

The principal finding is that systemic connectedness rises sharply in the tails relative to the median state of the system. Mean total connectedness is approximately 95.6% at the 5th quantile compared with 78.5% at the median, and bootstrap inference strongly rejects the null hypothesis of no tail amplification. Quantile sensitivity further indicates that the connectedness profile is U-shaped, with similarly elevated values in the upper tail. Additional evidence shows that the network contains non-random structure, that policy and uncertainty variables occupy a central role within that structure, and that elevated tail amplification behaves as a persistent regime rather than a transitory disturbance.

The dissertation contributes to the literature in three ways. First, it provides a large integrated climate-finance network rather than a narrow single-market connectedness design. Second, it implements a compiled high-performance rolling QVAR engine capable of estimating the system at scale. Third, it offers a state-dependent interpretation of climate-financial contagion in which extreme conditions generate system-wide synchronization rather than merely localized disturbances. These findings have implications for macroprudential surveillance, reserve management, cross-border regulatory coordination, and climate-related financial risk assessment. The strongest version of the contribution is descriptive and structural rather than treatment-causal.

## 1. Introduction

Climate policy now operates within a financial environment in which regulatory announcements, uncertainty shocks, energy-market disruptions, and exchange-rate movements are deeply intertwined. Carbon pricing, geopolitical risk, and policy uncertainty may affect financial conditions through multiple channels, including trade expectations, energy-cost pass-through, capital reallocation, and repricing of sovereign and private exposures. For this reason, climate-related disturbances can no longer be understood adequately through low-dimensional bilateral relationships or through econometric frameworks that focus exclusively on conditional means.

This dissertation addresses that problem by treating the climate-finance nexus as a connected system whose behavior changes materially across states of the distribution. The central question is not simply whether markets are linked on average, but whether they become substantially more synchronized under extreme conditions. That distinction is substantive rather than technical. Most policy design, portfolio construction, and supervisory practice rely heavily on average-state relationships, whereas systemic breakdown occurs in the tails.

The original motivation for the project was closely related to the idea of fragmentation: that climate-policy stress and geopolitical disruption might reduce financial cohesion and widen divides across blocs. The empirical evidence assembled here points toward a more complex and, in many respects, more consequential result. Under extreme conditions, the system appears not to fragment cleanly but to become more tightly synchronized. In other words, climate-financial stress is expressed less through orderly decoupling than through elevated systemic alignment.

This finding motivates the dissertation’s broader argument. Climate-finance risk should be understood as a network amplification problem. In tranquil states, markets may appear partially segmented and diversification opportunities may appear credible. In tail states, however, hidden channels of transmission become active, and the system moves toward a saturated connectedness structure. Such a result carries implications not only for empirical finance but also for policy coordination, regulatory stress testing, and institutional risk management.

The dissertation makes three principal moves. First, it replaces mean-based connectedness with a rolling quantile framework targeted directly at extreme states. Second, it embeds climate-policy proxies, energy variables, foreign exchange markets, and digital assets inside a single empirical system. Third, it interprets the resulting evidence as a dynamic network phenomenon characterized by structural hierarchy, non-random community formation, and persistent high-amplification regimes. Directional rankings are treated as measures of relative centrality and dependence within the estimated network, not as literal causal arrows.

## 2. Data and Methodology

### 2.1 Data Architecture

The empirical system is organized around four interacting blocs: a policy-energy nexus, Global North anchor currencies, Global South and emerging-market currencies, and digital assets. This design is intended to capture the interaction between transition-relevant policy variables, commodity and uncertainty channels, sovereign currency markets, and the digital frontier. The resulting data universe is broader than most connectedness studies focused on a single asset class.

The data pipeline is implemented in `src/01_data_pipeline.py`. Market and macroeconomic series are aligned to business time and transformed into processed matrices suited to network estimation. This stage is necessary because raw price levels are non-stationary and because direct inclusion of OHLC data in a high-dimensional system would generate both collinearity and dimensionality problems.

### 2.2 Econometric Transformations

Two principal transformations are used. The first is the log return:

```math
r_t = \ln\left(\frac{P_t}{P_{t-1}}\right)
```

The second is Parkinson volatility:

```math
\sigma^2_{P,t} = \frac{1}{4 \ln 2}\left(\ln\frac{H_t}{L_t}\right)^2
```

These transformations allow the project to represent both directional return dynamics and intraday-range based volatility without relying on raw volume measures that are often problematic in cross-market settings.

### 2.3 Statistical Validation

Before estimation, the processed series are validated using Augmented Dickey-Fuller tests. In the consolidated results, all modeled return and volatility series satisfy stationarity requirements. This is an important precondition because the connectedness framework relies on stable local dynamics rather than drifting price levels. The validation stage therefore supports the admissibility of the data for rolling QVAR estimation.

### 2.4 Rolling Quantile VAR

The core econometric model is a rolling Quantile Vector Autoregression. Unlike a standard VAR, which characterizes mean dynamics, the quantile framework conditions directly on specific parts of the conditional distribution. This matters because crises are not mean-state phenomena. They are tail-state phenomena.

The quantile objective can be expressed through the check-loss function:

```math
\rho_\tau(u) = u\left(\tau - \mathbf{1}(u < 0)\right)
```

This objective lacks the closed-form convenience of ordinary least squares and therefore requires iterative optimization. The dissertation estimates the system through a rolling window design, allowing the dependence structure to vary through time rather than assuming a fixed connectedness regime for the entire sample.

### 2.5 Spillover Measurement

Once each local quantile system is estimated, generalized forecast error variance decomposition is used to derive directional spillovers. Total connectedness is defined as:

```math
TCI_{\tau,t} = \frac{\sum_{i \neq j} \theta_{ij,t}(\tau)}{\sum_{i,j} \theta_{ij,t}(\tau)} \times 100
```

where `theta_ij,t(tau)` measures the proportion of forecast error variance in node `i` attributable to shocks originating in node `j` at quantile `tau` in window `t`.

Directional roles are summarized through net spillovers:

```math
Net_i(\tau) = To_i(\tau) - From_i(\tau)
```

These quantities provide the basis for the empirical claims regarding systemic amplification, network hierarchy, directional asymmetry, and bloc-level transmission.

### 2.6 Computational Implementation

The project’s computational architecture is an important part of its contribution. The rolling QVAR engine is implemented in Rust within `qvar_engine/src/main.rs`. This architecture was chosen because the combination of a large system, rolling windows, quantile optimization, and repeated GFEVD calculations is computationally burdensome in standard interpreted workflows.

The Rust engine performs the following tasks:

- ingestion of processed matrix data,
- repeated local quantile optimization,
- rolling-window estimation,
- GFEVD construction,
- export of dynamic spillover metrics.

Parallel execution and efficient memory use make it feasible to estimate a system of this scale within a practical dissertation workflow.

## 3. Empirical Results

### 3.1 Tail Amplification of Systemic Connectedness

The clearest result in the dissertation is the magnitude of tail amplification. Bootstrap inference compares total connectedness at the 5th quantile with connectedness at the median. The reported mean values are approximately 95.55% for `tau = 0.05` and 78.47% for `tau = 0.50`, implying a difference of about 17.08 percentage points. The bootstrap p-value is effectively zero, indicating strong rejection of the null hypothesis that tail connectedness is no greater than median connectedness.

This finding is central because it establishes that the climate-finance nexus behaves fundamentally differently under stress. The increase is too large to be interpreted as a minor perturbation around a stable average-state structure. Instead, the evidence indicates a strong state-dependent amplification mechanism. At the same time, the very high tail values should be read carefully as evidence of a dense, highly synchronized network in a broad normalized `GFEVD` system rather than as a literal mechanical measure of causal force.

### 3.2 U-Shaped Extreme-State Connectedness

Quantile robustness extends the argument beyond the lower tail. Mean total connectedness is also elevated in the upper tail, with values at the 95th and 99th quantiles comparable to those in the lower tail. The resulting pattern is best described as U-shaped connectedness across quantiles. This implies that the system becomes highly synchronized not only during severe downside stress but more generally during extreme states.

The importance of this result is interpretive. The dissertation is therefore not merely documenting downside contagion; it is identifying a broader extreme-state alignment mechanism. This strengthens the argument that the system’s connectedness structure is highly non-linear.

### 3.3 Network Hierarchy and Directional Influence

The directional spillover table reveals a structured hierarchy rather than a random pattern of relationships. Policy and uncertainty-linked nodes occupy important positions among transmitters, while a separate set of nodes appears as major receivers. This hierarchy is also evident in the crisis-network visualization, where node size and edge width now encode influence more explicitly.

Substantively, this means that the network cannot be reduced to a generic statement that “everything is connected.” Some nodes play a disproportionately important role in transmitting risk, while others are more exposed to receiving it. Such structure is necessary for a meaningful systemic interpretation and supports the use of directional and bloc-level language in the results discussion. Those directional roles are best interpreted as relative network position rather than as standalone proof of one-way causal mechanisms.

### 3.4 Community Structure

Community detection adds another layer of structural validation. The Louvain procedure identifies modular structure in the crisis network, and the permutation-based assessment rejects the null hypothesis that the observed partition is random. The average normalized mutual information under jitter is high relative to the null distribution, indicating that the detected structure is not an artifact of a single thresholding choice.

This matters because it shows that the network contains meso-level organization. The crisis system is not merely dense; it is also internally structured in a way that is statistically distinguishable from randomized partitions.

### 3.5 Regime Dynamics

The Markov switching analysis is applied to the tail-amplification gap. The results indicate the existence of a lower-amplification state and a higher-amplification crisis state. The latter is characterized by a much higher mean asymmetry and displays persistence consistent with regime-like rather than episodic behavior.

The policy significance of this result is straightforward. If high-amplification periods are persistent, then stress cannot be treated as an instantaneous shock that dissipates immediately. Once the system enters a crisis-amplification state, the consequences may endure over a meaningful sequence of windows.

### 3.6 The Green Wedge

The Green Wedge is best understood as the observed gap between crisis-state and baseline connectedness combined with directional pressure across blocs. The dynamic wedge figure shows that the amplification gap is not merely a single high observation but a time-varying feature of the system. The cumulative directional flow from EUA toward the Global South provides a directional counterpart to this story, although it should be interpreted with care and not overstated as a standalone causal proof.

The cross-sectional regression associated with the Green Wedge is weaker than the dynamic evidence and does not support sweeping claims of uniform bloc-level vulnerability. Accordingly, the dissertation should lean most heavily on the dynamic wedge and robustness evidence, while presenting the regression as auxiliary rather than decisive.

### 3.7 Robustness

The robustness architecture is one of the stronger aspects of the project. Exclusion tests show that removing crypto or energy reduces total connectedness only modestly, whereas removing policy variables produces a much larger decline. Forecast-horizon sensitivity indicates that connectedness is nearly invariant across the considered horizons, suggesting rapid transmission once the system is in a high-amplification state. Quantile sensitivity confirms that the core result is not an artifact of a single quantile choice.

Taken together, these checks support the view that the central findings are structural rather than fragile. They also support presenting the dissertation as a connectedness study first and a causal story only in a much more limited archival sense.

## 4. Discussion and Contribution to the Literature

The dissertation contributes to the literature in several ways. First, it integrates climate-policy variables, uncertainty proxies, energy variables, sovereign currency markets, and digital assets within a single connectedness framework. Many existing studies focus on one or two of these domains in isolation. By contrast, this project treats them as a single interacting system.

Second, the methodological contribution is substantial. The use of rolling quantile connectedness allows the analysis to target precisely the states in which systemic importance is most likely to be revealed. The computational architecture makes this feasible in a high-dimensional setting and therefore expands the practical scope of quantile-network methods for dissertation-level research. This aligns the dissertation with a literature that finds stronger propagation in both tails than near the median, while extending that literature through broader system scope.

Third, the empirical contribution lies in the interpretation of the results. The evidence supports a synchronization story more strongly than a simple fragmentation story. Under extreme conditions, the system appears to move toward high connectedness rather than toward clean separation. That result is important because it changes the way climate-finance transmission should be conceptualized. The principal danger may not be orderly decoupling, but systemic alignment under stress.

In this sense, the dissertation’s most distinctive claim is not that climate policy matters, which is already widely recognized, but that climate-financial stress should be understood as a network amplification phenomenon that becomes most visible in the tails and persists in regime-like form.

## 5. Policy and Institutional Implications

The findings imply that climate-finance shocks should be supervised as systemic tail-risk events rather than treated as isolated environmental or commodity-price disturbances. If connectedness rises toward saturation in extreme states, then policies or risk systems calibrated on average-state relationships may substantially understate vulnerability.

For policymakers, the results suggest that domestic or regional climate-policy actions may be embedded in a broader financial network whose extreme-state synchronization extends beyond the immediate jurisdiction of the policy change. Policy communication, sequencing, and cross-border coordination therefore matter more than a purely domestic framing would imply.

For central banks and macroprudential authorities, the evidence supports the inclusion of climate-finance connectedness in systemic surveillance. Tail-state stress testing, especially in open and externally exposed economies, should account for the possibility that policy, energy, and currency channels become jointly amplified.

For financial institutions, the results question the adequacy of unconditional diversification logic. Portfolios, hedges, and liquidity plans should be evaluated under conditional, state-dependent correlation structures rather than exclusively under long-run averages. The network perspective also implies that treasury, trading, and risk teams should not treat policy risk, FX risk, and commodity-related risk as independent silos during stress periods.

For international and development institutions, the findings suggest that climate-related financial transmission may reach emerging markets rapidly through market channels, possibly before real-side trade or production indicators fully reflect the underlying pressure.

## 6. Limitations

The principal limitation of the dissertation concerns causal identification. The repository contains an archival causal module, but those analyses are not the strongest part of the evidence base. Some results were statistically insignificant, and the event-style logic is difficult to reconcile cleanly with long rolling-window connectedness measures. For that reason, the dissertation should not present the project as delivering a definitive causal treatment-effect design.

Instead, the strongest defensible claims concern state dependence, network structure, directional hierarchy, and robustness. These are meaningful contributions in their own right, but they should be framed carefully and without overextending into claims the design cannot sustain.

A second limitation concerns the relationship between the original proposal and the final empirical outcome. The evidence supports synchronization under stress more clearly than the originally expected fragmentation narrative. This is not a weakness, but it does require explicit acknowledgment in the written dissertation.

A further limitation is interpretive. Because the tail connectedness values are extremely high, the dissertation should acknowledge that normalized connectedness measures in a broad high-dimensional `GFEVD` network are best understood as relative statistics of density, synchronization, and centrality. Further sensitivity analysis over normalization, lag length, rolling-window design, and grouping would strengthen confidence that the magnitude is not being mechanically compressed upward by model density alone.

## 7. Conclusion

This dissertation develops and applies a high-dimensional rolling quantile connectedness framework to the climate-finance nexus. The principal conclusion is that the system becomes sharply more connected in extreme states than in median conditions. This pattern is statistically supported, structurally non-random, robust across multiple perturbations, and associated with persistent high-amplification regimes.

The work’s contribution lies not only in its empirical findings but also in the way it operationalizes them: through a broad integrated system, a quantile-based state-dependent design, and a compiled computational architecture capable of handling the resulting scale. The findings suggest that climate-financial stress should be analyzed and governed as a systemic tail-risk problem with cross-border transmission potential. In that sense, the dissertation’s most important implication is conceptual as much as empirical: climate-finance risk is not merely a set of isolated bilateral effects, but a network condition whose most consequential properties become visible when the system enters its extremes.
