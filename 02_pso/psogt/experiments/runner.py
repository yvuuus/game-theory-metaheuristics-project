"""Run independent executions of the algorithms on one problem instance (optionally in parallel)."""
import json
import os
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache

import numpy as np

from ..algorithms.controllers import make_controller, ALGOS
from ..algorithms.pso_continuous import run_pso_continuous
from ..algorithms.pso_tsp import run_pso_tsp
from ..problems.continuous import make_problem
from ..problems.tsp import TSPProblem

DEFAULT_CFG = dict(n_particles=30, max_fe=50000, eta=0.1, x_min=0.15, beta=0.3, lam=0.5,
                   eps=0.05, tsp_tol=0.30)


@lru_cache(maxsize=None)
def _get_problem(family, name_or_path, dim, tsp_tol):
    if family == "continuous":
        return make_problem(name_or_path, dim)
    return TSPProblem(name_or_path, tol=tsp_tol)


def _task(args):
    spec, algo, seed, cfg = args
    problem = _get_problem(spec["family"], spec["key"], spec.get("dim"), cfg["tsp_tol"])
    controller = make_controller(algo, cfg)
    engine = run_pso_continuous if spec["family"] == "continuous" else run_pso_tsp
    res = engine(problem, controller, cfg["n_particles"], cfg["max_fe"], seed)
    return algo, seed, res


def run_batch(spec, algos, n_runs, cfg, workers=1, seed0=0, verbose=True):
    """Returns {algo: [RunResult, ...]} ordered by seed. Run r uses seed seed0 + r for every algorithm,
    so all algorithms start from the same initial swarm in run r."""
    cfg = {**DEFAULT_CFG, **cfg}
    tasks = [(spec, a, seed0 + r, cfg) for a in algos for r in range(n_runs)]
    out = {a: {} for a in algos}
    if workers > 1:
        with ProcessPoolExecutor(max_workers=workers) as ex:
            for k, (a, s, res) in enumerate(ex.map(_task, tasks, chunksize=1)):
                out[a][s] = res
                if verbose and (k + 1) % 20 == 0:
                    print(f"    {k + 1}/{len(tasks)} runs done", flush=True)
    else:
        for k, t in enumerate(tasks):
            a, s, res = _task(t)
            out[a][s] = res
            if verbose and (k + 1) % 20 == 0:
                print(f"    {k + 1}/{len(tasks)} runs done", flush=True)
    return {a: [out[a][s] for s in sorted(out[a])] for a in algos}


def summarise_instance(spec, cfg):
    cfg = {**DEFAULT_CFG, **cfg}
    return _get_problem(spec["family"], spec["key"], spec.get("dim"), cfg["tsp_tol"])


def save_results(out_dir, spec, results, cfg):
    """One .npz per (instance, algorithm): final values, times, FE-to-target, curves, game history."""
    cfg = {**DEFAULT_CFG, **cfg}
    os.makedirs(out_dir, exist_ok=True)
    problem = summarise_instance(spec, cfg)
    N = cfg["n_particles"]
    for algo, runs in results.items():
        final = np.array([r.best_value for r in runs])
        times = np.array([r.time for r in runs])
        curves = np.array([r.curve for r in runs])
        target = problem.target
        fe_hit = np.full(len(runs), np.nan)
        if target is not None:
            for k, c in enumerate(curves):
                hit = np.nonzero(c <= target)[0]
                if hit.size:
                    fe_hit[k] = (hit[0] + 1) * N          # evaluations used when the target was first reached
        meta = dict(instance=problem.instance, family=problem.family, algo=algo,
                    optimum=problem.optimum, target=target, n_particles=N, cfg=cfg,
                    strat_names=runs[0].strat_names)
        arrays = dict(final=final, times=times, curves=curves, fe_hit=fe_hit,
                      meta=np.array(json.dumps(meta, default=float)))
        if runs[0].hist_x is not None:
            arrays["hist_x"] = np.array([r.hist_x for r in runs])
        if runs[0].hist_pi is not None:
            arrays["hist_pi"] = np.array([r.hist_pi for r in runs])
        np.savez_compressed(os.path.join(out_dir, f"{problem.instance}__{algo}.npz"), **arrays)
