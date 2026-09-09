# [TITLE TBD]

## Abstract

We study whether connectedness among North–South foreign exchange, energy, carbon, policy uncertainty, and clean/conventional energy equity markets remains stable across the conditional return distribution or changes substantially in extreme conditional states. On a daily seven-factor system, total connectedness is 28.78% at the conditional median, 78.16% at τ=0.05 and 77.12% at τ=0.95, numerically similar within 1.04pp. The lower-tail minus median spread is 49.37 percentage points (95% CI [46.22,51.99] from dependence-preserving block resampling). The upper-tail spread is 48.33pp. The one-sided kernel gives 78.19% at τ=0.05 versus rolling 78.16%. Directional wedges show no evidence for positive North→South (-0.97 [-1.43,-0.67]) or Policy→South (-1.97 [-2.47,-1.37]) dominance; the estimated wedges are negative, with confidence intervals entirely below zero, indicating stronger reverse asymmetry in this specification. In contrast, clean-energy equity ICLN→South +2.30 [1.86,2.66], conventional-energy equity XLE→South +1.94 [1.50,2.39] and Brent→South +0.80 [0.42,1.15] exhibit positive directional connectedness toward South, with ICLN and XLE persisting post-2021. Carbon allowance EUA→South -0.28 [-0.62,0.10] shows no evidence for positive directional connectedness. The results indicate pronounced state-dependent synchronization that is similar across tails and highly stable under dependence-preserving resampling, but high system-wide connectedness does not imply uniform directional transmission; directional dependence is selective.

**Keywords:** quantile connectedness; state-dependent synchronization; time-varying connectedness; climate policy uncertainty; clean-energy equity; conventional-energy equity; carbon markets
**JEL:** C32, C58, F31, G15, Q54

---

## 1. Introduction

### 1.1 The empirical puzzle

At the conditional median, the seven-factor system appears moderately connected: total connectedness is 28.78% (K=7, W=250, 776 windows). In extreme conditional states the same system shows 78.16% at τ=0.05 and 77.12% at τ=0.95, with a lower-tail minus median spread of 49.37 percentage points and an upper-tail spread of 48.33pp, numerically similar within 1.04pp. The estimated lower-tail spread is highly stable under dependence-preserving block resampling (95% CI [46.22,51.99]). A central-state connectedness measure therefore substantially understates the degree of cross-market dependence observed in extreme states, by about fifty points on the TCI scale.

What makes this pattern puzzling rather than merely large is its shape. Dependence is modest around the conditional center and dramatically higher in both tails, and the two tails are numerically close. The question is whether that shape reflects a genuine change in the dependence architecture across the conditional distribution — and, if so, whether it reflects uniform directional transmission from a dominant source or something more selective. The estimates in this section cannot answer the second question; the directional decomposition later in Section 7 is designed for it, and its answer redirects the interpretation.

### 1.2 Why average connectedness is insufficient

A conventional conditional-mean VAR characterizes average conditional dynamics. The quantile specification instead allows the estimated dynamics — and therefore the resulting connectedness measure — to vary across the conditional distribution. That flexibility is the point of the exercise, but it carries a cost: the effective tail information per node declines as system dimension rises at fixed window length.

At W=250, the diagnostics record a mean below-plane count of 19.0 observations per window at K=38 (0.50 per node, verdict THIN), versus an extrapolated 2.71 per node at K=7 under the assumption of a comparable below-plane count — thin in absolute terms (a rough τ·ESS expectation gives about 1.8 tail observations per node), but materially greater than the thirty-eight-variable system. We report this effective-sample-per-node diagnostic throughout as a comparative design diagnostic, not as a threshold that certifies adequacy; no published threshold does that. The practical consequence is direct: at K=38 the equal-share benchmark implied by row normalization already stands at 97.37% (versus 85.71% at K=7), leaving almost no room to interpret the raw level without an empirical benchmark. The paper therefore treats the broad K=38 system as a diagnostic and uses the economically aggregated seven-factor system as the primary specification, reporting the column-permuted benchmark alongside every headline level.

### 1.3 Research questions

The primary question is whether the architecture of dependence changes in extreme conditional states. Two secondary questions follow. First, is the increase similar across adverse and favorable states — that is, does the upper tail resemble the lower tail? Second, does high system-wide connectedness imply uniform directional transmission from North or policy into emerging-market currencies, or is directional dependence selective? Empirically, this means estimating TCI(τ) across nine quantiles (0.05, 0.10, 0.15, 0.25, 0.50, 0.75, 0.85, 0.90, 0.95) and directional wedges W_{A→South} for six candidate transmitters.

### 1.4 Literature gap

Existing connectedness studies establish that dependence can vary across the conditional distribution (Ando et al. 2022, Chatziantoniou et al. 2021, Diebold-Yilmaz 2012-2014). What those studies leave room for — the problem this paper confronts — is a joint treatment of effective sample per node when the system is high-dimensional, the dimension dependence of the uniform-share benchmark (100(1−1/K)), real-time dating without future information (one-sided versus two-sided localization), and the distinction between system-wide synchronization and directional transmission within an energy-transition setting. Each of these has been noted separately; their joint consequence for interpreting tail connectedness has received less attention, and it is that joint consequence that determines whether a large tail estimate is economically informative.

### 1.5 Contributions

This paper makes three contributions. First, an empirical one: extreme-state synchronization is dramatically higher than central-state connectedness — 78.16% at τ=0.05 and 77.12% at τ=0.95 against 28.78% at the median — and approximately symmetric across the two tails in a descriptive sense. Second, a measurement one: tail connectedness must be interpreted jointly with effective sample per node, system dimension, the uniform-share benchmark implied by row normalization, and a dependence-destroying empirical benchmark. The economically aggregated seven-factor system reports the uniform-share benchmark (85.71%) and the effective-sample-per-node diagnostic (≈2.7 below-plane observations per node, extrapolated — materially better conditioned than K=38, not well-powered in an absolute sense) explicitly, while in the broader thirty-eight-variable system (benchmark 97.37%, 0.50 per node, verdict THIN) the raw level of 92.56 is difficult to interpret in isolation without the empirical benchmark. Third, an interpretive one: high system-wide connectedness does not imply a single directional source — the lower-tail directional structure is selective, with positive ICLN/XLE/Brent wedges and no evidence for positive North/Policy/EUA dominance in the tested specification. Practically, the one-sided estimates can be computed using only contemporaneously available and historical observations — a potential monitoring use we discuss without claiming forecasting ability the design does not test.

