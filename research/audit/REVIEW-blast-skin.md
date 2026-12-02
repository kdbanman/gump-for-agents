# Review of "the skin" (blast branch at 2acf2af): does a face with four real layers over a memoryless bath die as gump's face does?

Reviewer: a subagent of the lead, 2026-12-02. Subject: `research/blast/density/README.md` (third
task: section 2, the skin on the hull, and section 4, the wrapped face), `research/blast/REPORT.md` ("The last-day
blast") and the referee's `research/blast/ref-density/REVIEW.md` ("Second review"), read in the read-only checkout
`research/scratch/blast-wt3`. Every number marked "here" comes from this directory's own chain,
`research/audit/blastskin/sk.c`, written from the README's prose and `docs/AUTOMATON.md` before `nzd.c` or `rd.c` was
opened. Afterwards only the header comment of `nzd.c` (the definition of P₁) and `slab.c` (its life protocol) were
read. The bit-sliced rule function is the lead's (`research/audit/blast/fd.c`); the wrapped-face vessel is the lead's
construction (`research/audit/blast/geom.py`, `slab`).

This file is written by `python3 research/audit/blastskin/fill.py` from `blastskin/review.tmpl.md`: every number in it
is computed from `blastskin/rows.txt` (one line per run) at that moment; `python3 research/audit/blastskin/collect.py`
prints the full table, and the tag in brackets names the rows. Every row is one line of the `all` case of
`research/audit/blastskin/run.sh` (vessel, region, seed, generations). **Errors are counting errors, 1/√deaths, in
quadrature with the control's**; seeds are checked against each other by the χ² that `collect.py` prints.

## In brief

Δ = ln τ minus gump's on the same vessel. "A": coins at depth ≥ d under the watched face and ≥ 3 under the other
seven (their column A; one face watched). "8": d real layers under every face (their column B for d ≥ 4), all eight
faces equivalent and counted, eight times the deaths. Sizes are 45 / 63 / 84 cells (R = 9 / 11 / 13).

| claim | theirs | here | verdict |
|---|---|---|---|
| the chain; gump's density by depth | 0.4301, 0.4094, 0.4149, 0.4166, 0.4157 | 0.4301, 0.4094, 0.4149, 0.4166, 0.4157 | **stands** [measured] |
| d = 1 | +0.564 ± 0.009 / +1.186 ± 0.037 | +0.5640 ± 0.0034 / +1.202 ± 0.019 | **stands** |
| d = 2 | +0.342 ± 0.008 / +0.694 ± 0.029 | +0.3433 ± 0.0030 / +0.703 ± 0.014 | **stands** |
| d = 3 | +0.169 ± 0.008 / +0.295 ± 0.023 | A: +0.1633 ± 0.0028 / +0.3102 ± 0.0086; 8: +0.1665 ± 0.0011 / +0.3181 ± 0.0047 / +0.460 ± 0.027 | **stands**; 84 cells is new |
| d = 4: "gump's lifetime" | +0.004 ± 0.007 / +0.016 ± 0.012 | A: +0.0009 ± 0.0013 / +0.0205 ± 0.0055 / +0.016 ± 0.023; 8: +0.0031 ± 0.0006 / +0.0222 ± 0.0028 / +0.056 ± 0.011 | **stands with a correction**: their rows are reproduced; the excess is not zero (0.3% at 45 cells, 2% at 63, their +0.016 was it) and grows with the face |
| d = 5 | 63 cells: +0.027 ± 0.021 (A), −0.012 ± 0.020 (B) | 63 cells: +0.0076 ± 0.0075 (A), +0.0033 ± 0.0036 (8) | **stands** at 63 cells (zero within one error; ± 0.004 with eight faces) |
| 84 cells (not measured by them) | | A, d = 4: +0.016 ± 0.023. 8: d = 4 +0.056 ± 0.011, d = 5 +0.037 ± 0.011, d = 6 +0.029 ± 0.011 | **new**: in the eight-face chain four layers are not enough (5.0 errors), and five and six still leave 3 to 4% (3.4 and 2.6 errors; 4.0 pooled); column A does not decide |
| bias ± 0.01 at d = 4 changes nothing | 45: +0.003, +0.001 ± 0.004; 63 (+0.01): +0.019 ± 0.021 | 45: +0.0002 ± 0.0026, +0.0054 ± 0.0026; 63: not run | **stands** (45 cells); ± 0.05 moves ln τ by under 0.01 (section 4) |
| death "from one cell" at d = 4 is gump's | 0.771 / 0.770 against 0.772 / 0.769 | 0.7718 ± 0.0005 / 0.7683 ± 0.0019 against 0.7717 ± 0.0004 / 0.7742 ± 0.0021 | **stands** at 45 cells; at 63 cells 0.006 lower, two errors |
| the wrapped face agrees | +0.003 ± 0.005 / +0.029 ± 0.023 | +0.0633 ± 0.0017 / +0.0559 ± 0.0070 | **does not stand**: their 45-cell reference holds settled hulls that never die |
| reading: "a finite Markov chain per face" (the face and three layers over a bath) | conjectured | with the rim in the bath too: +0.0477 ± 0.0026 / +0.0880 ± 0.0077 (45 / 63 cells) | **does not stand** as worded; what d = 4 keeps is the whole surface of the hull, four layers deep |
| density control (darts, ε = 1/4, d = 1, 63 cells): fair / matched | +0.678 ± 0.016, +0.653 ± 0.020 / +0.532 ± 0.011, +0.535 ± 0.026 | +0.678 ± 0.016 / +0.535 ± 0.015 | **stands** |

**The answer to "threshold or slow decay"** [measured]: a steep fall from three real layers to four, then a tail,
and the tail grows with the face. With d real layers under every face of the hull the excess reads

| d | 45 cells | 63 cells | 84 cells |
|---|---|---|---|
| 3 | +0.1665 ± 0.0011 | +0.3181 ± 0.0047 | +0.460 ± 0.027 |
| 4 | +0.0031 ± 0.0006 | +0.0222 ± 0.0028 | **+0.056 ± 0.011** |
| 5 | | +0.0033 ± 0.0036 | **+0.037 ± 0.011** |
| 6 | | | +0.029 ± 0.011 |

(the last row of each column replaces only the six faces of the cube at the centre of the hull). Four layers leave
0.3% at 45 cells, 2% at 63 and 6% at 84: **a growing excess is seen**, at 5.5, 7.9 and 5.0
errors from zero. **At 84 cells four layers are not enough; five leave +0.037 ± 0.011** (3.4 errors from zero;
+0.041 ± 0.012 against controls that owe nothing to the session under review), **six leave +0.029 ± 0.011**
(2.6 errors): neither a fifth nor a sixth real layer restores gump's lifetime there (the two pooled:
+0.0331 ± 0.0083, 4.0 errors). The claim's own column A at 84 cells, with a fifth of the deaths, reads +0.016 ± 0.023 and does not
decide between zero and the eight-face value.

