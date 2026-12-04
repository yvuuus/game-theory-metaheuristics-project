"""Figures: mean convergence curves, strategy proportions, boxplots."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

COLORS = {"PSO": "tab:blue", "PSO-LDIW": "tab:green", "PSO-MIX": "tab:orange", "GT-PSO": "tab:red"}
STRAT_COLORS = ["tab:purple", "tab:gray", "tab:red", "tab:cyan"]


def _error_curve(entry):
    meta = entry["meta"]
    c = entry["curves"]
    if meta["optimum"] is None:
        return c
    if meta["family"] == "tsp":
        return 100.0 * (c - meta["optimum"]) / meta["optimum"]
    return c - meta["optimum"]


def plot_convergence(instance, data, path):
    fig, ax = plt.subplots(figsize=(6.5, 4.2))
    for algo, e in data.items():
        err = _error_curve(e)
        fe = (np.arange(err.shape[1]) + 1) * e["meta"]["n_particles"]
        ax.plot(fe, err.mean(axis=0), label=algo, color=COLORS.get(algo), lw=1.6)
    fam = next(iter(data.values()))["meta"]["family"]
    if fam == "continuous":
        ax.set_yscale("log")
        ax.set_ylabel("mean error  f(best) - f*  (log scale)")
    else:
        ax.set_ylabel("mean gap to optimum (%)")
    ax.set_xlabel("function evaluations")
    ax.set_title(f"Mean convergence - {instance} (average over runs)")
    ax.grid(alpha=0.3, which="both")
    ax.legend()
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def plot_strategy_proportions(instance, data, path):
    """Mean +/- std (over runs) of the share of each strategy, for the game-driven algorithm."""
    if "GT-PSO" not in data or "hist_x" not in data["GT-PSO"]:
        return
    e = data["GT-PSO"]
    hx = e["hist_x"]                       # (runs, T, S)
    names = e["meta"]["strat_names"]
    it = np.arange(hx.shape[1]) + 1
    fig, axes = plt.subplots(1, 2, figsize=(11, 4), gridspec_kw={"width_ratios": [1.4, 1]})
    for s, name in enumerate(names):
        m, sd = hx[:, :, s].mean(axis=0), hx[:, :, s].std(axis=0)
        axes[0].plot(it, m, label=name, color=STRAT_COLORS[s])
        axes[0].fill_between(it, m - sd, m + sd, color=STRAT_COLORS[s], alpha=0.15)
    axes[0].set_xlabel("iteration (generation)")
    axes[0].set_ylabel("share of the population x_s")
    axes[0].set_ylim(0, 1)
    axes[0].set_title(f"Strategy proportions - {instance}")
    axes[0].legend()
    axes[0].grid(alpha=0.3)
    # stacked area of the average state
    mean_x = hx.mean(axis=0)
    axes[1].stackplot(it, mean_x.T, labels=names, colors=STRAT_COLORS[:len(names)], alpha=0.85)
    axes[1].set_xlabel("iteration")
    axes[1].set_ylim(0, 1)
    axes[1].set_title("Average population state")
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def plot_payoffs(instance, data, path):
    if "GT-PSO" not in data or "hist_pi" not in data["GT-PSO"]:
        return
    e = data["GT-PSO"]
    hp = e["hist_pi"]
    names = e["meta"]["strat_names"]
    it = np.arange(hp.shape[1]) + 1
    fig, ax = plt.subplots(figsize=(6.5, 4))
    for s, name in enumerate(names):
        ax.plot(it, hp[:, :, s].mean(axis=0), label=name, color=STRAT_COLORS[s])
    ax.set_xlabel("iteration")
    ax.set_ylabel("smoothed payoff of each strategy (mean over runs)")
    ax.set_title(f"Payoffs - {instance}")
    ax.set_xscale("log")
    ax.grid(alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def plot_boxplot(instance, data, path):
    algos = list(data)
    vals = [_error_curve(data[a])[:, -1] for a in algos]
    fam = data[algos[0]]["meta"]["family"]
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.boxplot(vals, showmeans=True)
    ax.set_xticks(range(1, len(algos) + 1))
    ax.set_xticklabels(algos)
    if fam == "continuous":
        ax.set_yscale("symlog", linthresh=1e-12)
    ax.set_ylabel("final error" if fam == "continuous" else "final gap (%)")
    ax.set_title(f"Distribution of final results - {instance}")
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)
