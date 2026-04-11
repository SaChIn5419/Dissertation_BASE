# Submission Manuscript With Figure and Table Callouts

## Title

**Systemic Connectedness in the Climate-Finance Nexus: A High-Dimensional Rolling Quantile Network Analysis**

## Abstract

This dissertation examines the climate-finance nexus as a state-dependent network linking climate-policy variables, energy-market conditions, macro-financial uncertainty, sovereign foreign exchange markets, and digital assets. The empirical strategy combines a high-dimensional rolling Quantile Vector Autoregression with generalized forecast error variance decomposition in order to estimate time-varying spillover structure across a 43-node system. The use of quantile methods is central to the design because the phenomenon of interest is not average comovement but amplification under extreme conditions.

The principal finding is that systemic connectedness rises sharply in the tails relative to the median state of the system. Mean total connectedness is approximately 95.6% at the 5th quantile compared with 78.5% at the median, and bootstrap inference strongly rejects the null hypothesis of no tail amplification. Quantile sensitivity further indicates that the connectedness profile is U-shaped, with similarly elevated values in the upper tail. Additional evidence shows that the network contains non-random structure, that policy and uncertainty variables occupy a central role within that structure, and that elevated tail amplification behaves as a persistent regime rather than a transitory disturbance.

The dissertation contributes to the literature by integrating climate-policy variables, energy variables, sovereign currency markets, and digital assets within one large rolling quantile connectedness framework, and by implementing that framework in a compiled estimation engine capable of handling the computational burden. The results imply that climate-finance shocks should be treated as systemic tail-risk events with implications for macroprudential oversight, reserve management, and cross-border policy coordination.

## 1. Introduction

Climate policy increasingly operates as a financial transmission mechanism rather than solely as an environmental governance instrument. Carbon pricing, policy uncertainty, geopolitical disruption, and energy-market volatility affect expectations, capital allocation, exchange-rate behavior, and risk pricing in ways that are not well captured by low-dimensional or mean-based models. For this reason, a climate-finance research design must pay close attention to extreme states of the distribution rather than relying exclusively on average relationships.

This dissertation addresses that problem by modeling the climate-finance nexus as a network whose connectedness varies materially across states. The central question is whether the system becomes more tightly synchronized when it is pushed into stress. This question is economically important because systemic consequences are generated in the tails, whereas most policy design and many conventional empirical models are calibrated to average conditions.

The empirical evidence assembled here indicates that extreme-state synchronization is a stronger characterization of the data than a simple fragmentation story. Under stress, the system does not merely separate into disconnected blocs. Instead, it becomes more tightly connected. This interpretation is the central organizing principle of the dissertation and is introduced visually in **Figure 1** and then explained substantively through the Green Wedge mechanism in **Figure 2**.

**Figure callout:** See [fig1_ushape_regime.png](/home/sachindb/Documents/dissertation/results/fig1_ushape_regime.png).  
**Figure callout:** See [green_wedge_explainer.png](/home/sachindb/Documents/dissertation/results/green_wedge_explainer.png).  
**Table callout:** See [01_core_connectedness_results.md](/home/sachindb/Documents/dissertation/tables/markdown/01_core_connectedness_results.md).

## 2. Data and Methodology

### 2.1 Data Architecture

The empirical system combines four blocs: a policy-energy nexus, Global North anchor currencies, Global South and emerging-market currencies, and digital assets. This structure is designed to capture climate-policy and uncertainty channels together with cross-border FX and digital-market adjustment.

The underlying data-processing workflow is implemented in `src/01_data_pipeline.py`. Market and macroeconomic series are transformed into business-day aligned matrices of log returns and Parkinson volatility. These transformations are necessary because raw price levels are non-stationary and because direct inclusion of high-dimensional OHLC data would generate both collinearity and dimensionality problems.

### 2.2 Econometric Transformations

Log returns are defined as:

