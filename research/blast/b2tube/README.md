# blast/b2tube: a lower bound e^{cL} for the dice surrogate on tubes — reduced, not proved

Agent `b2tube`, 2026-12-02, 04:13–06:15 UTC (deadline moved up by the PI), then its successor from 05:43 UTC.
Object: the one-layer dice surrogate S (ρ1 = 0.44, ρ2 = 0.42, and in the second part any (ρ1, ρ2)) on the tubes
(1,1),(0,L), three cells per unit of length. Target: ln τ ≥ c·L − C.

**The target theorem is not proved.** `PROOF.md` holds a complete proof of its reduction to one finite
statement S(u, T, H, ε), an unconditional logarithmic bound, and the evidence for S; the referee `ref-b2`
(`../ref-b2/REVIEW.md`) found Theorem B, Lemma A, Claims 1–2, Theorem R, Lemma P and the Corollary correct as
stated. `PROOF2.md` (second part) shows that **no coin density lets an exactly solvable block (12 or 18 cells,
tubes (1,1) and (1,0); 24 cells of (1,0) at its best density) satisfy S**, and sharpens Theorem B's threshold from φ⁻⁵ = 0.0902 to **1/9** (Theorem B*,
found correct by the referee) and, with a computer certificate, to **0.135** (Theorem B**, not refereed).

## Second part (`PROOF2.md`; results 7–12)

7. **[computed, float64] 12-cell blocks fail at every coin density scanned.** The necessary value
   nec(2, T) = min over half-states h of the worst T-step probability that some half is empty (a lower bound for
   every good set H, Lemma M) is ≥ 0.328 over 128 densities of [0,1]² (grid 0.1 plus gump's values; T ≤ 8, and
   T ≤ 24–30 on four rows); min 0.328 at (0.1, 0.6), T = 1; for T ≥ 2 min 0.497 at (0.5, 0.5). At gump's
   densities 0.442. The least ε for which ANY good set exists exceeds 0.8 at the three best (density, T).
   `python3 game2.py scan 4 1 Tmax ρ1s ρ2s` (`data/scan12_K1.txt`); `python3 game18.py star 4 1 T lo hi 6 ρ1 ρ2`
   (`data/star.txt`). Girth-one tube (1,0): min nec 0.419 (`data/scan12_K0.txt`, the whole grid).
