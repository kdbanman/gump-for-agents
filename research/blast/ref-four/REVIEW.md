# Review of research/blast/four (commit 416014e): why four layers, and why a cliff

Referee `ref-four`, 2026-12-02. INTERIM (07:05 UTC): rows still running (second seeds, `only1/2/5/6`, `E13/E23`,
63 cells); this file is rewritten when they finish.

## In brief

1. **The numbers reproduce** [measured, my program, my seeds]: the single-coin-layer costs at layers 3 and 4,
   `E24`, `A4`, `E24 − A4` (+0.019 ± 0.005), `U3del1 > U3`, `U3del2 < U3`, the face's answer to one cell at first
   arrival (−0.1056, −0.0847, +0.0330, +0.0029), and δ on every link: all within 1.8 σ of theirs.
2. **"Texture is worth nothing" does not reproduce on the first seeds** [measured]: my 64-generation-old image costs
   +0.178 ± 0.006 against my coins' +0.206 ± 0.006 (difference +0.028 ± 0.008); theirs +0.005 ± 0.007. In every
   image row the image is the perturbed chain's own layer 3, at density 0.423, not gump's 0.4145 that the coins
   have. More seeds and coins at 0.423 (`U3hi`) are running.
3. **The cliff in the face's answer (claim 4) is a count of walks in a small hull** [proved + measured]. At R = 9
   only 3 of the 9 core cells of layer 4 lie at the tip of any face cell's two-generation cone; the other 6 are
   exactly invisible at t = 2 (their answer is 0.00000 in my run, as `two_steps_tip` and the hull require). Two-step
   walks from the face: 36 into the core of layer 3, 3 into the core of layer 4: ratio 12, the published 11.7.
   Per walk the answer is the same: +0.00825 (layer 3, four walks per cell) and +0.00871 ± 0.00017 (a layer-4 tip,
   one walk). The README compares a product of mean answers for ONE walk (+0.0072) with an average over nine cells of
   which six have no walk (+0.0028); per tip cell the measured value is +0.0087, and the "factor 12 where the
   products give 3.3" is 3.8 per reachable cell.
4. **The coin costs of layer 4 do not go through that tip** [measured, first seeds]: coins at the 3 tip cells cost
   +0.002 ± 0.004, at the 6 others +0.011 ± 0.004. At R = 9, 33 of the 42 core cells are in layer 3 of another face.
   The README's account of layer 4 (one far link into the face's support, worth +0.027) is not what carries its cost
   at 45 cells.
5. **"In step" is measured but does no work for "three"** [measured]: δ > 0 on every link, reproduced to 1%; it is
   the same at every depth (edge links 0.0100–0.0103 from depth 2 to 6, far and corner links 0.0071–0.0074), and
   δ ≈ 0.1 × Corr(x_q, S) on every bulk link: the ordinary positive equal-time correlation of a cell with the rest of
   its reader's neighbourhood. Layer 4 is exactly as "in step" with layer 2 as layer 3 is with layer 1.
6. **"Four layers by a near-cancellation"** [measured + arithmetic]: the excess of the d = 4 chain per layer-4 coin
   cell is the same, within errors, at the 45-cell hull, the 63-cell hull and the 63-cell wrapped face (≈ 0.001 per
   cell, χ² 2.8 on 2); the agent's own growth forecast (+0.0005 per core cell) misses the wrapped face by 3.9 σ.
   "Four layers" at 45 cells is a small number in a small hull, not an identity and not shown to be a cancellation.

(Sections below: the table, the defects with commands, the reading, Lean, forecasts, not checked.)

## The table (interim; `python3 research/blast/ref-four/collect.py` → `data/table.txt`)

Δ = ln τ − gump's, 45-cell face; mine against gump 9.8192 ± 0.0020 (my 3 × 10⁶-generation row pooled with rd.c's
three R = 9 rows, which rf reproduces bit for bit); theirs against their 9.8173 ± 0.0020.

```
gump reference: pooled 9.8192 ± 0.0020 (239973 deaths); rd.c's three rows 9.8193 ± 0.0025; my row(s) 9.8190 ± 0.0036 (3M gen.)
row                 theirs             mine  diff/σ  gens   ln τ
only3      +0.1850 ± 0.0050  +0.1764 ± 0.0040   -1.35   4.0M 9.9956 ± 0.0034  (1 seed)
only4      +0.0114 ± 0.0028  +0.0072 ± 0.0037   -0.91   4.0M 9.8264 ± 0.0031  (1 seed)
A4         +0.0046 ± 0.0028  +0.0044 ± 0.0041   -0.04   3.0M 9.8236 ± 0.0036  (1 seed)
E24        +0.0271 ± 0.0028  +0.0237 ± 0.0042   -0.68   3.0M 9.8429 ± 0.0037  (1 seed)
U3         +0.1970 ± 0.0050  +0.2065 ± 0.0060   +1.22   1.5M 10.0257 ± 0.0056  (1 seed)
U3del1     +0.2850 ± 0.0050  +0.2761 ± 0.0062   -1.11   1.5M 10.0954 ± 0.0058  (1 seed)
U3del2     +0.1410 ± 0.0050  +0.1378 ± 0.0058   -0.41   1.5M 9.9571 ± 0.0055  (1 seed)
U3del64    +0.1920 ± 0.0050  +0.1783 ± 0.0059   -1.77   1.5M 9.9975 ± 0.0056  (1 seed)

E24 − A4: mine +0.0193 ± 0.0051 (+3.8 σ from 0); theirs +0.0225 ± 0.004
E24 − only4: mine +0.0165 ± 0.0048 (+3.4 σ from 0); theirs +0.0157 ± 0.004
only4 − A4: mine +0.0028 ± 0.0048 (+0.6 σ from 0); theirs +0.0068 ± 0.004
U3del1 − U3: mine +0.0696 ± 0.0081 (+8.6 σ from 0); theirs +0.088 ± 0.007
U3 − U3del2: mine +0.0687 ± 0.0079 (+8.7 σ from 0); theirs +0.056 ± 0.007
U3 − U3del64: mine +0.0282 ± 0.0079 (+3.6 σ from 0); theirs +0.005 ± 0.007
only3 − only4: mine +0.1692 ± 0.0046 (+36.5 σ from 0); theirs +0.174 ± 0.006
only3 / only4 = 24.6 (1σ range 15.8 .. 52.8); theirs 16 ± 4
```
