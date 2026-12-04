"""Étude de sensibilité : lambda x T (carte de chaleur) et nombre de fourmis m.

Usage :
  python sensitivity.py berlin52.tsp --runs 30 --iters 200
  python sensitivity.py --demo --runs 5 --iters 40      # test rapide
Sorties : sensitivity.csv, plots/sensitivity_heatmap.png, plots/sensitivity_m.png
"""
import argparse, csv, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from tsplib import read_tsplib, distance_matrix, OPTIMA
from aco import ACO, ProportionalRule
from game import CongestionRule

LAMS = [0, 0.25, 0.5, 1, 2, 5]
TEMPS = [0.5, 1, 2]


def mean_best(dist, rule_fn, runs, iters, **kw):
    return np.array([ACO(dist, rule=rule_fn(), seed=s, **kw).run(iters)["best_len"]
                     for s in range(runs)])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file", nargs="?")
    ap.add_argument("--runs", type=int, default=30)
    ap.add_argument("--iters", type=int, default=200)
    ap.add_argument("--demo", action="store_true")
    a = ap.parse_args()
    os.makedirs("plots", exist_ok=True)

    if a.demo or not a.file:
        name, dist = "demo30", distance_matrix(np.random.default_rng(1).random((30, 2)) * 100)
    else:
        name, coords = read_tsplib(a.file); dist = distance_matrix(coords)
    n = len(dist)
    opt = OPTIMA.get(name)
    ref = opt if opt else mean_best(dist, ProportionalRule, a.runs, a.iters).min()
    gap = lambda b: 100 * (b.mean() - ref) / ref
    rows = []

    base = mean_best(dist, ProportionalRule, a.runs, a.iters)
    print(f"{name}: AS de référence  gap={gap(base):.2f}%")

    # --- 1) grille lambda x T ---
    H = np.zeros((len(TEMPS), len(LAMS)))
    for i, T in enumerate(TEMPS):
        for j, lam in enumerate(LAMS):
            b = mean_best(dist, lambda: CongestionRule(lam, T), a.runs, a.iters)
            H[i, j] = gap(b)
            rows.append({"study": "lam_x_T", "lam": lam, "T": T, "m": n,
                         "mean": b.mean(), "std": b.std(ddof=1), "gap_%": H[i, j]})
            print(f"  lam={lam:<5} T={T:<4} gap={H[i, j]:.2f}%")
    fig, ax = plt.subplots(figsize=(7, 3.5))
    im = ax.imshow(H, cmap="viridis_r", aspect="auto")
    ax.set_xticks(range(len(LAMS)), LAMS); ax.set_yticks(range(len(TEMPS)), TEMPS)
    ax.set_xlabel("λ (pénalité de congestion)"); ax.set_ylabel("T (température)")
    for i in range(H.shape[0]):
        for j in range(H.shape[1]):
            ax.text(j, i, f"{H[i, j]:.1f}", ha="center", va="center", color="w", fontsize=9)
    fig.colorbar(im, label="Gap moyen (%)")
    ax.set_title(f"Sensibilité λ × T — {name} (AS : {gap(base):.1f} %)")
    fig.tight_layout(); fig.savefig("plots/sensitivity_heatmap.png", dpi=150); plt.close(fig)

    # --- 2) nombre de fourmis m (AS vs AS-Cong lam=1,T=1) ---
    ms = sorted({max(5, n // 4), n // 2, n, 2 * n})
    g_as, g_cg = [], []
    for m in ms:
        ba = mean_best(dist, ProportionalRule, a.runs, a.iters, m=m)
        bc = mean_best(dist, lambda: CongestionRule(1.0, 1.0), a.runs, a.iters, m=m)
        g_as.append(gap(ba)); g_cg.append(gap(bc))
        for lab, b in (("AS", ba), ("AS-Cong", bc)):
            rows.append({"study": "m", "lam": 1 if lab != "AS" else "", "T": 1, "m": m,
                         "mean": b.mean(), "std": b.std(ddof=1), "gap_%": gap(b), "algo": lab})
        print(f"  m={m:<4} AS={g_as[-1]:.2f}%  AS-Cong={g_cg[-1]:.2f}%")
    fig, ax = plt.subplots(figsize=(5, 3.5))
    ax.plot(ms, g_as, "o-", label="AS", color="#2196F3")
    ax.plot(ms, g_cg, "o-", label="AS-Cong (λ=1, T=1)", color="#FF5722")
    ax.set_xlabel("Nombre de fourmis m"); ax.set_ylabel("Gap moyen (%)")
    ax.set_title(f"Sensibilité à m — {name}"); ax.legend(); ax.grid(alpha=.3)
    fig.tight_layout(); fig.savefig("plots/sensitivity_m.png", dpi=150); plt.close(fig)

    keys = sorted({k for r in rows for k in r})
    with open("sensitivity.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(rows)
    print("✓ sensitivity.csv, plots/sensitivity_heatmap.png, plots/sensitivity_m.png")


if __name__ == "__main__":
    main()