8. **[computed, float64] 18-cell blocks (u = 3) fail too:** nec ≥ 0.218 at four densities ((0.6, 0.5): 0.233 at
   T = 4; gump's: 0.281), and no good set exists at ε = 0.7 ((0.6, 0.5), T = 4; there ε* = 0.856) or ε = 0.8
   (gump's, T = 2).
   From the best 18-cell state the optimal outside empties a half within 4 generations with probability 0.115.
   `python3 game18.py nec 6 1 12 ρ1 ρ2` (`data/nec18.txt`); `python3 game18.py star 6 1 4 0.2 0.7 5 0.6 0.5`.
   Engine: `gamec.c` via `game18.py` (8–10 s per generation at 18 cells), equal to `game2.py` to 8·10⁻¹⁶
   (`python3 game18.py check`); `game2.py` equals `game.py` to 3·10⁻¹⁶ and brute force over all outside patterns
   in exact Fractions (`python3 certify.py --brute 4 1 1 11/25 21/50 30`).
8a. **[computed, float64] The girth-one tube (1,0) fails too, less badly:** nec ≥ 0.419 at 12 cells (all densities
   of the grid), ≥ 0.184 at 18 cells (121 densities; min at (0.6, 0.7), T = 8); ε*(3, T) at (0.6, 0.7) = 0.739,
   0.594, 0.525, 0.492, 0.497, 0.507, 0.521 at T = 6, 8, 11, 14, 18, 24, 32; 0.479 at (0.7, 0.6), T = 14; > 0.9 at
   gump's densities (`data/star18_K0_more.txt`). `python3 game18.py scan 6 0 16 …`
   (`data/scan18_K0.txt`), `python3 game18.py star 6 0 14 0.1 0.9 7 0.6 0.7` (`data/star18_K0.txt`). What binds
   (`data/diag18_K0.txt`): a lone live cell at the outer end of a half whose partner is empty (failure 0.49):
   deleting such states from H makes the deletion empty H, so every good set must contain states that die.
8b. **[computed] The largest exact game, 24 cells of the girth-one tube, run as a certificate, fails:** the deletion
   of Lemma M in integer arithmetic rounded up at ε = 27/200, T = 14, ρ = (3/5, 7/10) (`python3 game18.py Hup 8 0 14
   27/200 3/5 7/10 <file.npy>`; 47–55 min per pass) deletes 609 of the 4095 non-empty half-states in pass 1 and all
   remaining 3486 in pass 2 (every one at failure 0.594–0.648): no good set (`data/H24_K0.txt`; upper bounds, so
   not a proof, but the margin is 0.46). The necessary value there is already small (nec = 0.078 at T = 12,
   `data/nec24_K0.txt`): what fails is closure of the good set, not survival. Had it stopped at a non-empty H, that pass would have proved S(4, 14, H, 0.135)
   and an exponential lifetime on (1,0),(0,8n). The same machinery certifies S(3, 14, H, 1/2) at 18 cells
   (`data/cert18_K0.txt`, a test: 1/2 is above every threshold).
8c. **[computed] The route-2 additivity test the predecessor proposed:** on 18 cells of (1,1) at gump's densities,
   −ln V_10 (the optimal adversary's kill probability) is additive over two clumps separated by two empty units to
   within a factor ~1.5 for most pairs (median ratio 0.93, 10–90% range 0.60–1.13, extremes 0.36 and 2.51; adjacent
   clumps: median 0.72). `python3 additive.py 10 0.44 0.42` (`data/additive.txt`). Girth-one ε* at 12 cells: 0.75
   (T = 8), so on that tube ε* = 0.75, 0.49, > 0.135 at 12, 18, 24 cells.
9. **[proved] Lemma M:** good sets are closed under union; the largest one is found by deletion; nec ≤ ε*. So
   "a wider good set" cannot help, and the negative answers above hold for every H.
10. **[proved; checked exactly on small rings] Theorem B*:** Theorem B with the eroded-set constraint kept in the
   count; condition x(1 − εx) − (1 + εx + ε²x²) ≥ 2(εx)^{3/2}x^{1/2}, solvable iff ε ≤ 1/9 (equality at x = 9/4);
   x(0.09) = 4.53 (was 2.78). Hence Theorem R holds for ε ≤ 1/9. `python3 verifyBstar.py` (2 min,
   `data/verifyBstar.txt`, `ALL CHECKS PASSED`). **[proved with a computer certificate] Theorem B**:** the same
   count, with the length-1 words removed exactly and a finite lower bound on G′^{(s)}_1, certifies ε ≤ 27/200 =
   0.135 (x = 2; ε = 0.12: x = 3.05); the count diverges at 0.1375. `python3 verifyB2.py scan 200`,
   `python3 verifyB2.py 27/200 2 200` (`data/verifyB2.txt`); with no floating point at all:
   `python3 verifyB2.py exact 27/200 2 200` (`data/verifyB2_exact.txt`). So **Theorem R holds for ε ≤ 0.135**. The
   predecessor's worst measured failure at u = 12, 0.103 ± 0.007 (which the referee noted refutes S at u = 12
   under φ⁻⁵), is below it.
11. **[proved given the literature value p_c^site ≈ 0.7055] The ceiling of the method:** no lemma with Theorem B's
   hypothesis can work above ε ≈ 0.2945 (independent closures are subcritical there); 12-cell blocks are excluded
   for every such lemma.

12. **[measured] Under the threshold 0.135 the block size is u ≈ 12.** `blockmc2.py` with the predecessor's
   score-based H and four outsides: worst re-measured failure 0.31 ± 0.01 at u = 8, **0.185 ± 0.009 at u = 10**
   (S refuted there for these H), 0.103 ± 0.007 at u = 12 (not excluded). `python3 blockmc2.py 10 50 5 1.5 120 150
   41 core dead,greedy,tr:kill-dead,tr:pop-copy`; `… 8 40 4 1.5 120 150 42 …` (`data/mc_u10_trained.txt`,
   `data/mc_u8_trained.txt`). With the 18-cell one-sided optimal players added (`python3 train18.py`; policies
   `tr18:kill-dead`, `tr18:pop-dead` in `blockmc2.py`), u = 12 rises to **0.1225 ± 0.0073** (`data/mc_u12_tr18.txt`):
   below 0.135 by 1.7σ only (second seed: 0.111 ± 0.007; fragile starts: 0.1175 ± 0.0072; `data/mc_u12_tr18_*.txt`);
   u = 11 with the same six outsides: 0.131 ± 0.0075 (`data/mc_u11_tr18.txt`). Lower bounds on the game value only:
   the margin at u = 12 is thin; u = 14 (0.069 with 12-cell players) is the safer target for a certificate.

## Results (first part, `PROOF.md`)

1. **[proved] Theorem R (the reduction).** If the block statement S(u, T, H, ε) holds for some u ≥ 2, T, H and
   ε ≤ (v − 1)/(v²(v + 1)), v > 1 (the right side is at most φ⁻⁵ = 0.09017), then on every tube (1,1),(0,2un),
   n ≥ 2, from every start with every piece in H: P(T_ext ≤ tT) ≤ t(n + 1)v⁻²ⁿ; and for the quasi-stationary
   lifetime ln τ ≥ (ln v²/2u)·L − 3 ln L − C(u, T). `PROOF.md` §§2–5. S(u, T, H, ε): in the game on 2u
   consecutive units where an adversary sets the ten outside cells every generation, from every state with one
   half in H, both halves are in H after T generations with probability ≥ 1 − ε. Ingredients, each proved there:
   - Lemma A (product supermartingale): for disjoint segments, E Π f_j(X_T|R_j) ≤ Π (game value of f_j). Uses only
     the product kernel.
   - Theorem B: oriented percolation on a ring of n sites with staggered rows, when only
     P(a given set of sites is closed) ≤ ε^{size} is known (no independence): P(the open cluster of a full row
     dies exactly at row t) ≤ εⁿ + n·x⁻ⁿ for ε ≤ (√x − 1)/(x(√x + 1)). Proof by minimal blocking histories and a
     scalar fixed point of a generating function; threshold φ⁻⁵.
   - Lemma P: on (1,1),(0,L), L ≥ 5, every state is reached from every state with a living successor in
     ⌈L/2⌉ + 5 generations with probability ≥ (2541/31250)^{3L(⌈L/2⌉+5)} (gives τ from the named start).
   Checks: `python3 verifyB.py` (1 s; exhaustive over all histories of the rings n ≤ 7, t ≤ 4: 15 (n, t) pairs,
   structure (a)–(e) of the minimal histories and the weight inequality as exact polynomials in ε; prints
   `ALL CHECKS PASSED`); `python3 verifyB.py --mc` (9 s); `python3 verifyP.py 5 6` (1 s; exhaustive over 2^15 and
   2^18 states).
2. **[proved; constants by integer arithmetic rounded up] Proposition L (unconditional, logarithmic).** From the
   start "all X alive" on (1,1),(0,L), L ≥ 8: P(T_ext ≤ t) ≤ V̄_t^{⌊L/4⌋}, V̄_t = 0.2938390, 0.6458417, 0.8273415,
   0.9159713, 0.9591096, 0.9932464, 0.9988857 at t = 4, 8, 12, 16, 20, 30, 40 (V̄_t bounds the value of the exact
   12-cell game "empty at time t"). `python3 gameup.py 40` (25 s). This is "alive at time 5.5·ln L with
   probability ½", nothing more: it is what worst-case small blocks give without reseeding.
3. **[measured] Evidence for S** (`python3 blockmc2.py u T θ width nstarts reps seed core policies [weak]`;
   H = {core score ≥ θ}; outsides dead/alive/coin/copy/greedy and four one-sided optimal players of the 12-cell
   game from `python3 train.py`; "worst" re-measured with 2000 fresh replicas). Worst failure frequency found:
   u = 12 (72 cells, T = 60, θ = 6): 0.103 ± 0.007; u = 14 (84, 75, 7): 0.069 ± 0.006; u = 16 (96, 90, 8):
   0.035 ± 0.004, 0.044 ± 0.005, 0.042 ± 0.005 in three runs (trained players; fixed outsides; the 120 most
   fragile of 2400 starts); u = 20 (120, 120, 10): 0.011 ± 0.002. Mean failures 0.044, 0.021, 0.010, 0.0025.
   Small blocks fail: u = 4 (24 cells), count-based H: 0.39–0.72; u = 8: 0.21–0.34 (`blockmc.py`).
   Commands: `blockmc2.py 12 60 6 1.5 120 150 32 core dead,greedy,tr:kill-dead,tr:pop-copy`;
   `… 14 75 7 1.5 120 150 33 core dead,greedy,tr:kill-dead,tr:pop-copy`;
   `… 16 90 8 1.5 120 150 21 core dead,greedy,tr:kill-dead,tr:kill-copy,tr:pop-dead,tr:pop-copy`;
   `… 16 90 8 1.5 120 150 12 core`; `… 16 90 8 1.5 120 150 31 core dead,tr:kill-dead,tr:pop-copy weak`;
   `… 20 120 10 2 100 150 34 core dead,tr:kill-dead,tr:pop-copy`; `blockmc.py 4 25 1000 1 3,4,6,8 "2,10;3,10;3,9;4,10"`.
   Outputs in `data/`. These are frequencies against nine particular outsides and a few hundred starts: not a bound.
4. **[computed, float64] How strong an adversary is, exactly, at 12 cells** (`python3 game.py 4 30`, 30 s): from
   the best start, P(empty at T = 10) = 0.684 against the optimal adaptive outside, 0.287 against the best
   one-step-myopic one, 0.047 with a dead outside, 0.007 with a live one; asymptotic rates 0.165, 0.06, 0.013 per
   generation. Checked: `python3 gameup.py --mc` (dead and alive outsides against simulation, within 2σ) and
   `python3 gameup.py --brute` (14 s; brute force over all 1024 outside patterns at 40 random states: agreement to 2·10⁻¹⁶).
   At 15 cells (`python3 game.py 5 10 opt,dead,myopic`, 8 min; `data/game_w5.txt`): 0.390, 0.103, 0.026 at T = 10,
   rates 0.084, 0.023, 0.006. So one more unit halves the optimal adversary's kill rate (0.165 → 0.084, a factor
   e^{−0.68}, the tube's own price per unit); extrapolated from these two sizes only [conjectured], a half of u units
   is emptied within T = 90 with probability about 90·0.165·e^{−0.68(u−4)}: 0.09 at u = 11.5, 0.064 at 12, 0.017 at
   14, 0.004 at 16 — the order of the Monte Carlo's worst failures (0.10, 0.07, 0.04, which also count halves that
   are alive but below θ).
5. **[computed, float64] A one-step monotone comparison does not exist at 9 cells** (`python3 onestep.py 3`,
   4 min): for blocks of 3 units the best set H found certifies "block in H between neighbours in H stays in H
   one generation later" with probability 0.30–0.31 only (pruning from five starting families; no set reaches
   0.5). Heuristic search, so an upper limit only for the sets tried.
