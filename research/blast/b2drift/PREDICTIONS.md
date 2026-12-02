# blast/b2drift: forecasts, frozen before the measurement (UTC times; scored below each when known)

## 2026-12-02 04:50 UTC (before any run of `peel.py`, `front.py`, `block.py`)

P1. Exact, 12-cell torus (2,0),(0,2) (ln τ = 3.9818): the best one-step invariant set, β₁ = max_G min_{x∈G} P(x,G)
    over all sets G of non-empty states, proves ln(1/(1−β₁)) < 2.4 (under 60% of ln τ). Probability 0.70.
P2. Same face, T-step sets (kernel P^T): ln(T/(1−β_T)) reaches 90% of ln τ only for T ≥ 4. Probability 0.55.
P3. 2D surrogate, straight front of the living phase into the empty layer: speed positive and between 0.10 and
    0.60 unit cells per generation. Probability 0.75.
P4. A droplet of L × L unit cells filled at density 1/2 in an empty layer invades (reaches 4× its area) with
    probability between 0.3 and 0.9 at L = 2 and above 0.97 at L = 4. Probability 0.60 (both).
P5. ln(failure probability) of the droplet is closer to linear in L² than in L over L = 2…6. Probability 0.60.
P6. Among outsides {empty, full, product measure p = 0.1…0.9, "dense at the next step"}, the empty outside is not
    the most hostile to a block; one that is dense one generation later is. Probability 0.55.

Scored 04:49 UTC (`python3 peel.py 1 1 3 6`, `python3 peel.py 2 0 2 6`, exact): P1 HIT (12 cells: best one-step set
certifies 1.5457 = 38.8% of ln τ; 9 cells 1.0810 = 40.1%). P2 HIT, weakly (76.1% at T = 6; 90% not reached by T = 6).
Scored 05:08 UTC (`front.py speed 80 12 6 100 200 1`; `sh run_drop.sh`, `python3 droptab.py`):
P3 HIT (0.24 unit cells per generation). P4 HIT (L = 2: invades with probability 0.869; L = 4: 0 deaths in 40000).
P5 leaning HIT, not decided: ln P(dead) = −2.03, −5.76 at L = 2, 3 and < −9.2 at L = 4 (0 of 40000; linear in L
predicts 3 events, linear in L² 0.7); the cross event gives −3.09, −6.75, −11.0 at L = 3, 4, 5, steps −3.7, −4.3.
P6 MISS: among the outsides tried the empty one (and the full one, which is empty a step later) is the most
hostile (0.0012 and 0.0009 at L = 4 against 0.0003–0.0007 for product measures and the XY pattern).
Record: 4 hits, 1 miss, 1 undecided.

## 2026-12-02 05:13 UTC (before any run of `sweep.py`; commit 4b43fb0)

Idea under test (README, "the sweep price"): the certificate that N1–N3 leave open is w = 1 − exp(−κ·area of the
living phase); exp(−κ·area) is a supermartingale at a straight boundary iff κ is below the root κ* of the boundary's
exponential martingale, E exp(−κ·Δ(position)) = 1 per unit length; Gaussian value κ* = 2v/D (v speed, D variance
of the position per generation). Forecast: the price per unit length of a tube's "starve" branch is that root.

P7. Tube (1,1),(0,D) of the surrogate: 2v/D of its front, per unit cell of length, lies in [0.44, 0.73], i.e. within
    25% of rigour's and the referee's measured starve price 0.585 per unit of length. Probability 0.40.
P8. The root of the measured exponential moment (not the Gaussian value) lies within 15% of 0.585. Probability 0.30.
P9. Wide front (16 unit cells long, untwisted torus): 2v/(3D) per cell lies in [0.15, 0.35]. Probability 0.50.
    It lies below the wide-torus slope 0.2524 per cell measured at 27–48 cells. Probability 0.50.

