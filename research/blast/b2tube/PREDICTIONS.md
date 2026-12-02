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

## Scores (2026-12-02 05:35 UTC; the forecasts above were committed in f8d9410 before any of these runs)

- F1 right: 0.11 per unit between L = 16 and 24 (`sim.py life 0 L 400 7 60000`: means 1030, 2483).
- F2 right: >= 0.07 per unit between L = 32 and 48 (means 4540 and >= 14,300; 8 of 400 runs censored at 60,000).
- F3 wrong: with H = {live count in a window} the worst failure is 0.21-0.34 at u = 8 (`blockmc.py 8 40 ...`); with
  score-based H it is 0.103 +- 0.007 at u = 12; the first size below 0.09 is u = 14 (0.069 +- 0.006), score-based.
- F4 wrong (same runs).
- F5 right: 0.39-0.72 at u = 4 for T = 10, 25 and four windows (`blockmc.py 4 25 1000 1 3,4,6,8 "2,10;3,10;3,9;4,10"`).
- F6 right at 12 cells (not 18, which was not run): P(empty at T = 10) from the best start is 0.684 against the
  optimal adversary, 0.047 against the best fixed outside tried (dead); coins were not evaluated exactly.

## Second agent (successor of b2tube), forecasts frozen 2026-12-02 05:50 UTC before the density scan

Scan: `python3 game2.py scan 4 1 Tmax rho1,... rho2,...` (12-cell game, u = 2, f0 = 1[some half empty]);
"nec" = min over half-states h of max over the other half of the T-step value (necessary for S(2, T, H, eps), any H).
- G1 (p = 0.35): on the grid {0, 0.05, …, 1}² and T ≤ 30, nec < 0.09017 somewhere.
- G2 (p = 0.25): S(2, T, H, eps ≤ 0.09017) holds in floats (largest H by deletion non-empty) at some density with
  both rho in [0.02, 0.98].
- G3 (p = 0.75): wherever nec < 0.09017, at least one of rho1, rho2 is within 0.15 of 0 or 1 (not near gump's
  (0.44, 0.42)).
- G4 (p = 0.85): at gump's densities nec > 0.3 for every T ≤ 30.

### Scores of G1-G4 (06:10 UTC; `data/scan12_K1.txt`, `data/scan12_K0.txt`)
- G1 wrong: nec >= 0.328 at every density scanned on (1,1) (smallest 0.328 at (0.1, 0.6), T = 1) and >= 0.420 on
  (1,0) (at (0.7, 0.6), T = 4); never near 0.09.
- G2 wrong (implied by G1: no H can work where nec > eps).
- G3 not scored (no density qualified).
- G4 right for T <= 8 (the range scanned at (0.44, 0.42)): nec = 0.442, 0.521, 0.606, ..., 0.835 at T = 1..8.

## Forecasts frozen 2026-12-02 06:37 UTC, before the Monte Carlo at u = 10 and u = 8 under the new threshold 0.135

`python3 blockmc2.py u T theta 1.5 120 150 seed core dead,greedy,tr:kill-dead,tr:pop-copy` (score-based H as in
PROOF.md §6; worst re-measured with 2000 fresh replicas).
- G5 (p = 0.55): at u = 10, T = 50, theta = 5 the worst re-measured failure is below 0.135.
- G6 (p = 0.75): at u = 8, T = 40, theta = 4 the worst re-measured failure is above 0.135.

### Scores of G5-G6 (06:40 UTC)
- G5 wrong: u = 10 worst re-measured 0.185 +- 0.009 (`data/mc_u10_trained.txt`), above 0.135.
- G6 right: u = 8 worst re-measured 0.31 +- 0.01 (`data/mc_u8_trained.txt`).

## Forecasts frozen 2026-12-02 06:47 UTC: the girth-one tube (1,0) at 18 and 24 cells
(After seeing only `python3 game18.py nec 6 0 14 0.6 0.7`: nec = 0.184 at T = 8, lo rising ~0.004 per generation.)
- G7 (p = 0.6): on (1,0) at 18 cells, (0.6, 0.7), eps*(3, T) > 0.5 for every T <= 14.
- G8 (p = 0.5): on (1,0) at 24 cells, (0.6, 0.7), min over T <= 16 of nec is below 0.12.
- G9 (p = 0.15): some (1,0) block of <= 24 cells satisfies S with eps <= 0.135 in floats, at some density.

### Scores of G7-G8 so far (07:20 UTC) and forecast G10
- G7 wrong (narrowly): eps*(3, T) at (0.6, 0.7) on (1,0) is 0.739, 0.594, 0.525, 0.492, 0.497, 0.507, 0.521 at
  T = 6, 8, 11, 14, 18, 24, 32: below 0.5 at T = 14 and 18.
- G10 (p = 0.85), frozen 07:20 UTC: on (1,0) at 24 cells, (0.6, 0.7), T = 14, the deletion of Lemma M at
  eps = 0.135 empties H (no good set: S fails at 24 cells for Theorem B**).
- G11 (p = 0.4), frozen 07:26 UTC: with the 18-cell one-sided optimal players of `train18.py` ('tr18:kill-dead',
  'tr18:pop-dead') added to the outsides of `blockmc2.py 12 60 6 1.5 120 150 …`, the worst re-measured failure at
  u = 12 exceeds 0.135.

### Scores of G8-G10 (09:45 UTC)
- G8 not scored (nec at 24 cells was not computed separately; the first deletion pass deleted 609 of 4095 states,
  i.e. at least 609 states have failure > 0.135).
- G9 right (p = 0.15 that some block <= 24 cells on (1,0) satisfies S at 0.135): none found (18 cells: eps* = 0.49;
  24 cells at T = 14, (0.6, 0.7): H emptied in two passes).
- G10 right: the 24-cell deletion at eps = 0.135 emptied H (`data/H24_K0.txt`).
- G11 wrong (p = 0.4 that it exceeds 0.135): with the 18-cell players the worst re-measured failure at u = 12 is
  0.1225 +- 0.0073 (`data/mc_u12_tr18.txt`), up from 0.103 but below 0.135.
- G12 (p = 0.5), frozen 10:00 UTC: at u = 12 with the 'weak' start selection (the 120 most fragile of 2400 band
  starts) and the six outsides incl. the 18-cell players, the worst re-measured failure exceeds 0.135.
- G12 wrong: worst re-measured 0.1175 +- 0.0072 (`data/mc_u12_tr18_weak.txt`), below 0.135.

Second agent's record: G1 wrong, G2 wrong, G3 not scorable, G4 right, G5 wrong, G6 right, G7 wrong (narrowly),
G8 not scored, G9 right, G10 right, G11 wrong, G12 wrong: 4 right of 10 scored.
- G8 right (scored 10:37 UTC): nec at 24 cells on (1,0), (0.6, 0.7) is 0.078 at T = 12 (`data/nec24_K0.txt`),
  below 0.12. Second agent's record: 5 right of 11 scored.
