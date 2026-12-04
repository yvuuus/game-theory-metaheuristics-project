#!/usr/bin/env python3
"""
test.py -- fair cross-project comparison of the three game-theory hybrids
(ACO + congestion game, GT-PSO, NashSA) for the IVM2 2026 project.

What "fair" means here
----------------------
1. SAME BUDGET. Every method is compared after the same number of objective
   evaluations B (one evaluation = one complete solution evaluated: one ant
   tour, one particle position, one annealing proposal).
     - Methods that saved best-so-far curves (PSO .npz, ACO histories.pkl,
       generic curve CSV) are read at exactly B evaluations.
     - Methods that saved only final values (annealing raw.csv, generic CSV)
       are accepted only if their budget equals B; otherwise they are
       flagged "BUDGET MISMATCH" and left out of the tests.
2. SAME METRICS. Gap to the known optimum, success at gap <= 2 % and <= 5 %,
   best / mean / std / median, mean time.
3. SAME TESTS. Between every pair of methods on each instance:
     - methods from DIFFERENT projects: two-sided Wilcoxon-Mann-Whitney
       rank-sum test (independent runs, the projects use different seeds);
     - methods from the SAME project: two-sided Wilcoxon signed-rank test,
       paired by run index (run r uses the same seed for every method).
   Holm correction per instance, Vargha-Delaney A12 effect size, and the
   average rank of each method over all instances.

Inputs (give any subset)
------------------------
  --aco   PATH   histories.pkl from the ACO project (dict[(instance, algo)] ->
                 list of runs with 'best_len', 'time', 'history'['best'])
  --aco-ants N   ants per iteration if not n (default: n = number of cities)
  --pso   DIR    results folder of the PSO project (one INSTANCE__ALGO.npz each);
                 repeatable, e.g. --pso 02_pso/results --pso 02_pso/results_D30
  --sa    PATH   raw.csv of the annealing project (problem,method,run,best_f,time_s)
  --sa-budget N  evaluations used by every annealing run (default 50000)
  --csv   PATH   generic file(s), repeatable. Columns:
                   instance,method,run,best,time_s,evals
                 optional column "curve": best-so-far values separated by ';'
                 taken every "curve_step" evaluations (column curve_step).

Usage
-----
  From the repository root:
  python 04_comparison/test.py --aco 01_aco/rerun_50k/histories_50k.pkl \
      --pso 02_pso/results --pso 02_pso/results_D30 \
      --sa 03_simulated_annealing/results/raw.csv \
      --budget 50000 --out 04_comparison/results/all_methods
  add --methods "AS-Cong(lam=0.25)" GT-PSO NashSA-dynamic   to compare the hybrids only

Outputs: a table per instance on screen, and with --out:
  comparison/summary.csv, comparison/tests.csv, comparison/ranks.csv,
  comparison/report.md

Requires: Python >= 3.8, NumPy. SciPy is used for exact p-values if installed;
otherwise a normal approximation with tie correction is used (fine for n = 30).
"""
import argparse
import csv
import json
import math
import os
import pickle
import re
import sys
from collections import defaultdict

import numpy as np

try:
    from scipy.stats import mannwhitneyu as _scipy_mwu
    from scipy.stats import wilcoxon as _scipy_wsr
except ImportError:  # SciPy is optional
    _scipy_mwu = None
    _scipy_wsr = None

# Known optima (TSPLIB) and global minima (continuous benchmarks, f* = 0).
OPTIMA = {"berlin52": 7542, "eil76": 538, "kroA100": 21282}
CONTINUOUS_PREFIXES = ("sphere", "rastrigin", "rosenbrock", "ackley", "griewank")

# Success thresholds for continuous problems (error f - f*), as in the
# annealing project. Edit if your team agrees on other values.
CONT_SUCCESS = {"rastrigin": 1.0, "rosenbrock": 5.0, "sphere": 1e-8,
                "ackley": 1e-6, "griewank": 1e-6}


# ----------------------------------------------------------------------------
# helpers
# ----------------------------------------------------------------------------
def canon_instance(name):
    """Unify instance names across projects: 'rastrigin_D10' and 'rastrigin10'
    both become 'rastrigin10'; TSP names keep their TSPLIB case."""
    low = name.strip()
    for tsp in OPTIMA:
        if low.lower() == tsp.lower():
            return tsp
    m = re.match(r"([a-zA-Z]+)[_\-]?[dD]?(\d+)$", low)
    if m and m.group(1).lower() in CONTINUOUS_PREFIXES:
        return f"{m.group(1).lower()}{m.group(2)}"
    return low


