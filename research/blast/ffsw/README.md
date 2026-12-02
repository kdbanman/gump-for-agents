# research/blast/ffsw: wrapped faces and tubes by rare-event splitting on the skin chain

Agent `ffsw`, 2026-12-02 (stopped at 05:45 UTC on the PI's order; a queue is still running, see "State and next
steps" at the end, which is the place to start). Forecasts and their scores: `PREDICTIONS.md`.

**Short version.** The splitting estimator exists, is bit-exact and unbiased, and does not do what the brief hoped:
on a wrapped face it gains a factor 1 (63 cells) to 3–6 (84 cells) in variance over plain running, because a death
is decided by the state several generations before coins can change it. None of the open numbers (120, 126, 132
cells, long tubes, wide faces beyond 126) was reached. Measured on the way: four real layers are not enough on a
wrapped face (+0.067 ± 0.009 at 63 cells), five are; an empty band in a living tube costs 0.213 per cell, more than
the tube's death; the loop² 12 anchors fit τ ∝ A·e^(0.191 A) better than a pure exponential (2.2 σ).

## The chain [exact statement]

Vessel: 8 consecutive `{111}` layers l = 0 … 7 of gump's lattice (cubes (i,j,k) with l = i+j+k; a cell is the +a face
of a cube, doubled coordinates 2(i,j,k)+e_a), periodic in the plane under the cube translations (x, y, −x−y) with
(x, y) in the lattice spanned by (H,K) and (0,D); A = 3HD cells a layer; everything outside the 8 layers dead (T2).
Cell id = (l·HD + i'·D + j')·3 + a, i' = i mod H, j' = (j − ⌊i/H⌋·K) mod D (the ids of `density/slabgeom.py`).

**Skin chain with L real layers.** State: the configuration X of layers 0 … L−1 (L·A bits). One step: draw every
cell of layers L and L+1 as an independent coin (layer L+1 only if it exists), bias = gump's own mean density of
that layer on the same slab (mirror layers l and 7−l averaged; 12-bit thresholds, so a bias is a multiple of 1/4096),
then apply B45/S345 synchronously to layers 0 … L−1, which read layers ≤ L+1 only. Death: layer 0 empty (absorbing:
a dead face cell with no live face neighbour has at most 3 live neighbours). L = 8 is gump itself on the slab.
Gump's layer densities on (1,4),(0,21) (63 cells): 0.5172, 0.4345, 0.4056, 0.4157 for layers 0/7, 1/6, 2/5, 3/4
[measured, `data/dens_1_4_21.txt`, `data/gumpbrute_1_4_21*.txt`]; so L = 4 uses coins 0.4157, 0.4056; L = 5 uses
0.4056, 0.4345; L = 6 uses 0.4345, 0.5172.

The chain has a second absorbing class besides death **[proved for the counting, seen in the runs]**: if layers 1 … L−1
are dead and the face holds a still life of its own layer, nothing is ever born again (a cell of layer L−1 has at
most 3 coin neighbours, a cell of layer L−2 at most 1, and birth needs 4), and the face never dies. Brute-force
runs meet it about once in 3 × 10⁹ lane-generations at 63 cells (10⁻⁴ of the death rate): `ffsw … brute` restarts a
lane whose face population has not changed for 2,000 generations and removes that stretch from the exposure. Gump
on the slab has the same trap when the whole slab freezes (`dens` restarts a lane whose state repeats after 840
generations).

## The program and its validation [measured]

`ffsw.c`: 512 lanes bit-sliced (AVX-512 through gcc vector types), geometry built in the program, rule as a
full-adder network, coins from 8 xoshiro256++ streams turned into biased bits bit-serially. Modes: `dens` (gump on
the slab: layer densities, deaths of either face, optional band-hole statistics), `brute` (the chain by plain
running; optional death-aligned layer populations and movies), `ffs` (the splitting estimator below).

