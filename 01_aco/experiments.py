"""Expériences : AS classique vs AS + jeu de congestion.

Usage :
  python experiments.py                              # 3 benchmarks standards
  python experiments.py --runs 10 --iters 100       # rapide
  python experiments.py --demo                       # instance aléatoire 30 villes
"""
import argparse, csv, time
import numpy as np
from tsplib import read_tsplib, distance_matrix, OPTIMA
from aco import ACO, ProportionalRule
from game import CongestionRule

try:
    from scipy.stats import wilcoxon
except ImportError:
    wilcoxon = None

BENCHMARKS = ["berlin52.tsp", "eil76.tsp", "kroA100.tsp"]


def configs():
    return {
        "AS":              lambda: ProportionalRule(),
        "AS-Cong(lam=0)":  lambda: CongestionRule(lam=0.0, temp=1.0),  # contrôle
        "AS-Cong":         lambda: CongestionRule(lam=1.0, temp=1.0),
    }


def run_config(dist, make_rule, runs, iters, seed0=0, **kw):
    res = []
    for r in range(runs):
        t = time.time()
        out = ACO(dist, rule=make_rule(), seed=seed0 + r, **kw).run(iters)
        out["time"] = time.time() - t
        res.append(out)
    return res


def summarize(name, inst, res, opt):
    b   = np.array([r["best_len"] for r in res])
    gap = 100 * (b - opt) / opt if opt else np.full_like(b, np.nan)
    succ = float((gap <= 2).mean() * 100) if opt else float("nan")
    return {
        "instance":     inst,
        "algo":         name,
        "best":         round(float(b.min()), 1),
        "mean":         round(float(b.mean()), 2),
        "std":          round(float(b.std(ddof=1)) if len(b) > 1 else 0.0, 2),
        "gap_mean_%":   round(float(gap.mean()), 2) if opt else float("nan"),
        "success<=2%":  round(succ, 1),
        "time_s":       round(float(np.mean([r["time"] for r in res])), 2),
    }, b, res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="*")
    ap.add_argument("--runs",  type=int, default=30)
    ap.add_argument("--iters", type=int, default=200)
    ap.add_argument("--rho",   type=float, default=0.1)
    ap.add_argument("--demo",  action="store_true")
    ap.add_argument("--out",   default="results.csv")
    a = ap.parse_args()

    instances = []
    if a.demo:
        rng = np.random.default_rng(1)
        instances.append(("demo30", distance_matrix(rng.random((30, 2)) * 100), None))
    elif not a.files:
        # Benchmarks standards
        for f in BENCHMARKS:
            try:
                name, coords = read_tsplib(f)
                instances.append((name, distance_matrix(coords), None))
                print(f"✓ Chargé : {f}")
            except FileNotFoundError:
                print(f"✗ Fichier manquant : {f}")
    else:
        for f in a.files:
            name, coords = read_tsplib(f)
            instances.append((name, distance_matrix(coords), None))

    if not instances:
        print("Aucune instance chargée. Mettez berlin52.tsp, eil76.tsp, kroA100.tsp dans le dossier.")
        return

    rows = []
    all_res = {}   # (inst, algo) -> res list (pour les courbes)

    for inst, dist, _ in instances:
        opt = OPTIMA.get(inst)
        per_algo = {}
        print(f"\n{'='*50}")
        print(f"Instance : {inst}  (optimum={'?' if opt is None else opt})")
        print(f"{'='*50}")
        for name, mk in configs().items():
            print(f"  {name} ... ", end="", flush=True)
            res = run_config(dist, mk, a.runs, a.iters, rho=a.rho)
            row, b, res_full = summarize(name, inst, res, opt)
            rows.append(row)
            per_algo[name] = b
            all_res[(inst, name)] = res_full
            print(f"best={row['best']}  gap={row['gap_mean_%']:.2f}%  "
                  f"succ={row['success<=2%']}%  t={row['time_s']}s")

        if wilcoxon and a.runs >= 6:
            for other in [n for n in per_algo if n != "AS"]:
                try:
                    p = wilcoxon(per_algo["AS"], per_algo[other]).pvalue
                except ValueError:      # différences toutes nulles
                    p = 1.0
                print(f"  → Wilcoxon AS vs {other} : p = {p:.4f} "
                      f"({'significatif' if p < 0.05 else 'non significatif'} α=0.05)")

    # Sauvegarde CSV
    with open(a.out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys())
        w.writeheader(); w.writerows(rows)
    print(f"\n✓ Résultats → {a.out}")

    # Sauvegarde des historiques pour les courbes
    import pickle
    with open("histories.pkl", "wb") as f:
        pickle.dump(all_res, f)
    print("✓ Historiques → histories.pkl  (utilisés par plot_results.py)")


if __name__ == "__main__":
    main()