Scored 05:25 UTC (`python3 sweep.py tube 1 1 420 300 3000 2`; `python3 sweep.py front 230 Nb 250 3000 Nb`):
P7 MISS: 2v/D = 1.78 per unit of length on the tube (1,1) (v = 0.354, D = 0.396): three times the measured price.
The front's increments are far from Gaussian: one-generation die-backs of g units have probability about
0.0032·0.45^(g−3) (g = 3…12).
P8 HIT, weakly: the root of E exp(−κ·increment) = 1 is 0.624 (lag 1), 0.642 (lag 2), 0.664 (lag 5; thin sample), i.e.
7–14% above 0.585; the tube's own slope of ln τ is 0.694, 0.680, 0.674 at D = 12–16 and falling.
P9: pending (wide fronts): Gaussian 2v/(3D) = 0.62, 0.86, 0.92 per cell at 2, 3, 4 unit cells of front: outside [0.15, 0.35].

## 2026-12-02 05:26 UTC (before any run of `sweep.py clone`)

The lag-1 roots assume independent increments. The cloning estimate of Λ(κ) = lim (1/t) ln E exp(−κ(r_t − r_0)) does
not. Claim under test: the price per unit of length of a long tube is the root κ* of Λ (Cramér–Lundberg), and κ* is
at most every other price (a front can retreat by any local route). Rigour's slopes of ln τ per unit of length at
the largest sizes: (1,0): 0.17 and falling; (1,1): 0.674 and falling; (2,0): 1.51 ± 0.03 then 1.21 ± 0.13;
(3,0): 2.22 ± 0.02, 2.34 ± 0.07.
P10. Cloned κ* of the tube (1,1) lies in [0.58, 0.68]. Probability 0.60.
P11. Cloned κ* of (2,0) lies in [1.40, 1.65]. Probability 0.60.
P12. Cloned κ* of (3,0) lies in [2.0, 2.5], below its lag-1 root 3.0. Probability 0.50.
P13. Cloned κ* of the girth-one tube (1,0) lies in [0.10, 0.17]. Probability 0.60.

Scored 05:33 UTC (`sh run_sweep.sh`; wide fronts `python3 sweep.py front 230 Nb 250 600 Nb`):
P9 MISS on both counts: 2v/(3D) = 0.83 and 0.65 per cell at 8 and 16 unit cells of front (the Gaussian value is
not the root; it was the wrong quantity to forecast).
P10 MISS by 0.02: cloned κ* of (1,1) = 0.699 ± 0.026 (interval [0.58, 0.68]); the tube's own slope is 0.674–0.694.
P13 MISS: cloned κ* of (1,0) = 0.059 ± 0.004 (interval [0.10, 0.17]); the lag-1 root 0.127 is twice too large there.

