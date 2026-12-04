# Model (Part B)

## Game
**Population game** (evolutionary game theory). Population = the N particles of the swarm.

* **Players**: the N particles (anonymous, identical, they re-choose their strategy at every iteration).
* **Pure strategies** (S = 3), each a bundle (w, c1, c2, social exemplar):
  | strategy | w | c1 | c2 | social exemplar |
  |---|---|---|---|---|
  | EXPLORE | 0.90 | 2.0 | 1.0 | personal best of a random particle |
  | BALANCED | 0.7298 | 1.49618 | 1.49618 | best personal best in a ring neighbourhood (radius 2) |
  | EXPLOIT | 0.40 | 1.0 | 2.0 | global best |
* **State**: x in the simplex, x_s = share of the population playing s (x(0) = uniform).
  At each iteration, each particle draws its strategy from x.
* **Payoff of a particle** (in [0,1]):
  u_i = (1 - lam) * delta_i / max_j delta_j  +  lam * 1[ f_i < f(gbest before the move) ]
  with delta_i = max(0, f(pbest_i) - f_i) (improvement of the personal best; minimisation).
  First term: individual progress, normalised by the best progress of the iteration (scale-free: same
  formula for Rastrigin ~1e1 and TSP ~1e4). Second term: collective progress (new swarm best).
* **Payoff of a strategy**: pi_s = mean of u_i over the particles that played s, smoothed by an
  exponential moving average pi_s <- (1-beta) pi_s + beta * mean(u_i) (a strategy played by nobody keeps pi_s).
* **Update rule (replicator dynamics)**, with pi_bar = sum_s x_s pi_s and the relative advantage
  a_s = clip( (pi_s - pi_bar) / (pi_bar + eps), -1, 1 ):
  x_s <- x_s * (1 + eta * a_s), then renormalise and project on {x_s >= x_min}.
  (eta = 1, eps = 0 is the textbook discrete replicator x_s <- x_s pi_s / pi_bar.)
* **What the game changes in PSO**: the (w, c1, c2, exemplar) used by each particle at each iteration,
  i.e. the exploration/exploitation balance of the swarm, adapted online. It uses only information
  PSO already computes: **no extra function evaluation**.
* **Solution concept**: rest points / evolutionarily stable states of the replicator dynamics.
  The x_min floor acts as a mutation rate (no behaviour disappears), so the states reached are
  "interior" quasi-equilibria.

## Why replicator dynamics suits this problem
* The choice of PSO coefficients is a *repeated* choice among a small set of behaviours whose value
  depends on what the others do (a behaviour that works while the swarm is dispersed stops working when
  it has converged): that is a frequency-dependent payoff, the setting of evolutionary games.
* Players are numerous, anonymous and boundedly rational (they imitate what works), which is the
  assumption behind replicator dynamics, and no particle needs to compute a best response.
* It yields interpretable quantities (strategy shares, payoffs) that can be analysed over time.
* It is cheap: O(S) per iteration, no extra evaluations.

## TSP (discrete PSO)
Position = tour; velocity = ordered list of moves (u, v) "make v the successor of u" (one 2-opt move
each). pbest - x = moves turning x into pbest. Coefficients become keep-probabilities of moves:
inertia keeps each old move with probability w; the cognitive/social terms keep each move with
probability min(1, c * r / 2). The game is unchanged (same strategies, payoffs, dynamics).

## Protocol
Same swarm size (30), same number of function evaluations, same initial swarm in run r for all
algorithms, 30 independent runs, Wilcoxon rank-sum test (Mann-Whitney U) with Holm correction,
A12 effect size.
