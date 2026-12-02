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
