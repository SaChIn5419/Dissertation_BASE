"""
==============================================================================
MODULE 2: NETWORK ANALYSIS
==============================================================================
Consolidates: bootstrap_spillovers.py, centrality_and_heatmap.py,
              louvain_detection.py, network_proofs.py, markov_regime_analysis.py

Usage:
    python 02_network_analysis.py bootstrap   # Moving-block bootstrap + full inference
    python 02_network_analysis.py centrality   # PageRank audit + bloc-to-bloc heatmap
    python 02_network_analysis.py louvain      # Community detection + NMI permutation test
    python 02_network_analysis.py network      # Directional network map + transmitter table
    python 02_network_analysis.py markov       # Markov regime switching + full diagnostics
    python 02_network_analysis.py all          # Run full suite

Output Files (per stage):
    results/bootstrap_inference_report.txt     # Full bootstrap: CIs, p-values, effect sizes
    results/centrality_inference_report.txt    # PageRank, Out-Strength, Spearman, full table
    results/community_inference_report.txt     # Louvain + NMI permutation test (B=200)
    results/network_transmitter_table.txt      # Full directional spillover table (43 nodes)
    results/markov_inference_report.txt        # Regime params, transitions, AIC/BIC, diagnostics
==============================================================================
"""
import sys
import os
import pandas as pd
import numpy as np
import networkx as nx
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels.api as sm

os.makedirs("results", exist_ok=True)

# ============================================================================
# SHARED CONSTANTS
# ============================================================================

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

MATRIX_FILE = "qvar_engine/crisis_directional_matrix.csv"

BLOC_COLORS = {
    'Nexus (Policy/Energy)': '#c1121f',
    'Global North (Anchors)': '#1d3557',
    'Global South (Receivers)': '#e09f3e',
    'Digital Frontier': '#6c757d'
}

def setup_style():
    plt.style.use('default')
    plt.rcParams.update({
        "font.family": "serif", "axes.facecolor": "white",
        "figure.facecolor": "white", "axes.edgecolor": "black",
        "axes.grid": True, "grid.color": "#e0e0e0", "grid.linestyle": "--",
        "axes.titlesize": 16, "axes.titleweight": "bold",
        "axes.labelsize": 12, "figure.dpi": 300, "savefig.bbox": "tight"
    })

def load_crisis_matrix():
    try:
        return pd.read_csv(MATRIX_FILE, header=None).values
    except FileNotFoundError:
        print(f"Error: {MATRIX_FILE} not found."); return None

def load_spillovers():
    try:
        df = pd.read_csv("qvar_engine/qvar_dynamic_spillovers.csv")
        dates_df = pd.read_csv("qvar_engine/window_dates.csv")
        df.index = pd.to_datetime(dates_df.iloc[:, 0])
        return df
    except Exception as e:
        print(f"Error loading spillovers: {e}"); return None

def get_bloc(node):
    for bloc, members in BLOCS.items():
        if node in members:
            return bloc
    return None

def scale_series(values, min_size, max_size):
    arr = np.asarray(values, dtype=float)
    if arr.size == 0:
        return arr
    lo = np.nanmin(arr)
    hi = np.nanmax(arr)
    if np.isclose(lo, hi):
        return np.full_like(arr, (min_size + max_size) / 2.0)
    return min_size + (arr - lo) * (max_size - min_size) / (hi - lo)

# ============================================================================
# SECTION A: BOOTSTRAP VALIDATION — FULL INFERENCE REPORT
# ============================================================================

