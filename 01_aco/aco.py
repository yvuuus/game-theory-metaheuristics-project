"""ACO de base (Ant System) avec règle de transition interchangeable.

Les fourmis se déplacent EN PARALLÈLE (étape par étape), ce qui permet
de mesurer la charge (congestion) des arêtes pendant la construction.
"""
import numpy as np
from tsplib import tour_lengths, nearest_neighbor_length


def sample_next(p, visited, rng):
    """Tire une ville suivante par fourmi à partir des probabilités p (m x n)."""
    m, n = p.shape
    r = rng.random(m)[:, None]
    idx = np.minimum((p.cumsum(axis=1) < r).sum(axis=1), n - 1)
    ar = np.arange(m)
    bad = visited[ar, idx]  # garde-fou numérique
    if bad.any():
        idx[bad] = p[bad].argmax(axis=1)
    return idx


class ProportionalRule:
    """Règle classique d'Ant System : P(j) ∝ tau^a * eta^b."""
    name = "AS"

    def choose(self, attr, cur, visited, load, m, rng):
        w = attr[cur] * ~visited
        p = w / w.sum(axis=1, keepdims=True)
        return sample_next(p, visited, rng)


class ACO:
    def __init__(self, dist, m=None, alpha=1.0, beta=3.0, rho=0.1, q=1.0,
                 rule=None, seed=None):
        self.dist = dist
        self.n = len(dist)
        self.m = m or self.n
        self.alpha, self.beta, self.rho, self.q = alpha, beta, rho, q
        self.rule = rule or ProportionalRule()
        self.rng = np.random.default_rng(seed)
        eta = 1.0 / np.maximum(dist, 1e-9)
        np.fill_diagonal(eta, 0.0)
        self.eta = eta
        self.tau0 = self.m / nearest_neighbor_length(dist)

    def _build_tours(self, tau):
        n, m, rng = self.n, self.m, self.rng
        attr = (tau ** self.alpha) * (self.eta ** self.beta)
        ar = np.arange(m)
        tours = np.zeros((m, n), dtype=int)
        start = rng.integers(0, n, m)
        tours[:, 0] = start
        visited = np.zeros((m, n), bool)
        visited[ar, start] = True
        load = np.zeros((n, n))  # nb de fourmis ayant pris (i,j) à cette itération
        cur = start
        for step in range(1, n):
            nxt = self.rule.choose(attr, cur, visited, load, m, rng)
            tours[:, step] = nxt
            visited[ar, nxt] = True
            np.add.at(load, (cur, nxt), 1)
            np.add.at(load, (nxt, cur), 1)
            cur = nxt
        return tours, load

    def run(self, n_iter=200):
        n = self.n
        tau = np.full((n, n), self.tau0)
        best_len, best_tour = np.inf, None
        hist = {"best": [], "iter_best": [], "congestion": [],
                "entropy": [], "diversity": []}  # diversity = nb de tours distincts
        for _ in range(n_iter):
            tours, load = self._build_tours(tau)
            lens = tour_lengths(self.dist, tours)
            i = int(lens.argmin())
            if lens[i] < best_len:
                best_len, best_tour = float(lens[i]), tours[i].copy()
            # --- mise à jour des phéromones (inchangée par le jeu) ---
            tau *= (1.0 - self.rho)
            nxt = np.roll(tours, -1, axis=1)
            dep = np.repeat(self.q / lens, n)
            np.add.at(tau, (tours.ravel(), nxt.ravel()), dep)
            np.add.at(tau, (nxt.ravel(), tours.ravel()), dep)
            # --- grandeurs liées au jeu (pour la Partie F) ---
            used = load[np.triu_indices(n, 1)]
            used = used[used > 0]
            cong = float(used.mean() / self.m) if len(used) else 0.0
            pr = used / used.sum()
            ent = float(-(pr * np.log(pr)).sum())
            # tours distincts : un tour = ensemble d'arêtes (indépendant du départ/sens)
            codes = np.minimum(tours, nxt) * n + np.maximum(tours, nxt)
            div = len({tuple(r) for r in np.sort(codes, axis=1).tolist()})
            hist["best"].append(best_len)
            hist["iter_best"].append(float(lens[i]))
            hist["congestion"].append(cong)
            hist["entropy"].append(ent)
            hist["diversity"].append(div)
        return {"best_len": best_len, "best_tour": best_tour, "history": hist}