# ffs2: forecasts (each block committed before the first look at its rows)

## Block 1 (2026-12-02 04:24 UTC, commit ce2905b; before any lifetime row of rs.c has been looked at beyond a 0.6 s timing run)

Validation rows. Δ is always against gump on the same code unless a number is quoted.

| # | statement | probability |
|---|---|---:|
| 1.1 | my gump brute row at 45 cells is within 3 of its own σ of 9.819 | 90% |
| 1.2 | 45 cells, d = 4, brute: \|Δ\| < 0.02 | 85% |
| 1.3 | 45 cells, d = 3, brute: Δ in [0.14, 0.20] | 85% |
| 1.4 | 45 cells, d = 4: the RESTART estimate and the brute estimate of the same chain agree within 3σ on the first try (no bug in the splitting bookkeeping) | 70% |
| 1.5 | 63 cells, d = 4, RESTART: ln τ − 13.633 in [−0.03, +0.06] | 75% |
| 1.6 | 63 cells, d = 3, RESTART: ln τ − 13.633 in [+0.25, +0.36] | 75% |
| 1.7 | my densities by depth at 63 cells agree with 0.4149, 0.4166, 0.4157 (depths 3, 4, 5) to 0.0005 | 90% |

## Block 2 (same time; the table; before any row at 84 cells or more exists)

The d = 3 excess grows with the face (+0.169 at 45, +0.30 at 63), so I expect the d = 4 excess (+0.005, +0.015) to
grow too: about +0.03 at 84, +0.06 at 108, +0.1 at 135. d = 6 should be gump to the errors.

| # | statement | probability |
|---|---|---:|
| 2.1 | 84 cells, d = 4: ln τ − 18.141 > 0 | 80% |
| 2.2 | 84 cells, d = 4: \|ln τ − 18.141\| < 0.03 | 45% |
| 2.3 | 84 cells, d = 6: \|ln τ − 18.141\| < 0.03 | 70% |
| 2.4 | 108 cells, d = 4: ln τ − 23.339 in [0, +0.10] | 60% |
| 2.5 | 108 cells, d = 4: ln τ − 23.339 > +0.03 | 60% |
| 2.6 | 108 cells, d = 6: \|ln τ − 23.339\| < 0.04 | 65% |
| 2.7 | 135 cells, d = 6 (or the deepest skin I reach): the value is above 29.1965 (nearer "the second difference repeats", 29.230, than "the wrapped price", 29.163) | 60% |
| 2.8 | 135 cells, deepest skin: within 0.02 of 29.230 | 30% |
| 2.9 | 135 cells, deepest skin: within 0.02 of 29.163 | 15% |
| 2.10 | 135 cells: d = 4 minus d = 6 is above +0.03 | 60% |
| 2.11 | I reach a standard error of 0.02 or less on the 135-cell value from independent replications | 50% |
| 2.12 | 165 cells: I get any value with error under 0.1 | 20% |

## Scores (2026-12-02 05:40 UTC; details in README, "Forecasts scored")

1.1 hit, 1.2 hit, 1.3 hit, 1.4 hit, 1.5 hit, 1.6 not run, 1.7 hit. 2.1, 2.2 undecided (84 cells, d = 4:
+0.031 ± 0.052); 2.3–2.10 not reached; 2.11, 2.12 missed.

## Block 3 (2026-12-02, committed 05:49 UTC at 16573a2 — the header first said 06:02, a misread clock; successor agent; before any redraw, replay, fate or coin result has been looked at)

Definitions (fixed now). P̄ = gump's mean watched population (21.60, 31.25, 42.45 at 45, 63, 84 cells; `data/dens_R*.txt`).
**Fall at t**: F(t−1) ≥ ⌈P̄⌉ and F(t) ≤ ⌊0.65 P̄⌋ (22 → ≤ 14, 32 → ≤ 20, 43 → ≤ 27), both generations exposure.
**Redraw at lag k**: 64 copies of the real cells X(t−k), k generations with fresh coins; reproduced iff the copy has a
fall at t. **Unconditional rate**: falls per exposure lane-generation. **q(L)**: P(watched death before F returns to
≥ ⌈P̄⌉ | first passage of F to ≤ L since the face was last at ≥ ⌈P̄⌉), from 64 fresh-coin copies of each passage
state, averaged over passages. Proved by the light cone (a face cell reads depths ≤ 2; one generation reaches 2
depths): lag 1 reproduces with probability 1 for d ≥ 3, lags 1–2 for d ≥ 5; these are checks, not forecasts.