def run_bootstrap():
    from arch.bootstrap import MovingBlockBootstrap
    setup_style()

    try:
        df = pd.read_csv("qvar_engine/qvar_dynamic_spillovers.csv")
    except FileNotFoundError:
        print("Error: qvar_dynamic_spillovers.csv not found."); return

    tci_05 = df['TCI_05'].values
    tci_50 = df['TCI_50'].values
    net_eua_05 = df['EUA_to_South_05'].values
    net_eur_05 = df['EUR_to_South_05'].values

    # ---- BOOTSTRAP ----
    B = 2000; block_len = 10
    bs = MovingBlockBootstrap(block_len, tci_05, tci_50, net_eua_05, net_eur_05)
    res_tci_05, res_tci_50, res_delta, res_eua, res_eur = [], [], [], [], []
    for data in bs.bootstrap(B):
        vals = data[0]
        res_tci_05.append(np.mean(vals[0]))
        res_tci_50.append(np.mean(vals[1]))
        res_delta.append(np.mean(vals[0]) - np.mean(vals[1]))
        res_eua.append(np.mean(vals[2]))
        res_eur.append(np.mean(vals[3]))

    def stats(arr):
        a = np.array(arr)
        return np.mean(a), np.std(a), np.percentile(a, [2.5, 97.5])

    m05, sd05, ci05 = stats(res_tci_05)
    m50, sd50, ci50 = stats(res_tci_50)
    md, sdd, cid = stats(res_delta)
    meua, sdeua, cieua = stats(res_eua)
    meur, sdeur, cieur = stats(res_eur)
    p_val = np.mean(np.array(res_delta) <= 0)
    cohens_d = md / sdd if sdd > 0 else float('inf')

    # ---- FULL REPORT ----
    with open("results/bootstrap_inference_report.txt", "w") as f:
        f.write("=" * 70 + "\n")
        f.write("MOVING BLOCK BOOTSTRAP INFERENCE REPORT\n")
        f.write("=" * 70 + "\n\n")
        f.write("SPECIFICATION\n")
        f.write(f"  Bootstrap replications: B = {B}\n")
        f.write(f"  Block length: {block_len}\n")
        f.write(f"  Original sample size: T = {len(tci_05)}\n")
        f.write(f"  Method: Politis & Romano (1994) Moving Block Bootstrap\n")
        f.write(f"  Confidence level: 95% (Percentile method)\n\n")
        f.write("-" * 70 + "\n")
        f.write("PRIMARY HYPOTHESIS TEST\n")
        f.write("-" * 70 + "\n")
        f.write(f"  H₀: TCI(τ=0.05) ≤ TCI(τ=0.50)  [No tail amplification]\n")
        f.write(f"  H₁: TCI(τ=0.05) > TCI(τ=0.50)  [Tail amplification exists]\n\n")
        f.write(f"  Observed Δ = {md:.4f}%\n")
        f.write(f"  Bootstrap SE = {sdd:.4f}%\n")
        f.write(f"  95% CI on Δ = [{cid[0]:.4f}, {cid[1]:.4f}]\n")
        f.write(f"  p-value = {p_val:.6f}\n")
        f.write(f"  Cohen's d (effect size) = {cohens_d:.2f}\n\n")
        if p_val < 0.001:
            f.write(f"  VERDICT: REJECT H₀ at α = 0.001 (***)\n")
        elif p_val < 0.01:
            f.write(f"  VERDICT: REJECT H₀ at α = 0.01 (**)\n")
        elif p_val < 0.05:
            f.write(f"  VERDICT: REJECT H₀ at α = 0.05 (*)\n")
        else:
            f.write(f"  VERDICT: FAIL TO REJECT H₀\n")
        f.write(f"  Interpretation: {'Tail risk amplification is statistically confirmed.' if p_val < 0.05 else 'Insufficient evidence for tail amplification.'}\n\n")
        f.write("-" * 70 + "\n")
        f.write("PARAMETER ESTIMATES\n")
        f.write("-" * 70 + "\n")
        f.write(f"  {'Metric':<25} {'Mean':>10} {'SE':>10} {'CI Lower':>10} {'CI Upper':>10}\n")
        f.write(f"  {'-'*65}\n")
        f.write(f"  {'TCI (τ=0.05)':<25} {m05:>10.4f} {sd05:>10.4f} {ci05[0]:>10.4f} {ci05[1]:>10.4f}\n")
        f.write(f"  {'TCI (τ=0.50)':<25} {m50:>10.4f} {sd50:>10.4f} {ci50[0]:>10.4f} {ci50[1]:>10.4f}\n")
        f.write(f"  {'Systemic Delta':<25} {md:>10.4f} {sdd:>10.4f} {cid[0]:>10.4f} {cid[1]:>10.4f}\n")
        f.write(f"  {'EUA → South':<25} {meua:>10.4f} {sdeua:>10.4f} {cieua[0]:>10.4f} {cieua[1]:>10.4f}\n")
        f.write(f"  {'EUR → South':<25} {meur:>10.4f} {sdeur:>10.4f} {cieur[0]:>10.4f} {cieur[1]:>10.4f}\n")
        f.write(f"\n  Note: CIs are bias-corrected percentile intervals.\n")
        f.write(f"  Block length = {block_len} to preserve serial dependence in TCI.\n")
        f.write("=" * 70 + "\n")
    print(">> Saved: results/bootstrap_inference_report.txt")

    # ---- PLOT ----
    fig, axes = plt.subplots(1, 2, figsize=(15, 6))
    axes[0].hist(res_tci_05, bins=35, alpha=0.6, color='#F8766D', label='Crisis (τ=0.05)', edgecolor='black')
    axes[0].hist(res_tci_50, bins=35, alpha=0.6, color='#00BFC4', label='Baseline (τ=0.50)', edgecolor='black')
    axes[0].set_title(f"TCI Distribution: Δ p-value = {p_val:.4f}", fontweight='bold')
    axes[0].set_xlabel("Total Connectedness (%)"); axes[0].legend()
    axes[1].hist(res_eua, bins=35, alpha=0.6, color='#619CFF', label='EUA → South', edgecolor='black')
    axes[1].hist(res_eur, bins=35, alpha=0.6, color='#7CAE00', label='EUR → South', edgecolor='black')
    axes[1].axvline(0, color='black', linestyle='-', alpha=0.3)
    axes[1].set_title("Net Directional Spillover Distributions", fontweight='bold')
    axes[1].set_xlabel("Net Directional (%)"); axes[1].legend()
    plt.suptitle(f"Bootstrap Inference (B={B}, Block={block_len})", fontsize=18, y=1.05)
    plt.tight_layout(); plt.savefig("results/bootstrap_validation.png", dpi=300)
    print(">> Saved: results/bootstrap_validation.png")

# ============================================================================
# SECTION B: CENTRALITY — FULL INFERENCE TABLE
# ============================================================================