### 1.6 Main findings

System-wide connectedness is 28.78% at the conditional median, 78.16% at the lower tail and 77.12% at the upper tail — remarkably similar numerically across tails — with a lower-tail spread of 49.37pp that is highly stable under block resampling (95% CI [46.22,51.99]; fewer than 1 in 301 resamples produced a non-positive spread). The one-sided kernel estimate (78.19%) essentially coincides with the rolling estimate (78.16%), and estimates are flat from H=5 through H=30, so neither real-time dating nor the H=20 horizon drives the finding. Directionally, clean-energy equity (ICLN, +2.30) and conventional-energy equity (XLE, +1.94) and Brent (+0.80) exhibit positive directional connectedness toward South, while the estimated North (−0.97) and Policy (−1.97) wedges are negative, with confidence intervals entirely below zero — providing no evidence for positive directional dominance in the hypothesized directions and indicating stronger reverse asymmetry in this specification. Carbon allowance exposure (EUA, −0.28) shows no evidence for positive directional connectedness.

### 1.7 Practical relevance

A central-state connectedness measure substantially understates extreme-state dependence — by about fifty points on the TCI scale — with potential implications for stress testing and systemic-risk monitoring. Because the one-sided estimates coincide with the rolling ones and the horizon profile is flat, the statistic can be computed using only contemporaneously available and historical observations — that is, using information through the evaluation-day close, computable after the close on day t for a day-t+1-ahead decomposition. We do not claim it works as a real-time monitoring indicator in any applied sense — that is an application proposition the design does not test — nor an actual portfolio consequence: no hedging or forecasting exercise is performed, so any use beyond monitoring remains a hypothesis for further work.

---

## 2. Literature and Conceptual Background

### 2.1 Financial integration and connectedness
The Diebold-Yilmaz framework made system-wide connectedness measurable at the conditional mean: an order-invariant generalized forecast-error variance decomposition, row-normalized so that each variable's forecast-error variance shares sum to one, aggregated into a single total connectedness index. Subsequent work extended the apparatus while retaining the mean focus. For our purposes, the relevant feature of this literature is not any single estimate but the measurement logic itself — variance shares that must sum to one mechanically bound the resulting index, a property Section 5.6 makes explicit.

### 2.2 Emerging-market exposure to global financial conditions
A parallel literature studies emerging-market currencies as receivers of global financial conditions, with developed-market currencies as the candidate transmitters. We follow that structure by aggregating seven G10 crosses into a North developed-market FX bloc and seven emerging crosses into a South receiver bloc. The blocs are economically motivated — they map directly onto the North-to-South financial-conditions direction the literature emphasizes — and the directional wedges in Section 7 test, rather than assume, whether that hypothesized direction holds in the tails.

### 2.3 Energy and commodity channels
Energy enters through two distinct exposures that the literature treats differently: physical crude-oil prices (Brent), which matter for commodity-exporting South currencies such as BRL, ZAR, and MXN, and conventional-energy equity (XLE), which prices the same sector through listed firms. Keeping them separate matters because a commodity-cost channel and an equity-repricing channel need not behave alike in extreme states; the estimates allow them to differ, and they do.

### 2.4 Climate-transition and carbon-market channels
Climate-transition channels enter through the carbon allowance price (EUA, a regulatory price), clean-energy equity (ICLN, a market exposure to transition opportunity), and newspaper-based policy uncertainty (EPU and GCPU). Pastor et al.'s Green-Minus-Brown logic motivates contrasting clean against conventional energy equity. Identified-shock designs such as Känzig (2021), who identifies an oil-supply news shock from high-frequency moves around OPEC announcements, represent the kind of structural identification this paper does not attempt: Brent enters here as an observed market price and the Policy factor as an uncertainty exposure, not as externally identified structural shocks. That distinction — observed market exposure versus identified structural shock — is the boundary of what the wedge estimates can support, and Section 9.6 states the limitation directly.

### 2.5 Distributional/state-dependent connectedness
Ando et al. (2022) and Chatziantoniou et al. (2021) extended connectedness to quantiles and documented that tail connectedness exceeds median connectedness. Those results establish the phenomenon this paper investigates. What they leave room for — and what Sections 5–6 supply — is an explicit accounting of effective sample per node, of the dimension-dependent uniform-share benchmark that makes high-K raw levels difficult to interpret in isolation, and of real-time dating without future information.

### 2.6 Research gap
The resulting gap is a joint one. The literature has established that dependence can vary across the conditional distribution, but it has given less attention to the combined problem of measuring that variation with adequate effective sample, interpreting a bounded statistic whose uniform-share benchmark moves with dimension, dating it in real time, and distinguishing system-wide synchronization from directional transmission. Each element exists somewhere in the literature; their joint consequence for whether a large tail estimate is economically informative is what remains difficult to judge, and it is that judgment this paper tries to make rigorous. We bring these measurement issues together in a single empirical design and show why they matter for interpreting the observed tail estimates.

---

## 3. Conceptual Framework

### 3.1 Central-state dependence
Around the conditional median (τ=0.50), estimated system-wide connectedness is 28.78%. We interpret this as the system's ordinary-integration regime: cross-market forecast-error dependence exists but leaves considerable segmentation, in the sense that own-variable shares dominate the decomposition. This is a description of the estimate, not a structural claim about market integration.

### 3.2 Extreme-state synchronization
In extreme conditional states (τ=0.05 and τ=0.95), estimated connectedness rises to 78.16% and 77.12% — dramatically higher system-wide connectedness than at the center. The two tail estimates are remarkably similar numerically (within 1.04pp), which we describe as a descriptively symmetric U-shaped profile; no formal symmetry test is performed, so symmetry itself remains a hypothesis. We interpret the elevation as extreme-state synchronization: a state in which forecast errors comove broadly rather than segment by market.

### 3.3 System-wide connectedness versus directional transmission
Total connectedness answers how interconnected the system is in a given conditional state. The directional wedge, W_{A→South} = θ_{South,A} − θ_{A,South}, answers the different question of whether dependence is asymmetric in a particular direction. High values of the first do not logically imply large values of the second: an entire system can become highly synchronized with no single source dominating any particular receiver. That logical independence is the paper's central conceptual distinction, and it is introduced here precisely so the directional results cannot be misread as a corollary of the smile. The four objects this requires keeping distinct — system-wide connectedness, directional asymmetry, the empirical dependence benchmark, and the uniform-share benchmark — are collected in the conceptual schematic below.

