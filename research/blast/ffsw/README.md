# research/blast/ffsw: wrapped faces and tubes by rare-event splitting on the skin chain

Agent `ffsw` and its successor, 2026-12-02 (the first agent was stopped at 05:45 UTC; the successor continued from
the repository alone). Forecasts and their scores: `PREDICTIONS.md`. "State and next steps" at the end is the place
to start.

**Short version.** The splitting estimator exists, is bit-exact (re-validated on the final source) and unbiased for the
rate, and does not do what the brief hoped: on a wrapped face it gains a factor 1 (63 cells) to 2–3 (84 and 96 cells)
in variance over plain running. **The decisive diagnostic (Results 5–7) says why, and that no coordinate of the kinds
tried can do much better.** Along real death paths the committor q (the chance that a clone of the state, on fresh
coins, dies too) is exactly 1 for the last two generations, passes through middle values for about three generations
(median, at 63, 84 and 96 cells), and climbs from the floor (an ordinary state) to e^−3.8, e^−4.7 to −5.3 and e^−5.8
to −7.5 (two seeds) in the one or two generations before the over-full face is fixed, while every population the
state determines looks ordinary and the coins look ordinary too: the rarity is paid in the arrangement of the hidden
layers 2–4 (redrawing layer 4 alone at the moment the boom is fixed divides the death chance by 8, 20, 41 at 63, 84,
96 cells). The variance gain of any estimator that counts crossings of a level and estimates their death chance is at
most 1/E[q at the crossing over death paths] (proved under stated hypotheses); for the population and cluster-score
coordinates that cap is **2.3, 2.8, 3.4 at 63, 84, 96 cells**; clone look-aheads see the hidden climb and their caps
grow, but per step computed they stay at **≤ 3.9 (one clone) and ≤ 2.4 (16 clones) at 96 cells**, about 10 and 6 at
120 by extrapolation, against the 10³ the 120-cell question needs. Perturbing real cells at the branch point biases
the rate by a factor 0.56–0.72 (63 cells); a uniform coin tilt finds nothing (0.018 nats). None of the open numbers
was reached; they need exposure on an independent code (section "The 120-cell tube"). Measured on the way: four real
layers are not enough on a wrapped face (+0.067 ± 0.009 at 63 cells, +0.115 ± 0.025 at 84 with 36 replications: the
excess grows with the face, at 1.5–1.9 errors), five are (−0.006 ± 0.013, −0.016 ± 0.024; plain running of the
chain at 96 cells 19.675 ± 0.071 against gump's 19.7405); splitting rows whose replications hold few deaths' worth
read high by half their variance (+0.46 at one death's worth, 400 replications), which explains the 96- and 108-cell
rows (28 replications at 96 cells pool to 19.835 ± 0.048 by the ln of the mean rate); the loop² 9 tube rows measure
firewalls, not face deaths; an empty band in a living tube costs 0.213 per cell; the loop² 12 anchors fit
τ ∝ A·e^(0.191 A) better than a pure exponential (2.2 σ).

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
running; optional death-aligned layer populations and movies), `ffs`, `ffsphi`, `ffslook` (the splitting estimator
below), `commit` (aggregate commitment tables) and `qpath` (the committor along death paths, Result 5).

`python3 research/blast/ffsw/validate.py 1000 1,4,21 1,12,28 6,0,6:1 1,18,40:1`: VALIDATION PASSED on the first
source (`data/validate_1000.txt`, commit d2bb9ed) and **again on the final source** (`data/validate_final_1000.txt`,
run at 05:38 UTC on the source of commit 2093218, whose build is byte-identical to the binary the queue ran; the
`qpath` mode added since lies outside the `-DLIB` part the validation compiles, which is unchanged; the queue's own
`validate.py 300 1,4,21 1,12,28` passed too):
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
| 84-cell wide face (1,4),(0,28) | clusters Φ, 6 | 12 | 17.536 ± 0.037 | 2.5 | 7,604 → 267 |
| 84-cell tube with the 96-cell settings (`ffsw 1 12 28 ffsphi 61 8 5 0.40533,0.43402 2000000 200000 12 9 0.75`) | clusters Φ, 9 | 8 | 17.408 ± 0.046 | 2.1 | 114,261 → 344 |
| 96-cell tube (1,17),(0,32) (the queue; coin biases of the 84-cell tube) | clusters Φ, 9 | 4 | 20.173 ± 0.131 | 4.1 | 33,111 → 142 |
| 96-cell tube again, seed 51 (`ffsw 1 17 32 ffsphi 51 8 5 …`, same settings) | clusters Φ, 9 | 8 | 19.872 ± 0.102 | 2.5 (cap 3.4 ± 0.4) | 33,276 → 167 |
| 96-cell tube, seeds 71 and 81 (eight each) | clusters Φ, 9 | 16 | 19.706 ± 0.065, 19.880 ± 0.090 | 5.2, 3.2 | |
| 108-cell tube (1,16),(0,36) (the queue; same biases) | clusters Φ, 10 | 4 | 22.455 ± 0.178 | 10.9 | 20,259 → 74 |

- **The estimator is unbiased in practice**: at 63 cells its five versions agree with plain running of the same chain,
  13.1564 ± 0.0130 (`data/brute_1_4_21_L5_s51.txt`), within 0.4, 1.0, 1.9, 0.4 and 0.5 combined errors; at 84 cells the
  nine replications pool to 17.352 ± 0.043 against gump's 17.3175 ± 0.0031.
- **The 96- and 108-cell rows read high, and why [measured].** First 96-cell row: 20.173 ± 0.131 (replications
  20.05, 19.86, 20.40, 20.38; `ffsw 1 17 32 ffsphi 41 4 5 0.40533,0.43402 4000000 200000 12 9 0.75`); 108 cells:
  22.455 ± 0.178 against 22.1557 (22.81, 22.53, 22.52, 21.96; `ffsw 1 16 36 ffsphi 42 4 5 0.40533,0.43402 8000000
  200000 13 10 0.75`).
  - *The chain is gump there.* Plain running of the same chain on the 96-cell tube (the basin of the 96-cell q-paths,
    `ffsw 1 17 32 qpath 213 150000000 5 0.40532,0.43402 100 …`: 100 deaths in 64,867,143 generations × 512 lanes,
    exposure counted as 512 × (generations − 232)) gives 19.62 ± 0.10, and with the second seed (215: 100 deaths in
    72,114,477 generations) **19.675 ± 0.071** against gump's 19.7405; on the 84-cell tube four
    plain runs of the chain (the death movies, the two q-path seeds, the commitment table: 552 deaths) pool to 17.308 ±
    0.043 against 17.3175.
  - *A replication that holds few deaths' worth of exposure reads ln τ too high, though its rate is unbiased.* 400
    replications each at 63 cells (`ffsw 1 4 21 ffsphi 401 400 5 0.40564,0.43454 5000 20000 7 4 0.5` and seed 501 with
    G0 = 1000; `data/ffsphi_1_4_21_G*.txt`) against the chain's plain running 13.1564 ± 0.0130: with a basin of about 5
    deaths' worth (G0 = 5,000) the mean of ln τ̂ is 13.247 ± 0.021 (+0.091) and the ln of the mean rate 13.172 ± 0.018
    (+0.015); with about 1 death's worth (G0 = 1,000) 13.614 ± 0.057 (+0.46) and 13.173 ± 0.040 (+0.017). The scatter
    of one replication is 0.41 and 1.15, and the excess of the mean of ln τ̂ is about half its square (Jensen). The
    96- and 108-cell replications hold about 5.5 and 1 deaths' worth (2.0 × 10⁹ and 4.1 × 10⁹ lane-generations against
    τ ≈ 3.7 × 10⁸ and 4.2 × 10⁹), so their mean ln τ̂ is expected about 0.1 and 0.4 high. Rule for any splitting row:
    size the basin to tens of deaths' worth, or report the ln of the mean rate over many replications.
  - *The 96-cell reruns* (seeds 51, 71, 81, eight replications each; `data/ffsphi_1_17_32_L5_s*_phi9.txt`): 19.872 ±
    0.102, 19.706 ± 0.065, 19.880 ± 0.090. **All 28 replications pooled by the ln of the mean rate: 19.835 ± 0.048**,
    +0.094 ± 0.048 above gump (2.0 errors) and +0.16 ± 0.09 above the chain's plain running (19.675 ± 0.071); without
    the first four, 19.791 ± 0.047. In the same regime at 63 cells blocks of twelve replications are unbiased this
    way (+0.005 ± 0.016, scatter 0.093). [measured] So the first row's +0.43 was mostly a fluctuation of four
    replications on top of the Jensen excess of the mean of ln τ̂; what remains is two errors, not resolved.
  - *Not the settings:* the 84-cell tube with the 96-cell settings (PHIA 12, PHI0 9, M 200,000, eight replications)
    reads 17.408 ± 0.046 (+0.091 ± 0.046; forecast 34 true at 1.96 errors).
  - *Not the spread of the crossing states:* with the runs' own basins (Φ ≥ PHIA) the spread of q among crossing states
    is C = 5–6 at 63 cells, 16–40 on the 84-cell tube and 47 at 96 (`python3 research/blast/ffsw/qskew.py NPZ PHIA PHI0
    N …`, `data/qskew.txt`), so a replication's crossing states act as n_eff = N/C ≈ 150 to 10⁴ independent ones
    (708 at 96 cells): root-level scatter 0.01–0.08 and no skew. The replication scatter (0.10–0.4) is the stages'.