`python3 research/blast/ffsw/validate.py 1000 1,4,21 1,12,28 6,0,6:1 1,18,40:1` (`data/validate_1000.txt`,
VALIDATION PASSED):
- gump on the slab against `reference/oracle.py` on a covering cubic torus (N = HD cubes a side), every cell, every
  generation, 1,000 generations: (1,4),(0,21) and (1,12),(0,28) with 3 lanes, (6,0),(0,6) and (1,18),(0,40) with
  1 lane: all equal. Negative control (one neighbour entry replaced): fails at generations 1, 6, 1, 3.
- the skin chain, L = 4, 5, 6 on (1,4),(0,21): at every generation the program's full state (real layers and the coins
  it drew) is lifted into the oracle, the oracle steps once, and its layers 0 … L−1 equal the program's next real
  layers, cell for cell, 1,000 generations × 3 lanes. Negative control (one neighbour of a cell of layer L−1
  replaced): fails at generations 1, 2, 3. Coins: each coin layer's share within 5σ of its bias, no correlation
  between successive draws of a cell or between lanes, layers ≥ L+2 stay dead.
- lane tools: bit-sliced population counts and comparison masks against direct counts; store/load of a lane.

Speed on one core: 3.7 × 10⁷ lane-generations per second for gump at 63 cells (504 cells), 6.8 × 10⁶ at 240 cells.

## The estimator [exact; unbiased for the flux-times-probability form]

Fixed-effort forward flux on a coordinate g of the chain's state, a basin 𝒜 = {g ≥ λ_A} and interfaces
λ_0 > λ_1 > … > λ_m (the last one = death):
1. Basin run: 512 lanes from a 0.35 soup, 200 generations of ageing, then G0 generations. A lane is *armed* when it
   is in 𝒜; an armed lane with g ≤ λ_0 is a *crossing*: its state is stored (reservoir of 400,000) and the lane is
   disarmed. Flux Φ = crossings / lane-generations (all lane-generations after ageing; a lane that dies is
   restarted and aged again).
2. Stage i = 0 … m−1: M trials. Each draws a stored state of interface i uniformly with replacement, loads it into a
   free lane (fresh coins) and runs until g ≤ λ_{i+1} (success: the state is stored for interface i+1) or g ≥ λ_A
   (failure; a trial longer than 3,000 generations is a failure too: the face sits in the immortal class). A stored
   state already at or below λ_{i+1} succeeds at once. Exactly M trials are launched and all are run to their end.
   P̂_i = successes / M.
3. 1/τ̂ = Φ̂ · Π P̂_i.

Why this is right: in the stationary chain with restarts every death has a last visit to 𝒜, after which it crosses
each interface once without returning; so deaths per generation = (first crossings of λ_0 since 𝒜 per generation) ×
P(reach death before 𝒜 | such a crossing), exactly, **whatever the coordinate**. The product Π P̂_i with a fixed
number of trials per stage and uniform resampling is the unnormalised Feynman–Kac particle estimate, unbiased for
that probability given crossing states drawn from the stationary crossing law (fixed-effort splitting; a stage with
no success returns rate 0). Φ̂ is a count over a fixed time. ln τ̂ then carries the Jensen bias −var/2, negligible
when the error is small. Errors: REPS independent replications of the whole estimate (own basin run each); the
program prints the mean and standard error of ln τ̂ and the ln of the mean rate. It also prints, per stage, the
number of distinct λ_0-ancestors ("roots") of the stored states: the estimate cannot be better than a plain count of
that many events.

