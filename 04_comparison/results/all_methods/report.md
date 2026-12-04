# Fair comparison at 50,000 evaluations

Rank-sum test (Wilcoxon-Mann-Whitney) between projects, signed-rank test (paired by run) within a project; Holm-corrected per instance, alpha = 0.05. A12 > 0.5 means the first method tends to be better (lower values).


## berlin52 (optimum 7542)

| Method | Project | Best | Mean | Std | Median | Gap % | Success <=2% | Success <=5% | Time (s) |
|---|---|---|---|---|---|---|---|---|---|
| AS-Cong(lam=0.25) | ACO | 7,542.00 | 7,577.77 | 49.19 | 7,548.00 | 0.47 | 100.0% | 100.0% | 4.6 |
| AS | ACO | 7,542.00 | 7,577.87 | 49.03 | 7,547.00 | 0.48 | 100.0% | 100.0% | 3.5 |
| AS-Cong(lam=1) | ACO | 7,547.00 | 7,606.23 | 55.08 | 7,583.50 | 0.85 | 93.3% | 100.0% | 4.6 |
| SA | SA | 7,542.00 | 7,772.17 | 193.56 | 7,766.50 | 3.05 | 33.3% | 80.0% | 16.4 |
| SA-indep(K=4) | SA | 7,542.00 | 7,799.77 | 180.64 | 7,790.00 | 3.42 | 26.7% | 80.0% | 15.5 |
| NashSA-dynamic | SA | 7,542.00 | 7,864.47 | 243.13 | 7,832.50 | 4.28 | 26.7% | 63.3% | 16.6 |
| NashSA-dynamic-adaptT | SA | 7,542.00 | 7,884.23 | 216.93 | 7,900.00 | 4.54 | 23.3% | 56.7% | 16.7 |
| PT(K=4) | SA | 7,654.00 | 7,942.43 | 155.51 | 7,992.50 | 5.31 | 6.7% | 40.0% | 16.0 |
| PSO-MIX | PSO | 8,886.00 | 9,756.23 | 475.68 | 9,766.00 | 29.36 | 0.0% | 0.0% | 9.5 |
| PSO | PSO | 8,430.00 | 9,935.13 | 605.70 | 9,990.00 | 31.73 | 0.0% | 0.0% | 11.9 |
| GT-PSO | PSO | 9,840.00 | 11,020.73 | 752.71 | 11,112.50 | 46.12 | 0.0% | 0.0% | 9.2 |
| PSO-LDIW | PSO | 9,425.00 | 11,117.70 | 961.12 | 11,143.50 | 47.41 | 0.0% | 0.0% | 8.9 |
| NashSA-fixed | SA | 12,478.00 | 13,819.07 | 671.38 | 13,832.00 | 83.23 | 0.0% | 0.0% | 17.0 |

