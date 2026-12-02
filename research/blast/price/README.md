# research/blast/price: where the hull face's constant comes from (agent `price` 05:48–06:37 UTC; successor 06:38–11:05 UTC, 2026-12-02)

Standing account. Labels **[proved]**, **[measured]**, **[conjectured]**. Forecasts (27 blocks, each committed before
its numbers) and their scores: `PREDICTIONS.md`, scores also below. Bulk output: `research/scratch/blast/price/`; what
the analysis needs is copied to `data/` (pair histograms `H2_*.txt`, `pk_*.txt`, `land_*.txt`, `pkr_*.txt`), so
`fw.py` and `fx.py` run from the repository alone. The successor's sections come first; the predecessor's account
follows ("The predecessor's account"), its numbers unchanged.

## Headline (successor)

The hull face's price per cell is the price of its one-generation population law, V = ramp + thin − finite steps,
plus the drift of that law with the face's size. At 84 cells (three seeds): V = 0.0914 + 0.1362 − 0.0167 = 0.2110 ±
0.0007, drift 0.0056, total 0.2166 = gump's slope. The chain built from a face's own law (rows ≤ 5 borrowed from 63
cells; at 108 cells rows 6–12 from 84) gives 18.08 at 84 cells and 23.26 at 108 against 18.141 and 23.339. A rule
with no lifetime in it (the next smaller face's thin rows, the target's own living rows; frozen before its values)
gives gump's slopes 0.2119/0.2147/0.2166 as 0.2150/0.2147/0.2156 (the last 0.2143 ± 0.0016 over single-seed choices
of its ingredients) and is low in level by one size step's drift (0.13–0.15). The drift on the hull is the rim leaving the thin face (all of
it from 45 to 63 cells; from 63 to 84 the rim mix predicts +0.023 in the thin root for +0.018 measured). Rimmed
against wrapped: the order comes out (frozen forecast); about 45% of the gap (0.0035 of 0.0079) is in the laws at
equal size, whose ladder prices are equal (a costlier thin face against a cheaper ramp) while the wrapped law loses
more to large steps (its crash: boom and bust); the rest is in opposite drifts. Over 84 → 108 the three vessels split
exactly into fixed law + drift as hull 0.2110 + 0.0056, wide wrapped 0.2075 + 0.0009, tube 0.2070 − 0.0054: the laws
at equal size set the hull apart, the drifts order all three. Why the laws and drifts differ is not explained beyond
the hull's rim.

## In brief (successor; final, 10:30 UTC)

