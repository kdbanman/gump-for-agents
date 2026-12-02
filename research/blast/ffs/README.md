# research/blast/ffs: rare-event sampling on the skin chain, and the anatomy of a fall (agent `ffs` and its successor, 2026-12-02)

Standing account. Labels: **[proved]**, **[measured]**, **[conjectured]**. Bulk output: `research/scratch/blast/ffs/`
(`rows/`, `out/`, `lay/`, `trig/`); small copies of every row or table quoted here are in `data/`.

## In brief (successor; final state at 10:58 UTC)

1. **[measured] The coins that enter the skin before a fall or a death are ordinary coins.** 53,985 falls at 63 cells
   (first entries to <= 17 of 63 since the face was last at its mean), 145,629 at 45 cells (<= 12), 5,082 deaths at 45
   cells, 352 + 1,874 at 63, 464 at 84: at every lag (1-6 before a fall, 1-24 before a death), at every depth (4, 5,
   deeper) and every distance from the rim, the mean coin equals its bias to the resolution (the first 330 tests:
   largest |z| 3.2, 9 beyond 2 where chance gives 15; the 1,874 deaths at 63 cells: 15 of 144 beyond 2, 2 beyond 3,
   largest 3.8, a weak signal not excluded but worth at most 0.05 nats). The
   relative entropy of the product of the conditioned coin marginals is D_prod = 0.0000 +- 0.0003 nats (falls, 63 cells,
   6 lags), 0.0013 +- 0.0035 (deaths, 45 cells, 24 lags), 0.011 +- 0.018 (deaths, 63 cells, 1,874), -0.03 +- 0.08
   (deaths, 84 cells, 464, 12 lags), against the 9.8, 13.65 and 18.1
   nats a death costs. Even the coins' push on the cells that read them (alive where that helps the reader, or hurts
   it) is the unconditional one. Neither glut nor drought: there is no "triggering class" of coins.
2. **[measured] Coins alone do nothing.** A fall's own coin sequence (lags 1..k) imposed on about 400 independent
   living states makes them fall at exactly step k as often as fresh coins do: enrichment 1.0 (k = 3, 4, 5; 45 and 63
   cells; 0.8-1.1 at 84 and 108 cells); the information the coins carry about the fall, D(P(C|F)||P(C)), is 0.00-0.08
   nats of its 4.5-5.6 (45, 63 cells). The coins before falls are ordinary at 84 and 108 cells too.
3. **[measured] The warning sits in the state; the predecessor's "no warning 4 generations before" is wrong.** From
   the fall's own state at t - k with fresh coins, the face falls at exactly step k with mean probability 0.51, 0.18,
   0.048 (k = 3, 4, 5; 63 cells) against 0.0036 for a typical state (45 cells: 0.61, 0.26, 0.087 against 0.011).
   The spread is wide (63 cells, k = 4: quartiles 0.041 and 0.256, 2.7% never in 512 tries), so a rejection sampler
   pays >= 59 attempts per accepted clone: a harmonic mean, which is what the predecessor's "380 at K = 4" measured.
   The populations of the face and layers 1-3 and their last changes explain none of it (R^2 = 0.004): the warning
   is in the configuration, not in the counts.
4. **[measured] A death is decided over 15-25 generations, and the size dependence is paid 10-20 generations
   before it.** From the dying lane's own state k generations before, with fresh coins (4,096 copies), the face dies
   at exactly step k with mean probability enriched over a typical state by ln 9.78, 9.57, 8.97, 6.88, 4.95, 3.68,
   2.25, 1.20, 0.22 (k = 2, 3, 4, 6, 8, 10, 13, 16, 20; 45 cells, 1,500 deaths, ln tau = 9.80) and 13.69, 13.39,
   12.68, 10.39, 8.67, 7.36, 5.47, 3.82, 1.61 (63 cells, 396 deaths, ln tau = 13.71; a second run with 1,500 deaths
   and 16,384 copies: 8.60, 7.24, 5.30, 3.89, 1.14 at k = 8-20) and 18.08, 17.00, 14.91, 13.05,
   11.50 (84 cells, k = 2-10, 464 deaths, ln tau = 18.13). The last ten generations cost nearly the same at all three
   sizes (L(2) - L(10) = 6.10 +- 0.05, 6.33 +- 0.12, 6.58 +- 0.10 nats: 0.012 nats per added cell against 0.21 for the
   lifetime); the differences of the lifetimes (3.91, 4.42) are already in the state ten generations before death
   (L(10) = 3.68, 7.36, 11.50). Simple
   features (populations, the next generation's face and layer 1, holes and clusters of the face) explain at most
   30% (45 cells) and 42% (63 cells) of the spread of these probabilities, cross-validated, and nothing at k = 3-4.
5. **[proved] Therefore importance sampling that tilts the coins cannot work.** For any product law Q of the coins
   over a window (a bias per coin and generation, chosen without looking at the state), the gain over brute force is
   at most exp(D_prod) (proof below): at most 1.01 at 45 cells for a death, 1.05 at 63 cells (1,874 deaths), 1.001
   for a 63-cell fall; and any open-loop coin law, correlated or not, at most about 1.08 for a fall and 1.3 for a
   death (the dying coins of the last 8-24 generations, imposed on independent states, kill them 1.10 +- 0.09 times as
   often as fresh coins; 3,000 deaths, two seeds). **[measured]** A direct check (`isd.c`, 45 cells, four tilts of the depth-4/5 biases by
   +-0.05 and -0.1 over 10 generations): unbiased within 2 errors, gain 0.08-0.28, and the tilts do not even change
   how often the face dies. Items 3 and 4
   of the brief fail at their premise: the price of a death is not the relative entropy of a coin fluctuation
   (D_prod / A <= 0.0003 nats per face cell against 0.217); all of it lies in correlations between coins and the state.
   Forecasts 22, 23 (the triggering class) and 25 failed; 21, 24 held.
6. **[measured] The warning is carried from the top.** Transplanting parts of a dying state (k = 4-10 generations
   before death) into independent living lanes: the face's own configuration keeps 37-57% (45 cells), 64-73% (63
   cells) and 78-86% (84 cells) of the state's information, the four real layers under the face 83-93%, the deep layers with a typical face
   and layer 1 nothing; and the 3.9 nats by which the 63-cell face outlives the 45-cell one are carried by the face
   configuration itself (face-only information +3.2 to +4.1 nats). Yet no simple model sees it: populations explain
   9-28% of the spread of ln P at k = 6-10, and adding every cell's bit of face, layer 1 and layer 2 and all 426
   neighbouring pairs adds nothing (cross-validated, 3,000 deaths): the committor is strongly nonlinear in the
   configuration, and rough: inverting one random cell of a dying state changes its death probability by about 50%
   (mean |d ln P| 0.40-0.47 at 45 cells) and lowers it on average by a factor 1.5-1.7. The noise takes part only within two layers of the face (with coins directly under it, a drought of
   up to 6.7 s.e. in the last five generations, still only 0.03 nats; at d = 3 and 4, nothing in the mean).
