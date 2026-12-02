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

Block 2, 2026-12-02 06:07 UTC (seen before writing it: only3_s41003 at 2.5 × 10⁶ of 4 × 10⁶ generations, ln τ 9.9957 ±
0.0043; nothing else). Exact fact behind it (`python3 research/blast/ref-four/fit.py`, hull graph from the oracle's
offsets): of the nine core cells of layer 4 at R = 9, only the three central ones (depth ≥ 4 under every other face)
lie at the tip of a face cell's two-generation cone; for the other six the far-far cell is outside the hull, so the
face cannot see them before generation 3. All nine core cells of layer 3 have four two-step walks to the face.

| # | row | forecast | P |
|---|---|---|---:|
| 14 | `only4c`: the 3 central core cells of layer 4 alone as coins (`RF_CORE=4-99`) | Δ in [+0.004, +0.014] | 0.6 |
| 15 | `only4r`: the 6 other core cells of layer 4 alone as coins (`RF_CORE=3-3`) | Δ < +0.006 | 0.65 |
| 16 | the two | `only4c` > `only4r` (central three cost more than the other six together) | 0.7 |
| 17 | the two | cost per cell: central ≥ 2 × other | 0.65 |

Block 3, 2026-12-02 06:09 UTC (seen before writing it: a 60,000-generation test of `RF_DMG`, `data/dmg_test_s77_60k.txt`:
the six non-central core cells of layer 4 give exactly 0 at t = 2, as the light cone requires; the three central
ones +0.0084 to +0.0094 ± 0.0012; layer-3 cells +0.027 to +0.039 ± 0.0026). Row `dmg_s41041`, 10⁶ generations.

| # | forecast | P |
|---|---|---:|
| 18 | per central (tip) cell of layer 4 at t = 2, all time: within 2 σ of +0.0084 (= their published +0.00281 × 9/3) | 0.85 |
| 19 | mean over the nine core cells of layer 3 at t = 2: within 2 σ of their +0.0328 | 0.85 |
| 20 | per two-step walk, layer 3 (mean / 4) and the layer-4 tip agree within 15% | 0.65 |

Block 4, 2026-12-02 06:13 UTC (nothing new seen). At R = 9 a cell at depth k under the watched face is at depth 9 − k
under the opposite face, so `only6` puts coins in layer 3 of the OPPOSITE face (theirs: +0.014 ± 0.005, "not
understood"). Row `only6_s41033`, 3 × 10⁶ generations.

| # | forecast | P |
|---|---|---:|
| 21 | my `only6` > 0 by ≥ 2 σ | 0.4 |
| 22 | my `only6` agrees with their +0.014 ± 0.005 | 0.7 |
