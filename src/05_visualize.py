"""
==============================================================================
MODULE 5: VISUALIZATION SUITE (Significant Results Only)
==============================================================================
Generates publication-ready figures and interactive plots for the dissertation.
Only statistically significant results are visualized.

Usage:
    python 05_visualize.py wedge        # Green Wedge 3-panel (TCI, Cum Spillover, Amplification)
    python 05_visualize.py wedge_explain # Dedicated Green Wedge explainer figure
    python 05_visualize.py tci          # TCI dual visualization
    python 05_visualize.py interactive  # Plotly master timeline + Markov
    python 05_visualize.py regression   # Plot regression coefficients (from green_wedge_regression.txt)
    python 05_visualize.py all          # Run all
    python 05_visualize.py --help       # Show help

Output Files:
    results/green_wedge_a_tci.png               # Panel A: Systemic connectivity
    results/green_wedge_b_carbon.png            # Panel B: Cumulative wedge
    results/green_wedge_c_fiat.png              # Panel C: Amplification mechanism
    results/master_summary_figure.png           # 3-panel master figure
    results/green_wedge_explainer.png           # Dedicated explanatory wedge figure
    results/midas_qvar_tci_dual_visualization.png
    results/regression_coefficients.png         # Regression coefficient plot
    results/interactive/interactive_master_timeline.html
    results/interactive/interactive_markov_regimes.html
==============================================================================
"""
import sys
import argparse
import logging
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Plotly is optional; only import if needed
try:
    import plotly.graph_objects as go
    from plotly.subplots import make_subplots
    PLOTLY_AVAILABLE = True
except ImportError:
    PLOTLY_AVAILABLE = False

# -----------------------------------------------------------------------------
# Configuration
# -----------------------------------------------------------------------------
# Create output directories
RESULTS_DIR = Path("results")
INTERACTIVE_DIR = RESULTS_DIR / "interactive"
RESULTS_DIR.mkdir(exist_ok=True)
INTERACTIVE_DIR.mkdir(exist_ok=True)

# Logging
logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Colors
COLORS = {
    "tci_tail": "#1b263b",
    "tci_base": "#8d99ae",
    "brent_regime": "#edf2f4",
    "carbon_pos": "#2b9348",
    "carbon_neg": "#d90429",
    "spread": "#3a86ff",
    "stress": "#ef233c",
    "policy": "#2b9348",
    "shock": "#d90429",
    "trade": "#3a86ff",
    "grid": "#f0f0f0",
    "bg": "white",
    "text": "black"
}

# Key policy events
POLICY_EVENTS = {
    "2021-11-13": "Glasgow Pact (Policy)",
    "2022-02-24": "Ukraine War (Shock)",
    "2023-05-17": "EU CBAM (Trade)"
}

# Data file paths
SPILLOVER_CSV = Path("qvar_engine/qvar_dynamic_spillovers.csv")
WINDOW_DATES_CSV = Path("qvar_engine/window_dates.csv")
PARKINSON_VOL_CSV = Path("data/processed/qvar_parkinson_vol.csv")
REGRESSION_RESULTS_TXT = RESULTS_DIR / "green_wedge_regression.txt"

# -----------------------------------------------------------------------------
# Helper functions
# -----------------------------------------------------------------------------
def setup_mpl():
    """Configure matplotlib for publication-ready figures."""
    plt.style.use('default')
    plt.rcParams.update({
        "font.family": "serif",
        "axes.facecolor": COLORS["bg"],
        "figure.facecolor": COLORS["bg"],
        "axes.edgecolor": "black",
        "axes.grid": True,
        "grid.color": COLORS["grid"],
        "grid.linestyle": "--",
        "axes.titlesize": 16,
        "axes.titleweight": "bold",
        "axes.labelsize": 12,
        "figure.dpi": 300,
        "savefig.bbox": "tight"
    })

def _event_color(label):
    """Return a color for the given event label."""
    if "Policy" in label:
        return COLORS["policy"]
    if "Shock" in label:
        return COLORS["shock"]
    if "Trade" in label:
        return COLORS["trade"]
    return COLORS["text"]

