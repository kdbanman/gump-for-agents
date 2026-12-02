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
- **The exponent.** κ* = sup{κ > 0 : Λ(κ) ≤ 0}: the positive root of Λ. When the die-backs have an exponential tail
  of rate θ the root exists and lies below θ (the Cramér case; κ* is the *adjustment coefficient*): θ is the price
  of one die-back, κ* the price at which die-backs accumulate faster than the front recovers. A front is
  "sweep-limited" when κ* is far below θ (many small retreats) and "flash-limited" when it sits just under θ.
- **Which generating function, exactly (added by the successor).** The front is a Markov additive process: the state
  seen from the front, E_t (every real layer, translated so that the front sits at 0), is a Markov chain, and
  r_{t+1} − r_t is a function of E_t and the coins of step t. Then Λ(κ) = ln λ(κ), λ(κ) the Perron eigenvalue of the
  tilted kernel P_κ(e, de′) = E_e[exp(−κ(r_1 − r_0)); E_1 ∈ de′], which equals the SCGF above whenever that eigenvalue
  is isolated; its eigenfunction h_κ makes h_κ(E_t)·exp(−κ(r_t − r_0) − tΛ(κ)) an exact martingale, and at κ* it gives
  the Lundberg sandwich ψ(x | e) ≤ [h(e)/inf h]·e^{−κ* x} (and a lower bound with sup h and the overshoot) for the
  ruin probability ψ(x | e) = P_e(r reaches r_0 − x before r_0 + a). The lag-1 root uses E e^{−κΔ} = 1 and is wrong
  for correlated increments; the compound model of `lundberg.py` replaces E_t by four numbers (smooth drift and
  variance, die-back rate and geometric tail). The ruin curve ψ(x) of §7 needs neither: −ln ψ(x)/x → κ*.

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
4. *The static price of a band.* The stationary tail of the band's width has the exponent κ* too (Kingman's bound
   for a reflected walk), but only at widths that single die-backs do not reach; at smaller widths a band is one
   die-back and its marginal price is θ (§5, "three numbers, two exponents").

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
small retreats cannot push it back at any price below 0.27 per cell: the root, if there is one, is made by die-backs
the cloning does not sample (Result 3).

