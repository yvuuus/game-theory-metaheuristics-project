# Fair comparison of the three projects

`test.py` compares the three projects on equal terms. It runs no algorithm: it reads the raw results each project saved and compares them.

## What "fair" means here

1. **Same budget.** Every method is compared after the same number of objective evaluations (default 50,000). One evaluation is one complete solution whose cost is computed: one ant tour, one particle position, one annealing proposal.
   - Methods that saved best-so-far curves (ACO `histories.pkl`, PSO `.npz`) are read at exactly that budget.
   - Methods that saved only final values (annealing `raw.csv`) are accepted only if they ran at that budget; otherwise they are flagged `BUDGET MISMATCH` and left out of the tests.
2. **Same metrics.** Best, mean, standard deviation, median, gap to the optimum (TSP), success rates (gap ≤ 2 % and ≤ 5 % on the TSP; error ≤ 1 on Rastrigin and ≤ 5 on Rosenbrock), mean time.
3. **Same tests.**
   - Between projects: Wilcoxon–Mann–Whitney rank-sum test (the projects use different seeds).
   - Within a project: Wilcoxon signed-rank test, paired by run (run r uses the same seed for every method).
   - Holm correction per instance, α = 0.05, Vargha–Delaney A12 effect size, and the average rank over the instances every method was run on.

## Usage (from the repository root)

```bash
# all methods
python 04_comparison/test.py \
    --aco 01_aco/rerun_50k/histories_50k.pkl \
    --pso 02_pso/results --pso 02_pso/results_D30 \
    --sa 03_simulated_annealing/results/raw.csv \
    --budget 50000 --out 04_comparison/results/all_methods

# the three hybrids only
python 04_comparison/test.py \
    --aco 01_aco/rerun_50k/histories_50k.pkl \
    --pso 02_pso/results --pso 02_pso/results_D30 \
    --sa 03_simulated_annealing/results/raw.csv \
    --budget 50000 --methods "AS-Cong(lam=0.25)" GT-PSO NashSA-dynamic \
    --out 04_comparison/results/hybrids
```

Requires NumPy. SciPy gives exact p-values; without it, a normal approximation with tie correction is used.

## Outputs (`results/`)

Each output folder holds `report.md` (tables per instance), `summary.csv`, `tests.csv` and `ranks.csv`. Instances run by a single method (for example the PSO D10 functions) are described but not tested.
