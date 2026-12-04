"""
Rerun of the ACO experiments at the common budget of 50,000 objective evaluations,
used by the cross-project comparison (04_comparison).

One evaluation = one complete ant tour. With m = n ants per iteration, each instance
gets ceil(50000 / n) iterations: 962 (berlin52), 658 (eil76), 500 (kroA100).

Methods: AS (no game), AS-Cong(lam=1) and AS-Cong(lam=0.25), all with T = 1 and rho = 0.5,
30 runs with seeds 0..29. It uses the project's own aco.py, game.py and tsplib.py.

Usage (from the repository root):
    python 01_aco/rerun_50k/run_aco_50k.py              # 30 runs, about 20-40 minutes
    python 01_aco/rerun_50k/run_aco_50k.py --runs 3     # quick check
Output: 01_aco/rerun_50k/histories_50k.pkl (same format as the project's histories.pkl).
"""
import argparse
import math
import os
import pickle
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ACO_DIR = os.path.dirname(HERE)
sys.path.insert(0, ACO_DIR)

from tsplib import read_tsplib, distance_matrix  # noqa: E402
from aco import ACO, ProportionalRule  # noqa: E402
from game import CongestionRule  # noqa: E402

BUDGET = 50_000
INSTANCES = ["berlin52.tsp", "eil76.tsp", "kroA100.tsp"]
CONFIGS = {
    "AS": lambda: ProportionalRule(),
    "AS-Cong(lam=1)": lambda: CongestionRule(lam=1.0, temp=1.0),
    "AS-Cong(lam=0.25)": lambda: CongestionRule(lam=0.25, temp=1.0),
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", type=int, default=30)
    ap.add_argument("--rho", type=float, default=0.5)
    ap.add_argument("--out", default=os.path.join(HERE, "histories_50k.pkl"))
    a = ap.parse_args()

    results = {}
    for inst_file in INSTANCES:
        r = read_tsplib(os.path.join(ACO_DIR, inst_file))
        coords = r[1] if isinstance(r, tuple) else r
        name = os.path.splitext(inst_file)[0]
        dist = distance_matrix(coords)
        iters = math.ceil(BUDGET / len(dist))
        for algo, make_rule in CONFIGS.items():
            runs = []
            for seed in range(a.runs):
                t0 = time.time()
                out = ACO(dist, rule=make_rule(), seed=seed, rho=a.rho).run(iters)
                runs.append({"best_len": out["best_len"], "time": time.time() - t0,
                             "history": {"best": list(out["history"]["best"])}})
                print(f"{name:9s} {algo:18s} run {seed:2d}  best {out['best_len']:8.0f}  "
                      f"{runs[-1]['time']:5.1f}s", flush=True)
            results[(name, algo)] = runs
    with open(a.out, "wb") as f:
        pickle.dump(results, f)
    print("saved", a.out)


if __name__ == "__main__":
    main()