- **It buys nothing at 63 cells and a factor of about 3 in variance at 84** (the 3–6 of three replications is within the noise; twelve replications give 2.8 ± 1.2; Result 6 bounds it by 2.8). The reason is in the last column: the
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
  needs to diverge, and the over-full generation comes in one step from an ordinary-looking face. Results 5–7 refine
  this: the rarity is paid in the two generations before the over-full face is fixed, in the hidden layers.
- The point of no return read from the stages (63 cells, λ_0 = 11 run): a first descent to ≤ 5, ≤ 3, ≤ 1 cells ends in
  death with probability 0.21, 0.46, 0.86.

## Result 2. Four real layers are not enough on a wrapped face; five are [measured, 63 and 84 cells]

Plain running, `ffsw 1 4 21 brute SEED GENS L BIASES` and `ffsw 1 4 21 dens SEED GENS` (rows `data/*brute_1_4_21*.txt`,
pooled by `summary.py`); anchor 13.1622 ± 0.0007:

| real layers | deaths | ln τ | minus the anchor | minus this program's gump |
|---|---:|---|---|---|
| 4 (coins 0.4157, 0.4056) | 13,800 | 13.2291 ± 0.0085 | **+0.067 ± 0.009** | +0.077 ± 0.011 |
| 5 (coins 0.4056, 0.4345) | 5,936 | 13.1564 ± 0.0130 | −0.006 ± 0.013 | +0.004 ± 0.015 |
| 6 (coins 0.4345, 0.5172) | 5,939 | 13.1559 ± 0.0130 | −0.006 ± 0.013 | +0.004 ± 0.015 |
| 8 = gump, this program | 17,872 | 13.1524 ± 0.0075 | −0.010 ± 0.008 | |

**At 84 cells** (wide torus (1,4),(0,28), splitting on Φ with λ_0 = 6, twelve replications each, `ffsw 1 4 28 ffsphi 21 12 4
0.41582,0.40564 2000000 100000 9 6 0.75` and `… ffsphi 22 12 5 0.40564,0.43455 …`; rows `data/ffsphi_1_4_28_L*.txt`;
anchor 17.5387 ± 0.0031): four layers 17.6157 ± 0.0361, **+0.077 ± 0.036**; five layers 17.5355 ± 0.0366, **−0.003 ±
0.037**; four minus five +0.080 ± 0.051. A second batch of twelve each (seeds 23 and 24, `data/ffsphi_1_4_28_L*_s2[34]
_phi6.txt`): 17.634 ± 0.047 and 17.528 ± 0.035; a third (seeds 25 and 26): 17.711 ± 0.047 and 17.504 ± 0.051.
**Pooled, 36 replications each: four layers 17.654 ± 0.025 (+0.115 ± 0.025), five layers 17.523 ± 0.024 (−0.016 ±
0.024), four minus five +0.131 ± 0.035**; by the ln of the mean rate 17.643 ± 0.025 (+0.104) and 17.513 ± 0.023
(−0.026), difference +0.130 ± 0.034 (each replication holds about 25 deaths' worth, so the Jensen excess is about
0.01). [measured] Five layers are gump at 84 cells (to ± 0.025). The four-layer excess is +0.10 to +0.12 ± 0.025 at 84
cells against +0.067 ± 0.009 at 63 (four minus five: +0.13 ± 0.035 against +0.073 ± 0.016): it grows with the face,
at 1.5 to 1.9 errors — "in proportion to A" (+0.089 at 84) fits within one error, "constant" does not [weak]. So on
wrapped faces the skin a face needs thickens as the face grows, at least from four layers to five.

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