| Comparison | Test | p | p (Holm) | A12 | Verdict |
|---|---|---|---|---|---|
| AS vs AS-Cong(lam=1) | signed-rank | 3.41e-02 | 4.09e-01 | 0.73 | no significant difference |
| AS vs AS-Cong(lam=0.25) | signed-rank | 5.80e-01 | 1.00e+00 | 0.58 | no significant difference |
| AS vs GT-PSO | rank-sum | 2.80e-11 | 2.15e-09 | 1.00 | AS better |
| AS vs PSO-LDIW | rank-sum | 2.80e-11 | 2.15e-09 | 1.00 | AS better |
| AS vs PSO-MIX | rank-sum | 2.80e-11 | 2.15e-09 | 1.00 | AS better |
| AS vs PSO | rank-sum | 2.80e-11 | 2.15e-09 | 1.00 | AS better |
| AS vs SA | rank-sum | 4.63e-05 | 9.72e-04 | 0.81 | AS better |
| AS vs SA-indep(K=4) | rank-sum | 4.69e-06 | 1.17e-04 | 0.84 | AS better |
| AS vs PT(K=4) | rank-sum | 5.63e-11 | 2.20e-09 | 0.99 | AS better |
| AS vs NashSA-fixed | rank-sum | 2.80e-11 | 2.15e-09 | 1.00 | AS better |
| AS vs NashSA-dynamic | rank-sum | 2.39e-05 | 5.50e-04 | 0.82 | AS better |
| AS vs NashSA-dynamic-adaptT | rank-sum | 1.07e-07 | 3.32e-06 | 0.90 | AS better |
| AS-Cong(lam=1) vs AS-Cong(lam=0.25) | signed-rank | 9.03e-02 | 8.46e-01 | 0.30 | no significant difference |
| AS-Cong(lam=1) vs GT-PSO | rank-sum | 2.94e-11 | 2.15e-09 | 1.00 | AS-Cong(lam=1) better |
| AS-Cong(lam=1) vs PSO-LDIW | rank-sum | 2.94e-11 | 2.15e-09 | 1.00 | AS-Cong(lam=1) better |
| AS-Cong(lam=1) vs PSO-MIX | rank-sum | 2.94e-11 | 2.15e-09 | 1.00 | AS-Cong(lam=1) better |
| AS-Cong(lam=1) vs PSO | rank-sum | 2.94e-11 | 2.15e-09 | 1.00 | AS-Cong(lam=1) better |
| AS-Cong(lam=1) vs SA | rank-sum | 5.50e-04 | 8.80e-03 | 0.76 | AS-Cong(lam=1) better |
| AS-Cong(lam=1) vs SA-indep(K=4) | rank-sum | 2.91e-05 | 6.40e-04 | 0.81 | AS-Cong(lam=1) better |
| AS-Cong(lam=1) vs PT(K=4) | rank-sum | 1.18e-10 | 4.35e-09 | 0.98 | AS-Cong(lam=1) better |
| AS-Cong(lam=1) vs NashSA-fixed | rank-sum | 2.94e-11 | 2.15e-09 | 1.00 | AS-Cong(lam=1) better |
| AS-Cong(lam=1) vs NashSA-dynamic | rank-sum | 1.12e-04 | 1.91e-03 | 0.79 | AS-Cong(lam=1) better |
| AS-Cong(lam=1) vs NashSA-dynamic-adaptT | rank-sum | 8.69e-07 | 2.43e-05 | 0.87 | AS-Cong(lam=1) better |
| AS-Cong(lam=0.25) vs GT-PSO | rank-sum | 2.76e-11 | 2.15e-09 | 1.00 | AS-Cong(lam=0.25) better |
| AS-Cong(lam=0.25) vs PSO-LDIW | rank-sum | 2.76e-11 | 2.15e-09 | 1.00 | AS-Cong(lam=0.25) better |
| AS-Cong(lam=0.25) vs PSO-MIX | rank-sum | 2.76e-11 | 2.15e-09 | 1.00 | AS-Cong(lam=0.25) better |
| AS-Cong(lam=0.25) vs PSO | rank-sum | 2.76e-11 | 2.15e-09 | 1.00 | AS-Cong(lam=0.25) better |
| AS-Cong(lam=0.25) vs SA | rank-sum | 6.87e-05 | 1.31e-03 | 0.80 | AS-Cong(lam=0.25) better |
| AS-Cong(lam=0.25) vs SA-indep(K=4) | rank-sum | 9.96e-06 | 2.39e-04 | 0.83 | AS-Cong(lam=0.25) better |
| AS-Cong(lam=0.25) vs PT(K=4) | rank-sum | 5.55e-11 | 2.20e-09 | 0.99 | AS-Cong(lam=0.25) better |
| AS-Cong(lam=0.25) vs NashSA-fixed | rank-sum | 2.76e-11 | 2.15e-09 | 1.00 | AS-Cong(lam=0.25) better |
| AS-Cong(lam=0.25) vs NashSA-dynamic | rank-sum | 4.68e-05 | 9.72e-04 | 0.81 | AS-Cong(lam=0.25) better |
| AS-Cong(lam=0.25) vs NashSA-dynamic-adaptT | rank-sum | 1.62e-07 | 4.86e-06 | 0.89 | AS-Cong(lam=0.25) better |
| GT-PSO vs PSO-LDIW | signed-rank | 7.92e-01 | 1.00e+00 | 0.53 | no significant difference |
| GT-PSO vs PSO-MIX | signed-rank | 6.15e-08 | 1.97e-06 | 0.08 | PSO-MIX better |
| GT-PSO vs PSO | signed-rank | 2.76e-06 | 7.18e-05 | 0.14 | PSO better |
| GT-PSO vs SA | rank-sum | 2.98e-11 | 2.15e-09 | 0.00 | SA better |
| GT-PSO vs SA-indep(K=4) | rank-sum | 2.98e-11 | 2.15e-09 | 0.00 | SA-indep(K=4) better |
| GT-PSO vs PT(K=4) | rank-sum | 3.02e-11 | 2.15e-09 | 0.00 | PT(K=4) better |
| GT-PSO vs NashSA-fixed | rank-sum | 3.02e-11 | 2.15e-09 | 1.00 | GT-PSO better |
| GT-PSO vs NashSA-dynamic | rank-sum | 2.95e-11 | 2.15e-09 | 0.00 | NashSA-dynamic better |
| GT-PSO vs NashSA-dynamic-adaptT | rank-sum | 3.01e-11 | 2.15e-09 | 0.00 | NashSA-dynamic-adaptT better |
| PSO-LDIW vs PSO-MIX | signed-rank | 2.05e-07 | 5.94e-06 | 0.10 | PSO-MIX better |
| PSO-LDIW vs PSO | signed-rank | 8.18e-05 | 1.47e-03 | 0.16 | PSO better |
| PSO-LDIW vs SA | rank-sum | 2.98e-11 | 2.15e-09 | 0.00 | SA better |
| PSO-LDIW vs SA-indep(K=4) | rank-sum | 2.98e-11 | 2.15e-09 | 0.00 | SA-indep(K=4) better |
| PSO-LDIW vs PT(K=4) | rank-sum | 3.02e-11 | 2.15e-09 | 0.00 | PT(K=4) better |
| PSO-LDIW vs NashSA-fixed | rank-sum | 5.49e-11 | 2.20e-09 | 0.99 | PSO-LDIW better |
| PSO-LDIW vs NashSA-dynamic | rank-sum | 2.95e-11 | 2.15e-09 | 0.00 | NashSA-dynamic better |
| PSO-LDIW vs NashSA-dynamic-adaptT | rank-sum | 3.01e-11 | 2.15e-09 | 0.00 | NashSA-dynamic-adaptT better |
| PSO-MIX vs PSO | signed-rank | 1.19e-01 | 9.53e-01 | 0.61 | no significant difference |
| PSO-MIX vs SA | rank-sum | 2.98e-11 | 2.15e-09 | 0.00 | SA better |
| PSO-MIX vs SA-indep(K=4) | rank-sum | 2.98e-11 | 2.15e-09 | 0.00 | SA-indep(K=4) better |
| PSO-MIX vs PT(K=4) | rank-sum | 3.02e-11 | 2.15e-09 | 0.00 | PT(K=4) better |
| PSO-MIX vs NashSA-fixed | rank-sum | 3.02e-11 | 2.15e-09 | 1.00 | PSO-MIX better |
| PSO-MIX vs NashSA-dynamic | rank-sum | 2.95e-11 | 2.15e-09 | 0.00 | NashSA-dynamic better |
| PSO-MIX vs NashSA-dynamic-adaptT | rank-sum | 3.01e-11 | 2.15e-09 | 0.00 | NashSA-dynamic-adaptT better |
| PSO vs SA | rank-sum | 2.98e-11 | 2.15e-09 | 0.00 | SA better |
| PSO vs SA-indep(K=4) | rank-sum | 2.98e-11 | 2.15e-09 | 0.00 | SA-indep(K=4) better |
| PSO vs PT(K=4) | rank-sum | 3.02e-11 | 2.15e-09 | 0.00 | PT(K=4) better |
| PSO vs NashSA-fixed | rank-sum | 3.02e-11 | 2.15e-09 | 1.00 | PSO better |
| PSO vs NashSA-dynamic | rank-sum | 2.95e-11 | 2.15e-09 | 0.00 | NashSA-dynamic better |
| PSO vs NashSA-dynamic-adaptT | rank-sum | 3.01e-11 | 2.15e-09 | 0.00 | NashSA-dynamic-adaptT better |
| SA vs SA-indep(K=4) | signed-rank | 5.10e-01 | 1.00e+00 | 0.55 | no significant difference |
| SA vs PT(K=4) | signed-rank | 1.29e-03 | 1.93e-02 | 0.77 | SA better |
| SA vs NashSA-fixed | signed-rank | 1.86e-09 | 6.71e-08 | 1.00 | SA better |
| SA vs NashSA-dynamic | signed-rank | 1.50e-01 | 1.00e+00 | 0.61 | no significant difference |
| SA vs NashSA-dynamic-adaptT | signed-rank | 2.01e-02 | 2.61e-01 | 0.66 | no significant difference |
| SA-indep(K=4) vs PT(K=4) | signed-rank | 3.22e-03 | 4.51e-02 | 0.73 | SA-indep(K=4) better |
| SA-indep(K=4) vs NashSA-fixed | signed-rank | 1.86e-09 | 6.71e-08 | 1.00 | SA-indep(K=4) better |
| SA-indep(K=4) vs NashSA-dynamic | signed-rank | 2.46e-01 | 1.00e+00 | 0.57 | no significant difference |
| SA-indep(K=4) vs NashSA-dynamic-adaptT | signed-rank | 8.41e-02 | 8.46e-01 | 0.62 | no significant difference |
| PT(K=4) vs NashSA-fixed | signed-rank | 1.73e-06 | 4.68e-05 | 1.00 | PT(K=4) better |
| PT(K=4) vs NashSA-dynamic | signed-rank | 7.69e-02 | 8.46e-01 | 0.39 | no significant difference |
| PT(K=4) vs NashSA-dynamic-adaptT | signed-rank | 1.98e-01 | 1.00e+00 | 0.41 | no significant difference |
| NashSA-fixed vs NashSA-dynamic | signed-rank | 1.86e-09 | 6.71e-08 | 0.00 | NashSA-dynamic better |
| NashSA-fixed vs NashSA-dynamic-adaptT | signed-rank | 1.86e-09 | 6.71e-08 | 0.00 | NashSA-dynamic-adaptT better |
| NashSA-dynamic vs NashSA-dynamic-adaptT | signed-rank | 7.15e-01 | 1.00e+00 | 0.53 | no significant difference |

## eil76 (optimum 538)

| Method | Project | Best | Mean | Std | Median | Gap % | Success <=2% | Success <=5% | Time (s) |
|---|---|---|---|---|---|---|---|---|---|
| AS | ACO | 547.00 | 554.83 | 3.93 | 555.50 | 3.13 | 6.7% | 100.0% | 3.9 |
| AS-Cong(lam=0.25) | ACO | 551.00 | 557.50 | 3.65 | 557.00 | 3.62 | 0.0% | 100.0% | 7.9 |
| AS-Cong(lam=1) | ACO | 551.00 | 562.93 | 4.93 | 563.50 | 4.63 | 0.0% | 56.7% | 7.9 |
| SA | SA | 554.00 | 564.47 | 5.30 | 565.00 | 4.92 | 0.0% | 43.3% | 15.6 |
| SA-indep(K=4) | SA | 552.00 | 566.87 | 6.44 | 567.00 | 5.37 | 0.0% | 40.0% | 18.7 |
| PT(K=4) | SA | 551.00 | 568.10 | 6.92 | 569.00 | 5.59 | 0.0% | 26.7% | 17.7 |
| NashSA-dynamic | SA | 553.00 | 568.10 | 7.35 | 568.00 | 5.59 | 0.0% | 30.0% | 11.3 |
| NashSA-dynamic-adaptT | SA | 552.00 | 568.40 | 10.26 | 568.00 | 5.65 | 0.0% | 30.0% | 13.5 |
| PSO-MIX | PSO | 700.00 | 782.60 | 55.78 | 774.00 | 45.46 | 0.0% | 0.0% | 18.4 |
| PSO | PSO | 714.00 | 838.13 | 80.41 | 840.50 | 55.79 | 0.0% | 0.0% | 18.0 |
| PSO-LDIW | PSO | 695.00 | 901.33 | 85.96 | 885.50 | 67.53 | 0.0% | 0.0% | 16.1 |
| GT-PSO | PSO | 807.00 | 938.30 | 94.76 | 909.50 | 74.41 | 0.0% | 0.0% | 16.4 |
| NashSA-fixed | SA | 898.00 | 962.80 | 27.56 | 961.00 | 78.96 | 0.0% | 0.0% | 15.4 |

