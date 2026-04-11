# Peer Review Update Log

Date: `2026-04-11`

## Purpose

This log records the manuscript and repo-facing changes made after receiving peer-review feedback that the project is strong as a state-dependent network result, but weaker as a causal explanation.

## Main Changes Made

1. Reframed the dissertation more explicitly as a **descriptive structural connectedness study** rather than a treatment-causal design.
2. Added repeated cautions that the archived causal module is not the evidentiary foundation of the thesis.
3. Rewrote directional `spillover` language so transmitter and receiver rankings are described as **relative centrality and directional dependence** inside the estimated network.
4. Added an interpretation warning that tail `TCI` values near `95%` are substantively important but unusually high, so they should be read as dense-network statistics in a broad normalized `QVAR`/`GFEVD` system.
5. Added a literature-positioning point that the repo's U-shaped tail amplification result fits the broader quantile-connectedness frontier, while the main novelty here is the **scope and architecture** of the system.
6. Added forward-looking robustness language recommending extra sensitivity checks over normalization, lag length, window length, and variable grouping.

## Files Updated

- `README.md`
- `docs/narrative/01_project_map_and_reframed_story.md`
- `docs/narrative/03_main_findings_economic_and_financial_effects.md`
- `docs/narrative/05_basis_of_claims_and_identification_limits.md`
- `docs/narrative/06_literature_contribution_methodological_novelty_and_special_value.md`
- `manuscripts/00_full_dissertation_draft.md`
- `manuscripts/04_results.md`
- `manuscripts/05_discussion_and_literature_contribution.md`
- `manuscripts/06_policy_and_institutional_implications.md`
- `manuscripts/07_conclusion_limitations_and_next_steps.md`
- `manuscripts/latex_thesis/chapters/00_abstract.tex`
- `manuscripts/latex_thesis/chapters/03_results.tex`
- `manuscripts/latex_thesis/chapters/04_discussion_and_contribution.tex`
- `manuscripts/latex_thesis/chapters/06_limitations_and_conclusion.tex`

## Net Effect On Thesis Positioning

The repo now presents the central finding as:

> A high-dimensional rolling quantile network shows that climate-finance connectedness is sharply amplified in tail states, with policy and uncertainty nodes structurally central and crisis regimes persistent.

The repo now avoids presenting the result as:

> Climate policy cleanly causes the whole system to move together.

## Follow-Up Still Worth Doing

1. Run additional normalization sensitivity checks if the dissertation will face methods-heavy examination.
2. Test alternative rolling-window and lag specifications if more robustness space is needed.
3. Keep the causal module archived and transparent, but separated from the main contribution claim.
