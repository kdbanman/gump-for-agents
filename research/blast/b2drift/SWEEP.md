# SWEEP.md: a tube's price as the Cramér–Lundberg exponent of its front

Agent `b2drift`, 2026-12-02. Labels: **[measured]**, **[conjectured]**; nothing here is proved. Commands are run from
this directory; outputs named `data_*.txt` are in it. The idea came out of the no-go theorems of `PROOF.md`: the
only certificate they leave is one that is flat in the living bulk and moves where the living and the empty phase
meet.

## 1. Definitions

- **Tube.** A wrapped face with one short loop: the surrogate's (H,K),(0,D) with D long, or gump's slab
  (2,2),(0,D) (shortest loop² 12). **Axial coordinate** s: the surrogate's b; on gump s = (j − i) mod D, which the loop
  vector (2,2) leaves unchanged. A unit of s holds u face cells (surrogate: u = 3H; gump's (2,2) tube: u = 6).
- **Band and front.** A band is a stretch of s on which the face is empty. For a band open on the side of larger s,
  the front is r_t = the largest s that carries a live face cell (in the runs the band's other end is held by a
  wall of dead face cells, so there is one front). Increment over a lag L: r_{t+L} − r_t; positive = the band closes.
  The front advances at speed v = E(r_{t+1} − r_t) > 0 and retreats in jumps ("die-backs").
- **The generating function.** The increments are stationary but NOT independent, so the function used is the
  scaled cumulant generating function of the displacement,

      Λ(κ) = lim_{t→∞} (1/t) ln E exp(−κ (r_t − r_0)),      κ ≥ 0,

  which for independent increments is ln E exp(−κ·increment). Λ(0) = 0, Λ′(0) = −v, Λ is convex, and Λ = +∞ beyond
  the exponential rate θ of the tail of the retreats (P(retreat ≥ g) ≈ e^{−θg}).
- **The exponent.** κ* = sup{κ > 0 : Λ(κ) ≤ 0}: the positive root of Λ when it has one below θ ("sweep-limited":
  the front is pushed back by many small retreats), and θ itself otherwise ("flash-limited": one die-back of the
  whole length is the cheapest way).

## 2. The claim [conjectured]

For a long tube with a stable living phase,

    ln τ = κ*·ℓ − ln ℓ + O(1)        (ℓ = length in units of s; price per cell κ*/u),

and the stationary frequency of an empty band of width w in a longer living tube decays like e^{−κ* w} with the same
κ*. Reasons, none of them a proof:
1. *The band's width is a reflected walk.* While a band exists its width changes by −(increments of its two
   fronts); it is born small (a hole across the girth, at a rate ν per unit of length) and is absorbed when it
   closes. For such a walk with negative drift the probability that an excursion reaches width w is e^{−κ* w} up to
   a constant (Cramér–Lundberg; for stationary mixing increments the exponent is the root of the SCGF, and two
   independent fronts have the root of one). The tube dies when an excursion reaches the whole length; a hole can
   start anywhere, hence the factor ℓ in the rate and −ln ℓ in ln τ.
2. *κ\* is at most every local price.* If a stretch of living tube next to a band can empty by any route at a cost c
   per unit, the front retreats by g with probability ≥ e^{−cg − O(1)}, so Λ(κ) = ∞ for κ > c.
3. *It is the certificate PROOF.md leaves.* exp(−κ·(length of the living phase)) is a supermartingale at a front
   exactly when Λ(κ) ≤ 0. A proof would need this for the worst state of a front, not the typical one (§6).
4. *The static price of a band is the same exponent* (Kingman's bound for a reflected walk: the stationary tail of
   the width has the exponent of the excursions). So a static measurement of bands and a dynamic measurement of the
   front estimate one number; they differ in what limits them (§5).

## 3. How κ* is measured

- **Cloning** (`sweep.py clone`, `skin.py clone`): M replicas of a front; every generation each gets the weight
  exp(−κ·increment), ln(mean weight) is recorded, and the replicas are resampled in proportion to the weights. The
  mean of the record over generations (after a transient) estimates Λ(κ) with no assumption of independence. Its
  failure: die-backs rarer than about 1/(M·T) are never seen, so Λ is biased DOWN and the root UP; in the
  flash-limited case it sees no root at all.
