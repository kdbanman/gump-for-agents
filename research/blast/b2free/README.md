# blast/b2free: exponential lifetime, proved, for gump's rule over coins on a row of cells

Agent `b2free`, 2026-12-02. The proof is `PROOF.md` (statement in §0; for a referee). This file is the standing
account: what is claimed, the command behind each number, what is not checked.

## Claims

1. **[proved] Theorem 1 (`PROOF.md` §0–§5).** Gump's rule B45/S345 on a ring of L cells of one orientation along a
   line of a {111} layer (two in-layer neighbours each; the three cells beneath each cell replaced by fresh
   coins of densities ρ1, ρ2 every generation; no coin is shared, so shared coins = private dice here): if
   ρ1²ρ2 ≥ 4/5, then L·ln(1/(2ε)) − ln(1 + L/4) − ln(4 ln 2 + 2L² ln(1/q)) ≤ ln τ ≤ L·ln(1/β) for every L ≥ 3
   (ε = 1 − ρ1²ρ2, q = ρ1²ρ2, β = (1−ρ1)²(1−ρ2); τ the quasi-stationary mean lifetime), and from the full line
   P(T = t) ≤ (2ε)^L (1 + L/4) at every t. Sharper rates ln z by certificates (0.916, 1.504, 2.067, 2.888 at
   ε = 1/5, 3/20, 1/10, 1/20). Checks: `python3 check_peierls.py cert | exact | float | thm`.
