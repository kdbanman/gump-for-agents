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

Block 5, 2026-12-02 06:40 UTC (seen so far: only3, only4, E24, A4, only4c at 45 cells; the U3 rows not looked at). Exact
counts (`fit.py`): at R = 11 (63 cells) the 18 core cells of layer 3 have four two-step walks each to the face, and 9
of the 18 core cells of layer 4 are tips (one walk), the other 9 are three links away; face-side walk counts 72 : 9.

| # | row | forecast | P |
|---|---|---|---:|
| 23 | `dmg11`: the face's answer at t = 2, mean over the core of layer 3 divided by the mean over the core of layer 4 (R = 11) | in [6.5, 9.5] (walk count: 72 / 9 = 8; at R = 9 the same ratio is 11.7) | 0.7 |
| 24 | `dmg11`: per tip cell of layer 4 / per layer-3 cell, at t = 2 | in [0.2, 0.32] (one walk against four) | 0.65 |
| 25 | `A4R11`: the d = 4 chain at 63 cells, against gump's 13.633 | Δ in [+0.003, +0.025] | 0.7 |
| 26 | `A4R11` | Δ > 0 by ≥ 2 σ | 0.45 |
| 27 | second seeds `only4c`, `only4r` pooled with the first: central three cost more than the other six | | 0.55 |

Block 6, 2026-12-02 06:45 UTC (seen: my U3 +0.206 ± 0.006, U3del1 +0.276, U3del2 +0.138, U3del64 +0.178 ± 0.006, one seed
each; U3 − U3del64 = +0.028 ± 0.008 where theirs is +0.005 ± 0.007. In both chains the real core of layer 3 has
density 0.423, not gump's 0.4145, so a 64-generation-old image is denser than the coins it is compared with).

| # | row | forecast | P |
|---|---|---|---:|
| 28 | U3 − U3del64, my three seeds of each pooled | > 0 by ≥ 2 σ | 0.5 |
| 29 | `U3hi`: coins at the chain's own densities (layer 3 0.42324, layer 4 0.41724) | within 2 σ of my pooled U3del64 | 0.5 |
| 30 | `U3hi` | below my pooled U3 by ≥ 2 σ | 0.4 |

Block 7, 2026-12-02 06:58 UTC (seen: my only4c +0.0023 ± 0.0040 and only4r +0.0108 ± 0.0041, one seed each: forecasts 14
and 16 fail on the first seeds; my gump row 9.8190 ± 0.0036). Exact (`fit.py`): at R = 9, 33 of the 42 core cells
(all of layers 1–3 and 6, six of nine in layers 4 and 5) are at depth 3 under some other face; the far-up readers of
the six non-central core cells of layer 4 are at depth 2 under the watched face and depth 1 under another face, and
no cell of the watched face reads them.

| # | row | forecast | P |
|---|---|---|---:|
| 31 | `E24c` (layer 2 reads coins at the 3 central core cells of layer 4) against `E24r` (at the other 6) | E24r > E24c | 0.6 |
| 32 | `E24c` | Δ < +0.010 | 0.6 |
| 33 | `only6` (coins in layer 3 of the opposite face only) | > 0 by ≥ 2 σ (raised from 0.4 in block 4 after only4r) | 0.5 |

Correction, 07:27 UTC: block 7's "33 of the 42 core cells" is 36 of 42 (3 + 3 + 9 + 6 + 6 + 9); the forecasts are unchanged.

Block 8, 2026-12-02 08:57 UTC (seen: E24c +0.0018 ± 0.0042, E24r +0.0147 ± 0.0042, one seed each; only4c/only4r on two
seeds; only1 on two seeds). Second seeds `E24c_s42023`, `E24r_s42024`, 3 × 10⁶ generations each.

| # | forecast | P |
|---|---|---:|
| 34 | pooled over two seeds, E24r − E24c > 0 by ≥ 2 σ | 0.6 |
| 35 | pooled E24c within 2 σ of 0 | 0.75 |

Block 9, 2026-12-02 09:20 UTC (seen: U3 and U3del64 on three seeds, U3hi; nothing of the rows below). `U3rnd`: layers
0–2 read the core of layers ≥ 3 as it was g generations ago, g = 64 + U[0, 64) drawn each generation, the same for all
cells (spatial law, no continuity); `U3cell`: each image cell its own fixed delay 64 + (37 i mod 64) (memory, no
common time, so no spatial law between cells). 3 × 10⁶ generations each. `A4R11_s43005`: stopped by the clock at
10:45 UTC, last checkpoint = result.

| # | forecast | P |
|---|---|---:|
| 36 | `U3rnd` below my pooled `U3` by ≥ 2 σ | 0.6 |
| 37 | `U3cell` within 2 σ of my pooled `U3` | 0.55 |
| 38 | `U3rnd` < `U3cell` | 0.65 |
