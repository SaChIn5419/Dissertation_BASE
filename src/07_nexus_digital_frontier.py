"""
==============================================================================
MODULE 7: NEXUS vs. DIGITAL FRONTIER ANALYSIS
==============================================================================
Specifically analyzes the relationship between:
- Nexus (Policy/Energy): EUA, Brent, NatGas, VIX, GPR, EPU, GCPU, CCI
- Digital Frontier: ADA, BTC, ETH

Generates:
- Static directional spillover analysis (heatmaps & net tables)
- Dynamic connection analysis (rolling correlation)
- Figure 6: Nexus-Digital Frontier Interaction
==============================================================================
"""
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

# Bloc Definitions
VARIABLES = [
    'ADA', 'AUD', 'BRL', 'BTC', 'Brent', 'CAD', 'CCI', 'CHF', 'CLP', 'CNY',
    'COP', 'CZK', 'DKK', 'EPU', 'ETH', 'EUA', 'EUR', 'GBP', 'GCPU', 'GPR',
    'HKD', 'HUF', 'IDR', 'ILS', 'INR', 'JPY', 'KRW', 'MXN', 'MYR', 'NOK',
    'NZD', 'NatGas', 'PEN', 'PHP', 'PLN', 'SAR', 'SEK', 'SGD', 'THB', 'TRY',
    'TWD', 'VIX', 'ZAR'
]

NEXUS = ['EUA', 'Brent', 'NatGas', 'VIX', 'GPR', 'EPU', 'GCPU', 'CCI']
DIGITAL = ['ADA', 'BTC', 'ETH']

# Map names to Indices
NEXUS_IDX = [VARIABLES.index(v) for v in NEXUS]
DIGITAL_IDX = [VARIABLES.index(v) for v in DIGITAL]

def setup_style():
    plt.style.use('default')
    plt.rcParams.update({
        "font.family": "serif", "axes.facecolor": "white",
        "figure.facecolor": "white", "axes.edgecolor": "black",
        "axes.grid": True, "grid.color": "#e0e0e0", "grid.linestyle": "--",
        "axes.titlesize": 16, "axes.titleweight": "bold",
        "axes.labelsize": 12, "figure.dpi": 300, "savefig.bbox": "tight"
    })

