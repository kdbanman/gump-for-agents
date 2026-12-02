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

## Block 2, 2026-12-02 04:48 UTC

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

## Block 3, 2026-12-02 04:58 UTC (before the first run of `ffr.c`, the resampled lookback)

Seen since block 2: 45 cells d = 3: 9.9765 +- 0.0093 against brute 9.9920 +- 0.0076 of the same runs; the carriers
of a death at 63 cells cross the first level by a one-generation fall from a slightly over-full skin (face 33.7 ->
17.8, layers 1-3 down by 12, 9, 5 cells), and fresh coins change the face's population three generations later in
84% of clones (by 2.5 cells on average; half of them miss the crossing).

15. `ffr` with K = 1 accepts every attempt (the replay is deterministic at d = 4) and agrees with `ffs`: **90%**.
16. `ffr` with K = 3 or 4 is unbiased at 45 cells (within 3 errors of the brute count of its own basin runs, with at
    least 20 replications): **80%**.
17. At 63 cells, G0 = 5,000, M = 30,000 (where `ffs` has a single-replication s.d. of about 0.65), `ffr` with K = 3
    has an s.d. at most half of that: **35%**; with the best K in 2..5, at most a third: **20%**.
18. Mean acceptance at K = 3, d = 4, 63 cells lies in [0.3, 0.7]: **70%**.

## Block 4, 2026-12-02 05:58 UTC (successor of `ffs`; before any look at the rows finishing now and before any run of
## the trigger anatomy). Facts used: at d = 4 the watched face's real layers read only the coins at depths 4 and 5
## under the face's interior (9+9, 18+21, 30+36, 45+54, 63+75 coins per generation at 45, 63, 84, 108, 135 cells:
## a triangle of side k - 3 and k - 2 under a face of side k), so the face at t is a function of the real cells at
## t - 1 and is untouched by the coins drawn at t - 1 [proved: depth 4 and 5 reach depth 2 at the earliest].

19. `ffr` K = 2 at 63 cells (`pp63r_d4_s42001`, 40 replications) reads within 2 of its errors of 13.654: **55%**.
20. All 84-cell d = 4 rows of the validated `ffs` pooled: |skin(4) - 18.141| < 2 errors and the error is <= 0.05: **55%**.
21. Falls (first entry to <= 17 of 63 cells, or <= 12 of 45, since the face was last at its mean): the coins drawn
    one generation before (lag 1) have the product law (every depth within 3 s.e.): **97%** (a failure is a bug).
22. The coins at lags 3-5 before a fall are a GLUT: summed over depths 4 and 5 their excess of live coins over the
    biases is positive and above 3 s.e., at both sizes: **60%**. A drought (negative, above 3 s.e.): **25%**.
23. Coins alone: the fall's own coin sequence (lags 1-4) imposed on independent living states (the other lanes at
    t - 4) gives a fall at exactly the fourth step with an enrichment over fresh coins on the same states of 3 to 30:
    **55%**; above 30: **20%**; below 3: **25%**.
