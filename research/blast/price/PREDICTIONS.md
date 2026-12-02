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