## Result 5. The committor along real death paths: middle values for three generations, after the rarity is paid [measured]

`ffsw H K D qpath SEED GENS 5 BIASES NDEATH 20 32768 40 STATES > TXT` runs the chain (L = 5) plainly until NDEATH deaths,
keeps the real layers of the 31 states before each, and for every one of them runs clones on fresh coins (512 at a
time, until 40 have died or 32,768 have run): q_d(k) = share of clones of the state k generations before death d whose
face is empty within k + 20 generations. `python3 research/blast/ffsw/qpath.py TXT STATES` gives the tables
(`data/qpathtab_1_4_21.txt`, `data/qpathtab_1_12_28.txt`; rows `data/qpath_*.txt`; the state files are 0.4 MB and
regenerate exactly from the command: seeds 211 and 212, `ffsw 1 4 21 qpath 211 4000000 5 0.40564,0.43454 300 20 32768
40 …`, `ffsw 1 12 28 qpath 212 30000000 5 0.40532,0.43402 150 20 32768 40 …`). 300 deaths of the 63-cell face, 150 of
the 84-cell tube. A state none of whose clones died is shown as ln(0.5/32768) = −11.09; the "floor" is the chance that
an ordinary state dies inside the window, (k + 20)/τ ≈ e^−9.5 at 63 cells, below the resolution at 84.

| k (generations before the empty face) | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|
| 63 cells: median ln q | 0 | −0.01 | −0.25 | −0.80 | −1.76 | −3.46 | −5.59 | −8.53 | −9.30 | −9.70 (floor) |
| 63 cells: share of deaths with 0.1 < q < 0.9 | 0 | 0.23 | 0.72 | 0.82 | 0.63 | 0.34 | 0.23 | 0.16 | 0.13 | 0.04 |
| 84-cell tube: median ln q | 0 | −0.02 | −0.26 | −0.70 | −1.65 | −3.03 | −5.76 | −9.15 | ≤ −11 | ≤ −11 |
| 84-cell tube: share with 0.1 < q < 0.9 | 0 | 0.21 | 0.73 | 0.81 | 0.59 | 0.41 | 0.28 | 0.19 | 0.19 | 0.08 |
| 96-cell tube: median ln q | 0 | −0.02 | −0.33 | −0.94 | −1.88 | −3.64 | −4.76 | −8.45 | ≤ −11 | ≤ −11 |
| 96-cell tube: share with 0.1 < q < 0.9 | 0 | 0.27 | 0.76 | 0.79 | 0.56 | 0.37 | 0.24 | 0.16 | 0.11 | 0.05 |

Aligned on the boom (the largest face population in the last 30 generations; median 47 of 63 cells and 62 of 84, at
k = 6 in the median), j = generations before the boom:

| j | +4 | +3 | +2 | +1 | 0 (the boom) | −1 | −2 |
|---|---|---|---|---|---|---|---|
| 63 cells: median ln q | −9.30 | −6.64 | −3.84 | −1.98 | −1.08 | −0.46 | −0.19 |
| 84-cell tube: median ln q | ≤ −11 | −9.01 | −4.70 | −2.76 | −1.35 | −0.94 | −0.41 |
| 96-cell tube: median ln q | ≤ −11 | ≤ −11 | −5.82 | −3.22 | −2.02 | −1.27 | −0.70 |
| second seeds, 84 / 96 cells | ≤ −11 / ≤ −11 | −9.01 / ≤ −11 | −5.26 / −7.51 | −3.01 / −4.01 | −1.68 / −2.12 | | |

