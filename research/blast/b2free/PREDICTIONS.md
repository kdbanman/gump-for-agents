# blast/b2free: forecasts (frozen before the result is looked at)

Written 2026-12-02 05:06 UTC, before any script of this directory has been run.

1. **The Peierls bound of PROOF.md holds on every exact case** (`check_peierls.py`: exact P_full(T = t) of the
   line chain, rings of 3 to 12 cells, t ≤ 60, closing probability 1/20 … 1/5, against (2ε)^L (1 + L/4)).
   Probability that no case violates it: **0.9** (a violation would mean the counting in the proof is wrong).
2. **The line is subcritical at gump's own coin densities and its critical density (ρ1 = ρ2 = ρ) lies in
   [0.68, 0.82]**, read from exact ln τ of rings of 6 to 14 cells (the density at which the step of ln τ per cell
   stops falling with L). Probability: **0.6**. (So the theorem's interval ρ1²ρ2 ≥ 4/5, i.e. ρ ≥ 0.928, would be
   within a factor 1.35 of the true threshold in ρ and far from gump's 0.42–0.44.)
3. **Sandwich (bounding) chain on a wrapped 2D face of the dice surrogate at (0.44, 0.42)**: a disc of exactly
   known typical living state surrounded by unknown cells loses its known-alive cells (the unknown region floods
   the face) rather than growing. Probability that the unknown floods: **0.75**. If it floods, the finite-size
   criterion through the information-monotone chain is dead at gump's densities; if the known region grows, it is
   the route to full faces.

## Scored (2026-12-02, after the runs; commit 754e33b froze the three forecasts above)

1. **Held.** No violation: `check_peierls.py exact` (largest ratio truth/bound 0.44), `float` (0.77), `row` (0.12).
2. **First half held; second half not decidable.** The line is subcritical at (0.44, 0.42) (ln τ = 0.423, flat in
   L). The threshold for equal densities is between 0.66 and 0.70 (`data/line_tau_crit.txt`): whether it is above
   0.68 cannot be read from rings of ≤ 13 cells (the step per cell at 0.68 is 0.125 → 0.098 and still falling).
3. **Held.** The unknown floods at (0.44, 0.42) (`data/sandwich_gump.txt`) and at every equal density tried from 0.3
   to 0.9 (`data/sandwich_scan.txt`).
