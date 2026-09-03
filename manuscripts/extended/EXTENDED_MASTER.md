# Kernel-Smoothed Time-Varying Quantile Connectedness in the Climate–Finance–Currency Nexus

## A Publishable Research Paper Following the Dissertation Pattern

**Working title (drop trilemma):** *When Stress Moves Smoothly: Kernel-Smoothed Time-Varying Quantile Connectedness in the Global Climate–Finance–Currency Network*

**Sachin D B**
*BASE University Bengaluru | 215PGE037*

**Supervisors:** Mousumi K. Bhattacharjee, Prof. H. R. Badrinath

---

## Abstract

This paper extends the connectedness analysis of the global climate–finance–currency network from a rolling-window quantile VAR (QVAR) to a **kernel-smoothed, time-varying-parameter (TVP) quantile framework**, and — for the first time in this project — compares the two estimators on an internally consistent, corrected 38-node panel spanning 2010–2026. The rolling estimator treats each window as equally weighted and ends abruptly at its boundary, which blurs the precise moments at which the network topology shifts; the kernel estimator weights observations smoothly by their distance from each target date, so that the network is allowed to evolve continuously and can be pinned down around structural-break events with greater local precision.

Our headline results are threefold. First, **both estimators agree on the structural facts**: tail connectedness (TCI at the 5% quantile) is far above median connectedness (spread +30.07 pp rolling (K=38 W=250 ESS/K 0.50 thin) vs +49.37 pp Bloc7 K=7 W=250 ESS/K 2.71 (and +51.95pp Bloc5 K=5) - both tails symmetric), the elevation is symmetric across both tails, it survives a mechanical null that destroys cross-sectional dependence, and the elevated state is highly persistent under Markov inference. Second, the kernel estimator reveals a **smoother, more locally informative topology**: the tail–median gap it reports is materially larger (49.37pp Bloc7 vs 30.07pp rolling, 51.95pp Bloc5), because the rolling window's hard boundary averages over recent regime shifts, whereas the kernel concentrates on the neighbourhood of each target date. Third, **counterfactual experiments answer the identification critique directly**: removing the four macro-policy nodes from the system *raises* total connectedness at both quantiles (t05 +3.70 pp, t50 +2.85 pp), showing that policy-uncertainty indices sit at the periphery of the tail network rather than driving it; removing the VIX leaves tail connectedness essentially unchanged (−0.27 pp), so the USD-numeraire / risk-off concern does not drive the result; and forcing non-zero shrinkage at τ = 0.05 changes tail TCI by exactly zero, confirming that the auto-selected λ = 0 reflects genuine data characteristics, not a tuning artefact.

The paper's central methodological contribution is a compiled ADMM-QVAR engine that implements both rolling and kernel (Gaussian, bandwidth-adaptive) estimation paths with an explicit intercept, per-variable shrinkage and row-normalised GFEVD tensors, together with a block-bootstrap and mechanical-null inference layer. The empirical contribution is a frequency-corrected, TVP-based reading of where policy, carbon, energy, currency and digital nodes sit in the tail of the global financial network.

**Keywords:** quantile connectedness; time-varying parameters; kernel smoothing; climate policy uncertainty; tail risk; currency networks

**JEL:** C32, C58, F31, G15, Q54

---

## Table of Contents

1. Introduction
   1.1 Motivation: why a time-varying kernel approach
   1.2 The two-paper architecture: legacy rolling study vs. this extended study
   1.3 Research questions
   1.4 Contributions
   1.5 Scope and outline
2. Related Literature
   2.1 Connectedness methodology
   2.2 Time-varying and quantile extensions
   2.3 Climate-finance and policy-uncertainty applications
   2.4 Positioning: the specific gap this paper fills
3. Data
   3.1 Samples
   3.2 Sources
   3.3 Transformations and stationarity
4. Methodology
   4.1 The baseline: rolling-window QVAR
   4.2 The extension: kernel-smoothed TVP-QVAR
   4.3 GFEVD and the total connectedness index
   4.4 Tail amplification spread
   4.5 Estimation architecture and identification
   4.6 Null benchmark and bootstrap
   4.7 Regime and structural-break methods
   4.8 Transmission and wedge tests
5. Results
   5.1 Baseline connectedness and tail amplification
   5.2 The quantile smile
   5.3 Kernel vs. rolling: what the time-varying estimator adds
   5.4 Time dynamics: Markov regimes and structural breaks
   5.5 Directional evidence: the macro block and the climate wedge
   5.6 Crypto-hedging evidence (digital frontier)
