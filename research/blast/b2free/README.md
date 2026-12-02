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
   ε = 1/5, 3/20, 1/10, 1/20). Checks: `python3 check_peierls.py cert | exact | float`.
2. **[proved] Theorem 2 (§6).** The same for one row of the kagome lattice of a face (two orientations alternating,
   nearest neighbours; the row along a hull face's edge) over gump's real **shared** cells beneath as coins, where
   the two cells of one cube share a coin: with ε̃ = (1 − 2ρ1²ρ2 + ρ1³ρ2²)^{1/2} ≤ 1/5 (ρ ≥ 0.9647 for equal
   densities). Checks: `python3 line.py rowgeom 8`, `python3 line.py rowvalidate 8 1500`, `python3 check_peierls.py row`.
3. **[proved] Corollary 7 (§6): a finite-size criterion with an explicit threshold, for any process.** On a ring of N
   blocks (3 | N), if a good block makes itself and both neighbours good at the next step except on an event of
   probability ≤ 1/125 (independent in time, independent three blocks apart), whatever the rest does, the process
   keeps a good block for a mean time ≥ (5/2)^N / (8(1 + N/4)). Self-contained (a Peierls bound by the genealogy
   of gaps: a gap loses two cells a generation, so the fatal gap's ancestry holds L + 2(nodes − 1) closed sites);
   no published percolation theorem. Not applied to any face here.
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
the densities are ρ ≥ 0.928 (0.965 with shared coins) against gump's 0.42–0.44, where these faces die in O(1).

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

## Not checked

See `PROOF.md` §9. In particular: no second reader; paths with free ends not treated; nothing two-dimensional;
Corollary 7 not applied; the exact lifetimes are from one floating-point code.
