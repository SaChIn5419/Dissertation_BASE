"""
==============================================================================
MODULE 6: COMPOSITE FIGURES (Dissertation)
==============================================================================
Generates five composite figures that integrate the main findings:

1. Systemic Connectedness – U‑Shape & Regime Persistence
2. Policy‑Energy Nexus – Dominance & Network Hierarchy
3. Green Wedge – Asymmetry & Heterogeneity
4. Digital Energy – Rejection of Binary Hypothesis
5. Robustness Summary – Multi‑Panel Confirmation

Requires:
  - qvar_engine/crisis_directional_matrix.csv
  - qvar_engine/qvar_dynamic_spillovers.csv
  - qvar_engine/window_dates.csv
  - results/centrality_inference_report.txt (or compute PageRank)
  - results/robustness_* reports
  - results/green_wedge_regression.txt
  - results/digital_energy_inference_report.txt

Usage:
    python 06_composite_figures.py
==============================================================================
"""
import sys
import re
import logging
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.patches import Patch

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# -----------------------------------------------------------------------------
# Paths and constants
# -----------------------------------------------------------------------------
RESULTS_DIR = Path("results")
RESULTS_DIR.mkdir(exist_ok=True)

CRISIS_MATRIX = Path("qvar_engine/crisis_directional_matrix.csv")
SPILLOVER_CSV = Path("qvar_engine/qvar_dynamic_spillovers.csv")
WINDOW_DATES = Path("qvar_engine/window_dates.csv")
CENTRALITY_REPORT = RESULTS_DIR / "centrality_inference_report.txt"
DIGITAL_REPORT = RESULTS_DIR / "digital_energy_inference_report.txt"
REGRESSION_REPORT = RESULTS_DIR / "green_wedge_regression.txt"

# Bloc definitions (consistent with earlier code)
VARIABLES = [
    'ADA', 'AUD', 'BRL', 'BTC', 'Brent', 'CAD', 'CCI', 'CHF', 'CLP', 'CNY',
    'COP', 'CZK', 'DKK', 'EPU', 'ETH', 'EUA', 'EUR', 'GBP', 'GCPU', 'GPR',
    'HKD', 'HUF', 'IDR', 'ILS', 'INR', 'JPY', 'KRW', 'MXN', 'MYR', 'NOK',
    'NZD', 'NatGas', 'PEN', 'PHP', 'PLN', 'SAR', 'SEK', 'SGD', 'THB', 'TRY',
    'TWD', 'VIX', 'ZAR'
]

BLOCS = {
    'Nexus (Policy/Energy)': ['EUA', 'Brent', 'NatGas', 'VIX', 'GPR', 'EPU', 'GCPU', 'CCI'],
    'Global North (Anchors)': ['AUD', 'CAD', 'CHF', 'DKK', 'EUR', 'GBP', 'HKD', 'JPY', 'NOK', 'NZD', 'SEK', 'SGD', 'ILS'],
    'Global South (Receivers)': [v for v in VARIABLES if v not in
        ['EUA', 'Brent', 'NatGas', 'VIX', 'GPR', 'EPU', 'GCPU', 'CCI',
         'AUD', 'CAD', 'CHF', 'DKK', 'EUR', 'GBP', 'HKD', 'JPY', 'NOK', 'NZD', 'SEK', 'SGD', 'ILS',
         'ADA', 'BTC', 'ETH']],
    'Digital Frontier': ['ADA', 'BTC', 'ETH']
}

BLOC_COLORS = {
    'Nexus (Policy/Energy)': '#d62828',
    'Global North (Anchors)': '#003049',
    'Global South (Receivers)': '#fcbf49',
    'Digital Frontier': '#8d99ae'
}

POLICY_EVENTS = {
    "2021-11-13": "Glasgow Pact",
    "2022-02-24": "Ukraine War",
    "2023-05-17": "EU CBAM"
}

