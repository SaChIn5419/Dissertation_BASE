# Narrative Argument v3 - Bloc7 K=7 W=250 (Publication-Safe)

## Narrative Audit

### Claims retained
- System exhibits pronounced state-dependent dependence: TCI_{0.05}=78.16, TCI_{0.95}=77.12 vs TCI_{0.50}=28.78 (Bloc7 K=7 W=250, 776 windows, ESS/K 2.71 at τ=0.05) with U-shape symmetric numerically within ~1pp (78.16-77.12=1.04pp). This pattern is observed.
- K-dependent level: raw TCI rises with K (K=5 68.99, K=7 78.16, K=38 92.56) while the K-dependent uniform-share benchmark 100(1−1/K) is 80%, 85.7%, 97.4% respectively. Bloc7 excess over column-permuted null (≈78 vs ~60) is about 18pp (vs +3.67pp at K=38), indicating the dimension dependence of raw levels matters.
- Real-time: one-sided kernel h150 s≤t 78.19 vs rolling 78.16 -0.02pp at tail (839 vs 776 windows) and horizon H=1 76.00→H5 78.07→H10 78.11→H20 78.12→H30 78.12 flat after H5.
- Selective directional wedges: ICLN→South +2.30 [1.86,2.66] and XLE→South +1.94 [1.50,2.39] and Brent→South +0.80 [0.42,1.15] show positive directional connectedness toward South, with post-2021 ICLN +2.47 [1.87,3.01] and XLE +1.75 [1.18,2.31] persisting (202 windows). These are order-invariant directional connectedness from the generalized decomposition, not causal transmission.

### Claims weakened
- Tail-median divergence 49.37pp: Retained as empirical spread S=TCI_{0.05}-TCI_{0.50}=49.37, with interval [46.22,51.99] from dependence-preserving block bootstrap stability (B=300 block250 step50, mean S*=49.239 SD 1.51, 77 windows at step50). Not presented as formal test of H0:E(S)≤0 unless null-centered bootstrap is performed.
- North→South and Policy→South: Weakened to "Policy→South wedge -1.97 [-2.47,-1.37] provides no evidence for positive directional dominance in the hypothesized Policy→South direction, and instead indicates reverse asymmetry South→Policy is larger in this specification." Same for North -0.97 and EUA -0.28.
- Symmetry: Weakened to "lower- and upper-tail estimates are remarkably similar numerically (78.16 vs 77.12, diff 1.04pp)" without formal symmetry test.

### Claims removed
- K=38 92.56% as headline (now diagnostic), 43-node/digital, 91% crisis/272-week, trilemma title, "no study has done X" novelty, "proves / fact / false" language, "hedging error 50pp" portfolio loss, "causes / transmission" causal language.
- p=0.0000 with B=300 (resolution 1/301=0.0033) - replaced with fewer than 1/301 resamples produced a non-positive spread.

### Claims requiring additional analysis
- Symmetry test for TCI_{0.05}=TCI_{0.95} formal equality.
- Null-centered bootstrap for H0:E(S)≤0 to claim formal p<0.0033.
- Whether TCI-100(1-1/K) is right normalization vs empirical null.
- EUR-numeraire robustness.
- True m=22 MIDAS extension with externally identified shock series for F4 Policy block.
- Out-of-sample South tail forecast or portfolio hedge experiment.

---

# Executive Research Diagnosis

## Central Research Question
Does connectedness among North–South foreign exchange, energy, carbon, policy uncertainty, and green/brown equity markets remain stable across the conditional return distribution, or does the architecture of dependence change in extreme conditional states, and is that change symmetric and selective in direction?

## Core Research Problem
Median-state connectedness (≈28.8% at τ=0.50, Bloc7 K=7) substantially understates the degree of cross-market dependence observed in extreme conditional states (≈77-78% at τ=0.05/0.95). Conventional average estimates conflate genuine system-wide dependence with a mechanically dimension-dependent uniform-share benchmark.

## Literature Gap
Existing connectedness studies establish that dependence can vary across the conditional distribution (Ando 2022, Chatziantoniou 2021, Diebold-Yilmaz 2012-2014) but less attention has been given to the joint problem of effective sample per node, dimension dependence of the uniform-share benchmark (100(1−1/K)), real-time dating (one-sided s≤t), and the distinction between system-wide synchronization and directional transmission within an energy-transition setting.

## Analytical Requirement
What statistical object is capable of representing heterogeneity across τ with adequate tail information per node and real-time dating? A conditional quantile TCI(τ)=100·K^{-1} Σ_{i≠j} θ̃_{ij}(τ) estimated via weighted quantile regression with adequate ESS/K (as design diagnostic, 2.71 at K=7) and one-sided kernel, plus directional wedges W_{A→B}=θ_{B,A}-θ_{A,B} to distinguish system-wide vs directional.

## Core Contribution
The analysis demonstrates that dimension matters materially because the uniform-share benchmark implied by row normalization moves with K and the effective information per node declines sharply as K rises. High system-wide connectedness does not imply uniform directional dominance. Substantive: pronounced conditional connectedness smile symmetric across tails, highly stable under dependence-preserving block resampling, persistent, and selective in direction (ICLN/XLE/Brent vs null North/Policy/EUA).

## Strongest Real-World Application
South tail-risk monitoring: a central-state measure substantially understates extreme-state dependence by about fifty points of TCI on the TCI scale. The estimated wedge pattern suggests clean-energy equity-market and conventional-energy equity-market exposures exhibit positive directional connectedness toward South, while North and Policy do not in the hypothesized positive direction. Potential implications for stress testing and risk monitoring — computable on information through the evaluation-day close (one-sided 78.19 vs 78.16) — rather than ex-post.

## Core Findings
- Smile: 78.16 (0.05), 71.62 (0.10), 63.64 (0.15), 45.89 (0.25), 28.78 (0.50), 46.82 (0.75), 63.19 (0.85), 70.58 (0.90), 77.12 (0.95) - symmetric numerically, spread 49.37 lower-tail and 48.33 upper-tail.
- One-sided kernel 78.19 vs rolling 78.16 -0.02pp at tail (839 vs 776) - the estimated extreme-state synchronization is essentially unchanged when restricted to s≤t.
- Horizon plateau H=1 76→H5 78.07→H30 78.12.
- Directional selective: ICLN→South +2.30 [1.86,2.66] and XLE→South +1.94 [1.50,2.39] and Brent→South +0.80 [0.42,1.15] show positive directional connectedness toward South, with post-2021 ICLN +2.47 [1.87,3.01] and XLE +1.75 [1.18,2.31] persisting; Policy -1.97 and North -0.97 negative with CIs entirely below zero (p=1.000 one-sided for positive dominance, indicating stronger reverse asymmetry in this specification).
- K-diagnostic: K=38 92.56 vs 97.4% uniform-share benchmark +3.67 vs K=7 78.16 vs 85.7% vs null ~60.

