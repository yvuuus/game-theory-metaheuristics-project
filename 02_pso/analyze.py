#!/usr/bin/env python3
"""Part F: tables, statistical tests and figures from the saved results.

  python analyze.py --results results --out report_outputs
"""
import argparse
import csv
import os

import numpy as np

from psogt.experiments import plots
from psogt.experiments.stats import load_results, describe, compare_to_reference


def fmt(x, nd=4):
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return "-"
    return f"{x:.{nd}g}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", default="results")
    ap.add_argument("--out", default="report_outputs")
    ap.add_argument("--ref", default="GT-PSO", help="algorithm compared with all the others")
    ap.add_argument("--alpha", type=float, default=0.05)
    a = ap.parse_args()

    data = load_results(a.results)
    if not data:
        raise SystemExit(f"No .npz result found in {a.results}/ - run run_experiments.py first.")
    os.makedirs(a.out, exist_ok=True)
    figdir = os.path.join(a.out, "figures")
    os.makedirs(figdir, exist_ok=True)

    md = ["# Results summary\n"]
    rows_csv, tests_csv = [], []
    wins = {}
    for inst, algos in data.items():
        fam = next(iter(algos.values()))["meta"]["family"]
        unit = "error f - f*" if fam == "continuous" else "tour length"
        md.append(f"\n## {inst}  ({unit})\n")
        md.append("| Algorithm | Best | Mean | Std | Median | Success rate | Mean FE to target | Mean time (s) |"
                  + (" Mean gap (%) |" if fam == "tsp" else "") + "\n"
                  "|---|---|---|---|---|---|---|---|" + ("---|" if fam == "tsp" else "") + "\n")
        for algo, e in algos.items():
            d = describe(e)
            if fam == "continuous":      # convert to error w.r.t. the known optimum
                opt = e["meta"]["optimum"] or 0.0
                d.update(best=d["best"] - opt, mean=d["mean"] - opt, median=d["median"] - opt)
            md.append(f"| {algo} | {fmt(d['best'])} | {fmt(d['mean'])} | {fmt(d['std'])} | {fmt(d['median'])} | "
                      f"{fmt(d['success'] * 100, 3)}% | {fmt(d['fe_to_target'], 5)} | {fmt(d['time'], 3)} |"
                      + (f" {fmt(d.get('gap_mean_pct'), 3)} |" if fam == "tsp" else "") + "\n")
            rows_csv.append(dict(instance=inst, algo=algo, **d))
        if a.ref in algos:
            md.append(f"\nRank-sum (Wilcoxon-Mann-Whitney) test of **{a.ref}** vs. each algorithm, "
                      f"alpha = {a.alpha}, Holm-adjusted; A12 > 0.5 means {a.ref} tends to be better.\n\n"
                      "| vs | p | p (Holm) | A12 | Verdict |\n|---|---|---|---|---|\n")
            for r in compare_to_reference(algos, a.ref, a.alpha):
                md.append(f"| {r['vs']} | {r['p']:.3g} | {r['p_holm']:.3g} | {r['a12']:.2f} | {r['verdict']} |\n")
                tests_csv.append(dict(instance=inst, ref=a.ref, **r))
                w = wins.setdefault(r["vs"], dict(better=0, worse=0, tie=0))
                w["better" if "better" in r["verdict"] else "worse" if "worse" in r["verdict"] else "tie"] += 1
        plots.plot_convergence(inst, algos, os.path.join(figdir, f"{inst}_convergence.png"))
        plots.plot_boxplot(inst, algos, os.path.join(figdir, f"{inst}_boxplot.png"))
        plots.plot_strategy_proportions(inst, algos, os.path.join(figdir, f"{inst}_strategies.png"))
        plots.plot_payoffs(inst, algos, os.path.join(figdir, f"{inst}_payoffs.png"))

    if wins:
        md.append(f"\n## Win / tie / loss of {a.ref} over all instances\n\n| vs | {a.ref} better | no sig. diff. | "
                  f"{a.ref} worse |\n|---|---|---|---|\n")
        for k, w in wins.items():
            md.append(f"| {k} | {w['better']} | {w['tie']} | {w['worse']} |\n")

    with open(os.path.join(a.out, "summary.md"), "w") as fh:
        fh.writelines(md)
    for name, rows in (("summary.csv", rows_csv), ("tests.csv", tests_csv)):
        if rows:
            with open(os.path.join(a.out, name), "w", newline="") as fh:
                w = csv.DictWriter(fh, fieldnames=sorted({k for r in rows for k in r}))
                w.writeheader()
                w.writerows(rows)
    print(f"Wrote {a.out}/summary.md, summary.csv, tests.csv and figures/*.png")


if __name__ == "__main__":
    main()
