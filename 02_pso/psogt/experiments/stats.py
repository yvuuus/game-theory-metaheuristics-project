"""Descriptive statistics and non-parametric tests."""
import json
import glob
import os

import numpy as np
from scipy.stats import mannwhitneyu


def load_results(out_dir):
    """{instance: {algo: dict(arrays..., meta=dict)}}"""
    data = {}
    for path in sorted(glob.glob(os.path.join(out_dir, "*.npz"))):
        z = np.load(path, allow_pickle=False)
        meta = json.loads(str(z["meta"]))
        entry = {k: z[k] for k in z.files if k != "meta"}
        entry["meta"] = meta
        data.setdefault(meta["instance"], {})[meta["algo"]] = entry
    return data


def a12(x, y):
    """Vargha-Delaney A12 for minimisation: P(x < y) + 0.5 P(x = y). 0.5 = no effect; > 0.5 => x better."""
    x = np.asarray(x)[:, None]
    y = np.asarray(y)[None, :]
    return float(np.mean((x < y) + 0.5 * (x == y)))


def rank_sum_test(x, y):
    """Two-sided Wilcoxon rank-sum (Mann-Whitney U) test: the runs are independent samples."""
    x, y = np.asarray(x), np.asarray(y)
    if np.all(x == x[0]) and np.all(y == y[0]) and x[0] == y[0]:
        return 1.0
    try:
        return float(mannwhitneyu(x, y, alternative="two-sided").pvalue)
    except ValueError:
        return 1.0


def holm(pvals):
    """Holm-Bonferroni adjusted p-values."""
    p = np.asarray(pvals, dtype=float)
    order = np.argsort(p)
    adj = np.empty_like(p)
    running = 0.0
    m = len(p)
    for rank, idx in enumerate(order):
        running = max(running, (m - rank) * p[idx])
        adj[idx] = min(1.0, running)
    return adj


def describe(entry):
    meta = entry["meta"]
    final = entry["final"]
    target = meta["target"]
    success = float(np.mean(final <= target)) if target is not None else float("nan")
    fe_hit = entry["fe_hit"]
    ok = ~np.isnan(fe_hit)
    row = dict(best=float(final.min()), mean=float(final.mean()), std=float(final.std(ddof=1)),
               median=float(np.median(final)), success=success,
               fe_to_target=float(fe_hit[ok].mean()) if ok.any() else float("nan"),
               time=float(entry["times"].mean()))
    if meta["optimum"] is not None and meta["family"] == "tsp":
        row["gap_mean_pct"] = 100.0 * (row["mean"] - meta["optimum"]) / meta["optimum"]
    return row


def compare_to_reference(instance_data, ref="GT-PSO", alpha=0.05):
    """Compare `ref` with each other algorithm: p-value, Holm-adjusted p, A12, verdict."""
    others = [a for a in instance_data if a != ref]
    p = [rank_sum_test(instance_data[ref]["final"], instance_data[a]["final"]) for a in others]
    padj = holm(p) if p else []
    rows = []
    for a, pv, pa in zip(others, p, padj):
        eff = a12(instance_data[ref]["final"], instance_data[a]["final"])
        if pa < alpha:
            verdict = f"{ref} better" if eff > 0.5 else f"{ref} worse"
        else:
            verdict = "no sig. difference"
        rows.append(dict(vs=a, p=pv, p_holm=pa, a12=eff, verdict=verdict))
    return rows