def _draw_events(ax, df_index):
    """Add vertical lines and annotations for key policy events."""
    y_top = ax.get_ylim()[1]
    for date, label in POLICY_EVENTS.items():
        dt = pd.to_datetime(date)
        if dt >= df_index.min() and dt <= df_index.max():
            color = _event_color(label)
            ax.axvline(dt, color=color, linestyle=':', alpha=0.4, linewidth=2.5)
            ax.text(dt, y_top * 0.96, f' {label.split(" (")[0]}', rotation=0,
                    color=color, fontsize=12, fontweight='bold', ha='center', va='top',
                    bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=color, alpha=1.0, lw=2))

def load_data():
    """Load spillover and volatility data, aligning indices."""
    try:
        df = pd.read_csv(SPILLOVER_CSV)
        dates_df = pd.read_csv(WINDOW_DATES_CSV)
        df.index = pd.to_datetime(dates_df.iloc[:, 0])
    except Exception as e:
        logger.error(f"Failed to load spillover data: {e}")
        return None

    # Load Parkinson volatility for Brent to identify high‑volatility regimes
    try:
        vols = pd.read_csv(PARKINSON_VOL_CSV, index_col=0)
        vols.index = pd.to_datetime(vols.index)
        # Rolling mean over 250 days to smooth
        df['Brent_Vol_Support'] = vols['Brent'].rolling(250).mean().reindex(df.index).ffill()
    except Exception as e:
        logger.warning(f"Could not load Parkinson volatility: {e}")
        df['Brent_Vol_Support'] = np.nan

    return df

