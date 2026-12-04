# Fair comparison at 50,000 evaluations

Rank-sum test (Wilcoxon-Mann-Whitney) between projects, signed-rank test (paired by run) within a project; Holm-corrected per instance, alpha = 0.05. A12 > 0.5 means the first method tends to be better (lower values).


## berlin52 (optimum 7542)

| Method | Project | Best | Mean | Std | Median | Gap % | Success <=2% | Success <=5% | Time (s) |
|---|---|---|---|---|---|---|---|---|---|
| AS-Cong(lam=0.25) | ACO | 7,542.00 | 7,577.77 | 49.19 | 7,548.00 | 0.47 | 100.0% | 100.0% | 4.6 |
| NashSA-dynamic | SA | 7,542.00 | 7,864.47 | 243.13 | 7,832.50 | 4.28 | 26.7% | 63.3% | 16.6 |
| GT-PSO | PSO | 9,840.00 | 11,020.73 | 752.71 | 11,112.50 | 46.12 | 0.0% | 0.0% | 9.2 |

| Comparison | Test | p | p (Holm) | A12 | Verdict |
|---|---|---|---|---|---|
| AS-Cong(lam=0.25) vs GT-PSO | rank-sum | 2.76e-11 | 8.27e-11 | 1.00 | AS-Cong(lam=0.25) better |
| AS-Cong(lam=0.25) vs NashSA-dynamic | rank-sum | 4.68e-05 | 4.68e-05 | 0.81 | AS-Cong(lam=0.25) better |
| GT-PSO vs NashSA-dynamic | rank-sum | 2.95e-11 | 8.27e-11 | 0.00 | NashSA-dynamic better |

## eil76 (optimum 538)

| Method | Project | Best | Mean | Std | Median | Gap % | Success <=2% | Success <=5% | Time (s) |
|---|---|---|---|---|---|---|---|---|---|
| AS-Cong(lam=0.25) | ACO | 551.00 | 557.50 | 3.65 | 557.00 | 3.62 | 0.0% | 100.0% | 7.9 |
| NashSA-dynamic | SA | 553.00 | 568.10 | 7.35 | 568.00 | 5.59 | 0.0% | 30.0% | 11.3 |
| GT-PSO | PSO | 807.00 | 938.30 | 94.76 | 909.50 | 74.41 | 0.0% | 0.0% | 16.4 |

| Comparison | Test | p | p (Holm) | A12 | Verdict |
|---|---|---|---|---|---|
| AS-Cong(lam=0.25) vs GT-PSO | rank-sum | 2.85e-11 | 8.55e-11 | 1.00 | AS-Cong(lam=0.25) better |
| AS-Cong(lam=0.25) vs NashSA-dynamic | rank-sum | 5.68e-08 | 5.68e-08 | 0.91 | AS-Cong(lam=0.25) better |
| GT-PSO vs NashSA-dynamic | rank-sum | 2.98e-11 | 8.55e-11 | 0.00 | NashSA-dynamic better |

## kroA100 (optimum 21282)

| Method | Project | Best | Mean | Std | Median | Gap % | Success <=2% | Success <=5% | Time (s) |
|---|---|---|---|---|---|---|---|---|---|
| NashSA-dynamic | SA | 21,583.00 | 22,539.53 | 549.14 | 22,459.00 | 5.91 | 6.7% | 33.3% | 20.2 |
| AS-Cong(lam=0.25) | ACO | 22,425.00 | 22,641.03 | 145.25 | 22,612.00 | 6.39 | 0.0% | 0.0% | 12.1 |
| GT-PSO | PSO | 40,995.00 | 52,097.33 | 5,516.37 | 51,639.50 | 144.80 | 0.0% | 0.0% | 25.2 |

| Comparison | Test | p | p (Holm) | A12 | Verdict |
|---|---|---|---|---|---|
| AS-Cong(lam=0.25) vs GT-PSO | rank-sum | 3.01e-11 | 9.04e-11 | 1.00 | AS-Cong(lam=0.25) better |
| AS-Cong(lam=0.25) vs NashSA-dynamic | rank-sum | 1.43e-01 | 1.43e-01 | 0.39 | no significant difference |
| GT-PSO vs NashSA-dynamic | rank-sum | 3.02e-11 | 9.04e-11 | 0.00 | NashSA-dynamic better |

## ackley10 (error f - f*)

| Method | Project | Best | Mean | Std | Median | Success | Time (s) |
|---|---|---|---|---|---|---|---|
| GT-PSO | PSO | 4.441e-16 | 0.17 | 0.45 | 3.997e-15 | 86.7% | 0.25 |

## rastrigin10 (error f - f*)

| Method | Project | Best | Mean | Std | Median | Success | Time (s) |
|---|---|---|---|---|---|---|---|
| GT-PSO | PSO | 0.99 | 6.87 | 3.18 | 6.47 | 3.3% | 0.22 |

## rastrigin30 (error f - f*)

| Method | Project | Best | Mean | Std | Median | Success | Time (s) |
|---|---|---|---|---|---|---|---|
| NashSA-dynamic | SA | 0.02 | 0.06 | 0.18 | 0.03 | 96.7% | 9.39 |
| GT-PSO | PSO | 24.87 | 58.14 | 21.19 | 53.73 | 0.0% | 0.48 |

| Comparison | Test | p | p (Holm) | A12 | Verdict |
|---|---|---|---|---|---|
| GT-PSO vs NashSA-dynamic | rank-sum | 3.02e-11 | 3.02e-11 | 0.00 | NashSA-dynamic better |

## rosenbrock10 (error f - f*)

| Method | Project | Best | Mean | Std | Median | Success | Time (s) |
|---|---|---|---|---|---|---|---|
| GT-PSO | PSO | 0.00 | 1.21 | 1.70 | 0.27 | 100.0% | 0.24 |

## rosenbrock30 (error f - f*)

| Method | Project | Best | Mean | Std | Median | Success | Time (s) |
|---|---|---|---|---|---|---|---|
| NashSA-dynamic | SA | 21.43 | 25.44 | 2.32 | 25.07 | 0.0% | 9.23 |
| GT-PSO | PSO | 0.08 | 26.95 | 24.63 | 18.98 | 3.3% | 0.42 |

| Comparison | Test | p | p (Holm) | A12 | Verdict |
|---|---|---|---|---|---|
| GT-PSO vs NashSA-dynamic | rank-sum | 6.91e-04 | 6.91e-04 | 0.76 | GT-PSO better |

## sphere10 (error f - f*)

| Method | Project | Best | Mean | Std | Median | Success | Time (s) |
|---|---|---|---|---|---|---|---|
| GT-PSO | PSO | 3.548e-129 | 1.441e-122 | 6.658e-122 | 3.042e-125 | 100.0% | 0.22 |

## Average rank (1 = best)

Instances where every method was run at this budget: berlin52, eil76, kroA100

| Method | Average rank |
|---|---|
| AS-Cong(lam=0.25) | 1.33 |
| NashSA-dynamic | 1.67 |
| GT-PSO | 3.00 |
