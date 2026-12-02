# ref-price: forecasts, committed before the results they forecast

## Block 1 (11:16 UTC, 2026-12-02): before any run of `hp.c` beyond 20,000-generation timing runs

Seen: the claims (price/README.md, ffs2/README.md A7) and their numbers; my timing runs (45 cells, 20,000 generations:
ln τ 9.84 ± 0.016; 63 cells, 10,000 generations: 42 deaths). Nothing below has been computed.

Claim set B (45 cells, floor = ffs2's N: depth ≥ 4 under face 0 and ≥ 3 under the other seven; ln τ of face 0).
1. Dead floor: ln τ within 0.05 of ffs2's 9.698: **70%**; below gump's 9.819 by more than 0.05: **80%**.
2. Dead floor: lanes that settle (real cells periodic with period ≤ 256) are fewer than 1% of ended lives: **65%**;
   the guard (settled lanes excluded) moves ln τ by less than 0.03: **70%**.
3. Full floor within 0.05 of 9.806: **70%**. Coins 0.2 within 0.05 of 9.768: **70%**. Coins 0.4157 within 0.03 of
   gump's 9.819: **75%**. Coins 0.6 and 0.8 within 0.05 of 9.819: **70%** each.
4. All six floors within 0.15 of 9.819: **70%**; the dead floor is the furthest from gump: **60%**.
5. 63 cells, dead floor, within 0.08 of ffs2's 13.382: **65%**; settled lanes there fewer than 1% of lives: **55%**.

Claim set A.
6. My gump hull runs: ln τ (8 faces pooled) within 0.02 of 9.819 at 45 cells: **90%**; within 0.03 of 13.633 at 63: **85%**.
7. The chain built from my own pair law at its own size (no fill), against my own empirical ln τ: within 0.02 at 63
   cells: **70%**; within 0.05 at 45 cells: **70%**. The exact boundary formula (REVIEW, claim 1) closes the gap to
   1e-6: **95%**.
8. Rule P at 63 cells from my 45-cell rows (rows ≤ 5 from 45 cells at equal population, rows 6 … 10 Cramér-scaled
   from 45, rows ≥ 11 from my 63-cell run): in [13.40, 13.60]: **60%**; below 13.633: **90%**. With rows ≤ 5 from the
   63-cell face itself (their variant): within 0.05 of their 13.507: **65%**.
9. Measuring the target's rows down to p_c costs, in face deaths of the target observed in the same run, more than
   10% of what the anchor's own death count is: (at 84 cells, their run with p_c = 11 saw 150 deaths): stated, not
   forecast. Forecast: a run just long enough to give row p_c = 11 its 2,000 counts at 84 cells sees ≥ 20 deaths: **60%**.

## Block 2 (11:20 UTC): a floor that really is everything under four layers, before it runs

Seen since block 1: gump at 45 cells (ln τ 9.817 ± 0.004, 8 faces), the dead floor of ffs2's N at 45 cells (9.711 ±
0.009, 2 settled lanes of 105,767 lives), and the cell counts: ffs2's N is 27 of 510 cells at 45 cells (96/876, 234/1386,
465/2064 at 63, 84, 108), while 312 cells lie at depth ≥ 4 under face 0.
Variant W (`HP_DO=0 HP_WATCH0=1`): floor = every cell at depth ≥ 4 under face 0 (312 cells), real = the four layers
under face 0 (198 cells); a life ends only when face 0 is empty.
10. W with a dead floor: ln τ below 9.0: **75%**; below 8.0: **50%**.
11. W with coins at 0.4157: within 0.15 of 9.819: **45%**; below 9.819: **70%**.
12. W with a full floor: below 9.0: **60%**.

## Block 3 (11:50 UTC): two more seeds of my 84-cell law (`g84b` seed 8402, `g84c` seed 8403), before they finish

Seen: `g84a` (seed 8401, 319 deaths): V = 0.2119 (84→108), own run ln τ 18.160 ± 0.056; their three seeds 0.2125,
0.2109, 0.2100 (pooled 0.2110).
13. V of my three seeds pooled (rows ≤ 5 from my 63-cell law), 84→108, within 0.002 of 0.2110: **65%**; above 0.2110: **60%**.
14. The seed scatter (sd of my three single-seed V) below 0.002: **60%**.
15. My pooled 84-cell ln τ (8 faces, three seeds) within 0.05 of 18.141: **80%**.

## Block 4 (12:06 UTC): the literal floor at 63 cells (every cell under four layers of face 0), before it runs

Seen: the literal floor at 45 cells (coins 0.4157: 9.793 ± 0.013 against 9.817; dead: chaos ends in ~10² generations).
16. 63 cells, literal floor, coins 0.4157: ln τ of face 0 within 0.05 of my gump 13.650: **55%**; below it: **65%**.
17. 63 cells, literal floor, dead: mean life under 1,000 generations and most exposure in settled lanes: **80%**.

## Block 5 (12:09 UTC): two more seeds of my 84-cell law (`g84d` 8404, `g84e` 8405), before they run

Seen: my three seeds 0.2119, 0.2136, 0.2127 (pooled 0.2130); theirs 0.2125, 0.2109, 0.2100 (pooled 0.2110).
18. My five seeds pooled: V(84→108) in [0.2115, 0.2135]: **70%**; above 0.2120: **60%**.