## Findings That Should Be De-Emphasized
K=38 level, 91% crisis/272-week, 43-node digital, hedging loss, Policy/EUA causal.

## Major Evidence Gaps
EUR numeraire, B=1000 null, true m=22 MIDAS extension with externally identified shock series, out-of-sample, symmetry test, null-centered bootstrap.

---

# 1. Introduction

## 1.1 Real-world motivation
### Purpose
Establish why North–South FX + energy + carbon + policy + green/brown equity matters as historical background.
### Argument
EU ETS Phase IV, post-Cold War friend-shoring via Hormuz 20% oil, digital double-edged as green facilitator vs correlated tail asset - background, not paper identity.
### Evidence
IMF 2-7% output cost, ORF 2026, He et al. 2022, Bouri 2020.
### Interpretation
Great Mutation as historical motivation, not conceptual identity.
### Required Results
None yet.
### Keep/Prune Decision
Essential - keep one paragraph.

## 1.2 Scientific/economic problem
### Purpose
Why average connectedness insufficient - tails behave differently.
### Argument
A conventional conditional-mean VAR characterizes average conditional dynamics, whereas the quantile specification allows the dynamic relationship and resulting connectedness measure to vary across the conditional distribution.
### Evidence
Tail diagnostics 19 vs 115, sparsity.
### Interpretation
Need quantile-state-dependent TCI.
### Keep/Prune
Essential.

## 1.3 Existing evidence
### Purpose
What literature has found: tail > median, U-shape.
### Argument
Ando tail elevation but without ESS/K, null, one-sided.
### Evidence
Quantile smile old K38 30.07 vs Bloc7 49.37.
### Keep/Prune
Supporting.

## 1.4 Literature gap
### Purpose
What remains difficult to distinguish: state-dependent connectedness with adequate effective sample, uniform-share benchmark, real-time dating, synchronization vs transmission.
### Argument
Joint problem, not "no study has done X".
### Evidence
Table 2.1 K/W/ESS/K/null/kernel gap as problem.
### Keep/Prune
Essential.

## 1.5 Research question
### Purpose
Primary - Does architecture change in extreme conditional states? Secondary - symmetric? selective transmission? Empirical - estimate TCI(τ) across 9 τ.
### Keep/Prune
Essential.

## 1.6 Analytical challenge
### Purpose
Need estimand that can represent distributional heterogeneity.
### Keep/Prune
Essential.

## 1.7 Contribution
### Purpose
System exhibits pronounced conditional connectedness smile, symmetric, real-time, horizon-stable, selective.
### Keep/Prune
Essential.

## 1.8 Empirical overview
### Purpose
Preview: T=4129 2010-01-05 to 2025-10-31, 7-factor bloc, W=250 H=20 step5 776 rolling, 839 kernel one-sided h150.
### Keep/Prune
Essential.

## 1.9 Main findings
### Purpose
Preview 78.16 vs 28.78 +49.37 [46.22,51.99] fewer than 1/301 non-positive (p<0.0033), 77.12 similar numerically, one-sided -0.02pp, horizon flat, ICLN/XLE→South post.
### Keep/Prune
Essential.

## 1.10 Real-world implications
### Purpose
South tail-risk monitoring - central-state substantially understates extreme-state dependence by ~50pp of TCI on the TCI scale; potential implications for stress testing.
### Keep/Prune
Supporting.

## 1.11 Paper structure
### Purpose
Map sections.
### Keep/Prune
Essential.

---

# 2. Literature Review

## 2.1 What is already established
Connectedness at mean, quantile tail > median, climate policy uncertainty comoves with VIX, EU ETS, Pastor GMB.
**Keep:** Essential.

## 2.2 Where literature remains incomplete
Less attention has been given to the joint problem of effective sample per node, dimension dependence of the uniform-share benchmark, real-time dating, and synchronization vs transmission within energy-transition.
**Keep:** Essential.

## 2.3 Why incompleteness matters
Cannot confidently distinguish genuine system-wide synchronization vs the uniform-share benchmark level, nor real-time dating.
**Keep:** Essential.

## 2.4 What analytical capability is missing
Need conditional quantile TCI that can vary across τ with adequate tail information per node and real-time dating.
**Keep:** Essential.

## 2.5 What this paper contributes
Precise: bloc reduction to K=7 makes the effective-sample-per-node diagnostic 2.71 and the uniform-share benchmark 85.7% explicit; one-sided kernel validates dating; GMB split isolates clean vs brown.
**Keep:** Essential.

---

# 3. Conceptual Framework

## 3.1 Central-state dependence
TCI≈28.8 at τ=0.50 - greater segmentation / lower system-wide connectedness, pattern consistent with greater segmentation.
**Keep:** Essential.

## 3.2 Extreme-state synchronization
TCI≈77-78 at τ=0.05/0.95 - dramatically higher system-wide connectedness, descriptive. Lower- and upper-tail estimates are remarkably similar numerically within 1.04pp (78.16-77.12). Interpreted as extreme-state synchronization.
**Keep:** Essential.

## 3.3 System-wide vs directional
High TCI does not imply uniform North→South; wedges show selective ICLN/XLE/Brent vs null North/Policy/EUA.
**Keep:** Essential - central distinction.

## 3.4 Expected channels
Policy→South (newspaper) expected + but estimated wedge is negative with CI entirely below zero, indicating stronger reverse asymmetry in this specification (South→Policy larger); Green/Brown equity expected + and estimated positive directional connectedness +2.30/+1.94 post; Brent +0.80; North null.
**Keep:** Essential.

## 3.5 Research propositions
P1: State dependence (TCI not constant). P2: Extreme-state estimates are numerically similar across tails (descriptive, not formally tested). P3: Synchronization≠transmission (high TCI does not imply uniform North/Policy→South). P4: Selective transition (ICLN/XLE/Brent exhibit positive directional connectedness).
**Keep:** Essential.

