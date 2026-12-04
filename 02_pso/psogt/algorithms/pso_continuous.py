"""Base PSO engine for continuous problems (vectorised with NumPy)."""
import time
import numpy as np

from .common import exemplar_indices, RunResult


def run_pso_continuous(problem, controller, n_particles=30, max_fe=50000, seed=0, vmax_frac=0.5):
    t0 = time.perf_counter()
    N, D = n_particles, problem.dim
    lo, hi = problem.lower, problem.upper
    span = hi - lo

    init_rng = np.random.default_rng(seed)             # same initial swarm for every algorithm
    rng = np.random.default_rng(seed + 1_000_003)      # stream used by the algorithm itself
    X = lo + init_rng.random((N, D)) * span
    V = init_rng.uniform(-0.1, 0.1, (N, D)) * span
    f = problem.evaluate(X)
    pbest, pbest_val = X.copy(), f.copy()

    T = max_fe // N - 1                                 # iterations after the initial evaluation
    controller.reset(N, T)
    curve = np.empty(T + 1)
    curve[0] = pbest_val.min()
    vmax = vmax_frac * span

    for t in range(1, T + 1):
        P = controller.begin_iteration(t - 1, rng)
        G = pbest[exemplar_indices(pbest_val, P.kind, rng)]
        r1, r2 = rng.random((N, D)), rng.random((N, D))
        V = P.w[:, None] * V + P.c1[:, None] * r1 * (pbest - X) + P.c2[:, None] * r2 * (G - X)
        np.clip(V, -vmax, vmax, out=V)
        X = X + V
        out = (X < lo) | (X > hi)
        if out.any():
            X = np.clip(X, lo, hi)
            V[out] = 0.0
        f = problem.evaluate(X)

        # observations given to the game (no extra function evaluation)
        gbest_old = pbest_val.min()
        delta = np.maximum(pbest_val - f, 0.0)
        controller.end_iteration(P, delta, f < gbest_old)

        better = f < pbest_val
        pbest[better], pbest_val[better] = X[better], f[better]
        curve[t] = pbest_val.min()

    hx, hp, names = controller.history()
    j = int(np.argmin(pbest_val))
    return RunResult(float(pbest_val[j]), pbest[j].copy(), curve,
                     time.perf_counter() - t0, hx, hp, names)
