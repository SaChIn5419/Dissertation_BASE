# Proposal → Implementation: Full Gap Analysis

> **Original Title**: *"The Great Mutation: Financial Fragmentation at the Nexus of Climate Policy, Geopolitical Fault Lines, and the Digital Economy"*
>
> **What Was Built**: *"Systemic Contagion in the Climate-Finance Nexus: A High-Dimensional MIDAS-QVAR Investigation"*

---

## The 3 Research Objectives: Status

### Objective 1: Quantify the "North-South" Decoupling
> *"Establish whether shocks in CPU and EUA cause a structural breakdown in connectivity between Advanced Economy currencies and Emerging Market currencies"*

| Sub-goal | Status | Evidence |
|----------|--------|----------|
| CPU/EUA as exogenous shocks | ❌ **Not implemented** | EUA and CPU are *endogenous* nodes in the QVAR, not exogenous instruments. The proposal treats them as external shock sources — the implementation treats them as equal network participants. |
| North-South *decoupling* | ⚠️ **Inverted** | The proposal hypothesized *fragmentation* (decoupling). The implementation found *integration* (TCI → 95%). These are **opposite** findings. The proposal said systems would break apart; the results show they lock together. |
| "Structural breakdown in connectivity" | ❌ **Not tested** | No formal structural break test (Bai-Perron, CUSUM, or similar) is implemented anywhere in the codebase. The Markov regime model proxies this, but it's on the tail asymmetry spread, not on North-South bilateral connectivity. |

> [!CAUTION]
> **The proposal promised fragmentation. You found integration. This is actually a *stronger* result — but the manuscript never acknowledges this reversal.** You should explicitly state: *"Contrary to our initial hypothesis of fragmentation, we find extreme systemic coupling during climate-policy tail events."* Honest hypothesis reversal is a sign of strong research, not weakness.

---

### Objective 2: Test the "Digital Energy" Hypothesis
> *"Determine if Proof-of-Work assets (Bitcoin) exhibit higher tail-dependence with 'Brown' fiat currencies during climate shocks compared to Proof-of-Stake assets (Ethereum, Cardano)"*

| Sub-goal | Status | Evidence |
|----------|--------|----------|
| PoW vs PoS comparison | ❌ **Completely absent** | BTC, ETH, and ADA are all in the QVAR as equal nodes. No script ever separates or compares their spillover profiles by consensus mechanism. |
| BTC as "Digital Oil" hypothesis | ❌ **Not tested** | The proposal hypothesized BTC would correlate with energy/commodity currencies during climate shocks. No code tests this. No conditional correlation analysis exists. |
| BTC–Brown currency tail dependence | ❌ **Not tested** | No bivariate tail dependence (e.g., Clayton copula, quantile regression of BTC on BRL/ZAR/IDR conditioned on CPU shocks) exists. |
| Crypto exclusion robustness test | ✅ **Done** | `04_robustness.py` → `run_exclusion()` removes crypto from the system. TCI drops by 3.5%, which is informative but doesn't test the PoW/PoS hypothesis. |

> [!WARNING]
> **This was your most unique research question — and it was never implemented.** "Does Bitcoin behave like Digital Oil during climate shocks?" is the single most publishable hypothesis in the proposal. No existing paper answers this in a QVAR framework. This is a major missed opportunity.

---

### Objective 3: Map Asymmetric Tail Risk
> *"Move beyond mean-reversion models to identify 'Super-Spillover' events in the 5th **and 95th** quantiles"*

| Sub-goal | Status | Evidence |
|----------|--------|----------|
| Lower tail (τ = 0.05) | ✅ **Fully implemented** | Core QVAR, bootstrap, robustness — all at τ = 0.05 |
| Upper tail (τ = 0.95) | ❌ **Never estimated** | The proposal explicitly asked for τ = 0.95. The implementation only covers τ ∈ {0.01, 0.05, 0.10, 0.50}. The upper tail is completely missing. |
| Asymmetry test (upper vs lower) | ❌ **Not done** | No formal comparison: TCI₀.₀₅ vs TCI₀.₉₅. This is the test that would prove whether the finding is crisis-specific or a general tail property. |
| "Net Transmitter" identification | ✅ **Done** | Via GFEVD, PageRank, Out-Strength. Transmitter/receiver roles are clearly identified. |

---

## The 3 Theoretical Frameworks: Status

### Fractal Market Hypothesis (FMH)
> *"Markets behave differently at different investment horizons and stress levels"*

| What was promised | Status |
|-------------------|--------|
| Multi-horizon analysis | ✅ Horizon robustness test (H=1 to H=30) |
| Stress-level variation | ✅ Quantile sensitivity (τ = 0.01 to 0.50) |
| **But**: FMH connection in manuscript | ❌ **Never mentioned**. The manuscript never references FMH. The robustness tests implicitly validate it, but the theoretical link is absent. |

### Porter Hypothesis (Revisited)
> *"Environmental regulation triggers innovation in the North but imposes cost shocks on the South"*

| What was promised | Status |
|-------------------|--------|
| North benefits, South suffers | ⚠️ **Partially** — The "Green Wedge" shows North→South spillovers, but no evidence of North *benefiting*. The system shows uniform integration, not divergent outcomes. |
| Cost shock asymmetry | ❌ **Not tested** — No heterogeneous treatment effect by development status. The DiD attempts this but is flawed. |

### Adaptive Market Hypothesis (AMH) for Crypto
> *"As digital assets mature, they 'adapt' to macro-shocks"*