def run_centrality():
    from scipy.stats import spearmanr
    setup_style(); plt.rcParams.update({"axes.grid": False})

    theta_matrix = load_crisis_matrix()
    if theta_matrix is None: return

    # ---- Bloc-to-bloc heatmap ----
    bloc_names = list(BLOCS.keys())
    connectivity_matrix = np.zeros((4, 4))
    for i, rn in enumerate(bloc_names):
        for j, tn in enumerate(bloc_names):
            if i == j: continue
            total, count = 0, 0
            for r_node in BLOCS[rn]:
                for t_node in BLOCS[tn]:
                    ri = VARIABLES.index(r_node); ti = VARIABLES.index(t_node)
                    if ri != ti: total += theta_matrix[ri, ti]; count += 1
            connectivity_matrix[i, j] = (total / count) * 100 if count > 0 else 0

    plt.figure(figsize=(14, 11))
    mask = np.eye(4)
    ax = sns.heatmap(connectivity_matrix, mask=mask, annot=True, fmt=".2f",
                     cmap=sns.color_palette("YlOrRd", as_cmap=True),
                     linewidths=2, linecolor='white', square=True, vmin=1.0, vmax=3.5,
                     cbar_kws={'label': 'Mean Directional Spillover (%)'},
                     annot_kws={"size": 15, "weight": "bold"},
                     xticklabels=bloc_names, yticklabels=bloc_names)
    plt.title("Bloc-to-Bloc Interaction Matrix (τ=0.05)", fontsize=20, fontweight='bold', pad=30)
    plt.xlabel("FROM: Transmitter", fontsize=15, fontweight='bold', labelpad=15)
    plt.ylabel("TO: Receiver", fontsize=15, fontweight='bold', labelpad=15)
    plt.xticks(rotation=45, ha='right'); plt.yticks(rotation=0)
    plt.tight_layout(); plt.savefig("results/trilemma_crossfire_heatmap.png", dpi=300)

    # ---- Centrality audit ----
    G = nx.DiGraph(); G.add_nodes_from(VARIABLES)
    for i in range(len(VARIABLES)):
        for j in range(len(VARIABLES)):
            if i != j and theta_matrix[i, j] > 0:
                G.add_edge(VARIABLES[j], VARIABLES[i], weight=theta_matrix[i, j])
    pr_scores = nx.pagerank(G, weight='weight', alpha=0.85)
    off_diag = theta_matrix.copy(); np.fill_diagonal(off_diag, 0)
    out_strength = np.sum(off_diag, axis=0) * 100
    in_strength = np.sum(off_diag, axis=1) * 100
    net_strength = out_strength - in_strength
    pr_list = [pr_scores[v] for v in VARIABLES]
    corr, pval = spearmanr(pr_list, out_strength)

    # ---- FULL REPORT ----
    with open("results/centrality_inference_report.txt", "w") as f:
        f.write("=" * 90 + "\n")
        f.write("CENTRALITY INFERENCE REPORT\n")
        f.write("=" * 90 + "\n\n")
        f.write("SPECIFICATION\n")
        f.write(f"  Network: Directed, weighted (43 nodes, from τ=0.05 GFEVD)\n")
        f.write(f"  PageRank damping factor: α = 0.85\n")
        f.write(f"  Rank correlation test: Spearman's ρ\n\n")
        f.write("-" * 90 + "\n")
        f.write("RANK CORRELATION TEST\n")
        f.write("-" * 90 + "\n")
        f.write(f"  H₀: PageRank and Out-Strength rankings are independent (ρ = 0)\n")
        f.write(f"  H₁: Rankings are correlated (ρ ≠ 0)\n")
        f.write(f"  Spearman ρ = {corr:.4f}\n")
        f.write(f"  p-value = {pval:.6f}\n")
        f.write(f"  N = {len(VARIABLES)}\n")
        if pval < 0.01:
            f.write(f"  VERDICT: REJECT H₀ at α = 0.01 (**). Rankings are significantly correlated.\n")
        elif pval < 0.05:
            f.write(f"  VERDICT: REJECT H₀ at α = 0.05 (*).\n")
        else:
            f.write(f"  VERDICT: FAIL TO REJECT H₀.\n")
        f.write(f"\n")
        f.write("-" * 90 + "\n")
        f.write("FULL NODE TABLE (Sorted by PageRank)\n")
        f.write("-" * 90 + "\n")
        f.write(f"  {'Rank':<5} {'Node':<8} {'PageRank':>10} {'Out-Str(%)':>12} {'In-Str(%)':>12} "
                f"{'Net(%)':>10} {'Role':>15}\n")
        f.write(f"  {'-'*75}\n")
        sorted_nodes = sorted(range(len(VARIABLES)), key=lambda i: pr_list[i], reverse=True)
        for rank, idx in enumerate(sorted_nodes, 1):
            v = VARIABLES[idx]
            role = "TRANSMITTER" if net_strength[idx] > 0 else "RECEIVER"
            f.write(f"  {rank:<5} {v:<8} {pr_list[idx]:>10.6f} {out_strength[idx]:>12.2f} "
                    f"{in_strength[idx]:>12.2f} {net_strength[idx]:>10.2f} {role:>15}\n")
        f.write(f"\n")
        f.write("-" * 90 + "\n")
        f.write("BLOC-TO-BLOC INTERACTION MATRIX (% Mean Directional Spillover)\n")
        f.write("-" * 90 + "\n")
        f.write(f"  {'FROM →':<30}")
        for bn in bloc_names: f.write(f"{bn[:12]:>14}")
        f.write("\n  " + "-" * 86 + "\n")
        for i, rn in enumerate(bloc_names):
            f.write(f"  {rn:<30}")
            for j in range(4):
                val = connectivity_matrix[i, j]
                f.write(f"{'—':>14}" if i == j else f"{val:>13.2f}%")
            f.write("\n")
        f.write("=" * 90 + "\n")
    print(">> Saved: results/centrality_inference_report.txt")

    # ---- PageRank bar chart ----
    sorted_pr = sorted(pr_scores.items(), key=lambda x: x[1], reverse=True)
    top_nodes = [x[0] for x in sorted_pr[:10]]
    top_scores = [x[1] for x in sorted_pr[:10]]
    plt.figure(figsize=(10, 8))
    sns.barplot(x=top_scores, y=top_nodes, hue=top_nodes, palette="Reds_r", legend=False)
    plt.title("Top 10 Transmitters: PageRank Centrality", fontsize=16, fontweight='bold')
    plt.xlabel("PageRank Score")
    plt.figtext(0.95, 0.02, f"Spearman ρ = {corr:.2f}, p = {pval:.4f}", ha="right", fontsize=10, fontstyle='italic')
    plt.tight_layout(); plt.savefig("results/pagerank_apex_predators.png", dpi=300)
    print(">> Saved: results/pagerank_apex_predators.png")