Scored 05:45 UTC (`sh run_sweep.sh`; `data_clone.txt`, `data_life_10.txt`):
P11 HIT: cloned κ* of (2,0) = 1.552 ± 0.042 (interval [1.40, 1.65]; rigour's slopes 1.51–1.67).
P12 MISS: no root of the cloned Λ below 2.9 on (3,0) (Λ(2.9) = −0.25 ± 0.05), while the measured price is 2.2–2.3:
the estimator cannot see die-backs at the flash rate; the forecast assumed it could.
P13 (again): the girth-one tube's own slope is 0.062 ± 0.003 at D = 40→56 and still falling: void test, not a hit.
Record of the day: 6 hits (P1–P4, P8 weakly, P11), 6 misses (P6, P7, P9, P10 by 0.02, P12, P13), 1 undecided (P5).

## 2026-12-02 05:55 UTC (before any run of `skin.py`; the PI's test on gump)

Object: the front of an empty band of the face on gump's loop² 12 tube (2,2),(0,D), on the skin chain with five
real layers (coins 0.40527, 0.43408 beneath, gump's own densities of those layers on (1,12),(0,28)); cloned root κ*
of Λ(κ) = lim (1/t) ln E exp(−κ(r_t − r_0)), r in units of the axial coordinate s = j − i (6 face cells a unit).
What the theory says before the run: for a band in a long living tube the stationary tail of the band's width has
the same exponent as the front's root (Kingman/Cramér–Lundberg for a reflected walk; two fronts give the same root),
so κ* per cell should equal agent ffsw's static price of an empty band, 0.2130 ± 0.0003, not the lifetime slope
0.2018; the lifetime slope would then be κ* − (prefactor)/A at these lengths.
G1. Cloned κ* per cell (mean of three replications) is within 0.01 of 0.2018. Probability 0.25.
G2. It is within 0.01 of 0.2130. Probability 0.45.
G3. It is above 0.223 (the estimator is biased upward by unsampled die-backs). Probability 0.30.
G4. The three replications scatter by more than 0.01 per cell (standard deviation). Probability 0.50.

Scored 06:12 UTC (`sh run_skin.sh`; `data_skin_clone.txt`, `data_skin_tail.txt`): the cloned Λ has NO root on gump's
tube: Λ = −0.395 ± 0.016 at κ = 1.21 per unit (0.2017 per cell), −0.367 ± 0.025 at 1.28, −0.416 ± 0.025 at 1.60 (three
replications). G1 and G2 cannot be scored as written (no cloned root); G3 holds only in the sense that the cloning
sees no root below 0.267 per cell, for a reason the forecast named (unsampled die-backs); G4 void.
What exists instead: the tail of one-generation die-backs, rate 1.28 ± 0.05 per unit = 0.214 ± 0.008 per cell
(785 retreats of ≥ 3 units), on the static price 0.2130 as the theory said, 1.5 errors above the lifetime slope.

## 2026-12-02 06:14 UTC (before any run that prints a COUNTS1 line; before `lundberg.py` is run on anything)

New estimator (`lundberg.py`): the adjustment coefficient κ* of the compound model "smooth advance + independent
die-backs with a geometric tail", from plain-running statistics of the front. By hand on the first three runs it
gave about 1.20 per unit (0.199 per cell) on the loop² 12 tube; six new replications of 178,500 front-generations
each are to be run on (2,2),(0,160) and six on the loop² 16 tube (4,0),(0,80) (12 cells a unit; same coin
thresholds). Prices to compare: loop² 12: 0.2016–0.2020 per cell (84–108 cells), 0.2044 (54–84); loop² 16: 0.2072 (54–84).
H1. Loop² 12, six new runs pooled: κ* per cell within 0.01 of 0.2018. Probability 0.60.
H2. Loop² 16: κ* per cell within 0.01 of 0.2072. Probability 0.35.
H3. κ* per cell is larger on loop² 16 than on loop² 12. Probability 0.60.
H4. On loop² 12 the replications taken one at a time scatter by more than 0.008 per cell (sd). Probability 0.50.
Fixed at 06:15 UTC, before the new runs are read: the threshold of the geometric tail in `lundberg.py` is G0 = 3 units
(18 cells) on loop² 12, as in the hand computation, and G0 = 2 units (24 cells) on loop² 16; the next threshold
(4 and 3) is reported as the sensitivity. Test of the script on the pooled counts of the first three runs:
0.2020 per cell (0.1955–0.2087 for q ∓ its error) at G0 = 3, 0.2185 (0.207–0.230) at G0 = 4, 0.2436 at G0 = 2
(the one-unit and two-unit retreats are the flicker of the leading edge, not die-backs); 71% of the die-back term at
the root comes from retreats larger than any observed, so the number rests on the geometric continuation.

## 2026-12-02 06:43 UTC (successor of b2drift; before `ruin.py` exists or has been run on anything)

Scores of the block above that need no new run (`python3 lundberg.py 3 ../../scratch/blast/b2drift/tail12_*.txt`,
SWEEP.md §5 Result 3): H1 HIT (0.2008 per cell pooled, within 0.01 of 0.2018). H4 HIT (sd of the six one at a time
0.0092 > 0.008). H2, H3: scored when the six loop² 16 runs are complete.

New estimator, defined here before it is written: **the ruin curve of the front**, ψ(x) = P(the front of an empty
band retreats to r ≤ r_0 − x before it advances to r ≥ r_0 + a), r_0 its position in a state drawn from the free
front after a burn-in; same chain, tube, coins and front as `skin.py tail` (r = largest s carrying a live face
cell; wall s < 3). Measured by fixed-effort splitting at the levels x = 1, 2, …, K (exact, unbiased for ψ; no tilt,
no model of the tail). Its local slope −d ln ψ/dx tends to κ* (Cramér–Lundberg) whatever the correlations of the
increments. Pre-registered read-out: κ*_R = least-squares slope of −ln ψ̂(x) over x = 10 … 20 units of s on the
loop² 12 tube (2,2),(0,D) (60–120 cells), a = 3 units, per cell = /6; error from the scatter of ≥ 4 independent
replications. On the surrogate tube (1,1),(0,D): slope over x = 8 … 20 units.

R1. Loop² 12: κ*_R per cell within 0.01 of 0.2018 (lifetime slope). Probability 0.45.
R2. Loop² 12: κ*_R per cell above 0.2118. Probability 0.40. (Below 0.1918: 0.15.)
R3. Loop² 12: κ*_R per cell within 0.005 of ffsw's static band price 0.2130. Probability 0.35.
R4. Loop² 12: κ*_R per cell below the compound-model value 0.2008 (die-backs that come in bursts over several
    generations make long retreats likelier than independent one-generation jumps). Probability 0.40.
R5. Surrogate (1,1): κ*_R per unit of length within 0.05 of 0.70 (cloned 0.72 ± 0.03, compound 0.69–0.70).
    Probability 0.65.
R6. Loop² 12: the local slope of −ln ψ̂ over x = 2 … 6 units exceeds that over x = 10 … 20 by more than 0.01 per
    cell (the ruin curve bends down towards its asymptote). Probability 0.55.

Scored 06:46 UTC (`python3 lundberg.py 2 ../../scratch/blast/b2drift/tail16_*.txt`, six runs, pre-registered G0 = 2):
H2 HIT: κ* = 0.2030 per cell (0.1983 … 0.2079) on the loop² 16 tube, within 0.0042 of 0.2072. H3 HIT, not
significant: 0.2030 > 0.2008 (difference 0.0022 ± 0.0065). Record of the block H1–H4: four hits.

## 2026-12-02 06:51 UTC (before `ruin.py dice 2 0 …` has been run; two (1,1) replications seen: 0.571, 0.635 per unit)

R7. Surrogate tube (2,0): κ*_R per unit (slope of −ln ψ̂ over x = 6 … 16 units, 36–96 cells, mean of the
    replications) within 0.15 of 1.55 (cloned 1.552 ± 0.042; slopes of ln τ 1.51–1.60). Probability 0.55.

## 2026-12-02 07:03 UTC (before any run of `ruin.py plain 4 0 …`; one loop² 12 plain run seen: local slopes of −ln ψ
## 0.210, 0.213, 0.218, 0.206 per cell over x = 3…5 … 6…8 units, the one-generation tail rate θ = 0.216 per cell)

The splitting read-out of R1–R4 (slope over x = 10 … 20 units) is not obtainable: on gump the splitting collapses
to one ancestor by level 4–8 (README, SWEEP.md §7). R1–R4 and R6 will be reported as not scorable as posed; the
plain-counting ruin curve (x ≤ 9 units) is reported instead, with no re-scoring.
R8. Loop² 16 tube (4,0),(0,120): pooled plain-counting slope of −ln ψ over x = 2 … 5 units (24–60 cells) per cell
    lies in [0.211, 0.231] (= the loop² 16 lifetime price 0.2072 plus 1/A at A ≈ 72, ± 0.01). Probability 0.50.
R9. That slope exceeds the loop² 12 pooled slope over x = 3 … 8 units (18–48 cells). Probability 0.60.
R10. Loop² 12, ten runs pooled: the slope of −ln ψ over x = 3 … 8 units exceeds the compound model's κ* (pre-registered
    G0 = 3, same pooled runs) by more than 0.004 per cell. Probability 0.65.

## 2026-12-02 07:15 UTC (two loop² 12 plain runs seen, seeds 101–102; no FRESH line exists yet)

R11. Loop² 12, all plain runs pooled (at least ten): weighted slope of −ln ψ over x = 6 … 9 units (36–54 cells) is
     below 0.195 per cell. Probability 0.60.
R12. The fresh edge of a 90-generation-old living tube (FRESH lines) is harder to push back than the free front:
     ψ_fresh(2) < ψ(2) (pooled). Probability 0.75.
R13. Surrogate (1,1), all splitting replications pooled: the mean slope over x = 8 … 20 lies within 0.03 of the
     lifetime slope 0.674 (D = 14→16). Probability 0.60. (Not a forecast: 11 of the 12 replications had been
     pooled at 07:03, 0.665 ± 0.022; written down by mistake, kept for the record, not to be counted.)

## 2026-12-02 07:33 UTC (before any run of `ruin.py plain 6 0 …`; four loop² 12 plain runs seen: slope over x = 3…8
## units 0.1945 ± 0.0031 per cell after three of them)

R14. Girth-6 tube (6,0),(0,110) (loop² 36, 18 cells a unit; as wide as the 108-cell equilateral torus): slope of
     −ln ψ over x = 1 … 3 units (18–54 cells) per cell lies in [0.197, 0.221] (the wide-face price 0.2087 ± 0.012).
     Probability 0.45.
R15. That slope exceeds the loop² 12 slope over 18–48 cells. Probability 0.70.
Scored now: R12 HIT on the first run with FRESH lines (seed 104): ψ_fresh(2) = 176/20000 = 0.0088 against the free
front's ψ(2) = 0.0160 (`grep -E "^FRESH |^PSI " …/plain12_104.txt`); to be re-read pooled.
Scored 07:37 UTC (`python3 ruinsum.py 3 8 20 …/ruin_d11_*.txt`, `python3 ruinsum.py 6 6 16 …/ruin_d20_*.txt`):
R5 HIT: surrogate (1,1), 11 replications, slope over x = 8…20 = 0.665 ± 0.022 per unit (within 0.05 of 0.70).
R7 HIT: surrogate (2,0), 8 replications, slope over x = 6…16 = 1.564 ± 0.046 per unit (within 0.15 of 1.55).

## 2026-12-02 07:59 UTC (before any run on the loop² 13 tube; no loop² 16 or girth-6 plain run seen yet)

R16. Loop² 13 tube (1,3),(0,260): weighted slope of −ln ψ over 18–48 cells (x = 6 … 16 units of 3 cells, a = 6)
     exceeds the loop² 12 value over the same cells (0.195 ± 0.002). Probability 0.65.
R17. The order of the front's slopes over 18–48 cells (or 18–54) follows the order of the tubes' lifetime prices:
     loop² 12 < 13 < 16 < 36. Probability 0.30.

## 2026-12-02 08:19 UTC (before any surrogate run on tubes (3,0) or (6,0) with `ruin.py`)

R18. Surrogate tube (3,0) (9 cells a unit): splitting slope of −ln ψ over x = 3 … 10 units per unit lies within 0.25
     of the lifetime slopes 2.22–2.34 (rigour), i.e. in [1.97, 2.59]. Probability 0.55.
R19. Surrogate tube (6,0) (18 cells a unit): slope over x = 2 … 6 per cell within 0.015 of the surrogate's wide-face
     price 0.2524. Probability 0.40.
Scored 08:31 UTC (14 loop² 12 plain runs, `python3 compound.py 3 3 …/plain12_1*.txt`, `X1=6 X2=9 python3 compound.py …`,
`python3 lundberg.py 3 …/plain12_1*.txt`): R10 MISS (the measured slope over 18–48 cells, 0.1956 ± 0.0014, is BELOW
the compound κ* of the same runs, 0.2028 ± 0.0006, not above it). R11 MISS, narrowly (slope over 36–54 cells
0.1957 ± 0.0086, not below 0.195). R12 HIT pooled (ψ_fresh(2)/ψ(2) = 0.58 ± 0.01, eleven runs).
R1–R4, R6: not scorable as posed (the splitting read-out does not exist; SWEEP.md §7.2). For the record only, not a
score: the model-free slope 0.1956 ± 0.0014 lies within 0.01 of 0.2018 (R1's interval), not above 0.2118 (R2), not
within 0.005 of 0.2130 (R3), below 0.2008 (R4's direction).
Scored 09:23 UTC (`X1=2 X2=5 python3 compound.py 2 3 …/plain16_20*.txt`, four runs; `X1=1 X2=3 python3 compound.py 1 3
…/plain36_303.txt`, one run, the stepper validated on (6,0),(0,4) at 09:22): R8 MISS (loop² 16 front 0.2064 ± 0.0030
per cell over 24–60 cells, below the interval [0.211, 0.231]; it equals the loop² 16 lifetime price 0.2072 instead).
R9 HIT (0.2064 ± 0.0030 > 0.1956 ± 0.0014). R14 MISS (girth-6 front 0.1846 ± 0.0010 per cell over 18–54 cells, below
[0.197, 0.221]). R15 MISS (0.1846 < 0.1956). R17 MISS (the order is 36 < 12 < 16 at these depths).
Scored 09:38 UTC on two of three replications (`python3 ruinsum.py 9 3 10 …/ruin_d30_*.txt`): R18 MISS (surrogate
(3,0) front 3.98 ± 0.12 per unit, far above the interval [1.97, 2.59]: the front of a girth-3 tube is much dearer than
the tube's death, which is a flash).
R19 not scorable: splitting on the surrogate's girth-6 tube collapsed to 2 ancestors at level 3 and found no success at
level 4 in either replication (`…/s2/ruin_d60_*.txt`). R14, R15 re-read on two girth-6 runs: unchanged (0.1854 ± 0.0009).
Scored 09:57 UTC on one loop² 13 run (`X1=6 X2=14 python3 compound.py 6 6 …/plain13_404.txt`; stepper validated on
(1,3),(0,10)): R16 HIT, weakly (front 0.2021 ± 0.0055 per cell over 18–42 cells, above loop² 12's 0.1956 ± 0.0014 by
1.2σ). The fronts' order 12 < 13 < 16 follows the lifetimes; girth 6 breaks it at these depths (R17 MISS stands).
Re-read 10:10 UTC on two loop² 13 runs: 0.1992 ± 0.0052 per cell over 18–42 cells; R16 still a weak HIT (0.7σ).
Re-read 10:30 UTC on six loop² 16 runs: front 0.2053 ± 0.0022 per cell over 24–60 cells; R8 MISS and R9 HIT stand.
Re-read 10:38 UTC on four loop² 13 runs (`X1=6 X2=14 python3 compound.py 6 6 …/plain13_40[4-7].txt`): 0.1962 ±
0.0038 per cell over 18–42 cells (0.1973 ± 0.0039 over 18–48): R16 is a HIT only by 0.2–0.4σ, i.e. not resolved.
Record of the successor's block at 10:38 (R1–R19): hits R5, R7, R9, R12 (R16 unresolved); misses R8, R10, R11, R14,
R15, R17, R18; not scorable R1–R4, R6, R19; R13 void. The predecessor's H1–H4: four hits.
Re-read 10:45 UTC on six loop² 13 runs (`X1=6 X2=14 python3 compound.py 6 6 …/plain13_40[4-9].txt`): 0.1935 ±
0.0039 per cell over 18–42 cells, BELOW loop² 12's 0.1956: R16 MISS. Final record of R1–R19: hits R5, R7, R9, R12;
misses R8, R10, R11, R14, R15, R16, R17, R18; not scorable R1–R4, R6, R19; R13 void (4 of 12 scored).
Note 10:47 UTC: with its twelfth replication the surrogate (1,1) slope is 0.670 ± 0.021 per unit (x = 8…20); R5 stands.