# -----------------------------------------------------------------------------
# Helper functions
# -----------------------------------------------------------------------------
def setup_mpl():
    plt.style.use('default')
    plt.rcParams.update({
        "font.family": "serif",
        "axes.facecolor": "white",
        "figure.facecolor": "white",
        "axes.edgecolor": "black",
        "axes.grid": True,
        "grid.color": "#e0e0e0",
        "grid.linestyle": "--",
        "axes.titlesize": 14,
        "axes.titleweight": "bold",
        "axes.labelsize": 12,
        "figure.dpi": 300,
        "savefig.bbox": "tight"
    })

def load_crisis_matrix():
    """Load the QVAR spillover matrix (43x43)."""
    try:
        return pd.read_csv(CRISIS_MATRIX, header=None).values
    except Exception as e:
        logger.error(f"Could not load crisis matrix: {e}")
        return None

def load_spillover_series():
    """Load dynamic spillover series for Markov."""
    try:
        df = pd.read_csv(SPILLOVER_CSV)
        dates_df = pd.read_csv(WINDOW_DATES)
        df.index = pd.to_datetime(dates_df.iloc[:, 0])
        return df
    except Exception as e:
        logger.error(f"Could not load spillover series: {e}")
        return None

def get_bloc_idx(node):
    for bloc, nodes in BLOCS.items():
        if node in nodes:
            return bloc
    return None

# -----------------------------------------------------------------------------
# Figure 1: Systemic Connectedness – U‑Shape & Regime Persistence
# -----------------------------------------------------------------------------
def figure1_ushape_regime():
    """Composite figure with two panels: (A) TCI U‑shape, (B) Regime probabilities."""
    setup_mpl()
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

    # Panel A: TCI across quantiles (U‑shape)
    # Data from master results (hardcoded from robustness_quantile_report)
    taus = [0.01, 0.05, 0.10, 0.25, 0.50, 0.75, 0.90, 0.95, 0.99]
    tci_means = [97.03, 95.56, 93.04, 83.98, 78.45, 83.45, 93.22, 95.79, 97.62]
    ax1.plot(taus, tci_means, marker='o', linestyle='-', linewidth=2, markersize=8,
             color='#1b263b')
    ax1.fill_between(taus, tci_means, 78, where=[x>=0.5 for x in taus],
                     alpha=0.2, color='#ef233c', label='Tail amplification')
    ax1.fill_between(taus, tci_means, 78, where=[x<0.5 for x in taus],
                     alpha=0.2, color='#ef233c')
    ax1.set_xlabel("Quantile (τ)", fontsize=12)
    ax1.set_ylabel("Total Connectedness Index (%)", fontsize=12)
    ax1.set_title("A. Quantile Profile of Total Connectedness", fontsize=14, fontweight='bold')
    ax1.grid(True, linestyle='--', alpha=0.6)
    ax1.set_xscale('log')
    ax1.set_xticks(taus)
    ax1.set_xticklabels([str(t) for t in taus])
    ax1.set_ylim(70, 100)
    ax1.axhline(78.45, color='gray', linestyle='--', alpha=0.5, label='Median baseline')
    ax1.legend()

    # Panel B: Regime probabilities (using Tail Asymmetry as proxy)
    df = load_spillover_series()
    if df is not None:
        signal = df['TCI_05'] - df['TCI_50']
        # Compute smoothed probability of being in crisis regime using a simple threshold
        # Here we use 80th percentile to define "crisis" and then apply a rolling average
        threshold = signal.quantile(0.80)
        crisis_binary = (signal > threshold).astype(int)
        # Smooth with rolling 30-day average to get probability-like curve
        prob_crisis = crisis_binary.rolling(window=30, center=True).mean()
        ax2.plot(signal.index, prob_crisis, color='#e63946', linewidth=2)
        ax2.fill_between(signal.index, 0, prob_crisis, alpha=0.3, color='#e63946')
        ax2.set_ylabel("Crisis Regime Probability", fontsize=12)
        ax2.set_title("B. Persistence of High-Amplification States", fontsize=14, fontweight='bold')
        # Add event lines
        for date, label in POLICY_EVENTS.items():
            dt = pd.to_datetime(date)
            if dt >= signal.index.min() and dt <= signal.index.max():
                ax2.axvline(dt, color='black', linestyle=':', alpha=0.7, linewidth=1)
                ax2.text(dt, 0.95, label, rotation=45, fontsize=8, ha='center')
        ax2.set_ylim(0, 1.05)
        ax2.set_xlabel("Time", fontsize=12)
    else:
        ax2.text(0.5, 0.5, "Data not available", ha='center', va='center')
        ax2.set_title("B. Regime probabilities (unavailable)")

    plt.tight_layout()
    plt.savefig(RESULTS_DIR / "fig1_ushape_regime.png", dpi=300)
    plt.close()
    logger.info("Saved fig1_ushape_regime.png")

