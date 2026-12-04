"""Génère toutes les courbes d'analyse des résultats ACO.

Usage :
  python plot_results.py          # lit histories.pkl généré par experiments.py
"""
import pickle, os
import numpy as np
import matplotlib
matplotlib.use("Agg")          # pas de fenêtre — sauvegarde en PNG
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec

COLORS = {"AS": "#2196F3", "AS-Cong(lam=0)": "#9E9E9E", "AS-Cong": "#FF5722"}
OUT_DIR = "plots"
os.makedirs(OUT_DIR, exist_ok=True)


def load():
    with open("histories.pkl", "rb") as f:
        return pickle.load(f)


def mean_history(res_list, key):
    """Moyenne sur toutes les runs d'une clé de l'historique."""
    arrs = [np.array(r["history"][key]) for r in res_list]
    return np.mean(arrs, axis=0), np.std(arrs, axis=0)


def plot_convergence(all_res, instances, algos):
    """Courbe de convergence (meilleure longueur) pour chaque instance."""
    fig, axes = plt.subplots(1, len(instances), figsize=(5 * len(instances), 4), sharey=False)
    if len(instances) == 1:
        axes = [axes]

    for ax, inst in zip(axes, instances):
        for algo in algos:
            key = (inst, algo)
            if key not in all_res:
                continue
            mu, sd = mean_history(all_res[key], "best")
            iters = np.arange(1, len(mu) + 1)
            ax.plot(iters, mu, label=algo, color=COLORS.get(algo), linewidth=2)
            ax.fill_between(iters, mu - sd, mu + sd, alpha=0.15, color=COLORS.get(algo))
        ax.set_title(inst, fontsize=12, fontweight="bold")
        ax.set_xlabel("Itération")
        ax.set_ylabel("Meilleure longueur")
        ax.legend()
        ax.grid(alpha=0.3)

    fig.suptitle("Convergence — meilleure solution (moyenne ± σ)", fontsize=13)
    fig.tight_layout()
    path = f"{OUT_DIR}/convergence.png"
    fig.savefig(path, dpi=150)
    print(f"✓ {path}")
    plt.close(fig)


def plot_gap_boxplot(all_res, instances, algos, optima):
    """Boxplot des gaps à l'optimum par instance et algo."""
    fig, axes = plt.subplots(1, len(instances), figsize=(4 * len(instances), 4))
    if len(instances) == 1:
        axes = [axes]

    for ax, inst in zip(axes, instances):
        opt = optima.get(inst)
        data, labels, colors = [], [], []
        for algo in algos:
            key = (inst, algo)
            if key not in all_res:
                continue
            best = np.array([r["best_len"] for r in all_res[key]])
            if opt:
                vals = 100 * (best - opt) / opt
            else:
                vals = best
            data.append(vals)
            labels.append(algo)
            colors.append(COLORS.get(algo, "gray"))

        bp = ax.boxplot(data, tick_labels=labels, patch_artist=True, notch=False)
        for patch, c in zip(bp["boxes"], colors):
            patch.set_facecolor(c); patch.set_alpha(0.7)
        ax.set_title(inst)
        ax.set_ylabel("Gap à l'optimum (%)" if opt else "Longueur")
        ax.grid(axis="y", alpha=0.3)
        if opt:
            ax.axhline(0, color="green", linestyle="--", linewidth=1, label="Optimum")
            ax.axhline(2, color="orange", linestyle=":", linewidth=1, label="Seuil 2%")
            ax.legend(fontsize=8)

    fig.suptitle("Qualité des solutions — Boxplot des gaps", fontsize=13)
    fig.tight_layout()
    path = f"{OUT_DIR}/gap_boxplot.png"
    fig.savefig(path, dpi=150)
    print(f"✓ {path}")
    plt.close(fig)


