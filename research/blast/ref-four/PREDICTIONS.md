# ref-four: forecasts (written and committed before any of the rows they score was run)

Block 1, 2026-12-02 06:00 UTC. All rows: 45-cell face of the R = 9 hull, my program `rf.c` (rd.c's protocol), my
seeds (41001 …), Δ = ln τ − my gump reference (rd.c's three gump rows at R = 9, bit-identical to rf in gump mode,
pooled with my own gump row). "Agree" = |mine − theirs| < 2 σ, σ the two errors in quadrature.

| # | row | theirs | forecast | P |
|---|---|---:|---|---:|
| 1 | `only3`: core of layer 3 alone full-replaced by coins | +0.185 ± 0.005 | agrees | 0.85 |
| 2 | `only4`: core of layer 4 alone | +0.0114 ± 0.0028 | agrees; mine in [0.003, 0.020] | 0.8 |
| 2b | `only4` | | mine > 0 by ≥ 2 σ | 0.6 |
| 3 | `only1`, `only2`, `only5` | +0.364, +0.227, +0.003 | all three agree | 0.7 |
| 4 | `U3`: layers 0–2 read coins at core ≥ 3 | +0.197 ± 0.005 | agrees | 0.85 |
| 5 | `U3del64` | +0.192 ± 0.005 | agrees with theirs and with my `U3` | 0.8 |
| 6 | `U3del1` | +0.285 ± 0.005 | exceeds my `U3` by ≥ 3 σ | 0.75 |
| 7 | `U3del2` | +0.141 ± 0.005 | agrees; below my `U3` by ≥ 3 σ | 0.7 |
| 8 | `E24`: layer 2 alone reads coins at core 4 | +0.0271 ± 0.0028 | agrees | 0.75 |
| 9 | `A4`: full replacement of core ≥ 4 | +0.0046 ± 0.0028 | agrees | 0.8 |
| 10 | `E24` − `A4` | +0.0225 ± 0.004 | > 0 by ≥ 3 σ | 0.6 |
| 11 | my gump row | rd.c pooled 9.8191 ± 0.0025 | agrees | 0.95 |
| 12 | δ(c ← q) from my own joint statistics in gump, every link from a reader at depth 0–4 down to a core cell | δ > 0 on every link | positive on every downward link type | 0.8 |
| 13 | the same | | δ has the sign of Cov(x_q, S) on every link type (i.e. "in step" = q positively correlated with the rest of its reader's neighbourhood) | 0.6 |