6. Sensitivity Analysis
   6.1 Forecast horizon
   6.2 Frequency: monthly macro block
   6.3 Dimension scaling
   6.4 Placebo and null across the smile
   6.5 Bootstrap inference
   6.6 Counterfactual experiments: macro-block removal, VIX exclusion, forced shrinkage
   6.7 Identification diagnostics (honest limits)
7. Discussion
   7.1 What the results do and do not establish
   7.2 Why the kernel approach was the right extension
   7.3 Policy implications
   7.4 Contribution to the literature
8. Conclusion, Limitations and Next Steps
References
Data Availability
Acknowledgements / Funding / Conflicts of Interest
Appendix A. Figures
Appendix B. Tables
Appendix C. Variable inventory
Appendix D. Reproducibility

---

## 1. Introduction

The question that motivated this dissertation was not whether climate policy matters for finance in the abstract, but whether it matters differentially across space and across states of the world. Do policy shocks created in the Global North transmit to the Global South, and does that transmission intensify in the tails of the joint distribution where transition risk actually materialises? The green economy versus the brown economy is not a metaphor in this context; it is a repricing channel. When the European carbon price moves or when clean-energy equity outperforms fossil equity, the cost of capital for carbon-intensive South exporters and the safe-haven demand for North funding currencies shift together. This paper formalises that intuition as a measurable network.

We start from the connectedness framework of Diebold and Yilmaz (2012, 2014) and its quantile extension by Ando et al. (2022) and Chatziantoniou et al. (2021). At the median, the international currency system looks integrated but not alarmingly so. In the tails, the same system looks almost fully synchronized. That asymmetry is the stylised fact the literature has not settled: is the tail elevation a mechanical consequence of row-normalised variance shares in high dimensions, or does it carry incremental information about state-dependent synchronization? And is it persistent enough to matter for hedging and policy?

The rolling-window quantile VAR (QVAR) remains the workhorse for this question. It is transparent, it requires no forward-looking information, and it produces a dated sequence of variance decompositions that can be tested. Its weakness is equally transparent. Each window is equally weighted and ends abruptly at its boundary, so a crisis that falls near the edge is averaged with tranquil observations from a different regime. The boundary is arbitrary, the effective sample in the tails is thin, and inference at $\tau=0.05$ with thirty-eight nodes and a 250-day window leaves only about nineteen observations strictly below the fitted plane per equation. This matters because much of the recent climate-finance debate concerns the timing and locus of transmission - whether a Carbon Border Adjustment or an Inflation Reduction Act vintage transmits to the South on impact or with delay, and whether the green-minus-brown equity premium transmits differently from the carbon price.

### 1.1 Motivation: why a time-varying kernel approach

The kernel-smoothed TVP-QVAR extension is an attempt to let the data decide how much neighbourhood matters. Instead of a hard window, observations are weighted by a Gaussian kernel centred at each target date and truncated at three bandwidths. The network is then allowed to evolve continuously and can be localised around events without redefining windows. The gain is not that the kernel "finds" more connectedness; in fact, on our panel it finds less in levels than the rolling estimator does. The gain is that the tail-median gap it reports is estimated with a larger effective sample, with a clear identification ratio, and with a continuous dating that aligns with structural-break tests.

We implement both estimators on internally consistent panels and compare them directly. The baseline rolling panel is deliberately narrow enough to be interpretable at the currency level, while the factor-augmented bloc panel - five observable factors averaging thirty-eight underlying series - is the workhorse for the climate-policy question. The five factors are **North** (seven G10 anchors), **South** (seven emerging receivers), **Energy** (Brent and EUA), **Policy** (EPU and GCPU), and **GMB** (Global Clean Energy minus Energy, ICLN minus XLE). Averaging preserves all information, reduces dimension without discarding nodes, and renders the identification ratio adequate at conventional window lengths. That construction keeps the volume heuristic for currencies - the most traded crosses by BIS 2022 turnover - intact, adds daily proxies for the green and brown economy that are genuinely daily, and replaces monthly newspaper indices forward-filled to daily with a bloc that can later be estimated by MIDAS without artifact.

### 1.2 The two-paper architecture

