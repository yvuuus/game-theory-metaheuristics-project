# NashSA — Simulated Annealing with a Nash multi-player game

Simulated annealing (metaheuristic) + a non-cooperative game with identical payoffs (exact potential game, Φ = −f).
The solution is split into blocks of variables; each of the **K = 4 players** is an annealer that controls one block and proposes moves inside it. All players share the payoff u(s) = −f(s), and each accepts a move with the Metropolis rule min(1, exp(−Δ/Tᵢ)). The blocks are re-assigned at random every **R = 10** rounds (dynamic partition). The full model is described in the project report ([`docs/project_reports/Simulated_Annealing_Nash_multiplayer.pdf`](../docs/project_reports/Simulated_Annealing_Nash_multiplayer.pdf), Part B).

## Methods compared (same seed 1000 + r for run r, 50,000 evaluations)

| Name | Description |
| --- | --- |
| SA | classical simulated annealing (reference) |
| SA-indep(K=4) | K independent annealers, best of the K |
| PT(K=4) | parallel tempering with K chains |
| NashSA-fixed | the game with a fixed partition of the blocks (R = 0) |
| NashSA-dynamic | the game with blocks re-assigned every R rounds |
| NashSA-dynamic-adaptT | dynamic partition + adaptive temperature per player |

Problems: Rastrigin and Rosenbrock in dimension 30, berlin52, eil76, kroA100.

## Code (`src/`)

| Module | Role |
| --- | --- |
| `problems.py` | Rastrigin, Rosenbrock, TSP and TSPLIB reader (EUC_2D) |
| `sa_base.py` | classical SA, cooling, calibration of T₀, convergence recorder |
| `nash_sa.py` | the game-theory component: players, blocks, sequential game, Nash gap, dynamic re-partition, adaptive temperature |
| `baselines.py` | K independent annealers (best of K) and parallel tempering |
| `stats_utils.py` | paired Wilcoxon test and Holm correction |
| `experiments.py` | runs, tables, tests, plots, game analysis, sensitivity |

NumPy for the algorithms, SciPy for the Wilcoxon test, Matplotlib for the plots.

## Results (`results/`)

| File | Content |
| --- | --- |
| `raw.csv` | final value of every run (problem, method, run, best_f, time_s) |
| `summary.csv` | best, mean, std, median, success rate, evaluations to success, time |
| `wilcoxon.csv` | paired Wilcoxon tests of NashSA-dynamic against each other method, Holm-corrected |
| `sensitivity.csv` | sensitivity to K and R on the five problems |
| `plots/` | convergence curves, game quantities (Nash gap, acceptance rate, temperature multiplier), sensitivity |