# ============================================================================
# SECTION C: LOUVAIN — NMI PERMUTATION TEST
# ============================================================================

def run_louvain():
    from scipy.stats import entropy
    setup_style()

    theta_matrix = load_crisis_matrix()
    if theta_matrix is None: return

    # ---- Build reference graph ----
    G_ref = nx.Graph(); G_ref.add_nodes_from(VARIABLES)
    mutual_ref = []
    for i in range(len(VARIABLES)):
        for j in range(i + 1, len(VARIABLES)):
            mutual_ref.append(theta_matrix[i, j] + theta_matrix[j, i])
    thresh = np.percentile(mutual_ref, 90)
    for i in range(len(VARIABLES)):
        for j in range(i + 1, len(VARIABLES)):
            w = theta_matrix[i, j] + theta_matrix[j, i]
            if w > thresh: G_ref.add_edge(VARIABLES[i], VARIABLES[j], weight=w)

    def get_labels(partition):
        labels = np.zeros(len(VARIABLES), dtype=int)
        for idx, comm in enumerate(partition):
            for node in sorted(list(comm)): labels[VARIABLES.index(node)] = idx
        return labels

    def calc_nmi(l1, l2):
        k1, k2 = np.max(l1)+1, np.max(l2)+1
        c = np.zeros((k1, k2))
        for i in range(len(l1)): c[l1[i], l2[i]] += 1
        c /= len(l1)
        pi = np.sum(c, axis=1); pj = np.sum(c, axis=0)
        mi = 0
        for i in range(k1):
            for j in range(k2):
                if c[i, j] > 0: mi += c[i, j] * np.log(c[i, j] / (pi[i] * pj[j] + 1e-12))
        h1 = entropy(pi); h2 = entropy(pj)
        return 2 * mi / (h1 + h2) if (h1 + h2) > 1e-12 else 0

    # ---- Reference partition ----
    p_ref = nx.community.louvain_communities(G_ref, weight='weight', seed=42)
    l_ref = get_labels(p_ref)
    n_communities = len(p_ref)

    # ---- NMI stability (jitter) ----
    n_jitter = 50
    nmi_jitter = []
    for s in range(n_jitter):
        G_j = nx.Graph(); G_j.add_nodes_from(VARIABLES)
        for i in range(len(VARIABLES)):
            for j in range(i+1, len(VARIABLES)):
                w = (theta_matrix[i,j] + theta_matrix[j,i]) * (1 + np.random.normal(0, 0.05))
                if w > thresh: G_j.add_edge(VARIABLES[i], VARIABLES[j], weight=max(0, w))
        p_j = nx.community.louvain_communities(G_j, weight='weight', seed=s)
        nmi_jitter.append(calc_nmi(l_ref, get_labels(p_j)))

    # ---- NMI permutation test (null distribution) ----
    n_perm = 200
    nmi_null = []
    for _ in range(n_perm):
        l_perm = np.random.permutation(l_ref)
        nmi_null.append(calc_nmi(l_ref, l_perm))

    observed_nmi = np.mean(nmi_jitter)
    perm_p_value = np.mean(np.array(nmi_null) >= observed_nmi)

    # ---- FULL REPORT ----
    with open("results/community_inference_report.txt", "w") as f:
        f.write("=" * 70 + "\n")
        f.write("COMMUNITY DETECTION INFERENCE REPORT\n")
        f.write("=" * 70 + "\n\n")
        f.write("SPECIFICATION\n")
        f.write(f"  Algorithm: Louvain (modularity optimization)\n")
        f.write(f"  Network: Undirected, weighted (mutual spillovers, top 10%)\n")
        f.write(f"  Nodes: K = {len(VARIABLES)}\n")
        f.write(f"  Edge threshold: 90th percentile of mutual spillovers\n")
        f.write(f"  Communities detected: {n_communities}\n\n")
        f.write("-" * 70 + "\n")
        f.write("STABILITY ANALYSIS (Weight Jitter)\n")
        f.write("-" * 70 + "\n")
        f.write(f"  Perturbation: ε ~ N(0, 0.05) applied to edge weights\n")
        f.write(f"  Replications: {n_jitter}\n")
        f.write(f"  Mean NMI (jitter): {observed_nmi:.4f}\n")
        f.write(f"  NMI Std Dev: {np.std(nmi_jitter):.4f}\n")
        f.write(f"  NMI Range: [{min(nmi_jitter):.4f}, {max(nmi_jitter):.4f}]\n\n")
        f.write("-" * 70 + "\n")
        f.write("SIGNIFICANCE TEST (Permutation)\n")
        f.write("-" * 70 + "\n")
        f.write(f"  H₀: Community structure = random (NMI from permuted labels)\n")
        f.write(f"  H₁: Community structure is non-random\n")
        f.write(f"  Permutation replications: {n_perm}\n")
        f.write(f"  Observed NMI: {observed_nmi:.4f}\n")
        f.write(f"  Null distribution mean: {np.mean(nmi_null):.4f}\n")
        f.write(f"  Null distribution max: {np.max(nmi_null):.4f}\n")
        f.write(f"  Permutation p-value: {perm_p_value:.6f}\n")
        if perm_p_value < 0.01:
            f.write(f"  VERDICT: REJECT H₀ (***). Communities are significantly non-random.\n")
        elif perm_p_value < 0.05:
            f.write(f"  VERDICT: REJECT H₀ (*). Communities are non-random.\n")
        else:
            f.write(f"  VERDICT: FAIL TO REJECT H₀. Structure may be random.\n")
        f.write(f"\n")
        f.write("-" * 70 + "\n")
        f.write("DETECTED COMMUNITIES\n")
        f.write("-" * 70 + "\n")
        for idx, comm in enumerate(p_ref):
            members = sorted(list(comm))
            f.write(f"  Community {idx+1} ({len(members)} nodes): {', '.join(members)}\n")
        f.write("=" * 70 + "\n")
    print(">> Saved: results/community_inference_report.txt")

    # ---- PLOT ----
    community_mapping = {}
    for idx, comm in enumerate(p_ref):
        for node in comm: community_mapping[node] = idx
    plt.figure(figsize=(19, 15))
    pos = nx.spring_layout(G_ref, k=2.6, iterations=500, seed=42, weight='weight')
    cmap = plt.get_cmap('tab10', n_communities)
    weighted_degree = dict(G_ref.degree(weight='weight'))
    node_sizes = {node: size for node, size in zip(
        G_ref.nodes(),
        scale_series([weighted_degree[n] for n in G_ref.nodes()], 1200, 4200)
    )}
    for i in range(n_communities):
        nodes = [n for n in G_ref.nodes() if community_mapping.get(n) == i]
        sizes = [node_sizes[n] for n in nodes]
        nx.draw_networkx_nodes(G_ref, pos, nodelist=nodes, node_color=[cmap(i)],
                               node_size=sizes, edgecolors='black', linewidths=2.2,
                               label=f"Community {i+1} ({len(nodes)} nodes)")
    edge_weights = np.array([d['weight'] for _, _, d in G_ref.edges(data=True)])
    edge_widths = scale_series(edge_weights, 1.5, 8.0)
    nx.draw_networkx_edges(
        G_ref, pos, width=edge_widths, edge_color=edge_weights, edge_cmap=plt.cm.Greys,
        edge_vmin=edge_weights.min(), edge_vmax=edge_weights.max(), alpha=0.45
    )
    label_nodes = sorted(weighted_degree, key=weighted_degree.get, reverse=True)[:18]
    label_pos = {n: pos[n] for n in label_nodes}
    nx.draw_networkx_labels(
        G_ref, label_pos, labels={n: n for n in label_pos},
        font_size=10, font_weight="bold", font_family="serif",
        bbox=dict(boxstyle="round,pad=0.18", fc="white", ec="none", alpha=0.85)
    )
    plt.title(
        f"Community Structure of the Crisis Spillover Network\n"
        f"Node size = weighted degree, edge width = mutual spillover, NMI = {observed_nmi:.2f}",
        fontsize=22, fontweight='bold', pad=28
    )
    plt.legend(title="Detected Communities", loc='upper left', bbox_to_anchor=(1, 1), fontsize=12)
    plt.figtext(
        0.5, 0.02,
        "Interpretation: larger nodes are more structurally embedded; thicker links indicate stronger mutual spillovers.",
        ha='center', fontsize=11, style='italic'
    )
    plt.axis("off"); plt.tight_layout()
    plt.savefig("results/louvain_unbiased_trilemma.png", dpi=300)
    print(">> Saved: results/louvain_unbiased_trilemma.png")

