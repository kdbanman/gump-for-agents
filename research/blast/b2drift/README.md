# blast/b2drift (2026-12-02): the lower bound ln τ ≥ c·A on wrapped faces of the dice surrogate

Angle given: prove ln τ ≥ c·A on faces growing in both directions by "concentration plus a deterministic drift of
local statistics" (a set G of states with P(X′ ∉ G | x) ≤ e^(−cA) on G). **Outcome: the bound is not proved; the
route is proved impossible, in three forms; the area law is reduced to one finite statement S, which is measured
but far from certifiable.** Everything is in `PROOF.md`; this file lists results, commands and what was not checked.

## Second task: the sweep price on gump (successor, 06:38–11:05 UTC)

The PI's test: is a tube's price per unit length the Cramér–Lundberg root κ* of its front (the exponent with which
the front of an empty band, drifting closed on average, nonetheless runs back the whole length)? Full account:
`SWEEP.md` (§1 definitions, including the Markov-additive form of the root equation; §7 the successor's tests; §8 not
checked). Forecasts and scores: `PREDICTIONS.md` (R1–R19).

**Estimator.** The ruin curve ψ(x) = P(the front runs back x units before advancing a units), whose slope tends to κ*
for any Markov additive front, with no model of the increments. `ruin.py plain` counts it over every generation of
20000 free fronts × 140 generations a run (gump's skin chain, five real layers over fresh coins, the chain of
`blast/ffsw`); `ruin.py dice` splits it on the surrogate. The stepper `FastSkin` is bit-exact against
`reference/oracle.py` (every step lifted with its coins; 1000 generations × 3 lanes on (2,2),(0,10), (4,0),(0,6),
(6,0),(0,4), (1,3),(0,10); negative controls fail; `data_ruin_validate.txt`). Data: `data_plain.txt`,
`data_ruin_dice.txt`, `data_ruin_gump_split.txt`.

**Results.**
1. [measured] **Gump, loop² 12 tube (2,2): κ_R = 1.174 ± 0.008 per unit of s = 0.1956 ± 0.0014 per cell** (slope of
   −ln ψ over 18–48 cells; local slopes 0.196, 0.196, 0.195 from 18 to 42 cells; fourteen runs, 2.3·10⁷ starts; the
   same window run by run: sd 0.0059, error of the mean 0.0016; a fresh cut into old tube gives the same slope,
   0.194 ± 0.010). `python3 compound.py 3 3 ../../scratch/blast/b2drift/s2/plain12_1*.txt`.
   Against the tubes' price 0.2016–0.2020 (84–108 cells): **0.006 lower, 4.5σ**. Within the brief's 0.01, but not equal.
2. [measured] Other girths (`compound.py` windows in SWEEP.md §7.7): loop² 13: 0.1935 ± 0.0039 (six runs, 18–42 cells) against 0.2060 (3σ low, like loop² 12);
   **loop² 16: 0.2053 ± 0.0022 (six runs, 24–60 cells) against 0.2072** (equal within 1σ; its compound κ* 0.1988); girth 6 ((6,0)): 0.1854 ± 0.0009 at 18–54 cells, but
   there the free front's leading unit is ragged (a fresh cut is pushed back one unit 100 times less often), so the
   shallow curve measures fingers, not bulk: no statement on the wide price 0.2087.
3. [measured] Surrogate (splitting works there): tube (1,1): 0.670 ± 0.021 per unit (12 replications) against the tube's 0.674; (2,0):
   1.564 ± 0.046 against 1.51–1.60; (3,0): 3.94 ± 0.08 against 2.22–2.34 (that tube dies by a flash; so "κ* is at
   most every local price", reason 2 of §2, is false: a stretch with living bulk beside it is refilled, a ring is
   not). `python3 ruinsum.py 3 8 20 …/ruin_d11_*.txt`, `… 6 6 16 …/ruin_d20_*.txt`, `… 9 3 10 …/ruin_d30_*.txt`.
4. [measured] Mechanism: the gump front dies back by thinning (face density of the 4 units behind it 0.156, 0.303,
   0.411, 0.468 at 1–4 generations before a retreat ≥ 3 units, against 0.524), with no boom; a whole ring dies by
   boom and bust (ffsw). The free front's face is over-full 2–3 units behind it (0.5615, 0.5373 against 0.5154).
5. [measured] What failed on gump: splitting (one ancestor by level 4–8: crossing states differ by orders of
   magnitude in their chance to go on); the predecessor's cloning (no root); the compound model of `lundberg.py`
   overestimates the front's resistance (0.2028 ± 0.0006 on these runs' 3.9·10⁷ front-generations, against the
   measured 0.1956): a die-back is a thinning over several generations, not independent jumps.
