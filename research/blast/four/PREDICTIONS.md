# research/blast/four: forecasts, committed before the rows they concern are looked at

Δ = ln τ of the watched 45-cell face (R = 9) minus gump's, same program and estimator. "Core of layer j" = cells at
depth j under the watched face and ≥ 3 under the other seven (3, 3, 9, 9, 9, 9 cells for j = 1 … 6). Known before:
coins at depth ≥ d in the core (column A of density's skin table) give +0.564, +0.342, +0.169, +0.004 for d = 1 … 4.

## Block 1 (written 04:21 UTC 2026-12-02, before any row of `ec.c` beyond two 100,000-generation timing runs: gump,
and "0-99:3-99" with a delay of one generation, which read +0.32 ± 0.03)

1. **Only the core of layer j is coins** (every reader sees a fresh coin there; deeper layers real):
   Δ(1) > Δ(2) > Δ(3) > +0.03 and |Δ(j)| < 0.02 for j = 4, 5, 6: **70%**. Guess: +0.30, +0.20, +0.15, 0.00.
2. **Only layers 0–2 see coins at layer 3** ("0-2:3-3"; layer 3 itself and everything deeper real and reading real
   cells): Δ ≥ +0.10: **65%**.
3. Edge split of the d = 3 chain: layer 2's two reads of layer 3 alone ("2-2:3-3") give a larger Δ than layer 1's
   one read of layer 3 alone ("1-1:3-3"): **55%**. Layer 2's read of layer 4 alone ("2-2:4-4"): |Δ| < 0.02: **80%**.
4. **Delay without loss of structure**: layers 0–2 see the core of layers ≥ 3 as it really was g generations ago
   ("0-2:3-99", source 1). Δ(g = 64) ≥ the same edges' Δ with coins (response to the present matters, texture does
   not rescue): **65%**. Δ(g = 64) < +0.05 (texture is what coins lack): **20%**. Δ rises monotonically in g and is
   past half its g = 64 value at g = 2: **60%**.
5. At a long delay, the image with gump's spatial law but no continuity in time (source 2), the image with each
   cell's own history but the cells shifted against one another (source 3), the image from another hull (source 4)
   and coins all give Δ within 0.05 of one another: **50%**.

## Block 2 (written 04:36 UTC, after batch 1 except its last row (the other-hull image); before any row of batch 2)

Batch 1 said: only layer j coins +0.368, +0.231, +0.189, +0.014, +0.007, +0.018 (± 0.007) for j = 1 … 6; layers 0–2
seeing coins at layer 3 +0.203; layer 1's one read of layer 3 alone +0.099, layer 2's two reads alone +0.172, layer 2's
read of layer 4 alone +0.035 ± 0.006; layers 0–2 seeing layers ≥ 3 as they were g generations ago: +0.289, +0.145,
+0.195, +0.187, +0.197, +0.196, +0.199 for g = 1, 2, 4, 8, 16, 64, 128 (coins: +0.201).
Reading to be tested ("echo"): a cell c of the face's support (layers 1, 2) needs each neighbour q to answer c's own
state two generations later (the closed walk c → q → c); a coin or a stale image cuts that walk; walks through cells
the face does not read cost nothing.

6. Layer 2's read of layer 4 alone ("2-2:4-4"), repeated at 8 × 10⁶ generations on another seed: Δ ≥ +0.02: **60%**.
7. Layer 3's two reads of layer 4 alone ("3-3:4-4"; layer 2 sees the real layer 4): |Δ| < 0.015: **45%**; Δ < −0.015
   (it compensates item 6 inside the d = 4 chain): **40%**.
8. **The echo cut from the other side.** The core cells of layer 3 read coins in place of their layer-1 neighbour
   ("3-3:1-1:0:3", per-cell coin densities), layer 1 reads the real layer 3: Δ within ± 0.035 of +0.099: **60%**;
   Δ < +0.03 (no echo: a real, synchronised layer 3 is enough): **25%**. The same for layer 2 ("3-3:2-2:0:3"): within
   ± 0.05 of +0.172: **55%**; < +0.05: **25%**. Both sides cut at once ("0-2:3-3" and "3-3:1-2:0:3"): within ± 0.04 of
   +0.203 (a walk cut twice costs no more): **55%**.