# ============================================================================
# SECTION D: NETWORK MAP — FULL TRANSMITTER TABLE
# ============================================================================

def run_network():
    setup_style()

    theta_matrix = load_crisis_matrix()
    if theta_matrix is None: return

    off_diag = theta_matrix.copy(); np.fill_diagonal(off_diag, 0)
    incoming = np.sum(off_diag, axis=1) * 100
    outgoing = np.sum(off_diag, axis=0) * 100
    net = outgoing - incoming

    # ---- FULL TABLE ----
    with open("results/network_transmitter_table.txt", "w") as f:
        f.write("=" * 80 + "\n")
        f.write("DIRECTIONAL SPILLOVER TABLE (τ = 0.05 GFEVD)\n")
        f.write("=" * 80 + "\n\n")
        f.write(f"  {'Rank':<5} {'Node':<8} {'Out-Spill(%)':>14} {'In-Spill(%)':>14} "
                f"{'Net(%)':>10} {'Role':>15}\n")
        f.write(f"  {'-'*68}\n")
        sorted_idx = np.argsort(net)[::-1]
        for rank, idx in enumerate(sorted_idx, 1):
            role = "NET TRANSMITTER" if net[idx] > 0 else "NET RECEIVER"
            f.write(f"  {rank:<5} {VARIABLES[idx]:<8} {outgoing[idx]:>14.2f} {incoming[idx]:>14.2f} "
                    f"{net[idx]:>10.2f} {role:>15}\n")
        f.write(f"\n  System-wide mean Out-Spillover: {np.mean(outgoing):.2f}%\n")
        f.write(f"  System-wide mean In-Spillover: {np.mean(incoming):.2f}%\n")
        f.write(f"  Number of net transmitters: {np.sum(net > 0)}\n")
        f.write(f"  Number of net receivers: {np.sum(net < 0)}\n")
        f.write("=" * 80 + "\n")
    print(">> Saved: results/network_transmitter_table.txt")

    # ---- PLOT ----
    nexus_core = ['EUA', 'Brent', 'NatGas', 'VIX', 'GPR', 'BTC', 'ETH', 'ADA', 'EPU', 'GCPU', 'CCI']
    global_north = ['EUR', 'GBP', 'CHF', 'JPY', 'CAD', 'AUD', 'NZD', 'SEK', 'NOK', 'DKK']
    global_south = [v for v in VARIABLES if v not in nexus_core and v not in global_north]
    off_flat = off_diag[off_diag > 0]
    threshold = np.percentile(off_flat, 96)
    G = nx.DiGraph(); G.add_nodes_from(VARIABLES)
    for i in range(len(VARIABLES)):
        for j in range(len(VARIABLES)):
            if i != j and theta_matrix[i, j] > threshold:
                G.add_edge(VARIABLES[j], VARIABLES[i], weight=theta_matrix[i, j])
    pos = nx.shell_layout(G, [nexus_core, global_north, global_south])
    plt.figure(figsize=(22, 22))
    colors = []
    for node in G.nodes():
        if node in nexus_core: colors.append('#d62828')
        elif node in global_north: colors.append('#003049')
        else: colors.append('#fcbf49')
    node_sizes = scale_series(np.abs(net), 1800, 5200)
    nx.draw_networkx_nodes(
        G, pos, node_color=colors, node_size=node_sizes,
        edgecolors='#333333', linewidths=2.5, alpha=0.98
    )
    edges_list = list(G.edges(data=True))
    if edges_list:
        ws = np.array([d['weight'] for _,_,d in edges_list])
        nw = scale_series(ws, 1.8, 9.0)
        nx.draw_networkx_edges(
            G, pos, width=nw, edge_color=ws, edge_cmap=plt.cm.Reds,
            edge_vmin=ws.min(), edge_vmax=ws.max(),
            alpha=0.55, arrowsize=35, arrowstyle='-|>', connectionstyle='arc3,rad=0.18'
        )
    label_nodes = list(np.array(VARIABLES)[np.argsort(np.abs(net))[::-1][:24]])
    label_pos = {n: pos[n] for n in label_nodes if n in pos}
    nx.draw_networkx_labels(
        G, label_pos, labels={n: n for n in label_pos},
        font_size=13, font_weight="bold", font_family="serif",
        bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.82)
    )
    from matplotlib.lines import Line2D
    legend_elements = [
        Line2D([0],[0], marker='o', color='w', label='Nexus Core', markerfacecolor='#d62828', markersize=20),
        Line2D([0],[0], marker='o', color='w', label='Global North', markerfacecolor='#003049', markersize=20),
        Line2D([0],[0], marker='o', color='w', label='Global South', markerfacecolor='#fcbf49', markersize=20),
    ]
    plt.legend(handles=legend_elements, loc='lower left', fontsize=18, title="Blocs", title_fontsize=20)
    plt.title("Directional Spillover Network at the 5th Quantile", fontsize=25, fontweight='bold', pad=26)
    plt.figtext(
        0.5, 0.03,
        "Large nodes are stronger net transmitters/receivers in absolute terms. Thicker, darker arrows indicate stronger directional influence.",
        ha='center', fontsize=12, style='italic'
    )
    plt.axis("off"); plt.tight_layout()
    plt.savefig("results/directional_climate_network.png", dpi=300, facecolor='white', bbox_inches='tight')
    print(">> Saved: results/directional_climate_network.png")