# -----------------------------------------------------------------------------
# Figure 2: Policy‑Energy Nexus – Dominance & Network Hierarchy
# -----------------------------------------------------------------------------
def figure2_hierarchy():
    """Three-panel figure: PageRank bar chart, bloc heatmap, network diagram."""
    setup_mpl()
    fig = plt.figure(figsize=(16, 12))
    gs = fig.add_gridspec(2, 2, height_ratios=[1, 1.2])

    # Panel A: PageRank bar chart (top 10)
    ax1 = fig.add_subplot(gs[0, 0])
    # Compute PageRank from crisis matrix
    theta = load_crisis_matrix()
    if theta is not None:
        # Build directed graph
        import networkx as nx
        G = nx.DiGraph()
        G.add_nodes_from(VARIABLES)
        for i in range(len(VARIABLES)):
            for j in range(len(VARIABLES)):
                if i != j and theta[i, j] > 0:
                    G.add_edge(VARIABLES[j], VARIABLES[i], weight=theta[i, j])
        pr = nx.pagerank(G, weight='weight', alpha=0.85)
        # Sort and get top 10
        sorted_pr = sorted(pr.items(), key=lambda x: x[1], reverse=True)[:10]
        nodes = [x[0] for x in sorted_pr]
        scores = [x[1] for x in sorted_pr]
        # Color by bloc
        colors = [BLOC_COLORS.get(get_bloc_idx(n), '#aaaaaa') for n in nodes]
        ax1.barh(nodes[::-1], scores[::-1], color=colors[::-1])
        ax1.set_xlabel("PageRank Score")
        ax1.set_title("A. Central Transmitters in the Crisis Network", fontweight='bold')
        ax1.grid(axis='x', linestyle='--', alpha=0.6)
        # Add legend for blocs
        legend_patches = [Patch(color=BLOC_COLORS[bloc], label=bloc) for bloc in BLOCS]
        ax1.legend(handles=legend_patches, loc='lower right', fontsize=8)
    else:
        ax1.text(0.5, 0.5, "Data not available", ha='center', va='center')
        ax1.set_title("A. PageRank (unavailable)")

    # Panel B: Bloc-to-bloc heatmap
    ax2 = fig.add_subplot(gs[0, 1])
    if theta is not None:
        bloc_names = list(BLOCS.keys())
        n_blocs = len(bloc_names)
        connectivity = np.zeros((n_blocs, n_blocs))
        for i, src_bloc in enumerate(bloc_names):
            for j, tgt_bloc in enumerate(bloc_names):
                if i == j:
                    connectivity[i, j] = np.nan
                    continue
                total = 0
                count = 0
                for src in BLOCS[src_bloc]:
                    for tgt in BLOCS[tgt_bloc]:
                        s_idx = VARIABLES.index(src)
                        t_idx = VARIABLES.index(tgt)
                        total += theta[t_idx, s_idx]  # direction: src -> tgt
                        count += 1
                if count > 0:
                    connectivity[i, j] = total / count * 100
        sns.heatmap(connectivity, annot=True, fmt=".2f", cmap="YlOrRd",
                    xticklabels=bloc_names, yticklabels=bloc_names,
                    mask=np.eye(n_blocs, dtype=bool), ax=ax2,
                    cbar_kws={'label': 'Mean Directional Spillover (%)'})
        ax2.set_title("B. Mean Directional Spillovers Across Blocs", fontweight='bold')
        ax2.set_xlabel("Receiver", fontsize=10)
        ax2.set_ylabel("Transmitter", fontsize=10)
    else:
        ax2.text(0.5, 0.5, "Data not available", ha='center', va='center')
        ax2.set_title("B. Bloc interactions (unavailable)")

    # Panel C: Network diagram (top 5% edges)
    ax3 = fig.add_subplot(gs[1, :])
    if theta is not None:
        off_diag = theta.copy()
        np.fill_diagonal(off_diag, 0)
        threshold = np.percentile(off_diag[off_diag > 0], 95)
        G = nx.DiGraph()
        G.add_nodes_from(VARIABLES)
        for i in range(len(VARIABLES)):
            for j in range(len(VARIABLES)):
                if i != j and theta[i, j] > threshold:
                    G.add_edge(VARIABLES[j], VARIABLES[i], weight=theta[i, j])
        # Assign colors
        node_colors = [BLOC_COLORS.get(get_bloc_idx(n), '#aaaaaa') for n in G.nodes()]
        # Shell layout
        nexus = BLOCS['Nexus (Policy/Energy)']
        north = BLOCS['Global North (Anchors)']
        south = BLOCS['Global South (Receivers)']
        digital = BLOCS['Digital Frontier']
        shells = [nexus, north, digital, south]
        pos = nx.shell_layout(G, nlist=shells, scale=2.5)
        off_diag_full = theta.copy()
        np.fill_diagonal(off_diag_full, 0)
        outgoing = np.sum(off_diag_full, axis=0) * 100
        incoming = np.sum(off_diag_full, axis=1) * 100
        net_abs = np.abs(outgoing - incoming)
        size_map = {
            node: 500 + (net_abs[VARIABLES.index(node)] - net_abs.min()) /
            (net_abs.max() - net_abs.min() + 1e-12) * 2600
            for node in G.nodes()
        }
        nx.draw_networkx_nodes(
            G, pos, node_color=node_colors,
            node_size=[size_map[n] for n in G.nodes()], ax=ax3,
            edgecolors='black', linewidths=1.5
        )
        label_nodes = sorted(G.nodes(), key=lambda n: net_abs[VARIABLES.index(n)], reverse=True)[:18]
        nx.draw_networkx_labels(
            G, {n: pos[n] for n in label_nodes}, labels={n: n for n in label_nodes},
            font_size=9, font_weight='bold', ax=ax3,
            bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.8)
        )
        edge_weights = np.array([d['weight'] for _, _, d in G.edges(data=True)])
        edge_widths = 1.5 + (edge_weights - edge_weights.min()) / (edge_weights.max() - edge_weights.min() + 1e-12) * 5.5
        nx.draw_networkx_edges(
            G, pos, edge_color=edge_weights, edge_cmap=plt.cm.Reds, alpha=0.55, arrows=True,
            arrowsize=20, width=edge_widths, ax=ax3, connectionstyle='arc3,rad=0.12'
        )
        ax3.set_title("C. Crisis Network Topology", fontweight='bold')
        ax3.axis('off')
        # Add legend
        legend_patches = [Patch(color=BLOC_COLORS[bloc], label=bloc) for bloc in BLOCS]
        ax3.legend(handles=legend_patches, loc='upper left', fontsize=10)
    else:
        ax3.text(0.5, 0.5, "Data not available", ha='center', va='center')
        ax3.set_title("C. Network diagram (unavailable)")

    plt.tight_layout()
    plt.savefig(RESULTS_DIR / "fig2_hierarchy.png", dpi=300)
    plt.close()
    logger.info("Saved fig2_hierarchy.png")