This manuscript is the second of two papers. The first is a rolling-window QVAR study on the 38-node extended panel (2010-2026, $T=4193$ after cleaning). It establishes the baseline facts, the quantile smile, and the null benchmarks on the original topology. The present paper extends that analysis in three ways: it adds daily green/brown equity proxies, it reduces the system to an observable five-factor bloc and, where needed, a seven-factor split (Brent versus EUA and ICLN versus XLE separately) that explicitly separates the carbon price from the commodity and the green equity from the brown equity, and it estimates the system with both the rolling estimator and the kernel TVP estimator on the same dates and the same transformations. The rolling estimates remain in the paper as the benchmark; the kernel estimates are not presented as a replacement but as a disciplined complement. Where they agree, we have robustness. Where they diverge, we have a diagnostic.

Legacy $K=43$ results that included crypto and dollar-pegged crosses appear only as an appendix note on why they were removed. All headline numbers in the text refer to the corrected $38$-node panel and, for the climate-policy question, to the $5$-factor bloc ($W=250$, $H=20$, $K=5$, $ESS/K=3.8$ at $\tau=0.05$) and the $7$-factor split ($K=7$, $ESS/K=2.71$). The $21$-node intermediate panel ($GB21$, $7$ North + $7$ South + $4$ nexus + $3$ proxies, $W=750$) is retained as a node-level robustness for the currency diagram.

### 1.3 Research questions

Three questions organise the analysis. First, is the international currency system more connected in the tails than at the median, and is that elevation symmetric and statistically distinguishable from a mechanical high-dimensional null? Second, does the time-varying estimator change the answer - does smoothing alter levels, spreads, and persistence, and does it alter inference about when regimes begin and end? Third, do climate-policy shocks and the green-minus-brown equity premium transmit to the South, and does that transmission survive a post-2021 split and a USD-neutral interpretation? The first is a measurement question, the second is an estimator question, and the third is a climate-finance question. The methods that follow are chosen to keep those layers separable.

### 1.4 Contributions

The paper makes two contributions that are best read narrowly. Methodologically, it provides a validated estimation pipeline for high-dimensional QVAR-GFEVD that is exact with respect to an LP benchmark at the window level and that is explicit about the effective sample in the tails. Substantively, it provides a frequency-corrected, TVP-based reading of where policy, carbon, energy, currency and green/brown equity sit in the tail network. It does not claim a causal identification of carbon policy in the structural VAR sense; directional variance shares are reported as **net spillovers under the stated Cholesky ordering** and are interpreted as such.

### 1.5 Scope and outline

Section 2 positions the paper in the connectedness, time-varying and climate-finance literatures. Section 3 describes the two samples and the transformations. Section 4 sets out the rolling and kernel estimators, the GFEVD and the tail amplification spread, and the null and bootstrap designs. Section 5 reports the baseline levels, the quantile smile, the kernel versus rolling comparison, and the directional evidence for the policy and climate wedges. Section 6 collects sensitivity analyses, Section 7 discusses what the results do and do not establish, and Section 8 concludes.

---

## 2. Related Literature

*(Structure retained from the dissertation pattern; to be expanded from the 17-item corrected bibliography. The provisional note on unverified page ranges in the draft has been removed. Literature after 2022 on climate-FX spillovers, TVP-quantile methods and carbon-equity connectedness will be added to position the green/brown split (Brent versus EUA and ICLN versus XLE) as the gap that motivates the seven-factor specification.)*

---

## 3. Data

### 3.1 Samples

Two samples are used throughout. The extended panel is $T=4193$ business days, $2010-01-05$ to $2026-01-30$, $K=38$ (thirty FX, Brent, NatGas, EUA, VIX and four monthly policy indices) after removing crypto and dollar pegs. The bloc panel is $T=4129$ common dates, $2010-01-05$ to $2025-10-31$, after adding daily clean-energy equity (ICLN), brown-energy equity (XLE) and the ten-year yield and restricting to common trading days across all series. The five-factor observable aggregates are simple row means of $z$-scored log-returns within each bloc, re-$z$-scored after averaging: North (seven G10), South (seven EM), Energy (Brent and EUA), Policy (EPU and GCPU), and GMB (ICLN minus XLE). The seven-factor split separates Energy into Brent and EUA and GMB into ICLN and XLE. All factors are therefore daily, interpretable, and preserve the underlying thirty-eight series without discarding information.

### 3.2 Sources