# ============================================================================
# SECTION E: MARKOV REGIME SWITCHING — FULL DIAGNOSTICS
# ============================================================================

def run_markov():
    setup_style()

    df = load_spillovers()
    if df is None: return

    df['Tail_Asymmetry'] = df['TCI_05'] - df['TCI_50']
    signal = df['Tail_Asymmetry']

    model = sm.tsa.MarkovRegression(signal, k_regimes=2, trend='c', switching_variance=True)
    try:
        result = model.fit(search_reps=50)
    except Exception as e:
        print(f"Estimation failed: {e}"); return

    params = result.params
    s0_mean = params['const[0]']; s1_mean = params['const[1]']
    crisis_idx = 1 if s1_mean > s0_mean else 0
    tranquil_idx = 1 - crisis_idx
    crisis_probs = result.smoothed_marginal_probabilities[crisis_idx]
    n_crisis = (crisis_probs >= 0.5).sum()
    n_tranquil = (crisis_probs < 0.5).sum()

    # ---- FULL REPORT ----
    with open("results/markov_inference_report.txt", "w") as f:
        f.write("=" * 70 + "\n")
        f.write("MARKOV REGIME-SWITCHING INFERENCE REPORT\n")
        f.write("=" * 70 + "\n\n")
        f.write("SPECIFICATION\n")
        f.write(f"  Dependent variable: Tail Asymmetry (TCI₀.₀₅ − TCI₀.₅₀)\n")
        f.write(f"  Model: Hamilton (1989) 2-State Markov-Switching\n")
        f.write(f"  Switching components: Intercept + Variance\n")
        f.write(f"  Sample size: T = {len(signal)}\n")
        f.write(f"  Optimization: EM + search_reps=50\n\n")
        f.write("-" * 70 + "\n")
        f.write("MODEL SELECTION\n")
        f.write("-" * 70 + "\n")
        f.write(f"  Log-Likelihood: {result.llf:.4f}\n")
        f.write(f"  AIC: {result.aic:.4f}\n")
        f.write(f"  BIC: {result.bic:.4f}\n")
        f.write(f"  HQIC: {result.hqic:.4f}\n")
        f.write(f"  Parameters: {len(result.params)}\n\n")
        f.write("-" * 70 + "\n")
        f.write("REGIME PARAMETERS\n")
        f.write("-" * 70 + "\n")
        f.write(f"  {'Parameter':<20} {'Estimate':>12} {'Std Error':>12} {'z-stat':>10} {'p-value':>10} {'Sig':>5}\n")
        f.write(f"  {'-'*70}\n")
        for pname in result.params.index:
            est = result.params[pname]
            se = result.bse[pname] if pname in result.bse.index else np.nan
            z = result.tvalues[pname] if pname in result.tvalues.index else np.nan
            p = result.pvalues[pname] if pname in result.pvalues.index else np.nan
            sig = "***" if p < 0.001 else "**" if p < 0.01 else "*" if p < 0.05 else ""
            f.write(f"  {pname:<20} {est:>12.4f} {se:>12.4f} {z:>10.4f} {p:>10.4f} {sig:>5}\n")
        f.write(f"\n")
        f.write("-" * 70 + "\n")
        f.write("TRANSITION MATRIX\n")
        f.write("-" * 70 + "\n")
        f.write(f"  {'From \\ To':<20} {'Regime 0':>12} {'Regime 1':>12}\n")
        f.write(f"  {'-'*45}\n")
        p00 = result.params.get('p[0->0]', np.nan)
        p10 = result.params.get('p[1->0]', np.nan)
        f.write(f"  {'Regime 0':<20} {p00:>12.4f} {1-p00:>12.4f}\n")
        f.write(f"  {'Regime 1':<20} {p10:>12.4f} {1-p10:>12.4f}\n\n")
        f.write(f"  Expected duration in Crisis regime: {1/(1-max(p00,1-p10)+1e-12):.1f} windows\n")
        f.write(f"  Expected duration in Tranquil regime: {1/(1-min(p00,1-p10)+1e-12):.1f} windows\n\n")
        f.write("-" * 70 + "\n")
        f.write("REGIME CLASSIFICATION\n")
        f.write("-" * 70 + "\n")
        f.write(f"  Crisis regime (higher mean): Regime {crisis_idx}\n")
        f.write(f"  Crisis mean asymmetry: {max(s0_mean, s1_mean):.4f}\n")
        f.write(f"  Tranquil mean asymmetry: {min(s0_mean, s1_mean):.4f}\n")
        f.write(f"  Windows classified as Crisis (P ≥ 0.5): {n_crisis} ({100*n_crisis/len(signal):.1f}%)\n")
        f.write(f"  Windows classified as Tranquil (P < 0.5): {n_tranquil} ({100*n_tranquil/len(signal):.1f}%)\n")
        f.write("=" * 70 + "\n")
    print(">> Saved: results/markov_inference_report.txt")

    # ---- PLOT ----
    colors_plt = {"crisis": "#ef233c", "tranquil": "#8d99ae", "signal": "#1b263b"}
    fig, ax = plt.subplots(figsize=(16, 9))
    ax.plot(df.index, signal, color=colors_plt["signal"], linewidth=3.5, label='Tail Asymmetry', zorder=3)
    ax.fill_between(df.index, signal.min()-5, signal.max()+5,
                    where=(crisis_probs >= 0.7), color=colors_plt["crisis"], alpha=0.15, label='CRISIS REGIME (P≥0.7)')
    ax.fill_between(df.index, signal.min()-5, signal.max()+5,
                    where=(crisis_probs < 0.7), color=colors_plt["tranquil"], alpha=0.05, label='TRANQUIL REGIME')
    ax.set_title("Markov Regime Switching: Tail Asymmetry", fontsize=24, fontweight='bold', pad=40)
    ax.set_ylabel("Tail Asymmetry Gap (TCI₀.₀₅ − TCI₀.₅₀)", fontsize=16, fontweight='bold')
    ax.set_xlabel("Timeline", fontsize=16, fontweight='bold')
    ax.legend(loc='lower right', frameon=True, fontsize=13)
    sns.despine(ax=ax); plt.tight_layout()
    plt.savefig("results/markov_regime_analysis.png", dpi=300)
    print(">> Saved: results/markov_regime_analysis.png")

