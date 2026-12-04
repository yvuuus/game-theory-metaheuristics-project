"""Evolutionary game played by the particles: replicator dynamics.

Population game
---------------
* Players    : the N particles (a large population of identical, anonymous players).
* Strategies : S pure strategies (see strategies.py).
* State      : x in the simplex, x_s = share of the population playing strategy s.
* Payoff     : normalised search progress made by the particles that played s
               (see `compute_rewards`), smoothed over time.
* Dynamics   : discrete-time replicator equation written with the *relative* advantage
                    a_s = (pi_s - pi_bar) / (pi_bar + eps),     pi_bar = sum_k x_k pi_k
                    x_s <- x_s * (1 + eta * a_s)
               (eta = 1, eps = 0 gives the textbook x_s <- x_s * pi_s / pi_bar). The relative form is
               scale-free: payoffs are small in absolute value because few particles improve at each
               iteration, but what matters for selection is how a strategy compares with the average.
               An epsilon-floor then keeps every strategy alive.
"""
import numpy as np


def compute_rewards(delta, beat_gbest, lam):
    """Individual payoff u_i in [0, 1] of every particle for the current iteration.

        u_i = (1 - lam) * delta_i / max_j(delta_j)  +  lam * 1[ f_i < f(gbest before the move) ]

    delta_i = max(0, f(pbest_i) - f_i)  is the improvement of the particle's personal best.
    - the first term is scale-free (divided by the best improvement of the iteration),
      so the same formula works for Rastrigin (values ~1e1) and TSP (values ~1e4);
    - the second term rewards a particle that improves on the *swarm's* best (collective progress).
    """
    dmax = delta.max()
    local = delta / dmax if dmax > 0.0 else np.zeros_like(delta)
    return (1.0 - lam) * local + lam * beat_gbest.astype(float)


class ReplicatorGame:
    def __init__(self, n_strategies, eta=0.1, x_min=0.15, beta=0.3, lam=0.5, eps=0.05):
        if not (0.0 <= x_min < 1.0 / n_strategies):
            raise ValueError("x_min must satisfy 0 <= x_min < 1/S")
        self.S = n_strategies
        self.eta, self.x_min, self.beta, self.lam, self.eps = eta, x_min, beta, lam, eps
        self.reset()

    def reset(self):
        self.x = np.full(self.S, 1.0 / self.S)   # start from the uniform mixed strategy
        self.pi = np.zeros(self.S)               # smoothed payoff of each strategy
        self.x_hist, self.pi_hist = [], []

    def sample(self, n_players, rng):
        """Every particle draws its pure strategy from the current population state."""
        self.x_hist.append(self.x.copy())
        return rng.choice(self.S, size=n_players, p=self.x)

    def update(self, strat_idx, rewards):
        # 1) payoff of each strategy = mean reward of its players (EMA-smoothed for stability).
        #    A strategy nobody played keeps its previous payoff.
        for s in range(self.S):
            mask = strat_idx == s
            if mask.any():
                self.pi[s] = (1.0 - self.beta) * self.pi[s] + self.beta * rewards[mask].mean()
        # 2) replicator step
        pi_bar = float(self.x @ self.pi)
        adv = np.clip((self.pi - pi_bar) / (pi_bar + self.eps), -1.0, 1.0)
        x_new = self.x * (1.0 + self.eta * adv)
        x_new = np.clip(x_new, 0.0, None)
        x_new /= x_new.sum()
        # 3) epsilon-floor: project onto {x in simplex, x_s >= x_min}. It only acts when a share
        #    falls under the floor (acts as mutation: no behaviour ever disappears completely).
        for _ in range(self.S):
            low = x_new < self.x_min
            if not low.any():
                break
            free = ~low
            x_new[low] = self.x_min
            x_new[free] *= (1.0 - self.x_min * low.sum()) / x_new[free].sum()
        self.x = x_new
        self.pi_hist.append(self.pi.copy())