7. **[measured] Item 1.** `ffr` K = 2 passes the 63-cell check: 13.6505 +- 0.0112 (40 replications) against 13.654
   (`ffs` and `density` rows); at 45 cells it read 2.1 errors high (9.8352 +- 0.0070 against 9.8195 +- 0.0027): kept
   as "probably unbiased", not used for headline numbers. **84 cells by brute force** (independent of all splitting):
   d = 4, `trig` basin, 743 deaths (seeds 7901-7903, `data/trig/brute84/dr84*_summary.txt`; `python3
   research/blast/ffs/brute84.py dr84.txt dr84_7902.txt dr84_7903.txt`): **18.1299 +- 0.0367**, skin(4) - gump =
   **-0.011 +- 0.037**; d = 6, `nzd.c` (15 chunks
   of 10^7 generations, `NZD_FULL=1 nzd 13 brute 91xx|92xx 10000000 0 6 3 6:0.4157,7:0.4157,8:0.4156,9:0.4165,10:0.4150`,
   `data/trig/brute84/`, `brute84.py`), 995 deaths: **18.1617 +- 0.0317**, skin(6) - gump = +0.021 +- 0.032;
   skin(6) - skin(4) = +0.032 +- 0.048. Four real layers are still enough at 84 cells. 84 cells, d = 4, `ffs`, 150 replications (rows `p84_d4_s21001`,
   `_s22001`, `_s51001`, `_s52001`, `_s53001`, `data/rows/`; `pool.py`): **18.2217 +- 0.0330**; skin(4) - gump =
   **+0.081 +- 0.033** (the pooled value moved with each row, 18.153, 18.154, 18.198, 18.223, 18.222 at 30-150
   replications: heavy tails; the error is the replications' scatter). It lies 1.9 combined errors above the brute
   count of the same chain (18.1299 +- 0.0367): the splitting value at 84 cells is probably biased high by its heavy
   tail, and its quoted error too small; the brute count is the one to use. (d = 6 at 84 cells by `ffr`: not produced,
   the queue was stopped at 06:00 to keep two processes; by brute force: above.)

## The predecessor's summary (05:40 UTC), kept for its numbers; item 3 is corrected above

1. **[measured] The splitting estimator is unbiased where brute force can check it**: five rows at 45 and 63 cells
   (d = 3, 4, 6) agree with brute counts to 0.0–2.3 of their errors (table below); the three-layer excess comes out
   +0.159 ± 0.010 (45 cells) and +0.302 ± 0.016 (63 cells) against the known +0.169, +0.295.
2. **[measured] It does NOT reach 108 or 135 cells.** Its gain over brute force (brute's variance x cost over the
   estimator's) is 0.4 at 45 cells, 3.4 at 63, 8.4 at 84 with the best allocation found. Extrapolating the last
   two **[conjectured]**, the cost per independent death grows like e^(0.17 A) against brute force's e^(0.215 A):
   108 cells would need about 10^9 lane-generations per effective death, 135 cells about 10^11. Nothing beyond 84
   cells was measured; the 135-cell face was not reached.
3. **[measured] Why**: a death is short and sudden. The scatter between replications doubles at every level (x4 in
   variance per factor 10 of rarity, where brute force pays x10). The deaths descend from very few basin crossings
   (2,199 carriers, effective number 112, in 6 replications at 63 cells), and those cross the first level by a
   one-generation fall from a slightly over-full skin (face 33.7 -> 19.1 of 63; layers 1-3 at +2.3, +2.7, +1.8
   above their means before, at -12.5, -8.9, -5.1 after). ~~A state 4 generations before a fall carries no warning of
   it (redrawing the coins from 4 generations back reproduces the fall once in 380 tries, the unconditional 1/nu being 283;
   from 3 back once in 12; from 2 back once in 1.3).~~ **Corrected by the successor**: these are attempts per accepted
   clone, i.e. harmonic means over states; the arithmetic mean of the reproduction probability is 0.18 at 4 back
   (50 times the unconditional rate; "In brief" item 3, "The anatomy of a fall").
4. **[measured] 84 cells, four real layers: 18.153 ± 0.068** (30 replications; all 78 replications of three settings
   combined: 18.142 ± 0.061) against gump's 18.141 ± 0.005: no offset visible at ± 0.07. At 63 cells the offset
   skin(4) - gump is +0.026 ± 0.012 here (+0.021 ± 0.008 pooled with the `density` rows).
5. **[measured] By-product: dips and their deadliness.** nu(L), the rate of first falls to <= L live cells, comes out
   to 0.1-3% per level; q(L), the chance such a fall ends in death, is nearly the same at 45, 63 and 84 cells for
   the same L (q(9) = 0.018, 0.0138, 0.0138; q(5) = 0.118, 0.109, 0.105; q(1) = 0.78 at 63 cells): the size
   dependence of a lifetime sits in the frequency of deep falls, not in the kill.
6. **[measured] Coin biases by depth do not depend on the radius** (R = 9 ... 17, table below, ± 0.0002).

## Files

- `ffs.c`: the estimator. Includes `../density/nzd.c` verbatim (`-DLIB`) and uses its `step()`, `noise_full()`,
  `observe()`, `lane_soup()`, `geom_init()`, `set_coin()` unchanged; adds lane cloning and bookkeeping. Header
  comment = exact statement.
- `ffr.c`: the same estimator with a resampled lookback (clones start K generations before a crossing and are
  conditioned, by rejection, on crossing again). Header comment = exact statement and the argument for unbiasedness.
- `pool.py` (replications → ln τ with replication errors), `levels.py` (dips and their deadliness by level),
  `paths.py` (how a face dies, from death paths), `biases.py` (coin biases by depth from a gump layer run),
  `row.sh` (one row of replications).
- `trig.c` (the successor's): the skin chain with a ring of past states, fall and death records (coins, layers, pushes) and
  replay tests (own state / other states, own coins / fresh coins, lag and depth knock-outs, transplants by depth or by
  rim band); header comment = exact definitions. `anat.py` (coin and layer tables), `warn.py` (the state's warning),
  `feat.py` (feature regressions, bootstrap errors of the death profile), `tx.py` (transplant tables). `isd.c`:
  importance sampling with tilted coin biases (the check of the obstruction). `data/trig/`: every table quoted in
  "The anatomy of a fall". Run scripts: `research/scratch/blast/ffs/trig/run[A-G].sh`, `runF2.sh`.
- `PREDICTIONS.md`: forecasts, each block committed before its runs. `data/validate_nzd_1200.txt`: my run of
  `density/validate.py`.

## The chain, exactly

Hull of radius R (cells = faces of the cubic honeycomb with |x|+|y|+|z| ≤ R; the watched face is x+y+z = R, A cells;
geometry, neighbour lists and rule are `nzd.c`'s, bit for bit gump against `reference/oracle.py`:
`python3 research/blast/density/validate.py 1200` → `VALIDATION PASSED`, re-run by me, `data/validate_nzd_1200.txt`).
Depth of a cell = (R − (x+y+z))/2. **Replaced cells** ("column A" of `density/README.md`): depth ≥ d under the watched
face and depth ≥ 3 under each of the other seven. Every generation each replaced cell is a fresh independent coin
of bias p(depth); every other cell follows gump's rule reading the coins. The real cells are a Markov chain.
Coin biases = gump's own mean density at that depth among the replaced cells, **measured at each radius**
(`NZD_LAYERS=1 nzd R brute 71RR 20000 0 1 3`, 1.0 × 10⁷ hull-generations each, then `biases.py`) **[measured]**:

| R (cells) | depth 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 9 (45) | 0.4167 | 0.4168 | 0.4145 | | | | | | | | |
| 11 (63) | 0.4165 | 0.4157 | 0.4157 | 0.4166 | 0.4149 | | | | | | |
| 13 (84) | 0.4165 | 0.4156 | 0.4157 | 0.4157 | 0.4156 | 0.4165 | 0.4150 | | | | |
| 15 (108) | 0.4164 | 0.4155 | 0.4156 | 0.4156 | 0.4156 | 0.4157 | 0.4156 | 0.4164 | 0.4151 | | |
| 17 (135) | 0.4164 | 0.4156 | 0.4157 | 0.4156 | 0.4156 | 0.4156 | 0.4156 | 0.4157 | 0.4155 | 0.4164 | 0.4151 |

The profile does not move with the radius (± 0.0002): 0.4164 at depth 4, 0.4156 below, and the mirror image of depths
3, 4 (0.4151, 0.4164) under the opposite face. Rows at 45 and 63 cells use the `density` rows' strings (the same to
± 0.0001) so that they can be compared with them; rows at 84 cells use the R = 13 line.

A life: 512 lanes start from soups (density 0.35), a lane is restarted from a soup when any face is empty, and is
counted from age 201 (as `nzd.c`'s brute path). ln τ = ln(counted lane-generations / deaths of the watched face).
The other seven faces keep three real layers; their deaths end a life without a watched death (censoring).
One difference from `nzd.c`'s loop: the coins are drawn just before the step that reads them
(`noise_full(); step(); observe()`) instead of just after the step before; the chain of the real cells is the same
(a lane's first generation reads coins instead of soup in the replaced cells; nothing else differs).

## The estimator, exactly (`ffs.c`)

Progress coordinate m = the watched face's population p (default; options: a weighted sum with the populations of
real layers beneath, a running mean). A = {m ≥ λ_A}, λ_A = the living mean (rounded), λ_0 = mean − 1.5 s.d.
(both from generations 50–149 of the basin run, before anything is counted); levels λ_0 > λ_1 > … > death.

1. **Basin run**: the brute run above, G0 generations. A lane is armed when m ≥ λ_A. An armed lane with m ≤ λ_0 (or
   an empty face) is a *crossing*: it is disarmed and, if counted, N0 += 1 and its state **one generation earlier**
   (lookback K = 1) is stored. Flux = N0 / E.
2. **Stage i**: M_i trials. A trial draws a stored state of level i − 1 uniformly (with replacement), loads its real
   cells into a lane (fresh coins follow from the chain), and runs until the face is empty or m ≤ λ_i (success; the
   state one generation earlier is stored for level i), or another face is empty (failure), or m ≥ λ_A (failure).
   With K = 1 the trial's first generation replays the parent's crossing: for d ≥ 3 the face and the other faces one
   generation later are functions of the real cells alone (they read depths ≤ 2), which the program asserts on every
   trial (`mismatch 0` in every row). So the chain is "real cells", the coordinate of a state is "m one generation
   later", and clones differ from their parent one generation earlier than a clone made at the crossing would.
   A parent whose crossing already lies at or below λ_i succeeds without being run.
3. **Levels**: before stage i, MP = M/20 pilot trials from the same store run to death or return; λ_i = the 0.1-quantile
   of their lowest m; if a tenth of them die, the stage is the last (target: empty face). Pilot trials are discarded.
4. **Estimate of one replication**: rate = (N0/E) ∏ S_i/M_i. **Unbiased [proved, standard]**: with h(x) = P(death
   before return to A | x), γ̂_i·mean_{store i} h is a martingale in i for any levels chosen without looking at the
   stage's own trials (every success is stored, every trial draws its parent independently), so E[rate] = E[(N0/E)
   · mean_{store 0} h] = the stationary rate of deaths (up to the ratio N0/E of the basin run, 10⁵–10⁶ crossings).
5. **Errors**: every replication (own seed, basin run, levels, trials) is one independent estimate of the rate;
   ln τ = −ln(mean rate), error = standard error of the mean rate / mean rate, from the scatter of the replications
   only (`pool.py`; it also prints a jackknife error and the mean of the single ln τ as a check on skewness).

`M_i = M · max(1, M1F / 2^(i−1))`: the first stages get more trials, because that is where the variance is (below).

## Validation against brute force [measured]

`sh research/blast/ffs/row.sh v45_d4 9 4 1 11001 40 20000 100000 1 4:0.4168,5:0.4168,6:0.4145` and likewise (settings in
each file's GEOM line; `data/rows/`), then `python3 research/blast/ffs/pool.py research/blast/ffs/data/rows/*.txt`.
"Brute, same runs" = watched deaths / exposure of the replications' own basin runs.

| chain | splitting (replications) | brute, same runs (deaths) | `density` row | referee's row |
|---|---|---|---|---|
| 45 cells, d = 4 | **9.8234 ± 0.0095** (40) | 9.8189 ± 0.0070 (20,415) | 9.8212 ± 0.0062 | 9.826 ± 0.004 |
| 45 cells, d = 3 | **9.9765 ± 0.0093** (40) | 9.9920 ± 0.0076 (17,241) | 9.9869 ± 0.0068 | 9.988 ± 0.005 |
| 63 cells, d = 4 | **13.6590 ± 0.0124** (40) | 13.6566 ± 0.0324 (954) | 13.649 ± 0.012 (two rows) | 13.647 ± 0.018 |
| 63 cells, d = 3 | **13.9346 ± 0.0158** (40) | 14.0176 ± 0.0388 (665) | 13.9283 ± 0.0234 | 13.945 ± 0.024 |
| 63 cells, d = 6 (K = 2) | **13.6689 ± 0.0182** (40) | 13.5867 ± 0.0313 (1,023) | 13.6429 ± 0.0203 | |
| 45 cells, d = 4, `ffr` K = 3 | **9.8231 ± 0.0060** (20) | 9.8151 ± 0.0099 (10,247) | 9.8212 ± 0.0062 | |

Gump: 9.8177 ± 0.0036 (45), 13.633 ± 0.001 (63). The two largest deviations from the same runs' brute counts are
2.0 and 2.3 errors with opposite signs (63 cells, d = 3 and d = 6); against the `density` rows every row is within
1.0 error. The brute counts per replication are not over-dispersed (variance/mean 0.69-1.46 over 40 replications).
Every `ffs` row has `mismatch 0` (the replayed crossing reproduced in every trial).

## 84 cells [measured]

| row | settings | ln τ | s.d. of one replication | lane-generations |
|---|---|---|---|---|
| `p84_d4_s21001` | d = 4, K = 1, G0 = 60,000, M = 150,000, M1F = 16, 30 replications | **18.153 ± 0.068** | 0.34 | 1.92 x 10^9 |
| `e84_d4_s20001` | G0 = 20,000, M = 200,000, M1F = 8, 24 replications | 18.003 ± 0.163 | 0.62 | 0.90 x 10^9 |
| `e84_d4pt25_s20101` | the same with stage probability 0.25 | 18.283 ± 0.221 | 0.58 | 0.99 x 10^9 |

Inverse-variance combination 18.142 ± 0.061; gump 18.141 ± 0.005. Brute of the 30 basin runs: 18.24 ± 0.30 (11
deaths). d = 5, 6, 8 at 84 cells: not run (a d = 6 row is queued, see below).

## Efficiency, and why it stops [measured]

Gain = e^(ln τ) / (error^2 x lane-generations) (1 = brute force): 45 cells 0.39 (`v45_d4`), 1.5 (`ffr45_K3`); 63 cells
3.4 (`v63_d4`); 84 cells 3.2 (`e84_d4`), 8.4 (`p84_d4`, basin three times longer). At fixed settings the variance of
one replication falls like 1/M of the first stage (0.31 at M_1 = 10^5, 0.078 at 1.6 x 10^6, 63 cells).

- Scatter of ln nu(level) between replications, level by level (`e84_d4`): 0.002, 0.004, 0.014, 0.028, 0.052, 0.13,
  0.22, 0.62 from the first level to death; 63 cells: 0.001, 0.003, 0.009, 0.024, 0.053, 0.078. It doubles per
  level (stage probability 0.1), so the variance grows by 4 where brute force's cost grows by 10.
- Carriers (`data/carriers63.txt`, `carriers.py`): numbers of item 3; before the fall the face's history is normal
  (30.4, 31.5, 30.3, 30.7, then 33.7, then 19.1).
- Coarser coordinates do not cure it (63 cells, M = 30,000, 20 replications each, scratch `out/rc_*`, `out/rw_*`):
  s.d. of one replication 0.61 (population), 0.52-0.36 (running means), 0.34 (+ half of layer 1), 0.45-0.61
  (+ layers 1-3 with various weights); no lookback (K = 0) 0.56.
- Fresh coins and the face (`data/replay63.txt`): started 2 generations before a crossing, a clone's face differs
  from the parent's at the crossing in 8-35% of cases (by 1.1 cells) and misses the level in 9-11%; started 3
  before, in 59-84% (by 1.9-2.5 cells), missing in 33-50%.
- Resampled lookback (`ffr.c`; 63 cells, G0 = 5,000, M = 30,000, 30 replications each): s.d. of one replication 0.45
  (K = 1), 0.26 (K = 2), 0.17 (K = 3) at 16, 19, 69 cpu-seconds: K = 2 is 2.6 times better than K = 1 per cpu-second,
  K = 3 1.7 times. Attempts per accepted clone: 1.13-1.30 (K = 2), 4-12.5 (K = 3), 380 at K = 4 (one replication,
  stage 2; the unconditional value 1/nu(17) is 283). **Caution**: the three small `ffr` rows at 63 cells with K >= 2
  read 13.693 ± 0.048, 13.705 ± 0.034 (d = 4) and 13.803 ± 0.067 (d = 6, K = 3) against 13.654 ± 0.008 and 13.647:
  all high, together +0.06 ± 0.026. Heavy tails with 20-30 replications, or a small bias of `ffr` at K >= 2 that I
  have not found by reading the code. At 45 cells K = 3 reads 9.8231 ± 0.0060 (on the brute values) but K = 2
  (`pp45r_d4_s41001`, 40 replications, finished 05:33) reads **9.8352 ± 0.0070** against 9.8082 ± 0.0070 for its own
  basin runs (2.7 errors) and 9.8195 ± 0.0027 for all brute values of this chain pooled (2.1 errors). **Treat `ffr`
  as not validated; every number in "In brief" is from `ffs` except where `ffr` is named.** The running row
  `pp63r_d4_s42001` (40 replications, K = 2, the allocation of `v63_d4`) decides it: it must read 13.654 ± 0.012.

## Dips and their deadliness [measured]

`python3 research/blast/ffs/levels.py research/blast/ffs/data/rows/v63_d4_s12001.txt` (likewise `v45_d4`, `e84_d4`):
nu(L) and q(L) = rate / nu(L) by level. 63 cells: nu(23) = 3.013e-2 (± 0.02%), nu(17) = 3.531e-3, nu(12) = 3.76e-4,
nu(8) = 5.18e-5, nu(4) = 6.56e-6 (± 1%); q = 3.9e-5, 3.3e-4, 3.1e-3, 0.0226, 0.178, and q(1) = 0.78 (the known death
from one cell: 0.77). 84 cells: nu(13) = 8.55e-6 (± 1.4%), nu(9) = 1.10e-6, nu(5) = 1.45e-7; q(13) = 1.8e-3,
q(9) = 0.0138, q(5) = 0.105 (with this row's own rate; 12% lower with gump's). Each live cell lost costs 0.5 in
ln nu at every size. Not checked: errors of q (they are the errors of the rate).

## How a face dies (first look, 63 cells) [measured]

`python3 research/blast/ffs/paths.py research/scratch/blast/ffs/out/paths63_s6201.txt` (24,000 paths of 8 replications,
2,123 distinct ancestors, effective number of families 116): the mean population is normal until about 17
generations before the empty face and then fades (0.9 of the mean at -12, 0.7 at -8, 0.44 at -5, 0.13 at -2); a
single death contains a one-generation fall of 15 cells (median; quartiles 10-21) = 0.48 of the living mean, from
a population at the mean (31), ending 5-10 generations before the end; 39% have a generation >= 0.60 A in their last
12; median 9 generations from the last normal generation to empty; rim rows and interior fall together (occupancy
ratios equal to 0.01 at every lag); lopsidedness of the half-empty face 0.34 against 0.24 for a thinned living
face (16% beyond its 95th percentile); the two halves of the face reach half population 2 generations apart
(median of the largest of three cuts); a plane explains 13% of the variance of the cells' last-alive times (2%
shuffled). 45 cells (`out/paths45.txt`, from the `ffr` K = 2 row: 12,000 paths, 9,401 distinct ancestors, 7,261
effective families): the largest one-generation fall is 10 cells (median) = 0.46 of the living mean, from 1.06 of
the mean to 0.56; 9 generations (quartiles 6-13) from the last normal generation to empty; halves 3 generations
apart; a plane explains 19% (3% shuffled). So far the fall is the same share of the face at 45 and 63 cells and the
fade as long. 84 cells: run queued (below), not analysed.

## The anatomy of a fall (`trig.c`, `anat.py`, `warn.py`; item 2 of the successor's brief) [measured]

**Program.** `trig.c` runs the skin chain exactly as `ffs.c` does (it includes `../density/nzd.c` with `-DLIB`; the
coins of every generation are drawn just before the step that reads them), keeps the last KR full states of all 512
lanes (real cells X_s and the coins C_s drawn before the step s -> s+1), and at every counted FALL of lane l at time t
(face population <= LF while armed; armed = at or above lamA = the rounded living mean since its last fall; LF = 0
makes every death a fall) writes the populations of the face and of real layers 1-3 at lags KR..0, the bits of every
coin cell that has a real neighbour (93 at 63 cells, 27 at 45) at lags KR..1, the face's bits, and the coins' pushes
(for coin i, e_i = the number of its real readers whose next state is alive with the coin alive minus with it dead;
H = sum_i (c_i - p_i) e_i by reader depth). A control line (C) = a uniformly drawn counted lane at the same time.
**Replays** (first TRIG_NRP falls; the basin's state is saved and restored): the state at t - k is loaded into all
512 lanes and run k steps; a lane "falls at exactly step k" if p > LF at steps 1..k-1, p <= LF at step k and no other
face is empty. Variants: `own_own` (l's state and l's coins in every lane: must be all lanes; it is, in every one of the
about 55,000 (event, k) checks of all the runs quoted here, `own_own_mismatch 0`), `own_fresh` (l's state, fresh coins), `oth_own` (the other
eligible lanes' own states, l's coins), `oth_fresh` (the same lanes, fresh coins), `own_lagJ` (l's coins except lag J
fresh), `own_dD` (l's coins except depth D fresh).

**Lag 1 is a built-in control [proved]**: with d = 4 the face at t reads only depths <= 2 at t - 1, and coins (depth
>= 4) reach depth 2 one step after they are drawn, so C_{t-1} cannot change p_t. Measured: `own_lag1` = 1.0000 at every
k and both sizes; lag-1 coin means at the bias.

Runs (`research/scratch/blast/ffs/trig/runA.sh`, `runB.sh`; 45 cells: biases 4:0.4168,5:0.4168,6:0.4145; 63 cells:
4:0.4165,5:0.4157,6:0.4157,7:0.4165,8:0.4150; d = 4, DO = 3):
```sh
S=research/scratch/blast/ffs/trig; gcc -O3 -march=native -o $S/trig research/blast/ffs/trig.c -lm
TRIG_NRP=2000 TRIG_KS=3,4,5 $S/trig 11 4 3 $B63 7001 30000 17 6 > f63.txt       # falls, 63 cells (and 9 ... 7101 30000 12 6: f45)
TRIG_FSUB=1000 $S/trig 9 4 3 $B45 7211 200000 12 24 > d45p.txt                     # deaths, 45 cells, 24 lags
TRIG_FSUB=20 $S/trig 11 4 3 $B63 7311 600000 17 24 > d63p.txt                      # deaths, 63 cells (then keep D lines)
TRIG_NRP=1500 TRIG_KS=2,3,4,6,8,10,13,16,20,24 TRIG_OWNX=8 TRIG_FULLV=0 TRIG_CTRL=0 $S/trig 9 4 3 $B45 7501 60000 0 24 > dr45.txt
python3 research/blast/ffs/anat.py f63.txt; python3 research/blast/ffs/warn.py f63.txt   # tables: data/trig/
```

**What comes before a fall** (63 cells, 53,985 falls; `data/trig/anat_f63.txt`): the face is 30.4, 30.1, 29.6, 29.0,
27.5, 22.5 at lags 6..1 and 16.0 at the fall (controls 31.3 throughout); layer 1 26.9 -> 21.8 (controls 27.8); layers
2 and 3 within 1.6 and 1.0 of normal. A slide over 3-4 generations ending in a fall of 5-6 cells, not a crash from an
over-full face (the predecessor's carriers, a selected subset, did crash from 33.7). Coins: every depth-and-lag excess
within 2.2 s.e. of zero (largest 0.028 cells per event), every rim class too; D_prod = -0.0003 +- 0.0003 nats (bias-
corrected: sum over coins and lags of D(p'||p) minus #terms/2N). 45 cells (`anat_f45.txt`): the same.

**84 and 108 cells** (`runC.sh`: `TRIG_NRP=1000 TRIG_KS=3,4,5 trig 13 4 3 $B13 7701 20000 23 6`, falls to <= 23 of
84, 10,264 falls; `TRIG_NRP=600 ... trig 15 4 3 $B15 7801 20000 29 6`, <= 29 of 108, 1,666 falls; `anat_f84.txt`,
`anat_f108.txt`, `warn_f84.txt`, `warn_f108.txt`): coins before falls ordinary (largest |z| 1.9 and 2.3; D_prod =
0.004 +- 0.002 and 0.018 +- 0.020 nats); the fall's coins on independent states: enrichment 0.9, 0.9, 1.1 (84 cells)
and 0.8, 1.0, 0.8 (108 cells) for k = 3, 4, 5 (the expected number of successes is about 400 and 35, so +- 0.05 and
+- 0.17; the D(P(C|F)||P(C)) column of `anat.py` is meaningless here, phi = 0 for most falls); own state 4 generations
back with fresh coins: 0.13 (84) and 0.088 (108), i.e. ln of the mean enrichment 4.71 and 6.41 (P(F_4) = 0.0011 and
0.00014). Mean P(fall at exactly step 4 | own state), falls at 0.27 A: 0.26, 0.18, 0.13, 0.088 at 45, 63, 84, 108 cells.

**Coins alone, state alone** (2,000 replayed falls at each size; `data/trig/warn_*.txt`):

| | k = 3 | k = 4 | k = 5 |
|---|---|---|---|
| 63 cells: P(fall at k \| own state, fresh coins), mean (median) | 0.51 (0.49) | 0.18 (0.12) | 0.048 (0.029) |
| 63 cells: P(fall at k \| other states, the fall's coins) / P(... fresh coins) | 1.0 | 1.0 | 1.0 |
| 63 cells: typical state, fresh coins | 0.0036 | 0.0036 | 0.0035 |
| 45 cells: own state / typical state | 0.61 / 0.011 | 0.26 / 0.011 | 0.087 / 0.011 |
| 63 cells: own state, own coins except lag 2 / lag 3 / lag 4 fresh | 0.90 / 0.51 / - | 0.90 / 0.51 / 0.19 | |
| 63 cells: own state, own coins except depth 4 / 5 / 6+ fresh | 0.53 / 0.76 / 1.00 | 0.20 / 0.40 / 0.91 | 0.06 / 0.15 / 0.61 |

So given the state, the particular coins matter (depth 4 most, lags 3-4 most), but the same coins on another state
are worth nothing, and the coins before falls have the product law: the fall is made by coins *in combination with*
the configuration they land on. In information terms (63 cells, k = 4): -ln P(F) = 5.62 nats; E_{X|F} ln(P(F|X)/P(F))
= 3.16 nats are in the state 4 generations before (ln of the mean enrichment 3.89); D(P(C|F)||P(C)) = -ln P(F) +
E_{C|F} ln phi(C) = 0.03 nats are in the coins alone. Least squares of ln P(F|X_{t-k}) on the four populations at t - k
and their changes from t - k - 1: R^2 = 0.004-0.010 at every k and both sizes.

**What comes before a death** (45 cells: 5,082 deaths, `anat_d45p.txt`; 63 cells: 352 deaths, `anat_d63p.txt`, made
from `d63p.txt` keeping the D lines and 2% of the C lines): the face fades from the mean over about 15 generations
(45 cells: 21.3 at lag 24, 20.1 at 14, 18.1 at 10, 13.2 at 6, 6.5 at 3); layer 1 follows (19.3 -> 12.3); layers 2
and 3 stay within 2.3 and 1.1 cells of normal. Coins: no depth, lag or rim excess beyond noise (largest |z| 3.1 of
120 tests at 45 cells, 3.2 of 144 at 63); pushes H at chance at every lag; pivotal and harmful coins as in the
controls (45 cells: 21.4 and 9.25 per generation in both). D_prod over 24 lags: 0.0013 +- 0.0035 nats (45 cells),
0.02 +- 0.10 (63 cells).

**How far ahead a death is decided** (45 cells, 1,500 deaths, 4,096 fresh-coin copies of each dying lane's state;
`data/trig/warn_dr45.txt`; P(D) = 5.55e-5 the run's death rate per lane-generation):

| k (generations before death) | 2 | 3 | 4 | 6 | 8 | 10 | 13 | 16 | 20 | 24 |
|---|---|---|---|---|---|---|---|---|---|---|
| mean P(death at exactly k \| own state at t - k) | 0.985 | 0.80 | 0.44 | 0.054 | 0.0078 | 0.0022 | 5.2e-4 | 1.8e-4 | 6.9e-5 | 5.8e-5 |
| ln(mean / P(D)) | 9.78 | 9.57 | 8.97 | 6.88 | 4.95 | 3.68 | 2.25 | 1.20 | 0.22 | 0.04 |
| R^2 of ln P on the populations | 0.006 | 0.007 | 0.008 | 0.077 | 0.18 | 0.19 | 0.19 | 0.06 | 0.02 | |

(The ln of the mean enrichment is ln E[P(D|X)^2]/P(D)^2, a collision information; the mean of ln is floored by
P = 0, in 2.5% (k = 6) to 79% (k = 24) of the deaths, and is not quoted.) A 45-cell death is decided over about 16 generations, at
0.65 nats a generation on average between k = 16 and 4 and 1.0 between 8 and 4; the populations explain at most a fifth
of the warning, at k = 8-13 (fewer face cells, earlier death).

63 cells (396 deaths, `dr63.txt`, `TRIG_NRP=400 ... trig 11 4 3 $B63 7601 700000 0 24`; `data/trig/feat_dr63.txt`;
errors = bootstrap over deaths, `feat.py`):

| k | 2 | 3 | 4 | 6 | 8 | 10 | 13 | 16 | 20 | 24 |
|---|---|---|---|---|---|---|---|---|---|---|
| L(k) = ln(mean enrichment), 63 cells | 13.69 | 13.39 | 12.68 +- 0.04 | 10.39 +- 0.06 | 8.67 +- 0.09 | 7.36 +- 0.12 | 5.47 +- 0.17 | 3.82 +- 0.28 | 1.61 +- 0.50 | 0.80 +- 0.54 |
| L(k), 45 cells | 9.78 | 9.57 | 8.97 +- 0.02 | 6.88 +- 0.03 | 4.95 +- 0.04 | 3.68 +- 0.05 | 2.25 +- 0.10 | 1.20 +- 0.15 | 0.22 +- 0.08 | 0.04 +- 0.05 |
| L(2) - L(k), 63 minus 45 | | 0.09 | 0.20 | 0.40 | 0.19 | 0.23 | 0.69 | 1.41 | 2.96 | |

84 cells (464 brute-force deaths, `runF.sh`: `TRIG_UNTIL=... TRIG_NRP=1000 TRIG_KS=2,4,6,8,10 TRIG_MIX=1,3 TRIG_OWNX=8
TRIG_FULLV=0 TRIG_CTRL=0 trig 13 4 3 $B13 7901 100000000 0 12`; `data/trig/feat_dr84.txt`, `tx84.txt`, `anat_dr84.txt`):
L(k) = 18.08, 17.00 +- 0.04, 14.91 +- 0.07, 13.05 +- 0.07, 11.50 +- 0.10 (k = 2, 4, 6, 8, 10; ln tau = 18.13), so
L(2) - L(10) = 6.10 +- 0.05, 6.33 +- 0.12, 6.58 +- 0.10 at 45, 63, 84 cells: **[measured]** the last ten generations
cost a little more as the face grows, 0.012 nats per added cell against 0.21 for the whole lifetime (5-6% of the size
dependence). Face-only transplant at 84 cells: 15.58, 13.81, 12.28, 10.58, 8.98 (shares 0.86, 0.81, 0.82, 0.81, 0.78);
face + layer 1: 0.90, 0.84, 0.85, 0.86, 0.86. The face's share of the warning grows with the face (k = 6: 0.55, 0.73,
0.82 at 45, 63, 84 cells; k = 10: 0.37, 0.64, 0.78), and the face-only information grows from size to size by 3.88 and
4.63 nats (k = 6) against 3.91 and 4.42 for ln tau. Coins before the 464 deaths (12 lags): largest |z| 2.9 of 36,
pushes at chance, D_prod = -0.03 +- 0.08 nats.

63 cells again, with 1,500 deaths and 16,384 copies (`runH.sh`: `TRIG_NRP=1500 TRIG_KS=8,10,13,16,20,24 TRIG_OWNX=32
TRIG_MIX=1,3 ... trig 11 4 3 $B63 7681 3000000 0 24`; `data/trig/feat_dr63b.txt`, `tx63b.txt`, `anat_dr63b.txt`): L(k) =
8.60 +- 0.05, 7.24 +- 0.06, 5.30 +- 0.10, 3.89 +- 0.21, 1.14 +- 0.24, 0.43 +- 0.29 (k = 8, 10, 13, 16, 20, 24), the first
run's values within errors. The 63-cell excess over the 45-cell profile, L63 - L45 = 3.65, 3.56, 3.05, 2.69, 0.92,
0.39 at those k: **[measured]** the 3.9 nats by which the larger face outlives the smaller are acquired mostly between
20 and 10 generations before death. The face-only share of L falls at large k (0.72, 0.66, 0.58, 0.26 at k = 8, 10, 13,
16), face + layer 1: 0.79, 0.77, 0.78, 0.58. Coins before the 1,874 deaths of the run (24 lags): D_prod = 0.011 +- 0.018
nats (the gain bound at 63 cells is now e^0.05 = 1.05 at 2 errors); 15 of 144 depth-and-rim tests beyond 2 s.e. (6.6
if independent; the depth and rim tables share coins), 2 beyond 3, largest 3.8.

The endgame (the last ten generations) is nearly the same at 45 and 63 cells (and 84, above); the 3.9 nats by which the
63-cell face outlives the 45-cell one are acquired between 10 and about 25 generations before death (the time-domain
form of the predecessor's "q(L) does not depend on the size"). `feat.py` regressions (R^2 in-sample / 2-fold
cross-validated, ln P on: populations; + next-generation face and layer 1; + face holes, largest dead and live
clusters, number of live clusters, outer-row population): 45 cells k = 8: 0.17/0.17, 0.27/0.24, 0.30/0.28; k = 10:
0.18/0.18, 0.27/0.26, 0.31/0.30; 63 cells k = 10: 0.34/0.32, 0.49/0.44, 0.51/0.42; k = 3-4 (45 cells): <= 0.035/0.010.

**Which layers carry the warning: transplants** (`TRIG_MIX`; `runD.sh`: `TRIG_NRP=600 TRIG_KS=4,6,8,10
TRIG_MIX=1,3,7,15,31,30,28,24 TRIG_OWNX=4 TRIG_FULLV=0 TRIG_CTRL=0 trig 9 4 3 $B45 7551 30000 0 24` and `... 300 ... 11 4 3
$B63 7651 500000 0 24`; `python3 research/blast/ffs/tx.py tx45.txt`; `data/trig/tx45.txt`, `tx63.txt`). The dying
lane's real cells of some depths are copied into about 450 independent living lanes, which keep their own cells
elsewhere; fresh coins; L'(k) = ln(mean P(death at exactly step k) / P(D)), bootstrap errors over deaths; share = L'/L.

| 45 cells (600 deaths) | k = 4 | 6 | 8 | 10 |
|---|---|---|---|---|
| whole state (L) | 9.02 +- 0.03 | 6.83 +- 0.05 | 4.99 +- 0.05 | 3.77 +- 0.09 |
| face only | 5.16 (0.57) | 3.77 (0.55) | 2.41 (0.48) | 1.39 (0.37) |
| face + layer 1 | 5.71 (0.63) | 4.43 (0.65) | 3.30 (0.66) | 2.44 (0.65) |
| depths 0-2 | 6.69 (0.74) | 4.97 (0.73) | 3.70 (0.74) | 2.75 (0.73) |
| depths 0-3 (all real layers under the face) | 7.74 (0.86) | 5.66 (0.83) | 4.33 (0.87) | 3.24 (0.86) |
| all but the face | 2.10 (0.23) | 1.70 (0.25) | 1.10 (0.22) | 0.58 (0.15) |
| depths >= 2 (face and layer 1 from the other lane) | -0.31 +- 0.24 | 0.18 +- 0.13 | 0.04 +- 0.14 | 0.03 +- 0.13 |

| 63 cells (288 deaths) | k = 4 | 6 | 8 | 10 |
|---|---|---|---|---|
| whole state (L) | 12.62 +- 0.05 | 10.43 +- 0.09 | 8.81 +- 0.11 | 7.23 +- 0.14 |
| face only | 9.22 (0.73) | 7.65 (0.73) | 6.09 (0.69) | 4.60 (0.64) |
| face + layer 1 | 9.59 (0.76) | 8.24 (0.79) | 6.76 (0.77) | 5.63 (0.78) |
| depths 0-2 | 10.49 (0.83) | 8.81 (0.84) | 7.47 (0.85) | 6.00 (0.83) |
| depths 0-3 | 11.42 (0.90) | 9.43 (0.90) | 8.13 (0.92) | 6.72 (0.93) |
| all but the face | 3.30 +- 0.46 | 2.98 +- 0.39 | 2.71 +- 0.41 | no success |
| depths >= 2 | 0.41 +- 0.45 | no success | 1.80 +- 0.53 | no success (resolution about 0.5) |

Re-measured at 45 cells with another seed (`tx45b.txt`, seed 7552, 600 deaths, `data/trig/tx45b.txt`): shares 0.58,
0.54, 0.47, 0.38 (face), 0.64, 0.63, 0.65, 0.59 (face + layer 1), 0.86, 0.83, 0.87, 0.85 (depths 0-3), -0.06 to 0.02
(depths >= 2) at k = 4, 6, 8, 10: the same.

**[measured]** The warning is carried from the top: the face's own configuration holds half (45 cells) to two thirds
(63 cells) of it, the four real layers under the face 83-93%, the deep layers with a typical face and layer 1 nothing.
The parts are not additive (face alone + all but the face < whole): the face and what lies beneath act together. The
size dependence sits in the face itself: the face-only L' grows by 4.06, 3.88, 3.68, 3.21 nats from 45 to 63 cells
(k = 4, 6, 8, 10) against 3.91 for ln tau. The whole-state check (all real cells transplanted) reproduces L exactly.
Local face statistics (counts of face cells by state and number of live in-face neighbours, holes, clusters) do not
capture it: `feat.py` cross-validated R^2 <= 0.30 (45 cells) and <= 0.41 (63 cells) at k = 8-10, nothing at k = 4-6.

**The rim's part** (`TRIG_MIXC=1`, classes: face and layer 1 at rim distance 0 = the outer band, 42 of 90 cells at
45 and 51 of 126 at 63; the rest of face and layer 1 = the interior; `runE.sh`, `tx.py rx45.txt rim`; `data/trig/rx45.txt`,
`rx63.txt`; 800 and 346 deaths): L' of the outer band alone 2.29, 1.14, 0.61 (45 cells, k = 4, 6, 8) and 3.17, 2.31,
0.23 (63); of the interior alone 3.11, 2.21, 1.52 and 5.64, 4.77, 3.69; of both together 5.82, 4.45, 3.35 and 9.58,
8.16, 6.98 (errors 0.05-0.45). Re-measured at 63 cells with another seed (700 deaths, `TRIG_MIXC=1 TRIG_NRP=700
TRIG_KS=4,6,8 TRIG_MIX=1,2,3,15 TRIG_OWNX=4 ... trig 11 4 3 $B63 7671 1200000 0 24`, `data/trig/rx63b.txt`): outer band
3.17 +- 0.20, 2.10 +- 0.33, 1.25 +- 0.54; interior 5.71 +- 0.08, 4.77 +- 0.12, 3.90 +- 0.15; both 9.59, 8.11, 6.73.
**[measured]** The interior carries more than the rim band, also per cell (63 cells,
k = 4: 0.075 against 0.062 nats per transplanted cell), and the two together carry far more than the sum of their
parts: the warning is spread over the whole face and is not localised at the rim or at a patch (the face's four
sub-triangles' densities add nothing to a regression either: `feat.py`, set "regions").

**How deep the noise takes part: shallow skins** (`runG.sh`: `TRIG_FSUB=1000 trig 9 d 3
1:0.4280,2:0.4104,3:0.4145,4:0.4168,5:0.4168,6:0.4145 758d 200000 12 24`, d = 1, 2, 3; deaths 2,868, 3,622, 4,464;
`data/trig/anat_sd45_d*.txt`). With the coins directly under the face's interior (d = 1: 3 coins in layer 1 at 45 cells,
3 in layer 2) the coins before a death are NOT ordinary: in the last five generations the layer-1 coins are short by
0.06-0.11 cells per event (z = -3.5 to -6.7; bias 0.428), the layer-2 coins by 0.03-0.08 (z down to -4.9), deeper coins
nothing; D_prod = 0.033 nats. d = 2: the layer-2 coins short by 0.03-0.06 at lags 1-4 (z down to -4.4); D_prod 0.0035.
d = 3: no mean shift (D_prod 0.0044), but the coins push their depth-2 readers the wrong way two generations before
death (H = -0.145 per event, z = -5.6; at d = 4: nothing beyond 2.5). **[measured]** The noise takes part in a death
only within two layers of the face, and even there it carries a few hundredths of a nat of the 10.0-10.4 the death
costs (ln tau = 10.40, 10.17, 9.96 at d = 1, 2, 3, as in `density/README.md`).

**A learnable committor? (pilot)** (`runG.sh`: `TRIG_LBITS=1 TRIG_NRP=3000 TRIG_KS=6,8,10 TRIG_OWNX=8 ... trig 9 4 3 $B45
7591 120000 0 12`, 3,124 deaths at 45 cells with the bits of the face and layers 1-2; `OPENBLAS_NUM_THREADS=1 python3
research/blast/ffs/pilot.py cp45.txt`, `data/trig/pilot45.txt`). Ridge regression of ln P(death at exactly step k | the
state at t - k), cross-validated R^2: populations (4 features) 0.092, 0.248, 0.276 (k = 6, 8, 10); + every cell's bit
of face, layer 1, layer 2 and the face's next-generation bits (193) 0.081, 0.241, 0.262; + products of all 426
neighbouring pairs (619) 0.076, 0.234, 0.259. **[measured]** The part of the warning that the configuration carries
beyond its counts (transplants: the face alone carries half of it) is invisible to linear and pairwise-local models:
the committor is a strongly nonlinear function of the configuration. A splitting coordinate learnt this simply will
not beat the population.

**One cell decides a lot** (`runH.sh`: `TRIG_NRP=600 TRIG_KS=4,8 TRIG_OWNX=8 TRIG_NFLIP=6 TRIG_FULLV=0 TRIG_CTRL=0 trigf 9
4 3 $B45 7531 30000 0 12`; 600 deaths at 45 cells, 6 face and 6 layer-1 cells inverted in each dying state, 4,096
copies each; `python3 research/blast/ffs/flip.py fl45.txt`, `data/trig/flip45.txt`): inverting one uniformly drawn
cell of the dying state changes ln P(death at exactly step k) by 0.40 (face cell) and 0.44 (layer-1 cell) on average at
k = 4, 0.45 and 0.47 at k = 8 (pairs where both counts are >= 10; binomial noise alone 0.04 and 0.18), by more than a
factor 2 in 17-23% of the flips, and lowers the mean death probability by a factor e^0.56 and e^0.45 (face, layer 1;
k = 4), e^0.44 and e^0.38 (k = 8). Another seed (`fl45b.txt`, seed 7532, `data/trig/flip45b.txt`): 0.45 and 0.49 (k = 4),
0.48 and 0.43 (k = 8); beyond a factor 2 in 19-24%; mean lowered by e^0.65, e^0.49, e^0.47, e^0.37. **[measured]** The committor is rough: one cell of the 90 at the top moves the
fate by tens of percent, in either direction, and a random change makes a dying state less deadly. That is why
smooth models of the configuration fail (pilot above).

**The crash inside a death** (brute deaths; `d63p_D.txt`, `dr63.txt`, `d45p.txt`; largest one-generation drop of the
face in the last 24 generations): 63 cells, median 17 (quartiles 13-21; 352 deaths) and 16 (396), about 8-9
generations before death, from a face of 37 (above the mean, 31); control windows: 11 (9-13) from 38. 45 cells: 12
(9-15) against 9 (7-11). So the predecessor's crash from an over-full face (seen on splitting paths) is confirmed on
brute-force deaths; it is a larger version of an ordinary overcrowding swing, and it is not caused by the coins.

## Importance sampling over the coins: the obstruction [proved; measured inputs]

Setting: X_0 drawn from the stationary law of the basin; coins C = (C_is) of the coin cells i in generations
s = 0..g-1, independent Bernoulli(p_i) under P; D an event (e.g. "the face dies at exactly step T") measurable in X_0,
C and later coins. Q: the same, but C_is ~ Bernoulli(q_is), independent, q_is in (0,1) fixed in advance (any bias per
coin and generation, any window). W = dP/dQ(C) = prod_is r_is(C_is), r(1) = p/q, r(0) = (1-p)/(1-q).

*Unbiasedness.* E_Q[W 1_D] = E_P[1_D] = P(D) (change of measure; X_0 and later coins have the same law under both).

*Bound.* E_Q[(W 1_D)^2] = E_P[W 1_D] = P(D) E_P[W | D] >= P(D) exp(E_P[ln W | D]) (Jensen) and
E_P[ln W | D] = sum_is [p'_is ln(p_is/q_is) + (1-p'_is) ln((1-p_is)/(1-q_is))] = sum_is [D(p'_is||q_is) - D(p'_is||p_is)]
>= -D_prod, with p'_is = P(C_is = 1 | D) and D_prod = sum_is D(p'_is||p_is). Hence the relative variance of one sample
is at least e^(-D_prod)/P(D) - 1, against 1/P(D) - 1 for brute force (q = p); the cost of a sample is the same. **The
gain of any such tilt is at most (1 - P(D))/(e^(-D_prod) - P(D)) ~ e^(D_prod).** Samples sharing X_0 only add
non-negative covariances. ∎ The bound is attained only by a law whose coins are conditionally independent given D.

*Inputs [measured].* For deaths at exactly step T with a window of the last 24 generations: D_prod = 0.0013 +- 0.0035
(45 cells; < 0.012 at 2.5 errors, gain <= 1.012), 0.011 +- 0.018 (63 cells, 1,874 deaths; gain <= 1.05), -0.03 +- 0.08
(84 cells, 464 deaths, 12 lags). For falls (6 lags):
0.0000 +- 0.0003 at both sizes. A cross-entropy search in this family converges to q = p' = p: no tilt.

*Any open-loop law.* The same argument with Q any law of the window's coins chosen without looking at the state
(correlated coins allowed) gives E_P[W | D] >= exp(-D(P_D^C || P)), P_D^C = the law of the window's coins given D:
the gain is at most exp(D(P_D^C||P)), the information the coins alone carry about D. For falls it is measured by the
`oth_own` replays: D(P(C|F)||P(C)) = -ln P(F) + E_{C|F} ln phi(C) = 0.03, 0.03, 0.08 nats (63 cells, k = 3, 4, 5) and
0.00, -0.01, -0.03 (45 cells), phi from about 400 lanes each (Poisson-noisy, 1.4 and 4.4 expected successes): no
open-loop coin law over the last five generations gains more than about 8% for a fall. For deaths, `oth_own` gives
the chi-square instead (next paragraph): E_{C|D}[phi(C)] / P(D) = 1 + chi^2(P_D^C || P), and D <= ln(1 + chi^2).

*Coins alone before deaths* (`runG.sh`: `TRIG_NRP=1500 TRIG_KS=4,8,12,16,24 TRIG_FULLV=0 TRIG_CTRL=0 trig 9 4 3 $B45 7571
60000 0 24`, `data/trig/ca45.txt`): the dying lane's coins of its last k generations imposed on its ~470 eligible
independent living lanes kill them at exactly step k 21, 46, 44, 40, 44 times (k = 4, 8, 12, 16, 24; about 705,000
trials each) against 20, 38, 48, 37, 30 with fresh coins on the same lanes (and 38.6 expected from P(D) = 5.46e-5;
step 4 is too early for a typical state): ratios 1.05, 1.21, 0.92, 1.08, 1.47, pooled over k >= 8 1.14 +- 0.12.
Re-measured with another seed (`ca45b.txt`, seed 7572) and pooled (3,000 deaths, `data/trig/ca45_pooled.txt`): ratios
0.95, 1.14, 1.03, 0.91, 1.36 (k = 4, 8, 12, 16, 24), pooled over k >= 8 **1.096 +- 0.090**. So the coins of a death's
last 8-24 generations carry a chi-square of 0.10 +- 0.09 about it (below 0.28 at 2 errors): no open-loop coin law
gains more than about 1.3 for a death either [measured input; the bound itself is proved].

*Check by simulation* (`isd.c`; `runG.sh`: `isd 9 4 3 $B45 SEED 10 4000 8 12 10 DELTA4 DELTA5`, 10 replications of
4,000 trials each, deaths at exactly step 12 of a trial started from the basin; `python3 research/blast/ffs/isan.py
is45_*.txt`; `data/trig/isd45.txt`):

| tilt of the depth-4 and depth-5 coins in the last 10 of 12 steps | estimate of P(death at exactly 12) | from untilted | scoring lanes | gain |
|---|---|---|---|---|
| none | 5.51e-5 +- 0.25e-5 | | 1,045 | 1 |
| -0.05, -0.05 | 5.25e-5 +- 0.36e-5 | -0.6 errors | 1,048 | 0.28 |
| +0.05, +0.05 | 5.25e-5 +- 0.44e-5 | -0.5 | 966 | 0.13 |
| -0.10, 0 | 4.53e-5 +- 0.52e-5 | -1.7 | 1,026 | 0.08 |
| 0, -0.10 | 4.45e-5 +- 0.47e-5 | -2.0 | 1,037 | 0.10 |

**[measured]** Unbiased within errors (the basin's own death rate is 5.39e-5), and every tilt loses (gain 0.08-0.28):
the tilts do not even change how often the face dies (1,026-1,048 scoring lanes against 1,045; 966 for +0.05), they
only spread the weights.

*Beyond product laws.* A tilt may depend on the state (a feedback law q_is = q(X_s); its likelihood ratio is just as
exact). The natural feature, the coin's push on its readers, carries nothing: E[H | death] is zero at every lag (above),
so the exponential family q = sigma(logit p + beta e_i) has its cross-entropy optimum at beta = 0 to first order. What
would work is the Doob transform, a tilt proportional to the committor of the next state; it needs a model of the
committor, i.e. of the configuration features that carry the warning; the pilot ("A learnable committor?") finds none
that a linear or pairwise model can use. Not attempted.

## The price per cell as a relative entropy (item 4) [measured; the conclusion is negative]

The relative entropy of the death-conditioned law of everything that drives the chain is -ln P(D) (a tautology);
the question was whether it is carried by a shift of the coins' law (a "cheapest coin fluctuation"). It is not:
D_prod / A = 0.00003 +- 0.00008 nats per face cell (45 cells, 24 generations of 27 coins) and 0.0003 +- 0.0015
(63 cells), against 0.217. 0.217 per cell is not the relative entropy of any product-form fluctuation of the coins;
it is carried by correlations between the coins and the configuration they meet, accumulated over about 16
generations at 45 cells and 20-25 at 63 cells; the size dependence of the lifetime is acquired more than ten
generations before death (the table above).

## What this means (interpretation; labelled)

- **[measured]** On the skin chain a face is not killed by its noise. Conditioned on the face's death, the coins
  that feed it are, in every statistic tried (means by depth, lag and rim distance; their push on the cells that read
  them; their whole sequence over the last 3-5 generations tried on other states), the ordinary coins. The rare event
  is made by the deterministic rule acting on the face's own configuration, which drifts, over 15-25 generations and
  with ordinary noise beneath it, into a doomed region; the last ten generations of that drift cost the same at 45
  and 63 cells.
- **[conjectured]** The right analogy is escape from a chaotic saddle (escape rate = what the dynamics' instability
  produces minus what the surviving trajectories still carry, as in the Kantz-Grassberger relation), not a
  Freidlin-Wentzell large deviation of the noise: c = 0.217 per cell would then be a property of the top layers'
  chaotic dynamics (the face and the two layers beneath carry 73-85% of the warning), to be computed from their
  dynamics rather than from the coins' law. Not tested.
- **[measured]** For the owner's note on the isolation of the layers (`docs/OWNER-JOURNAL.md`, the first note): the
  isolation holds even for the rarest events. A face about to die carries its fate in its own configuration and the
  layer under it; the deep layers, with a typical face on top, carry none of it, and the coins beneath it look like
  any other coins.

## Scores of `PREDICTIONS.md`

1 true (9.8234 ± 0.0095 vs 9.8189 ± 0.0070). 2 true (13.659 vs 13.649). 3 **false** (0.31; 0.078 needs 16 times
the first stage). 4 true (+0.159, +0.302). 5: 84 cells true (+0.012 ± 0.068, too coarse to mean much); 108 not
measured. 6, 7, 8, 10, 12, 14: not measured. 9 **false** (± 0.068 with 30 replications; value inside the interval).
11 not measured. 13 true. 15 true (acceptance 1.000). 16 true for K = 3 (9.8231 ± 0.0060), **open for K = 2** (9.8352 ± 0.0070, 2.7 errors from its own brute). 17 first part true (0.17/0.45), second false (0.37).
18 **false** (mean acceptance 0.08-0.13 at K = 3). Not forecast and found: the one-generation fall of the carriers.
Successor's block 4: 19 true (13.6505 +- 0.0112). 20 **false** for the splitting value (150 replications: +0.081 +- 0.033,
2.4 errors); the brute count of the same chain gives -0.008 +- 0.046.
21 true. 22 **false** (neither glut nor drought: every excess within noise). 23 **false** in its main branch (enrichment
1.0; the "below 3" branch, 25%). 24 true (the product part is ~0 of 5.6 nats). 25 **false** (D_prod / A ~ 0.00003).
Block 5: 26 **false** as stated (every |z| < 3.5 held, but D_prod = 0.004 +- 0.002 and 0.018 +- 0.020 are not below
0.002; both are consistent with zero: the threshold was tighter than the samples could resolve). 27 true (0.8-1.1).
28 **false** (0.13 at 84 cells, 0.088 at 108); its second part true (0.26, 0.18, 0.13, 0.088).
Block 7: 30 **false**, 31 **false** (the interior carries more, also per cell).
Block 8: 32 true (84 cells: L(2) - L(10) = 6.58 +- 0.10), 33 true (face-only share of L(6): 0.82). Block 11: 39
**false** (-0.011 +- 0.037 with 743 deaths), 40 first part **false** (+0.032 +- 0.048 is not below -0.03), second part true.
Block 12: 41 first part **false** (k = 8: 0.45 < 0.5), second part true (k = 4: 0.40 > 0.3), third **false** (a
layer-1 cell moves it slightly more than a face cell: 0.44 and 0.47 against 0.40 and 0.45).
Block 12: 42 **false** (L63 - L45 = 3.05 and 2.69 at k = 13, 16 but 0.92 at k = 20).
Block 13: 43 true.
Block 9: 34 true (largest deviation 2.0 combined errors), 35 true (gain 0.08-0.28). Block 10: 37 **false** (d = 1
shows |z| up to 6.7 but D_prod = 0.033 < 0.05; d = 2's D_prod is 0.0035), 38 true (0.0044). 36 **false as stated**: against P(D) the
enrichments are 0.54, 1.19, 1.14, 1.04, 1.15 (k = 4, 8, 12, 16, 24), so k = 4 falls outside [0.7, 1.4] (a typical
state rarely dies within 4 steps: fresh coins on the same lanes give 0.52 too); against fresh coins on the same lanes
the ratios are 1.05, 1.21, 0.92, 1.08, 1.47.
Block 6: 29 true in all three parts (face + layer 1: 0.63-0.66 of L; depths 0-3: 0.83-0.87; depths >= 2: ~0).

## State and next steps (successor; written at 09:10 UTC)

**Stopped at 06:00 at the PI's instruction (two processes at most):** the predecessor's `ffr` queue (`chain5.sh`) after
its 63-cell check row (`rows/pp63r_d4_s42001.txt`, done); its next row `rows/pp84r_d4_s43001.part` (2 of 30 replications,
an incomplete file, not used) and the d = 6 rows at 84 cells (`p84r_d6_*`) were not produced. To restart them:
```sh
cd research/scratch/blast/ffs; B13=4:0.4165,5:0.4156,6:0.4157,7:0.4157,8:0.4156,9:0.4165,10:0.4150
FFS_K=2 FFS_M1F=16 FFS_PATHS=out/paths84.part FFS_NPATH=300 nice -n 10 ./ffr_prod 13 4 3 $B13 43001 30 60000 150000 7500 0.1 > rows/pp84r_d4_s43001.part
FFS_BIN=ffr_prod ./chunks.sh p84r_d6 13 6 3 27001 30 60000 150000 16 6:0.4157,7:0.4157,8:0.4156,9:0.4165,10:0.4150 <until-epoch>
```
**Running:** nothing (10:58 UTC; every job of this directory has ended). Raw outputs: `research/scratch/blast/ffs/trig/`
(the run scripts `run[A-H]*.sh` there reproduce every file named in this README).

**Commands for the next rows** (`row.sh TAG R D K SEED NREP G0 M M1F BIAS`; `ffs` needs 2K <= d - 1; `FFS_BIN=ffr_prod`
for the lookback variant; binaries: `gcc -O3 -march=native -o research/scratch/blast/ffs/ffs_prod research/blast/ffs/ffs.c -lm`):
```sh
B13=4:0.4165,5:0.4156,6:0.4157,7:0.4157,8:0.4156,9:0.4165,10:0.4150
B15=4:0.4164,5:0.4155,6:0.4156,7:0.4156,8:0.4156,9:0.4157,10:0.4156,11:0.4164,12:0.4151
B17=4:0.4164,5:0.4156,6:0.4157,7:0.4156,8:0.4156,9:0.4156,10:0.4156,11:0.4157,12:0.4155,13:0.4164,14:0.4151
sh research/blast/ffs/row.sh p84_d4 13 4 1 SEED 30 60000 150000 16 $B13          # 84 cells, d = 4 (about 10 cpu-min a row)
sh research/blast/ffs/row.sh p84_d5 13 5 2 SEED 30 60000 150000 16 ${B13#*,}      # d = 5: drop depth 4 from the string
sh research/blast/ffs/row.sh p84_d6 13 6 2 SEED 30 60000 150000 16 6:0.4157,7:0.4157,8:0.4156,9:0.4165,10:0.4150
sh research/blast/ffs/row.sh p108_d4 15 4 1 SEED 30 60000 150000 16 $B15         # 108 cells; d = 5, 6 as above with B15
sh research/blast/ffs/row.sh p135_d4 17 4 1 SEED 30 60000 150000 16 $B17         # 135 cells (will mostly return rate 0)
python3 research/blast/ffs/pool.py research/scratch/blast/ffs/rows/p84_d4_s*.txt  # pooled row; levels.py, paths.py likewise
```
**Pitfalls.** (1) The rate estimates are heavy-tailed: use ln of the mean rate over >= 30 replications (`pool.py`),
never the mean of ln τ; a row whose single-replication s.d. exceeds 0.3 needs about 100 replications before its
error can be believed. (2) Do not pool rows of different settings with equal weights. (3) `ffr` at K = 2 is cleared
at 63 cells (13.6505 +- 0.0112), 2.1 errors high at 45 cells; K = 3 not cleared at 63 cells. (4) A layer-weighted coordinate (`FFS_W`) with `ffr` is hopelessly slow (the layers
are not reproduced). (5) Do not rewrite a shell script that is running; do not delete a `.part` file of a live job.
(6) Path mode (`FFS_PATHS`) costs about 1.5 times a plain row.

**Next steps, in order.** (a) The obstruction closes coin tilts, and the pilot and the flips say a cheap learnt
coordinate will not do either: the committor is rough in the configuration (one cell moves it by ~50%). What is left
for 108-135 cells is a coordinate computed by simulation (a short-rollout estimate of the death probability, used
only at the levels of `ffr`, or a lookahead population), or brute force on more cores: at 84 cells the `trig` basin
gives about 500 deaths per cpu-hour (0.047 ms per 512-lane generation; 464 deaths in 55 cpu-minutes), so 108 cells
(ln tau 23.3, a layer 1.5 times larger) costs about half a cpu-hour a death [conjectured by scaling: 100 deaths, +- 0.1,
would be 50 cpu-hours], and 135 cells about 250 cpu-hours a death. (b) The skin chain at 84 cells agrees with gump by brute force (d = 4
and 6); the `ffs` value there is 1.6 errors high: re-examine the splitting estimator's heavy tail before trusting any
splitting row beyond 63 cells (another agent found the same for a 96-cell splitting excess, per its commit title).
(c) Theory: the conjectured chaotic-saddle picture ("What this means") predicts that the price per cell is a property
of the top layers' dynamics; the transplants give a handle (the face carries 78-86% of the warning at 84 cells).
(d) `research/blast/ffs2/` was not read by either agent of `ffs`.

## Not checked

- `ffr` with K >= 2 at 63 cells to better than ± 0.03; the helper-lane logic was read, not tested separately.
- 84 cells at d = 5, 8 (d = 6 only by brute force, about 330-500 deaths); 108, 135, 165 cells; second differences; the
  law. Nothing beyond 84 cells was measured except falls (to 0.27 A) at 108 cells.
- For `ffs` with K = 2 (d = 6) another face's emptying within the replayed generations is not a function of the
  stored state; the resulting error is below 7 K / tau_other-face (10^-5 at 63 cells).
- The ratio N0/E is consistent, not exactly unbiased; the ageing-in of 200 generations is `nzd.c`'s convention.
- Death paths: one ensemble at 63 cells from a 5,000-generation basin (116 effective families); errors of its
  statistics not computed; paths of gump itself not compared here (see `research/dying/`).
- `research/blast/ffs2/` was not read.
- The splitting value at 84 cells (18.2217 +- 0.0330) against the brute count (18.1299 +- 0.0367): 1.9 errors; which
  is off was not established (the brute count has no estimator to be biased; the splitting one is heavy-tailed).
- Trigger anatomy: d = 4 (and d = 1-3 at 45 cells for deaths only); deaths at 45, 63, 84 cells, falls at 45-108; falls at one level each (0.27 A); coins of the last 6 (falls) or 24
  (deaths) generations only; the push feature is the coin's effect given the other coins of its generation (not a
  predictable feature, so the beta = 0 statement is a first-order measurement, not a bound); D_prod's errors are the
  null (chi-square) errors, not bootstrapped. The obstruction is proved for state-independent tilts only.
- The replay criterion "falls at exactly step k" ignores whether the lane had visited the mean since its last fall
  (the basin's arming) within the replayed window; the comparisons are between variants with the same criterion.

## Reproduce

```sh
python3 research/blast/density/validate.py 1200                         # the stepper (nzd.c), re-run by me
S=research/scratch/blast/ffs; mkdir -p $S; gcc -O3 -march=native -o $S/ffs_prod research/blast/ffs/ffs.c -lm
gcc -O3 -march=native -o $S/ffr_prod research/blast/ffs/ffr.c -lm; gcc -O3 -march=native -o $S/nzd research/blast/density/nzd.c -lm
NZD_LAYERS=1 $S/nzd 13 brute 7113 20000 0 1 3 > lay13.txt; python3 research/blast/ffs/biases.py lay13.txt
sh research/blast/ffs/row.sh v63_d4 11 4 1 12001 40 40000 100000 16 4:0.4165,5:0.4157,6:0.4157,7:0.4165,8:0.4150
python3 research/blast/ffs/pool.py research/blast/ffs/data/rows/*.txt     # every table row above
FFS_K=2 $S/ffr_prod 11 4 3 4:0.4165,5:0.4157,6:0.4157,7:0.4165,8:0.4150 32001 30 5000 30000   # an ffr test row
FFS_FEAT=feat.txt $S/ffs_prod 11 4 3 <biases> 6101 6 5000 150000; python3 research/blast/ffs/carriers.py feat.txt
FFS_PATHS=p.txt FFS_NPATH=3000 $S/ffs_prod 11 4 3 <biases> 6201 8 5000 200000; python3 research/blast/ffs/paths.py p.txt
sh research/scratch/blast/ffs/trig/runA.sh; sh research/scratch/blast/ffs/trig/runB.sh      # the anatomy runs (a few minutes each)
```