| Comparison | Test | p | p (Holm) | A12 | Verdict |
|---|---|---|---|---|---|
| AS vs AS-Cong(lam=1) | signed-rank | 1.30e-05 | 3.12e-04 | 0.90 | AS better |
| AS vs AS-Cong(lam=0.25) | signed-rank | 1.52e-02 | 2.19e-01 | 0.65 | no significant difference |
| AS vs GT-PSO | rank-sum | 2.91e-11 | 2.21e-09 | 1.00 | AS better |
| AS vs PSO-LDIW | rank-sum | 2.91e-11 | 2.21e-09 | 1.00 | AS better |
| AS vs PSO-MIX | rank-sum | 2.91e-11 | 2.21e-09 | 1.00 | AS better |
| AS vs PSO | rank-sum | 2.91e-11 | 2.21e-09 | 1.00 | AS better |
| AS vs SA | rank-sum | 1.77e-08 | 6.73e-07 | 0.92 | AS better |
| AS vs SA-indep(K=4) | rank-sum | 1.19e-09 | 4.90e-08 | 0.96 | AS better |
| AS vs PT(K=4) | rank-sum | 1.10e-08 | 4.30e-07 | 0.93 | AS better |
| AS vs NashSA-fixed | rank-sum | 2.90e-11 | 2.21e-09 | 1.00 | AS better |
| AS vs NashSA-dynamic | rank-sum | 8.81e-10 | 3.70e-08 | 0.96 | AS better |
| AS vs NashSA-dynamic-adaptT | rank-sum | 1.51e-07 | 5.13e-06 | 0.89 | AS better |
| AS-Cong(lam=1) vs AS-Cong(lam=0.25) | signed-rank | 4.07e-05 | 9.36e-04 | 0.18 | AS-Cong(lam=0.25) better |
| AS-Cong(lam=1) vs GT-PSO | rank-sum | 2.95e-11 | 2.21e-09 | 1.00 | AS-Cong(lam=1) better |
| AS-Cong(lam=1) vs PSO-LDIW | rank-sum | 2.95e-11 | 2.21e-09 | 1.00 | AS-Cong(lam=1) better |
| AS-Cong(lam=1) vs PSO-MIX | rank-sum | 2.95e-11 | 2.21e-09 | 1.00 | AS-Cong(lam=1) better |
| AS-Cong(lam=1) vs PSO | rank-sum | 2.95e-11 | 2.21e-09 | 1.00 | AS-Cong(lam=1) better |
| AS-Cong(lam=1) vs SA | rank-sum | 3.74e-01 | 1.00e+00 | 0.57 | no significant difference |
| AS-Cong(lam=1) vs SA-indep(K=4) | rank-sum | 1.24e-02 | 2.10e-01 | 0.69 | no significant difference |
| AS-Cong(lam=1) vs PT(K=4) | rank-sum | 3.76e-04 | 7.89e-03 | 0.77 | AS-Cong(lam=1) better |
| AS-Cong(lam=1) vs NashSA-fixed | rank-sum | 2.94e-11 | 2.21e-09 | 1.00 | AS-Cong(lam=1) better |
| AS-Cong(lam=1) vs NashSA-dynamic | rank-sum | 4.31e-03 | 8.20e-02 | 0.71 | no significant difference |
| AS-Cong(lam=1) vs NashSA-dynamic-adaptT | rank-sum | 1.13e-02 | 2.03e-01 | 0.69 | no significant difference |
| AS-Cong(lam=0.25) vs GT-PSO | rank-sum | 2.85e-11 | 2.21e-09 | 1.00 | AS-Cong(lam=0.25) better |
| AS-Cong(lam=0.25) vs PSO-LDIW | rank-sum | 2.85e-11 | 2.21e-09 | 1.00 | AS-Cong(lam=0.25) better |
| AS-Cong(lam=0.25) vs PSO-MIX | rank-sum | 2.84e-11 | 2.21e-09 | 1.00 | AS-Cong(lam=0.25) better |
| AS-Cong(lam=0.25) vs PSO | rank-sum | 2.85e-11 | 2.21e-09 | 1.00 | AS-Cong(lam=0.25) better |
| AS-Cong(lam=0.25) vs SA | rank-sum | 7.98e-07 | 2.55e-05 | 0.87 | AS-Cong(lam=0.25) better |
| AS-Cong(lam=0.25) vs SA-indep(K=4) | rank-sum | 8.65e-08 | 3.03e-06 | 0.90 | AS-Cong(lam=0.25) better |
| AS-Cong(lam=0.25) vs PT(K=4) | rank-sum | 1.56e-07 | 5.15e-06 | 0.89 | AS-Cong(lam=0.25) better |
| AS-Cong(lam=0.25) vs NashSA-fixed | rank-sum | 2.84e-11 | 2.21e-09 | 1.00 | AS-Cong(lam=0.25) better |
| AS-Cong(lam=0.25) vs NashSA-dynamic | rank-sum | 5.68e-08 | 2.05e-06 | 0.91 | AS-Cong(lam=0.25) better |
| AS-Cong(lam=0.25) vs NashSA-dynamic-adaptT | rank-sum | 6.87e-06 | 1.72e-04 | 0.84 | AS-Cong(lam=0.25) better |
| GT-PSO vs PSO-LDIW | signed-rank | 2.06e-01 | 1.00e+00 | 0.40 | no significant difference |
| GT-PSO vs PSO-MIX | signed-rank | 9.31e-09 | 3.73e-07 | 0.05 | PSO-MIX better |
| GT-PSO vs PSO | signed-rank | 1.91e-04 | 4.21e-03 | 0.22 | PSO better |
| GT-PSO vs SA | rank-sum | 2.93e-11 | 2.21e-09 | 0.00 | SA better |
| GT-PSO vs SA-indep(K=4) | rank-sum | 2.92e-11 | 2.21e-09 | 0.00 | SA-indep(K=4) better |
| GT-PSO vs PT(K=4) | rank-sum | 2.98e-11 | 2.21e-09 | 0.00 | PT(K=4) better |
| GT-PSO vs NashSA-fixed | rank-sum | 1.38e-02 | 2.19e-01 | 0.69 | no significant difference |
| GT-PSO vs NashSA-dynamic | rank-sum | 2.98e-11 | 2.21e-09 | 0.00 | NashSA-dynamic better |
| GT-PSO vs NashSA-dynamic-adaptT | rank-sum | 2.97e-11 | 2.21e-09 | 0.00 | NashSA-dynamic-adaptT better |
| PSO-LDIW vs PSO-MIX | signed-rank | 6.34e-06 | 1.65e-04 | 0.13 | PSO-MIX better |
| PSO-LDIW vs PSO | signed-rank | 1.45e-02 | 2.19e-01 | 0.30 | no significant difference |
| PSO-LDIW vs SA | rank-sum | 2.92e-11 | 2.21e-09 | 0.00 | SA better |
| PSO-LDIW vs SA-indep(K=4) | rank-sum | 2.92e-11 | 2.21e-09 | 0.00 | SA-indep(K=4) better |
| PSO-LDIW vs PT(K=4) | rank-sum | 2.98e-11 | 2.21e-09 | 0.00 | PT(K=4) better |
| PSO-LDIW vs NashSA-fixed | rank-sum | 2.89e-03 | 5.77e-02 | 0.72 | no significant difference |
| PSO-LDIW vs NashSA-dynamic | rank-sum | 2.98e-11 | 2.21e-09 | 0.00 | NashSA-dynamic better |
| PSO-LDIW vs NashSA-dynamic-adaptT | rank-sum | 2.97e-11 | 2.21e-09 | 0.00 | NashSA-dynamic-adaptT better |
| PSO-MIX vs PSO | signed-rank | 1.37e-02 | 2.19e-01 | 0.71 | no significant difference |
| PSO-MIX vs SA | rank-sum | 2.92e-11 | 2.21e-09 | 0.00 | SA better |
| PSO-MIX vs SA-indep(K=4) | rank-sum | 2.92e-11 | 2.21e-09 | 0.00 | SA-indep(K=4) better |
| PSO-MIX vs PT(K=4) | rank-sum | 2.97e-11 | 2.21e-09 | 0.00 | PT(K=4) better |
| PSO-MIX vs NashSA-fixed | rank-sum | 3.00e-11 | 2.21e-09 | 1.00 | PSO-MIX better |
| PSO-MIX vs NashSA-dynamic | rank-sum | 2.97e-11 | 2.21e-09 | 0.00 | NashSA-dynamic better |
| PSO-MIX vs NashSA-dynamic-adaptT | rank-sum | 2.97e-11 | 2.21e-09 | 0.00 | NashSA-dynamic-adaptT better |
| PSO vs SA | rank-sum | 2.93e-11 | 2.21e-09 | 0.00 | SA better |
| PSO vs SA-indep(K=4) | rank-sum | 2.92e-11 | 2.21e-09 | 0.00 | SA-indep(K=4) better |
| PSO vs PT(K=4) | rank-sum | 2.98e-11 | 2.21e-09 | 0.00 | PT(K=4) better |
| PSO vs NashSA-fixed | rank-sum | 3.07e-08 | 1.13e-06 | 0.92 | PSO better |
| PSO vs NashSA-dynamic | rank-sum | 2.98e-11 | 2.21e-09 | 0.00 | NashSA-dynamic better |
| PSO vs NashSA-dynamic-adaptT | rank-sum | 2.97e-11 | 2.21e-09 | 0.00 | NashSA-dynamic-adaptT better |
| SA vs SA-indep(K=4) | signed-rank | 5.82e-02 | 6.41e-01 | 0.60 | no significant difference |
| SA vs PT(K=4) | signed-rank | 4.87e-02 | 5.84e-01 | 0.68 | no significant difference |
| SA vs NashSA-fixed | signed-rank | 1.73e-06 | 5.36e-05 | 1.00 | SA better |
| SA vs NashSA-dynamic | signed-rank | 7.85e-02 | 7.26e-01 | 0.66 | no significant difference |
| SA vs NashSA-dynamic-adaptT | signed-rank | 7.26e-02 | 7.26e-01 | 0.63 | no significant difference |
| SA-indep(K=4) vs PT(K=4) | signed-rank | 4.11e-01 | 1.00e+00 | 0.59 | no significant difference |
| SA-indep(K=4) vs NashSA-fixed | signed-rank | 1.73e-06 | 5.36e-05 | 1.00 | SA-indep(K=4) better |
| SA-indep(K=4) vs NashSA-dynamic | signed-rank | 4.32e-01 | 1.00e+00 | 0.54 | no significant difference |
| SA-indep(K=4) vs NashSA-dynamic-adaptT | signed-rank | 3.93e-01 | 1.00e+00 | 0.53 | no significant difference |
| PT(K=4) vs NashSA-fixed | signed-rank | 1.73e-06 | 5.36e-05 | 1.00 | PT(K=4) better |
| PT(K=4) vs NashSA-dynamic | signed-rank | 9.83e-01 | 1.00e+00 | 0.46 | no significant difference |
| PT(K=4) vs NashSA-dynamic-adaptT | signed-rank | 7.76e-01 | 1.00e+00 | 0.47 | no significant difference |
| NashSA-fixed vs NashSA-dynamic | signed-rank | 1.73e-06 | 5.36e-05 | 0.00 | NashSA-dynamic better |
| NashSA-fixed vs NashSA-dynamic-adaptT | signed-rank | 1.73e-06 | 5.36e-05 | 0.00 | NashSA-dynamic-adaptT better |
| NashSA-dynamic vs NashSA-dynamic-adaptT | signed-rank | 9.31e-01 | 1.00e+00 | 0.50 | no significant difference |

