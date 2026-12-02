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

## Block 2, 2026-12-02 04:57 UTC

Seen so far (diagnostic runs, in scratch; nothing below has been looked at): 45 cells d = 4: 9.828 +- 0.011 against
brute 9.8225 +- 0.0070 of the same basin runs (item 1 held); 63 cells d = 4, 20 replications: 13.54 +- 0.075 (item 2
not yet scored at the planned effort); the s.d. of one replication at 63 cells with M = 100,000 is 0.31 (item 3
**failed**); five single replications at 84 cells d = 4 gave 18.04 ... 18.81. The splitting buys little at 63 cells
(a death's weight sits on a few basin crossings) and about 40 times at 84.

9. 84 cells, about 100 replications a row (G0 = 20,000, M = 200,000, first stages 8, 4, 2 times that): the error of
   ln tau comes out at or below 0.04 for d = 4. **65%**. skin(4) lands in [18.10, 18.22]: **65%**.
10. 84 cells: |skin(5) - skin(4)| < 0.08 and |skin(6) - skin(4)| < 0.08 and |skin(8) - skin(4)| < 0.08 (all three;
    each difference is expected to be within two of its errors of zero): **60%**.
11. 108 cells, d = 4: the effective number of independent basin ancestors per lane-generation is at least 5 times
    smaller than at 84 cells (the method's cost per death keeps growing, though slower than brute force's e^5.2):
    **75%**; it is more than 50 times smaller: **25%**.
12. 108 cells, d = 4, at the effort I can afford (about 45 core-minutes): error at or below 0.08: **45%**; value in
    [23.25, 23.50]: **60%**.
13. 135 cells will not be reached to +- 0.05 today by this estimator: **85%**.
14. How a face dies, 84 against 63 cells (paths of the d = 4 chain): the largest one-generation fall in the last 12
    generations stays the same share of the mean population within 20% (63 cells: median 14 of 31.2 = 0.45), i.e.
    the crash is face-wide at 84 too: **60%**. The median time from the last normal generation (population at or
    above the mean) to the empty face grows by less than 30% (63 cells: 9 generations): **60%**.