# -----------------------------------------------------------------------------
# Figure generation functions
# -----------------------------------------------------------------------------
def run_green_wedge():
    """Generate the Green Wedge 3‑panel figure and a combined master figure."""
    setup_mpl()
    df = load_data()
    if df is None:
        return

    # Prepare data
    cum_spillover = df['EUA_to_South_05'].cumsum()
    spread = df['TCI_05'] - df['TCI_50']
    mean_spread = spread.mean()
    brent_threshold = df['Brent_Vol_Support'].median() if not df['Brent_Vol_Support'].isna().all() else 0

    # ---------- Panel A: TCI ----------
    fig_a, ax_a = plt.subplots(figsize=(16, 10))
    ax_a.plot(df.index, df['TCI_05'], color=COLORS["tci_tail"], linewidth=5,
              label='Tail Risk (τ=0.05)')
    ax_a.plot(df.index, df['TCI_50'], color=COLORS["tci_base"], linewidth=2, alpha=0.5,
              label='Median Baseline (τ=0.50)')
    if not df['Brent_Vol_Support'].isna().all():
        ax_a.fill_between(df.index, 80, 100,
                          where=(df['Brent_Vol_Support'] > brent_threshold),
                          color=COLORS["brent_regime"], alpha=0.5,
                          label='Energy Volatility Regime')
    ax_a.set_title("Panel A: Global Systemic Connectivity (Boot. p < 0.0001)",
                   fontsize=24, fontweight='bold', pad=50)
    ax_a.set_ylabel("Connectivity Index (%)", fontsize=16, fontweight='bold')
    ax_a.set_ylim(80, 100)
    _draw_events(ax_a, df.index)
    ax_a.legend(loc='lower left', fontsize=13, framealpha=0.9)
    sns.despine(ax=ax_a)
    plt.tight_layout()
    plt.savefig(RESULTS_DIR / "green_wedge_a_tci.png", dpi=300)
    plt.close()
    logger.info("Saved green_wedge_a_tci.png")

    # ---------- Panel B: Cumulative Carbon → South Spillover ----------
    fig_b, ax_b = plt.subplots(figsize=(16, 10))
    ax_b.plot(df.index, cum_spillover, color=COLORS["tci_tail"], linewidth=5)
    ax_b.fill_between(df.index, 0, cum_spillover,
                      where=(cum_spillover < 0), color=COLORS["carbon_neg"], alpha=0.2)
    ax_b.fill_between(df.index, 0, cum_spillover,
                      where=(cum_spillover >= 0), color=COLORS["carbon_pos"], alpha=0.2)
    ax_b.axhline(0, color='black', linewidth=2)
    ax_b.set_title("Panel B: Cumulative Carbon → Global South Spillover",
                   fontsize=24, fontweight='bold', pad=50)
    ax_b.set_ylabel("Cumulative Net Spillover (%)", fontsize=16, fontweight='bold')
    _draw_events(ax_b, df.index)
    sns.despine(ax=ax_b)
    plt.tight_layout()
    plt.savefig(RESULTS_DIR / "green_wedge_b_carbon.png", dpi=300)
    plt.close()
    logger.info("Saved green_wedge_b_carbon.png")

    # ---------- Panel C: Amplification Spread ----------
    fig_c, ax_c = plt.subplots(figsize=(16, 10))
    ax_c.plot(df.index, spread, color=COLORS["spread"], linewidth=4,
              label='Tail Amplification')
    ax_c.fill_between(df.index, mean_spread, spread,
                      where=(spread > mean_spread), alpha=0.2, color=COLORS["stress"])
    ax_c.axhline(mean_spread, color='black', linestyle='--', linewidth=2, alpha=0.6)
    ax_c.set_title("Panel C: Transmission Mechanism (Tail vs. Baseline)",
                   fontsize=24, fontweight='bold', pad=50)
    ax_c.set_ylabel("Amplification Spread (pp)", fontsize=16, fontweight='bold')
    _draw_events(ax_c, df.index)
    ax_c.legend(loc='upper left', fontsize=13, framealpha=0.9)
    sns.despine(ax=ax_c)
    plt.tight_layout()
    plt.savefig(RESULTS_DIR / "green_wedge_c_fiat.png", dpi=300)
    plt.close()
    logger.info("Saved green_wedge_c_fiat.png")

    # ---------- Master Summary Figure (3 panels vertically) ----------
    fig, (m1, m2, m3) = plt.subplots(3, 1, figsize=(18, 26), sharex=True)
    # Panel I: TCI
    m1.plot(df.index, df['TCI_05'], color=COLORS["tci_tail"], linewidth=4)
    m1.set_title("I. SYSTEMIC CONNECTIVITY (τ=0.05, Boot. p < 0.0001)",
                 fontsize=20, fontweight='bold', loc='left')
    m1.set_ylim(85, 100)
    m1.set_ylabel("TCI (%)", fontsize=14, fontweight='bold')
    # Panel II: Cumulative spillover
    m2.plot(df.index, cum_spillover, color=COLORS["carbon_neg"], linewidth=3)
    m2.axhline(0, color='black', alpha=0.3)
    m2.set_title("II. CUMULATIVE CARBON→SOUTH SPILLOVER",
                 fontsize=20, fontweight='bold', loc='left')
    m2.set_ylabel("Cum. Flow (%)", fontsize=14, fontweight='bold')
    # Panel III: Amplification
    m3.plot(df.index, spread, color=COLORS["spread"], linewidth=3)
    m3.axhline(mean_spread, color='black', linestyle='--', alpha=0.3)
    m3.set_title("III. TAIL AMPLIFICATION MECHANISM",
                 fontsize=20, fontweight='bold', loc='left')
    m3.set_ylabel("Spread (pp)", fontsize=14, fontweight='bold')
    m3.set_xlabel("Timeline", fontsize=16, fontweight='bold')
    for ax in (m1, m2, m3):
        _draw_events(ax, df.index)
        sns.despine(ax=ax)
    plt.tight_layout(rect=[0, 0.03, 1, 0.96])
    plt.suptitle("MASTER SUMMARY: SYSTEMIC CLIMATE-FINANCE DIVIDE",
                 fontsize=32, fontweight='bold', y=0.99)
    plt.savefig(RESULTS_DIR / "master_summary_figure.png", dpi=300, bbox_inches='tight')
    plt.close()
    logger.info("Saved master_summary_figure.png")

