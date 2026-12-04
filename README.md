# Game Theory in a Metaheuristic — ACO, PSO and Simulated Annealing

Course project **IVM2 2026 — "Théorie des jeux dans une métaheuristique"** (Dr Djamila Dahmani).

Three classical metaheuristics were each extended with a game-theory component, tested on the TSP and on continuous benchmark functions, and then compared at the same budget of **50,000 objective evaluations**.

| Folder | Metaheuristic | Game model | Hybrid |
| --- | --- | --- | --- |
| [`01_aco`](01_aco) | Ant System (ACO) | Congestion game, logit response | **AS-Cong** |
| [`02_pso`](02_pso) | Particle Swarm Optimization | Population game, replicator dynamics | **GT-PSO** |
| [`03_simulated_annealing`](03_simulated_annealing) | Simulated Annealing | Potential (identical-payoff) game, Nash multi-player | **NashSA-dynamic** |
| [`04_comparison`](04_comparison) | — | Fair cross-project comparison | `test.py` |

## Main result

**Chosen method: NashSA-dynamic** (90/100, against 60 for AS-Cong and 53 for GT-PSO). It is the only hybrid competitive on both problem families, and its game never makes it worse than plain simulated annealing.

**Qualification:** at the same budget, **ACO is the best TSP solver** (significantly better on berlin52 and eil76), but it was tested on the TSP only and its congestion game does not improve the plain Ant System. GT-PSO is the only hybrid whose game brings significant gains (Sphere, Rastrigin D30), but it fails on the TSP.

Mean results at 50,000 evaluations (30 runs):

| Method | berlin52 (opt. 7,542) | eil76 (opt. 538) | kroA100 (opt. 21,282) | Rastrigin D30 | Rosenbrock D30 |
| --- | --- | --- | --- | --- | --- |
| AS-Cong (λ = 0.25) | **7,577.8** | 557.5 | 22,641.0 | — | — |
| AS (no game) | 7,577.9 | **554.8** | 22,642.6 | — | — |
| GT-PSO | 11,020.7 | 938.3 | 52,097.3 | 58.14 | 26.95 (median **18.98**) |
| NashSA-dynamic | 7,864.5 | 568.1 | 22,539.5 | 0.062 | 25.44 |
| SA (no game) | 7,772.2 | 564.5 | **22,420.1** | **0.061** | **24.85** |

Full results, statistical tests and discussion: **[`report/final_report.pdf`](report/final_report.pdf)** · presentation: **[`slides/slides.pdf`](slides/slides.pdf)**.

## Repository structure

```
.
├── README.md                     this file
├── requirements.txt              Python dependencies for all projects
├── docs/
│   ├── assignment/               the project statement (Projet_IVM2_2026.pdf)
│   └── project_reports/          the individual report of each project (Parts A–F)
├── report/
│   ├── final_report.pdf          final comparative report
│   └── latex/                    LaTeX source + figures
├── slides/
│   ├── slides.pdf                presentation (Beamer)
│   └── latex/                    LaTeX source + figures
├── 01_aco/                       Ant System + congestion game (TSP)
│   ├── aco.py, game.py, tsplib.py, experiments.py, sensitivity.py, plot_results.py, visualizer.py
│   ├── berlin52.tsp, eil76.tsp, kroA100.tsp
│   ├── results.csv, histories.pkl, sensitivity.csv, plots/
│   └── rerun_50k/                rerun at 50,000 evaluations used in the comparison
├── 02_pso/                       GT-PSO (PSO + replicator dynamics)
│   ├── psogt/                    package: problems, game, algorithms, experiments
│   ├── run_experiments.py, run_sensitivity.py, analyze.py
│   ├── data/                     TSPLIB instances
│   ├── results/                  TSP and D10 runs (.npz)
│   ├── results_D30/              Rastrigin and Rosenbrock D30 runs used in the comparison
│   └── report_outputs/, results_sensitivity/, example_outputs/
├── 03_simulated_annealing/       NashSA (simulated annealing + Nash multi-player game)
│   ├── src/                      code
│   └── results/                  raw.csv, summary.csv, wilcoxon.csv, sensitivity.csv, plots/
└── 04_comparison/                fair comparison of the three projects
    ├── test.py
    └── results/                  outputs of test.py (all methods, hybrids only)
```

## Setup

Python ≥ 3.8.

```bash
pip install -r requirements.txt
```

## Reproducing the results

Each project folder has its own README with its full set of commands. The commands below reproduce the series used in the final comparison; run them from the repository root unless stated otherwise.

**1. ACO at 50,000 evaluations** (about 20–40 minutes):
```bash
python 01_aco/rerun_50k/run_aco_50k.py
```

**2. PSO on Rastrigin and Rosenbrock in dimension 30** (from `02_pso/`, a few minutes):
```bash
cd 02_pso
python run_experiments.py --family continuous --functions rastrigin rosenbrock --dim 30 --max-fe 50000 --runs 30 --workers 4 --out results_D30
cd ..
```
The PSO TSP runs in `02_pso/results/` use 100,000 evaluations; the comparison reads them at 50,000 on their best-so-far curves.

**3. Simulated annealing:** see [`03_simulated_annealing/README.md`](03_simulated_annealing/README.md).

**4. Fair comparison of the three projects:**
```bash
python 04_comparison/test.py \
    --aco 01_aco/rerun_50k/histories_50k.pkl \
    --pso 02_pso/results --pso 02_pso/results_D30 \
    --sa 03_simulated_annealing/results/raw.csv \
    --budget 50000 --out 04_comparison/results/all_methods
```
See [`04_comparison/README.md`](04_comparison/README.md) for what the script measures.

## Team

| Project | Member |
| --- | --- |
| ACO — Ant System + congestion game | Yousra |
| PSO — GT-PSO, replicator dynamics | Yasmine |
| Simulated annealing — NashSA | *(add your name)* |