Three coordinates were built (all functions of the chain's state, or of the state and independent auxiliary coins):
- `ffs`: g = the population the face has at the next generation (the state is stored one step back; the face at t+1
  is a function of X_t, at t+2 of X_t and, for L = 4, of the coins of time t; for L = 5, 6 the face at t+2 is still a
  function of X_t alone). `run.sh H K D L REPS G0 M SEED ZA Z0 DLAM` (λ_A = μ − ZA·σ, λ_0 = μ − Z0·σ, or `=N`).
- `ffsphi`: g = Φ = Σ over the clusters of the next face (connected through the 6 in-layer neighbours) of
  s(size), s = 0.105, 0.456, 1.29, 2.0, 2.55, 3.1, 4.0, 4.6, 5.3, 5.9, 6.5, 7.0 for sizes 1 … 12 and 0.6·size beyond
  (−ln of the report's chances that a cluster of that size fails to regrow the face, smoothed), Φ = ∞ when the
  population exceeds PMAX = A/3. `MODE=ffsphi run.sh H K D L REPS G0 M SEED PHIA PHI0 DPHI`.
- `ffslook`: g = U_t = the smallest face population met by ONE clone of X_t run LK generations on its own coins and
  then discarded (−1 once the face is dead). (X_t, U_t) is a Markov chain, so the identity holds; a state is stored
  LK generations before a population interface would see the fall. `ffsw H K D ffslook SEED REPS L BIASES G0 M
  LAMA LAM0 DLAM LK`.

## Result 1. Splitting does not reach beyond plain running on a wrapped face [measured]

All rows: `python3 research/blast/ffsw/summary.py` (files `data/ffs*_*.txt`; each line of the table gives the
replication scatter, what plain running would give on the same basin exposure, and the ratio of variances).
Chain L = 5; "gain" = (error of plain running on the basin's exposure / scatter of one replication)².

| face | coordinate, λ_0 | replications | ln τ | gain | crossings → roots of the deaths (first replication) |
|---|---|---:|---|---:|---|
| 63 cells (1,4),(0,21) | next population, 23 | 8 | 13.140 ± 0.071 | 0.06 | 4,841,741 (400,000 stored) → 134 |
| 63 | next population, 11 | 8 | 13.134 ± 0.018 | 1.0 | 24,618 → 1,452 |
| 63 | clusters Φ, 6 | 8 | 13.216 ± 0.029 | 0.4 | 65,130 → 1,066 |
| 63 | clusters Φ, 4 | 8 | 13.165 ± 0.018 | 1.0 | 15,935 → 1,320 |
| 63 | clone look-ahead (6 generations), 14 | 8 | 13.148 ± 0.012 | 2.1 per particle-generation, 0.3 per step computed | 345,226 → 1,936 |
| 84-cell tube (1,12),(0,28) | next population, 15 | 3 | 17.330 ± 0.078 | 3.6 | 8,927 → 203 |
| 84-cell tube | clusters Φ, 8 | 3 | 17.328 ± 0.088 | 2.9 | 27,503 → 195 |
| 84-cell tube | clusters Φ, 6 | 3 | 17.396 ± 0.061 | 6.4 | 5,801 → 184 |

- **The estimator is unbiased in practice**: at 63 cells its five versions agree with plain running of the same chain,
  13.1564 ± 0.0130 (`data/brute_1_4_21_L5_s51.txt`), within 0.4, 1.0, 1.9, 0.4 and 0.5 combined errors; at 84 cells the
  nine replications pool to 17.352 ± 0.043 against gump's 17.3175 ± 0.0031.
- **It buys nothing at 63 cells and a factor of 3 to 6 in variance at 84.** The reason is in the last column: the
  stored states of the deaths descend from a few hundred to a thousand crossing states, about as many as the deaths
  plain running meets in the same basin run (399–426 at 63 cells, 12–24 at 84). From a crossing state the outcome is
  almost a function of the state: with interfaces two cells apart the number of roots falls by the stage's own
  success probability at every stage down to about 10 cells (38,519 → 14,853 → 6,217 → 2,779 → 1,439 → 794 with
  P̂ = 0.42, 0.40, 0.39, 0.42, 0.43), i.e. the clones of one state succeed or fail together.
- **Why [the first part proved, the rest measured]**: (i) a clone cannot differ from its parent on the face for one
  generation (L = 4) or two (L = 5, 6): the face at t+1 reads layers 0–2 of X_t and the face at t+2 layers 0–4, and
  coins enter at layer L; (ii) the death is the report's boom and bust, here on the chain: in 87% of 927 deaths of
  the 63-cell face (L = 4) the population has reached 44 or more within the last 30 generations (median 47 = 0.746·A,
  a level the living face exceeds 0.09% of the time), it stood at 33 one generation earlier and at 14 one generation
  later, and the face is empty 6 generations (median) after the peak (`dying.py` on the movie of
  `ffsw 1 4 21 brute 31 1000000 4 0.41573,0.40575 hist MOVIE`); so the whole descent takes about as long as a clone
  needs to diverge, and the rare part (the over-full generation) comes in one step from an ordinary face.
  The commitment table below says how early the death is decided.
- The point of no return read from the stages (63 cells, λ_0 = 11 run): a first descent to ≤ 5, ≤ 3, ≤ 1 cells ends in
  death with probability 0.21, 0.46, 0.86.

## Result 2. Four real layers are not enough on a wrapped face; five are [measured, 63 cells; 84 cells below]

Plain running, `ffsw 1 4 21 brute SEED GENS L BIASES` and `ffsw 1 4 21 dens SEED GENS` (rows `data/*brute_1_4_21*.txt`,
pooled by `summary.py`); anchor 13.1622 ± 0.0007:

| real layers | deaths | ln τ | minus the anchor | minus this program's gump |
|---|---:|---|---|---|
| 4 (coins 0.4157, 0.4056) | 13,800 | 13.2291 ± 0.0085 | **+0.067 ± 0.009** | +0.077 ± 0.011 |
| 5 (coins 0.4056, 0.4345) | 5,936 | 13.1564 ± 0.0130 | −0.006 ± 0.013 | +0.004 ± 0.015 |
| 6 (coins 0.4345, 0.5172) | 5,939 | 13.1559 ± 0.0130 | −0.006 ± 0.013 | +0.004 ± 0.015 |
| 8 = gump, this program | 17,872 | 13.1524 ± 0.0075 | −0.010 ± 0.008 | |

The density agent's +0.029 ± 0.023 for four layers was a first sight of the same excess. With five layers the
face at t+2 is still a function of the real layers alone, which may be why the fifth layer matters (the report's
"breath of at least four layers", with a fifth seen over-full by its referee).

## Result 3. An empty band in a living tube costs more per cell than the tube's death [measured]

Gump itself (no coins) on the 240-cell tube (2,2),(0,40) (shortest loop² 12, 20 lattice units long), 5.12 × 10⁹
lane-generations, both faces, 80 positions: `sh research/blast/ffsw/holes.sh 2 2 40 11 5000000` (and seed 12),
`python3 research/blast/ffsw/bands.py 2 2 40 30 81`. A band = all face cells in w consecutive bins (3 cells a bin on
average) of the coordinate along the tube; ρ(n) = frequency, per position and generation, of a band of n cells
with no live cell.

| n (cells) | 30 | 36 | 42 | 48 | 54 | 60 | 66 | 72 | 78 | 84 |
|---|---|---|---|---|---|---|---|---|---|---|
| −ln ρ | 9.670 | 11.041 | 12.374 | 13.684 | 14.979 | 16.262 | 17.540 | 18.818 | 20.109 | 21.44 ± 0.10 |
| marginal cost per cell (last 6 cells) | 0.2360 | 0.2286 | 0.2222 | 0.2183 | 0.2159 | 0.2138 | 0.2130 | 0.2131 | 0.2151 ± 0.0010 | 0.221 ± 0.015 |

(errors below 0.001 where not given: half the difference of the two seeds). The marginal cost falls from 0.236 to
**0.2130 ± 0.0003 at 63–72 cells and does not fall further** (0.2143 ± 0.0016, 0.2151 ± 0.0010 at 75, 78). Forms
fitted on 30 ≤ n ≤ 81 (Poisson weights, relative χ² on 9 widths): a + c·n + b·e^(−n/n0): c = 0.2122, n0 = 12 cells,
χ² 8.6; a + c·n + b/n: c = 0.2066, χ² 17; a + c·n + α·ln n: c = 0.1916, α = 1.21, χ² 98; a + c·n: χ² 12,139. Counting
only bands that were not empty one generation earlier gives the same curve shifted by 0.53 (plateau 0.2125–0.2128,
`bands.py 2 2 40 30 81 new`).

Reading: the forecast "the marginal cost of a band hole on a long tube tends to the slope of the tube's lifetime"
(0.2019 between 84 and 96 cells, 0.2001 between 108 and 126) is **refuted at the sizes reached**: at 66–78 cells a
band hole costs 0.213 per cell. At equal cell count the band is rarer than the death: −ln ρ(84) = 21.44 against
ln τ = 17.32 for the 84-cell tube, and the gap grows by about 0.011 per cell. So a tube does not die like a hole of
its own size inside a larger face; hole statistics of large living faces cannot stand in for lifetimes. (Conjectured
reason, not tested: the fragments a bust leaves need five to seven generations to die, during which living
neighbours refill a band from both ends, so an empty band of n cells needs a bust wider than n by an amount that
grows with the number of fragments.)

## Result 4. The lifetimes of the loop² 12 tubes fit a power of the area in the prefactor [fit to the project's anchors]

`python3 research/blast/ffsw/tubefit.py [gpu|cpu|none]` on 78, 84, 96, 108, 126, 132 cells (16.0932 ± 0.0093,
17.3175 ± 0.0031, 19.7405 ± 0.0059, 22.1557 ± 0.0121, 25.7572 ± 0.0320, 26.9057 ± 0.0584):

| form | c | χ² / dof | at 120 cells | at 162, 198, 240 |
|---|---|---|---|---|
| a + c·A | 0.20163 ± 0.00033 | 5.86 / 4 | 24.575 | 33.04, 40.30, 48.77 |
| a + c·A + ln A | 0.19103 ± 0.00033 | 0.81 / 4 | 24.550 | 32.87, 39.95, 48.17 |
| a + c·A + α·ln A | 0.191 ± 0.005, α = 1.01 ± 0.45 | 0.81 / 3 | 24.550 | 32.87, 39.95, 48.16 |

The six lifetimes prefer τ ∝ A·e^(0.191·A) to a pure exponential by Δχ² = 5.1 (2.2 σ, one extra number); they do not
establish it. If it holds, "the tube's price per cell keeps falling" is the 1/A of a prefactor and its limit is
0.191 [conjectured]. On the 120-cell tube the law without that point says 24.550: the card's 24.5086 ± 0.0169 is
2.4 errors below, its CPU code's 24.594 ± 0.040 1.1 above; with the card's point α = 1.40 ± 0.39 and χ² = 4.1 / 4,
with the CPU point α = 0.89 ± 0.43 and χ² = 1.9 / 4. **This does not decide between the two.**

## State and next steps (written at 05:40 UTC for a successor who has only the repository)

**Still running when this was written** (one process at a time, everything under `research/scratch/blast/ffsw/out/`,
nothing is copied into the tracked tree; kill with `kill 27891 26596` if not wanted):
- PID 26596: `ffsw 1 4 28 ffsphi 21 12 4 0.41582,0.40564 2000000 100000 9 6 0.75` → `out/ffsphi_1_4_28_L4_s21_phi6.txt`
  (L-test at 84 cells, four layers, 12 replications; expected finish 05:45 UTC).
- PID 27891: `research/scratch/blast/ffsw/queue_final.sh` (the script is the list), in order, expected finish 06:50 UTC:
  `out/validate_final.txt` (validate.py 300 on the final source); `out/ffsphi_1_4_28_L5_s22_phi6.txt` (L-test at 84
  cells, five layers); `out/commit_1_4_21_L5.txt`, `out/commit_1_12_28_L5.txt` (commitment tables: the chance that a
  clone of the state k generations before a real death also dies, k = 1 … 23; forecast 16); `out/gumpbrute_3_0_{7,8,
  9,10}_s10{1,2,3,4}.txt` (gump's lifetimes of the loop² 9 tubes of 63, 72, 81, 90 cells; forecast 19; ln τ_face is on the
  BASIN line); `out/brute_1_12_28_L5_s91.txt` and `movie_84tube.bin` (death movies of the 84-cell tube);
  `out/ffsphi_1_17_32_L5_s41_phi9.txt`, `out/ffsphi_1_16_36_L5_s42_phi10.txt` (the 96- and 108-cell tube anchors, 4
  replications each, with the 84-cell tube's coin biases 0.4053, 0.4340; forecast 17).
- To fold them in: `cp research/scratch/blast/ffsw/out/{ffsphi_1_4_28,ffsphi_1_1[67],commit_,gumpbrute_3_0,brute_1_12_28}*.txt
  research/blast/ffsw/data/ && python3 research/blast/ffsw/summary.py && python3 research/blast/ffsw/dying.py
  research/scratch/blast/ffsw/movie_84tube.bin 7`, then score forecasts 2, 3, 16–19 in `PREDICTIONS.md`.

**What is validated.** Stepper and chain: bit-exact against the oracle with negative controls (`data/validate_1000.txt`,
commit d2bb9ed; geometry, rule, step and coins are textually unchanged since, checked with diff; the final source's
own run is `out/validate_final.txt`, not seen by me). Estimator: against plain running of the same chain at 63 cells
(five versions, table of Result 1) and against gump's anchor on the 84-cell tube (17.352 ± 0.043 against 17.3175).
Not validated: 45 cells (forecast 1's other half), any face above 84 cells, L = 4 or 6 inside the estimator.

**Commands for the next rows** (build: `gcc -O3 -march=native -o research/scratch/blast/ffsw/ffsw
research/blast/ffsw/ffsw.c -lm`; `run.sh` measures gump's layer densities for the lattice first and uses layers 5, 6):
```sh
R=research/blast/ffsw/run.sh
# pilot: read the "basin:" line; choose PHI0 so that the flux is 1e-5 .. 1e-4 per lane-generation (84 cells: PHI0 = 6 -> 1.1e-5, 8 -> 5.4e-5)
MODE=ffsphi TAG=_pilot sh $R 1 18 40 5 1 200000 2000 1 15 12 0.75
MODE=ffsphi TAG=_phi12 sh $R 1 18 40 5 8 16000000 200000 51 15 12 0.75     # 120-cell tube (anchors 24.5086 +- 0.0169 / 24.594 +- 0.040)
MODE=ffsphi TAG=_phi12 sh $R 1 19 42 5 8 16000000 200000 52 15 12 0.75     # 126 cells (25.7572 +- 0.0320)
MODE=ffsphi TAG=_phi13 sh $R 1 20 44 5 8 16000000 200000 53 16 13 0.75     # 132 cells (26.9057 +- 0.0584)
# long tubes of loop^2 12: (1,13),(0,54) 162, (1,16),(0,66) 198, (2,2),(0,40) 240 cells; loop^2 9: (3,0),(0,D), 9 D cells; loop^2 16: (1,20),(0,80) 240
# wide faces: (6,0),(0,6) 108 (anchor 22.5405), (7,0),(0,7) 147, (8,0),(0,8) 192, (9,0),(0,9) 243 cells
```
**Expect them not to work as they stand.** One replication of 16,000,000 generations is 8 × 10⁹ lane-generations,
about 10 minutes on one core, in which plain running meets 0.2 deaths of the 120-cell tube; with the gain seen so far
(1 at 63 cells, 3–6 at 84; the 96- and 108-cell rows in the queue will say how it grows) eight replications give
± 0.15 at best, not the ± 0.03 that would tell 24.509 from 24.594. Beyond about 150 cells the basin run no longer
meets the over-full generation at all (its frequency falls like e^(−0.08 A)), and no interface can be placed before
it: it comes in one step from an ordinary face.

**Pitfalls.** (1) The chain has an immortal class (a face still life over dead layers; "The chain" above): trials are
cut at 3,000 generations and counted as failures, `brute` restarts stuck faces; a first look-ahead run hung on one
before the limit existed. (2) L = 4 is not gump on wrapped faces (Result 2); use 5. (3) `ffslook` costs 1 + LK steps
per particle-generation. (4) Population counters are 9 bits: A ≤ 511. (5) Φ's cluster scores and PMAX = A/3 are
choices; they change the variance, never the mean. (6) The reservoir of crossing states holds 400,000; a λ_0 that is
crossed more often wastes the basin run. (7) `bands.py` takes its errors from the scatter of the files: keep the
files of equal length. (8) Coin biases are 12-bit and must be measured per lattice (`run.sh` does it; the queue's
96- and 108-cell rows borrow the 84-cell tube's).

**With three more hours, in order.** (1) Read the commitment tables. If the chance p(k) passes through middle values
over several generations (say 0.9 → 0.01 between k = 4 and k = 10), build the ladder that the single-clone
look-ahead only hints at (gain 2.1 per particle at 63 cells): score a state by the share of m ≈ 16 clones that bust
within LK generations, interfaces on that share, one stage a generation. If p(k) falls from 1 to nothing within two
generations, stop: no splitting in time can work, and say so. (2) Read the gain at 96 and 108 cells; if it does not
at least triple per 12 cells, the 120-cell question belongs to the GPU (exposure), not to splitting. (3) The loop² 9
tube rows: do their chords fall with length like c + 1/A (Result 4)? Add 99 cells (`ffsw 3 0 11 dens SEED 60000000`,
about 40 minutes). (4) Band holes on girths 9 and 16 and round the 9 × 9 torus (`holes.sh 1 27 81 31 5000000`,
`holes.sh 1 20 80 21 5000000`, `holes.sh 9 0 9 41 5000000`; 7 minutes each) to see whether the hole price 0.213
depends on girth. (5) A static route to large faces would need the frequency of the over-full generation AND its
deadliness there; the report's fitted kill law is the only handle so far.

## Not checked

- Nothing above 84 cells by splitting; none of the brief's open numbers (3a–3d) and no path ensemble of a long tube
  or a wide face (item 4): the deaths looked at are the 63-cell face's (927, chain L = 4), which repeat the report's
  boom and bust and add nothing to it.
- The L-test at 84 cells, the commitment tables, the loop² 9 tubes, the 96/108-cell gains: queued, not seen.
- 45 cells; L = 6 beyond 63 cells; whether five layers stay enough as the face grows.
- The band-hole spectrum is one lattice, two seeds; its rise beyond 75 cells (2 σ) and its girth dependence are open.
- The fit of Result 4 uses the project's anchors as given, on tori of different twist; α is not established.
- This program's gump at 63 cells is 13.1524 ± 0.0075, 1.3 errors below the anchor 13.1622; one of its two seeds
  alone is 2.6 errors low (13.1284 ± 0.0128). Taken as chance.
- The immortal class was met once in 3 × 10⁹ lane-generations (face of 9 cells); its rate was not measured.

## Reproduce

```sh
python3 research/blast/ffsw/validate.py 1000 1,4,21 1,12,28 6,0,6:1 1,18,40:1
S=research/scratch/blast/ffsw; gcc -O3 -march=native -o $S/ffsw research/blast/ffsw/ffsw.c -lm
$S/ffsw 1 4 21 dens 12 6000000; $S/ffsw 1 4 21 brute 41 6000000 4 0.41569,0.40564      # Result 2 (L = 5: 0.40564,0.43454; 6: 0.43454,0.51720)
$S/ffsw 1 4 21 ffs 1 8 5 0.40564,0.43454 400000 100000 =28 =23 2                         # Result 1, first row (=11 for the second)
MODE=ffsphi TAG=_phi4 sh research/blast/ffsw/run.sh 1 4 21 5 8 400000 100000 5 7 4 0.5
$S/ffsw 1 4 21 ffslook 11 8 5 0.40576,0.43457 400000 100000 22 14 2 6
MODE=ffsphi TAG=_phi6 sh research/blast/ffsw/run.sh 1 12 28 5 3 1000000 100000 7 9 6 0.75
sh research/blast/ffsw/holes.sh 2 2 40 11 5000000; python3 research/blast/ffsw/bands.py 2 2 40 30 81      # Result 3
python3 research/blast/ffsw/tubefit.py none; python3 research/blast/ffsw/summary.py                        # Result 4; all tables
```