6. **[measured] The girth-one tube (1,0),(0,L) is the wrong family.** Mean lifetime from a density-½ start 1030,
   2483, 4540, ≥ 14,300 at L = 16, 24, 32, 48 (400 runs each; 8 still alive at 60,000 at L = 48): ln grows by
   0.11, 0.075, ≥ 0.07 per unit, 0.024 per cell; fronts move 0.02 units per generation against 0.30 on (1,1)
   (`python3 sim.py life 0 L 400 7 60000`; `python3 sim.py spread K 120 400 200 1`). One seed; no error bars.
   (At gump's densities. At (0.6, 0.7) it is the better family for exact block games: result 8a.)

## State and next steps (for a successor with only the repository)

- **What remains between the reduction and the theorem:** S(u, T, H, ε) with ε ≤ 0.135 (Theorem B**), for one
  (u, T, H), at any coin density. Then Theorem R gives ln τ ≥ (ln x(ε)/2u)·L − 3 ln L − C.
- **Exact games cannot supply it** (results 7–8b): on (1,1) at 12 and 18 cells no good set exists even at ε = 0.7,
  at every density tried; the defect is geometric (5 of the 6 or 9 cells of a half touch the outside) and holds at
  all densities. The measured block size where S might hold under 0.135 is u ≈ 11–12 (66–72 cells; results 3, 12),
  with a thin margin against the strongest players tried (0.12–0.13); u = 14 is safer.
- **The girth-one tube (1,0) is where exact games come closest** (5 exposed cells; 18 cells cost under 1 s per
  generation, 24 cells 3–4 min): ε* = 0.49 at 18 cells, bound by lone live cells; at 24 cells no good set at
  ε = 0.135 at T = 14, ρ = (0.6, 0.7) (result 8b; one density and one T, the best of the 18-cell scan). Exact games
  fail on both tubes at every size tried; 24 cells on (1,1) were not run (8–10× the girth-one cost).
- **So the next step is a method that certifies large blocks without enumerating them:** route 2 of `PROOF.md`
  §6, reshaped by `PROOF2.md` §6: a potential that vanishes within a few units of the block's ends (the outside can
  empty anything there), H defined by a core, the drift condition checked as a max-plus / joint-spectral-radius
  computation on windows of 6–8 units with an adversary at both ends. Not started; its first probe (result 8c)
  finds the adversarial reproductive value roughly additive over separated clumps. (The cheaper step proposed
  here before, 18-cell players in the Monte Carlo, is done: result 12.) A second, independent lever: a better
  percolation lemma — the union bound stops at 0.1375, the method's ceiling is ≈ 0.2945, and `PROOF2.md` §3a
  sketches why a supermartingale over run lengths might reach further; at 0.2 the measured block size would
  drop to u ≈ 10.