![Conceptual schematic: four distinct objects](results/publication_main/FigS_schematic.png)

### 3.4 Expected transmission channels
Ex ante, the natural candidates were North funding conditions and policy uncertainty spilling toward South. The estimates do not support positive dominance in either hypothesized direction; both wedges are negative with confidence intervals entirely below zero, indicating stronger reverse asymmetry in this specification. What does show positive directional connectedness toward South is clean-energy equity (+2.30, persisting at +2.47 post-2021), conventional-energy equity (+1.94, +1.75 post-2021), and Brent (+0.80) — while carbon allowance exposure shows none (−0.28). These directional patterns are order-invariant net spillover estimates from the generalized decomposition, not identified structural effects.

### 3.5 Empirical propositions
Four empirical propositions organize the analysis. P1 (state dependence): connectedness is not constant across the conditional distribution. P2 (tail similarity): extreme-state estimates are numerically similar across tails — a descriptive proposition, since no formal equality test is performed. P3 (synchronization versus transmission): high system-wide connectedness does not imply uniform North- or Policy-to-South transmission. P4 (selective channels): within the lower-tail synchronized state (τ=0.05), clean-energy, conventional-energy, and crude-oil exposures exhibit positive directional connectedness toward South. P1–P2 concern the smile; P3–P4 concern what the smile does and does not mean directionally.

---

## 4. Data and System Construction

### 4.1 North FX bloc
The North bloc is the row mean of seven G10 log-returns (EUR, GBP, JPY, AUD, CAD, CHF, SEK), each z-scored before averaging and the average re-standardized afterward. These seven currencies were on one side of roughly 80% of global FX transactions in the 2022 BIS survey (EUR 30.5%, JPY 16.7%, GBP 12.9%, AUD 6.4%, CAD 6.2%, CHF 5.2%, SEK 2.2%), so the bloc mean is a liquid-market average, not an exotic selection. Its role in the system is the North developed-market FX bloc: the candidate source of North-to-South financial conditions. Whether it actually transmits in the tails is tested, not assumed. All fourteen FX series are Yahoo Finance {C}USD=X closes — US dollars per unit of foreign currency — log-returned without sign adjustment, so a positive return is foreign-currency appreciation against the dollar on every series and each bloc mean has a uniform economic direction. A common dollar move therefore shifts all constituents the same way; the dollar-denomination floor this imposes is stated in Limitations rather than assumed away.

### 4.2 South FX bloc
The South bloc is the row mean of seven emerging-market log-returns (BRL, MXN, ZAR, TRY, KRW, INR, PLN), constructed identically. It spans Latin America, EMEA, Asia, and emerging Europe by design, so that no single region drives the receiver side. Its role is the designated receiver in every directional wedge: each wedge asks whether a given source shows positive directional connectedness toward this bloc.

### 4.3 Brent
Brent is the log-return on front-month crude (BZ=F), z-scored. It represents physical crude-oil market exposure — the commodity-cost channel relevant to South exporters such as BRL, ZAR, and MXN. It is kept separate from energy equity precisely so a commodity channel need not behave like an equity channel.

### 4.4 EUA
EUA is the log-return on EU carbon allowances (KE=F), z-scored. It represents carbon-allowance market exposure — a regulatory price, not a measure of policy stringency or of transition investment itself. That distinction matters for interpretation: a null EUA wedge speaks against carbon-price connectedness, not against transition relevance in general.

### 4.5 Policy uncertainty
The Policy factor is the row mean of EPU and GCPU after Δlog(x+1) transformation, re-standardized. Both inputs are newspaper-based uncertainty indices, so the factor is included as an observed uncertainty exposure, not as a daily structural policy-shock process. Averaging two monthly series into one daily factor dilutes — but does not eliminate — the twenty-day forward-fill artifact created by resampling monthly indices to business days: an artificially repeated monthly value enters the daily system as though it were twenty independently observed daily readings, and no relabeling removes that measurement weakness. The factor is therefore the least cleanly measured node in the system — less clean than Brent, EUA, ICLN, or XLE — and Section 9.7 states this limitation directly alongside the mixed-frequency treatment that would be needed to resolve it.

### 4.6 ICLN
ICLN is the log-return on the Global Clean Energy ETF, z-scored. It represents clean-energy equity-market exposure — listed firms' market pricing of transition opportunity, with all the macro, financial, and sectoral components any equity index carries. It is not a pure structural green-transition shock, and we do not describe it as one.

### 4.7 XLE
XLE is the log-return on the Energy Select SPDR, z-scored. It represents conventional-energy equity-market exposure — the listed-firm counterpart to Brent. The ICLN-minus-XLE spread belongs to the five-factor robustness specification only; in the seven-factor primary system the two enter as separate nodes so that green and brown equity channels can differ, and they do.

### 4.8 Sample construction
The common sample is T=4,129 business days, 2010-01-05 to 2025-10-31: the intersection of trading calendars across all thirty-eight underlying series and the equity proxies, after aligning to business days (last observation), forward-filling at most one day, and dropping remaining gaps. Rolling estimation uses 776 windows (W=250, step 5); one-sided kernel estimation uses 839 evaluation dates over the same span.

### 4.9 Transformations and standardization
All price series enter as daily log-returns and all policy indices as Δlog(x+1), each z-scored to unit variance so that the covariance entering the decomposition is scale-consistent. Parkinson range volatility is retained only descriptively. Augmented Dickey-Fuller tests reject the unit root at 1% for every series. Bloc estimation standardizes within each estimation window; the difference from full-sample standardization is 0.02pp on the resulting TCI, so the choice does not drive any finding. All seven bloc factors are re-standardized after averaging.

**Table 1 — Factor construction (K=7).** Sample 2010-01-05–2025-10-31, T=4129 common dates; W=250, step 5, 776 windows; H=20, one lag, intercept.

