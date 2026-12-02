# research/blast/price: forecasts (each block committed before its numbers were looked at)

## Block 1 (06:00 UTC, 2026-12-02): the Cramér-scaled population chain, before any scaled kernel was computed

Known to me when writing: the anchors (hull faces 6.804, 9.819, 13.633, 18.141 ± 0.005, 23.3392 ± 0.0099 at 30, 45, 63,
84, 108 cells; wide wrapped faces 13.1622 + 0.20866 (A − 63)), and that ln τ / A of hull faces is 0.2268, 0.2182,
0.2164, 0.2160, 0.2161. Not known: any output of `fw.py scale`, `scale2`, `gauss` or `path`.

The formula under test (`fw.py`, header): K_A(x'A | xA) = exp(−A·I(x'|x)), one function I for every hull face;
ln τ(A2) from the quasi-stationary law of K_A2 ∝ K_A1(·A1/A2 | ·A1/A2)^(A2/A1); c = the cheapest path's cost.
The pipeline (fill 0.5 counts per row, bilinear interpolation of ln K, rows below 1 extrapolated, lamA = round(0.496 A))
is fixed in the commit that carries this block.

Baseline it must beat, known in advance: "ln τ proportional to A from 63 cells" gives 18.177 and 23.371 (errors
+0.036, +0.032), slope 0.2164 against gump's 0.2166 between 84 and 108 cells.

1. First-order chain scaled from 63 cells: ln τ(84) within 0.10 of 18.141: **35%**; within 0.25: **65%**.
2. The same, ln τ(108) within 0.25 of 23.339: **40%**; within 0.6: **70%**.
3. Its slope between 84 and 108 cells within 0.01 of gump's 0.2166: **55%**.
4. Calibration: scaled from 45 cells, ln τ(63) within 0.15 of 13.633: **45%**. Scaled from 30 cells, ln τ(45) within
   0.15 of 9.819: **35%** (30 cells is all rim).
5. The scaled chain does better than the proportional baseline at both 84 and 108 cells: **15%**.
6. Cheapest-path cost per cell (first order) at 63 cells within 0.01 of 0.2166: **40%**; it is larger than ln τ / A
   (the prefactor is entropy of paths, more than one path carries the death): **75%**.
7. The cheapest path at 63 cells has between 4 and 7 steps from the living state to 0, and no single step costs
   more than 40% of the total: **60%**.