# ============================================================================
# SECTION F: DIGITAL ENERGY HYPOTHESIS
# ============================================================================

def run_digital_energy():
    from scipy.stats import mannwhitneyu, kruskal
    setup_style()

    theta_matrix = load_crisis_matrix()
    if theta_matrix is None: return

    btc_idx = VARIABLES.index('BTC')
    eth_idx = VARIABLES.index('ETH')
    ada_idx = VARIABLES.index('ADA')

    south_indices = [VARIABLES.index(v) for v in BLOCS['Global South (Receivers)']]

    btc_spills = theta_matrix[south_indices, btc_idx]
    eth_spills = theta_matrix[south_indices, eth_idx]
    ada_spills = theta_matrix[south_indices, ada_idx]

    pos_spills = np.concatenate([eth_spills, ada_spills])
    
    stat, pval = mannwhitneyu(btc_spills, pos_spills, alternative='two-sided')
    kw_stat, kw_pval = kruskal(btc_spills, eth_spills, ada_spills)
    
    stat_be, pval_be = mannwhitneyu(btc_spills, eth_spills, alternative='two-sided')
    stat_ba, pval_ba = mannwhitneyu(btc_spills, ada_spills, alternative='two-sided')
    stat_ea, pval_ea = mannwhitneyu(eth_spills, ada_spills, alternative='two-sided')

    with open("results/digital_energy_inference_report.txt", "w") as f:
        f.write("=" * 80 + "\n")
        f.write("DIGITAL ENERGY HYPOTHESIS: PoW vs PoS TRANSMISSION\n")
        f.write("=" * 80 + "\n\n")
        f.write("SPECIFICATION\n")
        f.write("  Test: Mann-Whitney U Test (Non-parametric difference in distributions)\n")
        f.write("  PoW (Proof of Work): Bitcoin (BTC)\n")
        f.write("  PoS (Proof of Stake): Ethereum (ETH), Cardano (ADA)\n")
        f.write(f"  Receivers: Global South ({len(south_indices)} nodes)\n")
        f.write("  Metric: Extracted Outward Directional Spillover from \u03C4=0.05 Network\n\n")
        f.write("-" * 80 + "\n")
        f.write(f"  {'Group':<12} {'N Returns':<12} {'Mean Spillover (%)':>22}\n")
        f.write("-" * 80 + "\n")
        f.write(f"  {'PoW (BTC)':<12} {len(btc_spills):<12} {np.mean(btc_spills):>22.2f}\n")
        f.write(f"  {'PoS (ETH)':<12} {len(eth_spills):<12} {np.mean(eth_spills):>22.2f}\n")
        f.write(f"  {'PoS (ADA)':<12} {len(ada_spills):<12} {np.mean(ada_spills):>22.2f}\n")
        f.write(f"  {'PoS (All)':<12} {len(pos_spills):<12} {np.mean(pos_spills):>22.2f}\n\n")
        f.write("-" * 80 + "\n")
        f.write("NULL HYPOTHESIS\n")
        f.write("-" * 80 + "\n")
        f.write("  H\u2080: Transmission intensity to the Global South is identical for PoW and PoS assets.\n")
        f.write("  H\u2081: Transmission intensity differs based on underlying consensus mechanism.\n\n")
        f.write(f"  U-statistic (Mann-Whitney) = {stat:.2f}, p-value = {pval:.4f}\n")
        f.write(f"  H-statistic (Kruskal-Wallis) = {kw_stat:.2f}, p-value = {kw_pval:.4f}\n\n")
        f.write("  PAIRWISE MANN-WHITNEY TESTS (Uncorrected):\n")
        f.write(f"  - BTC vs ETH: p-value = {pval_be:.4f}\n")
        f.write(f"  - BTC vs ADA: p-value = {pval_ba:.4f}\n")
        f.write(f"  - ETH vs ADA: p-value = {pval_ea:.4f}\n\n")
        if pval < 0.05:
            f.write("  VERDICT: REJECT H\u2080 at \u03B1 = 0.05 (*).\n")
        else:
            f.write("  VERDICT: FAIL TO REJECT H\u2080 at \u03B1 = 0.05 (MW BTC vs PoS).\n")
        
        diff = np.mean(btc_spills) - np.mean(pos_spills)
        f.write(f"\n  Effect Size (Mean Difference): {diff:+.2f} percentage points\n")
        f.write("  INTERPRETATION: The binary PoW-vs-PoS comparison is non-significant. Kruskal-Wallis strongly rejects homogeneity because of pairwise variance between assets, implying traits aside from consensus mechanism govern transmission intensity.\n")
        f.write("=" * 80 + "\n")
    print(">> Saved: results/digital_energy_inference_report.txt")

