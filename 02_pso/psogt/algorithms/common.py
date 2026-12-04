"""Pieces shared by the continuous and the TSP engines."""
from dataclasses import dataclass, field
import numpy as np

from ..game.strategies import GBEST, LBEST


def exemplar_indices(pbest_val, kind, rng, k=2):
    """For each particle, index of the particle whose personal best it imitates socially.

    kind: GBEST -> best of the swarm; LBEST -> best in a ring neighbourhood of radius k;
    RANDOM -> a uniformly random particle.
    """
    N = pbest_val.shape[0]
    idx_g = np.full(N, int(np.argmin(pbest_val)))
    neigh = (np.arange(N)[:, None] + np.arange(-k, k + 1)[None, :]) % N
    idx_l = neigh[np.arange(N), np.argmin(pbest_val[neigh], axis=1)]
    idx_r = rng.integers(0, N, size=N)
    return np.where(kind == GBEST, idx_g, np.where(kind == LBEST, idx_l, idx_r))


@dataclass
class RunResult:
    best_value: float
    best_solution: np.ndarray
    curve: np.ndarray            # best-so-far value after each iteration (length T+1)
    time: float
    hist_x: object = None        # (T, S) proportions of strategies (None for single-strategy variants)
    hist_pi: object = None       # (T, S) smoothed payoffs (GT-PSO only)
    strat_names: list = field(default_factory=list)