| Factor | Construction | Role | Frequency | Standardization |
|---|---|---|---|---|
| North FX | Mean of 7 G10 log-returns (EUR, GBP, JPY, AUD, CAD, CHF, SEK), `{C}USD=X` | Candidate source | Daily | z-scored, re-standardized |
| South FX | Mean of 7 EM log-returns (BRL, MXN, ZAR, TRY, KRW, INR, PLN), `{C}USD=X` | Receiver | Daily | z-scored, re-standardized |
| Brent | `BZ=F` log-return | Transmitter | Daily | z-scored |
| EUA | `KE=F` log-return | Transmitter | Daily | z-scored |
| Policy | Mean of EPU, GCPU after Δlog(x+1) | Transmitter (weakest-measured) | Monthly → daily ffill | re-standardized |
| ICLN | Global Clean Energy ETF log-return | Transmitter | Daily | z-scored |
| XLE | Energy SPDR log-return | Transmitter | Daily | z-scored |

---

## 5. Quantile Connectedness Framework

### 5.1 Conditional quantile VAR
The system at each quantile is a first-order vector autoregression with quantile-specific coefficients: y_t = c(τ) + Φ(τ) y_{t-1} + ε_t(τ), with the equation-level conditional quantile restriction Q_τ(y_{i,t}|y_{t-1}) = c_i(τ) + φ_i(τ)′y_{t-1} for each i. That is, φ_i(τ) describes how yesterday's vector shifts variable i's conditional quantile — not the conditional mean, and not a multivariate vector quantile, since the K equations are estimated separately. The lag length is one throughout. The only formal lag selection on record is a least-squares mean-VAR on the full-sample thirty-eight-variable extended panel (T=4193), where the Schwarz criterion selects one lag, Akaike four, and Hannan-Quinn two. That selection is a mean-VAR result on the extended panel — not a quantile or bloc-panel criterion — so the basis is stated exactly: one lag is imposed across all quantiles and windows as a parsimonious baseline that keeps the rolling tail estimation feasible — the primary justification. It is consistent with, but not established by, the Schwarz-preferred order of the mean-VAR selection, which cannot determine the lag structure of a K=7 quantile VAR. Four lags remain a planned (not executed) sensitivity.

### 5.2 Quantile regression objective
Each row of Φ(τ) comes from a separate quantile regression. For equation i, β̂(τ) = argmin_β Σ_t ρ_τ(y_{i,t} − x_{t-1}'β) with the check function ρ_τ(u) = u(τ − 1_{u<0}) and first-order condition Σ_t x_{t-1} ψ_τ(y_{i,t} − x_{t-1}'β) = 0 for ψ_τ(u) = τ − 1_{u<0}. Here τ=0.05 indexes the lower-tail state of the conditional return distribution — the adverb matters: it is the fifth percentile of each variable's conditional distribution given yesterday, not a joint event in which all seven variables simultaneously occupy their fifth percentiles. The τ=0.95 object is defined symmetrically as the upper-tail conditional state.

### 5.3 QVAR representation
Φ(τ) is K×K with an intercept vector, estimated equation by equation at each window. The baseline uses one lag and an H=20 horizon; the horizon is examined in Section 8, while the one-lag structure is retained as a parsimonious baseline and remains a deferred sensitivity.

### 5.4 Moving-average representation
Iterating the VAR(1) gives the moving-average representation with Ψ_0 = I and Ψ_h = Ψ_{h-1}Φ for h ≥ 1, so that the h-step forecast error is a weighted sum of the intervening innovations with weights Ψ. This representation is exact for the estimated companion form; it inherits whatever misspecification the one-lag structure carries, which is why the lag sensitivity exists.

### 5.5 Generalized FEVD
The generalized forecast-error variance decomposition starts from the moving-average weights and the quantile-residual covariance Σ(τ): θ_{ij} = σ_{jj}^{−1} Σ_{h=0}^{H−1} (Ψ_h Σ)_{ij}² / Σ_{h=0}^{H−1} Ψ_{h,i·} Σ Ψ_{h,i·}′, where Ψ_{h,i·} is row i. The horizon H counts moving-average terms including the contemporaneous Ψ_0 = I, matching the implementation exactly (all five R scripts accumulate list entries 1..H holding Ψ_0..Ψ_{H−1}). The numerator captures the contribution of shocks associated with variable j to the H-term forecast-error variance of variable i; the denominator is i's total forecast-error variance. The second-moment matrix of the equation-wise quantile residuals is used as a dependence summary of the quantile fit rather than as a structural covariance matrix; the resulting generalized FEVD therefore measures forecast-error dependence rather than identified structural transmission. Σ(τ) is constructed directly from the equation-wise quantile residuals — unweighted crossprod(resid)/n_obs in the rolling specification, weight-weighted crossprod(resid, weights*resid) in the kernel — following the quantile-connectedness framework; no orthogonalization step enters at any point, which is what makes the decomposition order-invariant.

### 5.6 Row normalization
Each row of θ is normalized to sum to one, θ̃_{ij} = θ_{ij}/Σ_j θ_{ij}. Normalization is what makes cross-row comparison possible — and it is what makes raw levels dimension-dependent: the uniform-share value implied by equal allocation moves with K, as derived next.

### 5.7 Total connectedness index
Total connectedness is TCI(τ) = 100·K^{−1} Σ_{i≠j} θ̃_{ij}. When all K² shares are equal (1/K each, own share included), the sum over i≠j equals K(K−1)/K and TCI = 100(1−1/K): 80% at K=5, 85.71% at K=7, 97.37% at K=38. This value is a uniform-share benchmark implied by row normalization — not the mathematical maximum, which is 100 — and it moves mechanically with dimension. It is reported alongside every headline level for exactly that reason.

### 5.8 Dimension-dependent uniform-share benchmark
The benchmark disciplines the K=38 comparison: 92.56% against an equal-share benchmark of 97.37% makes the raw level difficult to interpret in isolation, while 78.16% against 85.71% remains readable alongside the empirical benchmark. Whether subtracting the benchmark — TCI minus 100(1−1/K) — is the right normalization is itself unresolved, so the paper reports a second, empirical benchmark instead: the column-permuted TCI that destroys cross-sectional dependence while preserving marginals (about 60 at K=7 versus 88.88 at K=38). The two objects answer different questions — what equal allocation would imply under row normalization versus what the data would show without dependence — and Section 6.7 keeps them separate.

### 5.9 Interpretation of τ
Throughout, τ=0.05 denotes connectedness conditional on the lower-tail state of the conditional return distribution, and τ=0.95 the upper-tail state. Neither denotes a joint percentile event for all seven variables, and neither is described as a joint crisis event.

---

