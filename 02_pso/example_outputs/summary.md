# Results summary

## ackley_D10  (error f - f*)
| Algorithm | Best | Mean | Std | Median | Success rate | Mean FE to target | Mean time (s) |
|---|---|---|---|---|---|---|---|
| GT-PSO | 3.997e-15 | 0.1704 | 0.4488 | 3.997e-15 | 86.7% | 3663.5 | 0.187 |
| PSO-LDIW | 3.997e-15 | 3.997e-15 | 0 | 3.997e-15 | 100% | 28817 | 0.106 |
| PSO-MIX | 3.997e-15 | 3.997e-15 | 0 | 3.997e-15 | 100% | 10971 | 0.104 |
| PSO | 3.997e-15 | 0.1155 | 0.3525 | 3.997e-15 | 90% | 5515.6 | 0.0992 |

Rank-sum (Wilcoxon-Mann-Whitney) test of **GT-PSO** vs. each algorithm, alpha = 0.05, Holm-adjusted; A12 > 0.5 means GT-PSO tends to be better.

| vs | p | p (Holm) | A12 | Verdict |
|---|---|---|---|---|
| PSO-LDIW | 0.0419 | 0.126 | 0.43 | no sig. difference |
| PSO-MIX | 0.0419 | 0.126 | 0.43 | no sig. difference |
| PSO | 0.671 | 0.671 | 0.48 | no sig. difference |

## rastrigin_D10  (error f - f*)
| Algorithm | Best | Mean | Std | Median | Success rate | Mean FE to target | Mean time (s) |
|---|---|---|---|---|---|---|---|
| GT-PSO | 0.995 | 6.865 | 3.182 | 6.467 | 3.33% | 6630 | 0.171 |
| PSO-LDIW | 0 | 2.288 | 1.31 | 1.99 | 30% | 34310 | 0.0999 |
| PSO-MIX | 1.155 | 7.725 | 5.805 | 5.614 | 0% | - | 0.0956 |
| PSO | 0 | 6.534 | 3.541 | 5.97 | 3.33% | 4020 | 0.0918 |

Rank-sum (Wilcoxon-Mann-Whitney) test of **GT-PSO** vs. each algorithm, alpha = 0.05, Holm-adjusted; A12 > 0.5 means GT-PSO tends to be better.

| vs | p | p (Holm) | A12 | Verdict |
|---|---|---|---|---|
| PSO-LDIW | 3.88e-08 | 1.16e-07 | 0.09 | GT-PSO worse |
| PSO-MIX | 0.953 | 1 | 0.51 | no sig. difference |
| PSO | 0.589 | 1 | 0.46 | no sig. difference |

## rosenbrock_D10  (error f - f*)
| Algorithm | Best | Mean | Std | Median | Success rate | Mean FE to target | Mean time (s) |
|---|---|---|---|---|---|---|---|
| GT-PSO | 0.003461 | 1.214 | 1.701 | 0.2678 | 73.3% | 23356 | 0.183 |
| PSO-LDIW | 0.1807 | 9.12 | 17.14 | 3.88 | 10% | 33250 | 0.101 |
| PSO-MIX | 0.02352 | 4.449 | 2.675 | 4.085 | 6.67% | 24210 | 0.107 |
| PSO | 0.004629 | 2.013 | 2.821 | 0.2194 | 63.3% | 25089 | 0.0892 |

Rank-sum (Wilcoxon-Mann-Whitney) test of **GT-PSO** vs. each algorithm, alpha = 0.05, Holm-adjusted; A12 > 0.5 means GT-PSO tends to be better.

| vs | p | p (Holm) | A12 | Verdict |
|---|---|---|---|---|
| PSO-LDIW | 4.12e-06 | 8.24e-06 | 0.85 | GT-PSO better |
| PSO-MIX | 2.49e-06 | 7.47e-06 | 0.85 | GT-PSO better |
| PSO | 0.888 | 0.888 | 0.51 | no sig. difference |

## sphere_D10  (error f - f*)
| Algorithm | Best | Mean | Std | Median | Success rate | Mean FE to target | Mean time (s) |
|---|---|---|---|---|---|---|---|
| GT-PSO | 3.548e-129 | 1.441e-122 | 6.658e-122 | 3.042e-125 | 100% | 4034 | 0.181 |
| PSO-LDIW | 5.064e-44 | 5.52e-40 | 1.29e-39 | 2.462e-41 | 100% | 29429 | 0.0876 |
| PSO-MIX | 1.708e-38 | 4.413e-35 | 1.003e-34 | 1.015e-35 | 100% | 11635 | 0.0831 |
| PSO | 5.991e-82 | 1.095e-76 | 3.231e-76 | 6.613e-79 | 100% | 5767 | 0.0834 |

Rank-sum (Wilcoxon-Mann-Whitney) test of **GT-PSO** vs. each algorithm, alpha = 0.05, Holm-adjusted; A12 > 0.5 means GT-PSO tends to be better.

| vs | p | p (Holm) | A12 | Verdict |
|---|---|---|---|---|
| PSO-LDIW | 3.02e-11 | 9.06e-11 | 1.00 | GT-PSO better |
| PSO-MIX | 3.02e-11 | 9.06e-11 | 1.00 | GT-PSO better |
| PSO | 3.02e-11 | 9.06e-11 | 1.00 | GT-PSO better |

## Win / tie / loss of GT-PSO over all instances

| vs | GT-PSO better | no sig. diff. | GT-PSO worse |
|---|---|---|---|
| PSO-LDIW | 2 | 1 | 1 |
| PSO-MIX | 2 | 2 | 0 |
| PSO | 1 | 3 | 0 |
