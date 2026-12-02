# research/blast/ffs2: a second, independent code for the skin chain; falls, coins, importance sampling

Agents `ffs2` (04:14–05:45 UTC, Part B) and its successor (05:38–11:05 UTC, Part A), 2026-12-02. `rs.c` is written
from `reference/oracle.py` and `research/blast/ref-density/rd.c` only (no code or README of `research/blast/ffs/` or
`density/nzd.c` read before Part A's numbers were committed).

**Where it stands (successor).** The final source passes the 1,000-generation oracle validation. The claim handed to
me ("a death starts with a one-generation fall made by the coins of 3–4 generations earlier on a state with no
warning; the size dependence is all in how often falls happen") was tested with my own definitions and then with the
other code's. What holds: deaths contain a large one-generation drop (16.9 cells, 35.9 → 19.0 at 63 cells), the
layers beneath fall with it, and P(death | first passage to ≤ L) is size-independent for L ≤ 5 cells. What does not
hold, at 45, 63 and 84 cells: the state warns 4–6 generations ahead (redrawing the coins from 4 generations before a
fall reproduces it 41–105 times more often than a typical state falls); the coins before falls and deaths are
ordinary (within 0.06 binomial sd at every depth and lag) and a fall's own coins replayed on other living states do
nothing (ratio 1.01 ± 0.04, 0.95 ± 0.07, 1.09 ± 0.19): no class of coin patterns triggers a fall, so it has no
price in nats. Deeper skins move the decision later (lag of 50% reproduction 2.9, 3.5, 4.3 at d = 4, 5, 6) at equal
lifetime: the lag says where the noise enters, not what gump does. **The coin law has almost no leverage on a
face's death** (A7): with the floor beneath four layers dead (a deterministic chain), full, or random at any density,
ln τ moves by ≤ 0.13 at 45 cells, ≈ 0.3 at 63 and ≈ 0.5 at 84 (the floor is worth ≈ 0.010 of the ≈ 0.21 per
cell); so importance sampling over the coins cannot gain (validated unbiased at 45 and 63 cells, gain ≤ 1), and
about 95% of the face's price per cell is a property of the four-layer shell's own deterministic chaos. RESTART at
84 cells: d = 4 18.171 ± 0.014 (two seeds), d = 6 18.146 ± 0.026 (gump 18.141); 108 cells: d = 4 23.441 ± 0.041,
d = 6 23.454 ± 0.062 (gump 23.339; the common excess is probably the estimator's tail, A9). A state-dependent sampler (selection among
coin fields by a forecast) is unbiased and 50–80 times worse than brute force (A9). The other code (`ffs`) agrees
with every number that both measured, item by item, including its own definition of a fall run on this code (A8).

## Files

- `rs.c`: everything (stepper, coins, life protocol, RESTART, forecast importance, validation modes; Part A adds the
  modes `falls`, `is` and `sel`, and the options RS_FATETILT and RS_ENTRY of `falls`). Header and the comments above
  `fallsmode`, `ismode`, `selmode` = usage and definitions.
- `validate.py`: bit-exact comparison with `reference/oracle.py`, gump and skin chain, with negative controls.
- `falls.py`: tables from `rs R falls` output. `iscollect.py`: pools `is`/`sel` replications. `leverage.py`: the coin
  law's leverage (A7). `bias.py`, `collect.py`, `row.sh`: Part B (see there).
- `data/`: `validate_final_1000.txt`, `validate_final_source_a805ff9.txt` (final source), `falls/*.sum` and
  `is/*.sum` (Part A tables), `bias_R*.txt`, Part B's rows (`rows/` also holds the RESTART rows of A7 and A9).
- `PREDICTIONS.md`: blocks 1–2 (Part B, ce2905b), block 3 (Part A, 16573a2, before any Part A result), block 4
  (eb6b005), block 5 (f077ce1).

## Part A (successor): falls, coins, and importance sampling

### A1. Validation of the final source [checked]

`python3 research/blast/ffs2/validate.py BIN 1000` with `BIN` built from the source of commit 16573a2 (stepper,
coins and chain unchanged since; only the modes `falls` and `is` were added after): gump identical to the oracle
for 3 soups × 2 seeds × 1,000 generations at R = 9, 11, 13, 15, 17; skin chain d = 3, 4, 6 identical over 300
generations; all negative controls fail at generation 1. `data/validate_final_1000.txt`. Rerun at 09:09 UTC on the
source with every Part A mode (blob a805ff9 of `rs.c`, unchanged since): passed again,
`data/validate_final_source_a805ff9.txt`. The `falls` mode adds its own exactness check: replaying a fall lane's recorded coins from its recorded state X(t−6) reproduces F(t−5..t)
exactly in all 64 copies (`SELF`, 20 of 20 falls in every run).

### A2. Definitions (frozen in `PREDICTIONS.md` block 3 before any result)

P̄ = gump's mean watched population (21.60, 31.25, 42.45 at 45, 63, 84 cells; `data/dens_R*.txt`). F(t) = watched
population after generation t; X(t) = the real cells; C(t) = the coins read by the step X(t) → X(t+1).
- **Fall at t**: F(t−1) ≥ ⌈P̄⌉ and F(t) ≤ ⌊0.65 P̄⌋ (22 → ≤ 14, 32 → ≤ 20, 43 → ≤ 27), both generations exposure.
- **Redraw at lag k**: 64 copies of X(t−k), k generations with fresh coins; reproduced iff the copy has a fall at t.
- **Replay**: 64 independent living states (other lanes at t, age > 200) driven 6 generations by the fall lane's own
  C(t−6..t−1), the same field in all 64; control: the same 64 states with fresh coins.
- **q(L)** = P(watched death before F returns to ≥ ⌈P̄⌉ | first passage to ≤ L since F was last ≥ ⌈P̄⌉), from 64
  fresh-coin copies of each passage state; the main lane's own outcome (NAT) is a second, independent estimate.
- **The death's fall**: the largest one-generation drop F(s−1) − F(s) in the 25 generations before a watched death.
- [proved] Lag k reproduces with probability 1 for k ≤ ⌊(d−1)/2⌋: a face cell reads depths ≤ 2 only (T1), so F(t)
  is a function of the real cells at depths ≤ 2k at t−k, all real when 2k < d. (Observed: lag 1 at d = 4; lags 1–2 at
  d = 5, 6: exactly 1.0000 in every run.)

### A3. Redraw: the state warns 4–6 generations ahead [measured]

P(fall at t | X(t−k)), mean over 4,000 falls (2,000 at 84 cells), ± se from the scatter over falls; in brackets the
ratio to the unconditional fall rate (falls per exposure lane-generation: 4.69e-3, 1.53e-3, 5.09e-4). A second run
at 63 cells (`falls/f63_d4b.sum`, seed 11042, current source) gives 0.878, 0.433, 0.100, 0.0147, 0.0035.

| cells, d | k = 2 | 3 | 4 | 5 | 6 | file |
|---|---|---|---|---|---|---|
| 45, d = 4 | 0.953 ± 0.002 | 0.582 ± 0.005 | 0.193 ± 0.003 (41) | 0.041 ± 0.001 (8.8) | 0.0111 ± 0.0003 (2.4) | `falls/f45_d4b.sum` (rerun `f45_d4.sum` agrees) |
| 63, d = 4 | 0.888 ± 0.004 | 0.447 ± 0.005 | 0.099 ± 0.002 (65) | 0.0137 ± 0.0004 (9.0) | 0.0039 ± 0.0001 (2.5) | `falls/f63_d4.sum` |
| 84, d = 4 | 0.814 ± 0.006 | 0.340 ± 0.007 | 0.054 ± 0.002 (105) | 0.0056 ± 0.0003 (11) | 0.0011 ± 0.0001 (2.2) | `falls/f84_d4.sum` |
| 45, d = 5 | 1 | 0.829 ± 0.004 | 0.429 ± 0.005 | 0.131 ± 0.002 (28) | 0.029 ± 0.001 (6.2) | `falls/f45_d5.sum` |
| 45, d = 6 | 1 | 0.9997 | 0.773 ± 0.005 | 0.388 ± 0.005 | 0.116 ± 0.002 (25) | `falls/f45_d6.sum` |
| 63, d = 5 | 1 | 0.719 ± 0.005 | 0.276 ± 0.004 | 0.052 ± 0.001 (34) | 0.0081 ± 0.0002 (5.3) | `falls/f63_d5.sum` |
| 63, d = 6 | 1 | 0.972 ± 0.002 | 0.624 ± 0.005 | 0.210 ± 0.004 | 0.036 ± 0.001 (23) | `falls/f63_d6.sum` |

- The lag of 50% reproduction (logit interpolation): 63 cells 2.91, 3.49, 4.28 at d = 4, 5, 6; 45 cells 3.19, 3.85,
  4.73. Deepening the skin by one layer delays the decision by 0.6–0.9 generation; the light cone alone would say
  0 or 1 (d = 4 → 5: 1; 5 → 6: 0), "one depth per generation" would say 1 and 1.
- The memory shortens with the face (lag 3: 0.58, 0.45, 0.34 at 45, 63, 84 cells, d = 4) but the ratio to the
  unconditional rate at lags 5–6 is nearly the same at all three sizes (9–11 and 2.2–2.5).
- Before a fall the real layers swing (d = 4; mean live cells of layers 0–3 at t−6 … t; se ≤ 0.14 cells):

| cells | layer | t−6 | t−5 | t−4 | t−3 | t−2 | t−1 | t | mean |
|---|---|---|---|---|---|---|---|---|---|
| 45 | 0 (face) | 21.11 | 21.01 | 20.99 | 20.62 | 21.25 | 24.86 | 13.16 | 21.59 |
| 45 | 1 | 19.15 | 18.91 | 19.02 | 19.25 | 17.88 | 20.87 | 14.95 | 19.57 |
| 45 | 2 | 24.96 | 24.93 | 24.79 | 25.51 | 23.58 | 26.41 | 22.79 | 25.09 |
| 45 | 3 | 24.88 | 24.78 | 24.54 | 25.19 | 23.82 | 25.30 | 24.06 | 24.87 |
| 63 | 0 | 30.62 | 30.37 | 30.39 | 29.72 | 30.51 | 35.42 | 19.04 | 31.25 |
| 63 | 1 | 27.17 | 26.90 | 27.29 | 27.08 | 25.50 | 29.48 | 21.32 | 27.75 |
| 63 | 2 | 34.17 | 33.94 | 33.99 | 34.68 | 32.27 | 35.96 | 30.87 | 34.32 |
| 63 | 3 | 34.06 | 33.85 | 33.89 | 34.34 | 32.92 | 34.69 | 33.03 | 34.12 |
| 84 | 0 | 41.73 | 41.28 | 41.40 | 40.37 | 41.13 | 47.06 | 25.85 | 42.44 |
| 84 | 1 | 36.69 | 36.06 | 36.40 | 36.52 | 34.41 | 39.15 | 28.98 | 37.22 |
| 84 | 2 | 44.82 | 44.17 | 44.57 | 45.34 | 42.20 | 46.59 | 40.73 | 44.76 |
| 84 | 3 | 44.58 | 44.21 | 44.21 | 45.18 | 43.02 | 45.24 | 43.25 | 44.66 |

  Layers 1–3 are low at t−2, all four high at t−1, and at t the face and layer 1 collapse together. At lags 3–6 the
  face and layer 1 already sit 0.3–2 cells below their means. A fall is the downswing of a swing that runs through
  layers 0–3, with a small deficit of the face and layer 1 visible 4–6 generations ahead; it is not a bolt from
  below. (Layer populations: `falls/f45_d4b.sum`, `f63_d4b.sum`, `f84_d4.sum`; the "mean" column is over all
  exposure lane-generations of the same run.)
- Commands: `S=research/scratch/blast/ffs2; gcc -O3 -march=native -o $S/rsf research/blast/ffs2/rs.c -lm`, then
  `$S/rsf 9 falls 9042 100000 4 $(cat research/blast/ffs2/data/bias_R9.txt) 22 14 0 22 4000 > f45.txt` (45 cells;
  63: `11 falls 11041 500000 4 $(cat …bias_R11.txt) 32 20 14 32 4000`; 84: `13 falls 13041 200000 4 $(cat
  …bias_R13.txt) 43 27 16 43 2000`; d = 5, 6: seeds 9051, 9061, 11051, 11061, 4,000 or 8,000 generations, LFATE 0),
  `python3 research/blast/ffs2/falls.py f45.txt 2,3,4,5,6,8,10,12,14`. The d = 4 runs at 45 and 63 cells and the
  d = 5, 6 runs were made by builds between 16573a2 and the commit of this README (ring of 8 generations, no layer
  or death-fall lines); the current source reproduces them statistically (f45_d4 against f45_d4b above), not bit
  for bit.

### A4. Whose coins? Nobody's in particular [measured]

- Live coins by depth under face 0 at each lag 1–6 before a fall, against their bias: every (lag, depth) mean is
  within 0.06 binomial sd of one fall's draw (45 cells: |z| ≤ 1.7 over 18 cells of the table; 63 cells: largest
  −0.057 sd at lag 4, depth 4, z = −3.6, and +0.038 at lag 3, depths 4–5, z = +2.4; d = 5, 6 and 84 cells likewise).
  No drought, no glut.
- Replaying the fall's own coins C(t−6..t−1) on 64 independent living states: fall rate / the same states' rate
  with fresh coins = 1.01 ± 0.04 (45), 0.95 ± 0.07 (63), 1.09 ± 0.19 (84), 1.01, 1.00, 1.03, 0.99 (d = 5, 6). The
  coins that made a fall do nothing to another state.
- So the triggering coins are a pattern relative to the state, and the class "coins that trigger a fall" has no
  state-independent probability. The prices that do exist, in nats: the fall itself, −ln(rate) = 5.36, 6.48, 7.58
  at 45, 63, 84 cells (0.119, 0.103, 0.090 per face cell; slope 0.062 and 0.052 per cell); the coin sequence given
  the state 6 generations before, −ln P(fall | X(t−6)) = 4.50, 5.55, 6.81 (0.100, 0.088, 0.081 per cell; slope 0.058
  and 0.060 per cell). Both are about 0.06 per cell of slope, a quarter of gump's 0.21–0.23. [measured; errors under
  0.01 nats at 45 and 63 cells, about 0.1 at 84 for the second]