## 6. Empirical Design

### 6.1 Rolling estimation
Rolling estimation fixes W=250 and steps forward 5 business days at a time, giving 776 windows over the common sample. Within each window, the seven equations are estimated by quantile regression with an intercept, exactly as in Section 5.2. The window length is a design decision: one trading year keeps timing tight at the cost of thinner tail information than a longer window would provide. A systematic window-length grid (W=500/750/1000) is deferred to future analysis and is not computed for the present manuscript; Section 8 examines the horizon, dimensionality, and persistence dimensions instead.

### 6.2 One-sided kernel estimation
One-sided kernel estimation replaces the hard window with Gaussian weights that decay with distance from the evaluation date and use only observations at or before it: w_{t,s} ∝ exp(−(s−t)²/2h²)·1_{s≤t, |s−t|≤3h} with h=150, normalized to sum to one. The weights enter the quantile objective directly (Σ_s w_{t,s} ρ_τ), so nearby past observations dominate the fit and distant ones fade smoothly. Effective sample is about 132 observations in the interior, versus 264 for the two-sided variant retained in the appendix — and the headline comparison is essentially unchanged either way (78.19% one-sided versus 78.16% rolling at the tail). The estimator, the weights, the effective sample, and the window count (839 evaluation dates versus 776 windows) all differ across specifications, so the closeness is reported as robustness of the phenomenon, not as an estimate of any bias. Timing convention: the one-sided estimate at t uses regressors through data[t] for Y=data[t+1], so it is computable after the close on day t. The one-sided result is a real-time feasibility check, not stronger statistical evidence: its effective tail information is thinner (≈0.9 per node), and the result is the stability of the point estimate despite the different weighting scheme.

### 6.3 Forecast horizon
The forecast horizon is H=20 throughout the main results, with H=1, 5, 10, and 30 examined as sensitivity. H=20 lies on a broad empirical plateau — estimates are essentially unchanged from H=5 through H=30 — and the headline tail levels are insensitive to the choice of horizon over that range.

### 6.4 Effective sample size diagnostic
Effective sample size is ESS = 1/Σw² for weighted estimation (ESS = n_obs = 249 for the uniform rolling window; about 132 in the interior for the one-sided kernel). ESS/K is reported in every table as an effective-sample-per-node diagnostic — not as proof of tail adequacy. At τ=0.05 the actual tail information is thinner than ESS/K alone suggests: a rough τ·ESS expectation gives about 12.5 below-plane observations per window overall, or roughly 1.8 per node at K=7 (about 0.9 per node for the one-sided kernel at ESS≈132), versus roughly 0.3 per node at K=38. The measured counterpart points the same way: the recorded diagnostics give a mean below-plane count of 19.0 per window at K=38 and W=250 (0.50 per node, verdict THIN), extrapolating to 2.71 per node at K=7 and 3.8 at K=5 under the assumption of a comparable below-plane count. Both the rough expectation and the recorded count agree that absolute tail information remains thin at every K — the paper's claim is comparative (bloc ≫ thirty-eight-variable system), and no published threshold certifies adequacy at any cutoff.

### 6.5 Directional wedges
The directional wedge for source A into South is W_{A→South} = θ_{South,A} − θ_{A,South}: the asymmetry between what South receives from A and what A receives from South. Inference is one-sided by construction — H0: E(W) ≤ 0 against E(W) > 0 — using block-bootstrapped means of the wedge time series (block length 50, B=1000, so an all-positive resample history corresponds to fewer than 1 in 1,001). A negative estimate with p=1.000 is therefore not a contradiction: p=1.000 states there is no evidence for positive dominance, while a confidence interval entirely below zero indicates stronger reverse asymmetry in this specification. All wedges are order-invariant net spillover estimates from the generalized decomposition — no Cholesky ordering enters the computation at any point, as verified across all five R scripts — and they are not identified structural effects.

Directional wedges are evaluated at the lower conditional tail, τ=0.05, using the same W=250, H=20 rolling specification as the headline smile: for each of the 776 windows the window GFEVD gives W_{A→South}, the reported estimate is the mean over windows, and inference comes from block-bootstrapping the resulting wedge time series (block length 50, B=1000, seed 42). The post-2021 split re-estimates the same mean over the 202 windows from 2021-01-01 onward.

### 6.6 Bootstrap stability
For the tail–median spread S = TCI_{0.05} − TCI_{0.50}, the paper resamples 250-day blocks with replacement from the observed sample and recomputes both tail and median connectedness on each resample, using a coarser evaluation grid for computational tractability (77 evaluation dates at step 50, versus 776 in the full run). What the blocks preserve is local serial dependence through resampling — not the five-day estimation overlap of the full grid. The percentile interval over S* is reported as a stability statement: the spread is highly stable under dependence-preserving resampling. With B=300, fewer than 1 in 301 resamples produced a non-positive spread; this is a resolution statement about the resampling history, not a null-centered hypothesis test, and it is reported as such.

### 6.7 Column-permutation benchmark
Separately, a column-permuted benchmark destroys cross-sectional dependence while preserving each series' marginal structure, then recomputes connectedness at each quantile (about 60 at K=7 versus 88.88 at K=38). The observed lower-tail levels sit about 18 points above that benchmark at K=7, versus 3.67 points at K=38. This is an empirical benchmark for what the data would show without contemporaneous dependence — a different object from both the uniform-share benchmark and the bootstrap stability interval, and the three are never interchanged.

### 6.8 Sensitivity design
System dimension and row normalization are examined in the present manuscript. Window length beyond the baseline W=250, alternative temporal treatment of the Policy factor, and EUR-numeraire re-estimation are flagged as further analyses and are not computed for the present manuscript.

---

## 7. Main Results

### 7.1 Extreme-state synchronization and the tail–median spread

Figure 1 shows a pronounced U-shaped connectedness profile: TCI falls from 78.16 at τ=0.05 to 28.78 at the conditional median before rising to 77.12 at τ=0.95. The corresponding nine-quantile estimates are reported in Table 2. The lower-tail–minus-median spread is 49.37pp (upper-tail 48.33pp), highly stable under dependence-preserving block resampling: mean 49.239, SD 1.51, 95% CI [46.22,51.99], with fewer than 1 in 301 resamples producing a non-positive spread (Figure 2). Estimation is at K=7, W=250, 776 windows throughout.