- **Do not repeat:** exact games of ≤ 18 cells at any density and either tube, and 24 cells of (1,0) at (0.6, 0.7),
  T = 14 (results 7–8b); (2,−1) (it is
  (1,1) with units paired, `PROOF2.md` §4); separate persistence/spreading failures (`PROOF2.md` §5); enumeration
  of blocks ≤ 24 cells as a route to S (items 3, 4); a one-step monotone minorant on 9-cell blocks (item 5);
  functionals of the form Π_blocks u(block state) as a global certificate P U ≤ (1 − μ) + μU with 1 − μ
  exponentially small (they cannot work: in a long good run the product loses a constant per block while growth is
  only at its two ends; `PROOF.md` uses Theorem B instead); global additive potentials (`PROOF2.md` §6).

## Forecasts (`PREDICTIONS.md`, frozen in commit f8d9410 before the measurements; G1–G4 frozen in 6459deb)

F1 right (0.11 per unit, forecast < 0.25). F2 right (≥ 0.07, forecast < 0.15; the L = 48 mean is censored).
F3 wrong (no count-based H at u ≤ 12 came below 0.09: 0.21–0.34 at u = 8; with score-based H 0.10 at u = 12).
F4 wrong. F5 right (0.39–0.72 at u = 4). F6 right at 12 cells, not 18 as written (factor 14 over the best fixed
outside at T = 10; the 18-cell game was not run). 4 of 6. Second part: G1 wrong (no density near 0.09: 0.328),
G2 wrong, G3 not scorable, G4 right for T ≤ 8; G5 wrong (u = 10: 0.185, forecast below 0.135 at p = 0.55), G6
right (u = 8: 0.31 > 0.135), G7 wrong (narrowly), G8 right, G9 right, G10 right, G11 wrong, G12 wrong. 5 of 11.

