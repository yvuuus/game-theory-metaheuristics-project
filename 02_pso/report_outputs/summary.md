# Results summary

## ackley_D10  (error f - f*)
| Algorithm | Best | Mean | Std | Median | Success rate | Mean FE to target | Mean time (s) |
|---|---|---|---|---|---|---|---|
| GT-PSO | 4.441e-16 | 0.1704 | 0.4488 | 3.997e-15 | 86.7% | 3663.5 | 0.246 |
| PSO-LDIW | 3.997e-15 | 3.997e-15 | 0 | 3.997e-15 | 100% | 28817 | 0.135 |
| PSO-MIX | 3.997e-15 | 3.997e-15 | 0 | 3.997e-15 | 100% | 10971 | 0.144 |
| PSO | 3.997e-15 | 0.1155 | 0.3525 | 3.997e-15 | 90% | 5515.6 | 0.132 |

Rank-sum (Wilcoxon-Mann-Whitney) test of **GT-PSO** vs. each algorithm, alpha = 0.05, Holm-adjusted; A12 > 0.5 means GT-PSO tends to be better.

| vs | p | p (Holm) | A12 | Verdict |
|---|---|---|---|---|
| PSO-LDIW | 0.7 | 1 | 0.48 | no sig. difference |
| PSO-MIX | 0.7 | 1 | 0.48 | no sig. difference |
| PSO | 0.592 | 1 | 0.53 | no sig. difference |

## berlin52  (tour length)
| Algorithm | Best | Mean | Std | Median | Success rate | Mean FE to target | Mean time (s) | Mean gap (%) |
|---|---|---|---|---|---|---|---|---|
| GT-PSO | 9840 | 1.102e+04 | 752.7 | 1.111e+04 | 0% | - | 9.19 | 46.1 |
| PSO-LDIW | 9425 | 1.112e+04 | 961.1 | 1.114e+04 | 10% | 4590 | 8.88 | 47.4 |
| PSO-MIX | 8886 | 9756 | 475.7 | 9766 | 53.3% | 9665.6 | 9.53 | 29.4 |
| PSO | 8430 | 9935 | 605.7 | 9990 | 43.3% | 9620.8 | 11.9 | 31.7 |

Rank-sum (Wilcoxon-Mann-Whitney) test of **GT-PSO** vs. each algorithm, alpha = 0.05, Holm-adjusted; A12 > 0.5 means GT-PSO tends to be better.

| vs | p | p (Holm) | A12 | Verdict |
|---|---|---|---|---|
| PSO-LDIW | 0.663 | 0.663 | 0.53 | no sig. difference |
| PSO-MIX | 3.35e-08 | 1.01e-07 | 0.08 | GT-PSO worse |
| PSO | 1.29e-06 | 2.57e-06 | 0.14 | GT-PSO worse |

## eil76  (tour length)
| Algorithm | Best | Mean | Std | Median | Success rate | Mean FE to target | Mean time (s) | Mean gap (%) |
|---|---|---|---|---|---|---|---|---|
| GT-PSO | 807 | 938.3 | 94.76 | 909.5 | 0% | - | 16.4 | 74.4 |
| PSO-LDIW | 695 | 901.3 | 85.96 | 885.5 | 3.33% | 10680 | 16.1 | 67.5 |
| PSO-MIX | 700 | 782.6 | 55.78 | 774 | 0% | - | 18.4 | 45.5 |
| PSO | 714 | 837.5 | 80.18 | 840.5 | 0% | - | 18 | 55.7 |

Rank-sum (Wilcoxon-Mann-Whitney) test of **GT-PSO** vs. each algorithm, alpha = 0.05, Holm-adjusted; A12 > 0.5 means GT-PSO tends to be better.

| vs | p | p (Holm) | A12 | Verdict |
|---|---|---|---|---|
| PSO-LDIW | 0.193 | 0.193 | 0.40 | no sig. difference |
| PSO-MIX | 1.62e-09 | 4.85e-09 | 0.05 | GT-PSO worse |
| PSO | 0.000178 | 0.000356 | 0.22 | GT-PSO worse |

## kroA100  (tour length)
| Algorithm | Best | Mean | Std | Median | Success rate | Mean FE to target | Mean time (s) | Mean gap (%) |
|---|---|---|---|---|---|---|---|---|
| GT-PSO | 4.1e+04 | 5.21e+04 | 5516 | 5.164e+04 | 0% | - | 25.2 | 145 |
| PSO-LDIW | 3.75e+04 | 4.86e+04 | 6657 | 4.801e+04 | 0% | - | 25.2 | 128 |
| PSO-MIX | 3.08e+04 | 3.889e+04 | 4736 | 3.812e+04 | 0% | - | 31.7 | 82.8 |
| PSO | 3.836e+04 | 4.602e+04 | 5143 | 4.55e+04 | 0% | - | 27.7 | 116 |

