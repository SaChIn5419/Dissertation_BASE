"""
==============================================================================
MODULE 3: CAUSAL INFERENCE SUITE — ARCHIVED
==============================================================================
STATUS: ALL ANALYSES IN THIS MODULE PRODUCED STATISTICALLY INSIGNIFICANT
        RESULTS AND HAVE BEEN REMOVED FROM THE ACTIVE PIPELINE.

Archived analyses and reasons for removal:
  1. Bootstrap Causal Event Study → p = 0.573, 0.500 (insignificant)
  2. Difference-in-Differences   → p = 0.952 (insignificant + methodological flaws)
  3. HAC Event Study             → Significance stars were hardcoded, not conditional
  4. Local Projections (Jordà)   → 95% CI crosses zero at nearly all horizons
  5. Placebo / Permutation Test  → p = 0.600 (insignificant)

Root cause: The QVAR spillover indices are computed over a 250-day rolling
window. Event-level tests using ±20 day windows on a 250-day smoothed metric
are fundamentally underpowered — a methodological mismatch, not a theoretical
failure. These results are preserved in the git history for transparency.

See: reports/AUDIT_statistical_significance_log.md for full documentation.
==============================================================================
"""
print("Module 03 (Causal Inference) has been archived. All results were statistically insignificant.")
print("See reports/AUDIT_statistical_significance_log.md for the full audit trail.")