```math
r_t = \ln\left(\frac{P_t}{P_{t-1}}\right)
```

Parkinson volatility is defined as:

```math
\sigma^2_{P,t} = \frac{1}{4 \ln 2}\left(\ln\frac{H_t}{L_t}\right)^2
```

The project validates stationarity using Augmented Dickey-Fuller tests before estimation. The processed return and volatility matrices satisfy the stationarity requirement used in the connectedness framework.

**Table callout:** See [02_quantile_profile.md](/home/sachindb/Documents/dissertation/tables/markdown/02_quantile_profile.md).  
**Table callout:** See [02_statistical_validation.md](/home/sachindb/Documents/dissertation/docs/project_audit/02_statistical_validation.md).

### 2.3 Rolling Quantile VAR and Spillover Measures

The core model is a rolling Quantile Vector Autoregression. The quantile objective is:

```math
\rho_\tau(u) = u\left(\tau - \mathbf{1}(u < 0)\right)
```

This allows the model to target specific parts of the conditional distribution rather than focusing only on mean behavior. After local estimation, generalized forecast error variance decomposition is used to derive directional spillovers. Total connectedness is then defined as:

```math
TCI_{\tau,t} = \frac{\sum_{i \neq j} \theta_{ij,t}(\tau)}{\sum_{i,j} \theta_{ij,t}(\tau)} \times 100
```

Directional roles are summarized by:

```math
Net_i(\tau) = To_i(\tau) - From_i(\tau)
```

The estimation engine is implemented in Rust in order to make the rolling high-dimensional quantile design computationally feasible.

## 3. Results

### 3.1 Tail Amplification

The principal statistical result is that total connectedness is much higher in the tails than at the median. Mean connectedness at the 5th quantile is approximately 95.55%, whereas mean connectedness at the median is approximately 78.47%. Bootstrap inference strongly rejects the null hypothesis of no tail amplification.

This result is fundamental because it establishes that the climate-finance nexus behaves differently under stress than under ordinary conditions. The magnitude of the difference is too large to be interpreted as a marginal variation around a stable average-state system.

**Table callout:** See [01_core_connectedness_results.md](/home/sachindb/Documents/dissertation/tables/markdown/01_core_connectedness_results.md).  
**Figure callout:** See [fig1_ushape_regime.png](/home/sachindb/Documents/dissertation/results/fig1_ushape_regime.png).

### 3.2 U-Shaped Connectedness Across Quantiles

The quantile profile of connectedness indicates that the system is highly connected not only in the lower tail but also in the upper tail. This implies that the network enters a high-synchronization state more generally under extremes, rather than only during severe negative shocks.

**Table callout:** See [02_quantile_profile.md](/home/sachindb/Documents/dissertation/tables/markdown/02_quantile_profile.md).

### 3.3 The Green Wedge

The Green Wedge is the dissertation’s central explanatory device. It refers to the gap between crisis-state connectedness and median connectedness, together with directional pressure across blocs. The strongest evidence for the wedge is dynamic rather than purely cross-sectional. The wedge opens when tail connectedness rises well above the median network, persists through time, and is accompanied by directional flow from policy-linked channels toward vulnerable segments of the system.

The associated cross-sectional regression is weaker and should therefore be treated as supporting evidence rather than definitive proof of bloc-wide treatment effects. The dissertation should rely primarily on the dynamic wedge and robustness architecture when presenting this concept.

**Figure callout:** See [green_wedge_explainer.png](/home/sachindb/Documents/dissertation/results/green_wedge_explainer.png).  
**Figure callout:** See [fig3_green_wedge.png](/home/sachindb/Documents/dissertation/results/fig3_green_wedge.png).  
**Table callout:** See [03_exclusion_robustness.md](/home/sachindb/Documents/dissertation/tables/markdown/03_exclusion_robustness.md).

### 3.4 Network Hierarchy and Direction