![Figure 1 — Connectedness smile](results/publication_main/Fig1_smile.png)

**Figure 1 — Connectedness smile.** Total connectedness is lowest near the conditional median and rises sharply toward both tails. The lower and upper tails are numerically close, but no formal symmetry test is performed. Bloc7, K=7, W=250, H=20.

**Table 2 — Nine-quantile TCI profile (K=7, W=250, H=20).** Tail similarity is descriptive; no formal equality test is performed.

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

![Figure 2 — Magnitude and stability](results/publication_main/Fig2_levels_spread.png)

**Figure 2 — Magnitude and stability.** (A) TCI at the median (28.78) and the two tails (78.16, 77.12). (B) Lower-tail–median spread: observed 49.37pp (dot) with 95% interval [46.22,51.99] from dependence-preserving block resampling (B=300, bootstrap mean 49.239); reported as resampling stability, not a null-centered test.

### 7.2 The shape of the smile across nine quantiles

Across the full quantile grid the profile is 78.16 (0.05), 71.62 (0.10), 63.64 (0.15), 45.89 (0.25), 28.78 (0.50), 46.82 (0.75), 63.19 (0.85), 70.58 (0.90), 77.12 (0.95): connectedness rises monotonically moving from the median toward either tail. The two tails are numerically close (78.16 vs 77.12, diff 1.04pp) — an order of magnitude smaller than the ~49pp elevation above the median. That closeness is described as a descriptively symmetric U-shaped profile, not as formal statistical equality: no test of TCI_{0.05} = TCI_{0.95} is performed.

### 7.3 Synchronization versus directional transmission

High system-wide connectedness (TCI 78.16) does not imply uniform directional dominance. The directional wedge W_{A→South}=θ_{South,A}-θ_{A,South} asks whether dependence is asymmetric in direction A→South, which is a different question from TCI. Figure 3 plots all six wedges.

### 7.4 Selective energy-market directional connectedness
At the lower tail (τ=0.05), ICLN→South exhibits positive directional connectedness +2.30 [1.86,2.66] (p<0.001, B=1000, fewer than 1/1001 non-positive, one-sided H0: ≤0) post +2.47 [1.87,3.01]; XLE→South +1.94 [1.50,2.39] p<0.001 (B=1000) post +1.75 [1.18,2.31]; Brent→South +0.80 [0.42,1.15] p<0.001 (B=1000) post +0.73 [0.04,1.53] p=0.021 - physical crude-oil market exhibits positive directional connectedness of smaller magnitude. The estimated Policy→South wedge is negative (-1.97 [-2.47,-1.37], one-sided H0:E(W)≤0 p=1.000, B=1000 block 50), with a confidence interval entirely below zero, providing no evidence for positive directional dominance in the hypothesized Policy→South direction. The negative Policy→South wedge indicates reverse asymmetry in the generalized decomposition, but that asymmetry may partly reflect the monthly-to-daily construction of the Policy factor; it therefore should not be interpreted as evidence of economically meaningful South-to-Policy transmission. The estimated North→South wedge is negative (-0.97 [-1.43,-0.67], one-sided H0:E(W)≤0 p=1.000), with a confidence interval entirely below zero, providing no evidence for positive directional dominance in the hypothesized North→South direction and indicating stronger reverse asymmetry in this specification. EUA→South -0.28 [-0.62,0.10] p=0.922 shows no evidence for positive.

![Figure 3 — Lower-tail directional wedges](results/publication_main/Fig3_wedges.png)

**Figure 3 — Lower-tail directional wedges, τ=0.05.** Wedge to South in percentage points with 95% block-bootstrap intervals (B=1000). The hollow marker (EUA) denotes an interval crossing zero. Order-invariant generalized FEVD; no Cholesky step.

**Table 3 — Lower-tail directional wedges (τ=0.05, W=250, H=20).** Wedge = window mean of θ_{South,A} − θ_{A,South} over 776 windows; CIs are percentile intervals over block-bootstrapped means. p is the share of non-positive resampled means (resolution 1/1001). Estimates displayed to two decimals by truncation; calculations use unrounded values.

| Source | Wedge (pp) | 95% CI | p (one-sided H0: ≤0) | Bootstrap |
|---|---:|---|---|---|
| ICLN | +2.30 | [1.86, 2.66] | <0.001 | B=1000, block 50 |
| XLE | +1.94 | [1.50, 2.39] | <0.001 | B=1000, block 50 |
| Brent | +0.80 | [0.42, 1.15] | <0.001 | B=1000, block 50 |
| North | −0.97 | [−1.43, −0.67] | 1.000 | B=1000, block 50 |
| Policy | −1.97 | [−2.47, −1.37] | 1.000 | B=1000, block 50 |
| EUA | −0.28 | [−0.62, 0.10] | 0.922 | B=1000, block 50 |

---

## 8. Validation and Robustness

### 8.1 One-sided estimation without future information

The estimated extreme-state synchronization is essentially unchanged when the estimator is restricted to observations available at or before the evaluation date. At the tail, the one-sided kernel gives 78.19 against rolling 78.16 (−0.02pp), on 839 evaluation dates versus 776 windows and an interior effective sample of about 132 versus 249. At the median the same comparison gives 30.16 versus 28.78 (+1.37pp): the median level moves somewhat under reweighting while the tail level does not, and both numbers are reported so the asymmetry is visible. Because the estimator, the weights, the effective sample, and the window count all differ across specifications, the closeness at the tail is read as robustness of the phenomenon — computable after the evaluation-day close — not as an estimate of any bias and not as evidence about what causes the level.

### 8.2 Forecast-horizon stability

The horizon grid is H=1: 76.00, H=5: 78.07, H=10: 78.11, H=20: 78.16, H=30: 78.12 — flat from H=5 onward. The headline tail levels are insensitive to the choice of horizon over H=5–30, which is where H=20 sits; the one-day response (76.00) is lower, so the plateau claim starts at H=5, not H=1. The grid covers headline levels only: it does not re-establish the tail–median spread at each horizon.

![Figure 5 — Robustness](results/publication_main/Fig5_robustness.png)

**Figure 5 — Robustness.** (A) Rolling vs one-sided localization at τ=0.05 and τ=0.50. (B) Horizon grid H=1…30. The grid covers headline tail levels; it does not test the tail–median spread at each horizon.

### 8.3 System dimension and the column-permuted benchmark

