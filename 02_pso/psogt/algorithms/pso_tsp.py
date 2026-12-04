"""Base discrete PSO engine for the TSP (edge-based sequence PSO, in the spirit of
Clerc 2004 / Wang et al. 2003).

Position  : a permutation of the cities, seen as a cyclic tour.
Velocity  : an ordered list of moves (u, v) meaning "make city v the successor of city u"
            (implemented as one 2-opt segment reversal). Moves are expressed with *cities*, not
            positions, so they stay meaningful whatever the rotation of the tour, and a move whose
            edge already exists is a no-op (so inertia cannot scramble a tour).
Subtraction target - x : the sequence of moves that transforms x into target (one move per
            target edge missing from x, so its length is the number of differing edges).
Coefficients: the PSO coefficients are turned into keep-probabilities of each move:
        inertia term   : each move of the old velocity is kept with probability w
        cognitive term : each move of (pbest - x) is kept with probability min(1, c1 * r1 / C_SCALE)
        social term    : each move of (exemplar - x) is kept with probability min(1, c2 * r2 / C_SCALE)
New position = x with all kept moves applied in order.
"""
import time
import numpy as np

from .common import exemplar_indices, RunResult

C_SCALE = 2.0   # c * r / C_SCALE lies in [0, 1] for c <= 2


def _successors(tour):
    n = len(tour)
    succ = [0] * n
    for k in range(n):
        succ[tour[k]] = tour[(k + 1) % n]
    return succ


def edge_moves(src, tgt):
    """Moves (u, v) that transform the cyclic tour `src` into the cyclic tour `tgt`."""
    n = len(src)
    # tours are undirected: use the orientation of tgt that agrees best with src
    succ = _successors(src)
    fwd = sum(1 for k in range(n) if succ[tgt[k]] == tgt[(k + 1) % n])
    bwd = sum(1 for k in range(n) if succ[tgt[(k + 1) % n]] == tgt[k])
    if bwd > fwd:
        tgt = tgt[::-1]
    a = list(src)
    moves = []
    for k in range(n - 1):
        u, v = tgt[k], tgt[k + 1]
        i = a.index(u)
        a = a[i:] + a[:i]                    # rotate so that u is first
        if a[1] != v:
            j = a.index(v)
            a[1:j + 1] = a[1:j + 1][::-1]    # 2-opt move: v becomes the successor of u
            moves.append((u, v))
    return moves


def apply_move(tour, u, v):
    i = tour.index(u)
    t = tour[i:] + tour[:i]
    if t[1] != v:
        j = t.index(v)
        t[1:j + 1] = t[1:j + 1][::-1]
    return t


def _keep(moves, prob, rng):
    if not moves or prob <= 0.0:
        return []
    if prob >= 1.0:
        return list(moves)
    m = rng.random(len(moves)) < prob
    return [s for s, k in zip(moves, m) if k]


def run_pso_tsp(problem, controller, n_particles=30, max_fe=50000, seed=0):
    t0 = time.perf_counter()
    N, n = n_particles, problem.n
    init_rng = np.random.default_rng(seed)             # same initial swarm for every algorithm
    rng = np.random.default_rng(seed + 1_000_003)

    X = np.array([init_rng.permutation(n) for _ in range(N)])
    f = problem.lengths(X)
    pbest, pbest_val = X.copy(), f.copy()
    vel = [[] for _ in range(N)]

    T = max_fe // N - 1
    controller.reset(N, T)
    curve = np.empty(T + 1)
    curve[0] = pbest_val.min()

    for t in range(1, T + 1):
        P = controller.begin_iteration(t - 1, rng)
        soc = exemplar_indices(pbest_val, P.kind, rng)
        pb_list = pbest.tolist()
        for i in range(N):
            xi = X[i].tolist()
            new_v = _keep(vel[i], P.w[i], rng)                                        # inertia
            new_v += _keep(edge_moves(xi, pb_list[i]),
                           min(1.0, P.c1[i] * rng.random() / C_SCALE), rng)           # cognitive
            new_v += _keep(edge_moves(xi, pb_list[soc[i]]),
                           min(1.0, P.c2[i] * rng.random() / C_SCALE), rng)           # social
            if len(new_v) > n:
                new_v = new_v[-n:]
            for u, v in new_v:
                xi = apply_move(xi, u, v)
            X[i] = xi
            vel[i] = new_v
        f = problem.lengths(X)

        # observations given to the game (no extra tour evaluation)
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
