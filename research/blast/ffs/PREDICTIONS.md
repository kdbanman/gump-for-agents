# Forecasts of agent `ffs` (each block committed before the first look at what it forecasts)

## Block 1, 2026-12-02 04:24 UTC (before any run of `ffs.c`)

Record so far on this problem (the lead's): 13 of 32. These are mine; expect about half to fail.

1. Validation, 45 cells, d = 4 (column A): the splitting estimate, pooled over >= 10 replications, lies within 3 of
   its own replication errors of the brute value of the same chain (9.8212 +- 0.0062, `density` row; and the brute
   count of my own basin run). **80%** (the remaining 20% is a bug in my bookkeeping, not the method).
2. Same at 63 cells, d = 4, against 13.649 +- 0.012 (the two `density` rows pooled): within 0.04. **75%**.
3. Efficiency: at 63 cells, M = 100,000 trials a stage, PT = 0.1, the standard deviation of ln(rate) between single
   replications is below 0.10. **50%**. (The clones of one state share their next generations; nobody knows how
   badly.)
4. d = 3 at 45 and 63 cells reproduces the +0.169 and +0.295 excess (each within 0.04). **75%**.
5. 84 cells: skin(4) - gump (18.141) lies in [-0.02, +0.06]. **65%**. 108 cells: skin(4) - gump (23.339) in
   [-0.03, +0.10]. **60%**. skin(4) - skin(6) at 108 cells above +0.03: **35%**.
6. The deep skin (d = 6) reproduces gump at 84 and at 108 cells to within 0.03 each. **65%**.
7. The 135-cell face (deep skin, d >= 6): above 29.197 (the midpoint of 29.230 and 29.163): **70%**; inside
   [29.18, 29.26]: **60%**. Point forecast 29.22.
8. How a large face dies: the fall from 3/4 of the mean population to empty takes less than 1.3 times as many
   generations at 135 cells as at 63 (a flash, not a sweep whose duration grows with the side, 9/6 = 1.5). **55%**.