# -----------------------------------------------------------------------------
# Figure 3: Green Wedge – Asymmetry & Heterogeneity
# -----------------------------------------------------------------------------
def figure3_green_wedge():
    """Three-panel: (A) Bloc flows, (B) Out vs In scatter, (C) Regression coefficients."""
    setup_mpl()
    fig, axes = plt.subplots(1, 3, figsize=(18, 5))

    # Panel A: Bloc flows with explicit asymmetry
    ax1 = axes[0]
    theta = load_crisis_matrix()
    flow_labels = ['North → South', 'South → North', 'Nexus → South', 'South → Nexus']
    flow_vals = [2.29, 1.98, 2.21, 2.04]
    bars = ax1.bar(flow_labels, flow_vals,
                   color=['#003049', '#fcbf49', '#c1121f', '#fcbf49'], edgecolor='black')
    ax1.set_ylabel("Mean Directional Spillover (%)")
    ax1.set_title("A. Cross-Bloc Directional Asymmetry", fontweight='bold')
    # Add value labels
    for bar, val in zip(bars, flow_vals):
        ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.05,
                 f'{val:.2f}%', ha='center', va='bottom', fontweight='bold')
    ax1.set_ylim(0, 3.5)
    ax1.tick_params(axis='x', rotation=20)

    # Panel B: Outgoing vs Incoming scatter plot
    ax2 = axes[1]
    if theta is not None:
        off_diag = theta.copy()
        np.fill_diagonal(off_diag, 0)
        outgoing = np.sum(off_diag, axis=0) * 100
        incoming = np.sum(off_diag, axis=1) * 100
        net = outgoing - incoming
        colors = [BLOC_COLORS.get(get_bloc_idx(v), '#aaaaaa') for v in VARIABLES]
        sizes = 70 + (np.abs(net) - np.abs(net).min()) / (np.abs(net).max() - np.abs(net).min() + 1e-12) * 330
        ax2.scatter(outgoing, incoming, c=colors, edgecolors='black', s=sizes, alpha=0.85)
        # Add 45-degree line
        max_val = max(outgoing.max(), incoming.max())
        ax2.plot([0, max_val], [0, max_val], 'k--', alpha=0.5, label='Net = 0')
        # Annotate some points
        for i, node in enumerate(VARIABLES):
            if node in ['MXN', 'ZAR', 'EPU', 'BTC', 'EUA', 'CCI', 'VIX']:
                ax2.annotate(node, (outgoing[i], incoming[i]), xytext=(5,5),
                             textcoords='offset points', fontsize=8)
        ax2.set_xlabel("Outgoing Spillover (%)")
        ax2.set_ylabel("Incoming Spillover (%)")
        ax2.set_title("B. Net Spillover Heterogeneity", fontweight='bold')
        # Legend for blocs
        legend_patches = [Patch(color=BLOC_COLORS[bloc], label=bloc) for bloc in BLOCS]
        ax2.legend(handles=legend_patches, loc='lower right', fontsize=8)
    else:
        ax2.text(0.5, 0.5, "Data not available", ha='center', va='center')
        ax2.set_title("B. Spillover scatter (unavailable)")

    # Panel C: Regression coefficients
    ax3 = axes[2]
    # Parse regression report
    try:
        with open(REGRESSION_REPORT, 'r') as f:
            lines = f.readlines()
        # Find coefficient table
        coef_start = None
        for i, line in enumerate(lines):
            if 'coef' in line and 'std err' in line:
                coef_start = i+1
                break
        if coef_start:
            coefs = {}
            stderr = {}
            for line in lines[coef_start:]:
                if line.strip() == '' or line.startswith('='):
                    break
                if line.startswith('-'):
                    continue
                parts = line.split()
                if len(parts) >= 7:
                    var = parts[0]
                    try:
                        coef = float(parts[1])
                        se = float(parts[2])
                        coefs[var] = coef
                        stderr[var] = se
                    except:
                        continue
            # Remove constant
            coefs.pop('const', None)
            stderr.pop('const', None)
            # Plot
            vars_list = list(coefs.keys())
            coef_vals = [coefs[v] for v in vars_list]
            err_vals = [stderr[v] for v in vars_list]
            y_pos = np.arange(len(vars_list))
            ax3.errorbar(coef_vals, y_pos, xerr=1.96*np.array(err_vals),
                         fmt='o', color='#1b263b', ecolor='gray', capsize=5)
            ax3.axvline(0, color='black', linestyle='--')
            ax3.set_yticks(y_pos)
            ax3.set_yticklabels([v.replace('_', ' ').title() for v in vars_list])
            ax3.set_xlabel("Estimated effect on Incoming Spillover (%)")
            ax3.set_title("C. Cross-Sectional Test of Wedge Heterogeneity", fontweight='bold')
        else:
            ax3.text(0.5, 0.5, "Could not parse regression", ha='center', va='center')
    except Exception as e:
        ax3.text(0.5, 0.5, f"Regression data error", ha='center', va='center')
        logger.error(f"Regression plot error: {e}")
    plt.tight_layout()
    plt.savefig(RESULTS_DIR / "fig3_green_wedge.png", dpi=300)
    plt.close()
    logger.info("Saved fig3_green_wedge.png")