- **Roots of sample moments** (`sweep.py tube`, `skin.py tail`): plain running, the root of
  E exp(−κ·(increment over a lag L)) = 1. Lag 1 assumes independent increments; larger lags remove that and lose the
  tail.
- **Tail of the retreats** (`skin.py tail`): the fitted rate θ of P(retreat ≥ g).
- **Adjustment coefficient of the compound model** (`lundberg.py`, the classical Cramér–Lundberg computation): model
  the displacement per generation as a smooth part (measured speed and long-lag variance, Gaussian) plus independent
  die-backs of g ≥ G0 units with P(≥ g) = P0·q^(g−G0), P0 and q fitted on the counted retreats, and solve
  −κ v_s + κ² σ_s²/2 + P0[(1−q)e^{κG0}/(1 − q e^κ) − 1] = 0 on (0, θ = −ln q). It needs no rare event to be sampled, at
  the price of continuing the geometric law beyond the largest die-back seen (the script prints the share of the
  die-back term that comes from there). Cross-check where the answer is known, surrogate tube (1,1)
  (`data_tube_11.txt`, 1.56·10⁶ increments): κ* = 0.702, 0.694, 0.695 per unit for G0 = 3, 4, 5 (share continued: 0.18–0.31),
  against the cloned 0.699 ± 0.026 and the slope of ln τ 0.674–0.694.

## 4. The surrogate [measured]

`sh run_sweep.sh` (first replication of each tube), `sh run_rep.sh` (second and third of (1,1) and (2,0));
`data_clone.txt`, `data_clone_rep.txt`, `data_life_10.txt`, `data_tube_11.txt`; lifetimes from `rigour/data/mc.csv`.
The replications scatter more than their own block errors say (one of three shows no root inside its grid on each
tube): the cloned roots are good to about 5%, and biased upward.

| tube | cells a unit | lag-1 root | cloned κ* per unit (per cell) | slope of ln τ per unit, largest sizes | verdict |
|---|---|---|---|---|---|
| (1,1),(0,D) | 3 | 0.63–0.64 | 0.699 ± 0.026, none below 0.74, 0.711 ± 0.037 (three runs); pooled Λ: −0.010 ± 0.011 at 0.70, +0.013 ± 0.019 at 0.74: **0.72 ± 0.03 (0.24)**; compound model 0.69–0.70 | 0.694, 0.680, 0.674 at D = 12→13, 13→14, 14→16 (falling) | agrees within the error |
| (2,0),(0,D) | 6 | 1.56 | 1.552 ± 0.042, 1.576 ± 0.103, none below 1.75 (three runs); pooled Λ: −0.001 ± 0.025 at 1.60, 0.000 ± 0.025 at 1.75: **1.6 ± 0.1 (0.27)** | 1.60, 1.67, 1.58, 1.51 ± 0.03 at D = 3→4 … 6→7; 1.21 ± 0.13 at 7→8 | agrees within the error |
| (3,0),(0,D) | 9 | 3.0 | no root: Λ(2.9) = −0.25 ± 0.05 (one run) | 2.22 ± 0.02, 2.34 ± 0.07 at D = 3→4, 4→5 | flash-limited: the price is below every root the cloning sees |
| (1,0),(0,D) | 3 | 0.10–0.13 | 0.059 ± 0.004 (one run) | 0.194 … 0.074 ± 0.004, 0.062 ± 0.003 at D = 8→12 … 40→56, still falling | void: no full living phase (density 0.36 → 0.27 with length) |

- The Gaussian value 2v/D (1.78 on (1,1): v = 0.354, D = 0.396) is three times too large: the front retreats in
  jumps, P(retreat of g units in one generation) ≈ 0.0032·0.45^(g−3), rate θ = 0.80–0.82 per unit.
- The increments are correlated: ln E exp(−0.4·increment over L)/L = −0.076, −0.085, −0.091, −0.094 at L = 1, 2, 5, 10;
  the cloned Λ(0.45) = −0.095 agrees with the long lags (`data_tube_11.txt`).
