"""Controllers: decide, at every iteration, which (w, c1, c2, exemplar) each particle uses.

The PSO engines (continuous / TSP) are identical for every variant; only the controller changes.
This guarantees that the comparison isolates the effect of the game.

    PSO       : fixed constriction PSO (reference)
    PSO-LDIW  : linearly decreasing inertia 0.9 -> 0.4 (classical adaptive reference)
    PSO-MIX   : static uniform mix of the 3 strategies (ablation: the game is switched off)
    GT-PSO    : the 3 strategies with proportions driven by replicator dynamics
"""
from dataclasses import dataclass
import numpy as np

from ..game.strategies import Strategy, GBEST, W_STD, C_STD, default_strategies
from ..game.replicator import ReplicatorGame, compute_rewards


@dataclass
class IterParams:
    idx: np.ndarray    # strategy index of each particle (0 for single-strategy variants)
    w: np.ndarray
    c1: np.ndarray
    c2: np.ndarray
    kind: np.ndarray   # exemplar kind of each particle


class BaseController:
    name = "base"
    has_history = False

    def reset(self, n_particles, total_iters):
        self.N, self.T = n_particles, total_iters

    def begin_iteration(self, t, rng):
        raise NotImplementedError

    def end_iteration(self, params, delta, beat_gbest):
        pass

    def history(self):
        return None, None, []


class FixedPSO(BaseController):
    name = "PSO"

    def __init__(self):
        self.strategy = Strategy("STD", W_STD, C_STD, C_STD, GBEST)

    def begin_iteration(self, t, rng):
        N, s = self.N, self.strategy
        return IterParams(np.zeros(N, int), np.full(N, s.w), np.full(N, s.c1),
                          np.full(N, s.c2), np.full(N, s.kind))


class LinearInertiaPSO(BaseController):
    name = "PSO-LDIW"

    def __init__(self, w_start=0.9, w_end=0.4, c=2.0):
        self.w_start, self.w_end, self.c = w_start, w_end, c

    def begin_iteration(self, t, rng):
        N = self.N
        w = self.w_start - (self.w_start - self.w_end) * t / max(1, self.T - 1)
        return IterParams(np.zeros(N, int), np.full(N, w), np.full(N, self.c),
                          np.full(N, self.c), np.full(N, GBEST))


class _MultiStrategy(BaseController):
    def __init__(self, strategies=None):
        self.strategies = strategies or default_strategies()
        self.S = len(self.strategies)
        self._w = np.array([s.w for s in self.strategies])
        self._c1 = np.array([s.c1 for s in self.strategies])
        self._c2 = np.array([s.c2 for s in self.strategies])
        self._k = np.array([s.kind for s in self.strategies])

    def _params(self, idx):
        return IterParams(idx, self._w[idx], self._c1[idx], self._c2[idx], self._k[idx])


class StaticMixPSO(_MultiStrategy):
    name = "PSO-MIX"
    has_history = True

    def reset(self, n_particles, total_iters):
        super().reset(n_particles, total_iters)
        self.x_hist = []

    def begin_iteration(self, t, rng):
        self.x_hist.append(np.full(self.S, 1.0 / self.S))
        return self._params(rng.integers(0, self.S, size=self.N))

    def history(self):
        return np.array(self.x_hist), None, [s.name for s in self.strategies]


class GamePSO(_MultiStrategy):
    name = "GT-PSO"
    has_history = True

    def __init__(self, eta=0.1, x_min=0.15, beta=0.3, lam=0.5, eps=0.05, strategies=None):
        super().__init__(strategies)
        self.game = ReplicatorGame(self.S, eta=eta, x_min=x_min, beta=beta, lam=lam, eps=eps)

    def reset(self, n_particles, total_iters):
        super().reset(n_particles, total_iters)
        self.game.reset()

    def begin_iteration(self, t, rng):
        return self._params(self.game.sample(self.N, rng))

    def end_iteration(self, params, delta, beat_gbest):
        rewards = compute_rewards(delta, beat_gbest, self.game.lam)
        self.game.update(params.idx, rewards)

    def history(self):
        return (np.array(self.game.x_hist), np.array(self.game.pi_hist),
                [s.name for s in self.strategies])


ALGOS = ["PSO", "PSO-LDIW", "PSO-MIX", "GT-PSO"]


def make_controller(algo, cfg=None):
    cfg = cfg or {}
    if algo == "PSO":
        return FixedPSO()
    if algo == "PSO-LDIW":
        return LinearInertiaPSO()
    if algo == "PSO-MIX":
        return StaticMixPSO()
    if algo == "GT-PSO":
        return GamePSO(eta=cfg.get("eta", 0.1), x_min=cfg.get("x_min", 0.15),
                       beta=cfg.get("beta", 0.3), lam=cfg.get("lam", 0.5),
                       eps=cfg.get("eps", 0.05))
    raise ValueError(f"Unknown algorithm {algo}")
