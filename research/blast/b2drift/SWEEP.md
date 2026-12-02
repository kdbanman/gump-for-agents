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

## 4. The surrogate [measured]

`sh run_sweep.sh`; `data_clone.txt`, `data_life_10.txt`, `data_tube_11.txt`; lifetimes from `rigour/data/mc.csv`.

| tube | cells a unit | lag-1 root | cloned κ* per unit (per cell) | slope of ln τ per unit, largest sizes | verdict |
|---|---|---|---|---|---|
| (1,1),(0,D) | 3 | 0.63–0.64 | SURR11 | 0.694, 0.680, 0.674 at D = 12→13, 13→14, 14→16 (falling) | agrees within the error |
| (2,0),(0,D) | 6 | 1.56 | SURR20 | 1.60, 1.67, 1.58, 1.51 ± 0.03 at D = 3→4 … 6→7; 1.21 ± 0.13 at 7→8 | agrees within the error |
| (3,0),(0,D) | 9 | 3.0 | no root: Λ(2.9) = −0.25 ± 0.05 (one run) | 2.22 ± 0.02, 2.34 ± 0.07 at D = 3→4, 4→5 | flash-limited: the price is below every root the cloning sees |
| (1,0),(0,D) | 3 | 0.10–0.13 | 0.059 ± 0.004 (one run) | 0.194 … 0.074 ± 0.004, 0.062 ± 0.003 at D = 8→12 … 40→56, still falling | void: no full living phase (density 0.36 → 0.27 with length) |

- The Gaussian value 2v/D (1.78 on (1,1): v = 0.354, D = 0.396) is three times too large: the front retreats in
  jumps, P(retreat of g units in one generation) ≈ 0.0032·0.45^(g−3), rate θ = 0.80–0.82 per unit.
- The increments are correlated: ln E exp(−0.4·increment over L)/L = −0.076, −0.085, −0.091, −0.094 at L = 1, 2, 5, 10;
  the cloned Λ(0.45) = −0.095 agrees with the long lags (`data_tube_11.txt`).
- The slopes of ln τ are for tubes 4 to 16 units long and still falling; with the −ln ℓ of §2 the forecast for the
  slope at D = 15 on (1,1) is κ* − 1/15 = 0.63, the measured 0.674 lies between that and κ* = 0.70.


## 5. Gump [measured]

GUMP_SECTION

## 6. What a proof would need

- A definition of the living phase under which every "living" stretch is viable, whatever lies beside it (the same
  obstacle as the statement S of PROOF.md §6–7: a full stretch looks alive and is dead a generation later, and with
  the leading edge as r the worst state has an infinite exponential moment).
- With that: the finite inequality sup over front states of E exp(−κ(r_T − r_0)) ≤ 1 − δ for one T and one κ > 0. It
  gives ln τ ≥ κ·ℓ − C by optional stopping, with no percolation threshold: this is the Lyapunov route named in
  README, "State and next steps".
- For the upper bound ln τ ≤ (κ* + ε)ℓ: a large-deviation lower bound for the front (Gärtner–Ellis needs Λ
  differentiable at the root; in the flash-limited case the tail of the retreats itself).
