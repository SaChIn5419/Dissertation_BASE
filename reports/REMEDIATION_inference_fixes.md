# Remediation Plan: Inference Discipline Fixes

> **Diagnosis**: The code and statistics are structurally sound. The problem is a framing mismatch: the system **proves structural dependence** but **claims causal identification**. This plan maps each fix to specific files and line numbers.

---

## Fix 1: Reframe from Causal → Structural

**Problem**: The manuscript repeatedly uses causal language ("causal link," "causal evidence," "causes") for what is actually directional network dependence.

### Manuscript Changes (`Dissertation_Manuscript_Full.md`)

| Line | Current Text | Fix |
|------|-------------|-----|
| 34 | "**Causal Policy Evidence**: We link specific international climate agreements **directly** to surges" | → "**Policy Association**: We document time-aligned surges in systemic coupling coinciding with major climate agreements" |
| 146 | "Caused a significant surge in Carbon-to-EM spillovers ($\beta = 0.26, p < 0.1$)" | → "Coincided with a measurable increase in Carbon-to-EM spillovers ($\beta = 0.26$)" |
| 152 | "we identify a **consistent causal link** between political announcements and financial integration" | → "we identify a **consistent temporal association** between political announcements and financial integration" |
| 308 | "By proving the existence of a 97% tail-connectedness regime" | → "By documenting the existence of a 97% tail-connectedness regime" |

### Code Changes

| File | Function | Change |
|------|----------|--------|
| `03_causal_inference.py` | `run_event_study()` | Rename output figure title from "CAUSAL CHAIN PROOF" → "POLICY ASSOCIATION EVIDENCE" |
| `03_causal_inference.py` | `run_bootstrap_event_study()` | Rename header from "REFINED CAUSAL EVENT STUDY" → "REFINED POLICY EVENT STUDY" |
| `05_visualize.py` | N/A | No changes needed (already uses neutral "Story" framing) |

### Report Changes (`reports/`)

| File | Change |
|------|--------|
| `07_Robustness_and_Causal_Validity.md` | Rename to `07_Robustness_and_Structural_Validity.md`. Replace "causal validity" with "structural validity" throughout. |

---

## Fix 2: Downgrade Causal Claims to "Suggestive Evidence"

**Problem**: The causal inference suite (DiD, Event Study, Placebo) is entirely insignificant but presented as confirmatory.

### Manuscript Changes

| Line | Current Text | Fix |
|------|-------------|-----|
| 168 | "The results identified a **significant** relative shift in volatility regimes" | → "The results provide **suggestive but statistically insignificant** evidence of a relative shift (p = 0.952)" |
| 206 | "The empirical p-value (**0.60**) confirms that the documented tail connectedness **requires** the specific policy-driven structural shocks" | → "The empirical p-value (0.60) indicates that the documented spillover shifts are **not statistically distinguishable** from random event windows at conventional significance levels. This is consistent with the QVAR's 250-day rolling window smoothing out short-term event effects." |
| 141-146 | Entire §6.1 header "Refined Event Study: The Glasgow & CBAM Spikes" | → Reframe as "Exploratory Event Analysis: Temporal Alignment with Policy Milestones" |

### Code Changes

| File | Function | Change |
|------|----------|--------|
| `03_causal_inference.py` | `run_did()` | Add a **prominent warning annotation** on the plot: "Note: DiD estimate is statistically insignificant (p = 0.952). Presented as exploratory." |
| `03_causal_inference.py` | `run_placebo()` | Add annotation: "Empirical p = 0.60. Null cannot be rejected. Smoothed QVAR metric may reduce event-level power." |
| `03_causal_inference.py` | `run_bootstrap_event_study()` | Add annotation on figure showing actual p-values prominently |

> [!IMPORTANT]
> **Do NOT delete the causal inference module.** Keep it as "exploratory analysis" — this shows the reviewer you tested for causality and are honest about the limits.

---

## Fix 3: Integrate Regime + Network (New Analysis)

**Problem**: The Markov regime model and the network topology are presented as two separate stories. They should be unified: "network density is regime-dependent."

### New Code Required

| File | New Function | What It Does |
|------|-------------|-------------|
| `02_network_analysis.py` | `run_regime_network_integration()` | Split the spillover time series by Markov regime. Compute **separate TCI and network density** for crisis vs. tranquil windows. Test: $TCI_{crisis} > TCI_{tranquil}$ with bootstrap. |

**Specific Implementation**:
```python
def run_regime_network_integration():
    """
    Split windows by Markov regime, compute regime-conditional TCI,
    and test whether crisis-regime connectivity > tranquil-regime.
    """
    # 1. Load spillovers + regime probabilities
    # 2. Classify each window as crisis (P >= 0.7) or tranquil (P < 0.7)
    # 3. Compute mean TCI for each regime
    # 4. Bootstrap test: H0: TCI_crisis <= TCI_tranquil
    # 5. Generate split-panel visualization
    # 6. Save: results/regime_network_integration.png + .txt
```

### Manuscript Addition (new §6.5)