| # | statement (d = 4 unless said) | probability |
|---|---|---:|
| 3.1 | 45 cells: lag-2 reproduction in [0.6, 0.95] | 70% |
| 3.2 | 45 cells: lag-3 reproduction in [0.05, 0.4] | 65% |
| 3.3 | 45 cells: lag-4 reproduction / unconditional rate in [0.5, 3] | 60% |
| 3.4 | 63 cells: lag-2 in [0.6, 0.95]; lag 3 in [0.03, 0.25] (both) | 55% |
| 3.5 | 63 cells: lag-4 reproduction / unconditional rate < 2 | 65% |
| 3.6 | lags 5, 6 at 45 and 63: ratio to the unconditional rate in [0.5, 2] | 75% |
| 3.7 | 63 cells, d = 5: the reproduction curve is d = 4's shifted by one lag (lag 3 at d = 5 within ±0.15 of lag 2 at d = 4) | 55% |
| 3.8 | 63 cells, d = 6: shifted by MORE than one lag relative to d = 4 (lag-4 reproduction at d = 6 > 0.3) | 45% |
| 3.9 | q(6) at 45 and at 63 cells agree within a factor 1.5 | 50% |
| 3.10 | q(10) at 45 and at 63 cells agree within a factor 1.5 | 35% |
| 3.11 | q(L) at 84 cells within a factor 1.5 of q(L) at 63 cells for the smallest L measurable at 84 | 45% |
| 3.12 | coins before a fall: the shallowest coin depth (d) at lags 3–4 is in drought (mean live count below its bias by ≥ 0.3 of its binomial sd) | 65% |
| 3.13 | replaying a fall's own coins C(t−6..t−1) on independent living states gives a fall rate < 5 × the same states' fresh-coin rate (the trigger is a joint state–coin event, not a coin event alone) | 70% |
| 3.14 | my coin importance sampler at 45 and 63 cells agrees with the brute/RESTART rows within 2σ | 70% |
| 3.15 | it gains ≥ 10 in variance per CPU second over brute force at 63 cells | 35% |
| 3.16 | the fraction of watched deaths (63 cells, d = 4) with a fall (definition above) in the 25 generations before death is ≥ 0.8 | 55% |

## Block 4 (2026-12-02, committed 06:09 UTC at eb6b005; before the runs below have been looked at; a 20,000-generation look at 45 cells,
d = 4, every coin at 0.02 / 0.30 / 0.98 gave ln τ 9.64 / 9.78 / 9.78 ± 0.045, so no forecast is made on those)

| # | statement | probability |
|---|---|---:|
| 4.1 | 63 cells, d = 4, every coin at 0.02: \|ln τ − 13.633\| < 0.5 | 60% |
| 4.2 | 63 cells, d = 4, every coin at 0.98: \|ln τ − 13.633\| < 0.5 | 60% |
| 4.3 | 45 cells, d = 4, every coin dead (a deterministic chain): ln τ > 10.9 (orbits settle into cycles) | 50% |
| 4.4 | 45 cells, every coin at 0.001: \|ln τ − ln τ(gump's biases)\| < 0.3 | 55% |
| 4.5 | q(10) at 63 cells from fate copies whose coins are all at 0.02 is within 20% of the plain copies' | 70% |
| 4.6 | RESTART (forecast k = 4), 84 cells, d = 4: ln τ − 18.141 in [−0.03, +0.06] | 65% |
| 4.7 | RESTART, 84 cells, d = 6: \|ln τ − 18.141\| < 0.04 | 65% |
| 4.8 | coin importance sampling at 45 cells, α = 0, 40 replications: within 2σ of the brute 9.8234 ± 0.0044 | 75% |
| 4.9 | coins before a watched death (45 and 63 cells): no (depth, 10-lag window) sum deviates from its bias by \|z\| > 4 | 55% |

## Block 5 (2026-12-02 09:03 UTC; before the 108-cell row and the second 84-cell seed have started)

| # | statement | probability |
|---|---|---:|
| 5.1 | 108 cells, d = 4, RESTART (k = 4, 40 replications): ln τ − 23.339 in [0, +0.12] | 50% |
| 5.2 | that row's sd of one replication is below 0.5 (so its error is believable) | 45% |
| 5.3 | 84 cells, d = 4, second seed (8411): within 2σ of 18.180 ± 0.020 | 90% |
