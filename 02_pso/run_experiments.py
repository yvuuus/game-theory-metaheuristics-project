#!/usr/bin/env python3
"""Run the main experiments (Part E).

Examples
--------
  # continuous benchmark functions, 30 runs each, D = 10, 50 000 evaluations
  python run_experiments.py --family continuous --functions sphere rastrigin rosenbrock ackley --dim 10 --workers 4

  # TSPLIB instances
  python run_experiments.py --family tsp --tsp-files data/berlin52.tsp data/eil76.tsp data/kroA100.tsp \
         --max-fe 100000 --workers 4

  # very short smoke test (3 runs, 5 000 evaluations)
  python run_experiments.py --quick
"""
import argparse
import os
import sys
import time

from psogt.algorithms.controllers import ALGOS
from psogt.experiments.runner import run_batch, save_results, DEFAULT_CFG


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--family", choices=["continuous", "tsp", "both"], default="both")
    ap.add_argument("--functions", nargs="+", default=["sphere", "rastrigin", "rosenbrock", "ackley"])
    ap.add_argument("--dim", type=int, default=10)
    ap.add_argument("--tsp-files", nargs="+",
                    default=["data/berlin52.tsp", "data/eil76.tsp", "data/kroA100.tsp"])
    ap.add_argument("--algos", nargs="+", default=ALGOS, choices=ALGOS)
    ap.add_argument("--runs", type=int, default=30)
    ap.add_argument("--n-particles", type=int, default=DEFAULT_CFG["n_particles"])
    ap.add_argument("--max-fe", type=int, default=None,
                    help="evaluation budget (default: 50000 continuous, 100000 TSP)")
    ap.add_argument("--tsp-tol", type=float, default=DEFAULT_CFG["tsp_tol"],
                    help="TSP success = tour length <= optimum * (1 + tol)")
    for p in ("eta", "x_min", "beta", "lam", "eps"):
        ap.add_argument(f"--{p.replace('_', '-')}", type=float, default=DEFAULT_CFG[p])
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--seed0", type=int, default=0)
    ap.add_argument("--out", default="results")
    ap.add_argument("--quick", action="store_true", help="smoke test: 3 runs, 5000 evaluations")
    a = ap.parse_args()

    if a.quick:
        a.runs, a.max_fe = 3, 5000

    specs = []
    if a.family in ("continuous", "both"):
        specs += [dict(family="continuous", key=f, dim=a.dim, fe=a.max_fe or 50000) for f in a.functions]
    if a.family in ("tsp", "both"):
        specs += [dict(family="tsp", key=p, fe=a.max_fe or 100000) for p in a.tsp_files if os.path.exists(p)]
        missing = [p for p in a.tsp_files if not os.path.exists(p)]
        if missing and a.family != "continuous":
            print("WARNING: files not found, skipped:", missing, file=sys.stderr)

    for spec in specs:
        cfg = dict(n_particles=a.n_particles, max_fe=spec["fe"], eta=a.eta, x_min=a.x_min, beta=a.beta,
                   lam=a.lam, eps=a.eps, tsp_tol=a.tsp_tol)
        t0 = time.time()
        print(f"[{spec['key']}] {a.runs} runs x {len(a.algos)} algorithms, {cfg['max_fe']} evaluations each", flush=True)
        results = run_batch(spec, a.algos, a.runs, cfg, workers=a.workers, seed0=a.seed0)
        save_results(a.out, spec, results, cfg)
        print(f"    done in {time.time() - t0:.0f}s -> {a.out}/", flush=True)


if __name__ == "__main__":
    main()