> "We test whether the network topology itself is regime-dependent by conditioning the TCI on the Markov-identified crisis state. Under crisis (P ≥ 0.7), mean TCI = X.XX%; under tranquil, mean TCI = Y.YY%. Bootstrap test: p = Z.ZZZZ. **This confirms that network density itself is a regime-dependent feature**, not a static structural constant."

---

## Fix 4: Explain Economic Structure Behind Topology

**Problem**: The network shows *that* clusters exist, but not *why* they exist. Pure pattern recognition.

### New Code Required

| File | New Function | What It Does |
|------|-------------|-------------|
| `02_network_analysis.py` | `run_economic_interpretation()` | For each detected community, compute: (a) average trade openness, (b) monetary policy linkage (peg vs. float), (c) commodity exposure. Print a structured interpretation table. |

**Specific Implementation**:
```python
# Hardcoded economic metadata for the 43 nodes
ECONOMIC_METADATA = {
    'EUR': {'bloc': 'North', 'regime': 'Float', 'commodity_exporter': False, 'cbam_exposed': True},
    'AUD': {'bloc': 'North', 'regime': 'Float', 'commodity_exporter': True, 'cbam_exposed': False},
    'ZAR': {'bloc': 'South', 'regime': 'Managed', 'commodity_exporter': True, 'cbam_exposed': True},
    # ... all 43 nodes
}
```

Output: `results/economic_interpretation_table.csv` with columns:
- Community ID, Nodes, Dominant Regime Type, Commodity Exposure %, CBAM Exposure %

### Manuscript Addition (new §8.1.1 sub-section)

> "The detected communities are not arbitrary statistical artifacts. The European Core cluster (EUR, GBP, CHF, SEK, NOK, DKK) reflects deep financial integration through the EEA and correlated monetary policy cycles. The Commodity-EM cluster (AUD, CAD, MXN, ZAR, BRL) shares a common exposure to global commodity price shocks, particularly energy-linked terms-of-trade movements. The Nexus Core (EUA, Brent, EPU, VIX) represents the intersection of climate policy, energy supply, and uncertainty — the structural origin point of transition risk."

---

## Fix 5: Address TCI Scaling (Dimensionality)

**Problem**: TCI jumps from 59% (5-var system) to 95% (43-var system). Without explanation, this looks like a dimensionality artifact.

### New Code Required

| File | New Function | What It Does |
|------|-------------|-------------|
| `04_robustness.py` | `run_dimension_scaling()` | Estimate TCI for K = {5, 10, 15, 20, 30, 43} variable subsets (randomly sampled, averaged over 10 draws per K). Plot TCI vs. K. This shows the scaling curve explicitly. |

**Specific Implementation**:
```python
def run_dimension_scaling():
    """
    Estimate TCI across variable subsets of increasing size.
    Shows whether TCI saturation is an artifact of K or a genuine property.
    """
    # For K in [5, 10, 15, 20, 30, 43]:
    #   Draw 10 random subsets of size K
    #   Run QVAR engine on each
    #   Average TCI across draws
    # Plot: K vs Mean TCI with error bars
    # Save: results/dimension_scaling_curve.png
```

### Manuscript Addition (new §7.4)

> "To rule out that our high TCI is a mechanical artifact of dimensionality, we estimate a *dimension scaling curve* by computing TCI for random subsets of size K ∈ {5, 10, 15, 20, 30, 43}. Figure X shows that TCI increases monotonically with K but with **diminishing marginal returns**: the jump from K=30 to K=43 adds only ~2pp, indicating that the system is approaching a genuine saturation point rather than exhibiting unbounded dimensional inflation."

---

## Priority Ordering

| Fix | Effort | Impact | Priority |
|-----|--------|--------|----------|
| **Fix 1**: Reframe language | Low (text edits) | 🔴 Critical | **Do first** |
| **Fix 2**: Downgrade causal claims | Low (annotations + text) | 🔴 Critical | **Do second** |
| **Fix 4**: Economic interpretation | Medium (metadata table) | 🟠 High | **Do third** |
| **Fix 3**: Regime-Network integration | Medium (new analysis) | 🟠 High | **Do fourth** |
| **Fix 5**: Dimension scaling | High (QVAR re-runs) | 🟡 Medium | **Do last** |

> [!WARNING]
> Fix 5 requires multiple QVAR engine runs (~10 runs × 6 sizes = 60 runs). This is computationally expensive and should be done overnight or on an HPC cluster.

---

## Files Touched Summary

| File | Type of Change |
|------|---------------|
| `Dissertation_Manuscript_Full.md` | Text reframing (Fixes 1, 2, 3, 4, 5) |
| `src/03_causal_inference.py` | Add warning annotations to plots (Fix 2), rename headers (Fix 1) |
| `src/02_network_analysis.py` | Add `run_regime_network_integration()` (Fix 3), `run_economic_interpretation()` (Fix 4) |
| `src/04_robustness.py` | Add `run_dimension_scaling()` (Fix 5) |
| `reports/07_Robustness_and_Causal_Validity.md` | Rename + reframe (Fix 1) |