6. [fits; conjectured readings] Lifetimes (`tubemodel.py`): the loop² 12 tubes of 60–132 cells bend (a straight line
   fails at χ² 64 on 7 without the 120-cell tube); "flash + sweep at a fixed κ" fits them for any κ from 0.17 to 0.20
   unless the card's 120-cell value is kept (then 0.180, Δχ² = 1: 0.168–0.191). Lifetimes up to 132 cells do not
   measure the sweep price. From measured parts (`crossover.py`) the sweep carries ~3% of the death rate at 84 cells,
   8% at 132, half near 260 cells [e^{±2}]: the measured tubes die by the flash, and the fall 0.2044 → 0.2016 is the
   flash's own. [argued, not proved] The front bounds the long-tube price from above (a band cut anywhere whose
   fronts run back is always a route), so long loop² 12 tubes must fall towards ≈ 0.195 if the front's curve keeps its
   slope beyond 54 cells (not measured).

**State and next steps.** (1) The front's curve beyond 54 cells: plain counting stops there; splitting fails; a first
stage of thousands of independent plain-run crossings at depth 5, then clones, might keep enough ancestors. (2) The
ring's flash price as a function of length (why 0.2044 → 0.2016) is the open half of the tube problem. (3) The bound
needs the two fronts' independence and the endgame checked. SWEEP.md §7.4–8 are generated by `./compose.sh` from the
runs and templates under `research/scratch/blast/b2drift/s2/` (`tmpl_74.md`, `tail76.md`, `tail77.md`, `tail8.md`); if
the scratch is gone, edit SWEEP.md by hand.

**Bearing on the owner's journal (2026-11-18, two ways of dying):** a tube has both, in one vessel: its front fades
(thinning) and its ring booms and crashes; the cheaper per cell is the fade, the commoner at the measured sizes the crash.

## Results (first task)

1. **[proved] N1, the path obstruction** (`PROOF.md` §2). For every set G of non-empty states of the face
   (H,K),(0,D) and every T ≥ 1: max_{x∈G} P_x(X_T ∉ G) ≥ d*^(3D(2T+1)+3)/(HD), d* = 2541/31250. A return set G with
   look-ahead T therefore certifies at most ln τ ≤ 2.5095·(3D(2T+1)+3) + ln(HDT): O(T√A) on faces with H ≥ D
   (13.1·√A + ln A at T = 1), O(ln length) on tubes. An area law needs T ≥ cH/5.02 − 1/2. The proof kills the face
   one unit cell at a time: every stage costs only the cells next to what is already dead, and somewhere on the way
   the forced chain leaves G.
   Test: `python3 n1check.py 1 0 2`, `python3 n1check.py 1 1 3` (exact, dense kernel; bound 5.5e-05 and 1.7e-05
   against the smallest exit over ALL sets, 0.2786 and 0.3393; no violation among 2000 random sets either).
2. **[measured, exact] how much the best set loses on small faces.** `python3 peel.py 1 1 3 6`,
   `python3 peel.py 2 0 2 6` (2.5 min): the best one-step invariant set certifies ln τ ≥ 1.081 of 2.6946 (9 cells)
   and 1.546 of 3.9818 (12 cells), 40% and 39%; with T = 6 steps 79% and 76%. (Peeling is exactly optimal: docstring.)
3. **[proved] N2, frequency sets have no margin** (§3). For any window, any set K of pattern-frequency vectors, any
   δ > 0 and fixed T: if "ν(x) ∈ K ⟹ the δ-ball about E[ν(X_T)|x] is in K" held on all large covers
   (nH,nK),(0,nD) of a face carrying one state with ν ∈ K, then K would contain the empty state. Half-empty typical
   states are fixed points of every frequency statistic up to boundary terms. The LP of the brief is infeasible.
   Illustration: `python3 checks.py n2 80` (the 14-vector of (s,k) frequencies of a half-emptied typical state moves
   by 0.033 in ℓ¹ in one step, a full typical state by 0.028; the first is at 1.02 from the empty state, Σa_i/A = 0.28).
4. **[proved] N3, products over blocks** (§4). For w = 1 − ∏_B φ_B(x_B) (periodic blocks and factors), P w is
   explicit by the product kernel, and P w ≥ μ w forces −ln(1 − μ) ≤ C·√A along (nH,nK),(0,nD), n ∈ n_1ℕ: Jensen's
   gap is a loss per block per step in the living bulk, the gain is only at the seams.
   Tests: `python3 checks.py n3` (identity to 2.4e-15 on the 12-cell torus; Lemma J on 20000 random laws).