Raw tail levels rise with dimension — 68.99 at K=5 (spread 51.95pp), 78.16 at K=7 (spread 49.37pp), 92.56 at K=38 (spread 30.07pp) — but the interpretation of the raw level is dimension-dependent, while the excess over the empirical benchmark is comparable in structure. The column-permuted benchmark, which destroys cross-sectional dependence while preserving each series' marginal structure, gives about 60 at K=7 against 88.88 at K=38. The observed-minus-benchmark gap is therefore about 18 points at K=7 versus 3.67 points at K=38: at K=38 the raw level of 92.56 sits against an equal-share benchmark of 97.37% and is difficult to interpret in isolation, while at K=7 the level remains readable alongside the empirical benchmark. The uniform-share benchmark, the permutation benchmark, and the bootstrap stability interval answer three different questions — equal allocation under row normalization, dependence-free data, resampling stability — and are never interchanged.

![Figure 4 — Observed TCI and dimension-specific benchmarks](results/publication_main/Fig4_dimension.png)

**Figure 4 — Observed TCI and dimension-specific benchmarks.** Observed lower-tail TCI with the column-permuted benchmark (available for K=7 and K=38 only) and the dimension-specific uniform-share benchmark. K=5 permutation: not computed. Raw levels rise with K; the observed-minus-permuted gap (≈18pp at K=7 vs 3.67pp at K=38) does not.

**Table 4 — Robustness and dimensionality.** (a) Localization and horizon (tail τ=0.05; median τ=0.50). (b) Dimensionality (lower-tail TCI).

| Specification | τ=0.05 | τ=0.50 |
|---|---:|---:|
| Rolling W=250 | 78.16 | 28.78 |
| One-sided kernel h=150 | 78.19 | 30.16 |

| H | 1 | 5 | 10 | 20 | 30 |
|---|---:|---:|---:|---:|---:|
| TCI τ=0.05 | 76.00 | 78.07 | 78.11 | 78.16 | 78.12 |

| System | Observed | Column-permuted | Uniform-share benchmark |
|---|---:|---:|---:|
| K=5 | 68.99 | Not computed | 80.00 |
| K=7 | 78.16 | ≈60 | 85.71 |
| K=38 | 92.56 | 88.88 | 97.37 |

### 8.4 Post-2021 evidence

Re-estimated over the 202 windows from 2021-01-01 onward, the lower-tail (τ=0.05) directional pattern is unchanged in kind: ICLN→South +2.47 [1.87,3.01] against +2.30 full-sample, XLE→South +1.75 [1.18,2.31] against +1.94, Brent→South +0.73 [0.04,1.53] against +0.80, while North and Policy remain without evidence for positive dominance. The positive directional estimates persist in the post-2021 subsample; with 202 windows against 776, the subsample is read as persistence, not as a structural-break test.

**Table 5 — Post-2021 directional persistence (τ=0.05, 202 windows from 2021-01-01).** Post CIs from the same B=1000 block-50 procedure on the subsample wedge series. Displayed estimates and confidence limits are truncated to two decimals; calculations use unrounded values. Differences computed from displayed values. Policy estimates should be interpreted subject to the monthly-to-daily construction described in §4.5 and §7.4.

| Source | Full (776) | Post-2021 (202) | Difference (post − full) | Post 95% CI |
|---|---:|---:|---:|---|
| ICLN | +2.30 | +2.47 | +0.17 | [1.87, 3.01] |
| XLE | +1.94 | +1.75 | −0.19 | [1.18, 2.31] |
| Brent | +0.80 | +0.73 | −0.07 | [0.04, 1.53] |
| North | −0.97 | −0.22 | +0.75 | [−0.78, −0.02] |
| Policy | −1.97 | −1.62 | +0.35 | [−1.93, −1.08] |
| EUA | −0.28 | −0.31 | −0.03 | [−0.79, 0.20] |

### 8.5 Dependence-preserving bootstrap stability

The dependence-preserving bootstrap uses 300 resamples with 250-day blocks and a step-50 evaluation grid. The resulting tail–median spread has mean 49.239 and standard deviation 1.51 percentage points, with a percentile 95% interval of [46.22,51.99]. Fewer than one of the 301 recorded bootstrap draws produced a non-positive spread. We report this as evidence of resampling stability rather than as a null-centered hypothesis test.

---

## 9. Economic Interpretation and Discussion

### 9.1 What extreme-state synchronization means

Lower cross-market dependence at the conditional median (TCI≈28.8) contrasts with extreme-state synchronization (TCI≈77–78): the dependence architecture changes substantially across the conditional distribution. That contrast is a measurement statement about forecast-error dependence at different quantiles — it establishes that average-state estimates understate extreme-state dependence, not why synchronization rises in the tails.

### 9.2 Why the observed symmetry matters

Both adverse (τ=0.05) and favorable (τ=0.95) extremes generate synchronized behavior: the empirical pattern 78.16≈77.12 indicates that the observed elevation is not confined to the lower conditional tail. As developed in §7.2, the 1.04pp gap is an order of magnitude smaller than the ~49pp elevation — a descriptive comparison, not a tested equality — so the interesting economic fact is the two-sided elevation itself rather than either tail alone.

### 9.3 Why high TCI does not imply one dominant transmitter

High system-wide synchronization does not imply a dominant directional source. The lower-tail (τ=0.05) wedges show selective direction: clean-energy equity, conventional-energy equity, and Brent exhibit positive directional connectedness toward South, while North, Policy, and EUA show no evidence for positive dominance. System-wide elevation and directional concentration are logically independent outcomes, and here they point in different directions.

### 9.4 Energy and transition-market implications

Clean-energy equity-market exposure (ICLN) +2.30 [1.86,2.66] p<0.001 (B=1000) and conventional-energy equity-market exposure (XLE) +1.94 [1.50,2.39] p<0.001 (B=1000) exhibit positive directional connectedness toward South. Within this specification, the estimated ICLN→South directional connectedness is larger than the estimated EUA→South wedge -0.28 [-0.62,0.10] p=0.922. That ordering is specification-dependent — it does not establish that clean-energy equity markets are intrinsically more informative about transition dynamics than carbon prices.

### 9.5 Implications for emerging-market risk monitoring

