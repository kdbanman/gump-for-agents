# blast/b2drift (2026-12-02): the lower bound ln τ ≥ c·A on wrapped faces of the dice surrogate

Angle given: prove ln τ ≥ c·A on faces growing in both directions by "concentration plus a deterministic drift of
local statistics" (a set G of states with P(X′ ∉ G | x) ≤ e^(−cA) on G). **Outcome: the bound is not proved; the
route is proved impossible, in three forms; the area law is reduced to one finite statement S, which is measured
but far from certifiable.** Everything is in `PROOF.md`; this file lists results, commands and what was not checked.

## Second task: the sweep price on gump (successor, from 06:38 UTC; current state)

The PI's test: is a tube's price per unit length the Cramér–Lundberg root κ* of its front? Full account in
`SWEEP.md` (definitions, every test, labels). State at this commit:
1. **Cloning finds no root on gump** (predecessor; SWEEP.md §5 Result 1): Λ ≈ −0.4 from 0.15 to 0.27 per cell.
2. **Compound model** (smooth advance + independent die-backs, geometric tail read at 18–60 cells; `lundberg.py`;
   pre-registered thresholds): loop² 12: κ* = 0.2008 per cell (0.1961 … 0.2055; six runs one at a time 0.2014 ±
   0.0037) against the lifetime slope 0.2016–0.2020 [measured inputs, modelled tail]; loop² 16 (`data_tail16.txt`,
   `python3 lundberg.py 2 ../../scratch/blast/b2drift/tail16_*.txt`): 0.2030 (0.1983 … 0.2079; one at a time 0.2027 ±
   0.0053) against the loop² 16 price 0.2072 (54–84 cells). More than a third (loop² 16) to a half (loop² 12) of the
   die-back term at the root is the geometric law continued beyond the largest die-back seen.