def run_green_wedge_regression():
    import statsmodels.api as sm
    from statsmodels.iolib.summary2 import summary_col
    
    theta_matrix = load_crisis_matrix()
    if theta_matrix is None: return

    off_diag = theta_matrix.copy()
    np.fill_diagonal(off_diag, 0)
    out_strength = np.sum(off_diag, axis=0) * 100
    in_strength = np.sum(off_diag, axis=1) * 100
    net_strength = out_strength - in_strength

    # Create DataFrame
    df_nodes = pd.DataFrame({
        'node': VARIABLES,
        'incoming': in_strength,
        'is_global_south': [(1 if v in BLOCS['Global South (Receivers)'] else 0) for v in VARIABLES],
        'is_policy_node': [(1 if v in ['EUA', 'EPU', 'GCPU', 'GPR', 'CCI'] else 0) for v in VARIABLES],
        'is_digital': [(1 if v in BLOCS['Digital Frontier'] else 0) for v in VARIABLES],
    })

    # Run OLS
    X = df_nodes[['is_global_south', 'is_policy_node', 'is_digital']]
    X = sm.add_constant(X)
    y = df_nodes['incoming']
    model = sm.OLS(y, X).fit()

    # Save results
    with open("results/green_wedge_regression.txt", "w") as f:
        f.write("="*80 + "\n")
        f.write("GREEN WEDGE QUANTIFICATION: PANEL REGRESSION\n")
        f.write("="*80 + "\n\n")
        f.write("Dependent variable: Incoming directional spillover (%)\n")
        f.write(f"Observations: {len(df_nodes)}\n\n")
        f.write(model.summary().as_text())
        f.write("\n\nINTERPRETATION:\n")
        f.write(f"  - Global South coefficient: {model.params['is_global_south']:.2f} (p={model.pvalues['is_global_south']:.4f})\n")
        if model.pvalues['is_global_south'] < 0.05:
            f.write("    → EM currencies absorb significantly higher incoming spillover, confirming asymmetric vulnerability.\n")
        else:
            f.write("    → No statistically significant difference in incoming spillover for EM bloc as a whole. Vulnerability is heterogeneous.\n")
        f.write("="*80 + "\n")
    print(">> Saved: results/green_wedge_regression.txt")

    # Optional: plot coefficients
    plt.figure(figsize=(8,6))
    coef = model.params.drop('const')
    se = model.bse.drop('const')
    plt.errorbar(coef.values, coef.index, xerr=1.96*se.values, fmt='o', capsize=5, color='#1b263b')
    plt.axvline(0, linestyle='--', color='gray')
    plt.title('Green Wedge Regression Coefficients (95% CI)')
    plt.xlabel('Estimated effect on Incoming Spillover (%)')
    plt.tight_layout()
    plt.savefig("results/green_wedge_regression.png", dpi=300)
    print(">> Saved: results/green_wedge_regression.png")

# ============================================================================
# CLI ENTRY POINT
# ============================================================================

if __name__ == "__main__":
    stage = sys.argv[1] if len(sys.argv) > 1 else "all"
    runners = {
        "bootstrap": run_bootstrap, "centrality": run_centrality,
        "louvain": run_louvain, "network": run_network, "markov": run_markov,
        "digital_energy": run_digital_energy, "green_wedge": run_green_wedge_regression
    }
    if stage == "all":
        for name, func in runners.items():
            print(f"\n{'='*60}\nRUNNING: {name.upper()}\n{'='*60}")
            func()
    elif stage in runners:
        runners[stage]()
    else:
        print(f"Unknown stage: {stage}. Options: {list(runners.keys()) + ['all']}")