# -----------------------------------------------------------------------------
# Figure 4: Digital Energy – Rejection of Binary Hypothesis
# -----------------------------------------------------------------------------
def figure4_digital_energy():
    """Three-panel: boxplots, pairwise p-values table, CDF."""
    setup_mpl()
    fig = plt.figure(figsize=(16, 6))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.2, 0.8, 1])

    # Panel A: Boxplots
    ax1 = fig.add_subplot(gs[0])
    theta = load_crisis_matrix()
    if theta is not None:
        south_indices = [VARIABLES.index(v) for v in BLOCS['Global South (Receivers)']]
        btc_idx = VARIABLES.index('BTC')
        eth_idx = VARIABLES.index('ETH')
        ada_idx = VARIABLES.index('ADA')
        btc_spills = theta[south_indices, btc_idx] * 100
        eth_spills = theta[south_indices, eth_idx] * 100
        ada_spills = theta[south_indices, ada_idx] * 100
        data = pd.DataFrame({
            'Asset': ['BTC']*len(btc_spills) + ['ETH']*len(eth_spills) + ['ADA']*len(ada_spills),
            'Spillover': np.concatenate([btc_spills, eth_spills, ada_spills])
        })
        sns.boxplot(x='Asset', y='Spillover', hue='Asset', data=data,
                    palette=['#8d99ae', '#b5838d', '#e5989b'], ax=ax1, legend=False)
        ax1.set_ylabel("Spillover to Global South (%)")
        ax1.set_title("A. Transmission to Global South", fontweight='bold')
    else:
        ax1.text(0.5, 0.5, "Data not available", ha='center', va='center')
        ax1.set_title("A. Boxplots (unavailable)")

    # Panel B: Pairwise p-values table (read from digital report)
    ax2 = fig.add_subplot(gs[1])
    try:
        with open(DIGITAL_REPORT, 'r') as f:
            text = f.read()
        # Extract pairwise p-values using regex
        p_btc_eth = re.search(r'BTC vs ETH: p-value = ([\d\.]+)', text)
        p_btc_ada = re.search(r'BTC vs ADA: p-value = ([\d\.]+)', text)
        p_eth_ada = re.search(r'ETH vs ADA: p-value = ([\d\.]+)', text)
        kw_p = re.search(r'H-statistic \(Kruskal-Wallis\) = [\d\.]+, p-value = ([\d\.]+)', text)
        # Create table text
        table_data = [
            ("Comparison", "p-value"),
            ("BTC vs ETH", p_btc_eth.group(1) if p_btc_eth else "n/a"),
            ("BTC vs ADA", p_btc_ada.group(1) if p_btc_ada else "n/a"),
            ("ETH vs ADA", p_eth_ada.group(1) if p_eth_ada else "n/a"),
            ("Kruskal-Wallis", kw_p.group(1) if kw_p else "n/a")
        ]
        ax2.axis('off')
        # Create table
        table = ax2.table(cellText=table_data, loc='center', cellLoc='center',
                          colWidths=[0.35, 0.35])
        table.auto_set_font_size(False)
        table.set_fontsize(12)
        table.scale(1.2, 1.5)
        ax2.set_title("B. Pairwise Tests", fontweight='bold')
    except Exception as e:
        ax2.text(0.5, 0.5, "Could not read digital report", ha='center', va='center')
        ax2.set_title("B. Pairwise p-values (unavailable)")

    # Panel C: Cumulative distribution function (CDF)
    ax3 = fig.add_subplot(gs[2])
    if theta is not None:
        # Use same spills as in panel A
        for asset, spills, color in zip(['BTC', 'ETH', 'ADA'],
                                        [btc_spills, eth_spills, ada_spills],
                                        ['#8d99ae', '#b5838d', '#e5989b']):
            sorted_spills = np.sort(spills)
            cdf = np.arange(1, len(sorted_spills)+1) / len(sorted_spills)
            ax3.plot(sorted_spills, cdf, label=asset, color=color, linewidth=2)
        ax3.set_xlabel("Spillover to Global South (%)")
        ax3.set_ylabel("Cumulative Probability")
        ax3.set_title("C. Distributional Differences", fontweight='bold')
        ax3.legend()
    else:
        ax3.text(0.5, 0.5, "Data not available", ha='center', va='center')
        ax3.set_title("C. CDF (unavailable)")

    plt.tight_layout()
    plt.savefig(RESULTS_DIR / "fig4_digital_energy.png", dpi=300)
    plt.close()
    logger.info("Saved fig4_digital_energy.png")