A central-state connectedness measure (28.78) substantially understates the degree of cross-market dependence observed in extreme states (77-78) by about fifty points of the TCI scale. This pattern has potential implications for stress testing, hedge design, and risk monitoring. The statistic can be computed on contemporaneously available and historical observations only (78.19 one-sided, horizon-stable); monitoring use beyond that computation is a hypothesis, not a tested application, and no hedging claim is made without a portfolio experiment.

### 9.6 What the evidence does not establish

The analysis does not identify a causal effect from North FX or policy uncertainty to South FX. It does not provide a EUR-numeraire robustness check, a mixed-frequency mapping of an externally identified shock series, or any out-of-sample evaluation. Each of these is a genuinely future analysis, and the corresponding claims are absent from §§7–8 by design rather than by oversight.

### 9.7 Limitations

What the design identifies is conditional forecast-error dependence across quantiles, and its directional asymmetries under the stated specification. What it does not identify is structural causality: all directional statements are order-invariant generalized net spillovers. The seven-factor aggregation buys tail information per node at the cost of within-bloc heterogeneity; absolute tail information remains thin (2.71 per node at K=7) and the 202-window post-2021 subsample limits what persistence can show. All FX enter in US-dollar denomination, so a common-dollar floor conditions the bloc means. The Policy factor — monthly newspaper indices carried forward across business days — is the weakest-measured node, with the interpretive consequence developed in §7.4. Resolving these weaknesses would require a EUR-numeraire re-estimation, a mixed-frequency mapping of an externally identified shock series for the Policy node, a formal symmetry test, and a null-centered bootstrap for the spread; each is future work, and the corresponding claims are absent from §§7–8 by design.

---

## 10. Conclusion

On a daily seven-factor system, total connectedness is 28.78% at the conditional median against 78.16% at τ=0.05 and 77.12% at τ=0.95: a lower-tail–median spread of 49.37pp that is highly stable under dependence-preserving block resampling (mean 49.239, SD 1.51, 95% CI [46.22,51.99], fewer than 1 in 301 resamples non-positive). The two tails are numerically close (1.04pp apart, an order of magnitude smaller than the elevation), a descriptive similarity that is not formally tested. The headline tail levels are insensitive to the horizon over H=5–30 and essentially unchanged under one-sided estimation (78.19 vs 78.16).

That system-wide elevation does not concentrate in a single direction. At the lower tail (τ=0.05), clean-energy equity (ICLN +2.30 [1.86,2.66]), conventional-energy equity (XLE +1.94 [1.50,2.39]), and Brent (+0.80 [0.42,1.15]) exhibit positive directional connectedness toward South, persisting in the post-2021 subsample, while the North (−0.97) and Policy (−1.97) wedges show no evidence for positive dominance and carbon allowances (−0.28) show none. The Policy result is qualified by its measurement: the weakest-measured node, built from monthly indices carried forward across business days, cannot support claims about policy transmission in either direction.

Methodologically, the paper's lesson is that raw connectedness levels cannot be read without their measurement context: the uniform-share benchmark moves with dimension (85.71% at K=7 versus 97.37% at K=38), effective tail information per node is thin at every K and only comparatively better in the bloc system, and the statistic is computable on information through the evaluation-day close without being a tested monitoring tool. The natural research agenda follows directly: a EUR-numeraire re-estimation to address dollar denomination, a mixed-frequency mapping of an externally identified shock series for the Policy node, a formal symmetry test, and a null-centered bootstrap for the spread.

---

## Appendix

![Figure A1 — Rolling TCI through time](results/publication_main/FigA1_tci_time.png)

**Figure A1 — Rolling TCI through time** at τ=0.05/0.50/0.95 (776 windows, step 5). Temporal visualization of the estimates in Table 2; not a test of whether synchronization is crisis-driven.

![Figure A2 — One-sided vs rolling through time](results/publication_main/FigA2_one_vs_rolling_time.png)

**Figure A2 — One-sided vs rolling TCI** at τ=0.05 through time. Evaluation grids differ (839 one-sided dates vs 776 rolling windows).

**Table A1 — Underlying 38-variable panel (groups).** Built by `src/22_build_extended_panel.py`.

| Group | Series | Source |
|---|---|---|
| G10 FX (10) | EUR, GBP, JPY, CHF, AUD, CAD, NZD, SEK, NOK, DKK log-returns | Yahoo `{C}USD=X` |
| EM FX (20) | INR, BRL, ZAR, IDR, MXN, TRY, CNY, SGD, KRW, TWD, MYR, THB, PHP, CLP, COP, PEN, HUF, PLN, CZK, ILS (pegs excluded) | Yahoo `{C}USD=X` |
| Energy | Brent, NatGas log-returns | `BZ=F`, `NG=F` |
| Carbon/vol | EUA log-return, VIX | `KE=F`, `^VIX` |
| Policy (monthly) | CCI, GCPU, EPU, GPR, Δlog(x+1) | Excel vintages |

**Table A2 — Stationarity.** ADF tests on all 38 extended-panel log-returns (`results/adf_test_ext2010_log_returns.csv`): unit root rejected at 5% for 38/38 series (maximum reported p-value < 0.001, N≈4190). Bloc7 factors are cross-sectional means of stationary inputs.

**Table A7 — Numerical reproducibility audit.** Display convention: two decimals by truncation; calculations use unrounded values.

| Object | Code | K/W/H/τ | Headline | Output file |
|---|---|---|---|---|
| Smile 9 taus | `scripts/R/run_bloc7.R` | 7/250/20, 9 taus | 78.16/28.78/77.12 | `results/bloc7_bloc7_t*_h20.csv` |
| Wedges | `src/40_wedge_bloc7.R` | 7/250/20, τ=.05 | ICLN +2.30, Policy −1.97 | `results/wedge_bloc7_summary.csv` |
| Spread bootstrap | `src/38_bootstrap_bloc7.R` | B=300, block 250, step 50 | 49.239 [46.22,51.99] | `results/bootstrap_bloc7.csv` |
| Permutation null | `src/39_null_bloc7.R` | K=7, τ=.05 | ≈60 | record |
| One-sided kernel | `scripts/R/run_bloc7_kernel.R` | h=150, τ=.05 | 78.19 | `results/kernel_bloc7_one_*_one.csv` |
| Horizon grid | record | H=1…30 | plateau H≥5 | manuscript §8.2, Table 4 |

Tables A3–A6 (alternative standardization; window-length grid; policy aggregation; five-factor GMB): additional empirical sensitivity analyses; not computed for the present manuscript.

