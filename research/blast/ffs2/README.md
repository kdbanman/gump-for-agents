# research/blast/ffs2: a second, independent code for the skin chain, with RESTART splitting

Agent `ffs2`, 2026-12-02, 04:14–05:45 UTC (cut short by the PI at 05:45; planned to 08:45). The task: an independent
second code for "d real layers of gump's rule over fresh coins under a hull face", with a splitting method other
than fixed-interface forward flux, validated against brute force, to reach 84, 108 and 135 cells.

**Where it stands.** The stepper, the chain and the estimator are written, validated and unbiased; brute-force rows at
45 cells and splitting rows at 45 and 63 cells reproduce the known values. **The table at 84, 108, 135 cells does not
exist**: only an 84-cell tuning value (18.172 ± 0.052, d = 4). The reason is a property of the chain, measured here:
it is nearly deterministic over the time a face takes to die, so copies of one state die or recover together and
splitting on the face population gains nothing over brute force at 63 cells. A forecast-based importance function
gains a factor ≈ 50 at 84 cells; that is not enough for 135. Nothing here has been compared with
`research/blast/ffs/` (not read, as instructed: my table was never committed).

## Files

- `rs.c`: everything (stepper, coins, life protocol, RESTART, forecast importance, validation modes). Header = usage.
- `validate.py`: bit-exact comparison with `reference/oracle.py`, gump and skin chain, with negative controls.
- `bias.py`: bias string of a radius from a gump density run. `collect.py`: pools replications. `row.sh`: pilot + row.
- `data/`: `validate_1000.txt`, `cointest.txt`, `dens_R*.txt`, `bias_R*.txt`, the rows quoted below.
- `PREDICTIONS.md`: forecasts (blocks 1–2, committed at ce2905b before any row).

## State and next steps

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

### With three more hours, in order

1. Validate the final source for 1,000 generations (not done: only 60 at R = 9).
2. Read the running job's two rows (below): does the minimum of the forecasts 4..8 or 4..12 beat k = 4 (0.146)?
3. 84 cells, d = 4 at ± 0.02 with the best importance, against a brute-force row of the same chain (≈ 1 hour of one
   core for ± 0.05) and against gump's 18.141; then d = 6 (needs its own k) and d = 5.
4. Measure how the scatter of one replication grows from 84 to 108 cells before spending on 108; quote 108 only if
   it stays under 0.3.
5. For 135 cells a better importance function is needed. The one I would build: record, for the states that cross
   the level where diversity is lost, the share of their copies that reach the next levels, and regress it on the
   populations of depths 0–3 and on forecasts at 2, 4, 6 generations (a fitted committor); splitting on that.
   Averaging the forecast over several reference fields is the cheap first variant.
6. Only then read `research/blast/ffs/README.md` and compare row by row.

### Running when I stopped

PID 24250, `/bin/sh research/scratch/blast/ffs2/tune13b.sh` (child `rs3 13 pilot/run …`, niced, one core), started
05:27 UTC, expected to finish by about 05:55 UTC. It writes only under `research/scratch/blast/ffs2/`:
`tune13b_K8_i4_D6{_pilot,}.txt`, `tune13b_K12_i4_D6{_pilot,}.txt`, summary lines in `tune13b.log`, `tune13b.done` at
the end. Each is 84 cells, d = 4, T = 30,…,0, pilot 7 × 8,000, then 8 × 10,000 generations, seed 1312, with
`RS_LOOK=8 RS_LMIN=4 RS_LDEP=6` and `RS_LOOK=12 RS_LMIN=4 RS_LDEP=6`. Compare its "sd of one replication" with 0.146.
Interim look at 05:37 UTC (4 of 8 replications of the first row, no ln τ read): the scatter of the crossing counts
at the three deepest levels is 0.19, 0.29, 0.20 against 0.13 for k = 4, so the minimum over forecasts 4..8 does not
look better [measured on 4 replications; not a result].

## Forecasts scored (`PREDICTIONS.md`, commit ce2905b)

1.1 hit (9.8241 ± 0.0044, +1.2σ). 1.2 hit (−0.001 ± 0.006). 1.3 hit (+0.164). 1.4 hit (9.8276 ± 0.0043 against
9.8234 ± 0.0044 and 9.8294 ± 0.0044). 1.5 hit (+0.026 ± 0.020). 1.6 not run. 1.7 hit. Block 2: 2.1 and 2.2 undecided
(+0.031 ± 0.052); 2.3–2.10 not reached; 2.11 and 2.12 **missed** (no 135- or 165-cell value). I did not forecast
that splitting on F would fail; I would have given it 20%.

## Not checked

- The final source against the oracle beyond 60 generations at R = 9 (the stepper's inner loop is unchanged text;
  the 1,000-generation validation ran on the build before the forecast code).
- Any row for d = 5, d = 6, d = 3 at 63 cells, gump at 63 cells by my own brute force (116 deaths only: 13.69 ± 0.09).
- The RESTART weights with the forecast importance by the histogram test (done for Z = F only); the 63-cell forecast
  row agreeing with the earlier codes is the only check.
- Whether "sd of one replication" is itself stable (8–12 replications per row: ± 25%).
- The effect of drawing only the coins that are read, and of coins instead of soup in the first generation of a
  life (both law-equivalent for every real cell after the first generation, by construction, not by test).
- The comparison with `research/blast/ffs/`.
