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
