# blast/b2tube: a lower bound e^{cL} for the dice surrogate on tubes — reduced, not proved

Agent `b2tube`, 2026-12-02, 04:13–06:15 UTC (deadline moved up by the PI). Object: the one-layer dice surrogate
S (ρ1 = 0.44, ρ2 = 0.42) on the tubes (1,1),(0,L), three cells per unit of length. Target: ln τ ≥ c·L − C.

**The target theorem is not proved.** `PROOF.md` holds a complete proof of its reduction to one finite
statement S(u, T, H, ε), an unconditional logarithmic bound, and the evidence for S. Nothing is refereed.

## Results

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

## State and next steps (for a successor with only the repository)

- **What remains between the reduction and the theorem:** exactly S(u, T, H, ε) with ε < 0.09017, for one
  (u, T, H). Then Theorem R gives ln τ ≥ (ln x(ε)/2u)·L − 3 ln L − C with x(0.044) = 12, x(0.035) = 17.5.
- **Numbers and margins:** against the adversaries tried, the worst failure is 0.035–0.044 at u = 16 (margin 2),
  0.069 at u = 14 (margin 1.3), above threshold at u = 12. The true adversary is unknown; at 12 cells it is 2.7
  times faster than the best myopic one.
- **The exact computation that would close it by enumeration does not have a feasible cost:** S at u = 14–16 is a
  game on 2^{84}–2^{96} states with 576 actions and T = 75–90 steps. The largest game that can be run exactly
  (about 24 cells, 2^{24} states: of the order of 10^{13} operations with a transfer product, hours in C) would
  only confirm failure there (measured 0.39–0.72 at 24 cells even against fixed outsides).
- **So the next step is a method, not a run.** In order of my belief: (a) a potential certificate (route 2 of
  `PROOF.md` §6): find a local "reproductive value" f of clumps and λ, κ < 1 with E[λ^{f(X′)}|x] ≤ κλ^{f(x)} for
  all sparse block states and all outsides, checked as a joint-spectral-radius certificate that is valid for
  every block length; first experiment: on the 12- and 15-cell games, take f = −ln(1 − V_T)/… from `game.py`
  and test whether it is close to additive over separated clumps; (b) weaken S and re-prove Theorem B so that
  spreading is asked with moderate probability and only persistence with high probability (lowers u, not the
  nature of the problem); (c) a referee for §§2–5 (start with Lemma B2 (d) and Claim 1).
- **Do not repeat:** the girth-one tube (item 6); enumeration of blocks ≤ 24 cells as a route to S (items 3, 4);
  a one-step monotone minorant on 9-cell blocks (item 5); functionals of the form Π_blocks u(block state) as a
  global certificate P U ≤ (1 − μ) + μU with 1 − μ exponentially small (they cannot work: in a long good run the
  product loses a constant per block while growth is only at its two ends; `PROOF.md` uses Theorem B instead).

## Forecasts (`PREDICTIONS.md`, frozen in commit f8d9410 before the measurements)

F1 right (0.11 per unit, forecast < 0.25). F2 right (≥ 0.07, forecast < 0.15; the L = 48 mean is censored).
F3 wrong (no count-based H at u ≤ 12 came below 0.09: 0.21–0.34 at u = 8; with score-based H 0.10 at u = 12).
F4 wrong. F5 right (0.39–0.72 at u = 4). F6 right at 12 cells, not 18 as written (factor 14 over the best fixed
outside at T = 10; the 18-cell game was not run). 4 of 6.

## Files

`PROOF.md` (statement, definitions, every lemma); `tube.py` (the tube, exact a(s,k)); `verifyB.py`, `verifyP.py`
(exact checks); `game.py` (the exact game, float64), `gameup.py` (integer upper bounds; `--mc`, `--brute`),
`train.py` + `policies.npz` (one-sided optimal players); `blockmc.py`, `blockmc2.py`, `sim.py` (Monte Carlo);
`onestep.py` (route-1 probe); `data/` (raw outputs).

## Not checked

No referee. No exact game above 15 cells. The Monte Carlo has one seed per row, no adaptive adversary beyond the
12-cell players, no systematic search over starts, and H was tuned by hand (the score is not a potential). No
stepper here was compared with `reference/oracle.py`: the object is the dice surrogate, whose kernel is taken
from `rigour/geom.py` (itself checked against the oracle by `rigour/check_graph.py`, which I did not rerun) and
from the exact table `tube.py` prints, which reproduces the brief's a(s,k). The 12-cell game's bookkeeping is
checked by simulation for two outsides and by brute force at 40 states, not by a second program.