- The slopes of ln τ are for tubes 4 to 16 units long and still falling; with the −ln ℓ of §2 the forecast for the
  slope at D = 15 on (1,1) is κ* − 1/15 = 0.63, the measured 0.674 lies between that and κ* = 0.70.


## 5. Gump [measured]

**Vessel and chain.** Gump's loop² 12 tube as the slab (2,2),(0,D) (6 face cells a unit of s; a unit of s is half a
lattice unit of length), on the skin chain with five real layers over fresh coins (the chain of
`research/blast/ffsw/README.md`; coins 1660/4096 and 1778/4096, gump's densities of layers 5 and 6 on (1,12),(0,28)).
Stepper: `skin.py` (numpy, geometry `slabgeom.py` copied from `blast/density`). `python3 skin.py validate 1000`
(`data_skin_validate.txt`, VALIDATION PASSED): gump on the slabs (2,2),(0,10) and (1,4),(0,21) equal to
`reference/oracle.py` on the covering cubic torus, every cell, 1000 generations × 3 lanes, negative controls fail at
generations 1 and 3; the skin chain L = 5 on (2,2),(0,10) checked in the oracle at every one of 1000 generations with
its coins, negative control fails at generation 1. (Validated on the short tube of the same family, not on D = 120–160.)

**Run.** `sh run_skin.sh` (two processes, 10 min): the face is emptied on a band of 60 units (cloning, D = 120) or
from s = 45 on (plain running, D = 160) and held dead on s < 3; the layers beneath are left alive.
`data_skin_clone.txt`, `data_skin_tail.txt`.

**Result 1: the cloned Λ has no root anywhere near the price** [measured, three replications of 1000 replicas,
40 recorded generations each; error = scatter of the three]:

| κ per unit of s | 0.90 | 1.10 | 1.21 | 1.28 | 1.40 | 1.60 |
|---|---|---|---|---|---|---|
| κ per cell | 0.150 | 0.183 | 0.2017 | 0.2133 | 0.233 | 0.267 |
| Λ(κ) | −0.353 ± 0.021 | −0.414 ± 0.005 | −0.395 ± 0.016 | −0.367 ± 0.025 | −0.476 ± 0.008 | −0.416 ± 0.025 |

At the tube's price (1.21 per unit = 0.2018 per cell) and at the static band price (1.278 = 0.2130 per cell) the
front's visible exponent is −0.4, as far from zero as it gets. The front advances at 0.518 ± 0.002 units of s
(3.1 cells) a generation with a long-lag variance of 0.21 per generation (0.58 at lag 1: the leading edge flickers);
small retreats cannot push it back at any price below 0.27 per cell. **Gump's tube is flash-limited:** κ* is the
rate θ of the die-back tail, not a root.

**Result 2: the die-back tail of one front** [measured, plain running, 3 × 178,500 front-generations]:
P(retreat ≥ g units in one generation) = 0.0556, 0.0092, 0.00147, 0.00042, 0.00010, about 0.00003 for g = 1 … 6
(pooled counts 785, 225, 56, 14 for g = 3 … 6). Successive ratios from g = 3 on give rates 1.25 ± 0.06, 1.39 ± 0.12,
1.39 ± 0.23 per unit, weighted mean **θ = 1.28 ± 0.05 per unit of s = 0.214 ± 0.008 per cell** (retreats of 18–36
cells; whether the rate still moves for larger retreats is not known: ffsw's static marginal price is still 0.229 at
36 cells and reaches its plateau at 66).

**Comparison.** Lifetime slope of the loop² 12 tubes 0.2016–0.2020 per cell (84–108 cells); static price of an
empty band inside a living 240-cell tube 0.2130 ± 0.0003 (ffsw). The dynamic rate 0.214 ± 0.008 is on the static
price and 1.5 errors above the lifetime slope: it does not separate them. The forecast frozen before the run
(PREDICTIONS.md, G1–G4) expected the cloned root at the static price; there is no cloned root, and the number that
exists is the tail rate.

**Why the cloned root fails on gump, and what that means for the theory** [the first two measured, the third from
ffsw's README]:
1. *Flash die-backs.* The price sits where the smooth part of Λ is −0.4: the cheap way to push the front back is a
   rare die-back of a whole stretch, exactly as on the surrogate's tube (3,0). The Cramér–Lundberg statement
   survives (κ* = θ), but then it only renames the unknown: θ is the price of the bust of a stretch of face next
   to a band, the quantity one wanted to derive.
2. *Correlated increments* are real (variance 0.58 at lag 1 against 0.21 per generation at lag 20; the lag-1 sample
   root 1.19–1.26 per unit, i.e. 0.198–0.210 per cell, lands on the price only because it ignores them: the root
   of the lag-6 moment is 1.4–2.0, of lag 10 above 2.2). The lag-1 "agreement" is not evidence.
3. *The noise is five layers down.* A clone is identical to its parent on the face for two generations and the
   bust is decided by the state several generations before the coins can change it (ffsw, Result 1): cloning on
   the front's position cannot find the die-backs, whatever the number of replicas I can afford.
Not tested: whether the band is the cheapest nucleus; a second girth (the PI's item 2 was conditional on a match).

**Static price against dynamic exponent.** They are not two candidates: for a band in a long living tube the
stationary tail of the band's width and the front's exponent are the same number (reason 4 of §2), and the dynamic
tail measured here (0.214 ± 0.008) agrees with the static 0.2130. What differs from both is the lifetime slope,
0.2018, and the conjecture has one thing to say about that: a hole can start anywhere, so ln τ = κ*·A − ln A + C
(A in cells, κ* per cell) and the slope at A cells is κ* − 1/A.
- The size of the gap is right: 0.2130 − 1/96 = 0.2026 against 0.2016–0.2020 at 84–108 cells; ffsw's "the gap between
  the band and the death grows by about 0.011 per cell" is 1/A at A = 84–96.
- The trend is wrong: the measured slopes fall with length (0.2041 ± 0.0016, 0.2019 ± 0.0006, 0.2013 ± 0.0011,
  0.2001 ± 0.0019 at 78→84, 84→96, 96→108, 108→126; anchors of ffsw's `tubefit.py`), κ* − 1/A rises (0.2007, 0.2019,
  0.2032, 0.2045 with κ* = 0.2130): χ² = 12.6 on four slopes with nothing fitted, against 0.8 on 4 for ffsw's
  τ ∝ A·e^{0.191A}, which has the opposite sign of ln A.
So on gump the conjecture is **not confirmed**: it reproduces one number (the gap at 84–96 cells) and misses the
trend at 2–2.5 errors per point. What it predicts, if it holds beyond 132 cells: the slope turns and rises towards
the band price, e.g. ln τ(240 cells) = 26.9057 + 0.2130·108 − ln(240/132) = 49.31, against 48.77 for a pure
exponential and 48.17 for ffsw's law. For the fall of the price with length at 54–108 cells it offers only a
crossover from the death of a short ring in one bust to band growth, with no number. For a wide face: no front
spans the face; the same argument with a hole of growing radius gives ln τ = κ*_wide·A − ln A + C with κ*_wide the
exponent per cell of a long front, the nucleus being a hole of critical size anywhere on the face; κ* per cell rose
with the girth on the surrogate (0.233, 0.259, then flash-limited), which is the direction of gump's tubes
(0.2044, 0.2060, 0.2072 at loop² 12, 13, 16) and wide faces (0.2087), but no wide front was measured.

## 6. What a proof would need

- A definition of the living phase under which every "living" stretch is viable, whatever lies beside it (the same
  obstacle as the statement S of PROOF.md §6–7: a full stretch looks alive and is dead a generation later, and with
  the leading edge as r the worst state has an infinite exponential moment).
- With that: the finite inequality sup over front states of E exp(−κ(r_T − r_0)) ≤ 1 − δ for one T and one κ > 0. It
  gives ln τ ≥ κ·ℓ − C by optional stopping, with no percolation threshold: this is the Lyapunov route named in
  README, "State and next steps".
- For the upper bound ln τ ≤ (κ* + ε)ℓ: a large-deviation lower bound for the front (Gärtner–Ellis needs Λ
  differentiable at the root; in the flash-limited case the tail of the retreats itself).