## kroA100 (optimum 21282)

| Method | Project | Best | Mean | Std | Median | Gap % | Success <=2% | Success <=5% | Time (s) |
|---|---|---|---|---|---|---|---|---|---|
| SA | SA | 21,657.00 | 22,420.13 | 502.78 | 22,295.50 | 5.35 | 3.3% | 53.3% | 16.1 |
| NashSA-dynamic | SA | 21,583.00 | 22,539.53 | 549.14 | 22,459.00 | 5.91 | 6.7% | 33.3% | 20.2 |
| AS-Cong(lam=0.25) | ACO | 22,425.00 | 22,641.03 | 145.25 | 22,612.00 | 6.39 | 0.0% | 0.0% | 12.1 |
| AS | ACO | 22,395.00 | 22,642.63 | 142.88 | 22,648.00 | 6.39 | 0.0% | 0.0% | 6.4 |
| NashSA-dynamic-adaptT | SA | 21,353.00 | 22,665.67 | 752.33 | 22,739.50 | 6.50 | 10.0% | 33.3% | 19.5 |
| AS-Cong(lam=1) | ACO | 22,041.00 | 22,721.40 | 280.10 | 22,706.00 | 6.76 | 0.0% | 3.3% | 11.7 |
| SA-indep(K=4) | SA | 21,614.00 | 22,737.17 | 475.50 | 22,692.50 | 6.84 | 3.3% | 20.0% | 18.1 |
| PT(K=4) | SA | 21,620.00 | 22,820.53 | 538.76 | 22,747.50 | 7.23 | 3.3% | 13.3% | 20.5 |
| PSO-MIX | PSO | 30,800.00 | 38,892.90 | 4,735.94 | 38,124.00 | 82.75 | 0.0% | 0.0% | 31.7 |
| PSO | PSO | 38,363.00 | 46,074.37 | 5,119.99 | 45,501.50 | 116.49 | 0.0% | 0.0% | 27.7 |
| NashSA-fixed | SA | 43,345.00 | 46,814.57 | 1,432.85 | 47,108.00 | 119.97 | 0.0% | 0.0% | 19.9 |
| PSO-LDIW | PSO | 37,498.00 | 48,604.40 | 6,657.17 | 48,010.00 | 128.38 | 0.0% | 0.0% | 25.2 |
| GT-PSO | PSO | 40,995.00 | 52,097.33 | 5,516.37 | 51,639.50 | 144.80 | 0.0% | 0.0% | 25.2 |