3. **New: the ruin curve** ψ(x) = P(front retreats x units before advancing a = 3) (`ruin.py`; SWEEP.md §7; its slope
   tends to κ* with no model of the increments). Forecasts R1–R10 frozen first (PREDICTIONS.md). Stepper:
   `ruin.py fast`/`plain` (`FastSkin`, cell-major numpy), bit-exact against `reference/oracle.py` with every step
   lifted with its coins, 1000 generations × 3 lanes on (2,2),(0,10) and (4,0),(0,6), negative controls fail
   (`data_ruin_validate.txt`; the predecessor's `skin.py validate` re-run too).
   - Surrogate [measured, splitting; SWEEP.md §7.3]: tube (1,1), 11 replications: slope of −ln ψ over x = 8…20 =
     0.665 ± 0.022 per unit (lifetime slope 0.674 at D = 14→16; cloned κ* 0.72 ± 0.03); tube (2,0), 8 replications:
     1.564 ± 0.046 over x = 6…16 (lifetime slopes 1.51–1.60; cloned 1.6 ± 0.1). The front's exponent IS the tube's
     price on the surrogate, three estimators agreeing, nothing fitted. `python3 ruinsum.py 3 8 20 …/ruin_d11_*.txt`,
     `python3 ruinsum.py 6 6 16 …/ruin_d20_*.txt` (data: `data_ruin_dice.txt`).
   - Gump, splitting: collapses to one ancestor by level 4–8 (ffsw's obstruction); not usable
     (`data_ruin_gump_split.txt`). R1–R4, R6 not scorable as posed.
   - Gump, plain counting [measured: fourteen runs of 20000 free fronts × 140 generations, 2.3·10⁷ starts;
     `run_plain*.sh`; `python3 compound.py 3 3 ../../scratch/blast/b2drift/s2/plain12_*.txt`; SWEEP.md §7.4 is
     generated from the runs by `./compose.sh`]: slope of −ln ψ over x = 3…8 units (18–48 cells) **κ_R = 1.174 ±
     0.008 per unit of s = 0.1956 ± 0.0014 per cell**; local slopes 0.267 (6–18 cells), 0.236, then 0.196, 0.196,
     0.195, 0.195 ± 0.009 (18–48 cells): flat. **Below the lifetime slope 0.2016–0.2020 by 0.006 per cell (4.5σ)** and
     below the compound κ* of the same runs, 0.2028 ± 0.0006 (`lundberg.py 3 …/plain12_1*.txt`). Band of two independent fronts: same exponent, approached from above. A fresh edge
     of old living tube is pushed back half as often at 1–2 units (0.49 ± 0.01, 0.58 ± 0.01), 0.8 at 3–6: a factor, not an exponent.
     The face 2–3 units behind the free front is over-full (0.5615, 0.5373 against bulk 0.5154), but die-backs are
     preceded by thinning (density of the 4 units behind the front 0.156, 0.303, 0.411, 0.468, 0.495, 0.509 at 1…6
     generations before a retreat ≥ 3 units, against 0.524), not by a boom: the front retreats by thinning, a ring
     dies by boom and bust (ffsw). Two mechanisms, two prices.
   - Verdict (SWEEP.md §7.5): on the surrogate the front's exponent is the tube price (two tubes); on gump it is the
     price at loop² 16 (0.2064 against 0.2072) and 0.006 below it at loop² 12 (0.1956 against 0.2018, 4.5σ), where the
     measured tubes (84–108 cells) die by a flash of the whole ring (ffsw's boom and bust), not by a sweep. [conjectured, argued] The front bounds the
     long-tube price from above, so the loop² 12 price must keep falling towards ≈ 0.195 (the card's 108→120 chord
     0.1957 ± 0.0016 is already there).
   - Other girths (SWEEP.md §7.7; `X1=2 X2=5 python3 compound.py 2 3 …/plain16_20*.txt`): loop² 16, four runs: front
     **0.2064 ± 0.0030 per cell** over 24–60 cells against its tubes' price 0.2072 (54–84 cells): the conjecture holds
     there within 0.001; the tighter girth's front is cheaper by 0.011 ± 0.003 at 24–48 cells, the direction of the
     lifetimes. Girth 6 ((6,0), one run, stepper validated on (6,0),(0,4)): 0.1846 ± 0.0010 over 18–54 cells, but a
     fresh cut is pushed back one unit 150 times less often than the free front: the shallow curve of a wide front
     measures the raggedness of its leading unit (face density 0.18 there), not the bulk; no statement on the wide
     price 0.2087 [reading conjectured]. Surrogate girth 3 ((3,0), splitting, two replications, ancestors collapse
     to 2–3): front 3.98 ± 0.12 per unit against the tube's 2.22–2.34: there the tube dies by a flash and the front is
     irrelevant; so the predecessor's "κ* is at most every local price" is false (a stretch with living bulk on one
     side is refilled from it; a ring is not). Loop² 13 (two attempts aborted: a 3-unit wall is too thin on that
     lattice; rerun with a 12-unit wall under way) and surrogate girth 6 under way.
   - Lifetimes (`tubemodel.py`; SWEEP.md §7.6): ten loop² 12 tubes (60–132 cells) fit "flash of the ring +
     nucleate-and-sweep at a fixed price κ" with χ² 6.1 on 7 at κ = 0.180, but only because of the card's 120-cell
     value; without it, or with the CPU code's, every κ from 0.17 to 0.20 fits. Lifetimes up to 132 cells do not
     measure the sweep price. An estimate from measured parts (`crossover.py`: band cut at ffsw's rate, fresh edges,
     the measured two-front curve) gives the sweep 3% of the death rate at 84 cells, 8% at 132, one half near 260
     cells [conjectured, e^{±2}]: the measured tubes die by the flash (as ffsw saw), and their fall from 0.2044 to
     0.2016 is the flash's own.

### State and next steps (second task)

- Done: κ of gump's loop² 12 front, model-free, 0.1956 ± 0.0014 per cell (1.174 per unit of s) over 18–48 cells,
  fourteen runs; surrogate agreement (two tubes); splitting's failure on gump; the mechanism difference (front:
  thinning; ring: boom and bust); the lifetime fits and the crossover estimate.
- Running or queued at this commit (scripts `run_plain2.sh`, `run_plain3.sh`, `run_plain4.sh`, `run_dice_wide.sh`,
  started one after another by waiter scripts under `research/scratch/blast/b2drift/s2/after*.sh`): loop² 16 (three
  to four runs), the girth-6 tube (6,0) (validation on (6,0),(0,4) first), the loop² 13 tube (1,3) (validation on
  (1,3),(0,7) first), surrogate tubes (3,0) and (6,0) by splitting. Forecasts R8, R9, R14–R19 wait for them.
- Next, in order: (1) the front's curve beyond 54 cells needs an estimator that beats plain counting; splitting
  fails because crossing states differ by orders of magnitude in their chance to go on; a first stage of thousands
  of independent plain-run crossings at depth 5 might keep enough ancestors; (2) the ring's flash price as a
  function of length (why 0.2044 → 0.2016) is the open half of the tube problem; (3) the bound "long-tube price ≤
  κ_R" needs the two-front independence and the endgame checked.
- SWEEP.md sections 7.4–8 are generated: edit the templates `research/scratch/blast/b2drift/s2/tmpl_74.md`,
  `tail76.md`, `tail8.md` and run `./compose.sh` (it reads every `plain12_1*.txt`); if the scratch is gone, edit
  SWEEP.md by hand.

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