## What was claimed

On the closed octahedral hull every cell at depth ≥ d under the watched face and ≥ 3 under the other seven ("column
A"; "column B": depth ≥ d under every face) is replaced, every generation, by a fresh coin whose bias is gump's own mean
density at that depth. Claimed: d = 1, 2, 3 lengthen the watched face's life; **d = 4 does not** (+0.004 ± 0.007 at 45
cells, +0.016 ± 0.012 at 63; the referee: +0.007 ± 0.004, +0.013 ± 0.018), nor does a shift of every bias by ± 0.01,
and the face dies "in gump's way". The wrapped face "agrees" (one code). Reading [their label: conjectured]: the rate
and the way a face dies are properties of the face and the three layers under it over a memoryless bath at gump's
density, a finite Markov chain for each face. They say themselves that faces above 63 cells were not measured and that
a small excess at d = 4 that grows is not excluded.

## The chain here, exactly

- **Vessel and rule**: every cell with |x| + |y| + |z| ≤ R (doubled coordinates, one odd), the oracle's twelve
  neighbours, outside dead, B45/S345. Face f: s_f·p = R; f = 0 is (+,+,+). Depth of p under f: (R − s_f·p)/2, so a
  face's own cells have depth 0 (`skgeom.py`). This is their convention: the layers under the watched face of the
  63-cell hull have 63, 63, 75, 75, 81, 81 cells at depths 0 … 5, the replaced cells 9, 9, 18, 18, 21, 21, 18, 18 at
  depths 1 … 8; |N| = 42 and 27 (R = 9; d = 1, 4), 132 and 96 (R = 11), as they and their referee quote.
- **One generation**: every real cell takes the rule from the previous state; every cell of N takes a fresh coin
  (U < T, U sixteen fresh bits, T = round(bias · 2¹⁶)); then the faces are looked at. The rule's output on N is never
  read. Coins: eight xoshiro256++ generators (one per 64 hulls) seeded from a hash of the seed; soups from splitmix64
  on another hash of the seed, so neighbouring seeds share nothing.
- **Life protocol** (theirs): 512 hulls, soup 0.35, a life ends at the first generation with any face empty, a
  hull-generation is exposure when the hull's age after the step exceeds 200. τ_w = exposure / lives ended with the
  watched face empty (alone or tied). Where the eight faces are equivalent (gump, and the rows marked "8") every
  face is a watched face and τ₈ = 8 · exposure / all deaths: the same quantity from eight times the deaths. Gump's
  value is always its τ₈.
- **Biases**: gump's density of each cell, measured here (`run.sh dens`: the control rows; `dens/dens_R*.txt`),
  averaged over the cells of N at the same depth under the watched face (column A, their convention) or over the
  cells of N with the same eight depths up to order (`--key orbit`: invariant under the hull's symmetries, so that the
  eight faces stay equivalent; used for every row marked "8", and for the rim and bath rows of section 6). 63 cells,
  depths 1 … 8: 0.43014, 0.40937, 0.41489, 0.41655, 0.41565, 0.41564, 0.41655, 0.41490 (theirs: 0.4301, 0.4094,
  0.4149, 0.4166, 0.4157, 0.4157, 0.4165, 0.4150). 45 cells, depths 3 … 6: 0.41448, 0.41676, 0.41678, 0.41448 (theirs
  0.41451, 0.41679, 0.41679, 0.41451). 84 cells, depths 1 … 10: 0.43127, 0.40857, 0.41501, 0.41647, 0.41560, 0.41567,
  0.41567, 0.41560, 0.41647, 0.41502. **Their densities are reproduced to 10⁻⁴** [measured].
- **Settled and frozen hulls**: a hull identical to itself 840 generations before (no coins), or whose watched face is
  identical to itself 840 or 792 generations before (coins; every period up to 12 divides one of the two), is replaced
  by a soup and is not a death. **On the hull this never fired**: `settled` and `frozen` are 0 in every hull row
  (12.9 × 10¹¹ hull-generations in all). On wrapped faces it decides the answer (section 7).