1. **The formula [the identity proved, everything else measured].** A face's lifetime is that of its population chain:
   ln τ(A) = L_A(K_A) := −ln Σ_p π(p) K_A(0|p), K_A(p'|p) the face's one-generation law (pair histogram of its
   population), π the chain's quasi-stationary law; exact at the face's own size (`fw.py` header). The **price per cell
   of a law** K is V(K) := the slope in B of L_B(K↑B), K↑B the law carried to B cells (rows ≥ 6 Cramér-scaled at equal
   density, rows ≤ 5 at equal population; `fx.py vee`). So gump's slope between two sizes splits exactly into
   [L_A'(K_A↑A') − L_A(K_A)]/(A' − A) (the law held fixed: ≈ V) plus [L_A'(K_A') − L_A'(K_A↑A')]/(A' − A) (**the drift**:
   how much the law of the larger face is worth more). In Cramér–Lundberg form (1/A)Σ_p θ(p) = ramp (x = p/A ≥ 0.25)
   + thin (x < 0.25), θ(p) the root of E[e^(−θ(p'−p)) | p] = 1; V is the slope of that sum in A (the "ladder price")
   less a finite-step loss (a fall is one large step, not a ladder of small ones).
2. **Where the hull face's constant comes from, in numbers [measured; three seeds at 84 cells, two at 63 and 108].**
   The law of the 84-cell face (three long runs, 471 deaths, pooled ln τ 18.18 ± 0.05; `pool.py oR13 fR13 nR13`) is
   worth **V = 0.2110 ± 0.0007** per cell (fixed-law slope 84 → 108; seeds 0.2125, 0.2109, 0.2100; 0.2120 at
   108 → 135). In slope terms (`fx.py account o13:11`): **V = ladder 0.2276 − finite steps 0.0167**, the ladder price
   being ∫Θ(x)dx, the sum of the Cramér roots over the density, = **ramp 0.0914** (x ≥ 0.25: the living state's pull
   back, θ = 0.09 at x = 0.5 to 0.51 at 0.25; converged: 0.089, 0.0914, 0.0913, 0.091 at 63, 84, 108, 135 cells)
   **+ thin 0.1362** (x < 0.25: the ruin of a thin face that
   multiplies, g ≈ 1.20–1.22 next-generation cells per live cell with variance w ≈ 0.77–0.80, θ ≈ 0.57–0.61 per live
   cell lost); the finite-step loss is what a path saves by taking large steps (a fall) instead of a ladder of small
   ones. (At the face's own size the rows p ≤ 5 take a further constant ≈ 1.05 nats: Σθ/A = 0.0914 + 0.1244 = 0.2158
   at 84 cells.) **Gump's slope 84 → 108, 0.2166, = V 0.2110 + a drift of 0.0056; 63 → 84, 0.2147, = 0.2061 + 0.0086.**
   The laws of the 45-, 63-, 84-cell faces are worth 0.2046, 0.2100, 0.2120 (slopes 108 → 135; one, two, three
   seeds), **the 108-cell law
   0.2137** (own rows p ≥ 13 from 15,000,000 generations, `pool.py eR15 bR15 dR15`; rows 6–12 from 84 cells; forecast
   72 true): the increments 0.0054, 0.0020, 0.0017 shrink with size.
3. **Predictions, frozen before computing (rule P = the drift set to zero: the thin rows of the next smaller face).**
   P84 = **17.974** (gump 18.141 ± 0.005: −0.167); P108 = **23.091** (gump 23.3392 ± 0.0099: −0.248); **slope
   (P108 − P84)/24 = 0.2132 against gump's 0.2166: within 0.01 (forecast 40%: true; off by −0.0034)**. From the
   63-cell face alone: 22.879, slope 0.2044 (false). **With the living rows re-measured (another seed, ten times
   longer: the rule unchanged; P108c frozen in block 13)**: P84' = 17.997 (−0.144; `fx.py pred 11 b13 11`), P108c =
   **23.214 (−0.126; forecast 60 true)**, slope **0.2174 against 0.2166 (+0.0008)**. The short runs' living rows were
   0.01 low in θ at x = 0.2–0.25. So the rule's deficit is a steady −0.13 to −0.14 per size step (two steps from 63
   cells: 23.038, −0.30), and **the slope comes out to 0.001**; the level is low by one step's drift. With the two
   84-cell seeds pooled (`pool.py fR13 bR13 cR13`): P84' = 18.006 (−0.135), P108 = 23.189 (−0.150), **slope 0.2160
   against 0.2166 (−0.0006)**; the second seed alone: P84' = 18.016, P108 = 23.167, slope 0.2146; the first alone
   17.997, 23.214, 0.2174. The seed scatter of the slope is ± 0.0014. With a second 63-cell seed pooled into the base
   (`iR11`; block 21): P84'' = 18.015 (−0.126), **slope 0.2156 against 0.2166**; the 63-cell law's V = 0.2082 and
   0.2087 for the two seeds (forecasts 78, 79 true). With the third 84-cell seed pooled too (`o13`, block 24):
   P84''' = 18.012, P108 = 23.167, slope 0.2148 (−0.0018). **Over the 36 single-seed choices of the four ingredients
   (63-cell base × 84-cell rows × 84-cell base × 108-cell rows, p_c fixed at 11 and 16; `fx.py seedslopes`): slope
   0.2143 ± 0.0016 (range 0.2112–0.2174) against gump's 0.2166.** With the
   calibration P63 = 13.507 (from 45 cells, p_c = 11; seen before block 10) and P45 = 9.637 (from 30) the rule's
   slopes are 0.2150, 0.2147, 0.2156 against gump's 0.2119, 0.2147, 0.2166 (45→63, 63→84, 84→108; the last two with
   every ingredient from two seeds): within 0.003 everywhere, the first step (from the all-rim 30-cell face) the
   worst.
4. **The drift [measured]: mostly the thin rows still move.** At equal density θ(x) for x ≥ 0.2 moves by +0.004
   (63 → 84) and +0.002 (84 → 108) on average (`fx.py eqd f13 11 0.2 0.5`, `eqd b15 f13 0.2 0.5`). Thin rows rise by +0.03 per row (45 → 63) and **+0.014 (63 → 84, x = 0.07–0.12;
   forecast 51 true)**; the small rows too (q(5) = 0.118, 0.109, 0.095 ± 0.008 at 45, 63, 84). The thin part of Σθ/A:
   0.085, 0.112, 0.119, 0.1244 at 30, 45, 63, 84. The drift's value at a fixed target shrinks by a factor 0.45–0.47
   per size step of the law (L_108 of the laws of 45, 63, 84 cells: 22.482, 22.954, 23.167; L_135: 28.007, 28.614,
   28.902); continued geometrically (post hoc, "rule PG") it gives 23.26 at 108 cells (−0.08) and 29.10 + (the small
   rows' drift, 0–0.1) at 135 (forecast 61, frozen before the second seed: 29.20 ± 0.08). The price of an infinite
   hull face's law, from V = 0.2046, 0.2100, 0.2120, 0.2137 (laws of 45, 63, 84, 108; slopes 108 → 135), is about
   0.215–0.217 if the increments keep shrinking as they did, plus about 0.001 for V's own creep with the size it is
   read at (0.2110 → 0.2120 for the 84-cell law between 84→108 and 108→135) **[conjectured: four laws, the last
   partly borrowed]**;
   gump's own slopes (0.2119, 0.2147, 0.2166) extrapolate to 0.2206 geometrically. The two disagree because gump's
   slope also carries the drift term, whose fate is not measured. **The 108-cell law at its own size** (`fx.py pred
   b13 e15`, rows ≥ 13 its own): 23.262 against 23.339 (−0.077; forecast 71 true); its rows at x = 0.12–0.19 are
   +0.0095 above the 84-cell law's at equal density (the drift continues: +0.03, +0.013, +0.0095 per step). On the hull the thin face's growth rate follows the rim's share of its live
   cells (`pkr.c`): next-generation cells per live rim cell 1.007, 1.015, 1.022, per live inner cell 1.327, 1.326,
   1.346 at 30, 45, 63 cells (forecasts 43, 44 true), the rim's share of a thin face's live cells (p = 8) 0.613,
   0.527, 0.483 (forecast 45 true); the mixture gives g(8) = 1.218 at 84 cells, measured 1.2155 (forecast 41 true).
   **The hull's drift of the thin root from 45 to 63 cells is the rim leaving the thin face [measured]**
   (`pkr2.c`, `rimlaw.py`): the 45-cell law at fixed (p, r) (r = live rim cells), reweighted by the 63-cell
   distribution of r given p, gives 2(g − 1)/w = 0.566, 0.564, 0.552, 0.547, 0.537 for p = 6 … 10 against the
   63-cell 0.565, 0.557, 0.547, 0.542, 0.539, while the 45-cell values are 0.534, 0.528, 0.514, 0.506, 0.493. (The
   (p, r) rows themselves are not size-independent: the 63-cell means are higher by 0.04–0.39 cells, forecast 68
   false; g and w separately are not reproduced, their ratio is.) From 63 to 84 cells (`rimlaw.py 11 13p`, two 84-cell
   runs of 3,000,000 generations pooled; one run alone: `11 13`, thin rows ± 0.02): the rim share of a thin face falls
   to 0.451 at p = 8 (0.449 in the first run, forecast 74 true); the 63-cell (p, r) rows reweighted give g within
   0.006 (forecast 69 true), the root row by row within 0.009 (forecast 77 true; one run alone 0.018, forecast 73
   false), and a mean rise of the root of +0.023 against +0.018 measured (+0.016 in the two long `pk` runs; forecast
   77 true). **So the rim mix carries the hull's thin drift over both steps: all of it from 45 to 63 cells, and
   from 63 to 84 a little more than was measured (+0.023 against +0.018 ± 0.009).**
   But a wrapped face's thin rows drift as much (48 → 63: +0.03–0.046; 63 → 84: +0.016–0.024, forecast 55 true; at
   equal p, 63 → 84: +0.01 to +0.045 on the wrapped face, +0.01 to +0.035 on the hull), so the rim is not the only
   cause; on a wrapped face the finite periodic size (a thin face's clusters near their own images across the short
   loop) is the obvious candidate **[conjectured, not tested]**.
5. **Rimmed against wrapped [measured; the order and size come out, the cause does not].** Rule P on wrapped faces
   (frozen, block 11): Pw84 = 17.250 (gump 17.5387: −0.289), Pw108 = 22.102 ((6,0),(0,6); gump 22.5405: −0.439);
   **the formula's slopes are hull 0.2132 against wrapped 0.2021, difference 0.0111 against gump's 0.2166 − 0.2087 =
   0.0079 (forecast 54: positive, true; within 0.005, true; forecast 53: wrapped slope within 0.01, true, −0.0066)**.
   With the long runs' living rows and both seeds pooled at 84 cells (hull: P84' 18.006, P108 23.189; wrapped
   (`gR84` = `xR84` + `yR84`, 297 deaths): Pw84' = 17.303 (−0.236), Pw108 = 22.168 (−0.373)) the slopes are 0.2160
   and 0.2027, a difference of 0.013: the sign is robust, the size is not. Rule P is right to 0.001 on the hull and
   low by 0.006 on the wrapped faces, whose deficit grows from 84 to 108 cells (rule P takes the larger face's own
   ramp, which on wrapped faces is lower, but not its thin rows, which are higher; the hull's deficit stays at 0.14;
   the (1,4),(0,36) target gives 22.071, within 0.10 of the (6,0),(0,6) one). **Laws at equal size, seeds pooled:**
   V(hull 84) − V(wrapped 84) = 0.2110 − 0.2075 = **0.0035 ± 0.0011** (84 → 108, three seeds each: hull 0.2125, 0.2109,
   0.2100; wrapped 0.2074, 0.2091, 0.2070; the second seeds alone gave 0.0018, forecast 64 false; forecasts 82, 84
   true) and 0.2120 − 0.2107 = 0.0013 (108 → 135): about half of gump's 0.0079; the rest is the drift. **In the
   accounting of item 2 (`fx.py account f13:11 g84:w63`) the half that is in the laws is the wrapped face's big steps:**
   ladder prices 0.2283 (hull) against 0.2301 (wrapped), equal to 0.002, but the wrapped law loses 0.0222 to finite
   steps against the hull's 0.0167 — its crash (the predecessor's boom and bust) is one large step.
   The prices of the laws at equal area are close: V = 0.2061/0.2082/0.2096 (hull 63) against 0.2013/0.2059/0.2072
   (wrapped (1,4),(0,21)) over 63→84/84→108/108→135 (second seeds: hull 0.2087, wrapped 0.2053 at 84 → 108; pooled
   difference 0.0028, forecast 81 true twice); at 84 cells 0.2110/0.2120 against 0.2075/0.2107 ((1,4),(0,28),
   two seeds of 6,000,000 generations, ln τ 17.48 ± 0.08 and 17.60 ± 0.08; seed scatter of V ± 0.0009). The near equality is a cancellation of two large opposite differences
   (`fx.py chim 11 w63 0.25`): the hull's thin face is far costlier to ruin (thin part of Σθ/A 0.1193 against 0.0945:
   at equal g ≈ 1.21 its thin face is quieter, w = 0.75 against 0.95 at p = 8), its ramp far cheaper (0.0893 against
   0.1229: a wrapped face multiplies freely, g − 1 ≈ 0.21 from x = 0.08 up to 0.35, and then crashes; the hull's
   g − 1 falls from 0.23 to 0.13 over the same range); hull thin rows with the wrapped ramp are worth 0.221–0.227,
   the reverse 0.186–0.189. **And the two laws drift in opposite directions:** the hull's ramp has converged
   (Σ_{x≥0.25} θ/A = 0.0823, 0.0893, 0.0914, 0.0912, 0.0910 at 45 … 135) and its thin part rises (0.112, 0.119, 0.124);
   the wrapped ramp keeps falling (0.1373, 0.1229, 0.1146, 0.1095 at 48, 63, 84, 108; at equal density the 108-cell
   ramp is 0.01–0.026 below the 84-cell one for x ≥ 0.3; within the one family (1,4),(0,D): 0.1229, 0.1146, 0.1080
   at D = 21, 28, 36, so the fall is size, not shape: forecast 75 true twice) while its thin part rises (0.077, 0.0945, ≈ 0.102 at 48, 63,
   84). The wrapped line stays straight because its two drifts cancel; the hull's slope climbs because only one is
   left. That is why rule P (which drops the drift) is right on the hull's slope and low by 0.006 on the wrapped one.
   **Not explained: why a thin hull face is quieter, why a wrapped face's ramp is steeper and falls with size, and
   whether the two laws meet at infinite size** (the ramps extrapolate to 0.091 and ≈ 0.10; conjectured).
6. **The tangent estimate is the ladder price with a plateau and a tangent** (0.2245 against the ladder 0.2283 at 84
   cells with λ = 0.59; it misses the finite-step loss and the drift);
   **the sweep price is not in the roots of a tube's law** (at fixed size the tube's law is worth what the wide face's
   is, 0.2070 against 0.2075, three seeds each), it shows as the living state's pull weakening with the tube's
   length ("Relations").
7. **The fall's own exponent is a third to a half of the price and the same on hull and wrapped faces** (section
   "The brief's framing").

## The three laws at 84 cells (successor) [measured]

Cramér root θ per live cell lost, by density x = p/A (interpolated between rows; rows ≤ 5 from the 63-cell face of the
same kind; `fx.py roots`, `ramp`, `vee`). Hull: `f13` (two seeds, 6,000,000 generations, 313 deaths); wrapped (1,4),(0,28):
`g84` (two seeds, 12,000,000, 297 deaths); tube (1,12),(0,28): `k84` (two seeds, 12,000,000, 371 deaths).

| x | 0.06 | 0.08 | 0.10 | 0.125 | 0.15 | 0.20 | 0.25 | 0.30 | 0.35 | 0.40 | 0.45 | 0.50 | ramp | thin | Σθ/A | V (84→108) | gump's slope |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hull 84 | 0.590 | 0.607 | 0.589 | 0.583 | 0.567 | 0.539 | 0.506 | 0.466 | 0.411 | 0.333 | 0.228 | 0.088 | 0.0914 | 0.1244 | 0.2158 | 0.2116 (0.2110, three seeds) | 0.2166 |
| wrapped 84 | 0.458 | 0.494 | 0.513 | 0.489 | 0.498 | 0.484 | 0.491 | 0.509 | 0.503 | 0.451 | 0.348 | 0.181 | 0.1146 | 0.1028 | 0.2174 | 0.2079 (0.2075, three seeds) | 0.2087 |
| tube 84 | 0.459 | 0.493 | 0.506 | 0.516 | 0.513 | 0.518 | 0.516 | 0.502 | 0.462 | 0.399 | 0.308 | 0.167 | 0.1076 | 0.1062 | 0.2138 | 0.2074 (0.2070, three seeds) | 0.2016 |
| hull 63 | 0.554 | 0.590 | 0.584 | 0.578 | 0.566 | 0.534 | 0.499 | 0.463 | 0.411 | 0.332 | 0.223 | 0.078 | 0.0893 | 0.1193 | 0.2086 | 0.2082 | 0.2147 |
| wrapped 63 | 0.383 | 0.458 | 0.469 | 0.474 | 0.476 | 0.468 | 0.477 | 0.514 | 0.533 | 0.500 | 0.400 | 0.224 | 0.1229 | 0.0945 | 0.2174 | 0.2059 | 0.2087 |

The hull's root falls steadily from the thin face to the living state (a multiplying thin face that crowds
gradually); the wrapped and tube roots are flat at 0.47–0.52 up to x ≈ 0.35 and fall late (they multiply freely and
crash). Σθ/A ranks wrapped ≥ hull ≥ tube; V (after the finite-step loss of item 2's accounting, `fx.py account`:
0.0167 hull, 0.0222 wrapped — its crash is one big step —, 0.0223 tube) ranks hull > wrapped ≈ tube; the lifetimes'
slopes rank hull > wrapped > tube. Only the hull's
order is the same in all three: on the wrapped faces and the tube the law of one size does not carry to the next
(item 5; "Relations").

**The three slopes 84 → 108 split into the fixed law and the drift [measured; the split is an identity]**: slope =
[L_108(K_84) − L_84(K_84)]/24 (= V) + [(gump_108 − L_108(K_84)) − (gump_84 − L_84(K_84))]/24 (= drift), with the 84-cell
laws pooled over three seeds each (`fx.py vee o13:11 z84:w63 r84:w63`; anchors 18.141/23.3392, 17.5387/22.5405 ((6,0),(0,6)),
17.3175/22.1557):

| vessel | L_84(K_84) | L_108(K_84) | V | drift | slope (gump) |
|---|---|---|---|---|---|
| hull (three seeds, `o13`) | 18.081 | 23.144 | 0.2110 | +0.0056 | 0.2166 |
| wide wrapped (1,4),(0,28) (three seeds, `z84`) | 17.441 | 22.420 | 0.2075 | +0.0009 | 0.2084 |
| tube (1,12),(0,28) (three seeds, `r84`) | 17.200 | 22.168 | 0.2070 | −0.0054 | 0.2016 |

The laws at equal size separate the hull from both wrapped vessels (by 0.0035–0.0040); they do not separate the tube
from the wide face. The drifts separate all three: the hull's law gains with size (the rim leaving the thin face),
the wide face's barely moves (its thin rows rise, its ramp weakens), the tube's loses (its ramp weakens fastest).

## Relations: the tangent estimate and the sweep price (successor)

- **Tangent estimate [proved as algebra; numbers measured].** c = λρ − λ²s²/2 is exactly ∫₀^ρ min(λ, (ρ − x)/s²) dx:
  the Cramér sum (1/A)Σθ(p) with the ramp θ(x) replaced by the stationary Gaussian's log-slope (ρ − x)/s² (the price
  of one live cell lost, read off the living law) and the thin part by its plateau λ. For a Gaussian AR(1) law
  x' = ρ + a(x − ρ) + noise the true ramp root is θ = 2(m − x)/v = (ρ − x)/s² · 2/(1 + a); at 84 cells a = m'(x*) ≈ 0.49,
  so the tangent's ramp is low by a factor 1.34, while it carries the plateau over [0, ρ − λs²] where θ is in fact
  the plateau. So it estimates the ladder price ∫Θ (item 2), not V: with ρ = 0.5053, s² = 0.4232 (84 cells) and
  λ = 0.59 (the thin root as x → 0, rows 6–10) it gives 0.2245 against the ladder 0.2283; with λ = 0.56 (mean root
  over 0.10 ≤ x ≤ 0.25) 0.2166, which equals gump's slope only because the finite-step loss (0.0167) and the drift
  (0.005) and the plateau's slope nearly cancel. Its derivatives say what moves c: ∂c/∂λ = ρ − λs² = 0.268, ∂c/∂ρ = λ,
  ∂c/∂s² = −λ²/2. The hull's thin plateau rises by 0.014–0.03 per size step, which is +0.004–0.008 per cell of c: the
  size of the hull's drift term (item 4). Hull against wrapped at 63 cells, each with its own λ, ρ, s² (0.548, 0.4961,
  0.436 and 0.471, 0.5172, 0.388): 0.2064 against 0.2006: the hull's higher plateau outweighs its lower density (the
  predecessor's "wrong sign" used one λ for both).
- **Sweep price [the algebra proved; on gump's tube it is refuted as a fixed-law statement, measured].** If the
  population moved only by two fronts (a band in a tube), p' − p would not depend on p and the Cramér root would be
  the same at every p: θ = κ*/ρ per live cell lost, κ* the front's adjustment coefficient per cell, and (1/A)Σθ = κ*;
  b2drift's κ* = 0.201 ± 0.005 (SWEEP.md §5) would be θ ≈ 0.39 everywhere. **The long tube run says otherwise**
  ((1,12),(0,28), 84 cells, 6,000,000 generations, 176 deaths, ln τ 17.368 ± 0.075 against 17.3175; `fx.py roots u84`):
  the tube's θ is flat at 0.51–0.52 for 0.10 ≤ x ≤ 0.27 — above the wide wrapped face's 0.47–0.49 (forecast 57,
  "below by 0.04", false) — and falls above (0.455 at x = 0.36 against the wide face's 0.53); its range is not smaller
  than the wide face's (forecast 58 false). Carried at equal density, the tube's law is worth V = 0.2074/0.2099
  (84→108/108→135; two seeds pooled, `k84`; the seeds alone 0.2111 and 0.2055, forecasts 59 and 80 false; a third
  seed 0.2072, three pooled 0.2070/0.2093, forecast 83 true twice) against
  0.2079/0.2106 for the wide (1,4),(0,28) face of the same area (two seeds; three: 0.2075/0.2107): the same within
  the seeds' scatter. The
  fixed law does not separate the tube from the wide face; the lifetimes do (17.3175 against 17.5387; slope 0.2016
  against 0.2087). Two things are left of the sweep: at equal area the tube's ramp (x ≥ 0.3) is the cheaper
  one (Σ_{x≥0.25} θ/A 0.1076 against 0.1146 on the living rows), and rule P with the tube's own living rows and the
  wide 63-cell thin rows gives the tube's discount at 84 cells, Pt84 − Pw84 = −0.194 against gump's −0.221; and the
  tube's law loses worth with length (drift −0.0054 per cell against the wide face's +0.0005 and the hull's +0.0056;
  table in "The three laws at 84 cells"). So the sweep price, if right, is in how a tube's law changes with its length (bands can start
  anywhere: an entropy the population chain carried at equal density does not hold), not in the roots of one law.
  Rule P on the tube (block 15): Pt84 = 17.056 (−0.262), Pt108 = 21.622 ((1,16),(0,36), 1,500,000 generations of
  living rows; gump 22.1557: −0.534), slope 0.1903 against 0.2016 (forecasts 66, 67 false; below the wide faces'
  0.2022, true); with the three-seed 84-cell tube law and two seeds of 108-cell rows, 21.475 (−0.68; block 27): rule P
  fails on the tube, and more so with better ingredients, because the tube's law loses worth with length. The tube's ramp falls with length: Σ_{x≥0.25} θ/A = 0.1076 (84) and 0.0995 (108), θ lower by 0.02–0.03
  at x = 0.27–0.5 (`fx.py eqd t108 u84 0.18 0.56`; `fx.py ramp u84 t108 x84 g84 w108 f13 b15`); the wide wrapped ramp falls more slowly (0.1146,
  0.1095), the hull's not at all (0.0914, 0.0912). **[measured]** So the three vessels order by how fast the living
  state's restoring pull weakens with size: tube > wide wrapped > hull ≈ 0, the order of their slopes reversed
  (0.2016 < 0.2087 < 0.2166). **[conjectured]** That weakening is where the sweep shows in the population chain:
  localized descents of the living state (a stretch emptying while the rest stays alive) whose number grows with the
  length or area, which the chain at equal density cannot carry from one size to the next.

## The brief's framing: "the exponent is the exponent of how deep a fall goes" (successor) [measured]

A one-generation fall from at least the living mean to at most yA cells (`fw.py`-style count on the pair histograms;
`python3 research/blast/price/fx.py falls 9 11 b13 15 17 w48 w63 x84 w108`): −ln(rate per face-generation) =

| y | 45 | 63 | 84 | 108 | 135 | wrapped 48 | 63 | 84 | 108 |
|---|---|---|---|---|---|---|---|---|---|
| 0.305 | 5.358 | 6.915 | 8.002 | 9.722 | 11.456 | 5.038 | 6.448 | 7.487 | 9.185 |
| 0.25 | 7.804 | 9.189 | 11.568 | 13.893 | 16.193 (76 falls) | 6.800 | 8.272 | 10.531 | 12.870 |

Per added cell (63 → 84 → 108): to 0.305 A 0.052, 0.072 (hull) and 0.049, 0.071 (wrapped); to 0.25 A 0.113, 0.097 and
0.108, 0.098. So the fall's own exponent is a third to a half of the price (0.06–0.10 of 0.2166), it is **the same on
both vessels** (the wrapped face only falls e^0.5–e^1 more often at equal area), and at equal density it is part of
the ramp rows, which have converged on the hull. The rest of the price, and the hull's size dependence beyond 63
cells, is in what follows the fall: the ruin of the regrowth of a thin face (rows 6 ≤ p ≤ 0.2 A); on wrapped faces the
ramp's restoring pull also keeps weakening with size (item 5). The handed-over statement "all the dependence on size is in how often deep falls happen, not in what
follows them" holds only if "a deep fall" means a first passage to ≤ 5 cells, i.e. includes the failed regrowth
(and q(5) itself drifts a little: 0.118, 0.109, 0.095 ± 0.008 at 45, 63, 84).

## Scores of blocks 8–27 (successor)

The predecessor froze blocks 8–9; the successor's blocks 10–20 are in commits 3518698, 3bd7945, dcf843c, 5785532,
0fb805e, b4de351, 7fb3b6e, 4284b6e, 6901e10, a3b78c1, b9b3f25 (the clock times in their headers run 2–5 minutes
ahead of the commits; the commits count). Clauses in order; **bold** = the main ones.

- Block 8 (84-cell long run, `pk 13 13002 3000000`, 150 deaths, ln τ 18.2212 ± 0.0816): 39 true (rows down to p = 6);
  40 true (that run's rows with p_c = 6: 18.086, −0.055); 41 true (g(8) = 1.2155), false (θ(8) = 0.578; its
  neighbours 0.604, 0.603); 42 true (0.1244).
- Block 9 (`pkr`): 43 true (0.320, 0.310, 0.324); 44 true (rim 1.015/1.022, inner 1.326/1.346); 45 true (0.527 → 0.483).
- Block 10 (rule P): 46 false (P84 17.974, −0.167), true, true; 47 false (P108a 22.879), true, true; 48 **true**
  (P108b 23.091, −0.248), true, true; 49 **true** (slope 0.2132), false (0.2044); 50 false (Pw84 17.250, −0.289),
  true; 51 true (+0.014), false.
- Block 11: 52 true, false (Pw108 22.102, −0.439); 53 true (0.2021); 54 **true** (0.0111 > 0), **true** (within 0.0032
  of 0.0079); 55 true (+0.024); 56 false (rows reach p = 16), true (+0.009).
- Block 12 (tube): 57 false (the tube's θ is above the wide face's, +0.04 to +0.05), 58 false, 59 false, false.
- Block 13: 60 **true** (P108c 23.214, −0.126), true; 61 unscored (a forecast for a 135-cell measurement).
- Block 14 (second seeds): 62 true (0.2109), true (+0.011); 63 true (0.2091); 64 false (0.0018 against 0.0051).
- Block 15 (tube by rule P): 65 false (Pt84 17.056, −0.262), true; 66 false (Pt108 21.622, −0.534); 67 false (0.1903),
  true.
- Block 16 (`pkr2`): 68 false (0.326 cells), the 84-cell clause not decidable; 69 true (mean |Δg| 0.006).
- Block 17 (108-cell law): 70 false (rows reach p = 13); 71 **true** (23.262, −0.077), true; 72 true (0.2137), true.
- Block 18: 73 false (row by row 0.018), 74 true (0.449).
- Block 19: 75 true (0.1080), true; 76 true (by 0.097).
- Block 20: 77 true (row by row 0.0094 with the two 84-cell runs pooled), true (rise +0.018 against +0.023).
- Block 21: 78 true (18.015), true (0.2156); 79 true (0.2087).
- Block 22: 80 false (pooled tube 0.2074 below 0.2079), false (second seed 0.2055).
- Block 23: 81 true (0.2053), true (0.2084 − 0.2056 = 0.0028).
- Block 24: 82 true (0.2100), true (0.2110 − 0.2079 = 0.0031).
- Block 25: 83 true (0.2072), true (0.2070 against 0.2079).
- Block 26: 84 true (0.2070), true (0.2110 − 0.2075 = 0.0035).
- Block 27: 85 true (21.475), true (0.68 below).

Tally of the successor's decided clauses (blocks 10–27): 47 true, 20 false. The forecasts that carry the account
(49, 54, 60, 71) held; those on tubes all failed.

## The predecessor's account (agent price, 06:32 UTC; numbers unchanged)

(Where this account and the successor's disagree, the successor's is later: the predecessor's item 3 ("fails as a
prediction of the hull's slope") is right for the 63-cell functions held fixed at every size and for its rules H–H5;
rule P, with the next smaller face's thin rows and the target's own living rows from long runs, gives the slopes to
0.001–0.003. Its item 4's "boom route" is the wrapped law's larger finite-step loss in the successor's accounting.)

1. **[measured] A face's lifetime is the lifetime of a one-dimensional chain: its population p alone.** One
   generation of p given p is a Gaussian step (45 cells: skewness within ±0.12 in every row, share below −3 s.d.
   0.9–2.2 × 10⁻³ against 1.35 × 10⁻³); the population before explains 1–10% of the step's variance. The chain "p'
   is Gaussian with mean A·m(p/A) and variance A·v(p/A)" has ln τ 6.725, 9.886, 13.640 against 6.636, 9.801, 13.630
   (hull faces of 30, 45, 63 cells). Two measured functions of the density x = p/A carry the lifetime.
2. **The formula.** ln τ = (cost of the cheapest route to p = 0 in that chain) + C, C = 0.75–1.05 on four faces
   (0.40 on the wrapped 63-cell face, where two routes tie).
   For the route that fades (the hull's): cost = A·V, V = min Σ (x_{i+1} − m(x_i))²/(2v(x_i)) ≈ ∫₀^{x*} θ(x) dx with
   **θ(x) = 2(m(x) − x)/v(x)**, the Cramér–Lundberg root of the one-generation increment of the population at
   density x; x* = the fixed point of m. On a thin face θ is a plateau **λ = 2(g − 1)/w**: g = cells next generation
   per live cell (1.20 at 63 cells), w = their variance per live cell (0.74), λ = 0.53–0.59. That λ is the "tail
   price per live cell lost" of the first brief, and V ≈ λρ − λ²s²/2 (the tangent estimate) to 0.001–0.008.
   For fixed m, v the chain's ln τ is a straight line in A of slope V with no power of A in front **[measured on the
   chain, 45–165 cells]**.
3. **[measured] It fails as a prediction of the hull's slope, cleanly.** With the 63-cell functions at every size
   ("the face is a sum of independent patches, one rate function"): 17.42–17.75 at 84 cells (gump 18.141) and
   21.88–22.45 at 108 (23.339); slope 0.186–0.196 against 0.2166. V = 0.156, 0.185, 0.197 at 30, 45, 63 cells: the
   functions move with the face. Above x = 0.15 they have stopped moving by 63 cells (θ at 84 cells within 0.01 of
   63). What moves is the thin face: g at p = 8 live cells is 1.127, 1.182, 1.207 at 30, 45, 63 cells. With the
   target's own living-state rows above x = 0.13 and the 63-cell thin rows below, 84 cells comes out 17.78–17.98
   (five rules; −0.16 to −0.36), 108 cells 22.06–22.90 (−0.44 to −1.28). **91% of the growth of ln τ from 63 to 84
   cells is the price at fixed functions (4.11 of 4.51), 95% with the target's own rows above x = 0.13; the rest is
   the drift of the thin-face rows with the size of the face, measured, not derived.** In Cramér–Lundberg form the
   hull's price splits into a ramp part Σ_{x ≥ 0.25} θ/A = 0.079, 0.082, 0.089, 0.092, 0.091, 0.091 at 30 … 135 cells
   (converged; living-state rows suffice) and a thin part Σ_{x < 0.25} θ/A = 0.085, 0.112, 0.119 at 30, 45, 63 cells
   (still rising; needs deaths). Sum at 63 cells 0.209; gump's slope 0.2147 (63–84), 0.2166 (84–108).
4. **[measured] At equal area a wrapped face has a second route to death that a hull face has not; that accounts
   for the wrapped face's shorter life at 63 cells, NOT for the difference of the slopes (0.2166 against 0.2087),
   which this work does not explain.** On a wrapped face an over-full face crashes: from 0.79 A the next generation
   has 0.29 A on average (63 cells) and ≤ 0.2 A in 5.6% of cases; on the hull face of 63 cells 0.46 A and 0.008%.
   Large-deviation cost of the two routes in the measured chains: wrapped 63: fade 12.84, boom-and-bust 12.77
   (ln τ 13.16); hull 63: fade 12.72, boom-and-bust 16.48 (ln τ 13.63). The fade costs the same on both; the hull's
   rim rows do not crash (its bust map exceeds the wrapped one by 0.42–0.47 × the rim's share 2/(k+1) at k = 4 … 7),
   so its boom route costs "fade + 0.7 k − 0.01 A" and is closed at every size reached. But the boom route's
   advantage on wrapped faces shrinks with size (per cell +0.0104, +0.0011, −0.004 to −0.006 at 48, 63, 84 cells;
   the last with thin rows borrowed from 63 cells), and the wrapped face's own functions move too (its ramp part
   Σ_{x ≥ 0.25} θ/A is 0.137, 0.123, 0.115 at 48, 63, 84 cells, falling towards the hull's 0.091). Neither vessel has
   size-independent one-generation laws at 63–135 cells: conditioned on being far from the living state, the
   face is correlated across its whole width.
5. **[measured] The fall of the brief is a Gaussian step, not a second mechanism.** After a one-generation fall to
   ≤ 0.30 A the face holds (hull 63: 34.5 → 18.1 → 18.9 → 21.7; s.d. 3.8, 5.5 = 0.48 √A, 0.69 √A at 30, 45, 63 cells
   alike) and regrows by 15–20% a generation; a death is the ruin of that regrowth, P(ruin from p) falling by
   e^(−θ(p)) per cell (the chain's ruin probability reproduces the measured q(k) to 0.93–1.18 for every k).

## Programs and validation

- `nzd.c`: byte-for-byte copy of `research/blast/density/nzd.c` (`cmp` equal). `python3 research/blast/price/validate_nzd.py 1200`
  → `VALIDATION PASSED` (gump on the hull against `reference/oracle.py`, 1,200 generations, negative control; run by me).
- `pk.c`: includes `nzd.c` (`-DLIB`), uses its `step()`, `lane_soup()`, `observe()`, `settled()`; no coins. Adds the
  populations of all 8 faces (asserted equal to `observe()` for face 0 every generation and to a cell-by-cell count
  for 40 generations), the histogram of 4 (or 3) consecutive populations of each face, and N[k] = first falls to ≤ k
  since the face was at ≥ the living mean, with where they land. Its ln τ: 6.7972 ± 0.0018, 9.8216 ± 0.0018,
  13.6309 ± 0.0101 (anchors 6.804, 9.819, 13.633).
- `ffsw.c`: copy of `research/blast/ffsw/ffsw.c`; `python3 research/blast/price/validate_ffsw.py 1000 1,4,21 4,0,4:1`
  (gump on both slabs equal to the oracle for 1,000 generations, negative controls fail; see "Not checked" for its
  last line). `pkw.c`: the same bookkeeping as `pk.c` on the slab (both faces). Its ln τ: 9.9222 ± 0.0032 (4×4 torus,
  anchor 9.9251), 13.1623 ± 0.0092 ((1,4),(0,21), anchor 13.1622).
- `fw.py`: everything else (header = the definitions). `run_hull.sh`, `run_wrap.sh`, `run_big.sh`, `run_tube.sh`: the rows.
- Successor: `fx.py` (rule P, `pred`; Cramér roots, `roots`; the price of a fixed law, `vee`; `account`, `chim`,
  `eqd`, `ramp`, `falls`), `pool.py` (sums two runs), `pkr2.c` + `rimlaw.py` (the rim mix), `run_q2.sh` … `run_q17.sh`
  (the queued rows, one process at a time). Validations re-run by the successor on the final sources:
  `validate_nzd.py 1200` → VALIDATION PASSED (`research/scratch/blast/price/validate_nzd_1200_succ.txt`);
  `validate_ffsw.py 1000 1,4,21 4,0,4:1` → VALIDATION PASSED (`…/validate_ffsw_1000_succ.txt`; the predecessor's own
  run had passed too: `…/validate_ffsw_1000.txt`, last line); the lattices (1,4),(0,28), (6,0),(0,6) and (1,12),(0,28)
  are validated in `run_q3.sh`/`run_q4.sh` (`…_q3.txt`, `…_q4.txt`). `pkr.c` adds only counting to `nzd.c` and checks
  rim + inner = `observe()` every generation.

## The chain, exactly

K_A(p'|p) = H2[p][p'] / Σ H2[p][·], H2 = counts of (population at t, at t+1) of a face over all counted generations
(lanes from soups, counted from age 201, restarted when any face is empty). **[proved, one line]** In a
quasi-stationary run the law π of p among living faces satisfies πK = (1 − 1/τ)π on p ≥ 1, so this chain has the
face's lifetime at its own size by construction (13.6300 against 13.6309; at 30 cells 6.636 against 6.797, because
faces of so small a hull die together and a restart removes low faces without counting them). There is no closure
test at one size; what is tested is (a) Gaussian steps, (b) the scaling in A, (c) the ruin probabilities, which are
not identities.

| face | ln τ | ρ, s² (living) | x* | g, w, 2(g−1)/w (0.08 ≤ x ≤ 0.25) | Σθ(p)/A | V (Gaussian) | Gaussian chain | tangent λρ − λ²s²/2 |
|---|---|---|---|---|---|---|---|---|
| hull 30 | 6.636 | 0.4495, 0.519 | 0.509 | 1.130, 0.574, 0.451 | 0.164 | 0.156 | 6.725 | 0.147 |
| hull 45 | 9.801 | 0.4801, 0.460 | 0.517 | 1.186, 0.722, 0.516 | 0.1945 | 0.185 | 9.886 | 0.186 |
| hull 63 | 13.630 | 0.4961, 0.436 | 0.522 | 1.196, 0.737, 0.531 | 0.2086 | 0.197 | 13.640 | 0.201 |
| wrapped 48, (4,0),(0,4) | 9.922 | 0.5152, 0.415 | 0.547 | 1.197, 0.960, 0.410 | 0.214 | 0.170 | 9.671 | |
| wrapped 63, (1,4),(0,21) | 13.162 | 0.5172, 0.388 | 0.541 | 1.216, 0.943, 0.457 | 0.217 | 0.186 | 12.941 | |

`python3 research/blast/price/fw.py tab 7 9 11 w48 w63`, `… theta …`, `… quasi …`, `… gauss 11 63`. (Tangent column:
λ = mean of 2(m−x)/v over 0.10 ≤ x ≤ 0.25, ρ and s² of the living law.) The Gaussian chain is poor on wrapped faces
(−0.25, −0.22): their route has one large non-Gaussian step, the crash.

θ(x) (root of E[exp(−θ(p' − p)) | p = xA] = 1, measured rows):

| x | 0.06 | 0.10 | 0.15 | 0.20 | 0.25 | 0.30 | 0.35 | 0.40 | 0.45 | 0.50 |
|---|---|---|---|---|---|---|---|---|---|---|
| hull 30 | 0.225 | 0.390 | 0.495 | 0.454 | 0.431 | 0.421 | 0.384 | 0.317 | 0.199 | 0.036 |
| hull 45 | 0.426 | 0.553 | 0.549 | 0.519 | 0.486 | 0.454 | 0.407 | 0.329 | 0.213 | 0.061 |
| hull 63 | 0.554 | 0.584 | 0.566 | 0.534 | 0.499 | 0.463 | 0.411 | 0.332 | 0.223 | 0.078 |
| hull 84 (living rows) | | | 0.558 | 0.539 | 0.508 | 0.465 | 0.411 | 0.333 | 0.228 | 0.088 |
| wrapped 63 | 0.383 | 0.469 | 0.476 | 0.468 | 0.477 | 0.514 | 0.533 | 0.500 | 0.400 | 0.224 |

The thin wrapped face is noisier (w = 0.94 against 0.74) and so cheaper to ruin (0.47 against 0.55–0.58 per cell);
near the living state it is pulled back harder. Small numbers are the same at equal POPULATION on 45 and 63 cells
(E[p'|p] within 2%, P(0|p) within 4% for p ≤ 5: P(0|1) = 0.386, 0.373; θ(1) = 0, θ(2) = 0.33–0.34): a face of one
cell has one cell next generation on average.

## Predictions and their scores (anchors: 18.141 ± 0.005 at 84 cells, 23.3392 ± 0.0099 at 108)

| rule (no lifetime of the target enters) | 84 cells | 108 cells | committed before? |
|---|---|---|---|
| ln τ ∝ A from 63 cells (baseline, no theory) | 18.175 | 23.367 | known |
| measured 63-cell kernel, Cramér-scaled (`scale 11 84 108`) | 17.420 | 21.884 | block 1 |
| second-order kernel K(p''|p,p'), scaled (`scale2 11 84`) | 17.830 | | block 1 |
| Gaussian chain, 63-cell functions (`gauss 11 84 108`) | 17.746 | 22.448 | block 3 (as "collapse") |
| H: target's living rows above x_c, 63-cell functions below at equal density | 17.783 | 22.488 | block 3 |
| H': the same, 63-cell functions rescaled at x_c | 17.805 | 22.062 | block 3 |
| H2: thin rows at equal population | 17.944 | 22.443 | post hoc |
| H4: p ≤ 5 at equal population, 6 ≤ p < p_c at equal density | 17.981 | **22.900** | post hoc at 84; block 5 for 108 |
| H5: as H4 with measured rows, not Gaussian | 17.905 | 22.587 | post hoc at 84; block 6 for 108 |

x_c = 0.131 (p = 11) at 84 cells, 0.194 (p = 21) at 108, 0.244 (p = 33) at 135 (300,000, 300,000, 200,000 generations
of 512 hulls). At 135 cells: H 27.87, H4 28.46, H5 27.90 (no anchor; 29.2 expected): the further the target, the more
rows are borrowed and the larger the deficit. Slopes between 84 and 108 cells: H 0.196, H4 0.205, gump 0.2166.
Wrapped 84 cells, (1,4),(0,28), from the wrapped 63-cell face: H5 17.150, H4 17.45 against 17.5387.

`python3 research/blast/price/fw.py hybrid 11 13 15 17`. Calibrations of H5 one size up: 30 → 45: −0.17; 45 → 63: −0.16;
63 → 84: −0.24. The deficit is the thin rows: at equal p they keep rising with the face (table printed by the
snippet in `PREDICTIONS.md` block 5: θ(8) = 0.427, 0.530, 0.578 at 30, 45, 63 cells; θ(11) = 0.367, 0.489, 0.549, 0.554
at 30, 45, 63, 84), and ffs's independent q(13) at 84 cells is 11–20% below mine at 63 (ln: 0.11–0.22).

## Two routes (`fw.py routes …`, `boom …`, `hroutes …`)

Cost of a path = Σ over its steps of ln K(mode|p) − ln K(p'|p), plus ln π(mode) − ln π(start): what each step costs
against the most likely step of its row. FADE: start at the living mean, never above 0.6 A. BOOM: start at ≥ f·A.

| face | ln τ | FADE | BOOM ≥ 0.70 A = start + bust + rest | ln τ − cheapest |
|---|---|---|---|---|
| hull 30 | 6.636 | 5.889 | 8.030 = 2.05 + 0.22 + 5.76 | 0.75 |
| hull 45 | 9.801 | 8.757 | 11.759 = 2.93 + 0.38 + 8.45 | 1.04 |
| hull 63 | 13.630 | 12.722 | 16.477 = 3.88 + 0.83 + 11.77 | 0.91 |
| hull 84 (H5 kernel) | 17.905 | 17.178 | 21.230 = 4.31 + 1.55 + 15.37 | 0.73 |
| hull 108 (H5 kernel) | 22.587 | 21.354 | 26.208 = 5.44 + 2.21 + 18.56 | 1.23 |
| wrapped 84 (H5 kernel from wrapped 63) | 17.150 | 16.884 | 17.360 = 4.13 + 2.02 + 11.21 (≥ 0.65 A: 17.253) | 0.27 |
| wrapped 48 | 9.922 | 9.651 | 9.155 = 3.02 + 1.36 + 4.77 | 0.77 |
| wrapped 63 | 13.162 | 12.836 | 12.766 = 3.50 + 1.89 + 7.39 | 0.40 (two routes) |

Bust map E[p'|p]/A at p = 0.60, 0.65, 0.70, 0.75, 0.79, 0.86 A: hull 63: 0.540, 0.535, 0.519, 0.493, 0.458, 0.400;
wrapped 63: 0.520, 0.482, 0.427, 0.361, 0.286, 0.186. Being over-full costs the same on both (−ln π/π_max at 0.75 A:
5.27 hull, 4.87 wrapped). Three generations before its death a wrapped face of 63 cells was at ≥ 0.7 A in 8.8% of
deaths, a hull face in 0.13%. Forbidding p ≥ 0.70 A in the chain (the face is removed, not killed) changes ln τ by
+0.27 (wrapped 63), +0.39 (wrapped 48), −0.04 (hull 63), −0.10 (hull 45): at least a quarter to a third of the
wrapped deaths pass through a face that full; none of the hull's. (The test also removes healthy faces, which is
the −0.04 and −0.10; so the shares are lower bounds.) On the wrapped face the falls themselves start from booms:
falls from ≥ the mean to ≤ 0.30 A in one generation start at 42.4 of 63 on the wrapped face, at 34.5 on the hull.
The hull's BOOM − FADE is 2.14, 3.00, 3.76, 4.05, 4.85 at k = 4 … 8 = 0.7 k − 0.0104 A to ± 0.4 (0.0104 = the boom
route's advantage per cell on the wrapped 48-cell face; it is 0.0011 at 63 cells and negative at 84, so a crossing
on large hull faces is NOT predicted) **[the fit measured; anything beyond k = 8 conjectured]**. The hull's bust
map goes on deepening slowly: E[p'|p = 0.70 A]/A = 0.519, 0.511, 0.504, 0.498 at 63, 84, 108, 135 cells (wrapped
0.427, 0.422 at 63, 84).
Tube against wide face at 84 cells, living rows (`fw.py theta w84 t84`; (1,12),(0,28) against (1,4),(0,28)): the tube's
ramp part is lower, Σ_{x ≥ 0.25} θ/A = 0.108 against 0.115, with θ higher by 0.03–0.05 at 0.15 ≤ x ≤ 0.25; its thin
rows were not reached (28 deaths), so the tube's discount is not decomposed.

## The brief's questions

- *The law after a fall, as a function of A* **[measured]** (`fw.py tab`, "falls"): fall = p_t ≥ living mean, p_{t+1} ≤ 0.305 A.
  Rate per generation 8.1 × 10⁻³, 4.7 × 10⁻³, 9.9 × 10⁻⁴ (30, 45, 63); populations in units of A: 0.570 → 0.279 →
  0.261 → 0.295 (30); 0.552 → 0.293 → 0.298 → 0.340 (45); 0.548 → 0.287 → 0.300 → 0.344 (63); s.d. of p_{t+2}, p_{t+3}:
  0.478, 0.69 √A; 0.489, 0.69; 0.479, 0.688. So: a sum of nearly independent per-cell terms (variance ∝ A, Gaussian);
  no second multiplicative crash and no front; then slow multiplicative regrowth whose ruin is the death.
- *Which per-cell quantity sets the tail*: g − 1 and w of the thin face (regrowth per live cell and its variance), through
  λ = 2(g − 1)/w. The rim enters through them (both rise with the face) and through the bust map.
- *The tangent estimate*: it is this formula with θ(x) replaced by min(λ, (ρ − x)/s²); with λ := the plateau of θ it
  gives V to 0.001–0.008 (table). It cannot give gump's slope for the same reason V cannot (item 3). With the hull's
  own ρ it has the wrong sign for hull against wrapped (the hull face holds 1.3 fewer cells at 63 and lives longer).
- *The sweep price on tubes* **[proved for the form, not measured on gump]**: if a tube's population moves by its two
  fronts (increments of p independent of p: mean 2uρG, variance 2Dρ²G² per generation, G cells per unit length), the
  root is θ = 2u/(DρG) per cell at every p, and Σ_p θ = length × 2u/D = length × the Cramér–Lundberg root of the
  front (its diffusion form). So the formula contains the sweep price as the case "increments independent of p" and
  the thin-face price as the case "increments proportional to p". On hull and wide wrapped faces Var[p'|p] ∝ p
  (w = v/x changes by 25% from x = 0.08 to 0.45 while x changes sixfold): the thin face multiplies, it has no front.

## Scores of `PREDICTIONS.md` (39 items; the block headers' clock times run 1–2 minutes ahead of the commits)

Block 1: 1 false (17.42), 2 false (21.88), 3 false (0.186), 4 false (12.73 at 63; 8.64 at 45), 5 false, 6 false as defined (the cost −ln K is dominated by normalisation: 0.44 A; its second clause true as
defined; with the cost relative to the row's mode it is 0.2019 A at 63 cells, not within 0.01 and below ln τ / A), 7 false as defined (creeping path of 15 steps),
8 true (17.83 against 17.42), 9 true (13.640), 10 false for 30 cells (k = 5, 6: 27%, 43%), true for 45 against 63,
11 true (0.4705, 0.5008; tangent below by 0.043, 0.023). Block 2: 12 true (0.2086; "within 0.01"), 13 false
(0.1945, 0.2086), second clause true, 14 false (1.05 and 0.49), 15 true at 0.25 (18.01), false at 0.10, 16 false
(0.548), second clause true, 17: plateau lower on the wrapped face true (0.471 against 0.548); c_wrapped63 < c_hull63
false (Σθ/A 0.2174 against 0.2086); third clause false. Block 3: 18 true (+0.010), 19 false (−0.36), 20–21 see below,
22 true at 84, 23 true. Block 4: 24 false (V = 0.186; within 0.020 false too: 0.023), 25 false (0.170, 0.186),
26 true (0.1971), 27 true (0.4652 against 0.4632, 0.3334 against 0.3317; within 3% true), 28 true (0.186 < 0.197).
Block 7: 35 true, true (0.2026), false (0.0011), 36 false (+0.158 at 0.75 A; +0.273 at 0.70 A).
Blocks 3 and 5–7 at 108 and 135 cells: 20 false (22.488, −0.85), 21 false (0.196), 22 false (H' worse at 108). Block 5: 29 true (22.900, −0.44), not
within 0.20, below: true; 30 false by 0.0016 (0.2050); 31 false (0.013 at x = 0.25; 0.001–0.002 at 0.30–0.40);
32 true, true (0.4149, 0.4091). Block 6: 33 false (22.587), 34 false (22.99). Block 7: 37 false at 108 (0.4676 for
0.460 ± 0.006), not measurable at 135 (rows end at x = 0.741); 38 open (and item 4 above withdrew its argument: the
two routes do not cross as I wrote there). Count of clauses decided: 25 true, 34 false.

## What a referee should re-measure first (successor)

1. **The 84-cell laws with an independent stepper** (hull: `pk 13 SEED 3000000`, 12–25 min; wrapped (1,4),(0,28):
   `pkw 1 4 28 SEED 6000000`, 9–15 min), and V of each (`fx.py vee NAME:11`, `NAME:w63`): V(hull) − V(wrapped) =
   0.0035 is the measured part (about 45%) of the rimmed–wrapped gap; three seeds each, scatter ± 0.0013 and ± 0.0011.
2. **Rule P end to end** (`fx.py pred`, `seedslopes`): its three slopes 0.2150, 0.2147, 0.2156 against 0.2119, 0.2147,
   0.2166 (the last 0.2143 ± 0.0016 over single-seed choices). The
   rule's choices that were fixed before its values: the floor 6, rows ≤ 5 from 63 cells, p_c = the lowest row with
   ≥ 2,000 counts. Varying the floor (5–8) moves the slope within 0.2097–0.2138 (first seeds).
3. **The rim mix** (`pkr2.c`, `rimlaw.py`): that the 45-cell (p, r) rows reweighted by the 63-cell r-distribution give
   the 63-cell 2(g − 1)/w within 0.007. A referee's code should count rim cells by its own definition (a face cell
   with fewer than six in-layer neighbours in the face).
4. **The fixed-law map** (`fx.py scaled_row`): Cramér scaling at equal density keeps θ to 0.003 on synthetic Gaussian
   rows; on measured rows only the printed θ lists were compared.

## Not checked (successor)

- Rule P's floor (base rows ≥ 6) was fixed before any value; varied afterwards (5, 6, 7, 8): P84 17.965–17.992,
  P108 23.025–23.097, slope 0.2097–0.2138, V(84-cell law) 0.2103–0.2125 (first seeds).
- Rule P depends on how deep the target's own living rows reach (p_c = its lowest row with ≥ 2,000 counts, so on the
  run's length): at 108 cells with the three-seed 84-cell base and the pooled 15,000,000-generation rows, p_c = 21,
  16, 13 give 23.105, 23.148, 23.222 (slopes 0.2121, 0.2139, 0.2171 with the three-seed P84 = 18.012). The slopes
  quoted above use p_c = 11 at 84 cells and 16 at 108 (x_c = 0.13 and 0.15): comparable depths, set by the frozen
  rule from the runs at hand, not tuned; a referee should read the rule's slope as 0.215 ± 0.002.
- Seeds: three at 84 cells (hull, wide wrapped, tube), two for the hull at 63 and 108 cells and the wrapped face at
  63; one for 30, 45, the wrapped 48 and every 108-cell wrapped or tube target. Errors of V are the scatter of the
  seeds (± 0.0011 to ± 0.0028; the tube's seeds differ most, 0.2111, 0.2055, 0.2072).
- The quasi-stationary law by power iteration (`fw.qsd1`) or eigenvectors (`fx.qsd_eig`) agree where both were run
  (63, 84 cells); the chains lose precision above about 160 cells (ln τ ≈ 35), so no V was read beyond 135 cells.
- Rows p ≤ 5 come from the 63-cell face of the same kind at every size (they drift: q(5) 0.109 → 0.095 from 63 to
  84 cells, ± 0.008); this costs −0.05 at 84 cells against the anchor (18.090 against 18.141) and is inside every V.
- The asymptotic price (0.215–0.217, plus V's creep) is an extrapolation of four laws, the last partly borrowed;
  whether the hull's and the wrapped face's laws meet at infinite size is open. The 135-cell forecast (block 13) has nothing to be scored against here.
- Why a thin hull face is quieter (w 0.75 against 0.95 at p = 8), why the wrapped and tube laws are flat in x and
  their ramps weaken with size: not studied. The rim mix is tested on the hull from 45 to 63 and 63 to 84 cells only.
- The tube: three long runs at 84 cells and living rows at 108; the conjecture that the sweep is the ramp's weakening
  with length (the tube's negative drift) is not tested against b2drift's front statistics.
- Rule P on wrapped faces mixes lattices of different shapes ((1,4),(0,21) → (1,4),(0,28) → (6,0),(0,6)); within the
  (1,4) family the ramp's fall is size (block 19), but the thin rows of a 108-cell wrapped face were not measured.

## What a referee should re-measure first (predecessor)

1. The bust map of hull and wrapped faces at equal area (E[p'|p] for p = 0.7–0.85 A) with an independent stepper: it
   is the whole of item 4 and needs only living-state runs (minutes).
2. g(p), w(p) of thin faces at equal p on 45, 63, 84 cells with independent seeds: the drift that the formula does
   not derive. At 84 cells rows p < 11 need deaths (use the `ffs` stores).
3. The route costs with another definition of a step's cost (I used "relative to the row's mode"; the wrapped 63-cell
   face has the two routes within 0.07, so which is cheaper there is not established).
4. `fw.py hybrid` rules H4, H5 from a second pair of seeds (every row here is one seed).

## Not checked (predecessor)

- Every histogram is ONE seed (7001, 9001, 11001, 13001, 15001, 17001; 48001, 63001, 84001); no error bars on m, v,
  θ, V or the route costs. Statistical errors of θ in rows with < 10⁵ counts (p ≤ 6 at 63 cells) are a few per cent.
- `validate_ffsw.py` was still running its skin-chain checks (not used here) when I read it: the gump lines for
  both slabs and their negative controls had passed; I did not see its final `VALIDATION PASSED` line.
- The population alone is not exactly Markov: a face that has just fallen 6 cells to p = 5 has 4.8 cells next
  generation, one that stood at 5 has 6.4 (45 cells). The second-order chain was used once (17.83 at 84 cells).
- The route costs are costs of single paths; the "+C" (0.4–1.05) is not derived. Whether C is constant beyond 84
  cells is not known; the Gaussian chain's straight line was computed for fixed functions only.
- Layers beneath the face do not appear: m and v are averages over them in the quasi-stationary state. Nothing here
  says how a coin layer changes m, v (the `four` agent's coupling) or why the rim rows do not crash (counting
  neighbours suggests: a rim cell has fewer than 6 in-layer neighbours and is rarely overcrowded; not measured).
- Tubes of gump: no death was observed here; the reduction to the sweep price is algebra, not a measurement.
- The crossover size of the hull's two routes; the 135-cell forecast.
- 30-cell faces: p = 3 is often a frozen cube (three face cells of a still life), visible in its rows (v(0.1) = 0.027).

## Reproduce

```sh
python3 research/blast/price/validate_nzd.py 1200; python3 research/blast/price/validate_ffsw.py 1000 1,4,21 4,0,4:1
sh research/blast/price/run_hull.sh; sh research/blast/price/run_wrap.sh; sh research/blast/price/run_big.sh   # 45 min, one core
F="python3 research/blast/price/fw.py"; $F tab 7 9 11 w48 w63; $F theta 7 9 11 13 w63; $F quasi 7 9 11 w48 w63
$F gauss 11 63 84 108; $F scale 11 84 108; $F scale2 11 84; $F hybrid 11 13 15 17; $F ruin 9 11 w63
$F routes 7 9 11 w48 w63; $F boom 9 11 w48 w63; $F hroutes 11 13 15 17; $F mv 11 13      # all run from data/ alone
# successor: the long rows (one process at a time; about three hours in all at a third of a core), then rule P, the
# fixed laws, the chimeras, the rim mix
for q in 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17; do sh research/blast/price/run_q$q.sh; done
P=research/blast/price; python3 $P/pool.py fR13 bR13 cR13; python3 $P/pool.py oR13 fR13 nR13; python3 $P/pool.py gR84 xR84 yR84
python3 $P/pool.py zR84 gR84 sR84; python3 $P/pool.py kR84 uR84 jR84; python3 $P/pool.py rR84 kR84 qR84; python3 $P/pool.py eR15 bR15 dR15; python3 $P/pool.py pR108 tR108 lR108
python3 $P/pool.py iR11 R11 hR11      # R11's order-4 histogram is summed to order 3
python3 $P/fx.py vee o13:11 z84:w63 r84:w63 i11 m63; python3 $P/fx.py account o13:11 z84:w63 r84:w63
python3 $P/fx.py seedslopes; python3 $P/rimlaw.py 11 13p; BASE5=w63 python3 $P/fx.py pred r84 p108
python3 $P/fx.py vee 9:11 11 f13:11 w63 g84:w63 u84:w63; python3 $P/fx.py pred 11 f13 11; python3 $P/fx.py pred f13 b15
python3 $P/fx.py ramp f13 b15 17 g84 w108 u84 t108; python3 $P/fx.py eqd f13 11 0.07 0.13; python3 $P/rimlaw.py
X="python3 research/blast/price/fx.py"; $X pred 11 13; $X pred 11 15; $X pred b13 15; BASE5=w63 $X pred w63 w84
BASE5=w63 $X pred x84 w108; $X pred 11 b13 6; $X vee 7:11 9:11 11 b13:11 w48 w63 x84:w63; $X chim 11 w63 0.25
python3 research/blast/price/fw.py theta 9 11 b13 15; python3 research/blast/price/fw.py quasi 11 b13
```