| Comparison | Test | p | p (Holm) | A12 | Verdict |
|---|---|---|---|---|---|
| AS vs AS-Cong(lam=1) | signed-rank | 1.40e-01 | 1.00e+00 | 0.57 | no significant difference |
| AS vs AS-Cong(lam=0.25) | signed-rank | 8.20e-01 | 1.00e+00 | 0.50 | no significant difference |
| AS vs GT-PSO | rank-sum | 3.00e-11 | 2.34e-09 | 1.00 | AS better |
| AS vs PSO-LDIW | rank-sum | 3.01e-11 | 2.34e-09 | 1.00 | AS better |
| AS vs PSO-MIX | rank-sum | 3.01e-11 | 2.34e-09 | 1.00 | AS better |
| AS vs PSO | rank-sum | 3.01e-11 | 2.34e-09 | 1.00 | AS better |
| AS vs SA | rank-sum | 2.75e-03 | 8.53e-02 | 0.27 | no significant difference |
| AS vs SA-indep(K=4) | rank-sum | 3.40e-01 | 1.00e+00 | 0.57 | no significant difference |
| AS vs PT(K=4) | rank-sum | 1.86e-01 | 1.00e+00 | 0.60 | no significant difference |
| AS vs NashSA-fixed | rank-sum | 3.01e-11 | 2.34e-09 | 1.00 | AS better |
| AS vs NashSA-dynamic | rank-sum | 1.60e-01 | 1.00e+00 | 0.39 | no significant difference |
| AS vs NashSA-dynamic-adaptT | rank-sum | 7.28e-01 | 1.00e+00 | 0.53 | no significant difference |
| AS-Cong(lam=1) vs AS-Cong(lam=0.25) | signed-rank | 1.52e-01 | 1.00e+00 | 0.42 | no significant difference |
| AS-Cong(lam=1) vs GT-PSO | rank-sum | 3.02e-11 | 2.34e-09 | 1.00 | AS-Cong(lam=1) better |
| AS-Cong(lam=1) vs PSO-LDIW | rank-sum | 3.02e-11 | 2.34e-09 | 1.00 | AS-Cong(lam=1) better |
| AS-Cong(lam=1) vs PSO-MIX | rank-sum | 3.02e-11 | 2.34e-09 | 1.00 | AS-Cong(lam=1) better |
| AS-Cong(lam=1) vs PSO | rank-sum | 3.02e-11 | 2.34e-09 | 1.00 | AS-Cong(lam=1) better |
| AS-Cong(lam=1) vs SA | rank-sum | 1.11e-03 | 3.57e-02 | 0.25 | SA better |
| AS-Cong(lam=1) vs SA-indep(K=4) | rank-sum | 8.42e-01 | 1.00e+00 | 0.52 | no significant difference |
| AS-Cong(lam=1) vs PT(K=4) | rank-sum | 5.15e-01 | 1.00e+00 | 0.55 | no significant difference |
| AS-Cong(lam=1) vs NashSA-fixed | rank-sum | 3.02e-11 | 2.34e-09 | 1.00 | AS-Cong(lam=1) better |
| AS-Cong(lam=1) vs NashSA-dynamic | rank-sum | 5.94e-02 | 1.00e+00 | 0.36 | no significant difference |
| AS-Cong(lam=1) vs NashSA-dynamic-adaptT | rank-sum | 9.12e-01 | 1.00e+00 | 0.49 | no significant difference |
| AS-Cong(lam=0.25) vs GT-PSO | rank-sum | 3.01e-11 | 2.34e-09 | 1.00 | AS-Cong(lam=0.25) better |
| AS-Cong(lam=0.25) vs PSO-LDIW | rank-sum | 3.01e-11 | 2.34e-09 | 1.00 | AS-Cong(lam=0.25) better |
| AS-Cong(lam=0.25) vs PSO-MIX | rank-sum | 3.01e-11 | 2.34e-09 | 1.00 | AS-Cong(lam=0.25) better |
| AS-Cong(lam=0.25) vs PSO | rank-sum | 3.01e-11 | 2.34e-09 | 1.00 | AS-Cong(lam=0.25) better |
| AS-Cong(lam=0.25) vs SA | rank-sum | 2.75e-03 | 8.53e-02 | 0.27 | no significant difference |
| AS-Cong(lam=0.25) vs SA-indep(K=4) | rank-sum | 2.64e-01 | 1.00e+00 | 0.58 | no significant difference |
| AS-Cong(lam=0.25) vs PT(K=4) | rank-sum | 1.45e-01 | 1.00e+00 | 0.61 | no significant difference |
| AS-Cong(lam=0.25) vs NashSA-fixed | rank-sum | 3.01e-11 | 2.34e-09 | 1.00 | AS-Cong(lam=0.25) better |
| AS-Cong(lam=0.25) vs NashSA-dynamic | rank-sum | 1.43e-01 | 1.00e+00 | 0.39 | no significant difference |
| AS-Cong(lam=0.25) vs NashSA-dynamic-adaptT | rank-sum | 7.17e-01 | 1.00e+00 | 0.53 | no significant difference |
| GT-PSO vs PSO-LDIW | signed-rank | 5.77e-02 | 1.00e+00 | 0.33 | no significant difference |
| GT-PSO vs PSO-MIX | signed-rank | 1.73e-06 | 6.07e-05 | 0.04 | PSO-MIX better |
| GT-PSO vs PSO | signed-rank | 1.23e-04 | 4.07e-03 | 0.22 | PSO better |
| GT-PSO vs SA | rank-sum | 3.02e-11 | 2.34e-09 | 0.00 | SA better |
| GT-PSO vs SA-indep(K=4) | rank-sum | 3.02e-11 | 2.34e-09 | 0.00 | SA-indep(K=4) better |
| GT-PSO vs PT(K=4) | rank-sum | 3.02e-11 | 2.34e-09 | 0.00 | PT(K=4) better |
| GT-PSO vs NashSA-fixed | rank-sum | 4.94e-05 | 1.68e-03 | 0.19 | NashSA-fixed better |
| GT-PSO vs NashSA-dynamic | rank-sum | 3.02e-11 | 2.34e-09 | 0.00 | NashSA-dynamic better |
| GT-PSO vs NashSA-dynamic-adaptT | rank-sum | 3.02e-11 | 2.34e-09 | 0.00 | NashSA-dynamic-adaptT better |
| PSO-LDIW vs PSO-MIX | signed-rank | 3.86e-07 | 1.43e-05 | 0.11 | PSO-MIX better |
| PSO-LDIW vs PSO | signed-rank | 2.29e-01 | 1.00e+00 | 0.40 | no significant difference |
| PSO-LDIW vs SA | rank-sum | 3.02e-11 | 2.34e-09 | 0.00 | SA better |
| PSO-LDIW vs SA-indep(K=4) | rank-sum | 3.02e-11 | 2.34e-09 | 0.00 | SA-indep(K=4) better |
| PSO-LDIW vs PT(K=4) | rank-sum | 3.02e-11 | 2.34e-09 | 0.00 | PT(K=4) better |
| PSO-LDIW vs NashSA-fixed | rank-sum | 3.33e-01 | 1.00e+00 | 0.43 | no significant difference |
| PSO-LDIW vs NashSA-dynamic | rank-sum | 3.02e-11 | 2.34e-09 | 0.00 | NashSA-dynamic better |
| PSO-LDIW vs NashSA-dynamic-adaptT | rank-sum | 3.02e-11 | 2.34e-09 | 0.00 | NashSA-dynamic-adaptT better |
| PSO-MIX vs PSO | signed-rank | 4.71e-07 | 1.70e-05 | 0.86 | PSO-MIX better |
| PSO-MIX vs SA | rank-sum | 3.02e-11 | 2.34e-09 | 0.00 | SA better |
| PSO-MIX vs SA-indep(K=4) | rank-sum | 3.02e-11 | 2.34e-09 | 0.00 | SA-indep(K=4) better |
| PSO-MIX vs PT(K=4) | rank-sum | 3.02e-11 | 2.34e-09 | 0.00 | PT(K=4) better |
| PSO-MIX vs NashSA-fixed | rank-sum | 3.08e-08 | 1.17e-06 | 0.92 | PSO-MIX better |
| PSO-MIX vs NashSA-dynamic | rank-sum | 3.02e-11 | 2.34e-09 | 0.00 | NashSA-dynamic better |
| PSO-MIX vs NashSA-dynamic-adaptT | rank-sum | 3.02e-11 | 2.34e-09 | 0.00 | NashSA-dynamic-adaptT better |
| PSO vs SA | rank-sum | 3.02e-11 | 2.34e-09 | 0.00 | SA better |
| PSO vs SA-indep(K=4) | rank-sum | 3.02e-11 | 2.34e-09 | 0.00 | SA-indep(K=4) better |
| PSO vs PT(K=4) | rank-sum | 3.02e-11 | 2.34e-09 | 0.00 | PT(K=4) better |
| PSO vs NashSA-fixed | rank-sum | 4.83e-01 | 1.00e+00 | 0.55 | no significant difference |
| PSO vs NashSA-dynamic | rank-sum | 3.02e-11 | 2.34e-09 | 0.00 | NashSA-dynamic better |
| PSO vs NashSA-dynamic-adaptT | rank-sum | 3.02e-11 | 2.34e-09 | 0.00 | NashSA-dynamic-adaptT better |
| SA vs SA-indep(K=4) | signed-rank | 1.06e-02 | 2.97e-01 | 0.70 | no significant difference |
| SA vs PT(K=4) | signed-rank | 1.75e-02 | 4.71e-01 | 0.73 | no significant difference |
| SA vs NashSA-fixed | signed-rank | 1.86e-09 | 8.01e-08 | 1.00 | SA better |
| SA vs NashSA-dynamic | signed-rank | 4.52e-01 | 1.00e+00 | 0.58 | no significant difference |
| SA vs NashSA-dynamic-adaptT | signed-rank | 9.57e-02 | 1.00e+00 | 0.60 | no significant difference |
| SA-indep(K=4) vs PT(K=4) | signed-rank | 8.24e-01 | 1.00e+00 | 0.52 | no significant difference |
| SA-indep(K=4) vs NashSA-fixed | signed-rank | 1.86e-09 | 8.01e-08 | 1.00 | SA-indep(K=4) better |
| SA-indep(K=4) vs NashSA-dynamic | signed-rank | 1.50e-01 | 1.00e+00 | 0.38 | no significant difference |
| SA-indep(K=4) vs NashSA-dynamic-adaptT | signed-rank | 6.12e-01 | 1.00e+00 | 0.47 | no significant difference |
| PT(K=4) vs NashSA-fixed | signed-rank | 1.86e-09 | 8.01e-08 | 1.00 | PT(K=4) better |
| PT(K=4) vs NashSA-dynamic | signed-rank | 9.30e-03 | 2.70e-01 | 0.34 | no significant difference |
| PT(K=4) vs NashSA-dynamic-adaptT | signed-rank | 4.28e-01 | 1.00e+00 | 0.45 | no significant difference |
| NashSA-fixed vs NashSA-dynamic | signed-rank | 1.86e-09 | 8.01e-08 | 0.00 | NashSA-dynamic better |
| NashSA-fixed vs NashSA-dynamic-adaptT | signed-rank | 1.86e-09 | 8.01e-08 | 0.00 | NashSA-dynamic-adaptT better |
| NashSA-dynamic vs NashSA-dynamic-adaptT | signed-rank | 3.82e-01 | 1.00e+00 | 0.56 | no significant difference |