**Validation** [measured; `sh research/audit/blastskin/run.sh check`, output in `blastskin/validate_out.txt`; then
`validate.py darts`, `validate.py slab`]. (1) Coins off: `sk` = `reference/oracle.py` on every cell, 4 hulls × 1,200
generations, R = 9, 11, 13; a swapped neighbour entry fails at generation 2. (2) Coins on: `sk` = a slow reference
that steps with `oracle.step` and then overwrites N, built there from the definition, with U < T from a
re-implementation of the generator that assembles U as an integer; ten regions (R = 9, 11, 13; columns A and B; d =
1 … 6, among them the 114 cells of B13_d4, the 36 of B13_d5 and the six of B13_d6), 120 to 300 generations, every cell; thresholds + 64, coins before the step, and two cells of N swapped each
fail by generation 5. (3) The coins' frequencies against T/2¹⁶ (max |z| 2.9 over 366 cells), successive draws and
neighbouring hulls uncorrelated; the same against bias + 0.01 fails (|z| ≥ 18). (4) Exposure, the eight death
counts, ties, young lives, dips, descents to one cell, those cut short, and the population sum are recounted in Python
from a dump of every hull's watched population and empty-face mask and equal the program's line number for number
(gump, two skins, and the watched-face-only mode; R = 9, 30,000 generations × 512 hulls); the bit-sliced population
counter equals the per-cell counts. (5) The darts mode and the wrapped-face vessels against the oracle likewise
(the wrapped faces on a covering cubic torus, with and without coins).

## 1. Gump, the controls [measured]

| vessel | here (τ₈) | deaths | theirs |
|---|---|---:|---|
| 45-cell hull [gump_R9] | 9.8202 ± 0.0004 | 6,121,470 | 9.8177 ± 0.0036; referee 9.8190 ± 0.0026 |
| 63-cell hull [gump_R11] | 13.6337 ± 0.0021 | 235,344 | 13.633 ± 0.001 (the project's) |
| 84-cell hull [gump_R13] | 18.131 ± 0.010 | 9,845 | 18.141 ± 0.005 (the project's) |

At 84 cells three programs give gump: this directory's `sk` (18.131 ± 0.010, 9,845 deaths, seeds χ²
1.1 on 3); `nb.c` of the earlier audit (`research/audit/blastnoisy/data/brute/*b13_M0_s13*.txt`, five rows of
2026-11-18, 12,244 deaths: 18.137 ± 0.009); and the project's 18.141 ± 0.005 (the lead's `fd.c`). The first two
pooled are the "independent control", 18.1343 ± 0.0067: nothing in it comes from the session under review or from the
anchor. Its weighted mean with the third is **18.1386 ± 0.0040**, "the anchor", the control of every 84-cell Δ below; the Δ
against the independent control is given beside it. Seeds at the smaller sizes: χ² 2.3 on 2 (45 cells),
0.9 on 1 (63).

## 2. Their rows at 45 and 63 cells, rebuilt [measured]

| row | 45 cells: Δ (deaths) | theirs / referee | 63 cells: Δ (deaths) | theirs / referee |
|---|---|---|---|---|
| A, d = 1 [A9_d1, A11_d1] | +0.5640 ± 0.0034 (88,614) | +0.564 ± 0.009 | +1.202 ± 0.019 (2,950) | +1.186 ± 0.037 |
| A, d = 2 [A9_d2, A11_d2] | +0.3433 ± 0.0030 (110,278) | +0.342 ± 0.008 | +0.703 ± 0.014 (4,860) | +0.694 ± 0.029 |
| A, d = 3 [A9_d3, A11_d3] | +0.1633 ± 0.0028 (131,701) | +0.169 ± 0.008 / +0.169 ± 0.005 | +0.3102 ± 0.0086 (14,389) | +0.295 ± 0.023 / +0.311 ± 0.024 |
| 8, d = 3 [S9_d3, S11_d3] | +0.1665 ± 0.0011 (1,050,403) | (= A, d = 3) | +0.3181 ± 0.0047 (57,105) | (= A, d = 3) |
| **A, d = 4** [A9_d4, A11_d4] | **+0.0009 ± 0.0013** (617,280) | +0.004 ± 0.007 / +0.007 ± 0.004 | **+0.0205 ± 0.0055** (38,444) | +0.016 ± 0.012 / +0.013 ± 0.018 |
| **8, d = 4** [B9_d4, B11_d4] | **+0.0031 ± 0.0006** (6,103,962) | −0.006 ± 0.007 | **+0.0222 ± 0.0028** (268,551) | +0.016 ± 0.020 |
| A, d = 5 [A11_d5] | (no such region) | | +0.0076 ± 0.0075 (19,470) | +0.027 ± 0.021 |
| 8, d = 5 [B11_d5] | (no such region) | | +0.0033 ± 0.0036 (117,280) | −0.012 ± 0.020 |

- Every one of their rows is reproduced within its own error. Seeds: A9_d4 χ² 5.6 on 2, B9_d4 0.2 on 2,
  A11_d4 0.5 on 1, B11_d4 0.0 on 1.
- **At d = 4 the excess is not zero** [measured]. With eight faces counted, the 45-cell hull reads +0.0031 ± 0.0006
  (the watched face alone in the same rows: +0.0030 ± 0.0012) and the 63-cell hull +0.0222 ± 0.0028. In column A, 63 cells:
  +0.0205 ± 0.0055. Their own three values at 63 cells (+0.016 ± 0.012, +0.013 ± 0.018, +0.016 ± 0.020) were this excess,
  unresolved; "+0.003 ± 0.004 over eight rows" pooled it with the 45-cell rows, where it is about seven times smaller. At 45
  cells column A reads +0.0009 ± 0.0013: consistent with the eight-face value and with zero. Against the project's 63-cell
  control (13.633 ± 0.001) instead of this directory's, the two 63-cell rows read +0.0229 ± 0.0022 and +0.0212 ± 0.0052.
- At 45 cells the eight-face row replaces only the **six cells at the centre of the hull**, and still lengthens every
  face's life by 0.3% (five standard errors).

## 3. 84 cells [measured; new]