Per death (quantiles in `qpathtab_*`): the last k with q ≥ 1/2 has median 5, 5, 4 (63, 84, 96 cells); the number of
generations with 0.1 < q < 0.9 has median 3 at all three (mean 3.41, 3.74, 3.48); the largest one-generation rise of
ln q has median 4.14, 4.74, 5.07, about 0.45 of the whole rise, two generations before the boom (median). The 96-cell
tube (1,17),(0,32): `ffsw 1 17 32 qpath 213 150000000 5 0.40532,0.43402 100 20 32768 40 …` (100 deaths;
`data/qpath_1_17_32_L5.txt`, `data/qpathtab_1_17_32.txt`). [measured] The steepest step grows with the face, by about
0.045 per cell; the state that fixes the boom sits at ln q = −3.84, −4.70 (second seed −5.26), −5.82 (−7.51): the
median of a hundred-odd paths moves by half an e-fold or more between seeds.
- **[measured] A second, independent run agrees**: the predecessor's aggregate commitment table (`ffsw 1 4 21 commit 81
  20000000 5 0.40576,0.43457 4000 64`, mode `commit`, 4,000 deaths, 64 clones a state; `data/commit_1_4_21_L5.txt`)
  has mean p = 0.709, 0.462, 0.277, 0.166, 0.108, 0.073 at k = 4 … 9 against 0.722, 0.472, 0.258, 0.164, 0.114, 0.077
  here (differences within one error of the 300-death means, ± 0.017); on the 84-cell tube (`ffsw 1 12 28 commit 82
  6000000 5 0.40533,0.43402 400 64`: 99 deaths in its 6 × 10⁶ generations; `data/commit_1_12_28_L5.txt`) 0.661, 0.454,
  0.281, 0.153, 0.106, 0.077 against 0.706, 0.482, 0.295, 0.208, 0.130, 0.092 (largest difference 1.4 errors).
- **[proved, and seen]** q = 1 for k = 1, 2 (all 1,600 such states of the five q-path runs): with five real layers the face two
  generations ahead is a function of the state.
- **[measured] The fate is not sealed long before the coins can act:** q leaves 1 at k = 3, the first generation coins
  can reach the face, and passes through middle values for about three generations. A ladder in time has room there.
- **[measured] But the rarity is paid before that, in two generations the face does not show.** The state two
  generations before the boom fixes the over-full face (j = +2); from the floor to that point ln q climbs by about 6
  (63 cells) and more than 6 (84) in the two generations j = +4 → +2, i.e. while the coins fill the hidden layers 2–4
  (the report's breath), with the face still ordinary. The middle values come afterwards, during the bust (j ≤ +1),
  where only the last 3–4 e-folds remain.
- **[measured] The face and everything determined by the state look ordinary during that climb**
  (`python3 research/blast/ffsw/qhidden.py …/qfeat_1_4_21.npz …/qfeat_1_12_28.npz`, `data/qhidden.txt`; mean z-scores
  of populations against the states k ≥ 20 of the same paths): at j = +3, where ln q is already −6.6 (63 cells) and
  −9.0 (84), the populations of layers 0–4 now, of layers 0–2 one generation ahead and of the face two ahead are all
  within 0.6 standard deviations of the living mean (layers 1–4 +0.23 to +0.55, the faint trace of the breath); at
  j = +2 the face two generations ahead (the boom) stands at +2.8 and +3.2 standard deviations.
- **[measured] Deterministic features do not see the climb.** Least squares of ln q on the populations of layers 0–4
  now, layers 0–2 one generation ahead, the face two ahead and the cluster scores of the next two faces
  (`python3 research/blast/ffsw/qfeat.py 1 4 21 TXT STATES`, `data/qfeat_*.txt`): R² = 0.85 (63) and 0.92 (84) overall,
  but a residual scatter of 2.9 and 2.8 e-folds among the states the fit places at ln q in [−8, −6), 2.2 and 1.6 in
  [−6, −4) (0.6 where q > e^−1).

## Result 6. What any splitting can gain, read from the death paths [the bound exact; its values measured]

For a coordinate ξ, a basin ξ ≤ b and a level θ > b: on every death path take the state at its last first crossing of θ
since a visit to the basin (the state a forward-flux run would store for this death), q its committor, and E_d the mean
over deaths. Any estimator that counts first crossings of θ by plain running and then estimates the death chance of the
crossing states (forward flux, fixed-effort splitting, look-ahead clones), even at no cost, has per crossing a relative
variance at least E_c[q²]/E_c[q]² (the count and the spread of q among crossing states; E_c = over crossings), where
plain running has 1/E_c[q]; the death paths weight crossing states by q, so the ratio is **G = 1/E_d[q]**, an upper
bound on the variance gain. C = E_d[q]·E_d[1/q] = E_c[q²]/E_c[q]² measures the spread (1: all crossing states equally
close to death).

*The bound [proved under two hypotheses, stated].* Let first crossings of θ since the basin occur at rate r per
lane-generation, with states X_i, and let q(X) = P(death before the next visit to the basin | X); every death has
exactly one such last crossing, so 1/τ = r·E_c[q]. Hypotheses: (H1) in an exposure T the crossings are a Poisson
number of independent draws from the crossing law (they are rare and separated by returns to the basin); (H2) given
the crossing states, the estimator is unbiased for (1/T)·Σ_i q(X_i) (true of fixed-effort splitting with uniform
resampling, of any number of clones per state, of look-ahead coordinates). By the law of total variance its variance is
at least Var((1/T)·Σ_i q(X_i)) = (r/T)·E_c[q²], a relative variance of E_c[q²]/(rT·E_c[q]²), whatever is spent after the
crossings; plain running over the same T has relative variance 1/(rT·E_c[q]). The ratio is E_c[q]/E_c[q²], and since
a death's last crossing is drawn from the crossing law weighted by q, E_c[q²]/E_c[q] = E_d[q]. ∎ The bound counts only
the basin run's exposure; any cost of the stages lowers the gain further. The basin is ξ at or below its median over
the paths' states k ≥ 20; an estimator whose basin lies nearer θ re-arms later in the descent, stores a state nearer
death and has a lower cap. The cap ignores the cost of estimating the crossing states' fate, which is what splitting
spends its effort on.
`python3 research/blast/ffsw/qbound.py research/scratch/blast/ffsw/qfeat_H_K_D.npz` (from `qfeat.py`; tables
`data/qbound_*.txt`, bootstrap errors over deaths):

| coordinate | G at 63 cells | G at the 84-cell tube (in the rows that say so: the 96-cell tube) | C where G is largest (63 / 84 or 96) |
|---|---|---|---|
| face population next generation (`ffs`), any level | ≤ 2.3 ± 0.1 | ≤ 2.8 ± 0.2 | 130–140 / 440–1050 |
| cluster score Φ of the next face (`ffsphi`), any level | ≤ 2.3 ± 0.1 | ≤ 2.8 ± 0.2 | 130–140 / 430–910 |
| the same two at the 96-cell tube (seeds 213 / 215) | | ≤ 3.4 ± 0.4 / 3.5 ± 0.4 | 550–760 / 1015 |
| face two generations ahead ≥ θ (the boom), θ = 0.54–0.67 A | ≤ 24 | ≤ 52 | 260–300 / 430–550 |
| fitted score of Result 5, θ = −8 / −5 / −3 | ≤ 11 / 3.7 / 2.4 | ≤ 14 / 4.1 / 2.7 | 96 / 135 at θ = −8; 16 / 117 at −5 |
| share of 16 clones that die within the window (binomial from the measured q; clones free) | ≤ 4.5 ± 0.2 | ≤ 4.3 ± 0.4 | 3.8 / 3.4 |
| one clone's smallest face over 6 generations (`ffslook`; arm ≥ 0.35 A, cross ≤ 0.22 A) | ≤ 11.8 ± 1.1 | ≤ 22.5 ± 3.6 (second seed 22.6 ± 4.2) | |
| share of 16 clones that bust (face ≤ 0.22 A within 6 generations) ≥ 1/16 / ≥ 8/16 (the predecessor's proposed ladder) | ≤ 69 ± 11 / 12 ± 1 | ≤ 135 ± 60 / 26 ± 3 (second seed 270 ± 68 / 25 ± 4) | |
| at the 96-cell tube: one clone / 16 clones bust ≥ 1/16 / 16-clone death share / exact committor e^−8, e^−6 (seed 213) | | ≤ 27 ± 7 / 235 ± 108 / 4.3 ± 0.4 / 78 ± 18, 22 ± 4 | |
| the same, second seed 215 (`ffsw 1 17 32 qpath 215 …`, `data/q*_1_17_32_s215.txt`) | | ≤ 32 ± 9 / 390 ± 200 / 4.3 ± 0.4 / 70 ± 21 | |
| the exact committor, θ = e^−8 / e^−6 / e^−4 (not computable) | ≤ 127 / 29 / 8.1 | ≤ 61 / 23 / 8.7 | 7.4 / 12.6 at e^−8; 4.1 / 3.4 at e^−6 |

- **[measured] The bound agrees with the measured gains:** 1.0 (population, λ_0 = 11), 1.0 and 0.4 (Φ at 4 and 6) at 63
  cells against bounds of 1.6–1.9; at 84 cells the twelve-replication four-layer run on the wide face (Φ at 6) has
  gain 2.8 ± 1.2 (sd of a replication 0.125 against 0.209 for plain running on its exposure), the bound for the tube
  1.8–2.7 (Φ = 6 lies between two tabulated levels). The 3-replication gains of Result 1 (2.9–6.4) are within the
  noise of a variance estimated from three numbers.
- **[measured] Clones see the hidden climb; nothing cheaper does, and clones cost what they reveal.** The look-ahead
  rows (`python3 research/blast/ffsw/qlook.py 1 4 21 TXT STATES 0.40564,0.43454 6 22 14 8` and the same with `2 16`;
  at 84 cells `… 1 12 28 … 0.40532,0.43402 6 29 19 …`; `data/qlook_*.txt`; spread over 8 and 2 independent sets of
  clones; bootstrap errors over deaths; at 84 cells two seeds of death paths, 212 and 214): a clone's bust shows the
  coming boom while the face is ordinary, so these caps are high and **grow with the face** (one clone 11.8, 22.5,
  27; 16 clones 69, about 200 (the two seeds 135 ± 60 and 270 ± 68), 235 ± 108 at 63, 84, 96 cells), where the
  population, cluster-score and death-share caps grow slowly or not at all (2.3, 2.8, 3.4; 4.5, 4.3, 4.3). But
  evaluated every generation of the basin run they cost 1 + M·LK steps a generation, so per step computed the caps
  are ≤ 1.7, 3.2, 3.9 (one clone) and ≤ 0.7, about 2, 2.4 (16 clones × 6 generations) at 63, 84, 96 cells; the
  measured one-clone run had 2.1 per basin generation (cap 11.8) and 0.3 per step computed. [conjectured] Extrapolated at the growth seen from 84 to 96
  cells (about e^(0.04 A)), at 120 cells they are about 10 (one clone) and 6 (16 clones) per step computed:
  two orders of magnitude short of the 10³ the 120-cell question needs, and caps, not gains (evaluating the clones
  only every third generation would raise them about threefold).
- **[measured] Where a cheap crossing is early enough to pay** (the boom, the fitted score at −8), its crossing states
  differ in q by C ≈ 100–550, so each later stage collapses onto few roots — the "clones of one state succeed or fail
  together" of Result 1, now measured as a number.
- **[conjectured] So no splitting on the coins of this chain, with a coordinate built from what the state shows or
  from clones, can reach the 120-cell question** (which needs a gain of about 10³ per unit of computation, see the
  section on it below). The exact committor would allow tens to a hundred at a fixed level, not 10³, and estimating
  it costs clones by the thousand where it matters (q ≈ e^−6).

## Result 7. What could work instead, and what perturbing real cells costs [measured where stated]

The brief's alternatives, against the findings above:
- **Perturbing real cells at the branch point** (so that clones diverge at once instead of after two generations)
  changes the chain, and the hidden layers are exactly where the rarity sits. Measured on the 300 death paths of the
  63-cell face (`python3 research/blast/ffsw/qperturb.py 1 4 21 TXT STATES 0.40564,0.43454 0.4157 2048`,
  `data/qperturb_1_4_21.txt`; 2,048 clones per state and perturbation, window k + 20 as in qpath), the death chance of
  the clones when, at the moment of cloning, layer 4 is replaced by coins of its density ("redraw") or one random cell
  of layer 4 is flipped ("flip one"), against the unperturbed q:

  | j (generations before the boom) | 0 | 1 | 2 (fixes the boom) | 3 | 4 |
  |---|---|---|---|---|---|
  | mean q, unperturbed | 0.401 | 0.244 | 0.0744 | 0.00728 | 0.00026 (floor) |
  | redraw layer 4: ratio of means | 0.66 | 0.62 | **0.12** | **0.048** | 0.18 (floor) |
  | flip one cell of layer 4: ratio | 0.99 | 0.97 | 0.92 | **0.82** | 0.78 (floor) |

  On the 84-cell tube (`python3 research/blast/ffsw/qperturb.py 1 12 28 TXT STATES 0.40532,0.43402 0.4153 2048`,
  `data/qperturb_1_12_28.txt`, 150 death paths) the redraw ratios are 0.56, 0.46, **0.050, 0.032** at j = 0 … 3 and
  the flip-one ratios 0.99, 0.97, 0.91, 0.97 (± 0.05 at j = 3, where q is 0.0018); on the 96-cell tube
  (`data/qperturb_1_17_32.txt`, 100 paths) 0.55, 0.40, **0.024**, and at j = 3 no clone of 200,000 died (ratio below
  0.03), flip-one 0.99, 0.95, 0.88, 0.71 ± 0.08; the second 96-cell seed (`data/qperturb_1_17_32_s215.txt`) 0.53,
  0.51, **0.030** and again no clone dying at j = 3. [measured] The deepest real layer carries a growing share of the
  death chance: at the state that fixes the boom a factor 8, 20, 41 at 63, 84, 96 cells (one wide face, two tubes),
  about e^(0.05 A) — a quarter of the price per cell sits, at that moment, in layer 4 alone.
  [measured; errors about 2% on the flip ratios and 8% on the redraw ratio at j = 3 (counting)] The deepest real
  layer carries a factor 8 of the death chance at the state that fixes the boom and a factor 21 one generation
  earlier; a single flipped cell of it costs 8–18% per branching there. A splitting that perturbed one cell per
  branching at j = 3, 2, 1, 0 (and 4) would multiply the rate by 0.82 · 0.92 · 0.97 · 0.99 = 0.72 (0.56 with j = 4),
  +0.33 to +0.57 in ln τ [conjectured from the per-branching ratios at 63 cells], four to seven times the 0.085 at
  stake at 120 cells.
- **A shallower skin (L = 4)** lets coins reach the face one generation sooner, but it is not gump (Result 2: +0.067
  at 63 cells, +0.086 at 84). **A deeper skin (L = 6)** has the same two coin-free generations as L = 5 (the face at
  t+3 reads layers 0–6 of t, and layer 6 is a coin layer for both) and hides more. Neither changes the obstruction,
  which is not the delay but the spread C of q among the states a coordinate cannot tell apart.
- **Splitting on what precedes the boom** needs a coordinate that reads the breath in layers 2–4 two to three
  generations before the over-full face. Its ceiling is the exact committor's row of Result 6 (≤ 127, 61–84, 70–78 at
  63, 84, 96 cells for θ = e^−8, with C = 7–13 there because q rises by e^2–e^4 in single generations): tens, not the 10³
  that the 120-cell question needs; and the populations, cluster scores and look-ahead faces leave 2.8 e-folds of
  scatter in exactly that range (Result 5).
- **Importance sampling of the coins** (tilt the coin bias of layers 5–6 towards dense during a breath and carry the
  likelihood ratio) is exact, but the weight's second moment per tilted generation is (1 + δ²/(p(1−p)))^(2A), e.g. 5.6
  for δ = 0.05 at 84 cells, so it can pay only if the coins under a breath are denser than ordinary. **They are not**
  (`ffsw 1 4 21 cpath 221 4000000 5 0.40564,0.43454 1000 STATES` keeps the real layers and the coins drawn with them
  for the 31 states before each of 1,000 deaths; `python3 research/blast/ffsw/cpath.py STATES 0.40564,0.43454`;
  `data/cpath_1_4_21.txt`): at every j = 0 … 8 generations before the boom the densities of both coin layers are
  within 0.10 standard deviations of ordinary (error 0.032), and the information they carry about the death is 0.018
  nats, against 0.009 for pure noise. [measured] So a uniform tilt cannot raise the death rate by more than a few
  percent [the e^(information) heuristic]; the breath is made by the real layers out of ordinary coins. The same table
  shows the run-up as an alternation in the real layers 1–4: −0.15, +0.30, −0.05, −0.45 standard deviations at j = +4,
  +3, +2, +1, then +2.8 to +0.7 at the boom — a period-two swing that grows into the over-full face.
- **Path-space samplers of the dice** (`research/blast/noisy/`, `split-hull/`) reached ± 0.010 on the 84-cell hull face
  with about a thousand replications, limited by a heavy-tailed law of single replications; they change what is
  sampled (the dice), not the coins of this chain, and were not tried here.

**Bearing on the owner's note about isolation (`docs/OWNER-JOURNAL.md`, 2026-11-15) [measured].** The lifetime of a
wrapped face does not care whether layers 5 and below are rule or coins (five real layers are gump to ± 0.025 at 84
cells), yet a given death cares enormously about the exact arrangement of layer 4 at the moment the boom is fixed:
replacing that one layer by coins of the same density divides the death chance by 8, 20, 41 at 63, 84, 96 cells.
"Different trajectory, same statistics" made into numbers: the deep layers are interchangeable in law and decisive
in the instance.

## Result 8. The loop² 9 tubes by `dens` measure firewalls, not face deaths [measured; the reading conjectured, then forecast]

Gump on the slab (3,0),(0,D), D = 7, 8, 9, 10 (63, 72, 81, 90 cells; shortest loop² 9), `ffsw 3 0 D dens SEED GENS`
(the queue; seeds 101–104, 3, 6, 16, 24 × 10⁶ generations; rows `data/gumpbrute_3_0_*.txt`, ln τ_face =
ln(2·exposure/deaths) on the `BASIN` line): **12.1761 ± 0.0080, 12.6424 ± 0.0071, 12.6624 ± 0.0044, 12.5941 ±
0.0035**. The chords, 0.052, 0.002 and −0.008 per cell,
are not a price: `dens` ends a life only when a face is empty, and tubes of girth three are cut by transverse
firewalls (NOTEBOOK, "A girth of three is different": 1.0, 6.5, 41 firewalls per face death at 63, 72, 81 cells on
other lattices of loop² 9), after which the cut faces die soon. So these rows measure about −ln(rate of face deaths +
rate of firewalls): with that code's 14.6191 (72 cells) and 16.3538 (81 cells), 14.619 − ln 7.5 = 12.60 and 16.354 −
ln 42 = 12.62 against 12.64 and 12.66 here. The 81-cell value was forecast from this reading before it was seen
(`PREDICTIONS.md`, block 9, item 28: [12.45, 12.80], 75%; true), and so was the fall at 90 cells (item 29: below
the 81-cell value, within 0.15; true: −0.068 ± 0.006; firewalls alone, at a rate proportional to the length, would
give −ln(10/9) = −0.105). **Forecast 19 (chords 0.196, 0.193, 0.191) is void
as posed**: the runs do not measure τ_face in the project's convention, where a firewall ends the life. To measure
it, `dens` would have to end a life at a firewall (three consecutive dead layers), which it does not test for. [not
done]

## Result 9. How the 84-cell tube dies on the chain: boom, bust, then a remnant that shrinks along the tube [measured]

Plain running of the chain L = 5 on (1,12),(0,28) with death movies (the queue: `ffsw 1 12 28 brute 91 10000000 5
0.40533,0.43402 hist research/scratch/blast/ffsw/movie_84tube.bin`; `data/brute_1_12_28_L5_s91.txt`; analysis `python3
research/blast/ffsw/dying.py research/scratch/blast/ffsw/movie_84tube.bin 7`, `data/dying_84tube.txt`): 153 deaths,
ln τ = 17.326 ± 0.081 (gump 17.3175). The largest population of the last 30 generations has median 61 = 0.726 A (the
living face exceeds it 0.08% of the time), 45 one generation earlier and 20 one generation later, 7 generations before
death (median); 65% of deaths contain a step from ≥ 0.70 A to ≤ 0.32 A. Cut into 7 bands of 12 cells across the short
loop: at 3, 2, 1 generations before death the survivors lie inside one band in 18%, 37%, 65% of deaths (two adjacent
bands: 37%, 58%, 79%), and after the fall the bands empty for good in order towards the last one (correlation of a
band's last-alive time with its distance from the last band −0.263 ± 0.035; shuffled −0.025). [measured] So on a tube
the bust is a flash and the last 3–4 generations are a remnant that contracts along the tube to one band: a short
sweep inside the kill, not a front crossing the tube.

## The 120-cell tube: what this means for it and what would settle it [arithmetic on the project's numbers]

The question: on (1,18),(0,40) the card reads 24.5086 ± 0.0169 (3,494 deaths, 8 seeds) and its CPU code `fr.c` 24.594 ±
0.040 (613 deaths, 12 seeds, interim of 2026-11-20): 0.085 ± 0.043 apart, 2.0 errors. The line through the 84-, 96-
and 108-cell tubes says 24.589 ± 0.010; Result 4's τ ∝ A·e^(0.191 A) says 24.550; pooled, 24.521 ± 0.016.

- **Splitting on this chain will not decide it.** Plain running needs e^24.55 face-generations per death (2.3 × 10¹⁰
  slab-generations); an error of ± 0.02 is about 2,500 deaths, 6 × 10¹³ slab-generations. On one core of this machine
  that is about 10³ core-hours, so a method would need a variance gain near 10³ per unit of computation to settle it
  in an hour. The caps (Result 6, measured at 63, 84 and 96 cells) are 2.3, 2.8, 3.4 for the coordinates already built
  and, per step computed, 1.7, 3.2, 3.9 (one look-ahead clone) and 0.7, about 2, 2.4 (a 16-clone ladder); extrapolated to
  120 cells about 4, 10 and 6 [conjectured]. The exact committor, were it free, caps at 127, 61, 78 at θ = e^−8.
  Splitting rows at 96 and 108 cells also showed that a replication must hold tens of deaths' worth of exposure, or
  its mean ln τ̂ reads high by half its variance (Result 1).
- **What settles it is exposure on an independent code.** To call the 0.085 real at 3 combined errors (≤ 0.028) with
  the card's error as it is, the CPU code needs ± 0.022, about 2,000 deaths (1,400 more than it had); at 4 errors,
  ± 0.013, about 6,000 deaths. `fr.c` runs 1.9 × 10⁷ replica-generations per second per thread at 126 cells on an idle
  machine (its README), about 3 deaths of the 120-cell tube per thread-hour (half that when the machine is shared):
  1,400 more deaths are about 450 idle thread-hours (a 64-thread server for 7 hours), 5,400 are about 1,750. The card
  made 3,494 deaths in 24 card-hours (about 145 an hour); an independent code on the card would reach 2,000 deaths in
  about 14 card-hours. This program (`ffsw dens`, validated bit for bit on (1,18),(0,40), 1,000 generations) is a third
  code; at about 1.5 × 10⁷ lane-generations per second per core at 120 cells (interpolated between 63 and 240 cells,
  not timed) it makes about 2.5 deaths per core-hour: no faster.
- **A cheaper first check [conjectured useful]:** the codes agree where both are precise (63 cells: 13.1607 ± 0.0017
  against 13.1622 ± 0.0007; the 84-cell wide face +0.0055 ± 0.0046; the 96-cell tube −0.005 ± 0.008), so a real
  difference at 120 cells would have to come from something specific to that lattice or size (geometry of the twist
  K = 18 with D = 40, a counter or buffer width, death bookkeeping on long lives). Each code's stepper against
  `reference/oracle.py` on (1,18),(0,40) (this program passes) and each code's death-and-exposure bookkeeping on one
  shared set of recorded lives would rule those out in minutes, leaving chance (2.0 errors) as the explanation.

## State and next steps (successor, kept current; last update in the commit message)

**Running** (from 10:20 UTC, to be read at about 10:55 whatever its length): a fourth batch of the 84-cell L-test,
`ffsw 1 4 28 ffsphi 27 12 4 0.41582,0.40564 2000000 100000 9 6 0.75` and `… ffsphi 28 12 5 0.40564,0.43455 …`
(forecast 43; outputs `research/scratch/blast/ffsw/out2/ffsphi_1_4_28_L*_s2[78]_phi6.txt`; each REP line is one
finished replication, so a partial file can be pooled). Everything else has finished and is folded in.

**Done since the stop of 06:00 UTC:** the 96-cell q-paths (two seeds), the second 84-cell seed, the coins under death
paths, the perturbation tables at 84 and 96 cells, the few-deaths bias test, the 84-cell L-test's second batch.

**To fold in what is running:** copy each finished output into `data/`; q-paths: `qpath.py`, `qfeat.py`, `qbound.py`,
`qlook.py` as in "Reproduce" (second seeds: compare row by row with the first, then pool the deaths); the 96-cell
splitting rerun: `summary.py`, and pool its eight replications with the first four by the ln of the mean rate (not
the mean of ln τ̂, Result 1); `qperturb.py`'s table against the 63-cell one (Result 7); score forecasts 32, 33, 36.

**What is validated.** Stepper and chain: bit-exact against the oracle with negative controls, on the first source
(`data/validate_1000.txt`) and on the final one (`data/validate_final_1000.txt`; the modes added since, `qpath`, `cpath`
and the clone-share option of `ffslook`, lie outside the validated `-DLIB` part, which differs from the validated source only in three comment lines (checked with diff
at 09:46 UTC)). The clone machinery of `qpath` is checked by its own outputs: q = 1 exactly at k = 1, 2 for all 1,600
states tested (every clone of every one, five runs) (a broken copy of the state would break that determinism), and the predecessor's independent `commit`
mode reproduces its means within errors (Result 5). Estimator: against plain running of the same chain at 63 cells (five
versions, Result 1) and against gump at 84 cells (the tube, 17.352 ± 0.043 against 17.3175; the wide face, five layers,
−0.003 ± 0.037). The bound of Result 6 against the measured gains (Result 6, first bullet). Not validated: 45 cells, any
face above 84 cells, L = 4 or 6 inside the estimator.

**Next steps, in order.** (1) A splitting gain worth having needs a coordinate that reads the arrangement of the
hidden layers 2–4 two to three generations before the boom (Results 5–7); none of populations, clusters, deterministic
look-ahead or coin densities does, and clones do at a cost that eats the gain. Learning such a score from thousands of
q-paths (spatial features of layers 2–4) is untried and is the only route left on this chain. (2) Any splitting row:
size each replication's basin to tens of deaths' worth and report the ln of the mean rate over many replications.
(3) The 120-cell question: exposure on an independent code, after the cheap lattice-specific checks (section above).
(4) The loop² 9 tubes need a firewall test in `dens` (Result 8). (5) The predecessor's other open items (band holes on
other girths) are in its list of commands below.

**Commands for the splitting rows** (the predecessor's; build `gcc -O3 -march=native -o research/scratch/blast/ffsw/ffsw
research/blast/ffsw/ffsw.c -lm`; `run.sh` measures gump's layer densities for the lattice first and uses layers 5, 6):
```sh
R=research/blast/ffsw/run.sh
MODE=ffsphi TAG=_phi12 sh $R 1 18 40 5 8 16000000 200000 51 15 12 0.75     # 120-cell tube: expect +- 0.15 at best (Result 6)
# long tubes of loop^2 12: (1,13),(0,54) 162, (1,16),(0,66) 198, (2,2),(0,40) 240 cells; loop^2 9: (3,0),(0,D), 9 D cells
# band holes: holes.sh 1 27 81 31 5000000; holes.sh 1 20 80 21 5000000; holes.sh 9 0 9 41 5000000 (7 minutes each)
# loop^2 9 tubes: dens does not end a life at a firewall, so it measures firewalls + face deaths (Result 8); fix that first
```

**Pitfalls.** (1) The chain has an immortal class (a face still life over dead layers; "The chain" above): trials are
cut at 3,000 generations and counted as failures, `brute` restarts stuck faces. (2) L = 4 is not gump on wrapped faces
(Result 2); use 5. (3) `ffslook` costs 1 + LK steps per particle-generation. (4) Population counters are 9 bits: A ≤
511. (5) Φ's cluster scores and PMAX = A/3 are choices; they change the variance, never the mean. (6) The reservoir of
crossing states holds 400,000. (7) `bands.py` takes its errors from the scatter of the files: keep them of equal
length. (8) Coin biases are 12-bit and must be measured per lattice (`run.sh` does it; the queue's 96- and 108-cell
rows borrow the 84-cell tube's). (9) Gains from three replications are noise (Result 6); use twelve or more. (10)
`qpath` floors: a state none of whose 32,768 clones died has q < 3 × 10⁻⁵; at 84 cells and above the ordinary state is
below that, so the floor is a resolution, not a value.

## Not checked

- None of the brief's open numbers (120, 126, 132 cells, long tubes, wide faces beyond 126). Splitting above 84
  cells only on the 96- and 108-cell tubes, where its rows are biased as Result 1 explains; q-paths only up to 96 cells.
- The q-paths are 300 deaths at 63 cells, 2 × 150 at 84, 2 × 100 at 96, one tube lattice per size above 63; the window k + 20 stands for "before returning to the living state"; the caps of clone
  ladders come from clones drawn on the stored death-path states, not from runs of those ladders (the 16-clone bust
  ladder was implemented, `ffslook … LM LB`, but not run: one replication holding ten deaths' worth at 84 cells costs
  about 40 core-minutes, and its cap per step computed is about 2).
- The bound of Result 6 assumes crossings independent and Poisson (H1); not tested beyond its agreement with the
  measured gains.
- The perturbing-splitting bias (0.56–0.72 in the rate) is a product of per-branching ratios at 63 cells, not a run.
- The coin-tilt idea is closed only for a uniform tilt; a tilt conditioned on the real layers was not considered.
- The 96-cell splitting rows' remaining +0.094 ± 0.048 over gump (28 replications, Result 1) is not resolved.
- 45 cells; L = 6 beyond 63 cells; the growth of the four-layer excess is a 1.5–1.9 error effect (Result 2); whether
  five layers stay enough beyond 96 cells.
- The loop² 9 reading (firewalls) rests on another code's firewall counts and lifetimes on other lattices of the same
  girth; `dens` was not given a firewall test.
- The band-hole spectrum is one lattice, two seeds; its rise beyond 75 cells (2 σ) and its girth dependence are open.
- The fit of Result 4 uses the project's anchors as given, on tori of different twist; α is not established.
- This program's gump at 63 cells is 13.1524 ± 0.0075, 1.3 errors below the anchor 13.1622; one of its two seeds
  alone is 2.6 errors low (13.1284 ± 0.0128). Taken as chance.
- The immortal class was met once in 3 × 10⁹ lane-generations (face of 9 cells); its rate was not measured.
- Throughputs quoted for 120 cells are other codes' (from their READMEs) or interpolated, not timed here.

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
gcc -O3 -march=native -o $S/ffsw_q research/blast/ffsw/ffsw.c -lm                                          # Results 5-7 (libffsw.so: built by validate.py)
$S/ffsw_q 1 4 21 qpath 211 4000000 5 0.40564,0.43454 300 20 32768 40 $S/q63.bin > $S/q63.txt
$S/ffsw_q 1 12 28 qpath 212 30000000 5 0.40532,0.43402 150 20 32768 40 $S/q84.bin > $S/q84.txt
python3 research/blast/ffsw/qpath.py $S/q63.txt $S/q63.bin; python3 research/blast/ffsw/qfeat.py 1 4 21 $S/q63.txt $S/q63.bin 0.40564,0.43454
python3 research/blast/ffsw/qfeat.py 1 12 28 $S/q84.txt $S/q84.bin 0.40532,0.43402; python3 research/blast/ffsw/qbound.py $S/qfeat_1_4_21.npz $S/qfeat_1_12_28.npz
python3 research/blast/ffsw/qperturb.py 1 4 21 $S/q63.txt $S/q63.bin 0.40564,0.43454 0.4157 2048
MODE=ffsphi TAG=_x sh research/blast/ffsw/run.sh 1 4 28 5 12 2000000 100000 22 9 6 0.75                    # Result 2 at 84 cells (L = 4: seed 21, L 4)
$S/ffsw_q 1 17 32 qpath 213 150000000 5 0.40532,0.43402 100 20 32768 40 $S/q96.bin > $S/q96.txt               # 96 cells; second seeds 214 (84), 215 (96)
python3 research/blast/ffsw/qlook.py 1 12 28 $S/q84.txt $S/q84.bin 0.40532,0.43402 6 29 19 8                 # clone caps (… 2 16 for 16 clones)
python3 research/blast/ffsw/qskew.py $S/qfeat_1_17_32.npz 12 9 33111; python3 research/blast/ffsw/qhidden.py $S/qfeat_*.npz
$S/ffsw_c 1 4 21 cpath 221 4000000 5 0.40564,0.43454 1000 $S/c63.bin; python3 research/blast/ffsw/cpath.py $S/c63.bin 0.40564,0.43454
$S/ffsw_c 1 4 21 ffsphi 401 400 5 0.40564,0.43454 5000 20000 7 4 0.5                                          # the few-deaths bias (seed 501, G0 1000)
$S/ffsw_c 1 17 32 ffsphi 51 8 5 0.40533,0.43402 4000000 200000 12 9 0.75                                      # 96-cell reruns (seeds 41, 51, 71)
```