The crisis network contains a clear hierarchy of transmitters and receivers. The updated network figures now encode this more transparently by making node size proportional to influence and edge width proportional to spillover strength. This improves the interpretability of the network as an influence map rather than a generic topology diagram.

**Figure callout:** See [fig2_hierarchy.png](/home/sachindb/Documents/dissertation/results/fig2_hierarchy.png).  
**Figure callout:** See [directional_climate_network.png](/home/sachindb/Documents/dissertation/results/directional_climate_network.png).  
**Table callout:** See [05_top_transmitters_and_receivers.md](/home/sachindb/Documents/dissertation/tables/markdown/05_top_transmitters_and_receivers.md).

### 3.5 Community Structure and Regimes

The Louvain analysis identifies non-random community structure, and the Markov analysis indicates that elevated amplification is regime-like and persistent. These two layers strengthen the interpretation that the observed spillover system is not merely dense but structured and temporally meaningful.

**Figure callout:** See [louvain_unbiased_trilemma.png](/home/sachindb/Documents/dissertation/results/louvain_unbiased_trilemma.png).  
**Table callout:** See [06_regime_and_community_summary.md](/home/sachindb/Documents/dissertation/tables/markdown/06_regime_and_community_summary.md).

### 3.6 Robustness

The principal findings survive a broad robustness architecture. Exclusion tests show that removing crypto or energy reduces connectedness only modestly, whereas removing policy variables produces a much larger decline. Horizon sensitivity indicates that the connectedness result is nearly invariant across the tested horizons, and quantile sensitivity confirms that the system’s behavior is non-linear rather than dependent on a single chosen quantile.

**Figure callout:** See [fig5_robustness.png](/home/sachindb/Documents/dissertation/results/fig5_robustness.png).  
**Table callout:** See [03_exclusion_robustness.md](/home/sachindb/Documents/dissertation/tables/markdown/03_exclusion_robustness.md).  
**Table callout:** See [04_horizon_robustness.md](/home/sachindb/Documents/dissertation/tables/markdown/04_horizon_robustness.md).

## 4. Discussion and Contribution

The dissertation contributes to the literature by integrating climate-policy proxies, energy variables, sovereign FX markets, and digital assets within one rolling quantile connectedness framework. This integration broadens the scope of the climate-finance connectedness literature beyond single-market or low-dimensional settings.

The work also contributes methodologically. The rolling quantile design targets the states in which systemic importance is most likely to become visible, while the compiled Rust engine makes that design feasible at a larger scale than would be practical in a purely interpreted workflow.

Most importantly, the dissertation contributes a reframed substantive interpretation. The evidence supports systemic synchronization under extreme conditions more clearly than simple fragmentation. That finding matters because it changes how climate-financial stress should be conceptualized by researchers, supervisors, and institutions.

## 5. Policy Implications

The findings imply that climate-finance shocks should be monitored as systemic tail-risk events. If connectedness approaches saturation in extreme states, then risk-management systems calibrated on unconditional average relationships are likely to understate vulnerability. This has implications for central-bank monitoring, macroprudential stress testing, reserve management, and the design of cross-border regulatory communication.

## 6. Limitations

The strongest limitation concerns causal identification. The archival causal module does not provide a sufficiently strong basis for treatment-style causal claims, and the dissertation should therefore avoid presenting the evidence as a clean exogenous-treatment design. The strongest contribution remains the documentation of robust state dependence, directional hierarchy, structural non-randomness, and regime persistence.

## 7. Conclusion

This dissertation demonstrates that the climate-finance nexus is best understood as a state-dependent network in which extreme conditions sharply amplify connectedness across policy, energy, FX, and digital-asset channels. The evidence indicates that such amplification is statistically strong, structurally non-random, and robust to multiple perturbations of the empirical design. The broader implication is that climate-financial stress should be governed as a systemic tail-risk condition with cross-border transmission potential.
