# research/blast/ffsw: forecasts, frozen before each first look

Agent `ffsw`, 2026-12-02. "Δ" = ln τ of the skin chain (splitting estimate) minus the project's anchor for gump.
"Line" = 13.1622 + 0.20866 (A − 63), the wide-face line of `BRIEF-COMMON.md`.

## Block 1 (04:27 UTC; nothing run yet beyond the 60-generation validation)

1. The splitting estimate equals the brute-force rate of the same chain (L = 4, 45 cells (1,4),(0,15) and 63 cells
   (1,4),(0,21)) within 2 combined errors at both sizes: **90%**.
2. L = 4: Δ(63) in [−0.01, +0.05]: **75%**; Δ(63) > +0.01: 55%. Δ(84, torus (1,4),(0,28)) in [0, +0.08]: **60%**;
   |Δ(84)| < 0.02: 35%. (The density agent had +0.029 ± 0.023 at 63; I expect the excess to grow with the face.)
3. L = 5: |Δ| < 0.02 at both 63 and 84: **55%**. L = 6: |Δ| < 0.02 at both: **65%**.
4. Anchors with the chosen L, each |Δ| < 0.03: wide 108 (6,0),(0,6): **60%**; tubes 84, 96, 108: **55%** each; all
   four: 25%.

## Block 2 (04:27 UTC): the open numbers (skin chain; "gump" only as far as block 1 lets the chain stand for it)

5. 120-cell tube (1,18),(0,40): **24.56 ± 0.03**. Nearer the CPU code's 24.594 than the card's 24.5086 (i.e. above
   24.551): **60%**. (Reason: the chord from the 108-cell to the 126-cell anchor passes 24.557 at 120 cells.)
6. 126-cell tube (1,19),(0,42): 25.76 ± 0.04. 132-cell tube (1,20),(0,44): 26.95 ± 0.05.
7. Long tubes of loop² 12 (A must be a multiple of 3: 162, 198, 240 cells stand in for "160, 200, 240"): chords
   132→162 0.199 ± 0.003, 162→198 0.198 ± 0.003, 198→240 0.197 ± 0.003 per cell; ln τ(240) = 48.3 ± 0.6.
   The chord 198→240 is below 0.2000: **65%**; below 0.190: 12%. (A prefactor ∝ length alone, −ln A, would lower
   the chord by 1/A ≈ 0.005 there; I expect about that and no lower asymptote in sight.)
8. Wide faces (7,0),(0,7), (8,0),(0,8), (9,0),(0,9) (147, 192, 243 cells): within ± 0.10 of the line (30.690) at 147:
   **60%**. At 243 (line: 50.721): below the line by more than 0.15: **45%**; above by more than 0.15: 15%; point
   forecast 50.6 ± 0.3.
9. Tubes of loop² 9 (126 → 162 cells): chord 0.188 ± 0.006 per cell. Tubes of loop² 16 (120 → 240 or 132): chord
   0.2055 ± 0.002. "Girth alone sets the discount" in the sense that the three tube families' chords at 120+ cells
   order as 9 < 12 < 16 < wide: **85%**; that the long-tube discount per cell is 3.0 × f(loop²) within 25% for 9 and
   16 (i.e. 0.0188 ± 0.0047 and 0.0023 ± 0.0006 below the wide chord): **30%**.

## Block 3 (04:27 UTC): how they die (from lineages of deaths in the path ensemble)

10. Point of no return (the population at which a first downward crossing dies with probability 1/2) on the 63-cell
    wide face: between 2 and 5 cells: **70%**. On the 240-cell tube: above 10 cells: 35%.
11. 240-cell tube, lineages of deaths at the interface nearest half the mean population: the longest empty arc
    along the tube exceeds 30% of its length in more than half of the lineages (a band that empties, then two
    fronts): **55%**. On the 108-cell wide face the same test with "largest empty disc covers 30% of the area": 35%.
12. The time from half population to death on the 240-cell tube exceeds 3 × that on the 84-cell tube (a sweep whose
    duration grows with length, not a flash): **50%**.
