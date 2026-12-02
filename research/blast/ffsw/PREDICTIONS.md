# research/blast/ffsw: forecasts, frozen before each first look

Agent `ffsw`, 2026-12-02. "Δ" = ln τ of the skin chain (splitting estimate) minus the project's anchor for gump.
"Line" = 13.1622 + 0.20866 (A − 63), the wide-face line of `BRIEF-COMMON.md`.

## Block 1 (04:24 UTC; nothing run yet beyond the 60-generation validation)

1. The splitting estimate equals the brute-force rate of the same chain (L = 4, 45 cells (1,4),(0,15) and 63 cells
   (1,4),(0,21)) within 2 combined errors at both sizes: **90%**.
2. L = 4: Δ(63) in [−0.01, +0.05]: **75%**; Δ(63) > +0.01: 55%. Δ(84, torus (1,4),(0,28)) in [0, +0.08]: **60%**;
   |Δ(84)| < 0.02: 35%. (The density agent had +0.029 ± 0.023 at 63; I expect the excess to grow with the face.)
3. L = 5: |Δ| < 0.02 at both 63 and 84: **55%**. L = 6: |Δ| < 0.02 at both: **65%**.
4. Anchors with the chosen L, each |Δ| < 0.03: wide 108 (6,0),(0,6): **60%**; tubes 84, 96, 108: **55%** each; all
   four: 25%.

## Block 2 (04:24 UTC): the open numbers (skin chain; "gump" only as far as block 1 lets the chain stand for it)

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

## Block 3 (04:24 UTC): how they die (from lineages of deaths in the path ensemble)

10. Point of no return (the population at which a first downward crossing dies with probability 1/2) on the 63-cell
    wide face: between 2 and 5 cells: **70%**. On the 240-cell tube: above 10 cells: 35%.
11. 240-cell tube, lineages of deaths at the interface nearest half the mean population: the longest empty arc
    along the tube exceeds 30% of its length in more than half of the lineages (a band that empties, then two
    fronts): **55%**. On the 108-cell wide face the same test with "largest empty disc covers 30% of the area": 35%.
12. The time from half population to death on the 240-cell tube exceeds 3 × that on the 84-cell tube (a sweep whose
    duration grows with length, not a flash): **50%**.

## Block 4 (04:52 UTC): band holes in the living state (after the splitting on the face population was seen to fail;
## seen so far: one 20,000-generation run of the 240-cell tube (2,2),(0,40), counts to 60 cells of band)

A band = all face cells within a stretch across the shortest loop (it wraps the tube); ρ(n) = the living state's
frequency of an empty band of n cells; marginal cost = −d ln ρ / dn.

13. Tube (2,2),(0,40), 10¹⁰ lane-generations: the marginal cost at n = 60–84 cells is below 0.215 per cell: **70%**;
    it is within ± 0.004 of the tube's lifetime chord 84→96 (0.2019): 30%. A fit −ln ρ = a + c·n + α·ln n on
    30 ≤ n ≤ 90 gives α in [0.5, 1.5]: **55%** and c in [0.185, 0.200]: 50%. (If so, the "falling price" of long
    tubes would be a power of the length in the prefactor, τ ∝ A^α e^{cA}, and its limit c.)
14. At equal n in 48–72 cells the marginal costs order as girth² 9 < 12 < 16 < 81 (bands round the 9 × 9 torus):
    **70%**.