Rank-sum (Wilcoxon-Mann-Whitney) test of **GT-PSO** vs. each algorithm, alpha = 0.05, Holm-adjusted; A12 > 0.5 means GT-PSO tends to be better.

| vs | p | p (Holm) | A12 | Verdict |
|---|---|---|---|---|
| PSO-LDIW | 0.0261 | 0.0261 | 0.33 | GT-PSO worse |
| PSO-MIX | 1.07e-09 | 3.21e-09 | 0.04 | GT-PSO worse |
| PSO | 0.000201 | 0.000401 | 0.22 | GT-PSO worse |

## rastrigin_D10  (error f - f*)
| Algorithm | Best | Mean | Std | Median | Success rate | Mean FE to target | Mean time (s) |
|---|---|---|---|---|---|---|---|
| GT-PSO | 0.995 | 6.865 | 3.182 | 6.467 | 3.33% | 6630 | 0.216 |
| PSO-LDIW | 0 | 2.288 | 1.31 | 1.99 | 30% | 34310 | 0.117 |
| PSO-MIX | 1.155 | 7.725 | 5.805 | 5.614 | 0% | - | 0.123 |
| PSO | 0 | 6.534 | 3.541 | 5.97 | 3.33% | 4020 | 0.118 |

Rank-sum (Wilcoxon-Mann-Whitney) test of **GT-PSO** vs. each algorithm, alpha = 0.05, Holm-adjusted; A12 > 0.5 means GT-PSO tends to be better.

| vs | p | p (Holm) | A12 | Verdict |
|---|---|---|---|---|
| PSO-LDIW | 3.88e-08 | 1.16e-07 | 0.09 | GT-PSO worse |
| PSO-MIX | 0.953 | 1 | 0.51 | no sig. difference |
| PSO | 0.589 | 1 | 0.46 | no sig. difference |

## rosenbrock_D10  (error f - f*)
| Algorithm | Best | Mean | Std | Median | Success rate | Mean FE to target | Mean time (s) |
|---|---|---|---|---|---|---|---|
| GT-PSO | 0.003461 | 1.214 | 1.701 | 0.2678 | 73.3% | 23356 | 0.237 |
| PSO-LDIW | 0.1807 | 9.12 | 17.14 | 3.88 | 10% | 33250 | 0.116 |
| PSO-MIX | 0.02352 | 4.449 | 2.675 | 4.085 | 6.67% | 24210 | 0.126 |
| PSO | 0.004629 | 2.013 | 2.821 | 0.2194 | 63.3% | 25089 | 0.128 |

Rank-sum (Wilcoxon-Mann-Whitney) test of **GT-PSO** vs. each algorithm, alpha = 0.05, Holm-adjusted; A12 > 0.5 means GT-PSO tends to be better.

| vs | p | p (Holm) | A12 | Verdict |
|---|---|---|---|---|
| PSO-LDIW | 4.12e-06 | 8.24e-06 | 0.85 | GT-PSO better |
| PSO-MIX | 2.49e-06 | 7.47e-06 | 0.85 | GT-PSO better |
| PSO | 0.888 | 0.888 | 0.51 | no sig. difference |

## sphere_D10  (error f - f*)
| Algorithm | Best | Mean | Std | Median | Success rate | Mean FE to target | Mean time (s) |
|---|---|---|---|---|---|---|---|
| GT-PSO | 3.548e-129 | 1.441e-122 | 6.658e-122 | 3.042e-125 | 100% | 4034 | 0.224 |
| PSO-LDIW | 5.064e-44 | 5.52e-40 | 1.29e-39 | 2.462e-41 | 100% | 29429 | 0.104 |
| PSO-MIX | 1.708e-38 | 4.413e-35 | 1.003e-34 | 1.015e-35 | 100% | 11635 | 0.111 |
| PSO | 5.991e-82 | 1.095e-76 | 3.231e-76 | 6.613e-79 | 100% | 5767 | 0.143 |

Rank-sum (Wilcoxon-Mann-Whitney) test of **GT-PSO** vs. each algorithm, alpha = 0.05, Holm-adjusted; A12 > 0.5 means GT-PSO tends to be better.

| vs | p | p (Holm) | A12 | Verdict |
|---|---|---|---|---|
| PSO-LDIW | 3.02e-11 | 9.06e-11 | 1.00 | GT-PSO better |
| PSO-MIX | 3.02e-11 | 9.06e-11 | 1.00 | GT-PSO better |
| PSO | 3.02e-11 | 9.06e-11 | 1.00 | GT-PSO better |

## Win / tie / loss of GT-PSO over all instances

| vs | GT-PSO better | no sig. diff. | GT-PSO worse |
|---|---|---|---|
| PSO-LDIW | 2 | 3 | 2 |
| PSO-MIX | 2 | 2 | 3 |
| PSO | 1 | 3 | 3 |