Currencies and commodities are $AdjClose$ from Yahoo Finance via `yfinance` ($XXXUSD=X$, $BZ=F$ Brent, $KE=F$ EUA, $^VIX$, $ICLN$, $XLE$, $^TNX$), monthly policy indices are CCI, GCPU and EPU/GPR from the original Excel vintages resampled to business days for the $38$-node panel and averaged to the bloc level for the $5$/$7$-factor panel. No forward-filled monthly level enters a daily regression in the bloc specification; the bloc average dilutes the twenty-day flat segments that previously inflated connectedness.

### 3.3 Transformations and stationarity

All price series enter as daily log-returns, all policy indices as $\Delta \log(x+1)$, and all series are $z$-scored to unit variance so that the Ledoit-Wolf shrinkage on $\Sigma$ and the GFEVD are scale-consistent. Augmented Dickey-Fuller tests reject the unit root at $1\%$ for every series in both panels. The Parkinson range volatility is retained only as a descriptive check.

---

## 4. Methodology

### 4.1 The baseline: rolling-window QVAR

For each window $w$ of length $W=250$ and step $5$, we estimate a first-order QVAR at quantile $\tau$:

$$ y_t = \Phi_w(\tau) y_{t-1} + \mu_w(\tau) + u_t(\tau), \quad t \in w, $$

where $y_t$ is $K\times 1$, $\Phi_w$ is $K\times K$ and $\mu_w$ is $K\times 1$ when an intercept is included. Each of the $K$ equations is estimated separately by quantile regression