def run_tci():
    """Generate the TCI dual visualization (median vs tail)."""
    setup_mpl()
    try:
        tci_df = pd.read_csv(SPILLOVER_CSV)
        dates_df = pd.read_csv(WINDOW_DATES_CSV)
        tci_df['Date'] = pd.to_datetime(dates_df.iloc[:, 0])
    except Exception as e:
        logger.error(f"Failed to load TCI data: {e}")
        return

    fig, ax = plt.subplots(figsize=(16, 8))
    ax.plot(tci_df['Date'], tci_df['TCI_05'], color='#F8766D', linewidth=2.5,
            label='Crisis (τ=0.05)')
    ax.plot(tci_df['Date'], tci_df['TCI_50'], color='#00BFC4', linewidth=1.5, alpha=0.8,
            label='Baseline (τ=0.50)')
    ax.set_title("Total Connectedness Index: 43-Variable System\n(Bootstrap Δ p < 0.0001)",
                 fontsize=20, weight='bold', pad=20)
    ax.set_ylabel("TCI (%)", fontsize=14, weight='bold')
    ax.axvline(pd.to_datetime("2022-02-24"), color='black', linestyle=':', linewidth=2,
               label='Ukraine Invasion')
    ax.set_ylim(0, 105)
    ax.legend(loc='lower left', frameon=True, shadow=True)
    plt.tight_layout()
    plt.savefig(RESULTS_DIR / "midas_qvar_tci_dual_visualization.png", dpi=300)
    logger.info("Saved midas_qvar_tci_dual_visualization.png")

def run_green_wedge_explainer():
    """Generate a dedicated Green Wedge explainer figure for thesis use."""
    setup_mpl()
    df = load_data()
    if df is None:
        return

    spread = df['TCI_05'] - df['TCI_50']
    cum_eua_south = df['EUA_to_South_05'].cumsum()
    mean_spread = spread.mean()

    event_dates = {pd.to_datetime(k): v for k, v in POLICY_EVENTS.items()}
    event_points = []
    for dt, label in event_dates.items():
        nearest_idx = df.index.get_indexer([dt], method='nearest')[0]
        event_points.append((df.index[nearest_idx], label))

    fig = plt.figure(figsize=(18, 14))
    gs = fig.add_gridspec(3, 2, height_ratios=[1.15, 1.0, 0.95], width_ratios=[1.6, 1.0])

    ax1 = fig.add_subplot(gs[0, :])
    ax1.plot(df.index, df['TCI_05'], color=COLORS["tci_tail"], linewidth=3.2, label='Tail TCI (τ=0.05)')
    ax1.plot(df.index, df['TCI_50'], color=COLORS["tci_base"], linewidth=2.0, alpha=0.95, label='Median TCI (τ=0.50)')
    ax1.fill_between(df.index, df['TCI_50'], df['TCI_05'], where=(df['TCI_05'] >= df['TCI_50']),
                     color=COLORS["stress"], alpha=0.18, label='Green Wedge amplification gap')
    for dt, label in event_points:
        ax1.axvline(dt, color='black', linestyle=':', linewidth=1.5, alpha=0.7)
        ax1.text(dt, 99.2, label.split(" (")[0], ha='center', va='top', fontsize=10,
                 bbox=dict(boxstyle="round,pad=0.18", fc="white", ec="black", alpha=0.8))
    ax1.set_ylim(75, 100)
    ax1.set_title("A. The Green Wedge as the gap between crisis and median connectedness", fontsize=18, fontweight='bold')
    ax1.set_ylabel("Total Connectedness (%)", fontweight='bold')
    ax1.legend(loc='lower left', ncol=3, frameon=True)

    ax2 = fig.add_subplot(gs[1, 0])
    ax2.plot(df.index, spread, color=COLORS["spread"], linewidth=3)
    ax2.axhline(mean_spread, color='black', linestyle='--', alpha=0.6, label=f'Mean gap = {mean_spread:.2f} pp')
    ax2.fill_between(df.index, mean_spread, spread, where=(spread >= mean_spread),
                     color=COLORS["stress"], alpha=0.22)
    for dt, label in event_points:
        ax2.axvline(dt, color=_event_color(label), linestyle=':', linewidth=1.5, alpha=0.6)
    ax2.set_title("B. Time variation in tail amplification", fontsize=16, fontweight='bold')
    ax2.set_ylabel("TCI₀.₀₅ − TCI₀.₅₀ (pp)", fontweight='bold')
    ax2.legend(loc='upper right', frameon=True)

    ax3 = fig.add_subplot(gs[1, 1])
    ax3.plot(df.index, cum_eua_south, color=COLORS["carbon_neg"], linewidth=3)
    ax3.axhline(0, color='black', linewidth=1.6)
    ax3.fill_between(df.index, 0, cum_eua_south, where=(cum_eua_south < 0),
                     color=COLORS["carbon_neg"], alpha=0.25, label='Net carbon/policy pressure on South')
    ax3.fill_between(df.index, 0, cum_eua_south, where=(cum_eua_south >= 0),
                     color=COLORS["carbon_pos"], alpha=0.2, label='Net South rebound')
    for dt, label in event_points:
        ax3.axvline(dt, color=_event_color(label), linestyle=':', linewidth=1.5, alpha=0.6)
    ax3.set_title("C. Cumulative directional pressure from EUA to the Global South", fontsize=16, fontweight='bold')
    ax3.set_ylabel("Cumulative net spillover (%)", fontweight='bold')
    ax3.legend(loc='lower left', frameon=True)

    ax4 = fig.add_subplot(gs[2, 0])
    categories = ['Bootstrap ΔTCI', 'No Energy Δ%', 'No Crypto Δ%', 'No Policy Δ%']
    values = [17.08, -4.4, -4.4, -34.8]
    bars = ax4.bar(categories, values, color=['#1b263b', '#6c757d', '#8d99ae', '#c1121f'], edgecolor='black')
    ax4.axhline(0, color='black', linewidth=1.4)
    for bar, val in zip(bars, values):
        ax4.text(bar.get_x() + bar.get_width()/2, val + (0.7 if val >= 0 else -2.2),
                 f'{val:+.1f}', ha='center', va='bottom' if val >= 0 else 'top', fontweight='bold')
    ax4.set_title("D. Structural evidence behind the wedge", fontsize=16, fontweight='bold')
    ax4.set_ylabel("Effect on connectedness", fontweight='bold')
    ax4.tick_params(axis='x', rotation=15)

    ax5 = fig.add_subplot(gs[2, 1])
    ax5.axis('off')
    explainer = (
        "How to read the Green Wedge\n\n"
        "1. The wedge opens when tail connectedness rises far above the median network.\n"
        "2. That opening is persistent rather than a one-day spike.\n"
        "3. The directional series shows the wedge is tied to cross-bloc stress transmission.\n"
        "4. Exclusion tests show policy variables matter far more than crypto or energy removal alone.\n"
        "5. The dynamic wedge is therefore a system-level amplification feature, not a cosmetic chart gap."
    )
    ax5.text(0.02, 0.98, explainer, ha='left', va='top', fontsize=13,
             bbox=dict(boxstyle="round,pad=0.45", fc="#f8f9fa", ec="#adb5bd"))

    plt.suptitle("The Green Wedge: amplification, direction, and structural support", fontsize=24, fontweight='bold', y=0.99)
    plt.tight_layout(rect=[0, 0.02, 1, 0.97])
    plt.savefig(RESULTS_DIR / "green_wedge_explainer.png", dpi=300)
    logger.info("Saved green_wedge_explainer.png")