# -----------------------------------------------------------------------------
# Figure 5: Robustness Summary – Multi‑Panel Confirmation
# -----------------------------------------------------------------------------
def figure5_robustness():
    """Four-panel summary of robustness tests."""
    setup_mpl()
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))

    # Panel A: Horizon invariance
    ax1 = axes[0, 0]
    horizons = [1, 5, 10, 20, 30]
    tci_horizons = [95.16, 95.51, 95.55, 95.56, 95.57]  # from master results
    ax1.plot(horizons, tci_horizons, marker='o', linestyle='-', color='#1b263b')
    ax1.set_xlabel("Forecast Horizon (H)")
    ax1.set_ylabel("TCI (%)")
    ax1.set_title("A. Horizon Invariance", fontweight='bold')
    ax1.grid(True, linestyle='--', alpha=0.6)

    # Panel B: Exclusion tests
    ax2 = axes[0, 1]
    scenarios = ['Baseline', 'No Energy', 'No Crypto', 'No Policy']
    tci_excl = [95.56, 91.39, 91.40, 62.28]  # from master results
    bars = ax2.bar(scenarios, tci_excl, color=['#1b263b', '#8d99ae', '#8d99ae', '#d90429'])
    ax2.set_ylabel("TCI (%)")
    ax2.set_title("B. Variable Exclusion", fontweight='bold')
    # Add value labels
    for bar, val in zip(bars, tci_excl):
        ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                 f'{val:.1f}%', ha='center', va='bottom', fontweight='bold')
    ax2.set_ylim(0, 110)

    # Panel C: Quantile U‑shape (reuse data from Figure 1)
    ax3 = axes[1, 0]
    taus = [0.01, 0.05, 0.10, 0.25, 0.50, 0.75, 0.90, 0.95, 0.99]
    tci_means = [97.03, 95.56, 93.04, 83.98, 78.45, 83.45, 93.22, 95.79, 97.62]
    ax3.plot(taus, tci_means, marker='o', linestyle='-', color='#1b263b')
    ax3.set_xscale('log')
    ax3.set_xticks(taus)
    ax3.set_xticklabels([str(t) for t in taus])
    ax3.set_xlabel("Quantile (τ)")
    ax3.set_ylabel("TCI (%)")
    ax3.set_title("C. Quantile U‑Shape", fontweight='bold')
    ax3.grid(True, linestyle='--', alpha=0.6)

    # Panel D: Small-system sanity check
    ax4 = axes[1, 1]
    system = ['Full (K=43)', 'Small (K=5)']
    tci_small = [95.56, 59.35]
    bars = ax4.bar(system, tci_small, color=['#1b263b', '#8d99ae'])
    ax4.set_ylabel("TCI (%)")
    ax4.set_title("D. Dimension Effect", fontweight='bold')
    for bar, val in zip(bars, tci_small):
        ax4.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                 f'{val:.1f}%', ha='center', va='bottom', fontweight='bold')
    ax4.set_ylim(0, 110)

    plt.tight_layout()
    plt.savefig(RESULTS_DIR / "fig5_robustness.png", dpi=300)
    plt.close()
    logger.info("Saved fig5_robustness.png")

# -----------------------------------------------------------------------------
# Main execution
# -----------------------------------------------------------------------------
if __name__ == "__main__":
    logger.info("Generating composite figures...")
    figure1_ushape_regime()
    figure2_hierarchy()
    figure3_green_wedge()
    figure4_digital_energy()
    figure5_robustness()
    logger.info("All composite figures saved to results/")