---

# 4. Data and Variables

## 4.1 Samples
T=4129 common 2010-01-05 to 2025-10-31; 776 rolling W=250 step5, 839 kernel h150.
**Keep:** Essential.

## 4.2 Sources
FX XXXUSD=X via yfinance (BIS turnover North 80% etc.), BZ=F Brent, KE=F EUA, ^VIX, ICLN, XLE, ^TNX, EPU/GCPU Excel monthly.
**Keep:** Essential.

## 4.3 Transformations
Log-returns z-scored, policy Δlog(x+1), Parkinson vol descriptive, ADF p<0.01, within-window z-score for bloc (diff 0.02pp vs full-sample).
**Keep:** Supporting.

## 4.4 Variable Construction Detail (per bloc factor)
North: mean(EUR,GBP,JPY,AUD,CAD,CHF,SEK) BIS 30.5+12.9+16.7+6.4+6.2+5.2+2.2=80% - G10 anchors.
South: mean(BRL,MXN,ZAR,TRY,KRW,INR,PLN) 7 EM - LatAm2 EMEA3 Asia2 EE1.
Brent: BZ=F log-ret - physical crude-oil market exposure.
EUA: KE=F log-ret - carbon allowance market exposure.
Policy: mean(EPU,GCPU) Δlog(x+1) - combined policy/geopolitical uncertainty factor (newspaper-based), 2 series averaged to dilute 20-day ffill artifact (vs 4 macro at K=38).
ICLN: Global Clean Energy ETF - clean-energy equity-market exposure.
XLE: Energy SPDR - conventional-energy equity-market exposure; GMB single = ICLN-XLE for K=5.
All 7 re-z-scored after averaging.
**Keep:** Essential - Variable Interpretation Map will expand.

## 4.5 Sample construction and alignment
Common dates intersection, business-day B last, ffill at most 1 day, dropna.
**Keep:** Supporting.

---

# 5. Methodology

## 5.1 Conditional quantile VAR
y_t = c(τ)+Φ(τ) y_{t-1}+ε_t(τ), Q_τ(y_t|y_{t-1})=c(τ)+Φ(τ) y_{t-1}. DERIVE from conditional quantile definition.
**Keep:** Essential - derive.

