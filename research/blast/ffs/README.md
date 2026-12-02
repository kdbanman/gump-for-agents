# research/blast/ffs: rare-event splitting on the skin chain (agent `ffs`, 2026-12-02)

Standing account. Labels: **[proved]**, **[measured]**, **[conjectured]**. Bulk output: `research/scratch/blast/ffs/`
(`rows/`, `out/`, `lay/`); small copies of every row quoted here are in `data/`.

## In brief

*(being filled as rows finish; the sections below hold what is measured so far)*

## Files

- `ffs.c`: the estimator. Includes `../density/nzd.c` verbatim (`-DLIB`) and uses its `step()`, `noise_full()`,
  `observe()`, `lane_soup()`, `geom_init()`, `set_coin()` unchanged; adds lane cloning and bookkeeping. Header
  comment = exact statement.
- `ffr.c`: the same estimator with a resampled lookback (clones start K generations before a crossing and are
  conditioned, by rejection, on crossing again). Header comment = exact statement and the argument for unbiasedness.
- `pool.py` (replications → ln τ with replication errors), `levels.py` (dips and their deadliness by level),
  `paths.py` (how a face dies, from death paths), `biases.py` (coin biases by depth from a gump layer run),
  `row.sh` (one row of replications).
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

*(table below)*

## Not checked

*(below)*