## ackley10 (error f - f*)

| Method | Project | Best | Mean | Std | Median | Success | Time (s) |
|---|---|---|---|---|---|---|---|
| PSO-LDIW | PSO | 3.997e-15 | 3.997e-15 | 0.00 | 3.997e-15 | 100.0% | 0.14 |
| PSO-MIX | PSO | 3.997e-15 | 3.997e-15 | 0.00 | 3.997e-15 | 100.0% | 0.14 |
| PSO | PSO | 3.997e-15 | 0.12 | 0.35 | 3.997e-15 | 90.0% | 0.13 |
| GT-PSO | PSO | 4.441e-16 | 0.17 | 0.45 | 3.997e-15 | 86.7% | 0.25 |

| Comparison | Test | p | p (Holm) | A12 | Verdict |
|---|---|---|---|---|---|
| GT-PSO vs PSO-LDIW | signed-rank | 1.70e-01 | 6.80e-01 | 0.48 | no significant difference |
| GT-PSO vs PSO-MIX | signed-rank | 1.70e-01 | 6.80e-01 | 0.48 | no significant difference |
| GT-PSO vs PSO | signed-rank | 8.56e-01 | 1.00e+00 | 0.53 | no significant difference |
| PSO-LDIW vs PSO-MIX | signed-rank | 1.00e+00 | 1.00e+00 | 0.50 | no significant difference |
| PSO-LDIW vs PSO | signed-rank | 8.33e-02 | 5.00e-01 | 0.55 | no significant difference |
| PSO-MIX vs PSO | signed-rank | 8.33e-02 | 5.00e-01 | 0.55 | no significant difference |

## rastrigin10 (error f - f*)

| Method | Project | Best | Mean | Std | Median | Success | Time (s) |
|---|---|---|---|---|---|---|---|
| PSO-LDIW | PSO | 0.00 | 2.29 | 1.31 | 1.99 | 30.0% | 0.12 |
| PSO | PSO | 0.00 | 6.53 | 3.54 | 5.97 | 3.3% | 0.12 |
| GT-PSO | PSO | 0.99 | 6.87 | 3.18 | 6.47 | 3.3% | 0.22 |
| PSO-MIX | PSO | 1.16 | 7.73 | 5.81 | 5.61 | 0.0% | 0.12 |

| Comparison | Test | p | p (Holm) | A12 | Verdict |
|---|---|---|---|---|---|
| GT-PSO vs PSO-LDIW | signed-rank | 3.77e-06 | 2.26e-05 | 0.09 | PSO-LDIW better |
| GT-PSO vs PSO-MIX | signed-rank | 4.90e-01 | 1.00e+00 | 0.51 | no significant difference |
| GT-PSO vs PSO | signed-rank | 7.24e-01 | 1.00e+00 | 0.46 | no significant difference |
| PSO-LDIW vs PSO-MIX | signed-rank | 9.22e-06 | 4.61e-05 | 0.87 | PSO-LDIW better |
| PSO-LDIW vs PSO | signed-rank | 1.68e-05 | 6.72e-05 | 0.89 | PSO-LDIW better |
| PSO-MIX vs PSO | signed-rank | 4.65e-01 | 1.00e+00 | 0.48 | no significant difference |

## rastrigin30 (error f - f*)

| Method | Project | Best | Mean | Std | Median | Success | Time (s) |
|---|---|---|---|---|---|---|---|
| NashSA-fixed | SA | 0.01 | 0.03 | 0.01 | 0.03 | 100.0% | 9.13 |
| SA | SA | 0.02 | 0.06 | 0.17 | 0.03 | 100.0% | 7.07 |
| NashSA-dynamic | SA | 0.02 | 0.06 | 0.18 | 0.03 | 96.7% | 9.39 |
| SA-indep(K=4) | SA | 0.03 | 0.17 | 0.34 | 0.04 | 86.7% | 8.05 |
| NashSA-dynamic-adaptT | SA | 0.12 | 0.18 | 0.19 | 0.15 | 96.7% | 9.43 |
| PT(K=4) | SA | 0.14 | 0.37 | 0.36 | 0.23 | 86.7% | 8.09 |
| PSO-LDIW | PSO | 21.89 | 37.63 | 15.29 | 34.33 | 0.0% | 0.25 |
| GT-PSO | PSO | 24.87 | 58.14 | 21.19 | 53.73 | 0.0% | 0.48 |
| PSO | PSO | 38.80 | 76.55 | 19.80 | 78.10 | 0.0% | 0.21 |
| PSO-MIX | PSO | 30.86 | 115.59 | 44.48 | 123.80 | 0.0% | 0.26 |