Why the cloning sees no root on gump [the first two measured, the third from ffsw's README]:
(i) *die-backs*: the front is pushed back by rare die-backs of a whole stretch (Result 2), which 6·10⁴
front-generations per tilt do not sample, as on the surrogate's tube (3,0); (ii) *correlated increments*: the
variance per generation is 0.58 at lag 1 and 0.21 at lag 20, so the lag-1 sample root (1.19–1.26 per unit, which
happens to fall on the price) is not evidence, and the roots of the lag-6 and lag-10 moments are 1.4–2.0 and above
2.2; (iii) *the noise is five layers down*: a clone equals its parent on the face for two generations and a bust is
decided several generations before the coins can change it (ffsw, Result 1), so resampling on the front's position
cannot find die-backs. Not tested: whether a band is the cheapest nucleus.

**Result 2: the die-back tail of one front** [measured, plain running, 3 × 178,500 front-generations]:
P(retreat ≥ g units in one generation) = 0.0556, 0.0092, 0.00147, 0.00042, 0.00010, about 0.00003 for g = 1 … 6
(pooled counts 785, 225, 56, 14 for g = 3 … 6). Successive ratios from g = 3 on give rates 1.25 ± 0.06, 1.39 ± 0.12,
1.39 ± 0.23 per unit, weighted mean **θ = 1.28 ± 0.05 per unit of s = 0.214 ± 0.008 per cell** (retreats of 18–36
cells; whether the rate still moves for larger retreats is not known: ffsw's static marginal price is still 0.229 at
36 cells and reaches its plateau at 66).

**Result 3: the adjustment coefficient, with nothing fitted to a lifetime** [measured inputs, modelled tail;
`sh run_skin2.sh`, then `python3 lundberg.py 3 ../../scratch/blast/b2drift/tail12_*.txt`; raw counts in
`data_tail12.txt`]. Six further replications of 178,500 front-generations each (the threshold G0 = 3 units = 18 cells
and the forecast were committed before these runs were read: PREDICTIONS.md, H1–H4). Pooled: speed 0.5187, long-lag
variance 0.2117; retreats of ≥ 1 … 10 units: 59744, 9975, 1514, 411, 113, 34, 12, 6, 2, 1.

| threshold G0 | die-backs counted | tail rate θ per cell | κ* per cell (q ∓ its error) | six replications one at a time | share of the die-back term continued beyond 10 units |
|---|---|---|---|---|---|
| **3 units (pre-registered)** | 1514 | 0.2142 ± 0.0059 | **0.2008** (0.1961 … 0.2055) | 0.2014 ± 0.0037 (sd 0.0092) | 0.53 |
| 4 | 411 | 0.2062 ± 0.0108 | 0.1954 (0.187 … 0.204) | 0.1978 ± 0.0090 | 0.63 |
| 5 | 113 | 0.186 ± 0.018 | 0.180 (0.165 … 0.196) | 0.191 ± 0.027 | 0.80 |

The first three runs (Result 2) give 0.2020 (0.1955 … 0.2087) by the same script.
**κ\* = 0.201 ± 0.005 per cell against the lifetime slope 0.2016–0.2020 of the loop² 12 tubes.**
What this number is and is not: it uses only 140 generations of a free front (speed, variance, how often and how far
it dies back); no lifetime enters. But more than half of the die-back term at the root is the geometric law
continued beyond the largest die-back observed, and the thresholds 4 and 5 give lower values (by 0.6 and 1.3 of
their own errors): the tail may be fatter than geometric, in which case κ* is smaller. A referee should treat
0.201 as "the compound model with the tail read at 18–60 cells", with a systematic error that is not bounded.

**Second girth, loop² 16** (tube (4,0),(0,120), 12 cells a unit, same coins; `data_tail16.txt`; pre-registered G0 = 2
units = 24 cells; `python3 lundberg.py 2 ../../scratch/blast/b2drift/tail16_*.txt`, the files are `skin.py tail 4 0 120 5
1500 70 140 SEED 1660 1778`, seeds 31–36): pooled speed 0.2984 units of s (3.6 cells) a generation, long-lag variance
0.0705; retreats of ≥ 1 … 4 units: 43264, 1373, 85, 6. Tail rate θ = 2.778 ± 0.102 per unit = 0.2315 ± 0.0085 per
cell; **κ\* = 2.436 per unit = 0.2030 per cell** (0.1983 … 0.2079 for q ∓ its error); six replications one at a time
0.2027 ± 0.0053 (sd 0.013); share of the die-back term continued beyond 4 units: 0.36. Threshold 3 units (85
die-backs): 0.2051 (0.188 … 0.223). Against the loop² 16 tubes' price 0.2072 (54–84 cells): 0.004 below, inside the
error. Loop² 16 minus loop² 12: +0.0022 ± 0.0065 (same sign as the lifetimes, +0.0028 at 54–84 cells; not
significant). The tail here is read on 2–4 units (24–48 cells) only.

**Static price, tail rate, lifetime: three numbers, two exponents.** In the compound model there are two
exponents: θ, the price of ONE die-back, and κ* < θ, the price at which die-backs accumulated before the front
recovers empty a long stretch. Measured here: θ = 0.214 ± 0.006, κ* = 0.201 ± 0.005 per cell. ffsw's static price
of an empty band, 0.2130 ± 0.0003 at 63–78 cells, is θ: a band of that width in a living tube is one die-back. The
lifetime slope, 0.2018, is κ*. On this reading ffsw's refuted forecast ("the band's price tends to the lifetime's
slope") fails for a reason: the two are different exponents at these widths, and θ − κ* = 0.013 ± 0.008 per cell is
the measured "gap growing by about 0.011 per cell" between −ln ρ(band) and ln τ. The model then predicts
[conjectured] that the band's marginal price must fall from 0.213 towards 0.201 at widths where accumulated
die-backs beat single ones (beyond 84 cells; not reached by anyone).

**What is not explained.**
- *The prefactor.* If holes start anywhere along the tube, ln τ = κ*A − ln A + C and the slope at 96 cells would be
  0.201 − 0.010 = 0.191: the agreement above is with the raw slope, i.e. it needs no ln A; ffsw's fit prefers
  τ ∝ A·e^{0.191A}, the opposite sign. The measured slopes fall slowly with length (0.2041 ± 0.0016, 0.2019 ± 0.0006,
  0.2013 ± 0.0011, 0.2001 ± 0.0019 at 78→84 … 108→126); the model has no statement about that yet.
- *The fall of the price with tube length* (0.2044 at 54–84 cells, 0.2016–0.2020 at 84–108): in the model a short ring
  dies in one die-back (price θ = 0.214) and a long one by accumulation (κ* = 0.201), so the slope should fall from
  θ towards κ* as the length passes a few girths; that is the direction and the range measured, with no number for
  the crossover length.
- *Wide faces.* No front spans the face. The same model with a hole of growing radius needs the die-back law of a
  long front per unit of its length; not measured. The price would be the adjustment coefficient per cell of that
  front, with the nucleus a hole of critical size.

## 6. What a proof would need

- A definition of the living phase under which every "living" stretch is viable, whatever lies beside it (the same
  obstacle as the statement S of PROOF.md §6–7: a full stretch looks alive and is dead a generation later, and with
  the leading edge as r the worst state has an infinite exponential moment).
- With that: the finite inequality sup over front states of E exp(−κ(r_T − r_0)) ≤ 1 − δ for one T and one κ > 0. It
  gives ln τ ≥ κ·ℓ − C by optional stopping, with no percolation threshold: this is the Lyapunov route named in
  README, "State and next steps".
- For the upper bound ln τ ≤ (κ* + ε)ℓ: a large-deviation lower bound for the front (Gärtner–Ellis needs Λ
  differentiable at the root; in the flash-limited case the tail of the retreats itself).
- (Successor.) The obstruction in the language of §1: the tilted kernel's eigenfunction h_{κ*} must be bounded above
  and below on the states the front visits, i.e. no front state may be e^{many} times likelier to be ruined than
  another. On gump it is not: the splitting of §7.2 measures the spread directly (one crossing state in 5000 carries
  the whole ruin curve by level 4–8). A proof needs a set of front states, closed under the dynamics up to a cost
  ≥ κ per unit, on which h varies by a bounded factor; the "good stretch" of PROOF.md §6 is that set.

## 7. The successor's measurements (2026-12-02, from 06:38 UTC) [measured unless labelled]

### 7.1 The ruin curve: definition and estimators

ψ(x) = P(the front reaches r ≤ r_0 − x before r ≥ r_0 + a), a = 3 units, r_0 the front of a state drawn from the free
front (70 generations from a 0.35 soup, face emptied on s ≥ 45, 20–30 more generations); −ln ψ(x)/x → κ* for any
Markov additive front (§1), with no assumption on the increments and no model of the tail. Two estimators, both in
`ruin.py`: (i) fixed-effort splitting at the levels x = 1, 2, … (unbiased; `ruin.py dice …`, `ruin.py fast …`);
(ii) plain counting over all starts t0 of long free runs (`ruin.py plain …`: every generation t0 ≤ T − 60 of every
replica is a start; depth = the largest retreat before the front first stands a units ahead of r_{t0}; errors by a
jackknife over ten groups of replicas, `compound.py`). (ii) also gives the two-front curve ψ₂ of a band whose two
ends are two independent replicas (PSI2 lines). Stepper for gump: `FastSkin` (cell-major numpy), bit-exact against
`reference/oracle.py` with every step lifted with its coins (`python3 ruin.py fastvalidate 2 2 10 1000`,
`… 4 0 6 1000`; `data_ruin_validate.txt`).

### 7.2 Gump: splitting fails, for the reason ffsw found [measured]

`python3 ruin.py fast 2 2 84 5 5000 24 3 SEED 1660 1778` (seeds 1, 2; 130 s each): the stage probabilities are
0.08, 0.23, 0.25 at levels 1–3 and then swing between 0.0002 and 1.0 (seed 1: 0.0078 at level 8, 1.0 at 17–19,
0.0002 at 20); the stored states descend from 270, 68, 25 distinct level-0 states at levels 1–3 and from ONE from
level 4 (seed 2: from level 8) on. ln ψ̂(20) = −48.9 (seed 1), i.e. 0.41 per cell, twice any price: a heavy-tailed
estimate far below its mean. Reason: clones are identical on the face for two generations and the crossing states'
chances of going on differ by orders of magnitude (ffsw, Results 1, 5, 6). The pre-registered splitting read-out
(slope over x = 10 … 20) is therefore not available; forecasts R1–R4 and R6 are not scorable as posed.
On the surrogate (coins in every cell, clones diverge at once) the same splitting works (§7.4).

### 7.3 The surrogate: the ruin curve agrees with the cloned root and with the lifetimes [measured]

Splitting, M = 5000 trials a level, a = 3 (`run_ruin.sh B`, `run_ruin2.sh`; files `…/s2/ruin_d11_*.txt`,
`ruin_d20_*.txt`; `python3 ruinsum.py 3 8 20 …/ruin_d11_*.txt`, `python3 ruinsum.py 6 6 16 …/ruin_d20_*.txt`).
"Mean slope" = mean over replications of the least-squares slope of −ln ψ̂ (error sd/√n); "ln-mean" = slope of the
log of the replications' mean ψ̂ (unbiased average taken before the log; bootstrap error).

| tube | replications | slope of −ln ψ per unit (window) | ln-mean | cloned κ* (§4) | slope of ln τ, largest sizes |
|---|---|---|---|---|---|
| (1,1) | 12 | **0.670 ± 0.021** (x = 8…20); 0.674 ± 0.014 (4…25) | 0.634 ± 0.029 | 0.72 ± 0.03 | 0.694, 0.679, 0.674 (D = 12→16) |
| (2,0) | 8 | **1.564 ± 0.046** (x = 6…16) | 1.470 ± 0.080 | 1.6 ± 0.1 (1.552 ± 0.042 first run) | 1.60, 1.67, 1.58, 1.51 ± 0.03 (D = 3→7) |
| (3,0) | 3 | **3.94 ± 0.08** (x = 3…10) | 3.94 ± 0.07 | none below 2.9 | 2.22 ± 0.02, 2.34 ± 0.07 (D = 3→5) |

On the surrogate, where every cell draws its own coins and clones diverge at once, splitting works (distinct
ancestors at level 5: about 220 of 5000) and the three estimates of the front's exponent (ruin curve, cloning,
compound model) agree with the slope of ln τ within their errors, with nothing fitted, on the two thin tubes.
On the girth-3 tube the front costs far more than the tube's death (3.94 ± 0.08 against 2.2–2.3 per unit): that tube
dies by a flash of the whole ring, as the predecessor read from the cloning, and the front is irrelevant to it; there
the splitting's ancestors collapse to 2–3 by level 6, so the number is a rough one (`python3 ruinsum.py 9 3 10
…/ruin_d30_*.txt`). A stretch with living bulk on one side is refilled from that side; a ring is not: so "the front
can always retreat by the ring's route" (§2, reason 2) is false, and κ* need not be below the ring's price.

### 7.4 Gump: the front's ruin curve by plain counting [measured]

Loop² 12 tube (2,2),(0,160), skin chain L = 5, coins 1660/4096, 1778/4096; each run 20000 free fronts × 140
recorded generations, 1.62·10⁶ starts (`run_plain.sh A`, `run_plain2.sh`, `run_plain3.sh`; files
`…/s2/plain12_SEED.txt`; all numbers: `python3 compound.py 3 3 ../../scratch/blast/b2drift/s2/plain12_*.txt`, windows
with `X1=… X2=…`; run outputs without the group lines in `data_plain.txt`). Errors: jackknife over ten groups of replicas (a group holds
every tenth replica of every run). No censoring occurred (every start was decided within 60 generations).

14 runs, 22680000 starts (one front), 10530000 (bands).

| x (units) | cells | ln ψ, one front | events | local slope per cell (x−1…x+1) | ln ψ₂, band | events |
|---|---|---|---|---|---|---|
| 1 | 6 | -2.515 | 1834251 |  | -2.616 | 769501 |
| 2 | 12 | -4.142 | 360290 | 0.2669 ± 0.0002 | -4.083 | 177489 |
| 3 | 18 | -5.665 | 78619 | 0.2363 ± 0.0007 | -5.532 | 41680 |
| 4 | 24 | -6.836 | 24371 | 0.1954 ± 0.0013 | -6.803 | 11690 |
| 5 | 30 | -8.011 | 7523 | 0.1960 ± 0.0022 | -8.012 | 3490 |
| 6 | 36 | -9.188 | 2320 | 0.1967 ± 0.0028 | -9.182 | 1083 |
| 7 | 42 | -10.377 | 706 | 0.1952 ± 0.0071 | -10.344 | 339 |
| 8 | 48 | -11.508 | 228 | 0.1931 ± 0.0162 | -11.382 | 120 |
| 9 | 54 | -12.732 | 67 | 0.1959 ± 0.0465 | -12.532 | 38 |
| 10 | 60 | -13.801 | 23 | 0.1408 ± 0.1135 | -13.685 | 12 |

Readings:
- The local slope falls from 0.267 (6–18 cells) to 0.196 (18–30 cells) and then stays at 0.19–0.195 to 54 cells.
  Over 18–48 cells, **κ_R = 1.174 ± 0.008 per unit of s = 0.1956 ± 0.0014 per cell**; over 24–54 cells 0.1960 ± 0.0020.
  Cross-check of the error: the same window run by run (`for f in …/plain12_1*.txt; do python3 compound.py 3 3
  $f; done`) gives 14 values with mean 0.1956, sd 0.0059, error of the mean 0.0016. The fresh edge's curve has
  the same slope: 0.194 ± 0.010 per cell over 18–36 cells (`X1=3 X2=6 python3 compound.py 3 3 …`, FRESH lines).
- It is BELOW the lifetime slope of the loop² 12 tubes (0.2016–0.2020 at 84–108 cells) by 0.0062 per cell, and
  below the compound model's κ* (0.2008 ± 0.005 on the predecessor's 1.07·10⁶ front-generations; **0.2028 ±
  0.0006** on these runs' 3.9·10⁷, `python3 lundberg.py 3 ../../scratch/blast/b2drift/s2/plain12_1*.txt`, tail rate
  θ = 0.2169 ± 0.0010; its own ruin curve has slope 0.201–0.203 from 18 cells on): the compound model overestimates
  the front's resistance, because a die-back is a thinning spread over several generations, not independent jumps; the free front's ruin needs no tail continued, and its curve
  is steeper than the model's only at x ≤ 2 (the flicker of the leading edge, which the model's Gaussian part
  ignores).
- A band whose ends are two independent fronts (PSI2): 0.2049 ± 0.0020 per cell over 18–48 cells, local 0.209 → 0.190:
  the same exponent approached from above.
- Rare deep events: single die-backs reaching 10–13 units (60–78 cells) occurred (one in run 104 reached 13 units);
  they make the curve beyond x ≈ 9 a few clustered events, not a slope.
- **The fresh edge.** At the moment a band is cut into a 90-generation-old living tube, its edge is pushed back
  1 and 2 units half as often as the free front (ratios 0.49 ± 0.01, 0.58 ± 0.01), 3–5 units about 0.7 as often
  (FRESH lines). The free front is weaker than old bulk by a factor of about 2, not by an exponent.
- **The front's profile** (pooled PROFILE lines): the face density is 0.280 in the leading unit, 0.479, then
  **0.5615 and 0.5373 two and three units behind the front** against the bulk 0.5154 (layer 1: 0.516 under the
  leading unit, 0.431 at two units against 0.434): the regrowing front overshoots. But the die-backs are not
  busts of that over-full wake: before a one-generation retreat of ≥ 3 units (pooled WAKE lines, 7 runs), the mean face density of the four units behind the front, k generations earlier, is 0.156 (k = 1), 0.302 (k = 2), 0.412 (k = 3), 0.469 (k = 4), 0.496 (k = 5), 0.508 (k = 6), 0.517 (k = 7), 0.520 (k = 8), 0.521 (k = 9), 0.522 (k = 10), against 0.5241 over all generations. The front dies back by a thinning that
  starts about six generations earlier, with no boom before it; a whole ring dies by a boom and a bust (ffsw,
  Result 5). Two mechanisms, two prices (§7.6).

### 7.5 Verdict on the conjecture for gump [measured, with the reading labelled]

- Per unit of s (6 cells): κ_R = 1.174 ± 0.008 against the lifetime slope 1.210 (0.2016–0.2020 per cell). Per cell:
  0.1956 ± 0.0014 against 0.2018. The test of the brief ("within 0.01 per cell of 0.2018") passes numerically, but the
  difference, 0.0062 per cell, is 4.5 standard errors: the free front of gump is cheaper to sweep back than the
  measured tubes are to kill. At loop² 16 the same comparison agrees: front 0.2053 ± 0.0022, tubes 0.2072 (§7.7).
- On the surrogate the same comparison agrees with nothing fitted (§7.3). The assumption that fails on gump is
  that tubes of 84–108 cells die by sweeping: ffsw's committor study shows the 84-cell tube dies by a boom and bust
  of the whole face (median peak 62 of 84 cells, then empty within about 6 generations): a flash, not a sweep.
- [conjectured, argued not proved] **The front's exponent bounds the long-tube price from above**: a long tube can
  die by a band nucleated anywhere (a fixed cost) whose two fronts then retreat; that route has rate
  ≳ ℓ·e^{−κ*ℓ − C}, so lim (ln τ)/A ≤ κ*/u. If the front's curve keeps the slope it has at 18–54 cells (it is
  measured no deeper), κ*/u ≈ 0.195 and the loop² 12 tubes' slope must fall below 0.2016 at some length; if the
  curve steepened beyond 54 cells the bound would say less. Hypotheses used and not checked: the two fronts of a band in a ring behave
  as the free fronts measured here (independent; a living region behind each that is long compared with the
  retreats that matter; the endgame of a short living droplet costs O(1)).
- The card's chord 108→120 cells, 0.1957 ± 0.0016 per cell, equals κ_R; its CPU code's 0.2029 ± 0.0035 does not.
  That is not evidence for the sweep: the estimate of §7.6 gives the sweep about 6% of the death rate at 120 cells,
  too little to bend the line by itself. Lifetimes up to 132 cells do not measure the sweep price (§7.6).

### 7.6 What the front says about the fall of the price with tube length [fits; reading conjectured]

`python3 tubemodel.py KAPPA [AMIN [POW]]` fits the loop² 12 tubes of 60–132 cells (the audit loader's pooled values,
the card's 120-cell value, the 126- and 132-cell tubes) with
TWO: ln τ = −ln(e^{−a_F − θ_F A} + (A/6)^{POW}·e^{−a_S − κA}): a flash of the whole ring at θ_F per cell and a
nucleate-and-sweep route at a FIXED price κ (three fitted numbers).

| form | χ² (dof), ten tubes 60–132 | at 162 / 240 cells |
|---|---|---|
| a + cA | 118.6 (8) | 33.17 / 49.04 |
| a + cA + ln A (ffsw's) | 33.2 (8) | 32.82 / 48.04 |
| TWO, POW = 1, κ = 0.150 / 0.165 / 0.180 / 0.190 / 0.200 / 0.2018 | 12.1 / 7.6 / 6.1 / 7.0 / 10.8 / 12.3 (7) | (κ = 0.180) 32.62 / 46.74 |
| TWO, POW = 0, κ = 0.150 / 0.170 / 0.180 / 0.190 / 0.200 | 9.6 / 6.2 / 6.4 / 8.3 / 19.1 (7) | |
| TWO, POW = 1, without the 120-cell tube (A120=none), κ = 0.160 … 0.2018 | 5.9, 3.5, 2.1, 1.7, 2.8, 3.4 (6) at 0.16, 0.17, 0.18, 0.19, 0.20, 0.2018 | (κ = 0.1945) 32.85 / 47.94 |
| the same with the CPU code's 120-cell value (A120=cpu) | 7.2, 4.8, 3.2, 2.6, 3.4, 3.8 (7) | |
| a + cA, a + cA + ln A without the 120-cell tube / with the CPU value | 64.4, 32.1 (7) / 65.5, 34.8 (8) | |

Readings:
- The loop² 12 lifetimes bend (a straight line fails at χ² 64 on 7 even without the 120-cell tube); TWO fits the
  bend as a flash at θ_F ≈ 0.206–0.215 per cell giving way to a sweep, but any bending form would do. With the card's 120-cell value the sweep price is pinned near 0.18
  (Δχ² = 1: 0.168–0.191); without it, or with the CPU code's value, every κ from 0.17 to 0.20 fits: **lifetimes up to
  132 cells do not measure the sweep price**, and the front's κ_R (§7.4) is the only direct measurement.
- With κ fixed at κ_R ≈ 0.195 and the 120-cell tube left out, TWO says 24.558 at 120 cells (card 24.5086 ± 0.0169,
  CPU 24.594 ± 0.040: it does not decide), with a sweep share of 0.43 at 120 cells, 0.66 at 162, 0.90 at 240 —
  a share the fit invents to bend the curve; the estimate below puts it ten times lower at 120 cells.
- [conjectured] The theory's statement about the fall: the price per cell of a loop² 12 tube tends to κ_R ≈ 0.195
  (the front's exponent; the bound of §7.5), from the flash price measured at 54–132 cells (0.2044 → 0.2016), with
  the crossover somewhere between ~150 cells (TWO with the card's 120-cell value) and ~300 cells (the estimate
  below). Not checkable soon: ln τ at 162 cells is 32.6–33.0 under every form here.
- **An estimate from measured parts only** (`python3 crossover.py ../../scratch/blast/b2drift/s2/plain12_1*.txt`;
  [conjectured, uncertain by e^{±2} in the rate]): cut a band of 3 units anywhere (rate ρ(18 cells)/3 per position and
  generation, −ln ρ(18) ≈ 6.8 extrapolated from ffsw's band table), fresh edges (factor 0.5), then the measured
  two-front curve ψ₂ from 3 units to the whole ring (continued beyond 54 cells at its last slope, 0.188 per cell).
  The sweep's share of the death rate comes out 0.03 at 84 cells, 0.08 at 132, 0.25 at 198, about one half near
  260 cells and 0.93 at 420. On this estimate the measured tubes (≤ 132 cells) die by the flash, as ffsw saw at
  84 cells, the fall from 0.2044 to 0.2016 within 54–108 cells is a property of the flash itself, not the
  crossover, and the sweep takes over only beyond ~250 cells. The TWO fit's earlier crossover rests on the card's
  120-cell value alone.
- On the surrogate the crossover is early (κ* = 0.670 against a die-back tail rate θ ≈ 0.80–0.82 per unit; the
  slopes of ln τ reach κ* by D ≈ 14), on gump it is late (κ_R ≈ 0.195 against a flash at 0.206–0.214, a gap of 5%).

### 7.7 Other girths and a wide front [measured; readings labelled]

Same chain, coins and estimator; windows in cells as close as the units allow. Commands:
`X1=2 X2=5 python3 compound.py 2 3 ../../scratch/blast/b2drift/s2/plain16_20*.txt` (loop² 16, `run_plain2.sh`,
`run_plain3.sh`), `X1=1 X2=3 python3 compound.py 1 3 …/plain36_*.txt` (girth 6), `X1=6 X2=14 python3 compound.py 6 6 …/plain13_40[4-7].txt`
(loop² 13, `run_last2.sh`, `run_final.sh B`, `run_remeasure.sh 406` … `409`; run by run 0.2021, 0.1963, 0.1895, 0.1971, 0.1926, 0.1834: sd 0.0066, error of the mean 0.0027), `python3 lundberg.py 2 …/plain16_20*.txt`.
The fast stepper passed the oracle on (4,0),(0,6), (6,0),(0,4) and (1,3),(0,10) (`data_ruin_validate.txt`).

| tube | cells a unit | runs | front: slope of −ln ψ per cell (window) | local slopes per cell | band (two fronts) | fresh/free at 1, 2 units | compound κ* | lifetime price |
|---|---|---|---|---|---|---|---|---|
| (2,2) loop² 12 | 6 | 14 | **0.1956 ± 0.0014** (18–48 cells) | 0.267, 0.236, 0.196, 0.196, 0.195 (6–18 … 30–42) | 0.205 ± 0.003 | 0.49, 0.58 | 0.2028 ± 0.0006 | 0.2016–0.2020 (84–108), 0.2044 (54–84) |
| (4,0) loop² 16 | 12 | 6 | **0.2053 ± 0.0022** (24–60 cells) | 0.248 (12–36), 0.205 (24–48), 0.200 ± 0.008 (36–60) | 0.213 ± 0.002 | 0.14, 0.24 | 0.1988 ± 0.0015 | 0.2072 (54–84 cells) |
| (6,0) girth 6, loop² 36 | 18 | 2 | 0.1854 ± 0.0009 (18–54 cells); 0.167 ± 0.003 (36–72) | 0.177 (18–54), 0.179 (36–72; 9 events at 72) | 0.152 ± 0.001 | 0.010 (21 events), — | 0.198 (G0 = 1; flicker) | wide line 0.2087 (63–126 cells) |
| (1,3) loop² 13 | 3 | 6 | **0.1935 ± 0.0039** (18–42 cells; a = 6 units = 18 cells, wall 12 units); 0.1940 ± 0.0042 (18–48) | 0.240 (12–24), 0.193 (18–36), 0.196 ± 0.007 (24–42) | 0.202 ± 0.005 | 0.76, 0.69 at 1, 2 units (3, 6 cells) | — | 0.2060 (57–75 cells) |

Readings:
- The fronts' exponents: loop² 12 and 13 alike (0.1956 ± 0.0014, 0.1935 ± 0.0039), loop² 16 higher (0.2053 ± 0.0022);
  the tubes' prices are 0.2044, 0.2060, 0.2072 at 54–84 cells. The loop² 13 front is 0.012 below its tubes' price
  (3σ), like loop² 12's.
- The loop² 16 front's exponent equals the loop² 16 tubes' price (0.2053 ± 0.0022 against 0.2072, measured on
  tubes of 54–84 cells); the loop² 12 front's is 0.006 below its tubes' price; the front is cheaper for the tighter
  girth by 0.009 ± 0.003 per cell at 24–48 cells, the direction of the lifetimes (0.0028 at 54–84 cells, 0.0054
  against the long loop² 12 tubes). So the conjecture holds at loop² 16 within 0.002 (1σ) and fails at loop² 12 by 0.006
  (4σ), on tubes of the sizes measured.
- The wider the front, the more its free state differs from a fresh cut: a fresh edge is pushed back one unit half
  as often (loop² 12), a seventh as often (loop² 16), 1/100 as often (girth 6). The leading unit of the free front
  is ragged (face density 0.28, 0.25, 0.18 in it for the three girths, against 0.52 in bulk): on a wide front the
  shallow part of the ruin curve measures fingers of the leading edge dying, not the bulk retreating, and the girth-6
  numbers (18–72 cells, two runs) say nothing yet about the wide price 0.2087 [reading conjectured]. On the surrogate
  the same question could not be answered either: splitting on its girth-6 tube collapses to 2 ancestors at level 3
  and finds no success at level 4 (`…/ruin_d60_*.txt`); on its girth-3 tube the front costs 3.94 ± 0.08 per unit
  against 2.2–2.3 for the tube (§7.3).
- [conjectured] What the front says for a wide face: a band across the shortest loop is still available on a
  wrapped face, with a front as long as the girth; its price would be κ*(girth), which these data do not reach for
  girth 6. Where no single front spans the face (rimmed faces, or a hole inside a large face), the hole's boundary is
  a closed front; its cost per area tends to the straight front's κ* per cell as the hole grows, plus a boundary
  term, and the hole must also be nucleated in bulk, whose fresh edges are far more robust than free fronts. Nothing
  here measures that.

## 8. Not checked (successor)

- `FastSkin` is bit-exact against the oracle on (2,2),(0,10), (4,0),(0,6), (6,0),(0,4) and (1,3),(0,10), 1000
  generations × 3 lanes; not on the long tubes (D = 84–320) themselves. The wall (face held dead on s < WALL) must be
  wider than an in-layer neighbour's jump in s: 3 units sufficed for (2,2), (4,0), (6,0) (no run tripped the check
  "front reached the end"); (1,3) needed 12.
- Plain counting: one barrier a = 3 (a = 6 units = 18 cells on loop² 13) and one horizon (60 generations; no start was censored); starts are drawn 20–100
  generations after the band was cut (the FRESH lines are the only other start law tried); beyond x ≈ 9 units the
  counts are a few clustered deep events.
- Two fronts are two independent replicas: in a real band they share the hidden layers under the empty face, which
  was not modelled.
- The upper bound of §7.5 is an argument, not a proof: the endgame of a short living stretch, the independence of the
  two fronts and the nucleation of the band are assumed.
- `tubemodel.py`: TWO is one bending form among many; the 54-cell tube (second loop² 21) is left out; the pooled
  lifetimes' errors are taken as given; the 120-cell card/CPU discrepancy is not resolved.
- Splitting on gump was tried only with unit levels and M = 5000; larger first stages or coarser levels were not.
- Surrogate ruin curves: one tube length (D = 110), M = 5000, a = 3; the cloned roots are the predecessor's; on the
  girth-3 tube the splitting's ancestors collapse to 2–3, so its 3.94 rests on few histories.
- Girth 6 has two runs, loop² 13 six, loop² 16 six; loop² 13's main window (18–42 cells) is shorter than loop² 12's.
- The cloned Λ on gump (§5) and the compound model are not re-run by the successor beyond `lundberg.py` on the
  predecessor's files and the COUNTS1 lines of the new runs.
- Nothing here is proved, and nothing is in Lean.