| row | cells replaced (of 1,386) | deaths | ln τ | Δ against the anchor | Δ against the independent control |
|---|---:|---:|---|---|---|
| gump, this directory [gump_R13] | 0 | 9,845 | 18.131 ± 0.010 | | |
| 8, d = 3 [S13_d3] | 264 | 1,371 | 18.599 ± 0.027 | +0.460 ± 0.027 | +0.465 ± 0.028 |
| **8, d = 4** [B13_d4] | 114 | 9,240 | 18.195 ± 0.010 | **+0.056 ± 0.011** | +0.061 ± 0.012 |
| **8, d = 5** [B13_d5] | 36 | 9,419 | 18.176 ± 0.010 | **+0.037 ± 0.011** | +0.041 ± 0.012 |
| 8, d = 6 [B13_d6] | 6 | 9,495 | 18.168 ± 0.010 | +0.029 ± 0.011 | +0.033 ± 0.012 |
| **A, d = 4** [A13_d4] | 234 | 2,004 | 18.155 ± 0.022 | **+0.016 ± 0.023** | +0.020 ± 0.023 |

Seeds: B13_d4 χ² 0.9 on 2, B13_d5 0.4 on 2, B13_d6 1.5 on 2, A13_d4 1.6 on 2, gump
1.1 on 3. The eight faces' death counts against their mean, χ² on 7: 12.0 (gump), 13.7 (S13_d3),
3.4 (B13_d4), 9.5 (B13_d5), 7.1 (B13_d6); at 63 cells 3.1 (gump), 15.0
(S11_d3), 8.5 (B11_d4), 6.5 (B11_d5); at 45 cells 3.5, 6.1, 5.4. `settled` and
`frozen` are 0 in all of them. Hazard by the hull's age: section 6.2.

**Reading of the 84-cell rows** [measured]:

- **The claim's own column, A at d = 4: +0.016 ± 0.023** (+0.020 ± 0.023 against the independent control; 2,004
  deaths of the watched face in 300 M generations). Zero lies within one error of it and the eight-face
  value within two: the ± 0.03 asked for is met and does not decide.