8. Second-order chain (K(p''|p,p') scaled) is closer to gump than the first-order chain at 84 cells from 63: **50%**.
9. Gaussian steps from m(x), v(x) alone (63 cells → 63 cells) give ln τ within 1.0 of 13.633: **30%** (the kill at
   small numbers is not Gaussian; I expect it too long-lived or too short-lived by more than that).
10. q(k) = deaths / first falls to ≤ k is the same at 30, 45, 63 cells to 25% for k = 3 … 6: **50%** (the 30-cell face
    is all rim; 45 against 63: 85%).
11. Tail price λ (slope of ln ν(k) between k = 3 and 0.2 A) is 0.50 ± 0.03 at 45 and 63 cells: **70%**; the tangent
    estimate λρ − λ²s²/2 with the hull's own ρ, s² is below ln τ / A by more than 0.01 at both: **75%**.

## Block 2 (06:04 UTC): the Cramér–Lundberg form, written after seeing ONLY the 30-cell face (`pk_R7`)

Seen: at 30 cells the population chain has ln τ 6.636 (the protocol's 6.797: faces of so small a hull die together);
Gaussian steps from m(x), v(x) give 6.725; the Gaussian price ∫2(m−x)/v dx is 0.154, its discrete-time form 0.156,
the cheapest path of the measured kernel (cost relative to each row's mode) 0.196; λ(x) = 2(m−x)/v is a plateau
0.42–0.49 for 0.15 ≤ x ≤ 0.30 falling to 0 at the fixed point 0.509. Not seen: anything of 45 or 63 cells.

The formula: **ln τ(A) = Σ_{p=1}^{p*} θ_A(p) + O(ln A), θ_A(p) > 0 the root of E[exp(−θ(p_{t+1} − p_t)) | p_t = p] = 1**
(the Cramér–Lundberg root of the one-generation increment of the face's population at population p; p* the largest p
with E[p_{t+1} | p] > p); c = ∫_0^{x*} θ(x) dx if θ_A(xA) → θ(x). Gaussian increments: θ = 2(m − x)/v; thin face:
θ = λ = 2(g − 1)/w, g and w the mean and variance of next-generation cells per live cell.

12. c63 := (1/63) Σ θ_63(p) is within 0.01 of gump's slope 0.2166: **25%** (I expect 0.18–0.20: the 30-cell face has a
    prefactor of 0.7–2 in ln τ). Within 0.02: **50%**.
13. Collapse: c45 := (1/45) Σ θ_45(p) and c63 differ by less than 0.01: **50%**; c63 > c45: **65%**.
14. Prefactor ln τ − Σθ at 45 and 63 cells: both between 0.5 and 3.0: **65%**; equal to 0.3: **35%**.
15. Prediction rule "ln τ(A2) = ln τ(63) + (A2 − 63)·c63" lands within 0.25 of 18.141 at 84 cells: **40%**
    (0.25 = 0.012 per cell); within 0.10: **20%**.
16. The plateau of θ (mean over 0.10 ≤ x ≤ 0.25) at 63 cells is 0.50 ± 0.04: **55%**; larger than at 30 cells
    (0.44): **75%**.
17. Wrapped face of 63 cells against the hull face of 63: plateau of θ lower on the wrapped face: **65%** (its dips
    are deadlier: ffsw's 0.21 against 0.11 at five cells); c_wrapped63 < c_hull63: **65%**; the difference
    c_hull63 − c_wrapped63 within 0.005 of 0.0074: **25%**.

(Correction, 06:06 UTC: the second clause of item 14, "equal to 0.3: 35%", is a slip of the pen and is void.)

## Block 3 (06:06 UTC): the two-function chain with living-state ingredients at the target size

Seen so far: 30 and 45 cells only. There the chain "p' given p is Gaussian with mean A·m(p/A) and variance A·v(p/A)"
has ln τ 6.725 and 9.886 against the measured kernel's 6.636 and 9.801 (+0.09 both); Σθ is 4.92 and 8.75 (0.164 A,
0.1945 A); the kernel of 30 cells scaled to 45 gives 8.64 (forecast 4b **false**: the 30-cell face is another object:
g − 1 = 0.13 against 0.19 per live cell at x = 0.2). m(x) agrees between 30 and 45 cells to 0.01 above x = 0.2;
v(x) is 10–17% larger at 45. Not seen: 63 cells, 84 cells, any wrapped face.

Prediction rule H (hybrid; no lifetime of the target face enters): for A2 = 84 and 108, m(x), v(x) for x ≥ x_c from a
short run of the living face of A2 cells itself (`pk` with ORDER 3; rows with ≥ 2,000 counts; x_c = the lowest such
row), for x < x_c the functions of the 63-cell face, unscaled; ln τ = that Gaussian chain's value minus the offset
(Gaussian chain − measured kernel) found at 63 cells. Variant H' : below x_c the 63-cell m(x) − x and v(x) are
multiplied by the ratios (target / 63 cells) found at x_c.

18. Gaussian chain at 63 cells against the measured kernel at 63: offset between 0 and +0.2: **60%**.
19. H at 84 cells within 0.30 of 18.141: **45%**; within 0.10: **20%**.
20. H at 108 cells within 0.60 of 23.339: **40%**; within 0.20: **15%**.
21. Slope of H between 84 and 108 cells within 0.01 of 0.2166: **35%**.
22. H' is closer than H at both sizes: **40%**.
23. Pure collapse (`gauss 11 84 108`, the 63-cell functions at every x) is worse than H at 84 cells: **65%**.

## Block 4 (06:12 UTC): the price V of the two-function chain; written with 30 and 45 cells seen, nothing else

Seen: for FIXED functions m, v (those of 45 cells) the Gaussian chain's ln τ is a straight line in A from 45 to 165
cells (slopes 0.1828, 0.1834, 0.1846, 0.1841, 0.1843), slope = V = the discrete-time cheapest path (0.1848), no
power of A in the prefactor. V = 0.156 (30 cells), 0.185 (45 cells). The chain's q(k) at 45 cells is within
0.95–1.18 of the measured one. So: a straight line (wrapped faces: 0.20866 from 63 to 126 cells) means size-independent
functions with V = its slope; the hull's rising slope (0.2119, 0.2147, 0.2166) means its functions still change.

24. Wrapped face of 63 cells, (1,4),(0,21): V of its own functions within 0.010 of 0.2087: **40%**; within 0.020: **65%**.
25. Wrapped faces of 48 and 63 cells: their V differ by less than 0.006: **45%** (48 cells has loops² 16).
26. Hull face of 63 cells: V in [0.193, 0.203]: **45%** (the anchors read as 0.2307·A − 0.339·k + 1.13 would want
    0.198 if the constant C stayed 1.6); V(63) > V(45) = 0.185: **90%**.
27. Hull, living-state rows only: at x = 0.30 and x = 0.40 the local price θ(x) = 2(m − x)/v at 84 cells is above
    that at 63 cells: **65%**; they agree within 3%: **50%**.
28. V of the wrapped 63-cell face is BELOW V of the hull face of 63 cells although the wrapped face lives shorter
    (13.16 against 13.63): **35%**. (If V_hull(63) < V_wrapped(63) the hull's longer life at 63 cells is in C and in
    the change of the functions, not in the price.)

## Block 5 (06:14 UTC): 108 cells, written after 84 cells was scored and before any 108-cell row existed

Scored so far (63 and 84 cells seen; wrapped faces and 108, 135 cells not): pure collapse fails (63 → 84: 17.42
measured kernel, 17.75 Gaussian functions; anchor 18.141); rule H 17.783, H' 17.805 (−0.36, −0.34: forecast 19
false by 0.06). Found after scoring: below p ≈ 6 the rows are the same at equal POPULATION on 45 and 63 cells
(E[p'|p] within 2%, P(0|p) within 4%), not at equal density, so H stretched the small-number defect (θ(1) = 0,
θ(2) = 0.34, θ(3) = 0.50) over too many rows. Transferring the 63-cell rows at equal p below p_c = 11 gives 17.944
(−0.20; "H2", post hoc, not a forecast); with the 45-cell rows instead 17.651: the thin rows still move with the
face (g at p = 8: 1.182 at 45 cells, 1.207 at 63).

Rule H4 (fixed now, for 108 and 135 cells): rows p ≤ 5 from the 63-cell face at equal population; rows 6 ≤ p < p_c
from the 63-cell functions at equal density; rows p ≥ p_c the target's own living-state rows (≥ 2,000 counts);
Gaussian steps; minus the 63-cell offset (+0.010).

29. H4 at 108 cells within 0.50 of 23.339: **55%**; within 0.20: **20%**; below the anchor: **85%**.
30. H4's slope between 84 and 108 cells (H4 at 84 computed by the same rule) within 0.010 of gump's 0.2166: **40%**.
31. θ(x) from living rows at 108 cells agrees with 84 cells within 0.006 at x = 0.25, 0.30, 0.35, 0.40: **65%**
    (63 against 84: 0.009, 0.002, 0.001, 0.002).
32. Stationary variance per cell s² at 84, 108, 135 cells (0.519, 0.460, 0.436 at 30, 45, 63; 84: 0.4232 from the
    PK line): 108 in [0.412, 0.420] **60%**; 135 in [0.405, 0.416] **60%**.

## Block 6 (06:17 UTC): rule H5 (measured rows, no Gaussian), before any 108-cell or wrapped row was read

Rule H5: the target's own living-state rows for p ≥ p_c; the base face's measured rows at equal population for p ≤ 5;
the base kernel Cramér-scaled at equal density for 6 ≤ p < p_c. Calibrations already seen (not forecasts):
30 → 45 (p_c 6) 9.630 against 9.801 (−0.17); 45 → 63 (p_c 8) 13.467 against 13.630 (−0.16); 63 → 84 (p_c 11) 17.905
against 18.141 (−0.24); 45 → 84: 17.451 (−0.69). So one size step of the thin rows costs about 0.2.

33. H5 at 108 cells from the 63-cell base lies in [22.74, 23.04] (0.3 to 0.6 below the anchor): **55%**.
34. "H5 + 0.2 per size step between base and target" (+0.4 here) within 0.20 of 23.339: **45%**.

## Block 7 (06:21 UTC): two routes; written with the wrapped 48-cell face seen, before the wrapped 63-cell face,
## 108 and 135 cells

Seen: on the wrapped 48-cell face an over-full face crashes (E[p'|p] = 17.1, 10.7, 7.5 of 48 from p = 36, 40, 42;
P(p' ≤ 0.2 A | p = 0.83 A) = 0.36), on hull faces it does not (45 cells: 22.1, 18.8 from p = 35, 39). Large-deviation
cost of the two routes in the measured chains (`fw.py routes`): wrapped 48: FADE 0.2011 A, BOOM-AND-BUST 0.1907 A;
hull 30, 45, 63: FADE 0.1963, 0.1946, 0.2019 A; BOOM 0.268, 0.261, 0.262 A. The hull's boom costs fit "wrapped boom
price × A + 0.7 k" (the rim rows do not crash: m(0.75) − 0.356 = 0.47 × 2/(k+1) at k = 4 … 7).

35. Wrapped 63-cell face, (1,4),(0,21): BOOM (≥ 0.70 A) is the cheaper route: **85%**; BOOM cost per cell within 0.010
    of the wrapped slope 0.2087: **45%**; FADE − BOOM between 0.005 and 0.020 per cell: **55%**.
36. Wrapped 63: forbidding p ≥ 0.75 A lengthens the life by more than 0.3 in ln τ: **70%** (48 cells: +0.33).
37. Hull 108 and 135 cells (living rows): m(0.75) = 0.460 ± 0.006 and 0.450 ± 0.006 (the rim law): **50%** each.
38. For a FUTURE measurement of the 135-cell hull face: ln τ > 29.19 (no take-over by the wrapped price; the
    crossover of the two routes on a hull face is near k ≈ 40, A ≈ 3,000 cells): **80%**; point forecast 29.22.


## Scores (07:00 UTC)

Item by item in `README.md`, section "Scores of `PREDICTIONS.md`": 25 clauses true, 34 false, 38 open, 37 (135 cells)
not measurable. The clock times in the block headers above were written 1–2 minutes ahead of the commits that carry
them; the commits' own times are the ones that count (block 1: 29b05e1; block 2: 330b65d; block 3: the PI's snapshot
c61d04b; block 4: 8a6378c; block 5: 5c5dbe2; block 6: 7e6cf9b; block 7: 8c53340). The main ones: pure Cramér scaling
of the 63-cell kernel to 84 and 108 cells **false** (−0.72, −1.46); the hybrid rule H at 84 cells **false** (−0.36), at
108 **false** (−0.85); H4 at 108 **true** at ± 0.5 (−0.44), its slope **false** by 0.0016; H5 at 108 **false** (−0.75);
"V of the wrapped 63-cell functions = the wrapped slope" **false** (0.186 against 0.2087); "the boom route is the
cheaper one on the wrapped 63-cell face" **true** by 0.07 only, and reversed at 84 cells (not forecast).

## Block 8 (06:34 UTC by the clock): the thin rows of the 84-cell face, before the long run (`pk 13 13002 3000000`) is read

39. Rows with ≥ 2,000 counts will reach down to p = 6 or lower: **70%**.
40. H5 with that run's rows (p_c ≈ 6; rows 1–5 from 63 cells at equal population) gives ln τ within 0.10 of 18.141:
    **60%** (rows 1–5 are nearly the same at 45 and 63 cells; the rest is then the face's own kernel).
41. g at p = 8 on the 84-cell face is 1.219 ± 0.006 (1.127, 1.182, 1.207 at 30, 45, 63): **55%**; θ(8) in
    [0.585, 0.615]: **55%**.
42. Thin part Σ_{x < 0.25} θ/A at 84 cells (rows below p_c from 63 cells at equal population) in [0.122, 0.128]:
    **55%** (0.085, 0.112, 0.119 at 30, 45, 63).

## Block 9 (06:36 UTC by the clock): rim cells and inner cells of thin hull faces (`pkr.c`), before its rows

Seen: one smoke test of 4,000 generations at 45 cells (27 rim cells, 18 inner; fit over 4 ≤ p ≤ 14): next-generation
cells per rim parent 1.02, per inner parent 1.29; live cells of thin faces are 52–59% on the rim.

43. With the fit over 5 ≤ p ≤ 12: per inner parent minus per rim parent > 0.15 at 30, 45 and 63 cells: **75%**.
44. The two numbers are the same at 45 and 63 cells within 0.03 each: **45%** (then the drift of g with the face is
    the falling share of rim cells, 0.60 → 0.52, and nothing else).
45. The rim share of the live cells of a thin face (p = 8) falls from 45 to 63 cells by at least 0.04: **70%**.

## Block 10 (successor, 06:57 UTC): rule P, frozen in `fx.py` before any 84- or 108-cell value of it was computed

Seen: the anchors; the long 84-cell run's header line only (`pk 13 13002 3000000`: 150 deaths, ln τ 18.2212 ± 0.0816),
none of its rows; rule P's calibrations on known faces: 45 → 63 cells 13.507 (p_c = 11; −0.12) and 13.408 (p_c = 16;
−0.22); 30 → 45 cells 9.637 (p_c = 9; −0.16), 9.447 (p_c = 12; −0.35); 63 → 63 reproduces 13.6300 (identity check).
Rule P (`fx.py` header): rows p ≥ p_c the target's own living-state rows, rows p ≤ 5 the 63-cell rows at equal
population, rows 6 ≤ p < p_c the base face's row p_b = round(max(p A_b/A_T, 6)) under the branching (Cramér) scaling
r = p/p_b; ln τ from the quasi-stationary law. No lifetime of the target enters.

P84 := `fx.py pred 11 13` (base 63, target's 300,000-generation rows, p_c = 11). P108a := `fx.py pred 11 15` (base 63).
P108b := `fx.py pred b13 15` (base: the long 84-cell run, rows ≥ 2,000 counts as they are). Pw84 := `BASE5=w63 fx.py
pred w63 w84` (wrapped (1,4),(0,28) from wrapped (1,4),(0,21)).

46. P84 within 0.10 of 18.141: **35%**; within 0.25: **90%**; below 18.141: **85%**. (My point estimate: 18.03.)
47. P108a within 0.25 of 23.339: **15%**; within 0.60: **65%**; below: **92%**. (Point: 22.75.)
48. P108b within 0.25 of 23.339: **25%**; within 0.60: **75%**; below: **85%**. (Point: 22.85.)
49. **Slope (P108b − P84)/24 within 0.01 of gump's 0.2166: 40%.** (P108a − P84)/24 within 0.01: **30%**.
50. Pw84 within 0.25 of 17.5387: **30%**; below it: **85%**.
51. At 84 cells (long run), θ(p) at equal density x = p/84 in [0.07, 0.13] exceeds θ of the 63-cell face at the same x
    by more than 0.01 on average: **55%**; by more than 0.02: **30%**.

## Block 11 (successor, 07:00 UTC): before the queued rows of `run_q2.sh` (wrapped 84, long) and `run_q3.sh` (wrapped
## 108 living rows, hull 108 long) are read

Seen: block 10's values (P84 17.974, P108a 22.879, P108b 23.091, Pw84 17.250, slope (P108b − P84)/24 = 0.2132), the
84-cell long run's rows. Not seen: any row of `xR84` ((1,4),(0,28), 6,000,000 generations), `wR108` ((6,0),(0,6),
3,000,000), `bR15` (hull 108, 3,000,000).

Pw108 := `BASE5=w63 fx.py pred x84 w108` (rule P, unchanged). Wrapped anchors: 17.5387 (84), 22.5405 (108).

52. Pw108 below 22.5405: **85%**; within 0.30: **45%**.
53. Wrapped slope by the formula, (Pw108 − Pw84)/24, within 0.01 of the wrapped 0.2087: **50%**.
54. The formula's hull slope minus its wrapped slope, (P108b − P84 − Pw108 + Pw84)/24, is positive: **65%**; within 0.005
    of gump's difference 0.2166 − 0.2087 = 0.0079: **30%**.
55. Wrapped 84 thin rows: θ(p) for 6 ≤ p ≤ 10 exceeds the wrapped 63-cell θ at equal density by > 0.01 on average
    (the hull's 63 → 84 excess was +0.014): **50%**.
56. Hull 108 long run: rows with ≥ 2,000 counts reach p ≤ 14: **60%**; θ at equal density x ∈ [0.13, 0.19] exceeds the
    84-cell long run's by more than 0.005 on average: **45%**.

## Block 12 (successor, 07:03 UTC): the loop² 12 tube (1,12),(0,28), 84 cells, before `run_q4.sh` runs

Seen: the tube's living rows of 1,000,000 generations (`tR84`, rows ≥ 12), b2drift's sweep price κ* = 0.201 ± 0.005 per
cell, i.e. a constant Cramér root κ*/ρ ≈ 0.39 per live cell lost if the population moved only by two fronts.

57. In the long tube run (`uR84`), θ(p) averaged over 0.08 ≤ x ≤ 0.20 is below the wide wrapped 63-cell face's at
    equal density by more than 0.04 (a band is cheaper to widen than a thin face is to ruin): **50%**.
58. θ(p) of the tube is flatter than the wide face's: its range over 0.08 ≤ x ≤ 0.35 is less than half the wide
    face's: **35%**.
59. V of the tube's law (`fx.py vee u84:w63`, slope 108 → 135) within 0.005 of the tube's lifetime slope 0.2018:
    **35%**; below the wide wrapped 63-cell law's 0.2072: **70%**.

## Block 13 (successor, 07:08 UTC): before `bR15` (hull 108, 3,000,000 generations) is read; and the 135-cell face

Seen: the fixed-law chains (`fx.py vee`): the 84-cell law gives 23.186 at 108 cells, the 63-cell law 22.954, the
45-cell law 22.482; at 135 cells 28.933, 28.614, 28.007. Not seen: any row of `bR15`.

P108c := `fx.py pred b13 b15` (rule P unchanged; the target's living rows from the long 108-cell run, p_c = its lowest
row with ≥ 2,000 counts).

60. P108c within 0.15 of 23.339: **35%**; above P108b = 23.091: **75%**.
61. For a future measurement of the 135-cell hull face (not made here): ln τ = 29.20 ± 0.08 (the 135-cell chain
    with the law's drift continued geometrically, ratio 0.5: 28.933 + 0.319 (0.53 + 0.53²) ≈ 29.19, plus 0.0–0.1
    for the small rows' drift); P(ln τ > 29.163) = **70%**; P(|ln τ − 29.20| < 0.08) = **50%**.

## Block 14 (successor, 07:12 UTC): second seeds of the 84-cell laws (`run_q5.sh`), before they run

62. Hull 84 cells, seed 13003 (`c13`): V of its law (`fx.py vee c13:11`, slope 84 → 108) within 0.002 of the first
    seed's 0.2125: **60%**; its equal-density excess over the 63-cell face at x ∈ [0.07, 0.13] within 0.008 of the
    first seed's +0.014: **65%**.
63. Wrapped 84 cells, seed 84003 (`y84`): V (`fx.py vee y84:w63`, slope 84 → 108) within 0.002 of 0.2074: **60%**.
64. The hull-minus-wrapped difference of the 84-cell laws' V (84 → 108), from the second seeds, within 0.002 of the
    first seeds' 0.0051: **50%**.

## Block 15 (successor, 07:14 UTC): the tube by rule P, before `uR84` and `tR108` are read

Pt84 := `BASE5=w63 fx.py pred w63 t84` (thin rows from the wide wrapped 63-cell face; the tube's own living rows);
Pt108 := `BASE5=w63 fx.py pred u84 t108` (thin rows from the long 84-cell tube run). Tube anchors (loop² 12): 17.3175 at
84 cells ((1,12),(0,28)), 22.1557 at 108 ((1,16),(0,36)); slope 0.2016.

65. Pt84 within 0.25 of 17.3175: **35%**; below it: **70%**.
66. Pt108 within 0.25 of 22.1557: **35%**.
67. (Pt108 − Pt84)/24 within 0.01 of 0.2016: **40%**; below the wide wrapped formula's slope (Pw108 − Pw84)/24: **60%**.

## Block 16 (successor, 07:24 UTC): pkr2 (law of a thin hull face given its live rim cells r), before its rows

Seen: a 20,000-generation smoke test at 30 cells only (p = 6: E[p'] from 8.08 at r = 0 to 6.05 at r = 6).

68. At fixed (p, r), 6 ≤ p ≤ 10, the mean next population agrees between 45 and 63 cells within 0.15 cells for every
    (p, r) with ≥ 20,000 counts in both: **35%**; and between 63 and 84 cells: **45%**.
69. Reweighting the 63-cell (p, r) means by the 84-cell distribution of r given p reproduces the 84-cell g(p) for
    p = 6..10 within 0.008 on average (i.e. the drift of g is the rim share): **50%**.

## Block 17 (successor, 07:52 UTC): the 108-cell law from a long run (`run_q7.sh`, `pk 15 15003 12000000`, prefix d),
## before it runs

e15 := `pool.py eR15 bR15 dR15` (15,000,000 generations pooled). L108own := `fx.py pred b13 e15` (rule P's builder:
own rows ≥ the lowest with ≥ 2,000 counts, rows below from the 84-cell long run at equal density, rows ≤ 5 from 63).

70. e15's rows with ≥ 2,000 counts reach p ≤ 12: **55%**.
71. L108own within 0.10 of 23.339: **55%**; above P108c = 23.214: **75%**.
72. V of the 108-cell law (`fx.py vee e15:11` is not used; the law = L108own's rows, carried to 135 by `fixed_chain`),
    slope 108 → 135, above the 84-cell law's 0.2129: **70%**; within 0.002 of 0.2145: **40%**.

## Block 18 (successor, 08:31 UTC): the rim mix at 84 cells (`run_q8.sh`, `pkr2 13 13201 3000000`), before it runs

Seen: pkr2 at 45 and 63 cells (`rimlaw.py`): the 45-cell (p, r) rows reweighted by the 63-cell distribution of r give
2(g − 1)/w within 0.007 of the 63-cell value for p = 6..10 (g and w separately are off by 0.01 and 0.03).

73. The 63-cell (p, r) rows reweighted by the 84-cell distribution of r reproduce the 84-cell 2(g − 1)/w (pkr2's own
    84-cell rows) within 0.010 on average over p = 6..10: **60%**.
74. The 84-cell mean rim share of thin faces' live cells at p = 8 lies in [0.42, 0.45]: **55%**.

## Block 19 (successor, 08:33 UTC): the wrapped 108-cell face of the (1,4) family, (1,4),(0,36), before `run_q9.sh`

Seen: ramp parts Σ_{x≥0.25} θ/A of wrapped faces 0.1373 (48, (4,0),(0,4)), 0.1229 (63, (1,4),(0,21)), 0.1146 (84,
(1,4),(0,28)), 0.1095 (108, (6,0),(0,6)).

75. The ramp part of (1,4),(0,36) (`fx.py ramp v108`) lies below 0.1146 (the ramp falls with size within one family):
    **80%**; within 0.002 of the (6,0),(0,6) face's 0.1095 (shape does not matter at equal area): **50%**.
76. Rule P for it, `BASE5=w63 fx.py pred g84 v108`, within 0.10 of Pw108 = 22.168 (same base, the (6,0),(0,6) target):
    **55%**.

## Block 20 (successor, 09:40 UTC): a second pkr2 run at 84 cells (`run_q10.sh`), before it runs

77. With the two 84-cell pkr2 runs pooled, the 63-cell (p, r) rows reweighted by the 84-cell r-distribution reproduce
    the 84-cell 2(g − 1)/w row by row within 0.012 on average (mean absolute, p = 6..10): **50%**; the measured mean rise
    of 2(g − 1)/w from 63 to 84 cells over p = 6..10 lies within 0.008 of the predicted +0.024: **60%**.

## Block 21 (successor, 09:52 UTC): a second seed of the 63-cell law (`run_q11.sh`), before it runs

i11 := the two 63-cell runs pooled (R11's order-4 histogram summed to order 3, plus `hR11`). P84'' := `fx.py pred i11
f13 11` (rule P, base the pooled 63-cell law, the 84-cell long runs' rows ≥ 11).

78. P84'' within 0.03 of P84' = 18.006: **70%**; the slope (23.189 − P84'')/24 within 0.002 of 0.2160: **70%**.
79. V of the second 63-cell seed's law alone (`fx.py vee h11`, slope 84 → 108) within 0.002 of 0.2082: **60%**.

## Block 22 (successor, 10:00 UTC): a second seed of the 84-cell tube (`run_q12.sh`), before it runs

k84 := `pool.py kR84 uR84 jR84`. Seen: block 21's results; the first tube seed's V = 0.2111 (84 → 108) against the
pooled wrapped 0.2079.

80. V of the pooled tube law (`fx.py vee k84:w63`, 84 → 108) above the pooled wide wrapped law's 0.2079: **70%**; the
    second tube seed's V alone within 0.002 of 0.2111: **55%**.

## Block 23 (successor, 10:01 UTC): a second seed of the wrapped 63-cell law (`run_q13.sh`), before it runs

81. V of the second wrapped 63-cell seed's law (`fx.py vee m63`, 84 → 108) within 0.002 of 0.2059: **60%**; with both
    seeds, V(hull 63) − V(wrapped 63) at 84 → 108 (pooled hull 0.2084) between 0.001 and 0.004: **60%**.

## Block 24 (successor, 10:08 UTC): a third seed of the 84-cell hull law (`run_q14.sh`), before it runs

82. V of the third seed's law (`fx.py vee n13:11`, 84 → 108) within 0.002 of the two-seed 0.2116: **65%**; the
    three-seed hull V minus the two-seed wrapped V (0.2079) between 0.002 and 0.005: **65%**.

## Block 25 (successor, 10:25 UTC): a third seed of the 84-cell tube (`run_q15.sh`), before it runs

83. V of the third tube seed's law (`fx.py vee q84:w63`, 84 → 108) within 0.003 of the two-seed 0.2074: **55%**; the
    three-seed tube V within 0.002 of the wide wrapped 0.2079: **65%**.

## Scores of blocks 8–26

Item by item in `README.md`, section "Scores of blocks 8–27 (successor)" (blocks 26 and 27 below this line are scored
there too). The successor's decided clauses (blocks 10–27): 47 true, 20 false; 61 (a 135-cell measurement) unscored.

## Block 26 (successor, 10:30 UTC): a third seed of the wrapped 84-cell law (`run_q16.sh`), before it runs

84. V of the third wrapped seed's law (`fx.py vee s84:w63`, 84 → 108) within 0.002 of the two-seed 0.2079: **60%**;
    the three-seed hull-minus-wrapped difference (hull 0.2110) between 0.002 and 0.005: **70%**.

## Block 27 (successor, 10:37 UTC): a second seed of the 108-cell tube's living rows (`run_q17.sh`), before it runs

Seen: rule P on the tube with the three-seed 84-cell tube law and the first 108-cell living rows, `BASE5=w63 fx.py pred
r84 t108` = 21.489 (gump 22.1557).

85. With the two 108-cell tube runs pooled (`pool.py pR108 tR108 lR108`), `BASE5=w63 fx.py pred r84 p108` lies within
    0.10 of 21.489: **70%**, and stays more than 0.4 below 22.1557: **85%**.
