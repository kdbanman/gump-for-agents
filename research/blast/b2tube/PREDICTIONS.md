# blast/b2tube: forecasts, frozen before the measurement

All about the dice surrogate S (rho1 = 0.44, rho2 = 0.42). "Block statement" = statement S(u,T,H,eps) of PROOF.md:
a segment of 2u units of the tube (1,1), adversary on the ten outside cells, one half in H at time 0, both halves in
H at time T with probability >= 1 - eps.

Written 2026-12-02 04:55 UTC, after one exploratory run only (`sim.py spread`, 200 replicas, which showed fronts at
about 0.3 units per generation on the tube (1,1) and about 0.02 on the girth-one tube (1,0)).

- F1 (p = 0.70): on the girth-one tube (1,0),(0,L), ln(mean lifetime from a density-1/2 start) grows by less than
  0.25 per unit of length between L = 16 and L = 24.
- F2 (p = 0.50): the same growth between L = 32 and L = 48 is below 0.15 per unit.
- F3 (p = 0.75): on the tube (1,1) there are u <= 12, T <= 60 and H = {at least m live cells in the half} for which
  the Monte Carlo failure frequency against each of three fixed outsides (all dead, all alive, fresh coins of
  density 1/2 each generation) and the worst start I can find is below 0.09 (the threshold of Theorem B).
- F4 (p = 0.45): the same below 0.03.
- F5 (p = 0.70): at u = 4 (24 cells) no (T, m) brings that frequency below 0.20.
- F6 (p = 0.60): on a region small enough for the exact game (18 cells), the optimal adversary's failure
  probability exceeds that of the best of the three fixed outsides by a factor above 1.3.