- **Eight faces, four real layers: +0.056 ± 0.011** (+0.061 ± 0.012 against the independent control,
  +0.063 ± 0.014 against this directory's own gump rows alone; 9,240 deaths). **Not gump's lifetime.**
- **Five real layers: +0.037 ± 0.011** (+0.041 ± 0.012; +0.044 ± 0.014 against this directory's gump alone).
  **Six: +0.029 ± 0.011** (+0.033 ± 0.012; +0.036 ± 0.014), and six real layers under every face means that only
  the six faces of the central cube are coins. Differences between coin rows, no control entering: four layers
  minus five +0.019 ± 0.015, five minus six +0.008 ± 0.015, four minus six +0.027 ± 0.015. The pool of
  five and six reads 18.1717 ± 0.0073 (18,914 deaths): +0.0331 ± 0.0083 above the anchor, +0.0374 ± 0.0099 above the
  independent control.
- Plainly: **at 84 cells a fifth real layer is not enough at the 3% level, nor is a sixth**. Both rows sit above
  every control: the five-layer row 3.4 errors from the anchor, the six-layer row 2.6, the two
  together 4.0. The excess falls with depth more slowly than at 63 cells, where the fifth layer already gives +0.0033 ± 0.0036 (four layers
  there minus five: +0.0189 ± 0.0035, no control entering).
- What could make this wrong: the three controls (this chain's gump 18.131 ± 0.010, `nb.c` 18.137 ± 0.009, the
  project's 18.141 ± 0.005) are three programs and agree; the coin rows and the gump rows of this directory are
  one binary and one protocol and differ only by the coins (the guards never fired in either); the chain with coins
  is bit-exact against the slow reference at this size. What remains is chance, at the sizes just given.
  [Conjectured, not tested: a bath cannot fall quiet or hold a pattern, and the larger the hull the more its own
  centre can do that a coin cannot. Nothing here looks at what the centre of the gump hull does before a death.]

**The three sizes** [measured]. Δ with d real layers under every face (eight faces counted):

| real layers under every face | 45 cells | 63 cells | 84 cells |
|---|---|---|---|
| 3 | +0.1665 ± 0.0011 | +0.3181 ± 0.0047 | +0.460 ± 0.027 |
| 4 | +0.0031 ± 0.0006 | +0.0222 ± 0.0028 | +0.056 ± 0.011 |
| 5 | (no cell left) | +0.0033 ± 0.0036 | +0.037 ± 0.011 |
| 6 | | (no cell left) | +0.029 ± 0.011 |
| cells replaced at 3 / 4 / 5 / 6 layers | 36 / 6 / 0 | 114 / 36 / 6 | 264 / 114 / 36 / 6 |
| column A, d = 4 (their main column) | +0.0009 ± 0.0013 | +0.0205 ± 0.0055 | +0.016 ± 0.023 |

- **Four layers are not a threshold, and a growing excess is seen**: at four layers the excess is +0.0031 ± 0.0006,
  +0.0222 ± 0.0028, +0.056 ± 0.011: a factor 7 ± 2 from 45 to 63 cells and 2.5 ± 0.6 from 63 to 84.
  The step from 45 to 63 cells is also there in column A; the step from 63 to 84 is carried by the eight-face rows
  (column A at 84 cells has a fifth of their deaths and is compatible with both sizes' values).
- **From three layers to four the fall is steep at every size**: a factor 53 ± 10 (45 cells),
  14 ± 2 (63), 8 ± 2 (84). **Beyond four layers there is a tail that lengthens with the
  face**: at 63 cells the fifth layer takes the excess to +0.0033 ± 0.0036; at 84 cells the fifth leaves +0.037 ± 0.011 and
  the sixth +0.029 ± 0.011.
- Per replaced cell the eight-face excess is 5.2 ± 1.0, 6.2 ± 0.8, 4.9 ± 1.0 × 10⁻⁴ at four layers (6, 36,
  114 cells), 5.6 ± 6.0 and 10.3 ± 3.1 × 10⁻⁴ at five (6, 36 cells), 48.5 ± 18.4 × 10⁻⁴ at six (6 cells):
  about 5 × 10⁻⁴ a cell everywhere except the six central cells of the 84-cell hull, which read ten times that
  (2.4 errors away) [measured; no law is claimed].

## 4. The coins' bias at d = 4 [measured]

| column A, d = 4, 45 cells (27 coins) | Δ | deaths | against the row at gump's density |
|---|---|---:|---|
| gump's density (0.4145 to 0.4168) [A9_d4] | +0.0009 ± 0.0013 | 617,280 | |
| every bias − 0.01 [A9_d4m] | +0.0002 ± 0.0026 | 154,441 | -0.0007 ± 0.0028 |
| every bias + 0.01 [A9_d4p] | +0.0054 ± 0.0026 | 153,605 | +0.0045 ± 0.0029 |
| every bias − 0.05 [A9_d4m5] | -0.0080 ± 0.0026 | 155,719 | -0.0089 ± 0.0028 |
| every bias + 0.05 [A9_d4p5] | +0.0061 ± 0.0026 | 153,450 | +0.0052 ± 0.0029 |
| fair coins, 0.5 [A9_d4f] | +0.0077 ± 0.0026 | 153,124 | +0.0067 ± 0.0029 |

Their claim stands: ± 0.01 in the bath's density moves nothing resolved (their +0.003 and +0.001 ± 0.004). The
density is not irrelevant: 0.05 less shortens the life by 0.9% (three errors), 0.05 more and fair coins lengthen it
by 0.5 to 0.7% (two errors each); between the two ± 0.05 rows the slope is 0.14 ± 0.04 in ln τ per unit of bias,
so the ± 0.01 rows could not have shown it (± 0.0014 expected). One seed each, 45 cells only; not run at 63 or 84
cells, where the excess to be explained is larger.

## 5. The way of dying at d = 4 [measured]

P₁ in their convention (descents of the watched face from ≥ H to ≤ 1 cell that end in its death; H = 11, 16, 21;
descents cut short by another face's death are counted as survivals, which is what their `REC` line does and what
reproduces their 0.7717; with those left out gump reads 0.7774 ± 0.0004 at 45 cells).

| | P₁ | gump | d ln dips | d ln deadliness |
|---|---|---|---|---|
| 45 cells, A, d = 4 | 0.7718 ± 0.0005 | 0.7717 ± 0.0004 | +0.0044 | -0.0043 |
| 45 cells, 8, d = 4 (face 0) | 0.7716 ± 0.0004 | | +0.0018 | -0.0038 |
| 63 cells, A, d = 4 | 0.7683 ± 0.0019 | 0.7742 ± 0.0021 | +0.0012 | -0.0267 |
| 63 cells, 8, d = 4 (face 0) | 0.7702 ± 0.0020 | | +0.0003 | -0.0285 |
| 84 cells, 8, d = 4 (face 0) | 0.7818 ± 0.0108 | 0.7755 ± 0.0105 | -0.0012 | -0.0689 |

At 45 cells death from one cell is gump's to 0.001: that part of the claim stands. The referee's finding (dips 0.46%
more frequent at 45 cells, each less deadly) is reproduced (+0.0044, -0.0043). At 63 cells P₁ is lower
than gump's by 0.006 ± 0.003 (A) and 0.004 ± 0.003 (8): two errors and one, not resolved. The 63-cell excess of
section 2 sits in the deadliness of a dip (2 to 3% less deadly, as frequent), as the d = 3 excess does. At 84 cells the dips are
as frequent as gump's to 0.2% in every coin row and the mean population of the face is the same to 0.01 cell
(42.44, 42.45, 42.45 against 42.45): whatever lengthens the life there does not show in
the face's ordinary statistics. The deadliness column of the 84-cell row (-0.0689 ± 0.04, on 1,226 gump deaths of
face 0) is the Δ itself seen through one face, and no more precise.

## 6. Attacks on the agreement at d = 4

1. **A death is the same event in every chain** [proved]. A dead cell of a face layer has 6 neighbours in its own
   layer, 2 at depth 1 and 1 at depth 2 (T1; the other three lie outside the hull). With the face empty at most 3 are
   alive and birth needs 4. So an empty face stays empty whatever the cells under it do, coins included: "the first
   generation with the face empty" cannot be undone by the bath, and is timed alike in gump and in a skin chain.
2. **Burn-in** [measured]. The hazard by the hull's age is flat from age 200 on in the 45- and 63-cell rows
   (`collect.py`, second table; ratio to the pooled rate, here in the first four bins: from 200, 1,000, 3,000 and
   10,000 generations). 45-cell gump: 1.000 ± 0.001, 1.000 ± 0.001, 1.000 ± 0.001, 1.000 ± 0.003; B9_d4: 1.000 ± 0.001, 1.000 ± 0.001, 1.000 ± 0.001, 0.997 ± 0.003. 63-cell gump: 0.982 ± 0.024, 1.016 ± 0.015, 1.000 ± 0.008, 1.003 ± 0.005; B11_d4:
   0.990 ± 0.022, 1.003 ± 0.014, 0.996 ± 0.008, 1.004 ± 0.005. At 84 cells there are deaths enough only from 10⁴ generations on (bins from 10⁴, 3 × 10⁴, 10⁵,
   3 × 10⁵), and the first bin is high in gump and in the six-cell row alike (gump: 1.342 ± 0.171, 0.850 ± 0.115, 1.020 ± 0.063, 0.959 ± 0.036; B13_d6:
   1.456 ± 0.174, 1.155 ± 0.105, 1.112 ± 0.064, 0.998 ± 0.037): young 84-cell hulls may die a little more often for longer than 200 generations. The oldest bin
   (3 × 10⁷ and more) is about one error low in most 84-cell rows, gump included. Both are the same in the control
   and the coin rows and touch a few per cent of the exposure, so they move no Δ here; not followed up.
3. **The other seven faces** [measured]. In column A they keep three real layers, live longer and end fewer lives:
   each of them ends 0.879, 0.786, 0.677 lives for one ended by the watched face (45, 63, 84
   cells; 1.000 in gump). A life ended by another face cuts short 0.74% of the watched face's descents to one
   cell in 45-cell gump, 0.64% in column A at d = 4 and 0.71% in the eight-face row; a cut descent
   counts as a survival where 78% of the uncut ones end in death, so column A's Δ at 45 cells carries a bias of
   about −0.0007 from the protocol alone [estimated from these counts]; at 63 cells the cut share is 0.04%
   and the bias nil. The eight-face rows have gump's protocol exactly, every face equivalent, and are the cleaner
   test. Column A minus the eight-face row at d = 4: -0.0022 ± 0.0013, -0.0017 ± 0.0055, -0.040 ± 0.025 (45, 63, 84
   cells): column A, which replaces more cells, never reads higher. Not explained here; no difference reaches two
   errors.
4. **Settled or periodic states** [measured]. None on any hull, with or without coins (section "The chain"), and no
   hull row shows a deficit of deaths at old ages. On wrapped faces: section 7.
5. **The coins' own correlation with the face** [by construction, and checked]. A cell of N never runs the rule; it
   is redrawn from a generator that reads nothing of the state; validation (2) checks every cell of N against that
   definition, and (3) the frequencies and two kinds of correlation.
6. **What "d = 4" replaces** [counted]. Very little: column A replaces 27 of 510 cells (45-cell hull), 96 of 876,
   234 of 1,386; column B 6, 36, 114. Of the cells at depth ≥ 4 under the watched face of the 63-cell hull, 96 of 600
   are coins in column A; the other 504 are real because they lie within three layers of another face. The d = 4
   rows therefore test whether **the core of the hull** can be a memoryless bath, not whether everything below a
   face's third layer can.
7. **The rim taken away** [measured; 45 cells unless said]. Coins at depth ≥ 4 under the watched face and ≥ DO under
   the other seven, each coin at its own cell's gump density (orbit key), the standard protocol:

   | real layers kept under the other seven faces | Δ of the watched face |
   |---|---|
   | 3 (column A) [A9_d4] | +0.0009 ± 0.0013 |
   | 2 [W9_d4_do2] | +0.0216 ± 0.0026 |
   | 1: the other faces alone over coins [W9_d4_do1] | +0.0542 ± 0.0026 |
   | the same with five real layers under the watched face [W9_d5_do1] | +0.0060 ± 0.0025 |

   And the claim's reading taken literally, **the watched face and d − 1 layers under it real, every other cell of
   the hull a fresh coin at its own gump density, only the watched face looked at** ("F" rows; `SK_ONLY0=1`):

   | F, real layers | 45 cells | 63 cells |
   |---|---|---|
   | 3 [F9_d3] | +0.8692 ± 0.0038 | |
   | 4 [F9_d4, F11_d4] | +0.0477 ± 0.0026 | +0.0880 ± 0.0077 |
   | 5 [F9_d5, F11_d5] | +0.0086 ± 0.0025 | +0.0235 ± 0.0075 |

   **A face and three layers under it over a memoryless bath does not have gump's lifetime**: it lives 5% (45 cells)
   and 9% (63 cells) longer, as soon as the bath also replaces what lies beside and beyond the face's own rim. The
   chain that does come close is the hull with four layers kept under **all eight** faces: one object for the hull,
   not one for each face. (The F chain has no other face to end a life; the DO = 1 row, which has, gives the same
   excess, so the protocol is not what makes it.)

## 7. The wrapped face: the agreement at 45 cells is an artefact [measured]

Their check on wrapped faces (8-layer slab tori (1,4),(0,15) and (1,4),(0,21); the face and L − 1 layers real, layers
≥ L coins at gump's density of each layer, only the face looked at; gump: a life ends when either face is empty) reads
+0.003 ± 0.005 (45 cells) and +0.029 ± 0.023 (63 cells) at L = 4. Rebuilt here (`validate.py slab`: bit-exact
against the oracle on a covering torus):

| | here, settled and frozen hulls replaced | here, as they ran it (no guard, 10⁶ generations) | theirs |
|---|---|---|---|
| 45 cells, gump: ln τ | 9.2637 ± 0.0009 (1,148 settled hulls replaced) | 9.3460 ± 0.0024 | 9.3524 ± 0.0024 |
| … mean face population | 22.95 | 21.52 | 21.4 |
| … density of layers 2 … 5 | 0.4037, 0.4132, 0.4132, 0.4036 | 0.3738, 0.3791, 0.3796, 0.3735 | 0.3725, 0.3781, 0.3779, 0.3728 |
| 45 cells, L = 3: Δ | +0.2158 ± 0.0023 | +0.1502 ± 0.0057 | +0.150 ± 0.006 |
| **45 cells, L = 4: Δ** | **+0.0633 ± 0.0017** | -0.0091 ± 0.0053 | +0.003 ± 0.005 |
| 45 cells, L = 5: Δ | +0.0232 ± 0.0016 | -0.0017 ± 0.0053 | −0.016 ± 0.005 |
| 45 cells, L = 6, L = 7: Δ | +0.0202 ± 0.0016, +0.0116 ± 0.0016 | | |
| 63 cells, gump: ln τ | 13.1635 ± 0.0040 (6 settled) | | 13.159 ± 0.013 |
| **63 cells, L = 4: Δ** | **+0.0559 ± 0.0070** | | +0.029 ± 0.023 |
| 63 cells, L = 5: Δ | -0.0023 ± 0.0069 | | −0.002 ± 0.023 |

- **`slab.c` has no guard against settled hulls** [read: no such code in it; measured: the column in the middle].
  On the 45-cell slab a hull settles (three dead layers cut a face off, T3, and the face freezes in a still life or
  an oscillator) about once in a thousand deaths; unreplaced, such hulls run for ever, and after 10⁶ generations
  they hold about 8% of the exposure. That reproduces their gump reference (9.346 here against 9.352), their mean
  population (21.5 against 21.4; with the guard 22.95, which is the "22.7 against 21.4, not understood" of their
  README: 22.7 is the healthy value) and their layer densities, which are 8% low and were then used as the coins'
  biases. Run their way, this chain reproduces their three wrapped Δ within two errors; the unguarded numbers depend
  on the length of the run.
- With settled and frozen hulls replaced, **four real layers on the wrapped 45-cell face give +0.0633 ± 0.0017**, not
  +0.003; on the wrapped 63-cell face +0.0559 ± 0.0070 (their +0.029 ± 0.023 is 1.1 errors away and was not an artefact:
  only 6 hulls settled there).
- A caution on the wrapped rows themselves: the slab has only eight layers, and in the coin chain the far face is a
  layer of coins and ends no life. With the face and six layers real and only the far face replaced (L = 7) the
  45-cell row still reads +0.0116 ± 0.0016, so about 0.01 to 0.02 of each wrapped Δ is that, not the skin. Four layers
  remain 0.04 to 0.05 above it at 45 cells.
- With coins a frozen face must be looked for on the face itself (a face behind three dead layers of its own stays
  frozen while the real layers beneath it flicker with the coins): `sk.c` compares the watched face with itself 840
  and 792 generations before. The rows T45_L4_kept and T45_L5_kept (12 M generations with frozen hulls kept) read
  +0.2157 ± 0.0017 and +0.5087 ± 0.0019, to show the size of what an unguarded longer run does.

## 8. The density control [measured]

Darts at ε = 1/4 (M = 256 on B = 1,024; `validate.py darts`) from depth 1 under the watched face and 3 under the
others, 63 cells, Δ against this directory's gump:

| coins | here | theirs | their referee |
|---|---|---|---|
| fair [D11_fair] | +0.678 ± 0.016 (3,736 deaths) | +0.678 ± 0.016 | +0.653 ± 0.020 |
| at each replaced layer's mean density [D11_mean] | +0.535 ± 0.015 (4,309 deaths) | +0.532 ± 0.011 | +0.535 ± 0.026 |

**Both rows are reproduced within their errors: the claim stands** [measured]. Fair coins minus coins at the layers'
mean density: +0.143 ± 0.022 here (theirs +0.146 ± 0.019, their referee's +0.118 ± 0.033). Matching the
density of the darts' coins removes a fifth of the excess; four fifths of it is not the density. One seed each; the
darts mode is validated against the slow reference (`validate.py darts`) but its ε was not varied, and the "matched"
biases are this directory's densities (0.4301, 0.4094, 0.4149, … by depth under the watched face), not theirs.

## What weakens the reading, in one place

- "Four real layers give gump's rate" is true to 0.3% at 45 cells. At 63 cells there is an excess of 2%
  (+0.0222 ± 0.0028; +0.0189 ± 0.0035 against the five-layer row with no control entering): their own +0.016 ± 0.012
  was it. At 84 cells the eight-face chain is +0.056 ± 0.011 off [measured].
- At 84 cells a fifth and a sixth real layer do not restore gump's lifetime either (+0.037 ± 0.011, +0.029 ± 0.011;
  4.0 errors pooled).
  The depth needed for a given accuracy grows with the face, and for the faces the blast report cares about (108
  and 135 cells) a four-layer skin is not shown to be gump; the trend says it is not [conjectured].
- "A finite Markov chain for each face" is not what was measured. The chain that agrees at 45 and 63 cells keeps
  four layers under every face of the hull and replaces only its core; with the rim in the bath as well the excess
  is 5 to 9% [measured].
- The wrapped face does not corroborate it: the agreement at 45 cells came from settled hulls in the reference
  [measured].
- Column A, the claim's own, is the weaker instrument: one face's deaths, seven other faces that are a different
  chain, and at 45 cells a protocol bias of about −0.0007 (section 6.3). At 84 cells it reads +0.016 ± 0.023.
- What stands: three real layers are not enough at any size (+0.16 to +0.46); the fall from three layers to four
  is steep; the bath's density within ± 0.01 does not matter at four layers; at 45 cells the way of dying is
  gump's; the density control.

Bearing on the owner's note on isolation (`docs/OWNER-JOURNAL.md`, "The isolation": "with the coins six layers down
nothing is left", measured at 63 cells). At 63 cells this review agrees: the six central cells as coins change
nothing (+0.0033 ± 0.0036). At 45 cells the same six cells, four layers down, lengthen every face's life by 0.3% (five
errors). At 84 cells the rows here read +0.029 ± 0.011 with six coins six layers under every face and +0.037 ± 0.011 with 36
coins five layers down (2.6 and 3.4 errors from zero, 4.0 pooled): on the larger hull the
faces are not quite deaf to the centre. New, from one program, not explained; CLAIMS X4 has +0.027 ± 0.038 at the
same size with coins under one face, which neither confirms nor contradicts it.

## Proposed wording for the record

For the lead to use or change; every number is this review's (rows named in the sections above).

- [measured] On the closed hull with every cell at depth ≥ d under **every** face replaced each generation by a
  fresh coin at gump's own density (eight faces counted), ln τ exceeds gump's by +0.1665 ± 0.0011, +0.3181 ± 0.0047, +0.460 ± 0.027
  at d = 3 (45, 63, 84 cells); +0.0031 ± 0.0006, +0.0222 ± 0.0028, +0.056 ± 0.011 at d = 4; +0.0033 ± 0.0036, +0.037 ± 0.011 at d = 5
  (63, 84 cells); +0.029 ± 0.011 at d = 6 (84 cells, six coins). In the author's column A (one face watched, three real
  layers under the other seven) d = 4 reads +0.0009 ± 0.0013, +0.0205 ± 0.0055, +0.016 ± 0.023.
- [measured] Correction to "d = 4 has gump's lifetime": four real layers are not a threshold. What they leave
  grows with the face (0.3%, 2%, 6%), the author's +0.016 ± 0.012 at 63 cells was that excess, and at 84 cells a
  fifth and a sixth layer still leave 3 to 4% (one program, 3.4 and 2.6 errors, 4.0 pooled;
  to be repeated by a second program before it is leaned on).
- [measured] Correction to "a finite Markov chain for each face": the chain that comes close keeps four layers
  under all eight faces and replaces only the core of the hull. The watched face with three layers under it and
  every other cell a coin lives +0.0477 ± 0.0026 (45 cells) and +0.0880 ± 0.0077 (63 cells) longer than gump's.
- [measured] The wrapped-face corroboration does not hold: `slab.c` keeps settled hulls, which never die; with
  them replaced the wrapped face with four real layers reads +0.0633 ± 0.0017 (45 cells) and +0.0559 ± 0.0070 (63 cells), of
  which about 0.01 to 0.02 belongs to the far face of the eight-layer slab.
- [measured] Stands as claimed: d = 1, 2, 3 at 45 and 63 cells; gump's density by depth; a shift of ± 0.01 in the
  coins' bias at d = 4 (45 cells); death from one cell at 45 cells (0.7718 ± 0.0005 against 0.7717 ± 0.0004); the density
  control (fair +0.678 ± 0.016, matched +0.535 ± 0.015).
- Not known, and nothing here tests it: why the excess outlasts the fourth layer on the larger hull.

## Not checked

- Faces above 84 cells. Column A at d = 5 on the 84-cell hull (the eight-face rows were run instead: eight times
  the deaths; column A to ± 0.03 there needs about 3 × 10⁸ generations, 90 core-minutes). The F rows at 84 cells.
  The bias shifts at 63 and 84 cells. The far-face floor of the 63-cell slab (L = 7).
- Seed against seed: only the rows with two or more seeds (gump at each size, A9_d4, B9_d4, A11_d4, B11_d4, and
  the 84-cell rows except S13_d3) have that check; every other row is one seed.
- **Why the 84-cell coin rows at five and six layers still sit above gump, if they do.** Not looked at: what the
  centre of the gump hull does before a death; a single coin cell; coins with memory; a second binary for the coin rows at this size (the
  coin chain is validated bit for bit on these very regions for 200 to 300 generations of four hulls, and the life
  bookkeeping by recount at 45 cells only). What would settle it: the 84-cell rows at five and six layers again
  from another program (`nb.c` or `nzd.c` with ε = 1 on the central 36 and 6 cells), about 2 × 10⁸ generations
  each, and one hull size up (108 cells).
- Whether the excess at four layers keeps growing beyond 84 cells.
- Coins at face-conditioned densities; darts (ε < 1) from depth 4.
- The wrapped faces beyond the two tori and the rows shown; a thicker slab, which would remove the far-face floor;
  their excursion statistics on the wrapped face; their `slab.c` was read only for its protocol and never run.
- Their other rows (the 0.385 coincidence, the 84-cell row on coins alone, clustering): not touched.
- `nzd.c` and `rd.c` were not read beyond `nzd.c`'s header comment and not run; the agreement is of numbers.
- The settled-hull guard cannot see a frozen face whose period divides neither 840 nor 792 (13, 16, 17, …); no 45-
  or 63-cell row shows the deficit of deaths at old ages that such hulls would leave. At 84 cells the oldest bin
  (3 × 10⁷ generations and more) is about one error low in five rows of six, gump included (section 6.2): not
  followed up.
- Errors are counting errors only; the densities used as biases carry no error bar (correlated samples; the shifts of
  section 4 bound what that can do).
- `rows.txt` was checked line by line against the `all` list of `run.sh` (`checkrows.py`: vessel, region, seed,
  generations, options; no run recorded twice). The files under `research/scratch/audit_skin/out` are not kept.

## Reproduce

```sh
sh research/audit/blastskin/run.sh check            # validate.py: 2 minutes on one core, ends VALIDATION PASSED
python3 research/audit/blastskin/validate.py darts  # the darts mode, 5 s;   validate.py slab: the wrapped faces, 25 s
sh research/audit/blastskin/run.sh table            # collect.py: every number above from rows.txt, under 1 s
python3 research/audit/blastskin/fill.py            # this file again from review.tmpl.md and rows.txt, under 1 s
python3 research/audit/blastskin/checkrows.py       # rows.txt against the list below: nothing else, nothing twice
sh research/audit/blastskin/run.sh all              # every row as it was run (tag, vessel, region, seed, generations):
                                                    # about 11 core-hours; each line of the list stands alone
# One headline number without touching rows.txt (ROWS sends the line elsewhere; new seeds):
C=research/scratch/audit_skin/chk.txt
ROWS=$C sh research/audit/blastskin/run.sh row B11_d4 11 4 4 21204 24000000 --key orbit   # 3.5 minutes, one core
ROWS=$C sh research/audit/blastskin/run.sh row B11_d5 11 5 5 21205 24000000 --key orbit   # 3.5 minutes
python3 research/audit/blastskin/collect.py $C      # the two starred ln tau: four layers minus five, +0.019 +- 0.004 expected
#   45 cells (1 minute each):  row B9_d4 9 4 4 <seed> 12000000 --key orbit  against  row gump_R9 9 0 0 <seed> 12000000
#   84 cells (12 minutes a seed, +- 0.018 a seed):  row B13_d6 13 6 6 <seed> 60000000 --key orbit
#   speeds on this machine (one core, AVX-512, 512 hulls a step): 45 cells 5 us, 63 cells 8 us, 84 cells 12 us a
#   generation (18 us with the 234 coins of column A)
#   do not edit run.sh while one of its rows is running: sh reads the file as it goes (write a new file and mv it)
```