def run_regression_figure():
    """
    Plot regression coefficients from the Green Wedge panel regression.
    Uses the file green_wedge_regression.txt (incoming spillover results).
    """
    if not REGRESSION_RESULTS_TXT.exists():
        logger.warning(f"Regression results not found at {REGRESSION_RESULTS_TXT}. Skipping.")
        return

    with open(REGRESSION_RESULTS_TXT, 'r') as f:
        lines = f.readlines()

    coef_start = None
    for i, line in enumerate(lines):
        if 'coef' in line and 'std err' in line:
            coef_start = i + 1
            break
    if coef_start is None:
        logger.error("Could not find coefficient table in regression file.")
        return

    variables, coefs, stderr, ci_low, ci_high = [], [], [], [], []
    for line in lines[coef_start:]:
        if line.strip() == '' or line.startswith('='):
            break
        if line.startswith('-'):
            continue
        parts = line.split()
        if len(parts) >= 5:
            if len(parts) >= 7:
                var = parts[0]
                try:
                    coef = float(parts[1])
                    se = float(parts[2])
                    ci_low_val = float(parts[5])
                    ci_high_val = float(parts[6])
                except ValueError:
                    continue
                variables.append(var)
                coefs.append(coef)
                stderr.append(se)
                ci_low.append(ci_low_val)
                ci_high.append(ci_high_val)

    if not variables:
        logger.error("No coefficients parsed from regression file.")
        return

    df_coef = pd.DataFrame({
        'variable': variables,
        'coef': coefs,
        'se': stderr,
        'ci_low': ci_low,
        'ci_high': ci_high
    })
    df_coef = df_coef[df_coef['variable'] != 'const'].copy()
    if df_coef.empty:
        logger.warning("No non-constant variables found.")
        return

    df_coef = df_coef.sort_values('coef', ascending=False)

    setup_mpl()
    fig, ax = plt.subplots(figsize=(8, 5))
    y_pos = np.arange(len(df_coef))
    ax.errorbar(df_coef['coef'], y_pos, xerr=1.96 * df_coef['se'],
                fmt='o', color='#1b263b', ecolor='gray', capsize=5, capthick=2, markersize=8)
    ax.axvline(0, color='black', linestyle='--', alpha=0.5)
    ax.set_yticks(y_pos)
    ax.set_yticklabels(df_coef['variable'].str.replace('_', ' ').str.title())
    ax.set_xlabel("Estimated effect on Incoming Spillover (%)", fontsize=12, fontweight='bold')
    ax.set_title("Green Wedge Regression Coefficients (95% CI)", fontsize=14, fontweight='bold')
    sns.despine(ax=ax)
    plt.tight_layout()
    plt.savefig(RESULTS_DIR / "regression_coefficients.png", dpi=300)
    logger.info("Saved regression_coefficients.png")

