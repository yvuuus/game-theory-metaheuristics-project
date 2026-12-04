#!/usr/bin/env python3
"""Sensitivity study of GT-PSO's main parameters (one-at-a-time).

  python run_sensitivity.py --function rastrigin --dim 10 --runs 30 --workers 4
  python run_sensitivity.py --tsp-file data/berlin52.tsp --max-fe 100000 --runs 30 --workers 4
  python run_sensitivity.py --function rastrigin --params eta x_min --runs 5       # quick check

For each parameter, the others stay at their default value. PSO (reference) is run once for comparison.
"""
import argparse
import csv
import os

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from psogt.experiments.runner import run_batch, DEFAULT_CFG, summarise_instance

GRIDS = {
    "eta":         [0.01, 0.03, 0.1, 0.3, 1.0],        # selection intensity of the replicator step
    "x_min":       [0.02, 0.05, 0.15, 0.25, 0.30],     # floor on strategy shares (must be < 1/3)
    "beta":        [0.05, 0.15, 0.3, 0.6, 1.0],        # smoothing of the payoffs
    "lam":         [0.0, 0.25, 0.5, 0.75, 1.0],        # weight of the collective-progress term
    "n_particles": [10, 20, 30, 50, 80],               # swarm size
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--function", default=None)
    ap.add_argument("--dim", type=int, default=10)
    ap.add_argument("--tsp-file", default=None)
    ap.add_argument("--params", nargs="+", default=list(GRIDS), choices=list(GRIDS))
    ap.add_argument("--runs", type=int, default=30)
    ap.add_argument("--max-fe", type=int, default=None)
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--out", default="results_sensitivity")
    a = ap.parse_args()

    if a.tsp_file:
        spec = dict(family="tsp", key=a.tsp_file, fe=a.max_fe or 100000)
    else:
        spec = dict(family="continuous", key=a.function or "rastrigin", dim=a.dim, fe=a.max_fe or 50000)
    base = dict(DEFAULT_CFG, max_fe=spec["fe"])
    problem = summarise_instance(spec, base)
    os.makedirs(a.out, exist_ok=True)
    err = problem.error

    print(f"Reference PSO on {problem.instance} ...", flush=True)
    ref = np.array([r.best_value for r in run_batch(spec, ["PSO"], a.runs, base, a.workers, verbose=False)["PSO"]])

    rows = []
    fig, axes = plt.subplots(1, len(a.params), figsize=(3.6 * len(a.params), 3.8), squeeze=False)
    for ax, param in zip(axes[0], a.params):
        data, labels = [], []
        for v in GRIDS[param]:
            if param == "x_min" and v >= 1 / 3:
                continue
            cfg = dict(base)
            cfg[param] = int(v) if param == "n_particles" else v
            print(f"  {param} = {v}", flush=True)
            res = run_batch(spec, ["GT-PSO"], a.runs, cfg, a.workers, verbose=False)["GT-PSO"]
            fin = np.array([r.best_value for r in res])
            e = err(fin)
            rows.append(dict(instance=problem.instance, param=param, value=v, mean=e.mean(),
                             std=e.std(ddof=1), median=np.median(e), best=e.min()))
            data.append(e)
            labels.append(str(v))
        ax.boxplot(data, showmeans=True)
        ax.set_xticks(range(1, len(labels) + 1))
        ax.set_xticklabels(labels)
        ax.axhline(np.median(err(ref)), color="tab:blue", ls="--", lw=1, label="median of PSO")
        if problem.family == "continuous" and min(np.min(d) for d in data) > 0:
            ax.set_yscale("log")
        ax.set_xlabel(param)
        ax.set_title(param)
        ax.grid(alpha=0.3)
    axes[0][0].set_ylabel("final error" if problem.family == "continuous" else "final gap (%)")
    axes[0][0].legend(fontsize=7)
    fig.suptitle(f"GT-PSO sensitivity on {problem.instance} ({a.runs} runs per value)")
    fig.tight_layout()
    fig.savefig(os.path.join(a.out, f"{problem.instance}_sensitivity.png"), dpi=150)
    with open(os.path.join(a.out, f"{problem.instance}_sensitivity.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"Wrote {a.out}/{problem.instance}_sensitivity.png and .csv")


if __name__ == "__main__":
    main()