## Files

`PROOF.md` (statement, definitions, every lemma); `tube.py` (the tube, exact a(s,k)); `verifyB.py`, `verifyP.py`
(exact checks); `game.py` (the exact game, float64), `gameup.py` (integer upper bounds; `--mc`, `--brute`),
`train.py` + `policies.npz` (one-sided optimal players); `blockmc.py`, `blockmc2.py`, `sim.py` (Monte Carlo);
`onestep.py` (route-1 probe); `data/` (raw outputs). Second part: `PROOF2.md`; `game2.py` (the game at any
densities and tube, numpy; `scan`, `H`), `gamec.c` + `game18.py` (the same in C, up to 21–24 cells; `check`, `nec`,
`star`), `certify.py` (integer upper bounds for any densities and H; `--brute`), `verifyBstar.py` (Theorem B*),
`verifyB2.py` (Theorem B**).

## Not checked

Second part: see `PROOF2.md` §8 (grids, not all densities; ε* at five (density, T) pairs only; p_c is a numerical
value; Theorem B* not refereed). First part: no referee until `ref-b2`. No exact game above 15 cells. The Monte Carlo has one seed per row, no adaptive adversary beyond the
12-cell players, no systematic search over starts, and H was tuned by hand (the score is not a potential). No
stepper here was compared with `reference/oracle.py`: the object is the dice surrogate, whose kernel is taken
from `rigour/geom.py` (itself checked against the oracle by `rigour/check_graph.py`, which I did not rerun) and
from the exact table `tube.py` prints, which reproduces the brief's a(s,k). The 12-cell game's bookkeeping is
checked by simulation for two outsides and by brute force at 40 states, not by a second program.
