# GT-PSO: Particle Swarm Optimisation driven by replicator dynamics

PSO (metaheuristic) + evolutionary game theory (replicator dynamics).
The particles are the players of a population game; the strategies are three PSO behaviours
(EXPLORE / BALANCED / EXPLOIT); the proportions of the behaviours evolve according to the replicator
equation, using the search progress of each behaviour as payoff. See `MODEL.md` for the full model (Part B).

## Layout
```
psogt/
  problems/      continuous.py (Sphere, Rastrigin, Rosenbrock, Ackley, Griewank), tsp.py (TSPLIB parser)
  game/          strategies.py (pure strategies), replicator.py (payoffs, replicator dynamics)
  algorithms/    pso_continuous.py, pso_tsp.py (base engines), controllers.py (PSO, PSO-LDIW, PSO-MIX, GT-PSO)
  experiments/   runner.py (independent runs), stats.py (tests), plots.py (figures)
run_experiments.py   main experiments (Part E)
run_sensitivity.py   sensitivity study (Part E)
analyze.py           tables, tests, figures (Part F)
data/                berlin52.tsp, eil76.tsp, kroA100.tsp
example_outputs/     summary + figures obtained on the continuous benchmarks (30 runs)
```
Python >= 3.8; NumPy only for the algorithms; SciPy (rank-sum test) and Matplotlib (figures) for the analysis.

## Algorithms compared (same engine, same initial swarm for run r, same evaluation budget)
| name | description |
|---|---|
| PSO | constriction PSO, w=0.7298, c1=c2=1.49618, gbest |
| PSO-LDIW | inertia decreasing linearly 0.9 -> 0.4, c1=c2=2, gbest |
| PSO-MIX | ablation: the three strategies, with *fixed* uniform proportions (the game is switched off) |
| GT-PSO | the three strategies, proportions driven by replicator dynamics |

## Run
```bash
pip install -r requirements.txt

# 1) continuous functions (D=10, 50 000 evaluations, 30 runs) 
python run_experiments.py --family continuous --functions sphere rastrigin rosenbrock ackley --dim 10 --workers 4

# 2) TSP (100 000 evaluations, 30 runs; about 5-15 s per run, so use --workers)
python run_experiments.py --family tsp --tsp-files data/berlin52.tsp data/eil76.tsp data/kroA100.tsp --workers 4

# 3) tables + Wilcoxon tests + figures
python analyze.py --results results --out report_outputs

# 4) sensitivity study (one-at-a-time on eta, x_min, beta, lam, swarm size)
python run_sensitivity.py --function rastrigin --dim 10 --runs 30 --workers 4
python run_sensitivity.py --function rosenbrock --dim 10 --runs 30 --workers 4
python run_sensitivity.py --tsp-file data/berlin52.tsp --runs 30 --workers 4

# smoke test (about 30 s): python run_experiments.py --quick && python analyze.py
```
Other useful options: `--dim 30`, `--max-fe`, `--tsp-tol 0.2` (TSP success = tour <= optimum*(1+tol)),
`--eta/--x-min/--beta/--lam` (GT-PSO parameters), `--algos PSO GT-PSO`.

Outputs of `analyze.py`: `summary.md` / `summary.csv` (best, mean, std, median, success rate, evaluations
to target, time, gap), `tests.csv` (p-values, Holm correction, A12 effect size), and in `figures/`:
`*_convergence.png`, `*_strategies.png` (strategy proportions), `*_payoffs.png`, `*_boxplot.png`.
