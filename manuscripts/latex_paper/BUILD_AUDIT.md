# LaTeX Build & Audit Report — Bloc7 paper (`manuscripts/latex_paper/`)

Date: 2026-09-05. Toolchain: pdfLaTeX + BibTeX + natbib (`plainnat`), journal-agnostic `article`.
Build: `pdflatex main && bibtex main && pdflatex main && pdflatex main`.

## Result

- `main.pdf`: 27 pages. **Zero** undefined references, **zero** missing citations,
  **zero** errors, **zero** overfull boxes.
- Figures 1–5 numbered in narrative order (+ unnumbered conceptual schematic);
  Tables 1–5 in order; appendix exhibits A.1/A.2 (figs) and A.1–A.3 (tables).
- All 10 citations resolve; bibliography renders (p. 25).

## Bibliography verification

Web-verified against authoritative sources (year/journal/vol/issue/pages/DOI):
Diebold–Yilmaz 2012 (IJF 28(1):57–66) and 2014 (JoE 182(1):119–134);
Ando–Greenwood-Nimmo–Shin 2022 (MS 68(4):2401–2431);
Chatziantoniou–Gabauer–Stenfors 2021 (EL 204:109891);
Känzig 2021 (AER 111(4):1092–1125);
Pástor–Stambaugh–Taylor 2021 (JFE 142(2):550–571) and 2022 (JFE 146(2):403–424);
BIS Triennial Survey FX turnover April 2022 (no DOI; URL given).
Canonical textbook metadata, not separately web-verified:
Pesaran–Shin 1998 (EL 58(1):17–29); Koenker–Bassett 1978 (Ecta 46(1):33–50).

## Non-critical warnings remaining

1. Five `Underfull \hbox (badness 10000)` — long unbreakable strings in table
   captions/notes (file paths, CI lists). Cosmetic; no text lost.
2. Two `pdfTeX warning (dest): name{Hfootnote.N}...` — hyperref/footmisc
   interaction with `\thanks` on title/author. Cosmetic; links unaffected.

## Placeholders requiring author input

- Title is provisional (derived from manuscript content, not user-supplied).
- `\author{Author Name}` + affiliation TODO in `main.tex`.
- Appendix numbering is A.1/A.2/A.3 (journal standard); draft-manuscript
  labels A1/A2/A7 map to A.1/A.2/A.3 (comment in `main.tex`).
- Robustness figure environment sits after Table 4 within §8.3 so that
  auto-numbering matches manuscript IDs (Fig 4 = dimension, Fig 5 = robustness);
  §8.2 carries the forward pointer. No section restructured.

## Fidelity guarantees (checked)

- No empirical result, CI, p-value, window count, quantile, or figure value
  differs from `Manuscript_Bloc7_Full.md` / `Tables_Main_Bloc7.md` / CSVs.
- No Cholesky language; wedges order-invariant; τ=0.05 scope on all
  directional exhibits; Policy caveat in §7.4 text, Table 3/5 notes, §9.7, §10.
- Window grid (W500/750/1000) and Policy/MIDAS/EUR work marked deferred;
  no placeholder results or empty tables created.
- Legacy `DRAFT_paper.tex` and `latex_thesis/` untouched; no macros,
  styling, or bib entries inherited (fresh preamble).