2. **[proved] Theorem 2 (§6).** The same for one row of the kagome lattice of a face (two orientations alternating,
   nearest neighbours; the row along a hull face's edge) over gump's real **shared** cells beneath as coins, where
   the two cells of one cube share a coin: with ε̃ = (1 − 2ρ1²ρ2 + ρ1³ρ2²)^{1/2} ≤ 1/5 (ρ ≥ 0.9647 for equal
   densities). Checks: `python3 line.py rowgeom 8`, `python3 line.py rowvalidate 8 1500`, `python3 check_peierls.py row`.
3. **[proved] Corollary 7 (§6): a finite-size criterion with an explicit threshold, for any process.** On a ring of N
   blocks (3 | N): if each block J has at each step an event O(J, n) of probability ≥ 124/125 (independent in time,
   independent within each residue class mod 3) such that J is good at step n whenever O(J, n) occurs and one of
   J − 1, J, J + 1 was good at step n − 1, whatever the rest does, then from the all-good start the first step
   without a good block has mean ≥ (5/2)^N / (8(1 + N/4)). Self-contained (a Peierls bound by the genealogy of gaps:
   a gap loses two cells a generation, so the fatal gap's ancestry holds L + 2(nodes − 1) closed sites); no
   published percolation theorem. Not applied to any face here. (`b2tube/PROOF.md` Theorem B is a relative of it
   on the brick lattice, found independently, with threshold 0.090 for its own closure events.)
4. **[proved] Proposition 6 (§7).** On every face with six neighbours per cell the one-step comparison that
   certifies its own dead neighbours dies in O(ln A) generations at every coin density
   (branching number ≤ 7·(1/8)(1 − (7/8)⁶) = 0.482).
5. **[measured] The information-monotone (sandwich) chain floods** on a wrapped face of 768 cells of the dice
   surrogate: 3 unknown cells in an exactly known living face become 566 after 20 generations and no cell is
   known alive after 40, at (0.44, 0.42) (20 seeds) and at ρ = 0.3 … 0.9 (6 seeds each).
   `python3 sandwich.py check`; `python3 sandwich.py hole 16 1 0.44 0.42 20`; `data/sandwich_*.txt`.
6. **[measured, exact arithmetic in floats] The line and the row are subcritical at gump's densities**: ln τ = 0.423
   (line) and 0.495 (row over shared coins) for every L from 8 to 12; the line's threshold for equal densities is
   between 0.66 and 0.70; shared coins shorten the life (ln τ 21.45 against 24.60 at ρ = 0.8, 12 cells).
   `python3 line.py tau 0.44 0.42 4 12`; `python3 line.py rowtau 0.8 0.8 4 12`; `data/line_tau*.txt`, `data/row_tau.txt`.

How far from gump: the faces are one row of cells (the argument needs "open coins make a cell with any live
cell in its closed neighbourhood alive", which holds iff no cell has three in-layer neighbours: `PROOF.md` §7), and
the densities are ρ ≥ 0.9284 (0.9647 with shared coins) against gump's 0.42–0.44, where these faces die in O(1).

## Validation of the steppers (rule of the brief)

- `python3 line.py validate L 1500` (L = 3, 5, 8, 11) and `python3 line.py rowvalidate L 1500` (L = 6, 8, 12): the
  closed form "alive next iff x[j−1] + x[j] + x[j+1] + b[j] ≥ 4" against `reference/oracle.py`'s `step` with the
  line or row and its cells beneath placed in the oracle's torus: 0 mismatches; negative control (a swapped
  neighbour) fails. `data/validate.txt`, `data/validate_row.txt`.
- `python3 sandwich.py check`: neighbour lists against the oracle's offsets; over 2,000 generations no known cell of
  the sandwich chain contradicts the true chain; negative control (unknown treated as dead) fails.
- `python3 genealogy.py sim L ε n`: Lemma 2 of the proof asserted on 15,000 simulated deaths. `python3 genealogy.py w`:
  Lemma 4 and the union bound below the root against exact probabilities.

## Files

`PROOF.md` (the proof), `PREDICTIONS.md` (three forecasts, frozen in commit 754e33b, scored), `line.py` (line and
row: geometry, oracle validation, exact kernels and lifetimes), `check_peierls.py` (certificates and the bound
against exact death probabilities), `genealogy.py` (the combinatorics checked on simulated deaths), `sandwich.py`
(the sandwich chain on wrapped faces), `data/` (outputs of every command named above).

## Tried and dropped (a line each)

- Lyapunov functions 1 − exp(−Φ) with Φ additive over cells or blocks and the product kernel (Hölder over colour
  classes makes the one-step log-Laplace transform local): a compact healthy cluster is at the maximum of Φ per
  block and can only lose in its interior, so the provable exponent is capped at (gain at the boundary)/(loss per
  block), independent of the area; with blocks of ln A cells the method would give ln τ ≥ c·A/ln A at best.
- Positive duality: 1 − θ·a(x) is not dominated by a positive combination of decreasing product functions unless
  trivially (the full neighbourhood kills).
- One-step certified comparison on a full face: Proposition 6 (subcritical at every density).
- Degenerate coin densities (b constant): the all-one-orientation state goes to the full face and dies in two
  generations with probability 1.
- The sandwich chain as "whatever the outside does": floods (claim 5).

## State and next steps (for a successor)

**State.** Proved and committed: Theorems 1, 1′, 2, Corollary 7, Proposition 6 (`PROOF.md`); none refereed. The
theorems are about one row of cells (two in-layer neighbours per cell) at coin densities ρ ≥ 0.9284 (0.9647 with
shared coins). `PROOF.md` §9 lists where a referee should press.

**Towards gump's own densities (0.42–0.44).**
- Not on these vessels: the line and the row are subcritical there (ln τ = 0.42 and 0.49, flat in L) and their
  threshold is ρ ≈ 0.66–0.70 [measured]. At gump's densities life is carried by cells with 2 to 4 live in-layer
  neighbours, so the face must have cells with at least three neighbours, and then (O) of the proof is false
  (a dead cell with one live neighbour needs b = 3, a cell with three dies with b = 3).
- On a row the interval can be widened but not to gump: the comparison "open iff b = 3" cannot go below the
  threshold of three-parent oriented site percolation (q ≈ 0.54, ρ ≈ 0.81); below that one must use the true
  law "a cell is dry next iff b ≤ g", g = number of dry cells among itself and its two neighbours, i.e. weights
  P(b ≤ 2), P(b ≤ 1), P(b = 0) for own sites according to the dry cells beneath them in space-time. The obstacle
  is bookkeeping, not an idea: short gaps (1 or 2 cells, which have no interior) and the end cells of long gaps
  must enter the genealogy as influencers, and a gap may influence two gaps of the next generation, so the
  genealogy is no longer a tree; assign each influencer to one child and bound the other child's end cell by the
  next weaker weight.
- On faces with six neighbours every one-step comparison that certifies its own dead neighbours is subcritical
  (Proposition 6), and the sandwich chain floods at every density tried. What is left is a block statement
  "whatever the rest does" certified by an exact game (`b2tube/PROOF.md` §3, statement S; `b2drift` for tori).
  **The one step I would take:** the densities are free, and nobody has run the 12-cell game (two pieces of two
  units of the tube (1,1),(0,L)) at densities other than gump's. A cheap necessary test: f = "one of the two pieces
  is empty", m_T(ρ1, ρ2) = min over starts of the game value V_T^f; S(2, T, H, ε) is impossible for every H unless
  m_T < 0.0902. The left and right outside act on disjoint halves, so one generation of the recursion is a
  bilinear maximum (4096 states × ≤ 32 × 32 actions), about a second in numpy. If m_T < 0.09 somewhere, find H by
  deleting bad piece states until S holds; with `b2tube`'s Theorem R that would be an unconditional theorem on a
  real tube with six neighbours per cell, at that density. Not started.

**Towards two real layers (the skin chain, d = 2).**
- Make the cells beneath a row real and put coins beneath them: the cells one layer in then have the row cells
  above, their own in-layer neighbours and deeper cells as neighbours, more than two in the vessel, so crowding
  returns and (O) fails for them; Lemma 1's threshold form is lost. Only Corollary 7 survives, as the comparison
  step, and it needs a block event for the two-layer strip.
- Two further costs already visible in Theorem 2: real cells beneath are shared between cells of the layer above,
  so "closed" events are positively correlated (ε becomes ε̃ = (1 − 2q + ρ1³ρ2²)^{1/2}; one dead shared cell closes
  two sites); and with real cells beneath, the counts b are no longer independent in time, so hypothesis (I) of
  Corollary 7 has to be proved for the block events (independence three blocks apart and from step to step needs
  block steps longer than the depth's memory, or fresh coins below the deepest real layer and a block step that
  re-reads them).

**Other open ends.** Faces growing in both directions need the genealogy of two-dimensional dry regions (a region
loses its inner boundary each generation; the count must pay only for own sites, not for the region); paths with
free ends (an end gap loses one cell a generation; two generating functions); existence of lim ln τ/L on the row.

## Not checked

See `PROOF.md` §9. In particular: no second reader; paths with free ends not treated; nothing two-dimensional;
Corollary 7 not applied; the exact lifetimes are from one floating-point code.