| What was promised | Status |
|-------------------|--------|
| Time-varying crypto-macro coupling | ❌ **Not tested** — No subsample analysis showing crypto's evolving role in the network (e.g., 2012–2018 vs 2019–2026). |
| BTC adapts to energy prices | ❌ **Never estimated** — No rolling correlation or time-varying copula between BTC and energy variables. |

---

## What You **Added** Beyond the Proposal (Value Assessment)

| Addition | In Proposal? | Worth Keeping? |
|----------|-------------|----------------|
| Markov Regime Switching | ❌ No | ✅ **Yes** — This is genuinely valuable. The "Hotel California" persistence finding is strong. |
| 43-variable system (vs. ~15 proposed) | ❌ No (proposal had ~15 assets) | ✅ **Yes** — The scale is impressive at a dissertation level. |
| Rust HPC Engine | ❌ No | ✅ **Yes** — Engineering contribution enabling the large system. |
| Causal inference suite (DiD, LP, Placebo) | ❌ No | ⚠️ **Mixed** — Good that you attempted it, but results are insignificant. Keep as "exploratory" only. |
| Interactive Plotly dashboards | ❌ No | ✅ **Yes** — Excellent for presentation/defense. |
| Community detection (Louvain) | ❌ No | ✅ **Yes** — Adds structural validation to the bloc classification. |
| MIDAS component | ❌ Not in this form | ⚠️ **Unclear** — The manuscript claims "MIDAS-QVAR" but the implementation is standard rolling-window QVAR, not formally MIDAS. Are you mixing frequencies? If not, drop the "MIDAS" label. |

---

## The 5 Critical Missing Pieces (Ranked)

### 🔴 1. Upper Tail (τ = 0.95) — Your Proposal Demands It

The proposal explicitly says "5th **and 95th** quantiles." This is not optional. If TCI₀.₉₅ ≈ TCI₀.₀₅, your crisis narrative collapses. If TCI₀.₉₅ << TCI₀.₀₅, you've found genuine asymmetry — one of the strongest possible findings.

**Code change**: Add `tau = 0.95` to the QVAR engine runs, then compare TCI₀.₀₅ vs TCI₀.₉₅ with a formal bootstrap test.

**File**: `04_robustness.py` → add to `run_quantile()` with τ = 0.95.

---

### 🔴 2. PoW vs PoS Comparison — Your Proposal's Unique Selling Point

This is what differentiates your paper from every other QVAR spillover study. No one has tested whether Bitcoin's energy intensity makes it structurally align with "Brown" commodities during climate shocks.

**Code change**: New function: `run_digital_energy_hypothesis()` in `02_network_analysis.py`. For each crypto (BTC, ETH, ADA), compute:
- Conditional spillover *from* energy→crypto during crisis vs. tranquil regimes
- Conditional spillover *from* crypto→South vs. crypto→North
- Test: Is BTC→South spillover > ETH→South spillover?

---

### 🟠 3. Fragmentation vs. Integration — Acknowledge the Reversal

Your proposal hypothesized *fragmentation*. Your results show *integration*. This is actually more interesting — but you never discuss it. Add a section to the manuscript explicitly addressing this: *"We hypothesized decoupling but found hyper-coupling. This suggests that climate policy creates systemic risk not through fragmentation, but through forced synchronization."*

**File**: `Dissertation_Manuscript_Full.md` — new §8.3.

---

### 🟠 4. Theoretical Framework Integration — FMH, Porter, AMH Missing

The manuscript never references the three theoretical frameworks from the proposal. These are load-bearing walls of the research design. They must appear in the paper.

**File**: `Dissertation_Manuscript_Full.md` — Chapter 2 needs expansion.

---

### 🟡 5. "MIDAS" Label — Verify or Remove

The manuscript title says "MIDAS-QVAR." MIDAS (Mixed Data Sampling) specifically means you're mixing different data frequencies (e.g., monthly macro with daily returns). If your implementation uses daily data uniformly with a rolling window, that's standard QVAR, not MIDAS. Claiming MIDAS without implementing it is a methodological misrepresentation.

**Check**: Does the Rust engine implement Almon polynomial weighting or any frequency-mixing? If yes, keep the label. If no, change to "Rolling-Window QVAR."

---

## Overall Alignment Score

| Dimension | Proposal | Implementation | Alignment |
|-----------|----------|----------------|-----------|
| Core Method (QVAR + GFEVD) | ✅ | ✅ | 🟢 Perfect |
| Data Universe (43 vars) | Smaller proposed | ✅ Larger built | 🟢 Exceeded |
| Obj 1: North-South | Fragmentation | Integration found | 🟡 Reversed (but interesting) |
| Obj 2: Digital Energy | Central hypothesis | ❌ Never tested | 🔴 **Major gap** |
| Obj 3: Asymmetric Tails | τ=0.05 AND τ=0.95 | Only τ=0.05 | 🔴 **Missing half** |
| Theory: FMH | Referenced | Never used in paper | 🟠 Missing |
| Theory: Porter | Referenced | Implicitly present | 🟡 Needs explicit link |
| Theory: AMH for Crypto | Referenced | Never tested | 🔴 **Missing** |
| Overall | — | — | **~55% aligned** |

> [!IMPORTANT]
> **Bottom line**: About half of what you proposed has been built. What you built is technically strong but doesn't cover the proposal's most unique contributions. The PoW/PoS hypothesis and the upper tail test are the two highest-value additions you can make — they are both computationally feasible and would transform this from "another QVAR paper" into something genuinely novel.