## 5.2 Quantile regression objective
β̂(τ)=argmin Σ ρ_τ(y_t - x_t'β), ρ_τ(u)=u(τ-1_{u<0}). DERIVE ψ_τ and first-order condition Σ w x ψ_τ=0. Explain τ=0.05 is lower-tail state of conditional return distribution (adverse), not joint 5th percentile of all 7 variables.
**Keep:** Essential.

## 5.3 QVAR representation
Φ(τ) K×K, lags=1 by Schwarz on bloc (AIC 4 reported as sensitivity), intercept, H=20 primary.
**Keep:** Essential.

## 5.4 Moving-average representation
Ψ_0=I, Ψ_h=Ψ_{h-1}Φ. DERIVE.
**Keep:** Essential.

## 5.5 Generalized FEVD
θ_{ij}=σ_{jj}^{-1} Σ_{h=1}^{H} (Ψ_h Σ)_{ij}^2 / Σ_{h=1}^{H} Ψ_{h,i·} Σ Ψ_{h,i·}'. DERIVE why Σ(τ) is quantile residual covariance, row-normalize θ̃_{ij}=θ_{ij}/Σ_j θ_{ij}.
**Keep:** Essential.

## 5.6 Row normalization
θ̃ forces Σ_j θ̃=1, hence 0≤TCI≤100. Derive uniform-share benchmark 100(1−1/K) (equal allocation, not the maximum).
**Keep:** Essential.

## 5.7 Total connectedness index
TCI(τ)=100·K^{-1} Σ_{i≠j} θ̃_{ij}. DERIVE uniform-share benchmark 100(1-1/K): when all K² shares equal 1/K, TCI=100(1-1/K) (not the maximum, which is 100). For K=7, 85.71%; K=5 80%; K=38 97.37% - constructive, not data-driven.
**Keep:** Essential.

## 5.8 Dimension-dependent uniform-share benchmark
Discuss K=38 92.56 vs 97.4% uniform-share benchmark vs K=7 78.16 vs 85.7% - excess ~18pp vs +3.67pp. Distinguish TCI_observed - TCI_permutation null vs the uniform-share benchmark. Whether TCI-100(1-1/K) is right normalization needs derivation, currently report excess 78-60 vs 92.56-88.88.
**Keep:** Essential - methodological contribution.

## 5.9 Interpretation of τ
τ=0.05 is lower-tail state of conditional return distribution (adverse), 0.95 upper-tail (favorable), not joint event. Use phrase "connectedness conditional on the lower-tail state".
**Keep:** Essential.

---

# 6. Empirical Design

## 6.1 Rolling estimation
W=250 step5 776 windows, 4 cores batch50.
**Keep:** Essential.

## 6.2 One-sided kernel estimation
w_{t,s}∝exp(-(s-t)^2/2h^2)1_{s≤t,|s-t|≤3h}, h=150, ESS≈132 interior vs 264 two-sided, s_end=t primary, two-sided as appendix. DERIVE why weights enter objective Σ w ρ_τ. The estimated extreme-state synchronization is essentially unchanged when restricted to s≤t (-0.02pp), indicating not generated by future observations.
**Keep:** Essential.

## 6.3 Forecast horizon
H=20 primary, H=1,5,10,30 sensitivity.
**Keep:** Supporting.

## 6.4 Effective sample size
ESS=1/Σ w^2, ESS_tail=Σ w 1_{u<0}, ESS/K effective-sample-per-node diagnostic (2.71 at K=7, 3.8 at K=5 vs 0.50 at K=38, thin absolutely — comparative, not theorem). Report in every table.
**Keep:** Essential.

## 6.5 Directional wedges
W_{A→B}=θ_{B,A}-θ_{A,B} at τ=0.05 (lower tail only), W=250/step5/776 windows, H=20, lags=1, reported estimate is window mean, p=mean(boot_means≤0) where boot_means are block-boot resampled means of the wedge time series (block 50, B=1000, seed 42); post-2021 split is 202 windows from 2021-01-01. Order-invariant generalized FEVD — no Cholesky step. Explain why negative CI with p=1.000 is consistent (no evidence for positive dominance; CI entirely below zero indicates stronger reverse asymmetry in this specification).
**Keep:** Essential - derive.

## 6.6 Bootstrap inference
S=TCI_{0.05}-TCI_{0.50}, block bootstrap B=300 block250 step50 seed42 resamples 250-day blocks with replacement from observed T=4129 (preserves local serial dependence through resampling, NOT the 5-day estimation overlap; coarser step-50 grid gives 77 vs 776 windows), recomputes TCI*_{0.05},TCI*_{0.50} on boot_data, S*=TCI*_{0.05}-TCI*_{0.50}, CI percentile, p=mean(S*≤0) stability, not null test unless centered under H0:S=0. Resolution 1/(B+1)=0.0033, report fewer than 1/301 non-positive (p<0.0033) not 0.0000.
**Keep:** Essential - clarify stability vs null test.

## 6.7 Null benchmark
Column-permuted B=300 destroys cross-sectional dependence while preserving marginals, recomputes TCI at each τ, TCI_null≈60 at K=7 vs 88.88 at K=38, excess +18pp vs +3.67pp. Distinguish TCI_observed - TCI_permutation null vs the uniform-share benchmark.
**Keep:** Essential.

## 6.8 Sensitivity design
Window (250 vs 500/750/1000), dimension (K5 51.95 vs K7 49.37 vs K38 30.07), normalisation, frequency, EUR numeraire.
**Keep:** Supporting.

---

# 7. Results: The Connectedness Smile

## 7.1 Central-state connectedness
TCI 28.78 at τ=0.50 (K=7) - greater segmentation / lower system-wide connectedness, pattern consistent with greater segmentation.
**Keep:** Essential.

## 7.2 Lower-tail connectedness
78.16 at τ=0.05 - higher system-wide connectedness, interpreted as extreme-state synchronization.
**Keep:** Essential.

## 7.3 Upper-tail connectedness
77.12 at τ=0.95 - higher system-wide connectedness, remarkably similar numerically to lower-tail within 1.04pp, descriptive.
**Keep:** Essential.

## 7.4 Symmetry across extreme states
78.16≈77.12 within 1.04pp, both >>28.78, descriptively symmetric U-shape, not formally tested for equality.
**Keep:** Essential.

## 7.5 Magnitude of divergence
+49.37 lower-tail spread, +48.33 upper-tail spread, highly stable under dependence-preserving block resampling with 95% CI [46.22,51.99], fewer than 1/301 resamples produced non-positive spread (p<0.0033).
**Keep:** Essential.

---

# 8. Results: Synchronization versus Directional Transmission

## 8.1 North-to-South
The hypothesized positive directional dominance is not supported; the estimated wedge is negative (-0.97 [-1.43,-0.67]), implying that the reverse directional component is larger in this specification. One-sided p=1.000 for H0: North→South ≤0 (no evidence for positive; CI entirely below zero indicates stronger reverse asymmetry in this specification, South→North larger). Full and post 202 windows post -0.22.
**Keep:** Essential - null is informative, not simply "null".

## 8.2 Policy-to-South
-1.97 [-2.47,-1.37] p=1.000 one-sided H0: Policy→South ≤0, negative estimate, so p=1.000 means no evidence for positive, evidence for reverse South→Policy. The estimated wedge is negative with CI entirely below zero, providing no evidence of Policy→South dominance and instead indicating reverse asymmetry.
**Keep:** Essential.

## 8.3 Green-energy channel
ICLN→South +2.30 [1.86,2.66] p<0.001 (B=1000, fewer than 1/1001 non-positive) one-sided H0: ≤0 (positive, so p<0.001 (B=1000) means positive directional connectedness) post +2.47 [1.87,3.01] - clean-energy equity-market exposure exhibits positive directional connectedness toward South.
**Keep:** Tier1 Core.

## 8.4 Brown-energy channel
XLE→South +1.94 [1.50,2.39] p<0.001 (B=1000) post +1.75 - conventional-energy equity-market exposure exhibits positive directional connectedness toward South.
**Keep:** Tier1 Core.

## 8.5 Brent
+0.80 [0.42,1.15] p<0.001 (B=1000) post +0.73 [0.04,1.53] p=0.021 - physical crude-oil market exhibits positive directional connectedness of smaller magnitude.
**Keep:** Tier2 Supporting.

## 8.6 EUA
-0.28 [-0.62,0.10] p=0.922 null even post - carbon allowance price exposure does not exhibit positive directional connectedness.
**Keep:** Tier2 Supporting - shows carbon price not channel.

## 8.7 What directional evidence rules out
High system-wide synchronization (TCI 78.16) does not correspond to uniform North or policy transmission; channels are selective ICLN/XLE/Brent vs null North/Policy/EUA - system-wide synchronization does not imply uniform directional dominance.
**Keep:** Essential - conceptual contribution.

---

# 9. Robustness and Validation

## 9.1 One-sided real-time estimation
The estimated extreme-state synchronization is essentially unchanged when the estimator is restricted to observations available at or before the evaluation date: 78.19 vs 78.16 -0.02pp at tail, 30.16 vs 28.78 +1.37pp at median. Acknowledge estimator, weights, effective sample, window count differ (839 vs 776, ESS 132 vs 249).
**Keep:** Essential.

## 9.2 Forecast-horizon stability
The main inference is insensitive to the forecast horizon over H=5-30: H=1 76.00 vs H=5 78.07 vs H=10 78.11 vs H=20 78.16 vs H=30 78.12 flat after H5 - H=20 lies on a broad empirical plateau.
**Keep:** Supporting.

## 9.3 Dimensionality
K=5 51.95 vs K=7 49.37 vs K=38 30.07 levels but excess ~18 vs +3.67 - level mechanical, excess comparable. Raw TCI increases with K, excess over null/benchmark behaves differently.
**Keep:** Essential.

## 9.4 Null benchmark
The observed K=7 lower-tail TCI is approximately 18 percentage points above the column-permutation benchmark (78.16 vs ~60), which disrupts cross-sectional dependence while retaining marginal structure, versus +3.67 at K=38 (92.56 vs 88.88). Distinguish TCI_observed - TCI_permutation null vs the uniform-share benchmark.
**Keep:** Essential.

## 9.5 Post-2021 regime
ICLN 2.30→2.47, XLE 1.94→1.75, Brent 0.80→0.73, North/Policy remain null - channels persist, estimated on 776 full vs 202 post windows.
**Keep:** Supporting.

## 9.6 Bootstrap stability
B=300 block250 step50 mean 49.239 ±1.51 CI [46.22,51.99] highly stable under resampling, reported as stability (fewer than 1/301 non-positive, p<0.0033) not formal null p.
**Keep:** Essential - clarify stability vs null test.

---

# 10. Economic Interpretation

## 10.1 Why extreme states synchronize
Risk-off, margin calls, common factor - mechanism hypothesis, not established by current design.
**Keep:** Supporting - label as hypothesis.

## 10.2 Why symmetric
Both adverse and favorable extremes generate synchronized behavior - empirical pattern 78.16≈77.12 suggests not specifically crash-driven, descriptive.
**Keep:** Supporting - descriptive.

## 10.3 Why selective channels
Green/brown equity and commodity vs policy/North - transition-related channels, clean-energy equity-market and conventional-energy equity-market exposures vs carbon allowance and policy uncertainty.
**Keep:** Essential.

## 10.4 Implications for emerging markets
A central-state connectedness measure (28.78) substantially understates the degree of cross-market dependence observed in extreme states (77-78) by about fifty points of the TCI scale. Potential implications for stress testing, hedge design, risk monitoring (not hedging loss without portfolio experiment).
**Keep:** Tier1 - but not hedging error.

## 10.5 Implications for energy transition
Clean-energy equity-market exposure more informative than carbon allowance market (ICLN vs EUA) - but ICLN is equity-market exposure, not pure green transition shock, so transition-related interpretation is hypothesis.
**Keep:** Tier1.

## 10.6 Implications for systemic-risk monitoring
One-sided estimate computable after evaluation-day close 78.19, horizon-stable.
**Keep:** Supporting.

---

# 11. Discussion

## 11.1 What results establish
Symmetric U, real-time, horizon-stable, selective.
**Keep:** Essential.

## 11.2 What they do not establish
No causal North/policy→South, no EUR robustness yet, no MIDAS.
**Keep:** Essential.

## 11.3 Relationship to original fragmentation hypothesis
Reversal: expected fragmentation, found synchronization; original North/policy→South falsified, GMB channels discovered - scientifically healthy, use failure as discovery narrative.
**Keep:** Essential.

## 11.4 External validity
2010-2025, 7-factor, 776 windows, 4129 common dates.
**Keep:** Supporting.

## 11.5 Limitations
Effective-sample-per-node 2.71 (thin absolutely, better conditioned than K=38 0.50) as comparative diagnostic (not theorem), post 202 windows, order-invariant generalized net spillover not causal, USD floor, ffill, 202 post, no symmetry test, no null-centered bootstrap.
**Keep:** Essential.

---

# 12. Conclusion

State-dependent synchronization ~50pp, symmetric numerically, real-time, horizon-stable, selective energy-transition channels (clean-energy and conventional-energy equity markets and Brent), not North/policy directional dominance. Bloc reduction makes the K-dependent uniform-share benchmark explicit. Next: EUR numeraire, m=22 MIDAS extension with externally identified shock series, out-of-sample, symmetry test, null-centered bootstrap.
**Keep:** Essential.

---

# Mathematical Derivations (Expanded)

- Conditional quantile: Q_τ(y|x)=x'β(τ), ρ_τ, ψ_τ, first-order condition.
- Weighted QR: Σ w_{t,s} ρ_τ.
- QVAR: y_t = c+Φ y_{t-1}+ε, Ψ_h.
- GFEVD: θ_{ij} formula, row-normalize, TCI, uniform-share benchmark derive: all K² shares equal 1/K => TCI=100(1-1/K) (not the maximum, which is 100).
- Interpretation of τ: conditional tail state, not joint 5th percentile.
- Standard errors: sparsity s(τ)=1/f(F^{-1}(τ)), Epanechnikov KDE, se = sqrt(τ(1-τ) s^2 (X'X)^{-1}).
- Weights: ESS=1/Σw^2, ESS_tail.
- Interactions: marginal effects for GMB.
- Horizon: TCI(H) plateau.
- Uncertainty: block bootstrap vs null.

---

# Variable Interpretation Map

| Variable | Definition | Transformation | Role | Expected Sign | Observed Sign | Statistical Evidence | Economic Magnitude | Mechanism | Interpretation | Concern |
|---|---|---|---|---|---|---|---|---|---|---|
| North (F1) | Mean 7 G10 FX log-returns z-scored, re-z | z-scored log-ret, rowMean | Outcome/Transmitter | + to South | Negative -0.97 CI-below-zero, no evidence for positive North→South dominance, reverse asymmetry | Mean -0.97 CI [-1.43,-0.67] p=1.000 one-sided H0: ≤0 (negative estimate, so no evidence for positive, evidence for reverse) | 0.97pp on 78% level (1.2% relative) | North funding → South carry | No evidence for North→South dominance, South→North larger in this specification | USD floor 85.7% |
| South (F2) | Mean 7 EM FX | z-scored log-ret | Outcome (receiver) | NA | NA | NA | NA | EM currency basket | South is receiver in wedge definition | - |
| Brent (F3) | BZ=F log-ret | z-scored | Transmitter | + to South (oil exporters) | Positive +0.80, evidence for positive directional connectedness | CI [0.42,1.15] p<0.001 (B=1000, fewer than 1/1001 non-positive) one-sided H0: ≤0 | 0.80pp (1.0%) | Commodity cost shock | Small but persistent, post +0.73 p=0.021, positive directional connectedness | 0.589 corr with XLE |
| EUA (F4) | KE=F log-ret | z-scored | Transmitter | + to South (carbon) | Not supported -0.28, CI includes 0 | CI [-0.62,0.10] p=0.922 | -0.28pp | Regulatory price | No evidence for EUA→South positive directional connectedness | - |
| Policy (F5) | Mean EPU+GCPU Δlog(x+1) | z-scored log-diff, mean | Transmitter | + to South | Negative -1.97 CI-below-zero, no evidence for positive, reverse asymmetry | CI [-2.47,-1.37] p=1.000 one-sided (negative) | -1.97pp (2.5%) | Newspaper uncertainty | Reverse asymmetry South→Policy, not Policy→South | ffill artifact diluted |
| ICLN (F6) | Global Clean Energy ETF | z-scored log-ret | Transmitter | + to South | Positive +2.30, CI entirely above zero | CI [1.86,2.66] p<0.001 (B=1000) one-sided | 2.30pp (2.9%) | Clean-energy equity-market exposure | Strong, post +2.47, positive directional connectedness | - |
| XLE (F7) | Energy SPDR | z-scored log-ret | Transmitter | + to South | Positive +1.94, CI entirely above zero | CI [1.50,2.39] | 1.94pp (2.4%) | Conventional-energy equity-market exposure | Strong, post +1.75, Green > Brown 0.35pp | 0.589 corr Brent |

---

# Result-to-Narrative Map

| Result | RQ | Finding | Statistical Strength | Economic Meaning | Logical Meaning | Real-World Meaning | Narrative Role | Placement |
|---|---|---|---|---|---|---|---|
| Smile 78.16/77.12 vs 28.78 +49.37 | RQ1 tail elevation | U symmetric +49.37 numerically, not formally tested | 95% CI [46.22,51.99] p<0.0033 B=300 block250, ESS/K 2.71 | 49pp median substantially understates extreme-state dependence | State-dependent sync | Tail-risk monitoring 50pp difference on TCI scale, potential implications | Tier1 Core | Main §7 |
| One-sided 78.19 vs 78.16 -0.02 | RQ2 real-time | No look-ahead | Difference -0.02pp on 78 | Real-time dating | Not artefact of hindsight | Monitor around CBAM/Ukraine | Tier2 Supporting | Main §9.1 |
| Horizon H1 76→H30 78.12 flat | RQ2 horizon | Stable beyond H5 | Δ 2.1pp H1→H5 then flat | H=20 on plateau not tuning | Not sensitive | Choose H=20 | Tier2 Supporting | Main §9.2 |
| ICLN→South +2.30 p<0.001 post +2.47 | RQ3 Green | Green→South positive directional connectedness | CI [1.86,2.66] p<0.001 (B=1000) one-sided H0: ≤0 | Clean-energy equity exposure exhibits 2.3pp directional connectedness | Selective channel | Green transition exposure for South | Tier1 Core | Main §8.3 |
| XLE→South +1.94 p<0.001 (B=1000) | RQ3 Brown | Brown→South positive directional connectedness | CI [1.50,2.39] | Brown also 1.94pp | Selective | Brown stranded also | Tier1 Core | Main §8.4 |
| Brent→South +0.80 p<0.001 (B=1000) | RQ3 Energy | Brent→South small positive directional | CI [0.42,1.15] p<0.001 (B=1000) post p=0.021 | Commodity cost 0.8pp | Small but persistent | South exporters | Tier2 Supporting | Main §8.5 |
| Policy -1.97 p1.000 | RQ3 Policy | No evidence for Policy→South, negative CI-below-zero indicates reverse asymmetry | CI [-2.47,-1.37] p=1.000 one-sided (negative) | 1.97pp reverse | Newspaper not shock | Do not sell GCPU→South | Tier1 Core (null) | Main §8.2 |
| North -0.97 p1.000 | RQ1 North→South | No evidence for North→South, negative CI-below-zero, reverse asymmetry | CI [-1.43,-0 -0.67] | 0.97pp reverse | Not uniform directional dominance | Divide is synchronisation | Tier1 Core (null) | Main §8.1 |
| EUA -0.28 p0.922 | RQ3 Carbon | No evidence for EUA→South | CI [-0.62,0.10] | Carbon price not channel | Regulatory price not equity | Carbon not transmission | Tier2 Supporting (null) | Main §8.6 |
| K=38 92.56 vs 78.16 | Method dimension | Level mechanical, excess comparable | K=38 0.50 thin vs K=7 2.71 comparative, null +3.67 vs +18 | K-dependent uniform-share benchmark 97.4 vs 85.7 | Dimension matters | Report excess | Tier3 Robustness | Appendix |

---

# Claim-Evidence Map

| Claim | Evidence | Strength | Caveat | Appropriate Wording |
|---|---|---|---|---|
| System exhibits state-dependent synchronization, moderate at median (≈28.8) dramatically synchronized in extremes (≈77-78) | Smile 9 taus 78.16/77.12 vs 28.78 +49.37 CI [46.22,51.99] p<0.0033 B=300 block250, symmetric numerically within 1.04pp | Strong (p<0.0033 for spread B=300, p<0.001 for wedges B=1000, CI far from 0, ESS/K 2.71 as design diagnostic) | Block bootstrap stability, not null test unless centered; USD floor 85.7% | "The estimated tail–median spread is highly stable under block resampling, with a 95% interval of [46.2,52.0]pp" |
| Synchronization is symmetric across tails | 78.16 vs 77.12 diff 1.04pp, both >>28.78 | Strong descriptive, no formal test | Not formally tested for equality, descriptive similar numerically | "The lower- and upper-tail estimates are remarkably similar numerically (78.16 vs 77.12, diff 1.04pp)" |
| One-sided real-time estimate persists | One-sided 78.19 vs rolling 78.16 -0.02pp, two-sided 78.16 | Strong (diff -0.02pp) | h=150 choice, not CV | "The principal synchronization persists when restricted to s≤t, indicating not generated by future observations" |
| Horizon stable beyond H5 | H1 76.00 vs H5 78.07 vs H30 78.12 flat | Strong (Δ 0.05pp H5→30) | H=1 different, H=20 on plateau | "Beyond the immediate one-day response, TCI is essentially flat across H=5-30; H=20 lies on a broad plateau" |
| Green→South directional | ICLN→South +2.30 [1.86,2.66] p<0.001 (B=1000, fewer than 1/1001 non-positive) one-sided H0: ≤0 | Strong (p<0.001 (B=1000) one-sided) | One-sided p<0.001 (B=1000) means positive directional connectedness; not causal, order-invariant net spillover | "The estimated ICLN-to-South wedge shows positive directional connectedness, with no evidence for reverse dominance" |
| Policy→South directional | Policy -1.97 [-2.47,-1.37] p1.000 one-sided H0: ≤0 is p=1.000 because all boot means ≤0 are 100% (negative estimate, so p=1.000 means no evidence for positive) | Strong evidence *against* positive, evidence for reverse | One-sided p=1.000 is correct for H0: ≤0 when estimate negative; two-sided p would be 0.000 for negative ≠0 | "The wedge is negative with CI entirely below zero, providing no evidence for Policy→South dominance and instead indicating reverse asymmetry (South→Policy)" |
| High TCI does not imply uniform directional dominance | ICLN/XLE/Brent significant vs Policy/North/EUA null post | Strong (selective) | order-invariant generalized FEVD (no Cholesky step) | "High system synchronization does not correspond to uniform directional transmission; channels are selective" |
| K-dependent uniform-share benchmark matters | K=38 92.56 vs 97.4% benchmark +3.67 vs K=7 78.16 vs 85.7% +18pp vs null ~60 | Strong (mechanical) | Uniform-share benchmark 100(1-1/K), not data-driven; whether TCI-100(1-1/K) is right normalization needs derivation | "Raw TCI is dimension-dependent; excess over null/benchmark behaves differently" |

---

# Figures and Tables (Purpose/Takeaway/Location/Interpretation)

| Fig/Table | Purpose | Takeaway | Location | Interpretation Paragraph |
|---|---|---|---|---|
| Fig1 Smile (tau vs TCI) | Show U-shape | 78.16/77.12 vs 28.78 symmetric numerically, not formally | §7 | Reader sees U, we say "system is relatively weakly connected around center but dramatically synchronized in extremes, with lower- and upper-tail estimates remarkably similar numerically" |
| Fig2 TCI time series 0.05 vs 0.50 | Show persistence | Spread 49.37 persistent, one-sided 78.19 vs 78.16 | §7 | "Tail and median diverge, spread is persistent" |
| Fig3 Spread time series | Show tail amplification | 49.37 CI [46.22,51.99] | §7 | "Highly stable under resampling" |
| Fig4 One vs Two vs Rolling | Show real-time | -0.02pp diff, s≤t vs s∈[t±450] | §9.1 | "The estimated synchronization is essentially unchanged when restricted to s≤t, indicating not generated by future observations" |
| Fig5 Horizon | Show stability | H1 76→H30 flat | §9.2 | "H=20 lies on a broad plateau" |
| Fig6 Wedge heatmap 5×5 | Show selective | ICLN/XLE vs Policy/North | §8 | "Selective not uniform - high TCI does not imply uniform directional dominance" |
| Table 1 Core Connectedness | Baseline levels | 78.16 vs 28.78 | §7.1 | "Markedly more connected in tails, pattern consistent with greater segmentation at median" |
| Table 2 Smile 9 taus | 9 taus | 68.99-77.12 | §7.2-7.4 | "Symmetric numerically within 1pp, not formally tested" |
| Table 3 One-sided vs Two-sided | Real-time | -0.02 | §9.1 | "Persists when restricted to s≤t" |
| Table 4 Horizon | Robustness | Flat | §9.2 | "Not tuning, plateau" |
| Table 5 Dimension ladder | K matters | 92.56 vs 78.16 vs 68.99 but excess 3.67 vs 18 | §9.3 | "Dimension matters, report excess" |
| Table 6 Wedges 6 transmitters | Directional | ICLN/XLE vs Policy/North null | §8.1-8.6 | "Selective - ICLN/XLE exhibit positive directional connectedness, Policy/North do not" |
| Table 7 Bootstrap | Stability | 49.239±1.51 CI [46.22,51.99] fewer than 1/301 non-positive (p<0.0033) | §9.6 | "Highly stable under dependence-preserving block resampling" |
| Table 8 Null K=7 vs K=38 | Mechanical | 78 vs ~60 +18 vs 92 vs 88 +3.67 | §9.4 | "Observed 18pp above column-permutation benchmark vs 3.67, dimension matters" |

---

# Appendix Candidates

* Keep in main: Bloc7 K=7 W=250 9 taus smile, one-sided 78.19, horizon flat, wedges ICLN/XLE/Brent vs Policy/North/EUA null, bootstrap CI.
* Appendix: K=38 0.50 thin diagnostic (92.56 vs 97.4 benchmark), K=5 51.95, GB21 K=21 W=750 1.76 thin vs W=1000 2.35, W500/750 sensitivity, EUR numeraire robustness, m=22 MIDAS extension with externally identified shock series.
* Remove: 43-node digital, trilemma title, 91% crisis 272-week duration, 17.08% Green Wedge legacy.

---

# Evidence Gaps Before Publication

* **Essential:** EUR-numeraire robustness (JEL F31) - FX XXXUSD floor needs EUR base check where tail excess should remain ~18pp. Spread stability uses B=300 block bootstrap (fewer than 1/301 non-positive); wedge inference uses B=1000 (fewer than 1/1001 non-positive) — do not interchange.
* **Desirable:** True m=22 MIDAS extension with externally identified shock series for F4 Policy block (currently mean EPU+GCPU diluted ffill); out-of-sample South tail forecast test.
* **Optional:** LASSO on K=38 W250 to show free K/W via penalization.

---

# Recommended Final Paper Architecture (20 sections as you outlined, starting point)

```markdown
# [TITLE TBD]

## Abstract (78.16 vs 28.78 +49.37 [46.22,51.99] fewer than 1/301 non-positive p<0.0033, 77.12 similar numerically, one-sided 78.19 -0.02, horizon flat, ICLN/XLE→South post, Policy/North negative CI-below-zero (reverse asymmetry))

## 1. Introduction (1.1 Real-world Great Mutation as historical motivation, 1.2 Why average insufficient (ESS/K 0.50 vs 2.71), 1.3 Extreme-state synchronization as central question, 1.4 What literature established (tail>median), 1.5 What remains unresolved (ESS/K, one-sided, green vs brown), 1.6 RQs 3, 1.7 Contributions 5, 1.8 Main findings, 1.9 Real-world relevance South hedging potential)

## 2. Literature and Conceptual Background (2.1 Financial integration, 2.2 EM exposure, 2.3 Energy, 2.4 Climate-policy, 2.5 Connectedness, 2.6 Gap: ESS/K + one-sided + GMB split)

## 3. Conceptual Framework (3.1 Central-state lower connectedness, 3.2 Extreme-state higher connectedness, 3.3 System-wide vs directional, 3.4 Expected channels Policy/EUA vs ICLN/XLE/Brent, 3.5 Propositions P1-5)

## 4. Data and System Construction (4.1 North 7, 4.2 South 7, 4.3 Brent, 4.4 EUA, 4.5 Policy EPU+GCPU mean, 4.6 ICLN, 4.7 XLE, 4.8 Sample T=4129, 4.9 Return and scaling)

## 5. Quantile Connectedness Framework (5.1 Conditional QVAR y_t=c+Φ y_{t-1}+ε, 5.2 Quantile objective ρ_τ, 5.3 QVAR rep, 5.4 MA Ψ_h, 5.5 GFEVD θ_{ij}, 5.6 Row norm, 5.7 TCI, 5.8 Uniform-share benchmark 100(1-1/K), 5.9 Interpretation τ lower-tail state)

## 6. Empirical Design (6.1 Rolling W=250 step5 776, 6.2 One-sided kernel h=150 s≤t 839, 6.3 Horizon H=20, 6.4 ESS/K 2.71, 6.5 Wedges W_{A→B}, 6.6 Bootstrap B=300 block250, 6.7 Null permuted, 6.8 Sensitivity W/K/H)

## 7. Results: Smile (7.1 Central 28.78, 7.2 Lower 78.16, 7.3 Upper 77.12, 7.4 Symmetry 1.04pp descriptive, 7.5 Magnitude +49.37 highly stable)

## 8. Results: Synchronization vs Transmission (8.1 North -0.97 negative CI-below-zero (reverse asymmetry), 8.2 Policy -1.97 negative CI-below-zero, 8.3 ICLN +2.30, 8.4 XLE +1.94, 8.5 Brent +0.80, 8.6 EUA -0.28 null, 8.7 What ruled out = uniform directional dominance)

## 9. Robustness (9.1 One-sided -0.02, 9.2 Horizon 76→78.12 flat, 9.3 Dimension K5 51.95 vs K7 49.37 vs K38 30.07, 9.4 Null ~60 vs 78 +18 vs +3.67, 9.5 Post-2021 202 windows ICLN+2.47 holds, 9.6 Bootstrap [46.22,51.99] fewer than 1/301)

## 10. Economic Interpretation (10.1 Why extreme sync, 10.2 Why symmetric numerically, 10.3 Why selective, 10.4 EM, 10.5 Energy transition, 10.6 Systemic-risk monitoring real-time)

## 11. Discussion (11.1 What established, 11.2 What not (North/Policy/EUA null as negative CI-below-zero, reverse asymmetry), 11.3 Reversal from fragmentation hypothesis, 11.4 External validity, 11.5 Limitations USD floor, ffill, 202 post, order-invariant generalized)

## 12. Conclusion (78.16≈77.12 vs 28.78 49pp, one-sided horizon-stable, selective ICLN/XLE/Brent, not North/policy, uniform-share benchmark matters, EUR/MIDAS/out-of-sample next)

## Mathematical Derivations (ρ_τ, Ψ_h, θ, TCI uniform-share benchmark)
## Variable Interpretation Map (11 columns)
## Result-to-Narrative Map (9 columns)
## Claim-Evidence Map (Claim/Evidence/Strength/Caveat/Wording)
## Figures and Tables (6 figs, 8 tables as above)
## Appendix (K38 thin diagnostic, K5, GB21, EUR, MIDAS)
## Evidence Gaps (EUR, B=1000, MIDAS)
## Recommended Final Architecture (20 sections)
```

This blueprint is ready to be written as polished publication prose (not project report) once you confirm the 20-section structure and the `one-sided` primary + `two-sided` appendix choice.

---

# Manuscript-Ready Status

### Safe to state now
- System exhibits pronounced state-dependent dependence: TCI 78.16 (0.05) and 77.12 (0.95) vs 28.78 (0.50), +49.37pp lower-tail spread highly stable under dependence-preserving block resampling (mean 49.239 SD 1.51 CI [46.22,51.99], fewer than 1/301 non-positive, p<0.0033, B=300 block250).
- Lower- and upper-tail estimates are remarkably similar numerically (78.16 vs 77.12, diff 1.04pp), descriptively symmetric U-shape (not formally tested).
- Extreme-state synchronization persists when restricted to s≤t (one-sided 78.19 vs rolling 78.16 -0.02pp) and is essentially flat across H=5-30 (H=1 76.00 vs H=5 78.07 vs H=30 78.12, H=20 on plateau).
- Directional connectedness is selective: ICLN→South +2.30 [1.86,2.66] and XLE→South +1.94 [1.50,2.39] and Brent→South +0.80 [0.42,1.15] exhibit positive directional connectedness (p<0.001 (B=1000) one-sided H0: ≤0), while Policy→South -1.97 [-2.47,-1.37] and North→South -0.97 [-1.43,-0.67] are negative with CIs entirely below zero (no evidence for positive dominance, reverse asymmetry) and EUA -0.28 [-0.62,0.10] shows no evidence for positive.
- Raw TCI is dimension-dependent: K=38 92.56 vs 97.4% benchmark vs K=7 78.16 vs 85.7% benchmark, excess over column-permuted benchmark ~18pp at K=7 vs +3.67pp at K=38, K=7 effective-sample-per-node 2.71 vs K=38 0.50.

### Must remain qualified
- All directional statements are net spillover W_{A→B}=θ_{B,A}-θ_{A,B} order-invariant generalized FEVD, not causal; post-2021 n=202 limited; USD XXXUSD floor 80% at K=5; ffill diluted to one factor Policy mean; ESS/K 2.71 is design diagnostic not theorem unless literature support.
- Central-state 28.78 substantially understates extreme-state 77-78 by ~50pp of TCI scale - potential implications for stress testing, not hedging loss without portfolio experiment.
- Symmetry is descriptive similar numerically, not proven.

### Requires additional empirical analysis
- Formal symmetry test TCI_{0.05}=TCI_{0.95}.
- Null-centered bootstrap for H0:E(S)≤0 to claim formal p<0.0033 for tail-median divergence (currently stability CI).
- EUR-numeraire robustness (JEL F31).
- True m=22 MIDAS extension with externally identified shock series for F4 Policy block.
- Out-of-sample South tail forecast or portfolio hedge experiment.

### Appendix-only evidence
- K=38 92.56 vs 97.4% benchmark, effective-sample-per-node 0.50 thin diagnostic, K=5 51.95, GB21 K=21 W=750 1.76 thin vs W=1000 2.35, W500/750 sensitivity, 43-node digital, trilemma, 91% crisis 272-week.