### A5. Falls and death: where the size dependence sits [measured]

- q(L) at 45 and 63 cells, d = 4 (± se over passages; the main lanes' own outcomes agree to 1–2 se everywhere):

| L | 2 | 3 | 4 | 5 | 6 | 8 | 10 | 12 | 14 |
|---|---|---|---|---|---|---|---|---|---|
| 45 | 0.463 ± 0.006 | 0.296 ± 0.004 | 0.187 ± 0.003 | 0.117 ± 0.002 | 0.0728 ± 0.0011 | 0.0287 ± 0.0004 | 0.0118 ± 0.0002 | 0.00523 ± 0.00007 | – |
| 63 | 0.496 ± 0.019 | 0.305 ± 0.013 | 0.189 ± 0.008 | 0.114 ± 0.005 | 0.0647 ± 0.0029 | 0.0229 ± 0.0010 | 0.0085 ± 0.0004 | 0.00312 ± 0.00012 | 0.00121 ± 0.00004 |

  84 cells (200,000 generations, 1 brute death, `falls/f84_d4.sum`; errors are large because few passages carry the
  copies' deaths): q(6) 0.12 ± 0.06, q(8) 0.047 ± 0.023, q(10) 0.013 ± 0.007, q(12) 0.0041 ± 0.0022, q(14)
  0.0014 ± 0.0008, q(16) 0.00055 ± 0.00029; ν(L)q(L) = 2.2e-8 at every L (ln τ ≈ 17.6 ± 0.5 against 18.141).
  Size-independent to the errors for L ≤ 5 cells (45, 63); beyond, ln q(45) − ln q(63) = 0.12, 0.23, 0.33, 0.52 at L = 6, 8,
  10, 12. The identity 1/τ = ν(L) q(L) (ν = first passages per exposure lane-generation) holds at every L
  (45: 5.39–5.42e-5 against brute 5.44e-5; 63: 1.15–1.21e-6 against 1.21e-6) [proved as a counting identity: each
  death has exactly one last first-passage; checked]. So "all the size dependence is in how often falls happen"
  is true for falls to ≤ 5 cells, which are nearly deaths already (q ≥ 0.11), and false for the fall seen at the
  start of a death.
- The death's fall (largest one-generation drop in the last 25 generations): 26.2 → 13.8 (45 cells, 2,475 deaths),
  35.9 → 19.0 (63, 308), on average 10 generations before death (among deaths that have a fall by my definition,
  the last such fall comes a median 6–7 generations before death). Only 44% ± 1% (45) and 39% ± 3% (63) of deaths
  have a fall by my definition in their last 25 generations; mean F before death: 21.5 at lag 25 (P̄ 21.6), 20.3 at
  lag 14, 17.4 at 9, 11.4 at 5 (45 cells). At 45 cells the death's fall is no less predictable than any fall: when
  it is a fall by definition (996 of 2,475 deaths) redraws from 4 generations before reproduce it 0.29 ± 0.01 of the
  time, against 0.19 for all falls; the layers swing the same way (layer 1: 17.8 at s−2, 22.4 at s−1, 11.5 at s).
  `falls/f45_d4b.sum`. At 63 cells (293 deaths, `falls/f63_d4b.sum`) the death's fall, 35.0 → 18.0, when it is a fall
  by definition (105 deaths), is reproduced from lags 2–6 at 0.966, 0.65, 0.18, 0.022, 0.0037 (all falls: 0.878,
  0.433, 0.100, 0.0147, 0.0035); its layer 1 runs 26.0, 25.3, 31.4, 15.6 at s−3 … s (mean 27.75).
- With my fall: ln(rate) changes by −1.12 from 45 to 63 cells while ln τ changes by +3.81; with the fraction of
  deaths that have a fall (0.44, 0.39), P(death within 25 generations | fall) carries 2.8 of the 3.8 nats. With the
  other code's level (first entry to ≤ 0.27 A: ≤ 12 of 45, ≤ 17 of 63; `falls/e45_d4.sum`, `e63_d4.sum`) the entry
  rate changes by −1.08 (1.028e-2 → 3.49e-3). So passages to a fixed FRACTION of the face carry under a third of the
  size dependence, passages to a fixed small NUMBER of cells (≤ 5) carry all of it: counted in population levels,
  the size dependence is paid on the way down from about a third of the face to a handful of cells. (Counted in
  time, the other code finds it acquired 10–25 generations before death, while the mean face is still near its
  mean: which states will make that descent is set early, in their configuration.)

### A6. Importance sampling over the window's coins: unbiased, validated, and useless here [proved; measured]

*Estimator* (`rs R is SEED REPS GENS D BIAS G NX T0 T1 WA WB ALPHA TILT FHI FLO`; comment above `ismode` in `rs.c`).
Main lanes run the plain chain; every G main generations NX starting states x are taken uniformly (with replacement)
among the main lanes of age > 200. Each x is copied into 64 lanes. Each copy draws once a component, Q with
probability α or P; the coins of its generations T0 … T1−1 come from Q (coin c alive w.p. q_c, by depth: TILT) or
from the chain's own law P (p_c); all other coins from P. Weight LR = 1/(1 − α + α L), L = ∏_window (q_c/p_c)^x
((1−q_c)/(1−p_c))^(1−x) over the window coins actually drawn. A copy runs until its life ends (any face empty) or WB
generations. ν̂ = Σ_T S_T (1 − ν_any)^−(T−1) / (N (WB − WA + 1)), S_T = summed LR of copies whose life ends at T ∈
[WA, WB] with the watched face empty (WA ≥ T1), N = copies, ν_any = the main lanes' life-end rate. Fall rate:
Σ_T SF_T (1 − ν_any)^−T / (N (WB − WA + 1)), SF_T = summed LR of falls at T. Errors: scatter of REPS independent
replications (own generator state, own soups, own main lanes); `iscollect.py`.

*Why it is unbiased.* (i) Change of measure [proved]: one generation is X' = Φ(X, C) with Φ deterministic and the
coins C independent of everything before (the chain's definition). Given x, let h ≥ 0 be any function of the whole
coin sequence, and W the window part. The proposal draws W from m = (1−α)P_W + αQ_W (the component is not kept) and
the rest from P, so E_m[h · P_W(W)/m(W)] = Σ_W P_W(W) E_P[h | W] = E_P[h], provided m > 0 wherever P_W > 0 (true:
0 < q_c < 1 and α < 1, or α = 1 with 0 < q_c < 1). P_W/m = 1/(1 − α + αL). With h = 1{life ends at T, watched}:
E[LR·h] = P_x(T_life = T, watched). (ii) Stationarity [proved under one hypothesis]: x is a uniform draw from the
exposure lane-generations of the main lanes; if the law of a counted state is the quasi-stationary law (the
life-end hazard after age 200 is memoryless, the same hypothesis behind discarding 200 generations in every brute
row), then E_x[P_x(T_life = j, watched)] = ν (1 − ν_any)^(j−1) for every j ≥ 1 (sum over j: ν/ν_any, the share of
lives that end by the watched face). Hence E[ν̂] = ν, up to the error of ν_any (relative effect ≤ W·δν_any, under
10⁻⁴ here) and to sampling NX states per time step rather than per counted lane (the number of counted lanes
varies by under 1%). (iii) Each copy's weight is at most 1/(1 − α): never worse than brute force by more than that
factor per copy (defensive mixture). ∎ To be attacked by a referee: that the coin words drawn for Q-lanes and
P-lanes have exactly q_c and p_c (16-bit comparison, as `cointest` checks for p_c), that L uses the same 16-bit
values, and the stationarity hypothesis.

*Validation and leverage [measured]* (d = 4; window = generations 0–5 of each copy, deaths scored at 6–30; 8
replications each; `data/is/is_45_63.sum`; brute: 9.8234 ± 0.0044 (Part B) and 13.633 / 13.659 ± 0.020):

| cells | α | tilt (q by depth) | ln τ | deaths scored under Q / under P |
|---|---|---|---|---|
| 45 | 0 | none (plain copies) | 9.854 ± 0.018 | – / 4,060 |
| 45 | 0.5 | depth 4: 0.417 → 0.35 | 9.793 ± 0.014 | 2,138 / 2,194 |
| 45 | 0.5 | depth 4: 0.417 → 0.47 | 9.841 ± 0.025 | 2,054 / 2,072 |
| 45 | 0.5 | every coin 0.38 | 9.782 ± 0.016 | 2,160 / 2,152 |
| 45 | 0.9 | depths 4, 5: 0.39 | 9.797 ± 0.034 | 3,881 / 447 |
| 63 | 0 | none | 13.647 ± 0.030 | – / 722 |
| 63 | 0.5 | depth 4: 0.417 → 0.35 | 13.707 ± 0.065 | 339 / 341 |

Commands (8-replication rows: the build of 8635ba6, whose fall rate lacked the survival factor; no fall rate is quoted
from them): `$S/rs 9 is 4501 8 4000 4 $(cat …bias_R9.txt) 5 8 0 6 6 30 0.0 - 22 14` (seeds 4501–4505 in the order
of the table; 63 cells: `11 is 6301 8 30000 4 $(cat …bias_R11.txt) 5 8 0 6 6 30 0.0 - 32 20`), then `iscollect.py`.
The five 45-cell values scatter about the brute value with χ² = 15.6 for 5 (p ≈ 0.01; errors from 8 replications are
themselves ± 25%). The 40-replication check (seeds 4611, 4612, `rs` built from the current source, which also applies
the survival factor to the fall rate): α = 0: **9.8162 ± 0.0092**; drought α = 0.5, depth 4 at 0.35: **9.8168 ±
0.0102** (10,418 deaths under Q, 10,551 under P), against brute 9.8234 ± 0.0044: both within 0.7 se. Fall rate
4.6999e-3 ± 0.0031e-3 and 4.7028e-3 against 4.69e-3 counted (A3). Brute force for comparison (`rs 9 run 4598 300000
1 4 … -`, `rs 11 run 6398 600000 1 4 … -`; `data/is/brute_speed.sum`): 739 deaths per CPU second at 45 cells
(relative variance × s = 0.00135; 9.845 ± 0.012), 9.3 at 63 cells (0.107; 13.724 ± 0.055). So the best IS row is
0.4–0.9 × brute force at 45 cells and 1.0 × at 63 (α = 0, which is brute force on copies); every tilt is worse. **No tilt changes the death rate:** the copies that drew their
window coins from Q die exactly as often as those that drew them from P (ratios 0.97–1.01), so every tilt only adds
weight noise and none gains over α = 0 by more than its error (relative variance × CPU second per replication 0.0025,
0.0015, 0.0051, 0.0020, 0.0090 at 45 cells; 0.10 and 0.48 at 63 cells). The obstruction is measured in A7: the coin
law has almost no leverage. (The other code proves the general form for state-independent product tilts: gain ≤
exp(D_prod), D_prod the relative entropy of the death-conditioned coin marginals, measured ≈ 0; see A8.)

### A7. The coin law has almost no leverage on a face's death [measured]

Brute-force lifetimes of the d = 4 chain with EVERY coin at the same bias b (instead of gump's 0.41–0.42 by depth),
200,000 generations at 45 cells (`rs 9 run 4700 200000 1 4 "*:b" -`), 600,000 at 63 (`rs 11 run 6700 600000 1 4
"*:b" -`); `data/is/leverage.sum`:

| b (every coin) | 0 (dead floor: a deterministic chain) | 10⁻⁴ | 10⁻³ | 0.01 | 0.02 | 0.1 | 0.2 | 0.3 | 0.5 | 0.7 | 0.9 | 0.98 | 1 (full floor) | gump's biases |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ln τ, 45 cells (± 0.013–0.014) | 9.698 | 9.688 | 9.724 | 9.718 | 9.726 | 9.762 | 9.768 | 9.838 | 9.837 | 9.827 | 9.820 | 9.833 | 9.806 | 9.799 (Part B: 9.8234 ± 0.0044) |
| ln τ, 63 cells | 13.382 ± 0.046 | | | | 13.408 ± 0.047 | | | | | | | 13.356 ± 0.045 | 13.377 ± 0.046 | 13.649–13.659 ± 0.012–0.020 (other rows) |

- At 45 cells nothing beneath four layers matters to better than 0.13 nats: a dead interior (every coin dead, so the
  chain is deterministic and each life is the transient of its initial soup), a full one, or random at any density.
  At 63 cells the extreme floors cost 0.23–0.28 nats (dead 13.382, full 13.377): the floor's leverage grows with the
  face, but slowly (slope from 45 to 63 cells 0.205 per cell for the dead floor, 0.204 for b = 0.02, against 0.2125
  for gump's biases: the floor carries about 4% of the price per cell).
- RESTART with weak noise works: 63 cells, every coin at 0.02, forecast k = 6, 16 × 20,000 generations
  (`RS_BIAS='*:0.02' RS_LOOK=6 sh research/blast/ffs2/row.sh r63_d4_b002 11 4 21,18,15,12,9,6,3,0 6302 20000 16 8000
  8`): **13.334 ± 0.021** (sd of one replication 0.084) against brute 13.408 ± 0.047 and its own main lanes 13.356 ±
  0.063 (1.3σ from their combination). At 84 cells the same chain (k = 4, 40 × 10,000 generations, seed 8402;
  `data/rows/r84_d4_b002.sum`) reads **17.660 ± 0.058** (sd of one replication 0.37), 0.48 below gump's 18.141.
- So the floor's share grows linearly with the face: with every coin at 0.02 the deficit against gump is ≈ 0.10
  (45 cells), 0.24–0.31 (63), 0.48 ± 0.06 (84), about 0.010 per cell: the shell alone has a price of 0.202–0.205
  per cell (45→63→84) against gump's 0.212–0.215. The floor (deep chaos, or coins at its density) is worth about
  5% of the price per cell; the four-layer shell carries the other 95%.
- With the skin thinner or thicker, dead floor (`rs 9 run 4703 200000 1 3 "*:0" -`, seeds 4703–4705 for d = 3, 6, 5 at
  45 cells; `rs 11 run 6703 600000 1 3 "*:0" -`, seeds 6703, 6705, 6706 for d = 3, 5, 6 at 63; `data/is/leverage.sum`):

| dead floor under d real layers | d = 3 | 4 | 5 | 6 | gump |
|---|---|---|---|---|---|
| 45 cells | 9.588 ± 0.013 | 9.698 ± 0.013 | 9.786 ± 0.014 | 9.813 ± 0.014 | 9.82 |
| 63 cells | 12.634 ± 0.032 | 13.382 ± 0.046 | 13.419 ± 0.047 | 13.592 ± 0.051 | 13.646 ± 0.026 (this code) |

  Three layers over vacuum are not a closed system (−1.0 at 63 cells; with coins at gump's density d = 3 is instead
  +0.16 and +0.30); four and five carry all but 0.1–0.3 nats; six all but 0.05.
- Consequences [measured]: (i) no law of the coins can raise the death rate by more than a factor of about e^0.3
  at 63 cells (e^0.5 at 84), so importance sampling over the coin law is dead at the root, not only for the tilts of A6;
  (ii) the coins are not where a face's randomness comes from: the four real layers make their own chaos, and the
  death law is very nearly a property of that finite shell (four layers under the watched face, three under the
  others) [the "very nearly" is the 0.13–0.48 above, about 5% of the price per cell].
- [conjectured] Gump's face law is then the escape rate of a deterministic chaotic transient of a thin shell,
  a "supertransient" in the sense of Crutchfield and Kaneko (Phys. Rev. Lett. 60, 2715 (1988); review: Tél and
  Lai, Phys. Rep. 460, 245 (2008)), whose lifetimes grow exponentially with the system's size. If so, the price per
  cell is the escape-rate density of the shell's dynamics, and a theory should start from the deterministic
  four-layer slab over a dead floor (cited from memory, not looked up today).

And on the fate of a dip: 64 copies of each first passage to ≤ L (L ≤ 10), copies 32–63 with every coin at b for
the whole fate, copies 0–31 with the chain's own coins (`RS_FATETILT="*:b" rs 9 falls 9081 20000 4 … 22 14 10 22 0`;
63 cells: `11 falls 11081 150000 4 … 32 20 10 32 0`):

| q(L) (paired copies; `data/is/fate_leverage.sum`) | L = 2 | 4 | 6 | 8 | 10 |
|---|---|---|---|---|---|
| 45 cells, floor 0.02 − own coins | −0.002 ± 0.006 (of 0.44) | +0.004 ± 0.003 (0.17) | +0.0036 ± 0.0013 (0.067) | +0.0020 ± 0.0006 (0.026) | +0.0014 ± 0.0003 (0.011) |
| 45 cells, floor 0.98 − own | −0.005 ± 0.007 | −0.000 ± 0.003 | −0.0017 ± 0.0015 | −0.0021 ± 0.0006 | −0.0011 ± 0.0003 |
| 63 cells, floor 0.02 − own | −0.006 ± 0.012 (of 0.49) | +0.003 ± 0.007 (0.17) | +0.0015 ± 0.0026 (0.060) | +0.0015 ± 0.0010 (0.022) | +0.0014 ± 0.0004 (0.0079) |
| 63 cells, floor 0.98 − own | −0.015 ± 0.014 | +0.012 ± 0.006 | +0.006 ± 0.003 | +0.000 ± 0.001 | −0.0006 ± 0.0004 |

A dead floor for the whole rest of a dip raises the chance that a passage to ≤ 10 cells ends in death by 13% (45
cells) and 18% (63); below 5 cells nothing is measurable. 63,819 and 15,261 passages.

### A8. The two codes compared (`research/blast/ffs/README.md`, read after A3–A6 were committed at 834715c)

Item by item; "agree" means within 2 combined standard errors where both have errors.

| item | `ffs` (its definitions) | here | verdict |
|---|---|---|---|
| coins before falls | D_prod ≈ 0; every depth × lag × rim class within noise (63, 45, 84, 108 cells) | every depth × lag within 0.06 binomial sd (45, 63, 84) | agree |
| a fall's coins on other states | enrichment 1.0 (45, 63), 0.8–1.1 (84, 108) | 1.01 ± 0.04, 0.95 ± 0.07, 1.09 ± 0.19 (45, 63, 84) | agree |
| "no warning 4 generations before" | withdrawn by its successor: 1/380 was a harmonic mean (attempts per accepted clone); arithmetic mean 0.18 at 63 cells | refuted independently: 0.10 (my fall), lag-4 enrichment 41–105 | agree: the handed claim is wrong |
| redraw, its definition (first entry to ≤ 17 of 63 since ≥ 31), lags 3, 4, 5 | 0.51, 0.18, 0.048; typical state 0.0036; 1/ν(17) = 283 | 0.501 ± 0.006, 0.176 ± 0.003, 0.048 ± 0.001; typical 0.0038 ± 0.0001; 1/rate 286 (3,000 falls; `falls/e63_d4.sum`) | agree |
| same at 45 cells (≤ 12 since ≥ 22) | 0.61, 0.26, 0.087; typical 0.011 | 0.631 ± 0.006, 0.265 ± 0.004, 0.089 ± 0.002; typical 0.0107–0.0117 (`e45_d4.sum`) | agree (lag 3 differs by 0.02, about 2 se if theirs is ± 0.007) |
| same at 84 cells (≤ 23 since ≥ 42), lag 4 | 0.13; typical P(F_4) = 0.0011 | 0.126 ± 0.004; typical 0.0012 ± 0.0001 (`e84_d4.sum`) | agree |
| q(5), q(9) at 45 cells | 0.118, 0.018 | 0.1167 ± 0.0018, 0.0183 ± 0.0003 | agree |
| q(4), q(5), q(8), q(9), q(12) at 63 | 0.178, 0.109, 0.0226, 0.0138, 0.0031 (no errors given) | 0.189 ± 0.008, 0.114 ± 0.005, 0.0229 ± 0.0010, 0.0140 ± 0.0006, 0.00312 ± 0.00012 | agree |
| q(5), q(9), q(13) at 84 | 0.105, 0.0138, 0.0018 | 0.12 ± 0.06, 0.024 ± 0.012, 0.0024 ± 0.0013 | agree (mine coarse) |
| the death's largest one-generation drop, 63 cells | median 17 (13–21) from 37, 8–9 generations before death | mean 16.9 from 35.9 to 19.0, 9.9–10.1 before death (601 deaths, two runs) | agree |
| what precedes a fall | a slide over 3–4 generations ending in a drop of 5–6 cells (falls = first entries to ≤ 17) | a swing: layers 1–3 low at t−2, all high at t−1, collapse at t (falls = one-generation drops from ≥ P̄ to ≤ 0.65 P̄) | different events, both right |
| IS by tilting the coins | proved: gain ≤ exp(D_prod) for any state-independent product tilt; D_prod ≈ 0 | measured: Q-copies die exactly as often as P-copies (A6); lifetime barely moves under any coin law (A7) | agree; A7 says why |
| 84 cells, d = 4 | 18.1538 ± 0.0584 (`ffs`, 60 replications), 18.142 ± 0.061 (three settings) | 18.1705 ± 0.0137 (RESTART, two seeds × 60 replications, A9); Part B's tuning value 18.172 ± 0.052 | agree (0.3 combined se) |
| q(L) depends on the face? | "nearly the same at 45, 63, 84 cells" | the same for L ≤ 5; drifts beyond (ln q(45) − ln q(63) = 0.12 … 0.52 at L = 6 … 12, 4–20 se) | mine is sharper: size-independent only for L ≤ 5 |
| where the size dependence is paid | 10–25 generations before death, carried by the face's configuration (transplants) | not measured that way; d = 5, 6 move the decision lag at equal lifetime (A3) | complementary |

### A9. 84 cells by RESTART, and a state-dependent sampler [measured]

*A state-dependent sampler* (`rs R sel SEED REPS GENS D BIAS G NX K BETA LK WA WB`; comment above `selmode`). Since no
law of the coins chosen without looking at the state can help (A6, A7, and the other code's bound), the coins must be
chosen against the state. A lineage starts at a stationary x (as in `is`); each generation its K lanes hold the same
state X_t and draw K independent coin fields from the chain's own law, giving children Y_1..Y_K; one child J is kept
with probability G_J/ΣG, G = exp(−β·Z), Z the watched population forecast LK generations ahead (Part B's fixed-field
forecast), G = 1 for a child whose life ends by the watched face at T ∈ [WA, WB], G = 0 for any other ended life; the
lineage's weight is multiplied by (ΣG/K)/G_J. *Unbiased [proved]*: for any f ≥ 0, E[(ΣG/K)/G_J · f(Y_J) | X_t] =
Σ_j E[(G_j/ΣG)(ΣG/K)/G_j f(Y_j)] = (1/K) Σ_j E[f(Y_j) 1{G_j > 0}] = E[f(Y) | X_t] whenever f vanishes where G does
(true here: a child with G = 0 has no future score); the tower property over generations gives E[weight × score] =
P_x(life ends at T ∈ [WA, WB] by the watched face), and the stationarity step of A6 finishes the argument. ∎
(A sequential Monte Carlo with one survivor; its weakness is the variance of the weight product, which grows with
the window unless G is close to the committor.)

*Result [measured]: it fails.* K = 8 children, forecast LK = 4, deaths scored at 6–30 (`rs 9 sel 4801 20 2000 4 $(cat
…bias_R9.txt) 5 8 8 BETA 4 6 30`; 63 cells `rs 11 sel 6801 8 10000 4 … 5 8 8 BETA 4 6 30`; `data/is/sel.sum`):

| cells, β | ln τ | sd of one replication | largest share of one lineage | relative variance × CPU s (brute force) |
|---|---|---|---|---|
| 45, 0.1 | 9.989 ± 0.068 | 0.30 | 0.50 | 0.063 (0.00135) |
| 45, 0.2 | 10.026 ± 0.087 | 0.39 | 0.45 | 0.10 |
| 63, 0.15 | 13.69 ± 0.36 | 1.02 | 0.86 | 6.8 (0.107) |
| 63, 0.3 | 13.71 ± 0.39 | 1.11 | 0.73 | 8.5 |

The lineages reach death about as often as plain copies of the same lane-generations would (361 and 1,377 scored at
45 cells against about 700 expected for plain copies: 20 × 3,200 lineages × 8 lanes × 25 generations × 5.4e-5), and
the weights are so dispersed that single lineages carry half a replication's score; the 45-cell values sit
2.4σ high (the signature of a heavy-tailed estimator read from too few large weights, not of bias). 50–80 times worse
than brute force. The obstruction: the weight product accumulates the selection's log-ratio every generation, and a
4-generation fixed-field forecast is far from the committor (the other code finds that populations carry at most a
fifth of the warning and that the warning sits in the face's configuration), so most of the selection is wasted
noise. A committor learnt from configurations (the other code's next step) is what this sampler needs; it is not
attempted here.

*84 cells by Part B's RESTART with the forecast importance* (`RS_LOOK=4 RSBIN=… sh research/blast/ffs2/row.sh r84_d4 13
4 30,27,24,21,18,15,12,9,6,3,0 8401 10000 60 8000 8`; d = 6: `RS_LOOK=5 … r84_d6 13 6 … 8601 …`):

| row | ln τ | − gump (18.141 ± 0.005) | sd of one replication | CPU | file |
|---|---|---|---|---|---|
| 84 cells, d = 4, k = 4, seed 8401, 60 × 10,000 generations | **18.1797 ± 0.0197** | +0.039 ± 0.020 | 0.153 | 592 s | `data/rows/r84_d4.{txt,sum}`, pilot `r84_d4_pilot.txt` |
| 84 cells, d = 4, second seed 8411 (own pilot), 60 × 10,000 generations | **18.1614 ± 0.0192** | +0.020 ± 0.020 | 0.149 | 666 s | `data/rows/r84_d4_s2.{txt,sum}` |
| 84 cells, d = 4, both seeds (120 replications pooled) | **18.1705 ± 0.0137** | +0.030 ± 0.015 | 0.15 | | `data/rows/r84_d4_both.sum` |
| 84 cells, d = 6, k = 5, seed 8601, 60 × 10,000 generations | **18.1455 ± 0.0262** | +0.005 ± 0.026 | 0.203 | 661 s | `data/rows/r84_d6.{txt,sum}` |
| 108 cells, d = 4, k = 4, seed 10801, 40 × 10,000 generations (T = 42, 39, …, 3, 0; pilot 10 × 8,000) | **23.462 ± 0.060** | +0.123 ± 0.061 | 0.38 | 745 s | `data/rows/r108_d4.{txt,sum}`, `r108_d4_pilot.txt` |
| 108 cells, d = 4, seed 10811 with the first row's factors, 40 × 10,000 | **23.420 ± 0.057** | +0.081 ± 0.058 | 0.36 | 784 s | `data/rows/r108_d4_s2.{txt,sum}` |
| 108 cells, d = 4, both (80 replications pooled, `collect.py` on both files) | **23.441 ± 0.041** | +0.102 ± 0.042 | 0.37 | | `data/rows/r108_d4_both.sum` |
| 108 cells, d = 6, k = 5, seed 10861, d = 4's pilot factors, 20 × 10,000 (`RS_LOOK=5 rs 15 run 10861 10000 20 6 $(cat …bias_R15.txt) 42,…,0 <r of r108_d4_pilot.txt>`) | 23.396 ± 0.110 | +0.06 ± 0.11 | 0.49 (barely believable) | 394 s | `data/rows/r108_d6_short.{txt,sum}` |
| 108 cells, d = 6, 20 more (seed 10862); both pooled (40 replications) | **23.454 ± 0.062** | +0.115 ± 0.063 | 0.39 | | `data/rows/r108_d6_short2.txt`, `r108_d6_both.sum` |

Brute anchors on this code at 63 cells (2,400,000 generations each; `rs 11 run 6899 2400000 1 99 - -`, likewise
seeds 6805, 6806 with d = 5, 6 and `$(cat …bias_R11.txt)`; `data/is/anchors63.sum`): gump **13.646 ± 0.026** (1,453
deaths; anchor 13.633), d = 5 **13.672 ± 0.027**, d = 6 **13.644 ± 0.026**.

The d = 4 offset from gump grows with the face: −0.001 ± 0.006 (45 cells, brute), +0.026 ± 0.020 (63, RESTART;
earlier codes +0.016 ± 0.012, +0.013 ± 0.018), +0.039 ± 0.020 (84; with the second seed +0.029 ± 0.015) [measured; each step under 2σ]; d = 6 at 84 cells sits on gump (+0.005 ± 0.026), d = 4 minus
d = 6 = +0.034 ± 0.033. Both rows: crossings by level flat within 15%, all score at the deepest level. The 108-cell
rows are the first skin values at that size here; their single replications scatter by 0.36–0.38 (heavy-tailed: the
first row's running mean read 23.60 after 4 replications and 23.39 after 27, the second's 23.24 after 16), so their
error is the least trustworthy of the table. Offsets of d = 4 from gump: −0.001 ± 0.006, +0.026 ± 0.020, +0.030 ±
0.015, +0.102 ± 0.042 at 45, 63, 84, 108 cells [measured]. But d = 6 at 108 cells reads the same, 23.454 ± 0.062
(d = 4 − d = 6 = −0.01 ± 0.07), so the 108-cell excess is not about the skin's depth. [conjectured] Both 108-cell
RESTART estimates are high by an under-sampled tail (single replications scatter by 0.37–0.39); more replications,
or a better importance function, would show it. Four layers are enough to the errors through 84 cells.

## Part B (predecessor, 04:14–05:45 UTC): the chain, RESTART, the 45–84-cell rows


### The chain as implemented [checked against the oracle]

Hull: doubled-coordinate cells with |x|+|y|+|z| ≤ R (R = 9, 11, 13, 15, 17 ↔ 45, 63, 84, 108, 135 face cells), dead
outside, B45/S345 on the oracle's 12 neighbours. Depth under face f = (R − d_f·p)/2; face 0 = (+,+,+) is watched.
Column A, skin depth d: N = cells at depth ≥ d under face 0 and ≥ 3 under each of the other seven. Each generation:
every cell of N that has a real neighbour is a fresh independent coin, alive with probability round(65536·p_k)/65536
(k its depth under face 0; 16 random bits per coin, 8 xoshiro256++ streams; cells of N with no real neighbour are
never read and stay dead), then every other ("real") cell is updated by the rule, then the faces are observed.
Life protocol as `rd.c`: soup at 0.35, age counted from 0, exposure iff age > 200, a life ends when any of the 8
faces is empty, a death of the watched face iff face 0 is empty (alone or tied) at age > 200; the lane is re-seeded.
Biases p_k = gump's own mean density at depth k among the cells at depth ≥ 3 under the other seven, measured here
(`rs R dens`, `bias.py`, depths k and R − k averaged), `data/bias_R*.txt`:

| R | cells | p_3, p_4, p_5, p_6, … (to R − 3, symmetric) |
|---|---|---|
| 9 | 45 | 0.4145, 0.4168 |
| 11 | 63 | 0.4149, 0.4166, 0.4157 (the two earlier codes: 0.4149/0.4150, 0.4166, 0.4157) |
| 13 | 84 | 0.4150, 0.4165, 0.4156, 0.4157 |
| 15 | 108 | 0.4151, 0.4164, 0.4156, 0.4157, 0.4156, 0.4156 |
| 17 | 135 | 0.4151, 0.4164, 0.4155, 0.4157, 0.4156, 0.4157 |

[measured; two halves of each run agree to 5 × 10⁻⁵; `rs R dens SEED GENS`, seeds 9001–9005, 400,000 / 200,000 /
100,000 / 60,000 / 60,000 generations × 512 lanes.]

### The estimator and why it is unbiased [proved, given the Markov property; checked numerically at 45 cells]

RESTART (Villén-Altamirano), on 512 bit-sliced "main" lanes that are an ordinary brute-force run, plus 512 worker
lanes for retrials. Importance Z(x): a deterministic function of the real cells x (below). Thresholds
T_1 > … > T_m ≥ 0, depth(x) = #{j : Z(x) ≤ T_j}, factors r_j ≥ 1, w_a = 1/∏_{i≤a} r_i.
- Whenever a path (a main lane from age 200 on, where it is treated as arriving from depth 0; or a retrial) goes in
  one generation from depth a to depth b > a, then for each j = a+1..b it starts K_j − 1 retrials of level j from its
  state (real cells only; coins fresh), K_j = ⌊r_j⌋ + Bernoulli(frac r_j) drawn independently. A retrial of level j
  loaded at depth b > j at once starts retrials of levels j+1..b in the same way.
- A retrial of level j is killed when its depth falls below j or its life ends. Main lanes are never killed.
- A watched-face death reached from depth a (the depth before the fatal step) scores w_a.
- 1/τ̂ = (sum of scores of all paths) / (exposure of the main lanes). Errors: scatter of independent replications
  (own generator state from a hash of (seed, replication), fresh soups); `collect.py` gives −ln(mean ν̂) ± se/mean.

*Why E[score of a life with its tree] = P(counted death of the plain life).* Let φ_j(x) = P_x(the plain chain dies
by its watched face before its depth falls below j or its life ends otherwise), and G_j(x) the expected score of a
level-j path loaded at x with all its descendants. Claim G_j = w_j φ_j, by downward induction. j = m: the path is the
plain chain, scores w_m at death. Step: a level-j path's own trajectory is a plain chain trajectory (splitting never
changes the carrier). Each time it enters depth ≥ j+1 at a state y it and its K_{j+1} − 1 new level-(j+1) retrials are
K_{j+1} independent level-(j+1) paths from y as far as that sojourn goes (strong Markov property; fresh coins), each
worth G_{j+1}(y) = w_{j+1} φ_{j+1}(y); E K_{j+1} = r_{j+1}, so the sojourn is worth w_j φ_{j+1}(y) = w_j P(the carrier
dies in this sojourn | y). A death reached directly from depth j scores w_j. Summing over the carrier's sojourns gives
w_j φ_j(x). For a main lane (j = 0, w_0 = 1) the expected score is the probability of a counted death; exposure is
the main lanes' own; the ratio is the renewal-reward rate, as in brute force. Any r_j, any thresholds and any
deterministic Z are unbiased; they change only the variance. ∎ (To be attacked by a referee: the argument uses that
a loaded copy's future depends on the state through the real cells only, that K_j and the coins of different lanes are
independent, and that Z is a function of the real cells.)

*Importance functions implemented.* `RS_LOOK` unset: Z = F, the watched population. `RS_LOOK=k`: Z = the watched
population forecast k generations ahead: k steps of the rule from the real cells with the coin cells set, at
forecast step i, to a fixed field (one bit per coin cell from a hash, at the cell's bias, the same in every lane and
at every time), so Z is a deterministic function of the state. `RS_LMIN=i0` takes the minimum of the forecasts i0..k;
`RS_LDEP=D` freezes real cells deeper than D during the forecast (both untested: see the running job).

*The pilot* (`rs R pilot …`): rounds of GENS main generations; after each, r_j ← n_j/n_{j+1} where n_j is the
weighted rate of down-crossings of T_j (n_{m+1} = the death rate), for levels with ≥ 150 events ("balanced growth":
every level then sees as many crossings as the first). The pilot's data are not used in the estimate.

### What is validated, and against what

| check | result | command, file |
|---|---|---|
| gump stepper = oracle, every cell, 3 soups × 2 seeds × 1,000 generations, R = 9, 11, 13, 15, 17; negative control fails at generation 1 | passed | `python3 research/blast/ffs2/validate.py BIN 1000`, `data/validate_1000.txt` (binary of commit 32f7dcc) |
| skin chain: next real cells = oracle.step(real cells, coins read) every generation, d = 3, 4, 6, all R, 300 generations × 3 lanes; cell classes and biases as the prose; negative control fails | passed | same |
| the same on the final source (forecast code added, `step` refactored into `stepcells`) | only 60 generations at R = 9: passed | `data/validate_final_source_60_R9.txt`; **rerun the 1,000-generation validation first** |
| coins: bias by depth (|z| ≤ 2.7 over 40 tests, bias + 0.002 rejected at z < −20 in the long runs), covariances about each cell's bias between neighbouring coins, adjacent lanes, successive draws (|z| ≤ 2.1; one 32-bit cross-check run z = −2.7), no word changed outside the read coins | passed | `rs R cointest …`, `data/cointest.txt` (its first three blocks pooled cells of different bias in one covariance: an artefact, explained in the file) |
| RESTART weights: the weighted histogram of F from all paths against the main lanes' own histogram, 45 cells, d = 4, F = 1..15 | ratios within 0.8% (errors 0.05–0.7%) at every F | `RS_HIST=1 rs 9 run 7102 100000 6 4 $(cat data/bias_R9.txt) 12,9,6,3 3.72,4.11,4.52,3.48`, `data/r45_d4_s7102.txt` (the `WHIST` lines of `r45_d4_s7101.txt` predate a fix of that diagnostic; its scores are unaffected) |
| forecast code: `RS_LOOK=4` on the final source gives the identical REP line as the previous build | passed | seed 77, 1,500 generations, R = 13 |

### The table so far [measured]

ln τ of the watched face; Δ against gump (45 cells: my own row; 63, 84: the anchors 13.633, 18.141).

| cells | chain | method | ln τ | Δ | command / file |
|---|---|---|---|---|---|
| 45 | gump | brute | 9.8241 ± 0.0044 (50,820 deaths); second run 9.8175 ± 0.0099 | anchor 9.819 | `rs 9 run 4501 2000000 1 99 - -`, `data/b45_gump_s4501.txt`; `data/dens_R9.txt` |
| 45 | d = 4 | brute | 9.8234 ± 0.0044 (51,316) | −0.001 ± 0.006 (earlier codes +0.004 ± 0.007, +0.007 ± 0.004) | `rs 9 run 4504 2000000 1 4 $(cat data/bias_R9.txt) -`, `data/b45_d4_s4504.txt` |
| 45 | d = 3 | brute | 9.9876 ± 0.0048 (43,723) | +0.164 ± 0.007 (earlier +0.169 ± 0.008, ± 0.005) | same with seed 4503, d 3, `data/b45_d3_s4503.txt` |
| 45 | d = 4 | RESTART on F, T = 12,9,6,3 | 9.8276 ± 0.0043 (20 replications); main lanes of the same run 9.8294 ± 0.0044 | | `data/r45_d4_s7101.txt` (`rs 9 run 7101 100000 20 4 … 12,9,6,3 3.72,4.11,4.52,3.48`) |
| 63 | d = 4 | RESTART on F, step 3 | 13.619 ± 0.073 (12 × 20,000 generations) | | `data/r63_d4_F_step3.txt` |
| 63 | d = 4 | RESTART on F, step 6 | 13.642 ± 0.047 | | `data/r63_d4_F_step6.txt` |
| 63 | d = 4 | RESTART, forecast k = 6, T = 21,…,3,0 | **13.659 ± 0.020** | +0.026 ± 0.020 (earlier codes +0.016 ± 0.012, +0.013 ± 0.018) | `data/r63_d4_look6.txt` |
| 84 | d = 4 | RESTART, forecast k = 4, T = 30,…,3,0 | **18.172 ± 0.052** (8 × 10,000 generations; a tuning run) | +0.031 ± 0.052 | `data/r84_d4_look4_tune.txt` |
| 84 | d = 4 | forecast k = 6; k = 8 | 18.088 ± 0.098; 18.37 ± 0.34 (4 replications) | | `data/r84_d4_look6_tune.txt`, `…look8_tune.txt` |

The three 63-cell rows share seed 812 and the three 84-cell rows seed 1312 (same soups, same generator start): they
are not independent of one another and must not be pooled. No row exists for d = 3 at 63 cells, for d = 5 or 6
anywhere, or above 84 cells.

### The obstacle [measured]: the chain is nearly deterministic over a death

`rs R diverge 31 400 d BIAS` (`data/div_R*_d*.txt`): 64 copies of one state, fresh coins; variance of F among the
copies over the variance among unrelated lanes, k generations later:

| | k = 2 | 3 | 4 | 5 | 6 | 8 |
|---|---|---|---|---|---|---|
| 63 cells, d = 4 (93 coins read) | 0.008 | 0.10 | 0.31 | 0.56 | 0.71 | 0.80 |
| 84 cells, d = 4 (207) | 0.014 | 0.14 | 0.41 | 0.63 | 0.77 | 0.93 |
| 135 cells, d = 4 (579) | 0.022 | 0.18 | 0.47 | 0.72 | 0.82 | 0.92 |
| 135 cells, d = 6 (507) | 0.000 | 0.006 | 0.095 | 0.35 | 0.61 | 0.87 |
| 135 cells, d = 3 (612) | 0.12 | 0.40 | 0.67 | 0.83 | 0.88 | 0.95 |

Copies need about d + 2 generations to separate; a face falls from two thirds of its mean to empty in about 8
(`research/dying/README.md`). Consequences, all measured:
- RESTART on F at 63 cells scores 2.6 × 10⁶ retrial deaths in 12 replications, yet one replication scatters by 0.25
  (step 3) or 0.16 (step 6) in ln τ, against 0.29 for the 12 deaths of its own main lanes: the retrials die with
  their parent. At 45 cells (27 coins) the splitting estimate follows the main lanes' own count replication by
  replication. **Any error bar taken from counts inside one splitting run (binomial or Poisson) is wrong by one to two
  orders of magnitude on this chain; only independent replications of the whole estimate count.** This applies to a
  forward-flux code on F as much as to this one.
- The forecast importance helps: one replication of 20,000 generations at 63 cells scatters by 0.070 (k = 6); at 84
  cells, 10,000 generations: 0.146 (k = 4), 0.277 (k = 6), 0.68 (k = 8): longer forecasts are worse. At k = 4 that is
  ≈ 47 effective deaths per 10 CPU-seconds, about 50 × brute force at 84 cells.
- Where diversity is lost: the between-replication scatter of the crossing counts by level (84 cells, k = 4; levels
  30 … 0) is 0.00, 0.01, 0.01, 0.02, 0.03, 0.05, 0.06, 0.13, 0.13, 0.12, 0.13: the fate is fixed at about Z ≤ 12
  (a forecast of under 0.3 of the mean), and from there one arrival in ≈ 660 dies. [conjectured] The variance per
  replication grew ≈ 8-fold from 63 to 84 cells (k = 6); at that rate 135 cells is out of reach of this importance
  function (hours per 0.1 in ln τ).

### Commands for the next rows

```sh
S=research/scratch/blast/ffs2; mkdir -p $S; gcc -O3 -march=native -o $S/rs research/blast/ffs2/rs.c -lm
python3 research/blast/ffs2/validate.py $S/rs 1000        # must print VALIDATION PASSED (about 2 minutes)
# row.sh TAG R D TLIST SEED GENS REPS [PILOT_GENS] [PILOT_ROUNDS]; live output in scratch, copied to data/rows/ at the end
T13=30,27,24,21,18,15,12,9,6,3,0; T15=42,39,36,33,$T13; T17=54,51,48,45,$T15
RS_LOOK=4 sh research/blast/ffs2/row.sh r84_d4  13 4 $T13 8401 10000 60 8000 8    # ≈ 12 min, expect ± 0.02
RS_LOOK=6 sh research/blast/ffs2/row.sh r84_d6  13 6 $T13 8601 10000 60 8000 8    # k for d = 6 untested (try 5, 6)
RS_LOOK=5 sh research/blast/ffs2/row.sh r84_d5  13 5 $T13 8501 10000 60 8000 8
RS_LOOK=4 sh research/blast/ffs2/row.sh r108_d4 15 4 $T15 10801 10000 40 8000 10  # cost and scatter unknown: run 8 replications first
RS_LOOK=4 sh research/blast/ffs2/row.sh r135_d4 17 4 $T17 13501 10000 40 8000 12
cat research/blast/ffs2/data/rows/r84_d4.sum
```
A row is believable when its `.sum` shows "sd of one replication" under about 0.3 and "largest share" near 1/REPS,
its `LEVELS` lines are flat to a factor 2, and its `DFROM` line has all the score at the deepest depth. At 84 cells
a brute-force cross-check is affordable: `rs 13 run SEED 2000000 1 4 $(cat data/bias_R13.txt) -` gives about one
death per 10 s.

### Pitfalls

1. The scatter between replications, not counts, is the error (above). With "sd of one replication" above ≈ 0.5 the
   mean of a few replications underestimates the rate (a few rare trees carry it); do not quote such a row.
2. The pilot's last r_j are noisy at the deep levels; any r_j is unbiased, but an unbalanced tree costs variance or
   time. A pilot can take longer than the row (k = 8 at 84 cells: 5 minutes).
3. R = 9 and 11 have 27 and 93 read coins: splitting cannot gain there; they are for checking bias only.
4. `rs` aborts (exit 3) if the task stack (65,536 states) overflows; not seen (largest 478).
5. Replications inside one process re-soup the main lanes: 200 of each GENS generations are ageing, not exposure.
6. Jobs must write under `research/scratch/blast/ffs2/` (the PI's rule); `row.sh` does and copies at the end.

### Part B's open items, as resolved by Part A

1. The 1,000-generation validation of the final source: done, passed (A1).
2. The job running at 05:45 (84 cells, d = 4, `RS_LOOK=8 RS_LMIN=4 RS_LDEP=6`, pilot seed 1311, run seed 1312,
   8 × 10,000 generations): ln τ 18.105 ± 0.077, sd of one replication 0.217 against 0.146 for k = 4: the minimum of
   the forecasts does not help. The second configuration (k = 12) was not run (its script was stopped).
   `collect.py research/scratch/blast/ffs2/tune13b_K8_i4_D6.txt` (scratch; the summary is quoted only here).
3. The rest of that list (84-cell rows at d = 4, 5, 6 to ± 0.02, 108, 135, a fitted committor): see Part A's status.

## Next steps (successor's view, in order)

1. The 108-cell excess (+0.10 for d = 4 and d = 6 alike): more replications (≈ 13 CPU-min per 40) or a better
   importance function, to see whether it is the estimator's tail.
2. The floor's share at 108 cells (every coin 0.02, RESTART as A7): does it stay at ≈ 0.010 per cell?
3. A committor learnt from configurations (the other code's labelled pairs), used as RESTART's importance or as the
   potential of the selection sampler (A9); no state-independent coin law can help (A6, A7).
4. Theory: the deterministic four-layer shell over a dead floor carries ≈ 95% of the price; a supertransient escape
   rate of that finite deterministic system is the object to explain.

## Forecasts scored, block 3 (Part A; `PREDICTIONS.md`, commit 16573a2)

3.1 miss (lag 2 at 45 cells 0.953 ± 0.002, just above 0.95). 3.2 miss (0.582). 3.3 miss (ratio 41). 3.4 miss (lag 3
at 63 cells 0.447). 3.5 miss (65). 3.6 miss (≈ 9 and ≈ 2.5). 3.7 miss (0.719 against 0.888: 0.17 apart). 3.8 hit
(0.624). 3.9 hit (ratio 1.13). 3.10 hit (1.39). 3.12 miss (no drought). 3.13 hit (replay ratio 1.01, 0.95). 3.16
miss (0.39). 3.11 undecided (q at 84 / q at 63 = 1.3 ± 0.7 at L = 12, 1.2 ± 0.6 at L = 14). 3.14, 3.15: see A6. I took the handed claim's short memory as my prior and was wrong in the
same direction seven times: the state's warning lasts two generations longer than I expected.

## Forecasts scored (`PREDICTIONS.md`, commit ce2905b)

1.1 hit (9.8241 ± 0.0044, +1.2σ). 1.2 hit (−0.001 ± 0.006). 1.3 hit (+0.164). 1.4 hit (9.8276 ± 0.0043 against
9.8234 ± 0.0044 and 9.8294 ± 0.0044). 1.5 hit (+0.026 ± 0.020). 1.6 not run. 1.7 hit. Block 2: 2.1 and 2.2 undecided
(+0.031 ± 0.052); 2.3–2.10 not reached; 2.11 and 2.12 **missed** (no 135- or 165-cell value). I did not forecast
that splitting on F would fail; I would have given it 20%.

## Forecasts scored, block 4 (`PREDICTIONS.md`, commit eb6b005)

4.1 hit (63 cells, every coin 0.02: 13.408, 0.23 below). 4.2 hit (0.98: 13.356). 4.3 **miss** (every coin dead at
45 cells: 9.698, lives end as often as with coins). 4.4 hit (0.001: 9.724 against 9.799). 4.5 hit, barely (+18% ± 6%).
4.6 hit (+0.039 ± 0.020). 4.7 hit (+0.005 ± 0.026). 4.8 hit (9.8162 ± 0.0092). 4.9 hit (largest window |z| 1.8 at 63 cells, 1.0 at 45).

## Forecasts scored, block 5 (`PREDICTIONS.md`, commit f077ce1)

5.1 **miss**, by a hair (108 cells: +0.123 ± 0.061 against [0, +0.12]). 5.2 hit (0.38). 5.3 hit (18.1614 ± 0.0192
against 18.1797 ± 0.0197).

## Not checked (Part A)

- Bit-exactness of the new modes beyond their own checks: `falls` replays a fall lane's recorded coins exactly
  (SELF), its copies agree with the main lanes' own outcomes (NAT) and ν(L)q(L) with the brute rate; `is` and `sel`
  were validated only by agreement with brute force (45, 63 cells); the stepper they call is the validated one.
- The coins by position within a depth (depth totals, the replay test and the other code's rim classes cover it).
- The coin-law scan at 63 cells beyond b = 0, 0.02, 0.98, 1, and at 84 cells at all; whether the floor's leverage
  keeps growing with the face (0.13 → 0.3 nats from 45 to 63 cells).
- The stationarity hypothesis of `is`/`sel` beyond the agreement of the α = 0 rows with brute force (0.7 se at 45
  cells, 0.4 se at 63).
- The literature on supertransients was cited from memory, not read today.
- The 108-cell rows' tails: two seeds of 40 replications agree (23.462, 23.420), but single replications scatter by
  0.37 and a heavy tail can bias such means upward; d = 6 at 108 cells from 40 replications with d = 4's factors.
- The floor's leverage at 108 cells; the coin-law scan at 84 cells beyond b = 0.02.

## Not checked (Part B)


- (Resolved by Part A: the final source passes the 1,000-generation validation.)
- Any row for d = 5, d = 6, d = 3 at 63 cells, gump at 63 cells by my own brute force (116 deaths only: 13.69 ± 0.09).
- The RESTART weights with the forecast importance by the histogram test (done for Z = F only); the 63-cell forecast
  row agreeing with the earlier codes is the only check.
- Whether "sd of one replication" is itself stable (8–12 replications per row: ± 25%).
- The effect of drawing only the coins that are read, and of coins instead of soup in the first generation of a
  life (both law-equivalent for every real cell after the first generation, by construction, not by test).
- The comparison with `research/blast/ffs/`.