9. Delay 3 ("0-2:3-99", source 1): Δ ≥ coins' + 0.02 (odd delays are worse than coins): **60%**. Delays 5 and 6 both
   within ± 0.02 of coins': **75%**.

## Block 3 (written 04:52 UTC; seen from batch 2 so far: "2-2:4-4" pooled +0.027 ± 0.003, "3-3:4-4" +0.016 ± 0.003,
"3-3:1-1:0:3" +0.0275 ± 0.004; not yet seen: "3-3:2-2:0:3", both sides, delays 3, 5, 6, the 8 × 10⁶ rows of only-4 and d = 4)

10. **When the coupling is used.** Layers 0–2 see coins at layer 3 only while the watched face has ≤ 15 live cells
    (about a tenth of the time), gump otherwise: Δ ≥ +0.10 (half of the unconditional +0.199): **55%**; larger than
    with the complementary window (≥ 16 cells): **65%**. Window ≤ 10 cells (under 1% of the time): Δ ≥ +0.05: **50%**.
11. Layer 1's two reads of layer 2 alone ("1-1:2-2", 6 reads of 3 cells): Δ ≥ +0.10: **60%**. The face's reads of
    layer 1 alone ("0-0:1-1", 6 reads) give more than its reads of layer 2 alone ("0-0:2-2", 3 reads): **75%**.
12. The core of layer 3 hears neither layer 1 nor layer 2 ("3-3:1-2:0:3"), everybody hears it: Δ ≥ +0.10: **50%**.
13. Link correlations in gump (`NZD_XC`): the equal-time correlation of a cell with a neighbour one layer down (edge-
    sharing) is positive and at least twice that with its neighbour two layers down (corner-touching): **60%**;
    the lag-one correlation along both kinds of link is negative in both directions: **70%**.

## Block 4 (written 04:56 UTC; seen: "3-3:2-2:0:3" +0.091 ± 0.004, both sides +0.224 ± 0.004; not seen: batch 3)