24. The product (mean-shift) part of the fall-conditioned coin law, sum over coins and lags of D(p'||p), is less than
    half of -ln P(fall at exactly step 4 | typical state): **60%** (the trigger is mostly pattern or state, not drift).
25. For DEATHS at 45 cells (coins over the last 20 generations): the product part of the death-conditioned coin law,
    divided by A, lies within a factor 2 of 0.217: **35%**.

## Block 5, 2026-12-02 06:05 UTC (before the first look at the 84- and 108-cell fall anatomy, `runC.sh`)

Seen: at 45 and 63 cells the coins before falls and deaths are ordinary and the warning is in the state (README).
26. Falls to <= 23 of 84 and <= 29 of 108 cells: every depth-and-lag coin excess within 3.5 s.e. and D_prod (6 lags)
    below 0.002 nats at both sizes: **85%**.
27. The fall's coins on independent states: enrichment over fresh coins in [0.7, 1.5] at both sizes (k = 3, 4, 5): **85%**.
28. Own state 4 generations back, fresh coins: mean probability of the fall at exactly step 4 at least 0.10 at both
    sizes (63 cells: 0.18): **70%**; and it falls with size (0.26, 0.18, then lower): **60%**.

## Block 6, 2026-12-02 06:12 UTC (before the transplant replays: which layers of a dying state carry its warning)

Transplant: the dying lane's real cells of some depths are copied into ~450 independent living lanes, which keep
their own cells elsewhere; fresh coins; L'(k) = ln(mean P(death at exactly step k) / P(D)), against L(k) of the whole state.
29. Deaths at 45 cells, k = 6, 8, 10: face and layer 1 alone (mix3) keep more than half of L(k): **40%**; the four real
    layers under the face (mix15, depths 0-3) keep more than 80% of L(k): **60%**; depths >= 2 alone (mix28, the face and
    layer 1 from the other lane) keep less than a quarter: **55%**.

## Block 7, 2026-12-02 06:16 UTC (before the rim transplants)

Transplant of the dying state's face and layer 1, split by the rim: the outer band (rim distance 0: 42 of 90 cells at
45, 51 of 126 at 63) or the interior (the rest), on independent living lanes; deaths, k = 4, 6, 8.
30. The outer band's L' exceeds the interior's at both sizes and all three k: **45%**.
31. Per cell (L' divided by the number of transplanted cells), the outer band carries more than the interior at both
    sizes: **55%**.

## Block 8, 2026-12-02 06:16 UTC (before the 84-cell brute-force deaths, `runF.sh`)

32. 84 cells, deaths replayed from their own states: the endgame L(2) - L(10) lies within 0.5 nats of 6.2 (45 cells:
    6.10 +- 0.05; 63 cells: 6.33 +- 0.12): **55%**.
33. 84 cells: the face-only transplant keeps between 0.65 and 0.85 of L(6): **50%**.

## Block 9, 2026-12-02 06:16 UTC (before the first run of `isd.c`, tilted coins at 45 cells, `runG.sh`)

34. The five settings (no tilt; depths 4 and 5 both -0.05; both +0.05; depth 4 -0.1; depth 5 -0.1, in the last 10 of
    12 steps) estimate the same P(death at exactly step 12) within 2.5 combined replication errors: **85%**.
35. Every tilted setting has a larger per-sample relative variance than the untilted one (gain < 1): **85%**.
36. (06:25 UTC, before `ca45`) Deaths at 45 cells: the dying lane's coins of the last k generations (k = 4, 8, 12, 16,
    24) imposed on about 450 independent living states kill them at exactly step k with an enrichment over P(D) in
    [0.7, 1.4] for every k (about 37 expected successes per k under no enrichment): **70%**.

## Block 10, 2026-12-02 06:45 UTC (before the shallow-skin death runs `sd45_d1..3`, 45 cells, column A)

37. With the coins within two layers of the face (d = 1 or 2), the death-conditioned coins are NOT ordinary: some
    depth-and-lag excess beyond 4 s.e. and D_prod above 0.05 nats, at both d = 1 and d = 2: **70%**.
38. At d = 3, D_prod over 24 lags is below 0.02 nats: **55%**.

## Block 11, 2026-12-02 06:55 UTC (before the brute-force counts at 84 cells: `dr84` (d = 4, trig) and `b84_d6_*` (d = 6, nzd))

39. The brute-force count of the d = 4 chain at 84 cells (`dr84`, about 400 deaths) lies above gump's 18.141 by more
    than 0.03: **50%**.
40. skin(6) - skin(4) at 84 cells (brute counts) is below -0.03: **35%**; within +-0.05: **55%**.
    (Not blind for 39: before writing it I had seen `dr84`'s first 101 deaths, 18.20 +- 0.10.)

## Block 12, 2026-12-02 07:45 UTC (before the single-cell flips `fl45` and the 63-cell profile `dr63b`)

41. 45 cells: inverting one uniformly drawn face cell of the dying state 8 generations before death changes
    ln P(death at exactly step 8) by more than 0.5 on average (over deaths where both are resolved): **60%**; at k = 4
    by more than 0.3: **50%**. A layer-1 cell changes it less than a face cell: **55%**.
42. 63 cells, 1,500 deaths, 16,384 copies: L(13), L(16), L(20) exceed the 45-cell values (2.25, 1.20, 0.22) by more
    than 2 nats each: **60%**.

## Block 13, 2026-12-02 10:35 UTC (before re-measuring the 63-cell rim transplants with another seed, `rx63b`)

43. With ~700 new deaths, the interior's L' exceeds the outer band's at k = 4, 6, 8 again: **85%**.