def run_interactive():
    """Generate interactive Plotly figures (if Plotly available)."""
    if not PLOTLY_AVAILABLE:
        logger.error("Plotly not installed. Skipping interactive plots.")
        return

    df = load_data()
    if df is None:
        return

    fig = make_subplots(
        rows=3, cols=1, shared_xaxes=True, vertical_spacing=0.08,
        subplot_titles=(
            "<b>Panel A: Systemic Connectivity (Boot. p < 0.0001)</b>",
            "<b>Panel B: Cumulative Carbon → South Spillover</b>",
            "<b>Panel C: Tail Amplification Mechanism</b>"
        )
    )

    fig.add_trace(go.Scatter(x=df.index, y=df['TCI_50'], mode='lines',
                             name='Baseline (τ=0.50)',
                             line=dict(color=COLORS["tci_base"], width=2), opacity=0.6),
                  row=1, col=1)
    fig.add_trace(go.Scatter(x=df.index, y=df['TCI_05'], mode='lines',
                             name='Tail Risk (τ=0.05)',
                             line=dict(color=COLORS["tci_tail"], width=3)),
                  row=1, col=1)

    cum_spill = df['EUA_to_South_05'].cumsum()
    fig.add_hline(y=0, line_width=2, line_color="black", row=2, col=1)
    fig.add_trace(go.Scatter(x=df.index, y=cum_spill, mode='lines',
                             name='Cumulative Spillover',
                             line=dict(color=COLORS["tci_tail"], width=3)),
                  row=2, col=1)
    y_pos = np.where(cum_spill >= 0, cum_spill, np.nan)
    y_neg = np.where(cum_spill < 0, cum_spill, np.nan)
    fig.add_trace(go.Scatter(x=df.index, y=y_pos, fill='tozeroy',
                             fillcolor=COLORS["carbon_pos"], opacity=0.2,
                             mode='none', name='South Exports'), row=2, col=1)
    fig.add_trace(go.Scatter(x=df.index, y=y_neg, fill='tozeroy',
                             fillcolor=COLORS["carbon_neg"], opacity=0.3,
                             mode='none', name='Carbon Exports'), row=2, col=1)

    spread = df['TCI_05'] - df['TCI_50']
    mean_sp = spread.mean()
    fig.add_hline(y=mean_sp, line_dash="dash", line_color="black",
                  line_width=2, opacity=0.6, row=3, col=1)
    fig.add_trace(go.Scatter(x=df.index, y=spread, mode='lines',
                             name='Amplification Gap',
                             line=dict(color=COLORS["spread"], width=2)),
                  row=3, col=1)

    fig.update_layout(
        title=dict(text="<b>Master Timeline: Significant Results Only</b>",
                   font=dict(family="Serif", size=24), y=0.98, x=0.5, xanchor='center'),
        plot_bgcolor=COLORS["bg"],
        paper_bgcolor=COLORS["bg"],
        font=dict(family="Serif", size=14),
        hovermode="x unified",
        height=1000,
        margin=dict(l=60, r=40, t=100, b=60),
        legend=dict(orientation="h", yanchor="bottom", y=1.02,
                    xanchor="center", x=0.5, bgcolor="white",
                    bordercolor="black", borderwidth=1)
    )
    fig.update_yaxes(title_text="<b>TCI (%)</b>", range=[80, 100], row=1, col=1)
    fig.update_yaxes(title_text="<b>Net Flow (%)</b>", row=2, col=1)
    fig.update_yaxes(title_text="<b>Spread (pp)</b>", row=3, col=1)
    fig.update_xaxes(title_text="<b>Timeline</b>", row=3, col=1)

    for date, label in POLICY_EVENTS.items():
        c = _event_color(label)
        fig.add_vline(x=date, line_width=2, line_dash="dot", line_color=c, opacity=0.6)
        fig.add_annotation(x=date, y=100, text=f"<b>{label.split(' (')[0]}</b>",
                           showarrow=False, font=dict(color=c, size=11),
                           bgcolor="white", bordercolor=c, borderwidth=1,
                           borderpad=2, yanchor="bottom", row=1, col=1)

    fig.write_html(INTERACTIVE_DIR / "interactive_master_timeline.html")
    logger.info("Saved interactive_master_timeline.html")

    fig2 = go.Figure()
    signal = df['TCI_05'] - df['TCI_50']
    q85 = signal.quantile(0.85)  
    fig2.add_trace(go.Scatter(x=df.index, y=signal, mode='lines',
                              name='Tail Asymmetry',
                              line=dict(color="#1b263b", width=3)))
    intervals = _get_above_threshold_intervals(signal, q85)
    for start, end in intervals:
        fig2.add_vrect(x0=start, x1=end, fillcolor=COLORS['stress'],
                       opacity=0.3, layer="below", line_width=0)
    fig2.update_layout(
        title=dict(text="<b>Regime Switching (Markov: 5/6 params significant)</b>",
                   font=dict(family="Serif", size=24), y=0.95, x=0.05, xanchor='left'),
        plot_bgcolor=COLORS["bg"],
        paper_bgcolor=COLORS["bg"],
        font=dict(family="Serif", size=14),
        xaxis=dict(showgrid=True, gridcolor=COLORS["grid"], title="<b>Timeline</b>"),
        yaxis=dict(showgrid=True, gridcolor=COLORS["grid"], title="<b>Tail Asymmetry</b>"),
        hovermode="x unified",
        margin=dict(l=80, r=40, t=100, b=80)
    )
    for date, label in POLICY_EVENTS.items():
        c = _event_color(label)
        fig2.add_vline(x=date, line_width=2, line_dash="dot", line_color=c, opacity=0.6)
        fig2.add_annotation(x=date, y=1.02, yref="paper",
                            text=f"<b>{label.split(' (')[0]}</b>",
                            showarrow=False, font=dict(color=c, size=14),
                            bgcolor="white", bordercolor=c, borderwidth=2, borderpad=4)
    fig2.write_html(INTERACTIVE_DIR / "interactive_markov_regimes.html")
    logger.info("Saved interactive_markov_regimes.html")