Reading to be tested ("in step"): a coin or a stale cell q costs the face only through the readers c that the face
itself reads (layers 1, 2), and by what those readers lose: the dependence of q on the rest of c's neighbourhood.
Measured in gump alone by δ(c ← q) = Σ_{x,S} P(x, S) [ρ_q − P(x_q = 1 | x, S)] [f(x, S + 1) − f(x, S)] (S = live
cells among c's other neighbours, f the rule): the change in c's chance to be alive next generation when q is
replaced by an independent coin (`NZD_JT`). Claim: Δ of a set of reads ≈ K(layer of the reader) × Σ δ lost.

14. In gump δ > 0 on each of the links 1←2, 1←3, 2←3, 2←4, 3←4, 3←5: **75%**.
15. δ(2←3, per read) / δ(2←4) lies in [2.0, 4.6] (the claim's value: Δ("2-2:3-3") / (2 Δ("2-2:4-4")) = 3.1): **50%**.
16. The row "1-1:2-2" (6 reads; run in batch 3, not looked at before this number is written into the README from
    the δ's): within ± 35% of Δ("1-1:3-3") × 6 δ(1←2) / (9 δ(1←3)): **45%**.
17. In the chain where the core of layer 3 does not hear layer 2 ("3-3:2-2:0:3"), δ(2←3) is between 0.3 and 0.75 of
    gump's: **55%**.

## Block 5 (written 04:58 UTC, before any run of the joint-law diagnostic `NZD_JT`)

Seen: layers 0–2 seeing layers ≥ 3 as they were g generations ago give Δ(g) = +0.285, +0.141, +0.202, +0.191, +0.192
for g = 1 … 5, coins +0.197. If the "in step" reading of block 4 is right, a stale read costs
Δ(g) = Δ(coins) × (1 − r_g), r_g = δ_g / δ_0, where δ_g is δ of block 4 computed IN GUMP with x_q(t − g) in place of
x_q(t) (what a reader of the stale image keeps of the dependence, to first order), averaged over the reads with the
weights 0.36 (1←3) and 0.64 (2←3) of the rows "1-1:3-3" and "2-2:3-3". The rows say r_1 = −0.45, r_2 = +0.28,
r_3 = −0.03, r_4 = +0.03.

18. Signs in gump: r_1 < 0 < r_2: **80%**. r_1 in [−0.65, −0.25]: **50%**. r_2 in [+0.13, +0.43]: **50%**.
    |r_3| and |r_4| both ≤ 0.10: **60%**.

## Block 6 (written 05:03 UTC, before batch 5)

19. The core of layer 3 hears ONLY layers 1 and 2 (it reads coins at every neighbour in layers 3, 4, 5:
    "3-3:3-5:0:3") while everybody reads it as it is: Δ smaller than when it hears everything except layers 1 and 2
    ("3-3:1-2:0:3", batch 3): **60%**; Δ ≤ +0.08: **55%**.

## Block 7 (written 05:04 UTC, before any 63-cell row of this directory)

20. 63 cells (R = 11), layers 0–2 see the core of layers ≥ 3 as coins, and as it really was 64 generations ago
    (8 × 10⁶ generations each, against gump's 13.633): the two Δ differ by less than 0.05: **80%**; both lie in
    [+0.25, +0.45] (column A's d = 3 there is +0.295 ± 0.023 and +0.311 ± 0.024): **70%**.

## Block 8 (written 05:11 UTC): the 2D relative, before any of its coin rows (seen: one reference run, 200,000
generations, no coins: ln τ 9.154 ± 0.010 at edge length 20, row densities 0.576, 0.507, 0.453, 0.467, 0.474, 0.471)

Seen in gump so far: one coin layer costs +0.364, +0.227, +0.185, +0.0114, +0.003 at depths 1 … 5; a coin's cost goes
with the reads of it BY the cells the face reads (layers 1, 2) and with how much it hears them; the first-order measure
δ is nearly the same on every link (0.010 edge-sharing, 0.007 corner), so what falls off with depth is not the links
but the number of them that end on the face's support: three for a cell of layer 3 (one to layer 1, two to layer 2),
one for layer 4, none for layer 5. Reading ("second order in the links to the support"): the cost of a coin cell goes
like (Σ over its links into the support of the importance of the cell at the other end)²: gump (I₁ + 2 I₂)² : I₂²
with I₁ / I₂ ≈ 1.6, i.e. 13 : 1 (measured 16 ± 4).

The relative (B34/S234 on the range-2 cross): an edge cell reads one cell of row 1 and one of row 2; a cell of row 3
has TWO links into the support (rows 1 and 2), a cell of row 4 ONE (row 2), row 5 none; all its vertical links lie in
triangles. The same reading gives (I₁ + I₂)² : I₂², about 4 : 1 if the two rows matter alike.

21. Coins lengthen the relative's edge life at d = 1, 2, 3 (rows ≥ d coins at their own mean density): **80%**.
22. One coin row: cost(row 3) / cost(row 4) in [2.5, 9]: **60%**; above 9 (as sharp as gump's 16 or sharper: the
    reading fails): **25%**; below 2.5: **15%**.
23. The chain: Δ(rows ≥ 4 coins) ≥ 8% of Δ(rows ≥ 3 coins) (gump: 2.8%, +0.0046 of +0.164): **60%**.
24. Row 5 alone costs less than a quarter of row 4 alone: **60%**.

## Block 9 (written 05:12 UTC; seen: a 30,000-generation test of the diagnostics `NZD_JT`, `NZD_XC` on gump, and the
row with coins at layer 3 seen only while the face has ≤ 15 cells: +0.1245 ± 0.004)

The test run's δ: positive on every link, 0.0101 (2←3), 0.0074 (1←3, 2←4); with the read cell as it was g generations
ago, as a share of g = 0: far links (1←3) −0.04, +0.50, +0.20, +0.11 at g = 1 … 4; edge-sharing links (2←3) −0.57,
+0.21, +0.04, 0.00. Reason for the difference [proved part]: no member of a cell's neighbourhood is adjacent to its
far cell (`far_shares_none`), so a far cell one generation late cannot have acted on anything the reader counts.
Derived numbers, not yet measured (Δ(coins) × (1 − share)):

25. Layer 1 reads layer 3 one generation late ("1-1:3-3", source 1, delay 1): Δ = +0.098 (its coin value +0.095);
    within ± 0.02: **60%**. Two generations late: +0.048; within ± 0.02: **50%**.
26. Layer 2 reads layer 3 one generation late ("2-2:3-3", delay 1): Δ = +0.263 (coins +0.168); within ± 0.04:
    **50%**; at least 0.05 above its coin value: **75%**. Two generations late: +0.133; within ± 0.025: **50%**.

Addendum to item 16 (05:13 UTC, the row "1-1:2-2" not yet read): with the test run's δ(1←2) = 0.01131 and
δ(1←3) = 0.00743, the number is 0.095 × 6 × 0.01131 / (9 × 0.00743) = **+0.096**; the window ± 35% is [+0.063, +0.130].

## Block 10 (written 05:17 UTC, before any `NZD_PROP` row): how much the face cares about the STATE of a cell

Each core cell of layer j is, with probability 0.02 per generation, set alive (rows `propA`j) or set dead (`propD`j);
no coin is read by anybody. Cores: 3, 3, 9, 9, 9 cells for j = 1 … 5.

27. Set alive lengthens the watched face's life and set dead shortens it, at layer 1 and at layer 2 (four signs):
    **60%**.
28. The mean of |Δ| over the two modes, per cell: layer 3 below 40% of layer 2: **65%**; layer 4 below 40% of layer
    3: **55%**; layer 5 not distinguishable from zero (|Δ| < 0.012 in both modes): **70%**.

Addendum to block 10 (05:22 UTC; no `NZD_PROP` row run yet). A derivation found after the block was written
(`answer.py` on the 30,000-generation test of the diagnostics): with A(j ← k) = P(c dead, S = 3) + P(c alive, S = 2) −
P(S = 5), the rule's exact mean answer of a layer-j cell to one more live neighbour in layer k under gump's joint law
(≈ −0.08 in every layer but the face, where it is −0.05 … −0.08 over all time and +0.08 … +0.12 while the face has
≤ 15 cells), the importance of the STATE of a layer-k cell for the face, summed over all walks to the face
(I = a + B I), is, relative to layer 2:  +1.38 : 1 : −0.21 : −0.041 : +0.017 : +0.001 for layers 1 … 6 with the
all-time coefficients and +4.85 : 1 : −0.22 : −0.033 : +0.017 : 0.000 with those of the low face; the overall sign
is negative over all time (a live support cell crowds the face) and positive while the face is low.

29. Signs of the forcing rows: set alive at layer 1 lengthens the life, set alive at layer 3 SHORTENS it, and set
    dead does the reverse at both (four signs; the low-face regime decides the lifetime): **55%**.
30. Per cell, |Δ| of layer 4 is below a quarter of layer 3's (both modes averaged): **65%**.

## Block 8b (written 05:27 UTC, still before any coin row of the 2D relative; block 8 stands as written and is
scored as written)

The importance sum of the addendum to block 10, computed for the relative from its own joint law without coins
(`TOY_JT=1 toy4 20 16 77 150000 -`, `python3 research/blast/four/toyanswer.py data/toy_jt_nocoins_s77.txt`):
relative to row 2, rows 1 … 6:  +0.73 : 1 : −0.129 : −0.075 : +0.016 : +0.005  (gump: +1.38 : 1 : −0.21 : −0.041 :
+0.017 : +0.001; gump's measured cost of one coin layer per cell: 1.60 : 1 : 0.27 : 0.017 : 0.004 ± 0.007).
If a coin row costs in proportion to |importance|, the relative has NO cliff between rows 3 and 4 (1.7 : 1) and
has it between rows 4 and 5 (4.7 : 1), one row deeper than gump; and its row 2 matters more than its row 1.

22b. cost(row 3) / cost(row 4) in [1.2, 4]: **60%**.
24b. cost(row 4) / cost(row 5) ≥ 3: **55%**.
31. Row 2 alone costs more than row 1 alone (gump: layer 1 costs 1.6 times layer 2): **60%**.
32. Δ(rows ≥ 4 coins) ≥ 25% of Δ(rows ≥ 3 coins): **55%**.

## Block 11 (written 05:33 UTC; seen: a 20,000-generation test of `NZD_DAMAGE` at layer 1 only: the face's population
one generation after a layer-1 cell is made alive rather than dead changes by −0.103 ± 0.002 over all time and by
+0.250 ± 0.005 while the face has ≤ 15 cells; the products below give −0.106 and +0.248)

The face's answer to the flip of ONE cell of layer k, at the first generation the flip can reach it (1, 1, 2, 2, 3
generations for k = 1 … 5; the tip of the cone, S3), predicted as the sum over the shortest walks of the products of
the mean answers A of `answer.py` (4 walks from layer 3, 1 from layer 4):
all time: −0.106, −0.085, **+0.0237**, **+0.0072** for k = 1 … 4; face ≤ 15 cells: +0.248, +0.082, −0.020, −0.0062.

33. All eight signs as predicted (layers 1–4, both regimes): **70%**.
34. Layer 3 over all time within ± 30% of +0.0237: **55%**; layer 4 within ± 40% of +0.0072: **50%**; their ratio
    (prediction 3.3) in [2, 5.5]: **60%**.

## Scores (05:45 UTC; the rows are in `README.md`; times written in the blocks run a few minutes ahead of the clock,
the order of the commits is the record)