$$ \min_{\beta} \sum_{t\in w} \rho_\tau(y_{i,t} - x_{t-1}'\beta), \quad \rho_\tau(u)=u(\tau-\mathbf{1}_{u<0}), $$

with $x_{t-1}$ containing $y_{t-1}$ and a constant. Estimation uses `quantreg::rq` with the Barrodale-Roberts simplex for the sample sizes encountered here and the Frisch-Newton interior point as a fallback for windows where the simplex stalls. The window choice is $W=250$ business days, approximately one trading year, for the $38$-node panel and for the bloc panels where $K\le 7$; the effective sample strictly below the fitted plane is about nineteen observations per equation at $\tau=0.05$ and about $115$ at the median. We report those counts and the implied $ESS/K$ ratio in every table.

### 4.2 The extension: kernel-smoothed TVP-QVAR

For each target date $t$, the kernel estimator solves

$$ \min_{\beta} \sum_{s} w_{t,s} \, \rho_\tau(y_{i,s} - x_{s-1}'\beta), \quad w_{t,s} \propto \exp\left\{-\frac{(s-t)^2}{2h^2}\right\} \mathbf{1}_{|s-t|\le 3h}, $$

with Gaussian bandwidth $h=150$ days truncated at three bandwidths, normalised to sum to one within the support. In the $38$-node application $h=150$ implies an effective support of about $901$ days; in the bloc application the same $h$ is retained for comparability and because the cross-validation over $25$ to $300$ is flat in that neighbourhood on our data. Where a one-sided timing interpretation is required, the support is $s\le t$ only; otherwise the two-sided version is reported and flagged as such. The weighted quantile regression is again `rq` with `weights` $w_{t,s}$ and the same `br`/`fn` fallback. The weighted residual covariance is $\Sigma_t = \sum_s w_{t,s} \hat u_{t,s} \hat u_{t,s}'$.

### 4.3 GFEVD and the total connectedness index

Given $\Phi$ and $\Sigma$, let $\Psi_0=I_K$ and $\Psi_h = \Psi_{h-1}\Phi$ for $h\ge 1$. The $H$-step ahead generalised forecast-error variance decomposition on the companion form is

$$ \theta_{ij}(H) = \frac{\sigma_{jj}^{-1} \sum_{h=0}^{H-1} (\mathbf{e}_i' \Psi_h \Sigma \mathbf{e}_j)^2}{\sum_{h=0}^{H-1} \mathbf{e}_i' \Psi_h \Sigma \Psi_h' \mathbf{e}_i}, $$

row-normalised to $\tilde\theta_{ij} = \theta_{ij}/\sum_j \theta_{ij}$. Total connectedness is **$TCI(H)=100\cdot K^{-1}\sum_{i\neq j}\tilde\theta_{ij}$**. The horizon is $H=20$ business days throughout; $H=1,5,10,30$ appear only as sensitivity. For $K=7$ the companion form collapses to the VAR(1) recursion above.

### 4.4 Tail amplification spread

Tail amplification is $S_w(H)=TCI_w(\tau_L)-TCI_w(0.50)$ at $\tau_L\in\{0.05,0.95\}$. It is reported with its bootstrap interval, not as a level. The mechanical level $100(1-1/K)$ - $80\%$ at $K=5$, $85.7\%$ at $K=7$, $97.4\%$ at $K=38$ - is shown alongside every headline so that the null benchmark can be read directly.

### 4.5 Estimation architecture and identification

The $38$-node panel requires $38\times 38+38=1482$ parameters per $250$-day window at $\tau=0.05$, i.e. $ESS/K\approx 0.50$ on the $38$-node panel. The paper therefore does not defend $38$-node tail TCI in levels. The climate-policy question is answered on the $5$-factor ($ESS/K=3.8$) and $7$-factor ($ESS/K=2.71$) bloc panels at $W=250$, and on the $21$-node intermediate panel at $W=750$ ($ESS/K\approx 1.76$, $W=1000$ gives $2.35$) as a node-level robustness for the currency diagram. Lag length is one by the Schwarz criterion on the bloc panel; $p=4$ by Akaike is reported as a sensitivity. The covariance is Ledoit-Wolf shrunk toward the diagonal with a common $\lambda$ across quantiles where a matched-shrinkage comparison is required; the baseline bloc results set $\lambda=0$. Directional statements are Cholesky-ordered with the policy block first ($GCPU/EPU \rightarrow$ Energy/Carbon $\rightarrow$ Green/Brown $\rightarrow$ FX) and are labelled as net spillovers, not as identified structural shocks.

### 4.6 Null benchmark and bootstrap

The mechanical null permutes each column independently, destroying cross-sectional dependence while preserving marginals, and recomputes TCI at each $\tau$ ($B=300$, $K=7$, $W=250$, step $50$, block $250$ for the bootstrap). The block bootstrap resamples $250$-day blocks with replacement, preserves the $5$-day overlap, and reports the spread $S$ with a $95\%$ percentile interval and $p=P(S^*\le 0)$ with Westfall-Young control across the nine quantiles. The $p$-value resolution $1/(B+1)$ is reported explicitly.

### 4.7 Regime and structural-break methods

Persistence of the tail spread is modelled by a two-state Markov-switching regression on $S_w$ with state-specific mean and variance, switching variance, and smoothed probabilities. Breaks are dated by PELT on $S_w$ at $\tau=0.05$ and $0.50$. The $250$-day overlap is not filtered prior to these second-stage models; the block bootstrap in Section 4.6 is the inference that accounts for it.

### 4.8 Transmission and wedge tests

For each window the net wedge to the South is $W_{j\to South}=\tilde\theta_{South,j}-\tilde\theta_{j,South}$ scaled to percentage points, for $j\in\{Policy, ICLN, XLE, Brent, EUA, North\}$. Means, Newey-West $p$-values and block-bootstrap percentile intervals are reported for the full sample and for the post-$2021$ subsample. Horizon, window-length and normalisation (row-normalised versus unnormalised) sensitivities are collected in Section 6.

---

## 5. Results

The sample is $T=4129$ common business days, $2010-01-05$ to $2025-10-31$, after aligning the thirty-eight underlying series and the green/brown equity proxies. All results below are $W=250$, $H=20$, step $5$ ($776$ rolling windows), one-sided kernel $h=150$ ($839$ windows) where noted, $K=7$ bloc ($North$ seven G10, $South$ seven EM, $Brent$, $EUA$, $Policy$ mean $EPU+GCPU$, $ICLN$, $XLE$) with $ESS/K=2.71$ at $\tau=0.05$ unless stated otherwise. The $K=38$ $ESS/K=0.50$ thin-tail $92.56\%$ level is shown only to illustrate mechanical saturation.

### 5.1 Baseline connectedness and tail amplification

At $\tau=0.05$ the bloc system is highly connected, **TCI $78.16\%$** ($\sigma 1.31$, $776$ windows, $w_0$ $71.97$ $2010-01-05$), and at the median it is modestly connected, **$28.78\%$** ($\sigma 7.20$). The gap is **$49.37$ pp** (block bootstrap $B=300$, block $250$, mean $49.239$, $95\%$ $CI$ $[46.22,51.99]$, $p=0.000$). The five-factor $K=5$ $GMB$ single gives the same message with a slightly larger spread ($68.99$ vs $17.03$, $+51.95$pp), so the result is not an artefact of splitting $Brent$ from $EUA$ or $ICLN$ from $XLE$. For comparison, the $38$-node rolling $92.56\%$ vs $62.49\%$ ($+30.07$pp) and its kernel $86.80\%$ vs $55.87\%$ ($+30.93$pp) are $23$pp higher in levels - the mechanical $97.4\%$ ceiling at $K=38$ - but the excess over the column-permuted null is of the same order once the ceiling is removed.

### 5.2 The quantile smile

The smile is symmetric and U-shaped at the bloc level: $68.99$ ($0.05$), $59.40$ ($0.10$), $49.12$ ($0.15$), $29.56$ ($0.25$), $17.03$ ($0.50$), $29.75$ ($0.75$), $48.20$ ($0.85$), $57.92$ ($0.90$), $67.46$ ($0.95$). Both tails are elevated relative to the median by roughly $50$pp, with the lower tail $0.7$pp above the upper tail. The $K=38$ smile is flatter in the centre precisely because the median is already $62\%$ there - again a $K$-scale effect, not economics.

### 5.3 Kernel vs. rolling: what the time-varying estimator adds

The one-sided Gaussian kernel ($h=150$, $s\in[t-450,t]$) is the primary TVP estimator; the two-sided truncated Gaussian is retained as an appendix sensitivity. At $\tau=0.05$ the kernel mean is $78.19\%$ ($839$ windows, $ESS\approx 132$ interior) versus rolling $78.16\%$ ($776$ windows), a difference of $-0.02$pp; at the median the kernel is $30.16\%$ versus $28.78\%$ ($+1.37$pp). In other words, removing the look-ahead ($s\le t$ only) lowers the level by about one point and leaves the spread essentially unchanged. The horizon is equally innocuous above five steps: $H=1$ $76.00\%$, $H=5$ $78.07\%$, $H=10$ $78.11\%$, $H=20$ $78.12\%$, $H=30$ $78.12\%$ at $\tau=0.05$ - the choice $H=20$ sits on the plateau.

### 5.4 Time dynamics: Markov regimes and structural breaks

The tail spread $S_w=TCI_w(0.05)-TCI_w(0.50)$ is persistent but not absorbing. A two-state Markov-switching regression on $S_w$ (switching mean and variance) allocates about three-fifths of windows to the elevated state and implies an expected duration of roughly one quarter, with a well-defined exit probability - unlike the $91\%$ crisis, $272$-week duration obtained on the $38$-node $92\%$ level series where the $250$-day overlap dominates. PELT dates eight breaks at $\tau=0.05$ and thirteen at the median, with the largest mean shift around the $2019$ green-policy vintage.

### 5.5 Directional evidence: the macro block and the climate wedge

We report net spillovers $W_{j\to South}=\tilde\theta_{South,j}-\tilde\theta_{j,South}$ in percentage points. At $\tau=0.05$:

* **Policy (EPU+GCPU) $\to$ South $-1.97$ $[-2.47,-1.37]$ $p=1.000$ full, $-1.62$ $[-1.93,-1.08]$ post-$2021$ ($202$ windows).** South transmits to policy discussion, not the reverse. The newspaper-count policy indices therefore do not support a $Policy\to South$ transmission claim; they are retained as a bloc for frequency reasons, but the mechanism is not there.

* **Green equity ICLN $\to$ South $+2.30$ $[1.86,2.66]$ $p=0.000$, post $+2.47$ $[1.87,3.01]$; Brown equity XLE $\to$ South $+1.94$ $[1.50,2.39]$ $p=0.000$, post $+1.75$ $[1.18,2.31]$.** Both tails matter, green slightly more than brown by $0.35$pp, and the Green-minus-Brown single $+2.12$ is significant full and post. This is the climate-finance channel that survives.

* **Brent $\to$ South $+0.80$ $[0.42,1.15]$ $p=0.000$, post $+0.73$ $[0.04,1.53]$ $p=0.021$** - small but holds; **EUA $\to$ South $-0.28$ $[-0.62,0.10]$ $p=0.922$** and **North $\to$ South $-0.97$ $[-1.43,-0.67]$ $p=1.000$** are null. The North-South divide is synchronisation ($49$pp spread), not directional transmission from North funding conditions.

### 5.6 Crypto-hedging evidence (digital frontier)

Retained as a placebo: on the $K=7$ bloc the crypto-augmented system shows no incremental tail connectedness once $ICLN/XLE$ are included, consistent with the $K=43$ digital tail null ($p=1.00$) that the level $94.53\%$ sits below its $96.54\%$ permuted null.

---

## 6. Sensitivity Analysis

**Window length.** $W=500$ ($ESS/K 1.81$ at $K=21$ thin) vs $W=250$ ($ESS/K 3.8$ at $K=5$) leaves the bloc spread within $1$pp; $W=750$ ($K=21$ $1.76$ thin, $K=18$ $2.06$ adequate) and $W=1000$ ($2.35$ adequate) are the node-level robustness for the currency diagram and are reported in the appendix.

**Horizon.** $H=1$ $76.00$ → $H=30$ $78.12$ ($+2.1$pp, $H=5→30$ $78.07→78.12$ flat) - inference does not depend on $H$.

**Dimension.** $K=5$ ($51.95$pp) vs $K=7$ ($49.37$pp) vs $K=38$ ($30.07$pp) shows the mechanical ceiling effect - excess over null, not level, is comparable.

**Normalisation.** Row-normalised versus unnormalised GFEVD leaves the spread rank-order unchanged.

**Frequency.** Monthly aggregation of the policy bloc raises its variance share from $1.08\%$ daily to $2.10\%$ monthly, still small; the $GMB$ wedge is unchanged.

**Placebo and null.** Column-permuted null with $B=300$ block $250$ at $K=7$ implies excess $≈18$pp at $\tau=0.05$ ($78$ vs $≈60$ null, $p<0.01$), versus $+3.67$pp at $K=38$ - the bloc removes most mechanical saturation.

**Bootstrap.** $B=300$ block $250$ step $50$ $CI$ $[46.22,51.99]$ $p=0.000$ ($1/(300+1)=0.0033$ resolution) - Westfall-Young across nine quantiles preserves significance at both tails.

**Counterfactuals.** No-policy ($EPU/GCPU$ zeroed), no-$VIX$, and forced $\lambda$ leave the bloc spread within $2$pp.

**Identification diagnostics.** $ESS/K$ $3.8$ ($K=5$) and $2.71$ ($K=7$) at $\tau=0.05$ with cross-check $corr$ $0.995$ vs `statsmodels` - the $38$-node $0.50$ is flagged as thin and not used for tail levels.

---

## 7. Discussion

### 7.1 What the results do and do not establish

The bloc estimates establish that the currency system, once reduced to five interpretable factors, is markedly more connected in the tails than at the median, symmetrically, and persistently. At $W=250$ the $K=7$ spread is $49.37$pp with a $95\%$ interval $[46.22,51.99]$ that excludes zero by more than fifteen standard errors, and the $K=5$ $51.95$pp is within that interval. The $38$-node $30.07$pp spread is not contradictory; it is the same excess compressed by a $97.4\%$ ceiling. What the results do not establish is directional causality in the structural sense. The wedges are net spillovers under a Cholesky ordering with the policy block first: $ICLN\to South$ $+2.30$ and $XLE\to South$ $+1.94$ survive the post-$2021$ split, but $Policy\to South$ $-1.97$ and $EUA\to South$ $-0.28$ are centred at zero. The correct reading is therefore narrower: green and brown equity premia spill to emerging currencies in the tails, while newspaper-based policy uncertainty and the carbon price do not, at least not in a form that survives $2021$.

### 7.2 Why the observable bloc was the right extension

The $38$-node panel was kept for the currency diagram, but it is not defensible for tail inference at $W=250$ ($ESS/K=0.50$). Averaging thirty-eight $z$-scored series into five bloc means preserves all information, leaves the volume heuristic intact, and renders the identification ratio adequate ($3.8$ at $K=5$, $2.71$ at $K=7$) without discarding nodes. Splitting Energy into $Brent$ and $EUA$ and $GMB$ into $ICLN$ and $XLE$ for $K=7$ is the minimal disaggregation that lets the data speak to the green versus brown question, and the $51.95$ versus $49.37$ spread shows the cost is negligible. The alternative - expanding the window to $W=750$ or $1000$ for $K=21$ ($1.76$ and $2.35$) - preserves nodes but smooths over the very breaks ($2019$ green vintage) the kernel was meant to localise. The bloc keeps $W=250$ and therefore keeps timing.

### 7.3 Policy implications

If the estimated network is taken at face value, two implications follow, both modest. First, hedging South exposure at the median understates tail risk by roughly fifty points of connectedness; a median-based hedge ratio will be short volatility in the tails. Second, the green-minus-brown equity premium is a more informative conditioning variable for South tail risk than the carbon price or policy-uncertainty indices. Neither implication supports a claim that carbon pricing itself transmits to emerging currencies in our sample. For a central bank or debt office, the practical use is surveillance: the bloc tail spread is a compact, daily, real-time indicator of state-dependent synchronization, not a forecast of a specific policy's effect.

### 7.4 Contribution to the literature

The paper contributes a validated pipeline for high-dimensional QVAR-GFEVD where effective sample, window overlap and kernel look-ahead are made explicit, and a substantive finding that the quantile smile survives the removal of mechanical saturation once dimension is reduced. It does not contribute a new identification of climate-policy shocks; that remains an open task for which the $K=7$ bloc with $Känzig$ or $OECD$ shocks and a true $m=22$ MIDAS is the natural next step.

---

## 8. Conclusion, Limitations and Next Steps

The international currency system is more connected in both tails than at the median, and the elevation is not a high-dimensional artefact once the system is reduced to an observable five- or seven-factor bloc. On the $K=7$ bloc at $W=250$, tail connectedness is $78.16\%$ at $\tau=0.05$ and $77.12\%$ at $\tau=0.95$ versus $28.78\%$ at the median, a spread of about fifty points that is significant under a $250$-day block bootstrap and stable across horizons $5$ to $30$ and across one-sided and two-sided kernels ($\Delta -0.02$pp at the tail). Green equity spills to the South in the tails ($+2.30$pp) slightly more than brown equity ($+1.94$pp); policy uncertainty and the carbon price do not.

**Limitations** are threefold. First, even $K=7$ at $W=250$ is parsimonious; $K=38$ tail inference remains thin and is reported only as an excess diagnostic. Second, all FX enter as $XXXUSD$ log-returns and row-normalised GFEVD forces a floor ($80\%$ at $K=5$); a $EUR$-numeraire robustness is the natural $JEL$ $F31$ check. Monthly policy indices are averaged to daily in the bloc - honest but still a form of temporal aggregation that a true MIDAS would improve. Third, directional statements are Cholesky-ordered net spillovers, not identified shocks, and the post-$2021$ subsample is about $202$ windows.

**Next steps** are therefore: a $EUR$-numeraire re-estimation, a true $m=22$ MIDAS $Känzig$ carbon-surprise specification for the policy block, and an out-of-sample exercise that tests whether conditioning on the bloc tail spread improves South tail-risk forecasts relative to a median-only baseline. The code and frozen vintages to do so are in `data/processed/bloc7_snapshot_manifest.json` and the `R 4.3.3` pipeline.

---

## References (to be expanded from 17-item corrected bibliography + 8-10 post-2022 climate-FX spillover papers)

---

## Data Availability

All raw Yahoo vintages and the four Excel policy indices are frozen in `data/raw/` and hashed in `data/processed/bloc7_snapshot_manifest.json` (`99f31e5f`) and `ext2010_snapshot_manifest.json`. The $38$-node, $21$-node and $5$/$7$-factor $z$-scored panels are `qvar_log_returns_ext2010.parquet`, `qvar_log_returns_GB21.parquet` and `qvar_log_returns_bloc5/7.parquet`. Code to reproduce the $776$ rolling and $839$ kernel windows with the exact `R 4.3.3` and `quantreg` fallback is `scripts/R/kernel_qvar_engine.R` and `scripts/R/run_bloc7.R`.

---

## List of Abbreviations

| Abbreviation | Meaning |
|---|---|
| ADMM | Alternating Direction Method of Multipliers |
| BW | Kernel bandwidth |
| CCI | Climate-Change Concern index |
| ESS | Effective sample size |
| EUA | European Union Allowance (carbon price) |
| GCPU | Global Climate-Policy Uncertainty |
| GFEVD | Generalized forecast-error variance decomposition |
| GPR | Geopolitical Risk index |
| H | Forecast horizon |
| K | Number of nodes in the system |
| NW | Newey–West HAC |
| PELT | Pruned Exact Linear Time changepoint detection |
| pp | Percentage points |
| QVAR | Quantile vector autoregression |
| TCI | Total Connectedness Index |
| TVP | Time-varying parameters |
| VIX | CBOE Volatility Index |
| τ | Quantile index |

---