15. The same fit on the lifetimes of the loop² 12 tubes (78 … 132 cells, the project's anchors) cannot tell α = 0
    from α = 1 (|Δχ²| < 4): 75%.

## Block 5 (05:25 UTC): the commitment curve and the gain (before `data/commit_*.txt` and the 96/108-cell rows exist)

p(k) = the chance that a clone of the state k generations before a real death, on fresh coins, also dies within k + 20.

16. 63 cells, L = 5: mean p(k) ≥ 0.5 for every k ≤ 4 and ≤ 0.05 for every k ≥ 9: **60%**. The share of deaths with
    p(6) ≥ 0.9 exceeds 30%: 55%.
17. The variance gain of the cluster-coordinate splitting over plain running (1 at 63 cells, 3–6 at 84) is above 8 at
    96 cells and above 15 at 108: **45%**; it is below 100 at 108: 85%.
18. L-test at 84 cells (wide torus (1,4),(0,28), 12 replications each): L = 4 above L = 5 by more than 0.04: 60%.

## Block 6 (05:28 UTC): loop² 9 tubes (3,0),(0,D) by plain running on gump, D = 7, 8, 9, 10 (63, 72, 81, 90 cells)

19. Chords of ln τ_face per cell: 63→72: 0.196 ± 0.004; 72→81: 0.193 ± 0.004; 81→90: 0.191 ± 0.005. The chord 72→81
    is below the loop² 12 tubes' 0.2019: **85%**. The chord falls from 63→72 to 81→90 by more than 0.002: 60%.
    ln τ(63 cells) = 12.4 ± 0.3.

## Scores (05:40 UTC; rows in README.md)

| item | forecast | outcome |
|---|---|---|
| 1. splitting = plain running of the same chain within 2 errors, 45 and 63 cells | 90% | 63 cells: **true** for five versions (largest 1.9); 45 cells not run |
| 2. L = 4, Δ(63) in [−0.01, +0.05] | 75% | **false**: +0.067 ± 0.009 |
| 2. L = 4, Δ(63) > +0.01 | 55% | **true** |
| 2. L = 4 at 84 cells | 60%, 35% | not seen (queued) |
| 3. L = 5 and L = 6, \|Δ\| < 0.02 | 55%, 65% | 63 cells: −0.006 ± 0.013 both; 84 cells not seen |
| 4. anchors within 0.03 | 60%, 55% | 84-cell tube +0.035 ± 0.043 (undecided); 96, 108, wide 108 not reached |
| 5–9, 11, 12, 14 (the open numbers, long tubes, wide faces, how they die there) | | **not reached**: the method failed (README, Result 1) |
| 10. point of no return at 63 cells between 2 and 5 cells | 70% | **true**: death from ≤ 3 cells 0.46, from ≤ 1 cell 0.86 |
| 13. band-hole marginal cost at 60–84 cells below 0.215 | 70% | **true** at 60–75 (0.2130–0.2143); 0.2151 ± 0.0010 at 78 |
| 13. … within 0.004 of the tube's chord 0.2019 | 30% | **false**: 0.213 |
| 13. ln-fit α in [0.5, 1.5], c in [0.185, 0.200] | 55%, 50% | true as numbers (1.21, 0.1916), but the ln form is a poor fit (χ² 98 against 8.6): the forecast's reading was wrong |
| 15. the tube anchors cannot tell α = 0 from α = 1 (\|Δχ²\| < 4) | 75% | **false**, barely: Δχ² = 5.1 |
| 16–19 | | queued, not seen |

Record: of 9 scored statements, 5 true, 4 false. The largest miss was not in this file: I expected the splitting to work.

## Block 7 (05:41 UTC, successor of ffsw; before any `qpath` run and before reading the queue's commitment tables)

q_d(k) = share of clones (fresh coins) of the state k generations before real death d whose face is empty within
k + 20 generations, resolved down to about 1/32768 (`ffsw … qpath`, `qpath.py`); chain L = 5; k* = largest k with
q ≥ 1/2; "boom" = largest face population in the last 30 generations before death, at k_b.

20. q_d(1) = q_d(2) = 1 for every death (the face at t+1, t+2 is a function of the real layers): **99%** (a check).
21. 63 cells (1,4),(0,21): median k* in [3, 6]: **75%**. Median number of generations with 0.1 < q < 0.9 per death
    ≥ 2: **65%**; ≥ 4: 25%.
22. 63 cells: the median over deaths of the largest one-generation rise of ln q is ≥ 3 (a factor 20 in one
    generation): **50%**; it is more than half of the whole rise from k = 31 to k = 1 in the median death: 35%.
23. 63 cells: the largest rise sits 1 to 3 generations before the boom (k_jump − k_b in [1, 3] in the median): **55%**.
24. 63 cells: median ln q at k = 12 below −6: **70%**.
25. Decisive reading: the committor passes through middle values (0.1–0.9) for at least 3 generations in the
    median death, so that a ladder on a clone share has room: **30%**. If a 16-clone ladder is built and measured at
    84 cells, its variance gain per unit of computation over plain running exceeds 10: **15%**.

## Scores of block 7 (05:55 UTC; rows `data/qpath_*`, tables `data/qpathtab_*`, `data/qbound_*`)

| item | forecast | outcome |
|---|---|---|
| 20. q(1) = q(2) = 1 for every death | 99% | **true**: 600 of 600 states at 63 cells, 300 of 300 at 84 (512 clones each, all died) |
| 21. median k* in [3, 6] | 75% | **true**: 5 at 63 and at 84 cells |
| 21. median generations with 0.1 < q < 0.9 ≥ 2 / ≥ 4 | 65% / 25% | **true** (3) / **false** (3; mean 3.4 at 63, 3.7 at 84) |
| 22. median largest one-generation rise of ln q ≥ 3 | 50% | **true**: 4.14 (63), 4.74 (84) |
| 22. … more than half of the whole rise | 35% | **false**: 0.44 (63), 0.43 (84) |
| 23. largest rise 1–3 generations before the boom (median) | 55% | **true**: 2 at both sizes |
| 24. median ln q at k = 12 below −6 | 70% | **true**: −9.70 (the floor of the window) |
| 25. middle values for ≥ 3 generations in the median death | 30% | **true**, at the edge (median exactly 3) |
| 25. a 16-clone ladder gains > 10 at 84 cells (per unit of computation) | 15% | not built; **false by the bound**: per step computed ≤ 1.4 (bust share, 16 clones × 6 generations) and ≤ 4.3 with free clones for the death share (README, Result 6) |

Record of block 7: 8 true, 2 false, 1 scored by a bound. The reading I gave 30% (room for a ladder) came true in its
letter and false in its use: the middle values come after most of the rarity has been paid.

## Scores of block 5, item 18 (06:05 UTC)

| item | forecast | outcome |
|---|---|---|
| 18. L-test at 84 cells: four layers above five by more than 0.04 | 60% | **true** as a point value, weakly: +0.080 ± 0.051 (17.6157 ± 0.0361 against 17.5355 ± 0.0366; anchor 17.5387) |
| 2. (block 1) L = 4, Δ(84) in [0, +0.08] / \|Δ(84)\| < 0.02 | 60% / 35% | **true** (+0.077 ± 0.036) / **false** |
| 3. (block 1) L = 5, \|Δ\| < 0.02 at both 63 and 84 | 55% | **true** as point values (−0.006 ± 0.013, −0.003 ± 0.037), not resolved at 84 |
| 16. 63 cells: mean p(k) ≥ 0.5 for every k ≤ 4 and ≤ 0.05 for every k ≥ 9 | 60% | **false**: 0.709 at k = 4, but 0.073 at k = 9 (≤ 0.05 from k = 10) |
| 16. share of deaths with p(6) ≥ 0.9 above 30% | 55% | **false**: 0.027 (the fate is not sealed six generations ahead) |

## Block 8 (06:09 UTC; before the 96-cell q-paths, `ffsw 1 17 32 qpath 213 …`, 100 deaths, are run)

26. The caps G of Result 6 on the 96-cell tube (1,17),(0,32): population and Φ coordinates ≤ 3.5: **80%**; the 16-clone
    share's cap in [3, 6]: **75%**; the exact committor's cap at θ = e^−8 below 61 (its 84-cell value): **65%**.
27. 96 cells: median number of generations with 0.1 < q < 0.9 equal to 3: **60%**; median largest one-generation rise
    of ln q ≥ 4.74 (the 84-cell value): **55%**; median ln q at j = +2 (the state that fixes the boom) below −4.70: 55%.

## Block 9 (06:22 UTC; after seeing the loop² 9 tubes of 63 and 72 cells, before 81 and 90)

Seen: `ffsw 3 0 D dens` gives 12.1761 ± 0.0080 (63 cells) and 12.6424 ± 0.0071 (72): a chord of 0.052 per cell, which
forecast 19 (0.196) misses by a factor four. Reading [conjectured]: `dens` ends a life only when a face is empty, while
a tube of girth three is cut by transverse firewalls (NOTEBOOK, "A girth of three is different": 1.0, 6.5, 41
firewalls per face death at 63, 72, 81 cells), after which the cut faces die quickly; so these rows measure about
−ln(rate of face deaths + rate of firewalls): 14.619 (the other code's 72-cell loop² 9 tube) − ln 7.5 = 12.60
against the 12.64 seen.

28. `dens` on (3,0),(0,9), 81 cells: ln τ in [12.45, 12.80] (16.354, the other code's 81-cell loop² 9 tube, − ln 42 ≈ 12.62: nearly flat): **75%**.
29. (3,0),(0,10), 90 cells: below the 81-cell value (firewalls dominate and their rate grows with the length): **70%**;
    within 0.15 of it: 70%.

## Scores of blocks 6 and 9 (06:25 UTC; rows `data/gumpbrute_3_0_*.txt`, README Result 8)

| item | forecast | outcome |
|---|---|---|
| 19. chords 0.196, 0.193, 0.191 per cell | | **void as posed / false as numbers**: 0.052 (63→72), 0.002 (72→81); the runs measure firewalls plus face deaths |
| 19. chord 72→81 below 0.2019 | 85% | true in letter (0.002), void in meaning |
| 19. ln τ(63) = 12.4 ± 0.3 | | 12.176 ± 0.008: inside the stated range, for the same wrong reason |
| 28. 81 cells in [12.45, 12.80] (the firewall reading) | 75% | **true**: 12.6624 ± 0.0044 (reading predicted 12.62) |

## Block 10 (06:42 UTC; before any `cpath` run: the coins under death paths)

30. 63 cells, 300 deaths, chain L = 5: the largest |mean z| of a coin layer's density at any j = 0 … 8 before the boom
    is below 0.5: **60%**. The information in the coin densities (sum over j = 0 … 8 of mean z² / 2, both coin layers)
    is below 0.5 nats, i.e. a uniform tilt of the coins could raise the death rate by less than a factor 1.6: **70%**.
| 29. 90 cells below the 81-cell value / within 0.15 of it | 70% / 70% | **true / true**: 12.5941 ± 0.0035, −0.068 ± 0.006 |

## Block 11 (06:43 UTC; before any run of the 16-clone bust ladder, `ffslook … 16 19` on the 84-cell tube)

31. The predecessor's proposed ladder (coordinate = 16 − number of 16 clones whose face falls to ≤ 19 cells within 6
    generations; levels 15, 12, 9, 6, 3, 0, death) on (1,12),(0,28), chain L = 5: its estimate within 2 errors of gump's
    17.3175: **85%**. Its variance gain per basin generation below the cap of Result 6 at its first level (131–139):
    **97%**; above 10: 40%. Its gain per step computed (each basin and trial generation costs 97 steps) below 1.4 (the
    cap): **95%**; below 0.5: **65%**.
| 17. splitting gain above 8 at 96 cells | 45% (with 108) | **false** at 96: 4.1 nominal, from four replications of an estimate 0.43 ± 0.13 above gump |
| 4. (block 1) the 96-cell tube anchor within 0.03 | 55% | **false**: +0.433 ± 0.131 |

## Block 12 (07:08 UTC; before the reruns that follow the queue)

32. The 96-cell tube by `ffsphi` again, seed 51, twelve replications, same settings: mean ln τ within 2 of its own
    errors of gump's 19.7405: **70%**; above 19.90: 25%. Pooled with the first four, the excess over gump below 0.15:
    65%.
33. `qperturb` on the 84-cell tube's death paths (layer-4 bias 0.4153): the redraw ratio at j = 3 below its 63-cell
    value 0.048 (the hidden layers carry more at the larger face): **60%**; the flip-one ratio at j = 3 below 0.82:
    55%.

## Block 13 (07:33 UTC; the 108-cell replications so far read 22.81, 22.53, 22.52 against gump's 22.1557)

34. The 84-cell tube by `ffsphi` with the settings of the 96- and 108-cell rows (PHIA 12, PHI0 9, M 200,000, eight
    replications, seed 61): within 2 of its errors of 17.3175: **75%** (i.e. the settings are not what lifts the 96-
    and 108-cell rows).
(Item 32 is run with eight replications instead of twelve, for time.)
| 17. gain above 8 at 96 and above 15 at 108 / below 100 at 108 | 45% / 85% | **false** (4.1 at 96; 10.9 nominal at 108) / **true** (10.9, four replications, untrustworthy) |
| 4. (block 1) the 108-cell tube anchor within 0.03 | 55% | **false**: +0.299 ± 0.178 |
| 30. coin layers: largest \|mean z\| below 0.5 / information below 0.5 nats | 60% / 70% | **true / true**: 0.099 (error 0.032); 0.018 nats (noise 0.009) |
| 34. 84-cell tube with the 96-cell settings within 2 errors of 17.3175 | 75% | **true**, at the edge: 17.408 ± 0.046 (+1.96 errors) |

## Block 14 (07:59 UTC; is the splitting estimator biased when a replication holds few deaths' worth of exposure?)

35. 63 cells, `ffsphi` PHIA 7, PHI0 4, DPHI 0.5, M 20,000, 400 replications, against the chain's plain running
    13.1564 ± 0.0130. With G0 = 5,000 (a replication's basin ≈ 5 deaths' worth, like the 96-cell row): mean ln τ̂ minus
    13.156 in [−0.05, +0.10]: **70%**; ln of the mean rate within ± 0.05 of it: **80%**. With G0 = 1,000 (≈ 1 death's
    worth, like the 108-cell row): mean ln τ̂ above 13.156 by more than 0.10: **50%**.
| 35. G0 = 5,000: mean ln τ̂ − 13.156 in [−0.05, +0.10] / ln of mean rate within ± 0.05 | 70% / 80% | **true** (+0.091 ± 0.024, at the edge) / **true** (+0.015 ± 0.022) |
| 35. G0 = 1,000: mean ln τ̂ above by more than 0.10 | 50% | **true**: +0.46 ± 0.06 (ln of mean rate +0.017 ± 0.042) |
| 26. 96 cells: population and Φ caps ≤ 3.5 / 16-clone death share in [3, 6] / exact committor at e^−8 below 61 | 80% / 75% / 65% | **true** (3.4 ± 0.4) / **true** (4.3 ± 0.4) / **false** (78 ± 18) |
| 27. 96 cells: median middle generations = 3 / median largest rise ≥ 4.74 / median ln q at j = +2 below −4.70 | 60% / 55% / 55% | **true** (3) / **true** (5.07) / **true** (−5.82) |

## Block 15 (08:09 UTC; second seeds of the q-paths: 84-cell tube seed 214, 150 deaths; 96-cell tube seed 215, 100 deaths)

36. For each of the population/Φ cap, the one-clone and 16-clone bust caps and the 16-clone death-share cap, the second
    seed's value lies within 1.5 combined (bootstrap or clone-set) errors of the first seed's: **80%** for each row, all
    rows at both sizes: 40%. Median generations in middle values = 3 for both seeds: 70%.
| 36. 84 cells, second seed within 1.5 combined errors, row by row | 80% each | population/Φ 2.8 vs 2.8 **true**; one clone 22.6 vs 22.5 **true**; death share 4.2 vs 4.3 **true**; 16-clone bust 270 ± 68 vs 135 ± 60: 1.50 errors, **at the edge**; exact committor e^−8 84 ± 14 vs 61 ± 11 **true** (1.3) |
| 36. median middle generations = 3 for both seeds (84 cells) | 70% | **true** (3 and 3) |

## Block 16 (08:23 UTC; twelve more replications each of the 84-cell L-test, seeds 23 (L = 4) and 24 (L = 5))

37. Pooled over 24 replications each: four layers minus five on (1,4),(0,28) in [+0.03, +0.13]: **70%**; four layers
    minus gump's 17.5387 above +0.04: **75%**; five layers within ± 0.04 of 17.5387: **75%**.
| 32. 96-cell rerun within 2 own errors of 19.7405 / above 19.90 / pooled excess below 0.15 | 70% / 25% / 65% | **true** (19.872 ± 0.102) / **false** / **false** (+0.19 ± 0.08 by the ln of the mean rate, +0.23 by mean ln τ̂) |
| 33. 84 cells: redraw ratio at j = 3 below 0.048 / flip-one ratio at j = 3 below 0.82 | 60% / 55% | **true** (0.032) / **false** (0.97 ± 0.05) |

## Block 17 (08:28 UTC; before `qperturb.py` on the 96-cell tube's 100 death paths, layer-4 bias 0.4153)

38. Redraw ratio at j = 2 (the state that fixes the boom) below its 84-cell value 0.050: **55%**; below the 63-cell
    0.12: **85%**.

## Block 18 (08:47 UTC; eight more replications of the 96-cell splitting row, seed 71, same settings)

39. All twenty replications pooled by the ln of the mean rate within two of their errors of gump's 19.7405: **60%**;
    the eight new ones' mean ln τ̂ below 19.90: 55%.
| 37. 84 cells, 24 replications each: L4 − L5 in [+0.03, +0.13] / L4 − gump above +0.04 / L5 within ± 0.04 of gump | 70% / 75% / 75% | **true** (+0.093 ± 0.038) / **true** (+0.086 ± 0.029) / **true** (−0.007 ± 0.025) |
| 38. 96 cells: redraw ratio at j = 2 below 0.050 / below 0.12 | 55% / 85% | **true** (0.024) / **true** |
| 36. 96 cells, second seed within 1.5 combined errors, row by row | 80% each | population/Φ 3.5 vs 3.4, one clone 32 vs 27, death share 4.3 vs 4.3, 16-clone bust 390 ± 200 vs 235 ± 108, exact e^−8 70 vs 78: **all true** |
| 36. all rows at both sizes | 40% | **true**, with the 84-cell bust row exactly at the edge (1.50) |

## Block 19 (09:18 UTC; `qperturb.py` on the second 96-cell seed, 215)

40. Redraw ratio at j = 2 in [0.012, 0.05] (seed 213: 0.024): **75%**.
| 40. second 96-cell seed: redraw ratio at j = 2 in [0.012, 0.05] | 75% | **true**: 0.030 |

## Block 20 (09:19 UTC; eight more 96-cell splitting replications, seed 81, alongside seed 71)

41. All twenty-eight replications pooled by the ln of the mean rate: within two errors of 19.7405: **55%**; within
    two errors of the chain's plain running 19.675 ± 0.071: **65%**.
| 39. twenty replications (seeds 41, 51, 71) within two errors of 19.7405 / seed 71's mean ln τ̂ below 19.90 | 60% / 55% | **true** (19.828 ± 0.058, 1.5 errors) / **true** (19.706) |
| 41. 28 replications within two errors of 19.7405 / of the chain's 19.675 ± 0.071 | 55% / 65% | **true** at the edge (+0.094 ± 0.048, 1.96) / **true** (+0.16 ± 0.09, 1.9) |

## Block 21 (09:46 UTC; a third batch of the 84-cell L-test, twelve replications each, seeds 25 (L = 4) and 26 (L = 5))

42. Pooled over 36 replications each: four layers minus gump's 17.5387 in [+0.05, +0.12]: **75%**; five layers within
    ± 0.03 of it: **75%**.
| 42. 36 replications each: four layers minus gump in [+0.05, +0.12] / five layers within ± 0.03 | 75% / 75% | **true** (+0.115 ± 0.025; +0.104 by the ln of the mean rate) / **true** (−0.016 ± 0.024) |

Record of this session (blocks 7–21 and the predecessor's items it scored): about 50 statements true, 14 false, forecast 19
void. The misses that mattered: I expected the fate to be sealed early (16), the exact committor's cap to fall with
the face (26), and the first 96-cell row's excess to vanish on rerun (32, partly).

## Block 22 (10:20 UTC; a fourth L-test batch at 84 cells, seeds 27 (L = 4) and 28 (L = 5), read at 10:55 whatever its length)

43. Pooled with the 36 replications each: four layers minus gump in [+0.07, +0.14]: **70%**; four minus five above
    +0.073 (the 63-cell difference) by more than one error: **50%**.
| 43. 48 replications each: four layers minus gump in [+0.07, +0.14] / four minus five above +0.073 by more than one error | 70% / 50% | **true** (+0.122 ± 0.022) / **true** (+0.138 ± 0.030, 1.9 errors above) |