5. **[proved, given the standard planar fact (PF)] R, the reduction** (§6). If S(L,T,H,ε) holds (a good block makes
   itself and its four neighbours good T steps later with probability ≥ 1 − ε, whatever the rest of the layer is)
   with ε ≤ 10^(−9(4m+1)²), m = 1 + ⌈T/L⌉, then ln τ ≥ (1.28/(3L²))·A + ln T − 1 on every face (LH′,LK′),(0,LD′) with
   block systole > 2m. Lemma P (sparse closures on a path, by a Peierls count) is proved in §6; its deterministic
   part was tested by enumeration: `sh -c 'for n in 4 5 6 7 8 10; do for q in 0.10 0.20 0.30 0.40; do python3
   percheck.py $n $q 3000 $n; done; done; for n in 4 6 8 10; do for q in 0.05 0.15 0.3; do python3 percheck.py $n $q
   1500 7 0.97; done; done'` (`data_percheck.txt`: 29,000 bad instances, 0 failures; largest circuit length per
   closed site 6.0 against the 14 used).
6. **[measured] evidence for S** (`sh run_drop.sh`, 4 min; `python3 droptab.py`; `data_drop_final.txt`,
   `data_drop_raw.txt`). Block of L × L unit cells, good := at least a quarter of its 3L² cells alive, T = 8L.

   | L (cells) | start | outside | P(all dead) | P(block or a neighbour block not good at T) | runs |
   |---|---|---|---|---|---|
   | 2 (12) | density ½ | empty | 0.131 | 0.386 | 20000 |
   | 3 (27) | density ½ | empty | 0.0032 | 0.045 | 20000 |
   | 4 (48) | density ½ | empty | 0 | 0.00117 ± 0.00017 | 40000 |
   | 5 (75) | density ½ | empty | 0 | 1.7e-05 (1 event) | 60000 |
   | 6 (108) | density ½ | empty | 0 | 0 | 60000 |
   | 4 | density ½ | full | 0 | 0.0009 | 20000 |
   | 4 | density ½ | product 0.15, 0.3, 0.5, 0.7, 0.85 | 0 | 0.0003, 0.0005, 0.0004, 0.0005, 0.0003 | 20000 each |
   | 4 | density ½ | all X and Y alive | 0 | 0.0007 | 20000 |
   | 4 | cut from a living face | empty, product 0.5, full | 0 | 0.0007, 0.0002, 0.0016 | 10000 each |
   | 4 | all X and Y alive | empty, product 0.5, full | 0 | 0.0003, 0.0003, 0.0010 | 10000 each |
   | 4 | full | empty, product 0.5 | 0 | 0.0019, 0.0007 | 10000 each |

   ln of the last column for the empty outside: −0.95, −3.09, −6.75, −11.0 at L = 2…5, about 1.5 − 0.5·L² from L = 3.
   Front of the living phase into the empty layer: 0.24 unit cells per generation
   (`python3 front.py speed 80 12 6 100 200 1`: occupied columns 12.8 → 56.3 between t = 10 and 100, two fronts).
   A full block in a full layer is dead in one step (last row of the raw file): S needs a good set, not a density.

## The sweep price: a parameter-free forecast of a tube's price [conjectured; measured test]

N1–N3 leave one shape of certificate, w = 1 − exp(−κ·area of the living phase) (PROOF.md §5). At a boundary between
the living and the empty phase it is a supermartingale iff κ ≤ κ*, the positive root of
Λ(κ) = lim (1/t) ln E exp(−κ(r_t − r_0)), r_t the position of the boundary: the Cramér–Lundberg exponent of the
front. **Conjecture: the price per unit of length of a long tube is κ* of its front** (death = a hole whose two
fronts are pushed back round the tube; κ* is at most any other local price, since a front can retreat by that route),
with ln τ ≈ κ*·length − ln(length) + C if holes start anywhere. κ* is measured in runs of 160 generations by cloning,
with no lifetime observed. `sh run_sweep.sh` (25 min), outputs under `research/scratch/blast/b2drift/`:

| tube | cells per unit of length | root if increments were independent (lag 1) | cloned κ* (`data_clone.txt`) | slope of ln τ per unit of length |
|---|---|---|---|---|
| (1,1),(0,D) | 3 | 0.624 | 0.699 ± 0.026 | 0.694, 0.680, 0.674 at D = 12→13, 13→14, 14→16 (rigour's `mc.csv`; falling); "starve" branch 0.585 |
| (2,0),(0,D) | 6 | 1.56 | 1.552 ± 0.042 | 1.60, 1.67, 1.58, 1.51 ± 0.03, 1.21 ± 0.13 at D = 3→4 … 7→8 (rigour) |
| (3,0),(0,D) | 9 | 3.0 | none found: Λ < 0 up to κ = 2.9 (−0.25 ± 0.05) | 2.22 ± 0.02, 2.34 ± 0.07 at D = 3→4, 4→5 (rigour) |
| (1,0),(0,D) | 3 | 0.127 | 0.059 ± 0.004 | 0.194, 0.143, 0.119, 0.101, 0.084, 0.074 ± 0.004, 0.062 ± 0.003 at D = 8→12 … 40→56 (`data_life_10.txt`, own runs) |

Reading [measured]: on the two thin tubes that carry a full living phase, (1,1) and (2,0), the cloned root is within
4% of the measured slope, with nothing fitted. On (3,0) the measured price (2.2–2.3) is BELOW every root the
cloning can see: there the exponential moment must diverge first, i.e. the front retreats by die-backs of any size
at the "flash" rate, which 1500 replicas never sample; the conjecture then only says "price = rate of the die-back
tail" and is untested. So in the surrogate thin tubes are sweep-limited and girth ≥ 3 (and wide faces) flash-limited.
On the girth-one tube the slope reaches the cloned 0.059 at D = 40→56 but is still falling (it fits 0.03 + 1.6/D),
and the living density falls with length (0.36 → 0.27): that tube has no full living phase, the test is void.
Errors of the cloned roots are from blocks of 20 generations; the weights exp(κ·die-back) are heavy-tailed near the
root, so every cloned Λ is biased downward and every root upward by die-backs too rare to be sampled.
Cross-check of the cloning at moderate tilt on (1,1) (`data_tube_11.txt`, direct averages, 1.5·10⁶ increments):
ln E exp(−0.4·increment over L generations)/L = −0.076, −0.085, −0.091, −0.094 at L = 1, 2, 5, 10, against the cloned
Λ(0.45) = −0.095: the increments are not independent (which is why the lag-1 root 0.63–0.64 is too small), and
the two estimators agree where both are reliable. Die-back tail rate of that front: 0.82 per unit of length.
`life.py` reproduces rigour's ln τ of (1,0),(0,8): 5.539 ± 0.005 against 5.529; of (1,0),(0,12): 6.313 against 6.308.

Front of the tube (1,1) (`python3 sweep.py tube 1 1 420 300 3000 2`): speed 0.354 units of length a generation,
variance 0.396; the Gaussian value 2v/D = 1.78 is three times too large because the front dies back in jumps:
one-generation retreats of g units have probability about 0.0032·0.45^(g−3), g = 3…12 (rate 0.80 per unit, close
to rigour's "bust" price 0.87). Wide fronts (2, 3, 4, 8, 16 unit cells; `sweep.py front`): speed 0.19, 0.22, 0.23,
0.24, 0.24 unit cells a generation.

## What stands between S and a certificate (PROOF.md §7)

S quantifies over all 2^(3L²((2m+1)²−1)) outsides and over every block state called good; the chain is not attractive,
so no extreme outside exists; "a quarter alive" is not a valid good set; the Peierls threshold of R is 10^(−12321)
at T = 8L. By N1 any set-based certificate needs T ∝ L, and bounded-difference concentration over T steps loses T⁵
in the exponent: the concentration route cannot deliver S. A proof needs either an analytic handle on the motion
of the boundary between the living and the empty phase in the worst case, or a comparison in which the outside
enters only through a quantity that can be bounded (none found).

## State and next steps (for a successor with only the repository)

**Target:** ln τ ≥ c·A − C on wrapped faces of the surrogate. **Not proved.** What exists:
1. Three theorems saying what a proof cannot be (N1, N2, N3: PROOF.md §2–4, complete proofs; referee them first).
   Consequence: do not look for an invariant set, a frequency polytope, an LP over local patterns, or a product
   test function with bounded look-ahead. Any certificate needs look-ahead T ≥ cH/5.02 or a test function that is
   flat in the living bulk.
2. A reduction (Theorem R, §6): S(L,T,H,ε) with ε ≤ 10^(−9(4m+1)²) ⟹ area law. Complete except for the quoted
   planar fact (PF). Its margin is hopeless: measured failure about exp(1.5 − 0.5L²) for typical starts (L = 3…5)
   against ln ε_0 = −28370 at T = 8L, and S quantifies over all outsides and all "good" block states.
3. What would close it, in order of promise:
   (a) **A Lyapunov proof with w = 1 − exp(−κ·(number of good blocks, holes filled))** in place of Peierls: it needs
   moment inequalities E exp(−κΔ) ≤ 1 at block scale instead of ε ≤ 10^(−12321); overlapping light cones cost a
   Hölder power on κ (the constant c), not on ε. The finite statements it needs are of the same kind as S (a good
   block persists; a hole bordered by good blocks shrinks more often than it grows, by a factor), still for every
   microstate called good. Not started.
   (b) **A definition of "good block" under which every good state is viable against every outside**, checkable
   by enumeration: nobody has one; "density ≥ ¼" is false (a full quarter dies). The enumeration is a game on the
   block against the outside's rim values; for 27 cells with 18 rim cells it is 2^27 states × 2^18 actions: too
   large as it stands; a relaxation that bounds the outside's effect per rim cell is the missing lemma.
   (c) For tubes, the same with blocks spanning the girth (agent `b2tube`).
4. The sweep-price conjecture (above) is the quantitative guide: it says c = κ* and what the supermartingale is.
   Next measurement: κ* of the front on gump's own tube (the d = 4 skin chain, `blast/density/nzd.c`) by cloning,
   against 0.2016–0.2020 per cell; and κ* of fronts 6–12 unit cells wide on the surrogate (cloning with weights on
   the summed position) against the wide-face price 0.2524 per cell.

## Bearing on the owner's journal and on the other arms

- For tubes (`b2tube`): N1 says no return set with bounded look-ahead certifies more than C + ln(length); a block
  argument must look ahead a time proportional to the block, as percolation comparisons do.
- The measured front speed 0.24 and the droplet table say the surrogate's living phase invades the empty one from
  12 cells up (87% of 12-cell droplets, 99.7% of 27-cell ones): the "point of no return" of the surrogate is a
  handful of cells, as on gump.

## Files

`sweep.py` (front statistics, cloning), `life.py` (Fleming–Viot lifetimes), `run_sweep.sh`, `data_clone.txt`,
`data_life_10.txt`, `data_front.txt`; `kern.py` (exact table, graph, stepper; `python3 kern.py check` prints ALL OK: graph = `rigour/geom.py` on 8 tori,
stepper counts = graph with a negative control, dense kernel = `rigour/dense.py` to 1e-15, ln τ = 2.6946266059 and
3.9818365883), `peel.py`, `n1check.py`, `checks.py`, `percheck.py`, `front.py`, `run_drop.sh`, `droptab.py`,
`PROOF.md`, `PREDICTIONS.md`, `data_*.txt`.
Second task: `SWEEP.md`; `skin.py` (numpy skin chain, `validate`, `clone`, `tail`), `slabgeom.py`, `lundberg.py`
(compound model), `run_skin.sh`, `run_skin2.sh`, `run_rep.sh` (predecessor); `ruin.py` (`FastSkin`, `fastvalidate`,
`validate`, `plain`, `fast`, `dice`, `gump`), `compound.py` (measured ruin curves, windows, fresh edges, profiles, the
compound model's curve), `ruinsum.py` (splitting replications), `tubemodel.py`, `crossover.py`, `fill74.py` and
`compose.sh` (generate SWEEP.md §7.4–8), `run_ruin.sh`, `run_ruin2.sh`, `run_plain.sh`, `run_plain2.sh`,
`run_plain3.sh`, `run_plain4.sh` (its loop² 13 runs aborted), `run_dice_wide.sh`, `run_last.sh`, `run_last2.sh`,
`run_final.sh`; data `data_plain.txt`, `data_ruin_dice.txt`, `data_ruin_gump_split.txt`, `data_ruin_validate.txt`,
`data_tail12.txt`, `data_tail16.txt`, `data_skin_*.txt`, `data_clone_rep.txt`.

## Not checked

- (PF) (one boundary circuit for a 4-connected set with \*-connected complement; at most 2·3^ℓ circuits) is quoted.
  `percheck.py` tests that the components have no holes and the inequalities of Lemma P, not the count of circuits.
- N2 and N3 only for the covers (nH,nK),(0,nD); constants of R not optimised; nothing in Lean.
- The Monte Carlo used numpy's generator, one seed per row; errors are binomial; no adversarial search over
  outsides or block states was run, so the table is not evidence about the worst case.
- Sweep price: one seed per cloning run, 1500–3000 replicas, 120 tilted generations; no error model for the
  heavy-tail bias; the die-back tail of (3,0) was not measured; wide fronts were not cloned; nothing on gump.
- The stepper is validated against `rigour/geom.py` and `rigour/dense.py` (the surrogate's own references), not
  against `reference/oracle.py`: the surrogate is not gump.
- Second task: SWEEP.md §8.