| Comparison | Test | p | p (Holm) | A12 | Verdict |
|---|---|---|---|---|---|
| GT-PSO vs PSO-LDIW | signed-rank | 2.56e-04 | 2.31e-03 | 0.19 | PSO-LDIW better |
| GT-PSO vs PSO-MIX | signed-rank | 4.71e-07 | 8.01e-06 | 0.86 | GT-PSO better |
| GT-PSO vs PSO | signed-rank | 8.86e-05 | 8.86e-04 | 0.76 | GT-PSO better |
| GT-PSO vs SA | rank-sum | 3.02e-11 | 1.36e-09 | 0.00 | SA better |
| GT-PSO vs SA-indep(K=4) | rank-sum | 3.02e-11 | 1.36e-09 | 0.00 | SA-indep(K=4) better |
| GT-PSO vs PT(K=4) | rank-sum | 3.02e-11 | 1.36e-09 | 0.00 | PT(K=4) better |
| GT-PSO vs NashSA-fixed | rank-sum | 3.02e-11 | 1.36e-09 | 0.00 | NashSA-fixed better |
| GT-PSO vs NashSA-dynamic | rank-sum | 3.02e-11 | 1.36e-09 | 0.00 | NashSA-dynamic better |
| GT-PSO vs NashSA-dynamic-adaptT | rank-sum | 3.02e-11 | 1.36e-09 | 0.00 | NashSA-dynamic-adaptT better |
| PSO-LDIW vs PSO-MIX | signed-rank | 3.54e-08 | 6.37e-07 | 0.95 | PSO-LDIW better |
| PSO-LDIW vs PSO | signed-rank | 2.61e-08 | 4.95e-07 | 0.93 | PSO-LDIW better |
| PSO-LDIW vs SA | rank-sum | 3.02e-11 | 1.36e-09 | 0.00 | SA better |
| PSO-LDIW vs SA-indep(K=4) | rank-sum | 3.02e-11 | 1.36e-09 | 0.00 | SA-indep(K=4) better |
| PSO-LDIW vs PT(K=4) | rank-sum | 3.02e-11 | 1.36e-09 | 0.00 | PT(K=4) better |
| PSO-LDIW vs NashSA-fixed | rank-sum | 3.02e-11 | 1.36e-09 | 0.00 | NashSA-fixed better |
| PSO-LDIW vs NashSA-dynamic | rank-sum | 3.02e-11 | 1.36e-09 | 0.00 | NashSA-dynamic better |
| PSO-LDIW vs NashSA-dynamic-adaptT | rank-sum | 3.02e-11 | 1.36e-09 | 0.00 | NashSA-dynamic-adaptT better |
| PSO-MIX vs PSO | signed-rank | 2.83e-04 | 2.31e-03 | 0.22 | PSO better |
| PSO-MIX vs SA | rank-sum | 3.02e-11 | 1.36e-09 | 0.00 | SA better |
| PSO-MIX vs SA-indep(K=4) | rank-sum | 3.02e-11 | 1.36e-09 | 0.00 | SA-indep(K=4) better |
| PSO-MIX vs PT(K=4) | rank-sum | 3.02e-11 | 1.36e-09 | 0.00 | PT(K=4) better |
| PSO-MIX vs NashSA-fixed | rank-sum | 3.02e-11 | 1.36e-09 | 0.00 | NashSA-fixed better |
| PSO-MIX vs NashSA-dynamic | rank-sum | 3.02e-11 | 1.36e-09 | 0.00 | NashSA-dynamic better |
| PSO-MIX vs NashSA-dynamic-adaptT | rank-sum | 3.02e-11 | 1.36e-09 | 0.00 | NashSA-dynamic-adaptT better |
| PSO vs SA | rank-sum | 3.02e-11 | 1.36e-09 | 0.00 | SA better |
| PSO vs SA-indep(K=4) | rank-sum | 3.02e-11 | 1.36e-09 | 0.00 | SA-indep(K=4) better |
| PSO vs PT(K=4) | rank-sum | 3.02e-11 | 1.36e-09 | 0.00 | PT(K=4) better |
| PSO vs NashSA-fixed | rank-sum | 3.02e-11 | 1.36e-09 | 0.00 | NashSA-fixed better |
| PSO vs NashSA-dynamic | rank-sum | 3.02e-11 | 1.36e-09 | 0.00 | NashSA-dynamic better |
| PSO vs NashSA-dynamic-adaptT | rank-sum | 3.02e-11 | 1.36e-09 | 0.00 | NashSA-dynamic-adaptT better |
| SA vs SA-indep(K=4) | signed-rank | 1.04e-03 | 6.66e-03 | 0.76 | SA better |
| SA vs PT(K=4) | signed-rank | 1.99e-06 | 3.19e-05 | 0.97 | SA better |
| SA vs NashSA-fixed | signed-rank | 3.28e-01 | 7.86e-01 | 0.56 | no significant difference |
| SA vs NashSA-dynamic | signed-rank | 8.39e-01 | 8.39e-01 | 0.49 | no significant difference |
| SA vs NashSA-dynamic-adaptT | signed-rank | 3.24e-06 | 4.53e-05 | 0.97 | SA better |
| SA-indep(K=4) vs PT(K=4) | signed-rank | 9.52e-04 | 6.66e-03 | 0.88 | SA-indep(K=4) better |
| SA-indep(K=4) vs NashSA-fixed | signed-rank | 3.22e-03 | 1.61e-02 | 0.29 | NashSA-fixed better |
| SA-indep(K=4) vs NashSA-dynamic | signed-rank | 7.06e-05 | 7.76e-04 | 0.23 | NashSA-dynamic better |
| SA-indep(K=4) vs NashSA-dynamic-adaptT | signed-rank | 1.06e-02 | 4.24e-02 | 0.87 | SA-indep(K=4) better |
| PT(K=4) vs NashSA-fixed | signed-rank | 1.86e-09 | 3.91e-08 | 0.00 | NashSA-fixed better |
| PT(K=4) vs NashSA-dynamic | signed-rank | 1.99e-06 | 3.19e-05 | 0.03 | NashSA-dynamic better |
| PT(K=4) vs NashSA-dynamic-adaptT | signed-rank | 3.24e-06 | 4.53e-05 | 0.10 | NashSA-dynamic-adaptT better |
| NashSA-fixed vs NashSA-dynamic | signed-rank | 2.62e-01 | 7.86e-01 | 0.40 | no significant difference |
| NashSA-fixed vs NashSA-dynamic-adaptT | signed-rank | 1.86e-09 | 3.91e-08 | 1.00 | NashSA-fixed better |
| NashSA-dynamic vs NashSA-dynamic-adaptT | signed-rank | 3.24e-06 | 4.53e-05 | 0.97 | NashSA-dynamic better |

## rosenbrock10 (error f - f*)

| Method | Project | Best | Mean | Std | Median | Success | Time (s) |
|---|---|---|---|---|---|---|---|
| GT-PSO | PSO | 0.00 | 1.21 | 1.70 | 0.27 | 100.0% | 0.24 |
| PSO | PSO | 0.00 | 2.01 | 2.82 | 0.22 | 83.3% | 0.13 |
| PSO-MIX | PSO | 0.02 | 4.45 | 2.67 | 4.09 | 80.0% | 0.13 |
| PSO-LDIW | PSO | 0.18 | 9.12 | 17.14 | 3.88 | 63.3% | 0.12 |

| Comparison | Test | p | p (Holm) | A12 | Verdict |
|---|---|---|---|---|---|
| GT-PSO vs PSO-LDIW | signed-rank | 6.92e-06 | 3.46e-05 | 0.85 | GT-PSO better |
| GT-PSO vs PSO-MIX | signed-rank | 1.19e-06 | 7.15e-06 | 0.85 | GT-PSO better |
| GT-PSO vs PSO | signed-rank | 6.12e-01 | 8.09e-01 | 0.51 | no significant difference |
| PSO-LDIW vs PSO-MIX | signed-rank | 4.04e-01 | 8.09e-01 | 0.48 | no significant difference |
| PSO-LDIW vs PSO | signed-rank | 2.83e-04 | 1.13e-03 | 0.22 | PSO better |
| PSO-MIX vs PSO | signed-rank | 3.13e-04 | 1.13e-03 | 0.24 | PSO better |

## rosenbrock30 (error f - f*)

| Method | Project | Best | Mean | Std | Median | Success | Time (s) |
|---|---|---|---|---|---|---|---|
| NashSA-dynamic-adaptT | SA | 15.52 | 21.57 | 2.99 | 21.78 | 0.0% | 9.25 |
| SA | SA | 19.92 | 24.85 | 2.57 | 26.15 | 0.0% | 5.88 |
| NashSA-fixed | SA | 18.65 | 25.15 | 2.52 | 25.77 | 0.0% | 8.81 |
| NashSA-dynamic | SA | 21.43 | 25.44 | 2.32 | 25.07 | 0.0% | 9.23 |
| SA-indep(K=4) | SA | 20.68 | 25.61 | 2.29 | 26.02 | 0.0% | 6.87 |
| GT-PSO | PSO | 0.08 | 26.95 | 24.63 | 18.98 | 3.3% | 0.42 |
| PT(K=4) | SA | 23.87 | 34.23 | 3.15 | 35.16 | 0.0% | 1.59 |
| PSO-MIX | PSO | 13.55 | 67.65 | 104.03 | 27.07 | 0.0% | 0.25 |
| PSO | PSO | 1.34 | 143.27 | 544.49 | 22.40 | 6.7% | 0.20 |
| PSO-LDIW | PSO | 6.42 | 9,096.05 | 27,449.25 | 78.87 | 0.0% | 0.23 |