def run_nexus_digital_analysis():
    setup_style()
    os.makedirs("results", exist_ok=True)
    
    # 1. Load Static Crisis Matrix
    try:
        theta_matrix = pd.read_csv("qvar_engine/crisis_directional_matrix.csv", header=None).values
    except FileNotFoundError:
        print("Error: crisis_directional_matrix.csv not found.")
        return

    # Extract Sub-matrices
    # Direction: Column (Sender) -> Row (Receiver)
    # Note: In 02_network_analysis.py, theta_matrix[ri, ti] is sender ti -> receiver ri
    
    nexus_to_digital = theta_matrix[np.ix_(DIGITAL_IDX, NEXUS_IDX)] * 100
    digital_to_nexus = theta_matrix[np.ix_(NEXUS_IDX, DIGITAL_IDX)] * 100
    
    # Calculate Net
    mean_nexus_to_digital = np.mean(nexus_to_digital)
    mean_digital_to_nexus = np.mean(digital_to_nexus)
    net_spillover = mean_nexus_to_digital - mean_digital_to_nexus
    
    # 2. Dynamic Correlation (Rolling)
    try:
        returns = pd.read_parquet("data/processed/qvar_log_returns.parquet")
    except FileNotFoundError:
        print("Error: qvar_log_returns.parquet not found.")
        returns = None

    rolling_corr = None
    if returns is not None:
        nexus_ret = returns[NEXUS].mean(axis=1)
        digital_ret = returns[DIGITAL].mean(axis=1)
        # Handle cases where index might be different
        common_idx = returns.index
        rolling_corr = pd.Series(np.nan, index=common_idx)
        valid_corr = nexus_ret.rolling(window=250).corr(digital_ret)
        rolling_corr.update(valid_corr)

    # 3. STATISTICAL REPORT
    with open("results/nexus_digital_inference_report.txt", "w") as f:
        f.write("=" * 70 + "\n")
        f.write("NEXUS vs. DIGITAL FRONTIER: INFERENCE REPORT\n")
        f.write("=" * 70 + "\n\n")
        f.write("BLOC DEFINITIONS\n")
        f.write(f"  Nexus Group: {', '.join(NEXUS)}\n")
        f.write(f"  Digital Frontier: {', '.join(DIGITAL)}\n\n")
        
        f.write("-" * 70 + "\n")
        f.write("STATIC SPILLOVER INTENSITY (\u03C4=0.05 QVAR)\n")
        f.write("-" * 70 + "\n")
        f.write(f"  Nexus \u2192 Digital (Avg): {mean_nexus_to_digital:.4f}%\n")
        f.write(f"  Digital \u2192 Nexus (Avg): {mean_digital_to_nexus:.4f}%\n")
        f.write(f"  Net Nexus Transmission: {net_spillover:+.4f}%\n\n")
        
        f.write("  PAIRWISE INTERACTION MATRIX (Nexus \u2192 Digital)\n")
        f.write(f"  {'':<10}")
        for n in NEXUS: f.write(f"{n:>10}")
        f.write("\n")
        for i, d in enumerate(DIGITAL):
            f.write(f"  {d:<10}")
            for j, n in enumerate(NEXUS):
                f.write(f"{nexus_to_digital[i, j]:>10.2f}")
            f.write("\n")
        f.write("\n")

        # t-test for difference (Flattened)
        t_stat, p_val = stats.ttest_ind(nexus_to_digital.flatten(), digital_to_nexus.flatten())
        f.write(f"  Difference Test (t-test): t={t_stat:.4f}, p={p_val:.6f}\n")
        f.write("  Verdict: " + ("SIGNIFICANT" if p_val < 0.05 else "NON-SIGNIFICANT") + "\n\n")
        
        if rolling_corr is not None:
            f.write("-" * 70 + "\n")
            f.write("DYNAMIC CONNECTION (Rolling Correlation)\n")
            f.write("-" * 70 + "\n")
            f.write(f"  Mean Correlation: {rolling_corr.mean():.4f}\n")
            f.write(f"  Standard Deviation: {rolling_corr.std():.4f}\n")
            f.write(f"  Min/Max: {rolling_corr.min():.4f} / {rolling_corr.max():.4f}\n")
            f.write("=" * 70 + "\n")

    # 4. VISUALIZATION (FIGURE 6)
    fig = plt.figure(figsize=(16, 12))
    gs = fig.add_gridspec(2, 2)
    
    # Panel A: Pairwise Heatmap (Nexus -> Digital)
    ax1 = fig.add_subplot(gs[0, 0])
    sns.heatmap(nexus_to_digital, annot=True, fmt=".2f", cmap="YlOrRd", 
                xticklabels=NEXUS, yticklabels=DIGITAL, ax=ax1, cbar_kws={'label': 'Spillover (%)'})
    ax1.set_title("A. Impact of Nexus Shocks on Digital Assets", fontweight='bold')
    ax1.set_xlabel("Transmitter (Nexus)")
    ax1.set_ylabel("Receiver (Digital)")

    # Panel B: Pairwise Heatmap (Digital -> Nexus)
    ax2 = fig.add_subplot(gs[0, 1])
    sns.heatmap(digital_to_nexus, annot=True, fmt=".2f", cmap="Blues", 
                xticklabels=DIGITAL, yticklabels=NEXUS, ax=ax2, cbar_kws={'label': 'Spillover (%)'})
    ax2.set_title("B. Impact of Digital Shocks on Nexus", fontweight='bold')
    ax2.set_xlabel("Transmitter (Digital)")
    ax2.set_ylabel("Receiver (Nexus)")

    # Panel C: Net Spillover Comparison
    ax3 = fig.add_subplot(gs[1, 0])
    labels = ['Nexus \u2192 Digital', 'Digital \u2192 Nexus']
    values = [mean_nexus_to_digital, mean_digital_to_nexus]
    ax3.bar(labels, values, color=['#d62828', '#003049'], alpha=0.8, edgecolor='black')
    ax3.set_ylabel("Mean Spillover (%)")
    ax3.set_title("C. Directional Intensity Comparison", fontweight='bold')
    for i, v in enumerate(values):
        ax3.text(i, v + 0.05, f"{v:.2f}%", ha='center', fontweight='bold')

    # Panel D: Dynamic Connection (Rolling Correlation)
    ax4 = fig.add_subplot(gs[1, 1])
    if rolling_corr is not None and not rolling_corr.isna().all():
        valid_data = rolling_corr.dropna()
        ax4.plot(valid_data.index, valid_data, color='#1b263b', linewidth=2)
        ax4.axhline(0, color='black', linestyle='--', alpha=0.3)
        ax4.fill_between(valid_data.index, 0, valid_data, alpha=0.1, color='#1b263b')
        ax4.set_title("D. Phase Alignment: Rolling Correlation (250d)", fontweight='bold')
        ax4.set_ylabel("Correlation")
        ax4.set_xlabel("Time")
    else:
        ax4.text(0.5, 0.5, "Returns data unavailable or insufficient", ha='center')

    plt.suptitle("Figure 6: Policy-Energy Nexus vs. Digital Frontier (Crisis Spillovers)", fontsize=22, y=1.02, fontweight='bold')
    plt.tight_layout()
    plt.savefig("results/fig6_nexus_digital.png", dpi=300)
    print(">> Saved: results/fig6_nexus_digital.png")

if __name__ == "__main__":
    run_nexus_digital_analysis()