def _get_above_threshold_intervals(series, threshold):
    """Return list of (start, end) datetime intervals where series > threshold."""
    above = series > threshold
    in_block = False
    start = None
    intervals = []
    for date, val in above.items():
        if val and not in_block:
            in_block = True
            start = date
        elif not val and in_block:
            in_block = False
            intervals.append((start, date))
    if in_block:
        intervals.append((start, above.index[-1]))
    return intervals

# -----------------------------------------------------------------------------
# CLI entry point
# -----------------------------------------------------------------------------
def main():
    parser = argparse.ArgumentParser(description="Generate publication-ready figures.")
    parser.add_argument("stage", nargs="?", default="all",
                        choices=["wedge", "wedge_explain", "tci", "interactive", "regression", "all"],
                        help="Which figure set to generate.")
    args = parser.parse_args()

    if args.stage == "wedge":
        run_green_wedge()
    elif args.stage == "wedge_explain":
        run_green_wedge_explainer()
    elif args.stage == "tci":
        run_tci()
    elif args.stage == "interactive":
        run_interactive()
    elif args.stage == "regression":
        run_regression_figure()
    elif args.stage == "all":
        run_green_wedge()
        run_green_wedge_explainer()
        run_tci()
        run_interactive()
        run_regression_figure()
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