def n_cities(instance):
    m = re.search(r"(\d+)$", instance)
    return int(m.group(1)) if m else None


def value_at_budget(curve, evals_per_point, budget):
    """Best-so-far value after `budget` evaluations, from a curve sampled every
    `evals_per_point` evaluations (point k = after (k+1)*evals_per_point).
    Returns None if the curve stops before the budget."""
    k = int(budget // evals_per_point) - 1
    if k < 0:
        return None
    if k >= len(curve):
        # allow a rounding gap of one point (e.g. 100000 // 30 = 3333 points)
        if (len(curve)) * evals_per_point + evals_per_point > budget:
            return float(curve[-1])
        return None
    return float(curve[k])


class Sample:
    """30 runs of one method on one instance, already cut at the budget."""

    def __init__(self, instance, method, project, values, times, budget_ok, note=""):
        self.instance = instance
        self.method = method
        self.project = project
        self.values = np.asarray(values, dtype=float)
        self.times = np.asarray(times, dtype=float) if times is not None else None
        self.budget_ok = budget_ok
        self.note = note


# ----------------------------------------------------------------------------
# loaders
# ----------------------------------------------------------------------------
def load_aco(path, budget, ants=None):
    with open(path, "rb") as f:
        hist = pickle.load(f)
    out = []
    for (inst, algo), runs in hist.items():
        inst_c = canon_instance(inst)
        m = ants or n_cities(inst_c)
        vals, times, ok, note = [], [], True, ""
        for r in runs:
            curve = r.get("history", {}).get("best")
            v = value_at_budget(curve, m, budget) if curve is not None else None
            if v is None:
                ok = False
                used = len(curve) * m if curve is not None else "?"
                note = f"BUDGET MISMATCH: runs stop at {used} evaluations < {budget}"
                v = float(r["best_len"])
            vals.append(v)
            times.append(r.get("time", np.nan))
        out.append(Sample(inst_c, algo, "ACO", vals, times, ok, note))
    return out


def load_pso(folder, budget):
    out = []
    for fn in sorted(os.listdir(folder)):
        if not fn.endswith(".npz") or "__" not in fn:
            continue
        inst, algo = fn[:-4].split("__", 1)
        d = np.load(os.path.join(folder, fn), allow_pickle=True)
        meta = json.loads(str(d["meta"])) if "meta" in d.files else {}
        n_part = meta.get("n_particles") or meta.get("cfg", {}).get("n_particles", 30)
        inst_c = canon_instance(inst)
        if inst_c in OPTIMA:
            pass
        vals, ok, note = [], True, ""
        for c in d["curves"]:
            v = value_at_budget(c, n_part, budget)
            if v is None:
                ok = False
                note = f"BUDGET MISMATCH: runs stop at {len(c) * n_part} evaluations < {budget}"
                v = float(c[-1])
            vals.append(v)
        times = d["times"] if "times" in d.files else None
        out.append(Sample(inst_c, algo, "PSO", vals, times, ok, note))
    return out


def load_final_csv(path, budget, project, default_budget=None,
                   inst_col="instance", meth_col="method", val_col="best",
                   time_col="time_s", evals_col="evals"):
    """Generic loader for final-value CSVs (the annealing raw.csv included).
    If a row has a 'curve' column, it is read at the budget instead."""
    groups = defaultdict(lambda: {"vals": [], "times": [], "ok": True, "note": ""})
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            inst = canon_instance(row.get(inst_col) or row.get("problem"))
            meth = row.get(meth_col) or row.get("algo")
            g = groups[(inst, meth)]
            raw_val = row.get(val_col) or row.get("best_f") or row.get("best_len")
            curve_txt = (row.get("curve") or "").strip()
            if curve_txt:
                curve = [float(x) for x in curve_txt.split(";")]
                step = float(row.get("curve_step") or 1)
                v = value_at_budget(curve, step, budget)
                if v is None:
                    g["ok"] = False
                    g["note"] = f"BUDGET MISMATCH: curve stops at {len(curve) * step:.0f} < {budget}"
                    v = curve[-1]
            else:
                v = float(raw_val)
                ev = row.get(evals_col)
                used = int(float(ev)) if ev not in (None, "") else default_budget
                if used is None or int(used) != int(budget):
                    g["ok"] = False
                    g["note"] = (f"BUDGET MISMATCH: final values at {used} evaluations, "
                                 f"comparison budget is {budget}")
            g["vals"].append(v)
            t = row.get(time_col)
            g["times"].append(float(t) if t not in (None, "") else np.nan)
    return [Sample(i, m, project, g["vals"], g["times"], g["ok"], g["note"])
            for (i, m), g in groups.items()]


# ----------------------------------------------------------------------------
# statistics
# ----------------------------------------------------------------------------
def a12(x, y):
    """Vargha-Delaney A12 for MINIMISATION: probability that a run of x gives a
    lower (better) value than a run of y. 0.5 = no difference."""
    x = np.asarray(x)[:, None]
    y = np.asarray(y)[None, :]
    return float(((x < y).sum() + 0.5 * (x == y).sum()) / (x.size * y.size))


def rank_sum_p(x, y):
    """Two-sided Wilcoxon-Mann-Whitney p-value."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    if np.all(np.concatenate([x, y]) == x[0]):
        return 1.0
    if _scipy_mwu is not None:
        return float(_scipy_mwu(x, y, alternative="two-sided").pvalue)
    # normal approximation with tie correction
    n1, n2 = len(x), len(y)
    allv = np.concatenate([x, y])
    order = allv.argsort()
    ranks = np.empty(len(allv))
    ranks[order] = np.arange(1, len(allv) + 1)
    for v in np.unique(allv):  # average ranks for ties
        idx = allv == v
        ranks[idx] = ranks[idx].mean()
    u1 = ranks[:n1].sum() - n1 * (n1 + 1) / 2
    _, counts = np.unique(allv, return_counts=True)
    n = n1 + n2
    tie = (counts ** 3 - counts).sum() / (n * (n - 1))
    sigma = math.sqrt(n1 * n2 / 12 * ((n + 1) - tie))
    if sigma == 0:
        return 1.0
    z = (u1 - n1 * n2 / 2) / sigma
    return float(math.erfc(abs(z) / math.sqrt(2)))


def signed_rank_p(x, y):
    """Two-sided Wilcoxon signed-rank p-value for paired runs (same seed r)."""
    d = np.asarray(x, float) - np.asarray(y, float)
    d = d[d != 0]
    if len(d) == 0:
        return 1.0
    if _scipy_wsr is not None:
        return float(_scipy_wsr(np.asarray(x, float), np.asarray(y, float)).pvalue)
    absd = np.abs(d)
    order = absd.argsort()
    ranks = np.empty(len(d))
    ranks[order] = np.arange(1, len(d) + 1)
    for v in np.unique(absd):
        idx = absd == v
        ranks[idx] = ranks[idx].mean()
    w = ranks[d > 0].sum()
    n = len(d)
    _, counts = np.unique(absd, return_counts=True)
    var = n * (n + 1) * (2 * n + 1) / 24 - (counts ** 3 - counts).sum() / 48
    if var <= 0:
        return 1.0
    z = (w - n * (n + 1) / 4) / math.sqrt(var)
    return float(math.erfc(abs(z) / math.sqrt(2)))


def pair_test(x, y):
    """Same project and same number of runs -> runs share seeds -> paired
    signed-rank test (as in each project's own report). Different projects ->
    independent samples -> rank-sum test."""
    if x.project == y.project and len(x.values) == len(y.values):
        return signed_rank_p(x.values, y.values), "signed-rank"
    return rank_sum_p(x.values, y.values), "rank-sum"


def holm(pvals):
    order = np.argsort(pvals)
    m = len(pvals)
    adj = np.empty(m)
    running = 0.0
    for k, i in enumerate(order):
        running = max(running, min(1.0, (m - k) * pvals[i]))
        adj[i] = running
    return adj


def describe(s):
    v = s.values
    row = dict(instance=s.instance, method=s.method, project=s.project, runs=len(v),
               best=v.min(), mean=v.mean(), std=v.std(ddof=1) if len(v) > 1 else 0.0,
               median=float(np.median(v)),
               time_s=float(np.nanmean(s.times)) if s.times is not None else float("nan"),
               budget_ok=s.budget_ok, note=s.note)
    if s.instance in OPTIMA:
        opt = OPTIMA[s.instance]
        gap = 100.0 * (v - opt) / opt
        row.update(gap_mean=gap.mean(), success_2=100 * (gap <= 2).mean(),
                   success_5=100 * (gap <= 5).mean())
    else:
        base = re.match(r"[a-z]+", s.instance).group(0)
        thr = CONT_SUCCESS.get(base)
        row.update(gap_mean=float("nan"),
                   success_2=100 * (v <= thr).mean() if thr is not None else float("nan"),
                   success_5=float("nan"))
    return row


# ----------------------------------------------------------------------------
# main
# ----------------------------------------------------------------------------
def fmt(x, nd=2):
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return "-"
    if isinstance(x, (int, np.integer)):
        return str(x)
    ax = abs(x)
    if ax != 0 and (ax < 1e-3 or ax >= 1e6):
        return f"{x:.3e}"
    return f"{x:,.{nd}f}"


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1],
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--aco")
    ap.add_argument("--aco-ants", type=int)
    ap.add_argument("--pso", action="append", default=[],
                    help="PSO results folder (repeatable, e.g. TSP/D10 results and D30 results)")
    ap.add_argument("--sa")
    ap.add_argument("--sa-budget", type=int, default=50000)
    ap.add_argument("--csv", action="append", default=[])
    ap.add_argument("--budget", type=int, default=50000,
                    help="number of objective evaluations at which all methods are compared")
    ap.add_argument("--methods", nargs="*",
                    help="keep only these method names (default: all)")
    ap.add_argument("--alpha", type=float, default=0.05)
    ap.add_argument("--out", help="folder for summary.csv, tests.csv, ranks.csv, report.md")
    a = ap.parse_args()

    samples = []
    if a.aco:
        samples += load_aco(a.aco, a.budget, a.aco_ants)
    for folder in a.pso:
        samples += load_pso(folder, a.budget)
    if a.sa:
        samples += load_final_csv(a.sa, a.budget, "SA", default_budget=a.sa_budget,
                                  inst_col="problem", val_col="best_f")
    for p in a.csv:
        samples += load_final_csv(p, a.budget, os.path.splitext(os.path.basename(p))[0])
    if not samples:
        sys.exit("No input given. Use --aco, --pso, --sa or --csv (see --help).")
    if a.methods:
        keep = set(a.methods)
        samples = [s for s in samples if s.method in keep]

    by_inst = defaultdict(list)
    for s in samples:
        by_inst[s.instance].append(s)

    summary, tests, md = [], [], []
    md.append(f"# Fair comparison at {a.budget:,} evaluations\n")
    md.append("Rank-sum test (Wilcoxon-Mann-Whitney) between projects, signed-rank test "
              "(paired by run) within a project; Holm-corrected per instance, "
              f"alpha = {a.alpha}. A12 > 0.5 means the first method tends to be better "
              "(lower values).\n")
    rank_table = defaultdict(dict)

    for inst in sorted(by_inst, key=lambda i: (i not in OPTIMA, i)):
        group = by_inst[inst]
        rows = [describe(s) for s in group]
        rows.sort(key=lambda r: r["mean"])
        summary += rows
        is_tsp = inst in OPTIMA
        print("\n" + "=" * 100)
        print(f"{inst}" + (f"  (optimum {OPTIMA[inst]})" if is_tsp else "  (error f - f*)")
              + f"   budget = {a.budget:,} evaluations")
        print("=" * 100)
        hdr = f"{'method':<24}{'project':<8}{'best':>12}{'mean':>12}{'std':>11}{'median':>12}"
        hdr += f"{'gap%':>8}{'<=2%':>7}{'<=5%':>7}{'time s':>8}" if is_tsp else f"{'success':>9}{'time s':>8}"
        print(hdr)
        md.append(f"\n## {inst}" + (f" (optimum {OPTIMA[inst]})" if is_tsp else " (error f - f*)") + "\n")
        if is_tsp:
            md.append("| Method | Project | Best | Mean | Std | Median | Gap % | Success <=2% | Success <=5% | Time (s) |")
            md.append("|---|---|---|---|---|---|---|---|---|---|")
        else:
            md.append("| Method | Project | Best | Mean | Std | Median | Success | Time (s) |")
            md.append("|---|---|---|---|---|---|---|---|")
        for r in rows:
            flag = "" if r["budget_ok"] else "  <- " + r["note"]
            line = (f"{r['method']:<24}{r['project']:<8}{fmt(r['best']):>12}{fmt(r['mean']):>12}"
                    f"{fmt(r['std']):>11}{fmt(r['median']):>12}")
            if is_tsp:
                line += (f"{fmt(r['gap_mean']):>8}{fmt(r['success_2'], 1):>7}"
                         f"{fmt(r['success_5'], 1):>7}{fmt(r['time_s'], 1):>8}")
                md.append(f"| {r['method']}{'' if r['budget_ok'] else ' (budget mismatch)'} | {r['project']} | "
                          f"{fmt(r['best'])} | {fmt(r['mean'])} | {fmt(r['std'])} | {fmt(r['median'])} | "
                          f"{fmt(r['gap_mean'])} | {fmt(r['success_2'], 1)}% | {fmt(r['success_5'], 1)}% | "
                          f"{fmt(r['time_s'], 1)} |")
            else:
                line += f"{fmt(r['success_2'], 1):>9}{fmt(r['time_s'], 2):>8}"
                md.append(f"| {r['method']}{'' if r['budget_ok'] else ' (budget mismatch)'} | {r['project']} | "
                          f"{fmt(r['best'])} | {fmt(r['mean'])} | {fmt(r['std'])} | {fmt(r['median'])} | "
                          f"{fmt(r['success_2'], 1)}% | {fmt(r['time_s'], 2)} |")
            print(line + flag)

        # pairwise tests among methods that respect the budget
        valid = [s for s in group if s.budget_ok]
        skipped = [s.method for s in group if not s.budget_ok]
        if skipped:
            print(f"  (left out of tests and ranks, budget mismatch: {', '.join(skipped)})")
        pairs = [(x, y) for i, x in enumerate(valid) for y in valid[i + 1:]]
        if pairs:
            res = [pair_test(x, y) for x, y in pairs]
            ps = [r[0] for r in res]
            kinds = [r[1] for r in res]
            adj = holm(np.array(ps))
            print(f"\n  {'comparison':<52}{'test':>12}{'p':>11}{'p Holm':>11}{'A12':>7}  verdict")
            md.append("\n| Comparison | Test | p | p (Holm) | A12 | Verdict |")
            md.append("|---|---|---|---|---|---|")
            for (x, y), p, ph, kind in zip(pairs, ps, adj, kinds):
                e = a12(x.values, y.values)
                if ph < a.alpha:
                    verdict = f"{x.method} better" if e > 0.5 else f"{y.method} better"
                else:
                    verdict = "no significant difference"
                comp = f"{x.method} vs {y.method}"
                print(f"  {comp:<52}{kind:>12}{p:>11.2e}{ph:>11.2e}{e:>7.2f}  {verdict}")
                md.append(f"| {comp} | {kind} | {p:.2e} | {ph:.2e} | {e:.2f} | {verdict} |")
                tests.append(dict(instance=inst, method_a=x.method, method_b=y.method, test=kind,
                                  p=p, p_holm=ph, a12=e, verdict=verdict))
        # ranks of mean values among valid methods (1 = best)
        means = sorted(((s.values.mean(), s.method) for s in valid))
        for rank, (_, meth) in enumerate(means, start=1):
            rank_table[meth][inst] = rank

    # average ranks, only over instances where EVERY method is budget-compatible
    all_methods = sorted(rank_table)
    common = sorted(i for i in by_inst
                    if all_methods and all(i in rank_table[m] for m in all_methods))
    print("\n" + "=" * 100)
    print("Average rank of the mean value (1 = best)")
    print("=" * 100)
    md.append("\n## Average rank (1 = best)\n")
    ranks = []
    if common:
        print("  over the instances every method was run on at this budget: " + ", ".join(common))
        md.append("Instances where every method was run at this budget: " + ", ".join(common) + "\n")
        md.append("| Method | Average rank |")
        md.append("|---|---|")
        avg = {m: float(np.mean([rank_table[m][i] for i in common])) for m in all_methods}
        for meth in sorted(avg, key=avg.get):
            ranks.append(dict(method=meth, instances=len(common), avg_rank=avg[meth]))
            print(f"  {meth:<24} average rank {avg[meth]:.2f}")
            md.append(f"| {meth} | {avg[meth]:.2f} |")
    else:
        msg = ("  no instance has every method at this budget, so no overall rank is "
               "computed; use the per-instance tables (or --methods to compare fewer methods).")
        print(msg)
        md.append(msg.strip() + "\n")

    shared = [i for i in by_inst if sum(s.budget_ok for s in by_inst[i]) >= 2]
    if len(shared) < len(by_inst):
        print("\nNote: instances with fewer than two budget-compatible methods are "
              "described but not tested: " + ", ".join(sorted(set(by_inst) - set(shared))))

    if a.out:
        os.makedirs(a.out, exist_ok=True)
        for name, rows in (("summary.csv", summary), ("tests.csv", tests), ("ranks.csv", ranks)):
            path = os.path.join(a.out, name)
            with open(path, "w", newline="") as f:  # always overwrite: no stale file from an older run
                if rows:
                    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
                    w.writeheader()
                    w.writerows(rows)
                else:
                    f.write("# no rows: no method met the budget\n")
        with open(os.path.join(a.out, "report.md"), "w") as f:
            f.write("\n".join(md) + "\n")
        print(f"\nFiles written to {a.out}/: summary.csv, tests.csv, ranks.csv, report.md")


if __name__ == "__main__":
    main()