def plot_congestion_entropy(all_res, instances, algos):
    """Congestion et entropie au fil des itérations."""
    fig, axes = plt.subplots(2, len(instances), figsize=(5 * len(instances), 7))
    if len(instances) == 1:
        axes = axes.reshape(2, 1)

    for col, inst in enumerate(instances):
        for algo in algos:
            key = (inst, algo)
            if key not in all_res:
                continue
            mu_c, sd_c = mean_history(all_res[key], "congestion")
            mu_e, sd_e = mean_history(all_res[key], "entropy")
            iters = np.arange(1, len(mu_c) + 1)
            c = COLORS.get(algo)
            axes[0, col].plot(iters, mu_c, label=algo, color=c, linewidth=2)
            axes[0, col].fill_between(iters, mu_c-sd_c, mu_c+sd_c, alpha=0.15, color=c)
            axes[1, col].plot(iters, mu_e, label=algo, color=c, linewidth=2)
            axes[1, col].fill_between(iters, mu_e-sd_e, mu_e+sd_e, alpha=0.15, color=c)

        axes[0, col].set_title(inst)
        axes[0, col].set_ylabel("Congestion moyenne")
        axes[0, col].legend(); axes[0, col].grid(alpha=0.3)
        axes[1, col].set_xlabel("Itération")
        axes[1, col].set_ylabel("Entropie des arêtes")
        axes[1, col].legend(); axes[1, col].grid(alpha=0.3)

    axes[0, 0].set_title(f"{instances[0]}\n(Congestion)" if len(instances) > 0 else "")
    fig.suptitle("Dynamiques — Congestion & Entropie de l'usage des arêtes", fontsize=13)
    fig.tight_layout()
    path = f"{OUT_DIR}/congestion_entropy.png"
    fig.savefig(path, dpi=150)
    print(f"✓ {path}")
    plt.close(fig)


def plot_diversity(all_res, instances, algos):
    """Diversité des solutions au fil des itérations."""
    fig, axes = plt.subplots(1, len(instances), figsize=(5 * len(instances), 4))
    if len(instances) == 1:
        axes = [axes]

    for ax, inst in zip(axes, instances):
        for algo in algos:
            key = (inst, algo)
            if key not in all_res:
                continue
            mu, sd = mean_history(all_res[key], "diversity")
            iters = np.arange(1, len(mu) + 1)
            ax.plot(iters, mu, label=algo, color=COLORS.get(algo), linewidth=2)
            ax.fill_between(iters, mu - sd, mu + sd, alpha=0.15, color=COLORS.get(algo))
        ax.set_title(inst)
        ax.set_xlabel("Itération")
        ax.set_ylabel("Diversité (tours distincts / m)")
        ax.legend(); ax.grid(alpha=0.3)

    fig.suptitle("Diversité des solutions explorées", fontsize=13)
    fig.tight_layout()
    path = f"{OUT_DIR}/diversity.png"
    fig.savefig(path, dpi=150)
    print(f"✓ {path}")
    plt.close(fig)


def plot_scalability(all_res, optima):
    """Gap moyen vs taille de l'instance (scalabilité)."""
    from tsplib import OPTIMA
    sizes = {"berlin52": 52, "eil76": 76, "kroA100": 100, "demo30": 30}
    algos = list({k[1] for k in all_res})
    instances = list({k[0] for k in all_res})

    fig, ax = plt.subplots(figsize=(6, 4))
    for algo in algos:
        xs, ys = [], []
        for inst in sorted(instances, key=lambda i: sizes.get(i, 0)):
            key = (inst, algo)
            if key not in all_res:
                continue
            opt = optima.get(inst)
            best = np.array([r["best_len"] for r in all_res[key]])
            if opt:
                xs.append(sizes.get(inst, 0))
                ys.append(float(100 * (best.mean() - opt) / opt))
        if xs:
            ax.plot(xs, ys, "o-", label=algo, color=COLORS.get(algo), linewidth=2, markersize=8)

    ax.set_xlabel("Nombre de villes (n)")
    ax.set_ylabel("Gap moyen à l'optimum (%)")
    ax.set_title("Scalabilité — impact de la taille de l'instance")
    ax.legend(); ax.grid(alpha=0.3)
    fig.tight_layout()
    path = f"{OUT_DIR}/scalability.png"
    fig.savefig(path, dpi=150)
    print(f"✓ {path}")
    plt.close(fig)


def main():
    if not os.path.exists("histories.pkl"):
        print("Fichier histories.pkl introuvable. Lancez d'abord : python experiments.py")
        return

    from tsplib import OPTIMA
    all_res = load()
    instances = sorted({k[0] for k in all_res})
    algos     = sorted({k[1] for k in all_res})

    print(f"Instances : {instances}")
    print(f"Algos     : {algos}")
    print(f"Génération des courbes dans ./{OUT_DIR}/\n")

    plot_convergence(all_res, instances, algos)
    plot_gap_boxplot(all_res, instances, algos, OPTIMA)
    plot_congestion_entropy(all_res, instances, algos)
    plot_diversity(all_res, instances, algos)
    plot_scalability(all_res, OPTIMA)

    print(f"\n✓ Toutes les courbes générées dans ./{OUT_DIR}/")


if __name__ == "__main__":
    main()