| item | forecast | outcome |
|---|---|---|
| 1 | 70% | **true**: +0.364, +0.227, +0.185; +0.011, +0.003, +0.014 |
| 2 | 65% | **true**: +0.199 |
| 3a, 3b | 55%, 80% | **true** (+0.168 against +0.095); **false** (+0.027 ± 0.003) |
| 4a, 4b, 4c | 65%, 20%, 60% | **false** by 0.6 σ (+0.192 against +0.197: equal); **false**; **false** (+0.285, +0.141, +0.202: not monotone) |
| 5 | 50% | **true** |
| 6 | 60% | **true**: +0.026 ± 0.002 on the repeat |
| 7a, 7b | 45%, 40% | **false** (+0.016 ± 0.003); **false** |
| 8 | 60%, 25%; 55%, 25%; 55% | **false**, **true** (+0.0275); **false**, **false** (+0.091); **true** (+0.224) |
| 9a, 9b | 60%, 75% | **false** (+0.202 against +0.197); **true** |
| 10a, 10b, 10c | 55%, 65%, 50% | **true** (+0.1245); **true** (+0.083 in the other window); not run |
| 11a, 11b | 60%, 75% | **true** (+0.122); not run |
| 12 | 50% | **false**: +0.0925 |
| 13a, 13b | 60%, 70% | **false** (edge-sharing +0.018 … +0.035, far NEGATIVE, −0.02 … −0.03); **true** |
| 14 | 75% | **true** |
| 15 | 50% | **false**: 1.36 |
| 16 | 45% | **true**: +0.122 against +0.096 |
| 17 | 55% | **true**: 0.50 |
| 18 | 80%, 50%, 50%, 60% | **true**, **true** (−0.34), **true** (+0.33), **false** (r₃ = 0.11); but see 25, 26: per link the measure fails at a lag of one |
| 19 | 60%, 55% | **false**, **false**: +0.142 against +0.0925 |
| 20 | | not run |
| 21 | 80% | true at d = 3 (+0.100); d = 1, 2 not run |
| 22 | 60% / 25% / 15% | the 15% branch: the ratio is 1.47 |
| 22b | 60% | **true** |
| 23, 32 | 60%, 55% | **true**, **true**: 66% |
| 24, 24b | 60%, 55% | **true**, **true**: row 5 = 0.17 of row 4 |
| 25a, 25b | 60%, 50% | **false** (+0.173 against +0.098); **true** (+0.0615 against +0.048) |
| 26a, 26b, 26c | 50%, 75%, 50% | **false** (+0.2175 against +0.263); **false** by 0.001 (+0.049 above its coin value); **true** (+0.128 against +0.133) |
| 27, 28, 30 | | not run (two of ten rows) |
| 29 | 55% | **false** as far as run: set alive at layer 1 +0.0435 ± 0.0067 (as forecast), at layer 3 +0.003 ± 0.007 (forecast: shortens) |
| 31 | 60% | **false**: row 1 costs 1.33 of row 2 |
| 33 | 70% | **false**: both signs wrong while the face is low (+0.044, +0.0015 against −0.020, −0.006) |
| 34a, 34b, 34c | 55%, 50%, 60% | **false** (+0.0328, 39% above); **false** (+0.0028, 61% below); **false** (ratio 11.7) |

Of the clauses scored in bold: 25 true, 25 false.