| Comparison | Test | p | p (Holm) | A12 | Verdict |
|---|---|---|---|---|---|
| GT-PSO vs PSO-LDIW | signed-rank | 6.92e-06 | 2.21e-04 | 0.88 | GT-PSO better |
| GT-PSO vs PSO-MIX | signed-rank | 7.30e-04 | 1.82e-02 | 0.82 | GT-PSO better |
| GT-PSO vs PSO | signed-rank | 3.10e-02 | 4.96e-01 | 0.69 | no significant difference |
| GT-PSO vs SA | rank-sum | 1.00e-03 | 2.31e-02 | 0.75 | GT-PSO better |
| GT-PSO vs SA-indep(K=4) | rank-sum | 4.46e-04 | 1.20e-02 | 0.76 | GT-PSO better |
| GT-PSO vs PT(K=4) | rank-sum | 8.15e-05 | 2.44e-03 | 0.80 | GT-PSO better |
| GT-PSO vs NashSA-fixed | rank-sum | 9.03e-04 | 2.17e-02 | 0.75 | GT-PSO better |
| GT-PSO vs NashSA-dynamic | rank-sum | 6.91e-04 | 1.80e-02 | 0.76 | GT-PSO better |
| GT-PSO vs NashSA-dynamic-adaptT | rank-sum | 9.05e-02 | 1.00e+00 | 0.63 | no significant difference |
| PSO-LDIW vs PSO-MIX | signed-rank | 1.37e-02 | 2.32e-01 | 0.31 | no significant difference |
| PSO-LDIW vs PSO | signed-rank | 2.56e-04 | 7.18e-03 | 0.24 | PSO better |
| PSO-LDIW vs SA | rank-sum | 8.84e-07 | 3.27e-05 | 0.13 | SA better |
| PSO-LDIW vs SA-indep(K=4) | rank-sum | 1.86e-06 | 6.33e-05 | 0.14 | SA-indep(K=4) better |
| PSO-LDIW vs PT(K=4) | rank-sum | 5.08e-03 | 9.66e-02 | 0.29 | no significant difference |
| PSO-LDIW vs NashSA-fixed | rank-sum | 1.39e-06 | 4.99e-05 | 0.14 | NashSA-fixed better |
| PSO-LDIW vs NashSA-dynamic | rank-sum | 1.39e-06 | 4.99e-05 | 0.14 | NashSA-dynamic better |
| PSO-LDIW vs NashSA-dynamic-adaptT | rank-sum | 1.85e-08 | 7.21e-07 | 0.08 | NashSA-dynamic-adaptT better |
| PSO-MIX vs PSO | signed-rank | 5.03e-01 | 1.00e+00 | 0.35 | no significant difference |
| PSO-MIX vs SA | rank-sum | 3.34e-03 | 7.01e-02 | 0.28 | no significant difference |
| PSO-MIX vs SA-indep(K=4) | rank-sum | 1.12e-02 | 2.02e-01 | 0.31 | no significant difference |
| PSO-MIX vs PT(K=4) | rank-sum | 2.71e-01 | 1.00e+00 | 0.58 | no significant difference |
| PSO-MIX vs NashSA-fixed | rank-sum | 4.23e-03 | 8.45e-02 | 0.28 | no significant difference |
| PSO-MIX vs NashSA-dynamic | rank-sum | 2.62e-03 | 5.77e-02 | 0.27 | no significant difference |
| PSO-MIX vs NashSA-dynamic-adaptT | rank-sum | 2.38e-07 | 9.03e-06 | 0.11 | NashSA-dynamic-adaptT better |
| PSO vs SA | rank-sum | 7.28e-01 | 1.00e+00 | 0.53 | no significant difference |
| PSO vs SA-indep(K=4) | rank-sum | 3.87e-01 | 1.00e+00 | 0.57 | no significant difference |
| PSO vs PT(K=4) | rank-sum | 1.91e-01 | 1.00e+00 | 0.60 | no significant difference |
| PSO vs NashSA-fixed | rank-sum | 5.01e-01 | 1.00e+00 | 0.55 | no significant difference |
| PSO vs NashSA-dynamic | rank-sum | 3.63e-01 | 1.00e+00 | 0.57 | no significant difference |
| PSO vs NashSA-dynamic-adaptT | rank-sum | 1.05e-01 | 1.00e+00 | 0.38 | no significant difference |
| SA vs SA-indep(K=4) | signed-rank | 3.28e-01 | 1.00e+00 | 0.59 | no significant difference |
| SA vs PT(K=4) | signed-rank | 3.73e-09 | 1.60e-07 | 0.98 | SA better |
| SA vs NashSA-fixed | signed-rank | 5.16e-01 | 1.00e+00 | 0.53 | no significant difference |
| SA vs NashSA-dynamic | signed-rank | 5.29e-01 | 1.00e+00 | 0.54 | no significant difference |
| SA vs NashSA-dynamic-adaptT | signed-rank | 1.11e-04 | 3.21e-03 | 0.20 | NashSA-dynamic-adaptT better |
| SA-indep(K=4) vs PT(K=4) | signed-rank | 5.59e-09 | 2.35e-07 | 0.97 | SA-indep(K=4) better |
| SA-indep(K=4) vs NashSA-fixed | signed-rank | 4.40e-01 | 1.00e+00 | 0.45 | no significant difference |
| SA-indep(K=4) vs NashSA-dynamic | signed-rank | 6.55e-01 | 1.00e+00 | 0.46 | no significant difference |
| SA-indep(K=4) vs NashSA-dynamic-adaptT | signed-rank | 1.86e-09 | 8.38e-08 | 0.15 | NashSA-dynamic-adaptT better |
| PT(K=4) vs NashSA-fixed | signed-rank | 5.59e-09 | 2.35e-07 | 0.03 | NashSA-fixed better |
| PT(K=4) vs NashSA-dynamic | signed-rank | 9.31e-09 | 3.73e-07 | 0.03 | NashSA-dynamic better |
| PT(K=4) vs NashSA-dynamic-adaptT | signed-rank | 1.86e-09 | 8.38e-08 | 0.01 | NashSA-dynamic-adaptT better |
| NashSA-fixed vs NashSA-dynamic | signed-rank | 7.46e-01 | 1.00e+00 | 0.51 | no significant difference |
| NashSA-fixed vs NashSA-dynamic-adaptT | signed-rank | 9.22e-06 | 2.86e-04 | 0.17 | NashSA-dynamic-adaptT better |
| NashSA-dynamic vs NashSA-dynamic-adaptT | signed-rank | 1.99e-06 | 6.57e-05 | 0.17 | NashSA-dynamic-adaptT better |

## sphere10 (error f - f*)

| Method | Project | Best | Mean | Std | Median | Success | Time (s) |
|---|---|---|---|---|---|---|---|
| GT-PSO | PSO | 3.548e-129 | 1.441e-122 | 6.658e-122 | 3.042e-125 | 100.0% | 0.22 |
| PSO | PSO | 5.991e-82 | 1.095e-76 | 3.231e-76 | 6.613e-79 | 100.0% | 0.14 |
| PSO-LDIW | PSO | 5.064e-44 | 5.520e-40 | 1.290e-39 | 2.462e-41 | 100.0% | 0.10 |
| PSO-MIX | PSO | 1.708e-38 | 4.413e-35 | 1.003e-34 | 1.015e-35 | 100.0% | 0.11 |

| Comparison | Test | p | p (Holm) | A12 | Verdict |
|---|---|---|---|---|---|
| GT-PSO vs PSO-LDIW | signed-rank | 1.86e-09 | 1.12e-08 | 1.00 | GT-PSO better |
| GT-PSO vs PSO-MIX | signed-rank | 1.86e-09 | 1.12e-08 | 1.00 | GT-PSO better |
| GT-PSO vs PSO | signed-rank | 1.86e-09 | 1.12e-08 | 1.00 | GT-PSO better |
| PSO-LDIW vs PSO-MIX | signed-rank | 1.86e-09 | 1.12e-08 | 1.00 | PSO-LDIW better |
| PSO-LDIW vs PSO | signed-rank | 1.86e-09 | 1.12e-08 | 0.00 | PSO better |
| PSO-MIX vs PSO | signed-rank | 1.86e-09 | 1.12e-08 | 0.00 | PSO better |

## Average rank (1 = best)

Instances where every method was run at this budget: berlin52, eil76, kroA100

| Method | Average rank |
|---|---|
| AS-Cong(lam=0.25) | 2.00 |
| AS | 2.33 |
| SA | 3.00 |
| AS-Cong(lam=1) | 4.00 |
| NashSA-dynamic | 4.67 |
| SA-indep(K=4) | 5.67 |
| NashSA-dynamic-adaptT | 6.67 |
| PT(K=4) | 7.67 |
| PSO-MIX | 9.00 |
| PSO | 10.00 |
| PSO-LDIW | 11.67 |
| GT-PSO | 12.00 |
| NashSA-fixed | 12.33 |
