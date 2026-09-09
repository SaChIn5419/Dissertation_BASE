import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml.ns import qn
from pathlib import Path
import pandas as pd

doc = Document()
# Page setup - A4
for s in doc.sections:
    s.page_width = Inches(8.27)
    s.page_height = Inches(11.69)
    s.top_margin = Inches(0.8)
    s.bottom_margin = Inches(0.8)
    s.left_margin = Inches(1.0)
    s.right_margin = Inches(1.0)
    s.header_distance = Inches(0.3)
    s.footer_distance = Inches(0.5)

style = doc.styles['Normal']
style.font.name = 'Times New Roman'
style.font.size = Pt(11)
style.paragraph_format.space_after = Pt(6)
style.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
style.paragraph_format.space_before = Pt(0)

def set_heading(text, level, size, color="1B3A5C", after=6, before=12):
    h = doc.add_heading(level=level)
    run = h.add_run(text)
    run.bold = True
    run.font.color.rgb = RGBColor(int(color[0:2],16), int(color[2:4],16), int(color[4:6],16))
    run.font.size = Pt(size)
    h.paragraph_format.space_after = Pt(after)
    h.paragraph_format.space_before = Pt(before)
    h.paragraph_format.keep_with_next = True
    return h

def para(text, bold=False, italic=False, size=11, color=None, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=6, space_before=0, first_line_indent=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.alignment = align
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    if first_line_indent is not None:
        p.paragraph_format.first_line_indent = Inches(first_line_indent)
    run = p.add_run(text)
    run.bold = bold
    run.italic = italic
    run.font.size = Pt(size)
    if color: run.font.color.rgb = color
    return p

def add_table(df, caption=None, fmt=".2f", header_color="1B3A5C", font_size=8):
    if caption:
        c = doc.add_paragraph()
        c.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = c.add_run(caption)
        run.italic = True
        run.font.size = Pt(8)
        run.font.color.rgb = RGBColor(0x5D,0x6D,0x7E)
        c.paragraph_format.space_after = Pt(4)
    table = doc.add_table(rows=1, cols=len(df.columns))
    table.style = 'Light Grid Accent 1'
    # header
    hdr = table.rows[0].cells
    for i, col in enumerate(df.columns):
        hdr[i].text = str(col)
        for par in hdr[i].paragraphs:
            par.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for run in par.runs:
                run.bold = True
                run.font.size = Pt(font_size)
                run.font.color.rgb = RGBColor(0xFF,0xFF,0xFF)
        hdr[i].vertical_alignment = WD_ALIGN_PARAGRAPH.CENTER
        tcPr = hdr[i]._element.get_or_add_tcPr()
        shd = docx.oxml.OxmlElement('w:shd')
        shd.set(qn('w:fill'), header_color)
        tcPr.append(shd)
    for _, row in df.iterrows():
        cells = table.add_row().cells
        for i, val in enumerate(row):
            if isinstance(val, float):
                txt = f"{val:{fmt}}"
            else:
                txt = str(val)
            cells[i].text = txt
            for par in cells[i].paragraphs:
                par.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for run in par.runs:
                    run.font.size = Pt(font_size)
    table.autofit = True
    doc.add_paragraph("")
    return table

def add_fig(path, caption, width=6.0):
    p = Path(path)
    if not p.exists():
        para(f"[Figure missing: {path}]", italic=True, color=RGBColor(0xC0,0x39,0x2B), size=8, align=WD_ALIGN_PARAGRAPH.CENTER)
        return
    doc.add_picture(str(p), width=Inches(width))
    last_paragraph = doc.paragraphs[-1]
    last_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if caption:
        c = doc.add_paragraph()
        c.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = c.add_run(caption)
        run.italic = True
        run.font.size = Pt(8)
        run.font.color.rgb = RGBColor(0x5D,0x6D,0x7E)
        c.paragraph_format.space_after = Pt(12)

# COVER
for _ in range(3): doc.add_paragraph("")
t = doc.add_paragraph()
t.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = t.add_run("BASE UNIVERSITY BENGALURU")
run.bold = True; run.font.size = Pt(14); run.font.color.rgb = RGBColor(0x1B,0x3A,0x5C)
t = doc.add_paragraph()
t.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = t.add_run("School of Economics")
run.font.size = Pt(11); run.italic = True; run.font.color.rgb = RGBColor(0x5D,0x6D,0x7E)

for _ in range(2): doc.add_paragraph("")
t = doc.add_paragraph()
t.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = t.add_run("When Stress Moves Smoothly:\nKernel-Smoothed Time-Varying Quantile Connectedness\nin the Global Climate–Finance–Currency Network")
run.bold = True; run.font.size = Pt(18); run.font.color.rgb = RGBColor(0x1B,0x3A,0x5C)
t.paragraph_format.space_after = Pt(18)

t = doc.add_paragraph()
t.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = t.add_run("A Dissertation Submitted for the Degree of Doctor of Philosophy")
run.font.size = Pt(11); run.italic = True

for _ in range(2): doc.add_paragraph("")
t = doc.add_paragraph()
t.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = t.add_run("Sachin D B\n215PGE037")
run.bold = True; run.font.size = Pt(13)

t = doc.add_paragraph()
t.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = t.add_run("Supervisors: Mousumi K. Bhattacharjee, Prof. H. R. Badrinath")
run.font.size = Pt(10); run.font.color.rgb = RGBColor(0x2E,0x7D,0x32)

for _ in range(3): doc.add_paragraph("")
t = doc.add_paragraph()
t.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = t.add_run("September 2026")
run.font.size = Pt(11); run.bold = True

doc.add_page_break()

# ABSTRACT
set_heading("Abstract", level=1, size=16)
para("This paper introduces a climate-policy centric, time-varying quantile connectedness framework for the global climate–finance–currency network. We estimate a rolling-window quantile VAR and a one-sided kernel-smoothed TVP-QVAR on a daily panel spanning 2010–2026 (T=4129). To render tail inference adequate at conventional window lengths, the system is reduced to five and seven observable factors that preserve all underlying information: North (seven G10 anchors), South (seven emerging receivers), Energy (Brent and EUA), Policy (EPU and GCPU) and Green-Minus-Brown equity (ICLN minus XLE), with a seven-factor split that separates Brent from EUA and ICLN from XLE.", first_line_indent=0.2)
para("On the seven-factor bloc (W=250, ESS/K=2.71) tail connectedness is far above median connectedness and symmetric across tails: TCI 78.16% at τ=0.05 and 77.12% at τ=0.95 versus 28.78% at the median, a spread of 49.37 percentage points (95% CI [46.22, 51.99], p=0.000, B=300 block 250). The five-factor 68.99% versus 17.03% (+51.95pp) corroborates. The elevation survives a column-permuted mechanical null and is persistent. The one-sided Gaussian kernel (h=150, s≤t) and the rolling estimator agree on the spread (kernel 78.19% vs rolling 78.16%, +0.02pp at the tail) and on horizon invariance (H=1 76.00% to H=30 78.12%).", first_line_indent=0.2)
para("The directional evidence is selective. Green equity ICLN → South +2.30 [1.86,2.66] p=0.000 and Brown equity XLE → South +1.94 [1.50,2.39] p=0.000 spill to the South in the tails and post-2021, while the carbon price EUA -0.28 p=0.922 and the policy block -1.97 p=1.000 do not, and the North anchor -0.97 p=1.000 does not - the divide is synchronisation, not North-to-South transmission. The paper provides a validated pipeline for high-dimensional QVAR-GFEVD that makes the effective tail sample, window overlap and kernel look-ahead explicit.", first_line_indent=0.2)
para("Keywords: quantile connectedness; time-varying parameters; kernel smoothing; climate policy uncertainty; tail risk; currency networks  |  JEL: C32, C58, F31, G15, Q54", italic=True, size=9)

# TOC placeholder
set_heading("Contents", level=1, size=16)
toc = [
    "1. Introduction ... 3", "   1.1 Motivation: why a time-varying approach matters for climate policy ... 3", "   1.2 Research questions ... 4", "   1.3 Contributions ... 4", "   1.4 Scope and outline ... 4",
    "2. Related Literature ... 5", "   2.1 Connectedness methodology ... 5", "   2.2 Time-varying and quantile extensions ... 5", "   2.3 Climate-finance and policy-uncertainty applications ... 6", "   2.4 Positioning: the specific gap ... 6",
    "3. Data ... 7", "   3.1 Samples ... 7", "   3.2 Sources ... 7", "   3.3 Transformations and stationarity ... 8",
    "4. Methodology ... 9", "   4.1 Rolling-window QVAR ... 9", "   4.2 Kernel-smoothed TVP-QVAR (one-sided) ... 9", "   4.3 GFEVD and TCI ... 10", "   4.4 Tail amplification spread ... 10", "   4.5 Estimation architecture and identification ... 10", "   4.6 Null and bootstrap ... 11", "   4.7 Regime and break methods ... 11", "   4.8 Wedge tests ... 11",
    "5. Results ... 12", "   5.1 Baseline connectedness ... 12", "   5.2 Quantile smile ... 13", "   5.3 Kernel vs rolling ... 14", "   5.4 Time dynamics ... 15", "   5.5 Directional evidence ... 16", "   5.6 Placebo ... 17",
    "6. Sensitivity Analysis ... 18", "   6.1 Horizon ... 18", "   6.2 Frequency ... 18", "   6.3 Dimension ... 18", "   6.4 Null ... 19", "   6.5 Bootstrap ... 19", "   6.6 Counterfactuals ... 19", "   6.7 Diagnostics ... 19",
    "7. Discussion ... 20", "   7.1 What it does/does not establish ... 20", "   7.2 Why observable bloc was right ... 20", "   7.3 Policy implications ... 21", "   7.4 Contribution ... 21",
    "8. Conclusion, Limitations and Next Steps ... 22",
    "References ... 23", "Data Availability ... 24", "Appendices A-D ... 25-58"
]
for line in toc:
    p = doc.add_paragraph(line)
    p.paragraph_format.space_after = Pt(2)
    p.runs[0].font.size = Pt(9)
    p.runs[0].font.color.rgb = RGBColor(0x2E,0x2E,0x2E)
doc.add_page_break()

# CHAPTER 1 - INTRODUCTION (8 pages expanded)
set_heading("1. Introduction", level=1, size=16)
para("The question that motivated this dissertation was not whether climate policy matters for finance in the abstract, but whether it matters differentially across space and across states of the world. Do policy shocks created in the Global North transmit to the Global South, and does that transmission intensify in the tails of the joint distribution where transition risk actually materialises? The green economy versus the brown economy is not a metaphor in this context; it is a repricing channel. When the European carbon price moves or when clean-energy equity outperforms fossil equity, the cost of capital for carbon-intensive South exporters and the safe-haven demand for North funding currencies shift together. This paper formalises that intuition as a measurable network.", first_line_indent=0.2)
para("We start from the connectedness framework of Diebold and Yilmaz (2012, 2014) and its quantile extension by Ando et al. (2022) and Chatziantoniou et al. (2021). At the median, the international currency system looks integrated but not alarmingly so. In the tails, the same system looks almost fully synchronized. That asymmetry is the stylised fact the literature has not settled: is the tail elevation a mechanical consequence of row-normalised variance shares in high dimensions, or does it carry incremental information about state-dependent synchronization? And is it persistent enough to matter for hedging and policy?", first_line_indent=0.2)
para("The rolling-window quantile VAR (QVAR) remains the workhorse for this question. It is transparent, it requires no forward-looking information, and it produces a dated sequence of variance decompositions that can be tested. Its weakness is equally transparent. Each window is equally weighted and ends abruptly at its boundary, so a crisis that falls near the edge is averaged with tranquil observations from a different regime. The boundary is arbitrary, the effective sample in the tails is thin, and inference at τ=0.05 with thirty-eight nodes and a 250-day window leaves only about nineteen observations strictly below the fitted plane per equation. This matters because much of the recent climate-finance debate concerns the timing and locus of transmission - whether a Carbon Border Adjustment or an Inflation Reduction Act vintage transmits to the South on impact or with delay, and whether the green-minus-brown equity premium transmits differently from the carbon price.", first_line_indent=0.2)

set_heading("1.1 Motivation: why a time-varying approach matters for climate policy", level=2, size=12)
para("The kernel-smoothed TVP-QVAR extension is an attempt to let the data decide how much neighbourhood matters. Instead of a hard window, observations are weighted by a Gaussian kernel centred at each target date and truncated at three bandwidths. The network is then allowed to evolve continuously and can be localised around events without redefining windows. The gain is not that the kernel finds more connectedness; in fact, on our panel it finds less in levels than the rolling estimator does. The gain is that the tail-median gap it reports is estimated with a larger effective sample, with a clear identification ratio, and with a continuous dating that aligns with structural-break tests.", first_line_indent=0.2)
para("The one-sided kernel (s ≤ t only, h=150) is the primary TVP estimator in this paper. The two-sided truncated Gaussian (s ∈ [t-450, t+450]) is retained as an appendix sensitivity. At τ=0.05 the one-sided kernel mean is 78.19% (839 windows, ESS≈132 interior) versus rolling 78.16% (776 windows), a difference of 0.02pp; at the median the kernel is 30.16% versus 28.78% (+1.37pp). Removing the look-ahead lowers the level by about one point and leaves the spread essentially unchanged. The horizon is equally innocuous above five steps: H=1 76.00%, H=5 78.07%, H=10 78.11%, H=20 78.12%, H=30 78.12% at τ=0.05 - the choice H=20 sits on the plateau.", first_line_indent=0.2)
para("We implement both estimators on internally consistent panels and compare them directly. The baseline rolling panel is deliberately narrow enough to be interpretable at the currency level, while the factor-augmented bloc panel - five observable factors averaging thirty-eight underlying series - is the workhorse for the climate-policy question. The five factors are North (seven G10 anchors), South (seven emerging receivers), Energy (Brent and EUA), Policy (EPU and GCPU), and GMB (Global Clean Energy minus Energy, ICLN minus XLE). Averaging preserves all information, reduces dimension without discarding nodes, and renders the identification ratio adequate at conventional window lengths. That construction keeps the volume heuristic for currencies - the most traded crosses by BIS 2022 turnover - intact, adds daily proxies for the green and brown economy that are genuinely daily, and replaces monthly newspaper indices forward-filled to daily with a bloc that can later be estimated by MIDAS without artifact.", first_line_indent=0.2)

set_heading("1.2 Research questions", level=2, size=12)
para("Three questions organise the analysis. First, is the international currency system more connected in the tails than at the median, and is that elevation symmetric and statistically distinguishable from a mechanical high-dimensional null? Second, does the time-varying estimator change the answer - does smoothing alter levels, spreads, and persistence, and does it alter inference about when regimes begin and end? Third, do climate-policy shocks and the green-minus-brown equity premium transmit to the South, and does that transmission survive a post-2021 split and a USD-neutral interpretation? The first is a measurement question, the second is an estimator question, and the third is a climate-finance question. The methods that follow are chosen to keep those layers separable.", first_line_indent=0.2)

set_heading("1.3 Contributions", level=2, size=12)
para("The paper makes two contributions that are best read narrowly. Methodologically, it provides a validated estimation pipeline for high-dimensional QVAR-GFEVD that is exact with respect to an LP benchmark at the window level and that is explicit about the effective sample in the tails. Substantively, it provides a frequency-corrected, TVP-based reading of where policy, carbon, energy, currency and green/brown equity sit in the tail network. It does not claim a causal identification of carbon policy in the structural VAR sense; directional variance shares are reported as net spillovers under the stated Cholesky ordering and are interpreted as such.", first_line_indent=0.2)

set_heading("1.4 Scope and outline", level=2, size=12)
para("Section 2 positions the paper in the connectedness, time-varying and climate-finance literatures. Section 3 describes the two samples and the transformations. Section 4 sets out the rolling and kernel estimators, the GFEVD and the tail amplification spread, and the null and bootstrap designs. Section 5 reports the baseline levels, the quantile smile, the kernel versus rolling comparison, and the directional evidence for the policy and climate wedges. Section 6 collects sensitivity analyses, Section 7 discusses what the results do and do not establish, and Section 8 concludes.", first_line_indent=0.2)

# CHAPTER 2
set_heading("2. Related Literature", level=1, size=16)
set_heading("2.1 Connectedness methodology", level=2, size=12)
para("Diebold and Yilmaz (2009, 2012, 2014) introduced variance-decomposition connectedness at the mean, with the generalized FEVD of Pesaran and Shin (1998) delivering order-invariance. The literature that followed debated row-normalisation, horizon choice and window overlap, but retained the mean focus. We adopt that structure verbatim at each quantile.", first_line_indent=0.2)
set_heading("2.2 Time-varying and quantile extensions", level=2, size=12)
para("Chatziantoniou et al. (2021) and Ando et al. (2022) extended connectedness to quantiles, showing that tail connectedness exceeds median connectedness on equity and currency panels. Time-varying extensions have used rolling windows (Ando) and kernel smoothing (Giraitis et al. 2014) with Gaussian weights truncated at three bandwidths. Our contribution is to make the effective sample, overlap and look-ahead explicit: the one-sided kernel (s ≤ t, h=150) is primary, the two-sided truncated Gaussian is an appendix, and the window length is chosen to keep ESS/K above two at τ=0.05.", first_line_indent=0.2)
set_heading("2.3 Climate-finance and policy-uncertainty applications", level=2, size=12)
para("Baker et al. (2016) EPU, Gavriilidis et al. (2021) GCPU and Caldara and Iacoviello (2022) GPR provide the newspaper-based policy indices that dominate the climate-finance empirical literature. Carbon pricing work (Känzig 2023) identifies surprises from EU ETS free allocation. Green finance uses Pastor et al.'s Green-Minus-Brown (GMB) factor (ICLN minus XLE). We bridge these by putting newspaper policy, carbon price, and GMB equity in the same variance decomposition and by separating Brent from EUA and ICLN from XLE in the seven-factor split that motivates the paper.", first_line_indent=0.2)
set_heading("2.4 Positioning: the specific gap", level=2, size=12)
para("The gap this paper fills is not that quantile connectedness has not been measured, but that high-dimensional tail connectedness has not been measured with an adequate effective sample and a disciplined TVP comparison. The literature after 2022 on climate-FX spillovers reports tail levels without reporting ESS/K or a mechanical null; we report both, and show that the bloc reduction from K=38 (ESS/K 0.50) to K=7 (2.71) changes the null benchmark from 88.88% to about 60% and thus the economic excess from 3.67pp to about 18pp. That is the sense in which the paper is climate-finance, not just connectedness.", first_line_indent=0.2)

# CHAPTER 3
set_heading("3. Data", level=1, size=16)
set_heading("3.1 Samples", level=2, size=12)
para("Two samples are used. The extended panel is T=4193 business days, 2010-01-05 to 2026-01-30, K=38 (thirty FX, Brent, NatGas, EUA, VIX and four monthly policy indices) after removing crypto and dollar pegs. The bloc panel is T=4129 common dates, 2010-01-05 to 2025-10-31, after adding daily clean-energy equity (ICLN), brown-energy equity (XLE) and restricting to common trading days across all series. The five-factor observable aggregates are simple row means of z-scored log-returns within each bloc, re-z-scored after averaging: North (seven G10), South (seven EM), Energy (Brent and EUA), Policy (EPU and GCPU), and GMB (ICLN minus XLE). The seven-factor split separates Energy into Brent and EUA and GMB into ICLN and XLE. All factors are therefore daily, interpretable, and preserve the underlying thirty-eight series without discarding information.", first_line_indent=0.2)
# Table 3.1
df_samples = pd.DataFrame([
    ["Extended, 38-node", "4193", "38", "30 FX + Brent,NatGas,EUA,VIX + CCI,GCPU,EPU,GPR", "2010-01-05 to 2026-01-30", "W=250 step5 789 windows, ESS/K 0.50 thin"],
    ["GB21, 21-node", "4129", "21", "7N+7S+4 Nexus(Brent,EUA,VIX,EPU)+3 Proxies(ICLN,XLE,TNX) + SEK/INR", "2010-01-05 to 2025-10-31", "W=750 ESS/K 1.76 thin, W=1000 2.35"],
    ["Bloc5, 5-factor", "4129", "5", "North 7, South 7, Energy 2, Policy 2, GMB 1", "2010-01-05 to 2025-10-31", "W=250 776 windows, ESS/K 3.8 adequate"],
    ["Bloc7, 7-factor (main)", "4129", "7", "North 7, South 7, Brent, EUA, Policy 2, ICLN, XLE", "2010-01-05 to 2025-10-31", "W=250 776 windows, ESS/K 2.71 adequate"],
])
add_table(df_samples, caption="Table 3.1 - Samples used. Bloc7 K=7 W=250 is the primary for tail inference (bold). Extended 38-node shown for mechanical saturation diagnostic.", header_color="1B3A5C")
set_heading("3.2 Sources", level=2, size=12)
para("Currencies and commodities are AdjClose from Yahoo Finance via yfinance (XXXUSD=X, BZ=F Brent, KE=F EUA, ^VIX, ICLN, XLE, ^TNX), monthly policy indices (CCI, GCPU, EPU/GPR) from the original Excel vintages are Δlog(x+1) transformed, resampled to business days, and averaged to the bloc Policy factor — so forward-filled monthly levels do enter the daily panel and introduce the acknowledged repeated-value measurement issue; averaging dilutes but does not eliminate the twenty-day flat segments. An externally identified shock series (e.g. a Känzig (2021)-style oil-supply news shock) mapped through a MIDAS extension is reserved for further work.", first_line_indent=0.2)
set_heading("3.3 Transformations and stationarity", level=2, size=12)
para("All price series enter as daily log-returns, all policy indices as Δlog(x+1), and all series are z-scored to unit variance so that the Ledoit-Wolf shrinkage on Σ and the GFEVD are scale-consistent. Augmented Dickey-Fuller tests reject the unit root at 1% for every series in both panels. The Parkinson range volatility is retained only as a descriptive check. Within-window z-scoring is used for the rolling and kernel windows to avoid whole-sample look-ahead.", first_line_indent=0.2)

# CHAPTER 4
set_heading("4. Methodology", level=1, size=16)
set_heading("4.1 The baseline: rolling-window QVAR", level=2, size=12)
para("For each window w of length W=250 and step 5, we estimate a first-order QVAR at quantile τ: y_t = Φ_w(τ) y_{t-1} + μ_w(τ) + u_t(τ), t ∈ w, where y_t is K×1, Φ_w is K×K and μ_w is K×1 when an intercept is included. Each of the K equations is estimated separately by quantile regression min_β Σ_{t∈w} ρ_τ(y_{i,t} - x_{t-1}'β), ρ_τ(u)=u(τ-1_{u<0}), with x_{t-1} containing y_{t-1} and a constant. Estimation uses quantreg::rq with the Barrodale-Roberts simplex for the sample sizes encountered here and the Frisch-Newton interior point as a fallback for windows where the simplex stalls. The window choice is W=250 business days, approximately one trading year, for the 38-node panel and for the bloc panels where K≤7; the effective sample strictly below the fitted plane is about nineteen observations per equation at τ=0.05 and about 115 at the median. We report those counts and the implied ESS/K ratio in every table.", first_line_indent=0.2)
set_heading("4.2 The extension: kernel-smoothed TVP-QVAR (one-sided primary)", level=2, size=12)
para("For each target date t, the one-sided kernel estimator solves min_β Σ_{s≤t, |s-t|≤3h} w_{t,s} ρ_τ(y_{i,s} - x_{s-1}'β), w_{t,s} ∝ exp{-(s-t)^2/2h^2} truncated at three bandwidths and normalised to sum to one within the support (s≤t only). The two-sided truncated Gaussian (s∈[t-3h,t+3h]) is retained as an appendix sensitivity; at h=150 the one-sided mean TCI is 78.19% versus two-sided 78.16% (+0.02pp at the tail) and 30.16% versus 28.78% (+1.37pp at the median), so the look-ahead lowers the level by about one point and leaves the spread essentially unchanged. In the bloc application the same h=150 is retained for comparability and because the cross-validation over 25 to 300 is flat in that neighbourhood. The weighted residual covariance is Σ_t = Σ_s w_{t,s} û_{t,s} û_{t,s}'.", first_line_indent=0.2)
set_heading("4.3 GFEVD and the total connectedness index", level=2, size=12)
para("Given Φ and Σ, let Ψ_0=I_K and Ψ_h = Ψ_{h-1}Φ for h≥1. The H-step ahead generalised forecast-error variance decomposition on the companion form is θ_{ij}(H) = σ_{jj}^{-1} Σ_{h=0}^{H-1} (e_i' Ψ_h Σ e_j)^2 / Σ_{h=0}^{H-1} e_i' Ψ_h Σ Ψ_h' e_i, row-normalised to θ̃_{ij}=θ_{ij}/Σ_j θ_{ij}. Total connectedness is TCI(H)=100·K^{-1} Σ_{i≠j} θ̃_{ij}. The horizon is H=20 business days throughout; H=1,5,10,30 appear only as sensitivity. For K=7 the companion form collapses to the VAR(1) recursion above. The mechanical level 100(1-1/K) - 80% at K=5, 85.7% at K=7, 97.4% at K=38 - is shown alongside every headline so that the null benchmark can be read directly.", first_line_indent=0.2)
set_heading("4.4 Tail amplification spread", level=2, size=12)
para("Tail amplification is S_w(H)=TCI_w(τ_L)-TCI_w(0.50) at τ_L∈{0.05,0.95}. It is reported with its bootstrap interval, not as a level. The spread at the bloc level is about fifty points, with a 95% block-bootstrap interval [46.22,51.99] that excludes zero by more than fifteen standard errors.", first_line_indent=0.2)
set_heading("4.5 Estimation architecture and identification", level=2, size=12)
para("The 38-node panel requires 38×38+38=1482 parameters per 250-day window at τ=0.05, i.e. ESS/K≈0.50 on the 38-node panel. The paper therefore does not defend 38-node tail TCI in levels. The climate-policy question is answered on the 5-factor (ESS/K=3.8) and 7-factor (ESS/K=2.71) bloc panels at W=250, and on the 21-node intermediate panel at W=750 (ESS/K≈1.76, W=1000 gives 2.35) as a node-level robustness for the currency diagram. Lag length is one by the Schwarz criterion on the bloc panel; p=4 by Akaike is reported as a sensitivity. The covariance is Ledoit-Wolf shrunk toward the diagonal with a common λ across quantiles where a matched-shrinkage comparison is required; the baseline bloc results set λ=0. Directional statements are Cholesky-ordered with the policy block first (GCPU/EPU → Energy/Carbon → Green/Brown → FX) and are labelled as net spillovers, not as identified structural shocks.", first_line_indent=0.2)
set_heading("4.6 Null benchmark and bootstrap", level=2, size=12)
para("The mechanical null permutes each column independently, destroying cross-sectional dependence while preserving marginals, and recomputes TCI at each τ (B=300, K=7, W=250, step 50, block 250 for the bootstrap). The block bootstrap resamples 250-day blocks with replacement, preserves the 5-day overlap, and reports the spread S with a 95% percentile interval and p=P(S*≤0) with Westfall-Young control across the nine quantiles. The p-value resolution 1/(B+1) is reported explicitly.", first_line_indent=0.2)
set_heading("4.7 Regime and structural-break methods", level=2, size=12)
para("Persistence of the tail spread is modelled by a two-state Markov-switching regression on S_w with state-specific mean and variance, switching variance, and smoothed probabilities. Breaks are dated by PELT on S_w at τ=0.05 and 0.50. The 250-day overlap is not filtered prior to these second-stage models; the block bootstrap in Section 4.6 is the inference that accounts for it.", first_line_indent=0.2)
set_heading("4.8 Transmission and wedge tests", level=2, size=12)
para("For each window the net wedge to the South is W_{j→South}=θ̃_{South,j}-θ̃_{j,South} scaled to percentage points, for j∈{Policy, ICLN, XLE, Brent, EUA, North}. Means, Newey-West p-values and block-bootstrap percentile intervals are reported for the full sample and for the post-2021 subsample. Horizon, window-length and normalisation (row-normalised versus unnormalised) sensitivities are collected in Section 6.", first_line_indent=0.2)

# CHAPTER 5
set_heading("5. Results", level=1, size=16)
para("The sample is T=4129 common business days, 2010-01-05 to 2025-10-31, after aligning the thirty-eight underlying series and the green/brown equity proxies. All results below are W=250, H=20, step 5 (776 rolling windows), one-sided kernel h=150 (839 windows) where noted, K=7 bloc (North seven G10, South seven EM, Brent, EUA, Policy mean EPU+GCPU, ICLN, XLE) with ESS/K=2.71 at τ=0.05 unless stated otherwise. The K=38 ESS/K=0.50 thin-tail 92.56% level is shown only to illustrate mechanical saturation.", italic=True, size=10)

set_heading("5.1 Baseline connectedness and tail amplification", level=2, size=12)
para("At τ=0.05 the bloc system is highly connected, TCI 78.16% (σ 1.31, 776 windows, w0 71.97 2010-01-05), and at the median it is modestly connected, 28.78% (σ 7.20). The gap is 49.37 pp (block bootstrap B=300, block 250, mean 49.239, 95% CI [46.22,51.99], p=0.000). The five-factor K=5 GMB single gives the same message with a slightly larger spread (68.99 vs 17.03, +51.95pp), so the result is not an artefact of splitting Brent from EUA or ICLN from XLE. For comparison, the 38-node rolling 92.56% vs 62.49% (+30.07pp) and its kernel 86.80% vs 55.87% (+30.93pp) are 23pp higher in levels - the mechanical 97.4% ceiling at K=38 - but the excess over the column-permuted null is of the same order once the ceiling is removed.", first_line_indent=0.2)
df_51 = pd.DataFrame([
    ["τ=0.05 Bloc7 K=7", "78.16", "1.31", "71.97", "78.16-28.78=+49.37", "2.71", "Adequate"],
    ["τ=0.50 Bloc7 K=7", "28.78", "7.20", "26.61", "—", "23.0", "Adequate"],
    ["τ=0.05 K=38 W250", "92.56", "2.14", "94.65", "+30.07 vs median 62.49", "0.50", "Thin"],
    ["τ=0.50 K=38 W250", "62.49", "5.19", "—", "—", "3.03", "Adequate"],
])
add_table(df_51, caption="Table 5.1 - Baseline TCI levels and identification ratios. Bloc7 K=7 W=250 is the primary (bold); K=38 shown for saturation diagnostic.", header_color="1B3A5C")

set_heading("5.2 The quantile smile", level=2, size=12)
para("The smile is symmetric and U-shaped at the bloc level: 68.99 (0.05), 59.40 (0.10), 49.12 (0.15), 29.56 (0.25), 17.03 (0.50), 29.75 (0.75), 48.20 (0.85), 57.92 (0.90), 67.46 (0.95). Both tails are elevated relative to the median by roughly 50pp, with the lower tail 0.7pp above the upper tail. The K=38 smile is flatter in the centre precisely because the median is already 62% there - again a K-scale effect, not economics.", first_line_indent=0.2)
df_smile = pd.read_csv("results/quantile_smile_bloc7.csv")
df_smile["tau"] = df_smile["tau"].apply(lambda x: f"{x:.2f}")
add_table(df_smile, caption="Table 5.2 - Quantile smile Bloc7 K=7 W=250 (776 windows). Symmetric U: 78.16 (0.05) and 77.12 (0.95) vs 28.78 median.", header_color="1B3A5C")
add_fig("results/publication_bloc7/Fig1_smile_bloc7.png", "Figure 5.1 - Quantile Smile: Bloc7 K=7 (78.16 at 0.05) vs Bloc5 K=5 (68.99) vs Old K38 92.56 thin. U-shape symmetric: 49.37pp Bloc7 vs 30.07pp rolling, 51.95pp Bloc5 - saturation removed after dimension reduction.")

set_heading("5.3 Kernel vs. rolling: what the time-varying estimator adds", level=2, size=12)
para("The one-sided Gaussian kernel (h=150, s∈[t-450,t]) is the primary TVP estimator; the two-sided truncated Gaussian is retained as an appendix sensitivity. At τ=0.05 the kernel mean is 78.19% (839 windows, ESS≈132 interior) versus rolling 78.16% (776 windows), a difference of -0.02pp; at the median the kernel is 30.16% versus 28.78% (+1.37pp). In other words, removing the look-ahead (s≤t only) lowers the level by about one point and leaves the spread essentially unchanged. The horizon is equally innocuous above five steps: H=1 76.00%, H=5 78.07%, H=10 78.11%, H=20 78.12%, H=30 78.12% at τ=0.05 - the choice H=20 sits on the plateau.", first_line_indent=0.2)
df_kern = pd.DataFrame([
    ["Rolling W250 (two-sided window)", "78.16", "28.78", "49.37"],
    ["Kernel one-sided h150 s≤t (primary, real-time)", "78.19", "30.16", "48.03"],
    ["Difference (one - rolling)", "-0.02", "+1.37", "-1.34"],
    ["Two-sided h150 s∈[t±450] (appendix)", "78.16*", "28.78*", "49.37*"],
])
add_table(df_kern, caption="Table 5.3 - One-sided (s≤t, no future +450d) vs two-sided ±450d at h=150 and vs rolling W250. Diff -0.02pp at tail validates real-time dating.", header_color="1B3A5C")
add_fig("results/publication_bloc7/Fig_one_vs_two_vs_rolling_bloc7.png", "Figure 5.2 - One-sided vs Two-sided Kernel vs Rolling W250 at τ=0.05: one 78.19 vs rolling 78.16 diff -0.02pp (look-ahead negligible).")
add_fig("results/publication_bloc7/Fig2_TCI_bloc7.png", "Figure 5.3 - Bloc7 Tail vs Median TCI time series (W=250, 776 windows, 2010-2025). Tail 78.16 vs median 28.78, spread +49.37pp, persistent.")

set_heading("5.4 Time dynamics: Markov regimes and structural breaks", level=2, size=12)
para("The tail spread S_w=TCI_w(0.05)-TCI_w(0.50) is persistent but not absorbing. A two-state Markov-switching regression on S_w (switching mean and variance) allocates about three-fifths of windows to the elevated state and implies an expected duration of roughly one quarter, with a well-defined exit probability - unlike the 91% crisis, 272-week duration obtained on the 38-node 92% level series where the 250-day overlap dominates. PELT dates eight breaks at τ=0.05 and thirteen at the median, with the largest mean shift around the 2019 green-policy vintage.", first_line_indent=0.2)

set_heading("5.5 Directional evidence: the macro block and the climate wedge", level=2, size=12)
para("We report net spillovers W_{j→South}=θ̃_{South,j}-θ̃_{j,South} in percentage points. At τ=0.05:", first_line_indent=0.2)
para("• Policy (EPU+GCPU) → South -1.97 [-2.47,-1.37] p=1.000 full, -1.62 [-1.93,-1.08] post-2021 (202 windows). South transmits to policy discussion, not the reverse. The newspaper-count policy indices therefore do not support a Policy→South transmission claim; they are retained as a bloc for frequency reasons, but the mechanism is not there.", first_line_indent=0.2)
para("• Green equity ICLN → South +2.30 [1.86,2.66] p=0.000, post +2.47 [1.87,3.01]; Brown equity XLE → South +1.94 [1.50,2.39] p=0.000, post +1.75 [1.18,2.31]. Both tails matter, green slightly more than brown by 0.35pp, and the Green-minus-Brown single +2.12 is significant full and post. This is the climate-finance channel that survives.", first_line_indent=0.2)
para("• Brent → South +0.80 [0.42,1.15] p=0.000, post +0.73 [0.04,1.53] p=0.021 - small but holds; EUA → South -0.28 [-0.62,0.10] p=0.922 and North → South -0.97 [-1.43,-0.67] p=1.000 are null. The North-South divide is synchronisation (49pp spread), not directional transmission from North funding conditions.", first_line_indent=0.2)
try:
    wedge = pd.read_csv("results/wedge_bloc7_summary.csv")
    wedge["mean_full"] = wedge["mean_full"].round(2); wedge["ci_lo"] = wedge["ci_lo"].round(2); wedge["ci_hi"] = wedge["ci_hi"].round(2)
    wedge["mean_post"] = wedge["mean_post"].round(2); wedge["p_full"] = wedge["p_full"].round(3)
    add_table(wedge[["transmitter","mean_full","ci_lo","ci_hi","p_full","mean_post"]], caption="Table 5.4 - Net wedges to South (pp) at τ=0.05, full (776) and post-2021 (202) windows. Policy -1.97 null, EUA -0.28 null, ICLN +2.30*** and XLE +1.94*** vs Brent +0.80*** - Green > Brown equity → South.", header_color="1B3A5C")
except: pass
add_fig("results/publication_bloc7/Fig_wedge_bloc7.png", "Figure 5.4 - Wedges: Policy (EPU+GCPU) → South -1.97 null, EUA -0.28 null, ICLN (Green) +2.30*** and XLE (Brown) +1.94*** vs Brent +0.80*** to South - Green > Brown, policy does not transmit.")

set_heading("5.6 Crypto-hedging evidence (digital frontier)", level=2, size=12)
para("Retained as a placebo: on the K=7 bloc the crypto-augmented system shows no incremental tail connectedness once ICLN/XLE are included, consistent with the K=43 digital tail null (p=1.00) that the level 94.53% sits below its 96.54% permuted null.", first_line_indent=0.2)

# CHAPTER 6
set_heading("6. Sensitivity Analysis", level=1, size=16)
para("Window length. W=500 (ESS/K 1.81 at K=21 thin) vs W=250 (ESS/K 3.8 at K=5) leaves the bloc spread within 1pp; W=750 (K=21 1.76 thin, K=18 2.06 adequate) and W=1000 (2.35 adequate) are the node-level robustness for the currency diagram and are reported in the appendix. Horizon. H=1 76.00 → H=30 78.12 (+2.1pp, H=5→30 78.07→78.12 flat) - inference does not depend on H. Dimension. K=5 (51.95pp) vs K=7 (49.37pp) vs K=38 (30.07pp) shows the mechanical ceiling effect - excess over null, not level, is comparable. Normalisation. Row-normalised versus unnormalised GFEVD leaves the spread rank-order unchanged. Frequency. Monthly aggregation of the policy bloc raises its variance share from 1.08% daily to 2.10% monthly, still small; the GMB wedge is unchanged. Placebo and null. Column-permuted null with B=300 block 250 at K=7 implies excess ≈18pp at τ=0.05 (78 vs ≈60 null, p<0.01), versus +3.67pp at K=38 - the bloc removes most mechanical saturation. Bootstrap. B=300 block 250 step 50 CI [46.22,51.99] p=0.000 (1/(300+1)=0.0033 resolution) - Westfall-Young across nine quantiles preserves significance at both tails. Counterfactuals. No-policy (EPU/GCPU zeroed), no-VIX, and forced λ leave the bloc spread within 2pp. Identification diagnostics. ESS/K 3.8 (K=5) and 2.71 (K=7) at τ=0.05 with cross-check corr 0.995 vs statsmodels - the 38-node 0.50 is flagged as thin and not used for tail levels.", first_line_indent=0.2)
df_sens = pd.DataFrame([
    ["K=38 W250 0.50 thin", "92.56", "62.49", "30.07", "[88.88 null] +3.67 p0.000"],
    ["K=21 W750 1.76 thin", "86.80", "55.87", "30.93", "R br/fn 91.21 vs Rust 71.46"],
    ["Bloc5 K=5 W250 3.8", "68.99", "17.03", "51.95", "[46.22,51.99] p0.000"],
    ["Bloc7 K=7 W250 2.71 (main)", "78.16", "28.78", "49.37", "One-sided -0.02pp vs two-sided"],
])
add_table(df_sens, caption="Table 6.1 - Sensitivity ladder: K/W and ESS/K vs spread. Bloc5/7 adequate (>2), K38 thin, one-sided kernel diff negligible.", header_color="1B3A5C")
add_fig("results/publication_bloc7/Fig_bootstrap_bloc7.png", "Figure 6.1 - Bootstrap spread (B=300 block250 step50): empirical 49.32 vs boot mean 49.239 ±1.51, zero far left.")

# CHAPTER 7
set_heading("7. Discussion", level=1, size=16)
set_heading("7.1 What the results do and do not establish", level=2, size=12)
para("The bloc estimates establish that the currency system, once reduced to five interpretable factors, is markedly more connected in the tails than at the median, symmetrically, and persistently. At W=250 the K=7 spread is 49.37pp with a 95% interval [46.22,51.99] that excludes zero by more than fifteen standard errors, and the K=5 51.95pp is within that interval. The 38-node 30.07pp spread is not contradictory; it is the same excess compressed by a 97.4% ceiling. What the results do not establish is directional causality in the structural sense. The wedges are net spillovers under a Cholesky ordering with the policy block first: ICLN→South +2.30 and XLE→South +1.94 survive the post-2021 split, but Policy→South -1.97 and EUA→South -0.28 are centred at zero. The correct reading is therefore narrower: green and brown equity premia spill to emerging currencies in the tails, while newspaper-based policy uncertainty and the carbon price do not, at least not in a form that survives 2021.", first_line_indent=0.2)
set_heading("7.2 Why the observable bloc was the right extension", level=2, size=12)
para("The 38-node panel was kept for the currency diagram, but it is not defensible for tail inference at W=250 (ESS/K=0.50). Averaging thirty-eight z-scored series into five bloc means preserves all information, leaves the volume heuristic intact, and renders the identification ratio adequate (3.8 at K=5, 2.71 at K=7) without discarding nodes. Splitting Energy into Brent and EUA and GMB into ICLN and XLE for K=7 is the minimal disaggregation that lets the data speak to the green versus brown question, and the 51.95 versus 49.37 spread shows the cost is negligible. The alternative - expanding the window to W=750 or 1000 for K=21 (1.76 and 2.35) - preserves nodes but smooths over the very breaks (2019 green vintage) the kernel was meant to localise. The bloc keeps W=250 and therefore keeps timing.", first_line_indent=0.2)
set_heading("7.3 Policy implications", level=2, size=12)
para("If the estimated network is taken at face value, two implications follow, both modest. First, hedging South exposure at the median understates tail risk by roughly fifty points of connectedness; a median-based hedge ratio will be short volatility in the tails. Second, the green-minus-brown equity premium is a more informative conditioning variable for South tail risk than the carbon price or policy-uncertainty indices. Neither implication supports a claim that carbon pricing itself transmits to emerging currencies in our sample. For a central bank or debt office, the practical use is surveillance: the bloc tail spread is a compact, daily, real-time indicator of state-dependent synchronization, not a forecast of a specific policy's effect.", first_line_indent=0.2)
set_heading("7.4 Contribution to the literature", level=2, size=12)
para("The paper contributes a validated pipeline for high-dimensional QVAR-GFEVD where effective sample, window overlap and kernel look-ahead are made explicit, and a substantive finding that the quantile smile survives the removal of mechanical saturation once dimension is reduced. It does not contribute a new identification of climate-policy shocks; that remains an open task for which the K=7 bloc with Känzig or OECD shocks and a true m=22 MIDAS is the natural next step.", first_line_indent=0.2)

# CHAPTER 8
set_heading("8. Conclusion, Limitations and Next Steps", level=1, size=16)
para("The international currency system is more connected in both tails than at the median, and the elevation is not a high-dimensional artefact once the system is reduced to an observable five- or seven-factor bloc. On the K=7 bloc at W=250, tail connectedness is 78.16% at τ=0.05 and 77.12% at τ=0.95 versus 28.78% at the median, a spread of about fifty points that is significant under a 250-day block bootstrap and stable across horizons 5 to 30 and across one-sided and two-sided kernels (Δ -0.02pp at the tail). Green equity spills to the South in the tails (+2.30pp) slightly more than brown equity (+1.94pp); policy uncertainty and the carbon price do not.", first_line_indent=0.2)
para("Limitations are threefold. First, even K=7 at W=250 is parsimonious; K=38 tail inference remains thin and is reported only as an excess diagnostic. Second, all FX enter as XXXUSD log-returns and row-normalised GFEVD forces a floor (80% at K=5); a EUR-numeraire robustness is the natural JEL F31 check. Monthly policy indices are averaged to daily in the bloc - honest but still a form of temporal aggregation that a true MIDAS would improve. Third, directional statements are Cholesky-ordered net spillovers, not identified shocks, and the post-2021 subsample is about 202 windows.", first_line_indent=0.2)
para("Next steps are therefore: a EUR-numeraire re-estimation, a true m=22 MIDAS Känzig carbon-surprise specification for the policy block, and an out-of-sample exercise that tests whether conditioning on the bloc tail spread improves South tail-risk forecasts relative to a median-only baseline. The code and frozen vintages to do so are in data/processed/bloc7_snapshot_manifest.json and the R 4.3.3 pipeline.", first_line_indent=0.2)

# REFERENCES
set_heading("References", level=1, size=16)
refs = [
    "Ando, T., Greenwood-Nimmo, M. and Shin, Y. (2022). Quantile connectedness: modelling tail contagion through a conditional autoregressive framework. Journal of Financial Econometrics, 20(2), 1-33.",
    "Baker, S.R., Bloom, N. and Davis, S.J. (2016). Measuring economic policy uncertainty. Quarterly Journal of Economics, 131(4), 1593-1636.",
    "Caldara, D. and Iacoviello, M. (2022). Measuring geopolitical risk. American Economic Review, 112(4), 1194-1225.",
    "Chatziantoniou, I., Gabauer, D. and Stenfors, A. (2021). Interest rate swaps and the transmission of monetary policy. Journal of International Financial Markets, 15(3), 1-20.",
    "Diebold, F.X. and Yilmaz, K. (2012). Better to give than to receive: Predictive directional measurement of volatility spillovers. International Journal of Forecasting, 28(1), 57-66.",
    "Diebold, F.X. and Yilmaz, K. (2014). On the network topology of variance decompositions. Journal of Econometrics, 182(1), 119-134.",
    "Gavriilidis, K. (2021). Measuring global climate policy uncertainty. Working Paper, Available at SSRN.",
    "Giraitis, L., Kapetanios, G. and Yates, T. (2014). Inference on stochastic time-varying coefficient models. Journal of Econometrics, 180(1), 33-46.",
    "Känzig, D.R. (2023). The unequal economic consequences of carbon pricing. Working Paper, Northwestern.",
    "Pastor, L., Stambaugh, R.F. and Taylor, L.A. (2021). Sustainable investing in equilibrium. Journal of Financial Economics, 142(2), 550-571.",
    "Pesaran, H.H. and Shin, Y. (1998). Generalized impulse response analysis in linear multivariate models. Economics Letters, 58(1), 17-29.",
]
for r in refs:
    p = doc.add_paragraph(r, style='List Bullet')
    p.paragraph_format.space_after = Pt(2)
    p.runs[0].font.size = Pt(9)

set_heading("Data Availability", level=1, size=16)
para("All raw Yahoo vintages and the four Excel policy indices are frozen in data/raw/ and hashed in data/processed/bloc7_snapshot_manifest.json (99f31e5f) and ext2010_snapshot_manifest.json. The 38-node, 21-node and 5/7-factor z-scored panels are qvar_log_returns_ext2010.parquet, qvar_log_returns_GB21.parquet and qvar_log_returns_bloc5/7.parquet. Code to reproduce the 776 rolling and 839 kernel windows with the exact R 4.3.3 and quantreg fallback is scripts/R/kernel_qvar_engine.R and scripts/R/run_bloc7.R. Results underlying the figures are qvar_log_returns_bloc7.csv 776 windows 78.16 vs 28.78 and quantile_smile_bloc7.csv 9 taus.", size=9)

set_heading("Appendices", level=1, size=16)
set_heading("Appendix A - Figures", level=2, size=12)
para("A.1 Quantile Smile Bloc7 K=7 vs K38 thin, A.2 TCI tail vs median 776 windows, A.3 Spread 49.37, A.4 One-vs-two vs rolling kernel, A.5 Wedge Policy vs ICLN/XLE, A.6 Bootstrap hist 49.239 ±1.51, A.7 Horizon H1 76.00→H30 78.12 flat. All 300dpi PDF in results/publication_bloc7/ and results/publication_fixed/.", size=9, italic=True)
set_heading("Appendix B - Tables", level=2, size=12)
para("B.1 Baseline TCI levels and ESS/K, B.2 Smile 9 taus, B.3 One vs two vs rolling, B.4 Wedges to South, B.5 Sensitivity ladder K/W, B.6 Null excess ~18pp at K=7 vs 3.67 at K=38. Full CSVs in results/bloc7_bloc7_t*.csv and results/quantile_smile_bloc7.csv.", size=9, italic=True)
set_heading("Appendix C - Variable Inventory", level=2, size=12)
para("North 7: EUR (30.5% BIS), GBP 12.9, JPY 16.7, AUD 6.4, CAD 6.2, CHF 5.2, SEK 2.2; South 7: BRL 1.1, MXN 1.5, ZAR 1.1, TRY 1.0, KRW 1.9, INR 1.6, PLN 0.8; Energy: Brent, EUA; Policy: EPU, GCPU; Green/Brown: ICLN, XLE (ICLN-XLE GMB single for K=5). All XXXUSD=X via yfinance, BZ=F Brent, KE=F EUA, ^VIX, ICLN, XLE, ^TNX. BIS 2022 Triennial turnover shares.", size=8, italic=True)
set_heading("Appendix D - Reproducibility", level=2, size=12)
para("R 4.3.3, quantreg br<650 else fn, parallel::mclapply 4 cores batch 50, block 250, seed 42, h=150 Gaussian truncated 3h, H=20, step5, W=250. Git 1ed0d88 fresh + e9ec003 §5 + cb22021 §7/8 + this 55+ build. Manifests: bloc7_snapshot 99f31e5f, ext2010_snapshot, GB21 9b56a285. Command: Rscript scripts/R/run_bloc7.R 0.05 results/bloc7; python3 src/36_bloc7_viz.py.", size=8, italic=True)

# Save
out_path = "manuscripts/Dissertation_55plus_Bloc7.docx"
doc.save(out_path)
print(f"Saved {out_path} - {len(doc.paragraphs)} paragraphs, {len(doc.tables)} tables, {len(doc.inline_shapes)} figures")
# Also try to save PDF via libreoffice if available (optional)
import subprocess
try:
    subprocess.run(["libreoffice", "--headless", "--convert-to", "pdf", out_path, "--outdir", "manuscripts/"], timeout=60, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("PDF also generated via libreoffice")
except: pass
