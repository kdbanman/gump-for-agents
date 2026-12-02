# Review of research/blast/four (commit 416014e): why four layers, and why a cliff

Referee `ref-four`, 2026-12-02. INTERIM (07:25 UTC; second seeds, `U3hi`, `E24c/E24r` and the 63-cell rows are
running; the numbers below are replaced when they finish). Labels: [proved], [measured], [conjectured].

## In brief

1. **The numbers reproduce** [measured; my program, my seeds]: the single-coin-layer costs at layers 2–6, the d = 4
   chain, `E24`, `E24 − A4` (+0.019 ± 0.005), `U3del1 > U3`, `U3del2 < U3`, `E13`, `E23`, the face's answer to one
   cell at first arrival (−0.1056, −0.0847, +0.0330, +0.0029) and δ on every link, each within 1.8 σ of theirs;
   `only1` is 2.2 σ below theirs (second seed running).
2. **"Texture is worth nothing" (claim 2) is not reproduced on my first seeds** [measured]: my 64-generation-old image
   costs +0.178 ± 0.006, my coins +0.206 ± 0.006 (difference +0.028 ± 0.008; theirs +0.005 ± 0.007). The images in
   every such row are the perturbed chain's own layer 3, at density 0.423; the coins have gump's 0.4145.
3. **The cliff in the face's answer (claim 4) is a count of two-step walks in a small hull** [proved + measured].
   At R = 9 only 3 of the 9 core cells of layer 4 lie at the tip of any face cell's two-generation cone; the other 6
   are invisible at t = 2 (0.00000 in my run, as `two_steps_tip` and the hull require). Two-step walks from the face
   reach the core of layer 3 36 times and the core of layer 4 3 times: 12, the published 11.7. Per walk the answer is
   the same, +0.00825 (layer 3) and +0.00871 ± 0.00017 (a layer-4 tip). The README compares a product of mean answers
   for ONE walk (+0.0072) with an average over nine cells of which six have no walk (+0.0028); per tip cell the
   measured value is +0.0087 (+21% over the product; layer 3 is +39%), and "12 where the products give 3.3" is 3.8.
4. **The coin cost of layer 4 does not go through that tip** [measured, first seeds]: coins at the 3 tip cells cost
   +0.002 ± 0.004, at the 6 others +0.011 ± 0.004; coins in layer 6 alone, which is layer 3 of the OPPOSITE face, cost
   +0.009 ± 0.004 (theirs +0.014 ± 0.005). At R = 9, 36 of the 42 core cells are in layer 3 of some other face
   [exact]. The +0.01 of layer 4 at 45 cells is of the size of a coin layer under another face; it does not
   isolate the watched face's reading of layer 4, and the README's mechanism for it (one far link into the support,
   the tip of the cone) is contradicted on the first seeds.
5. **"In step" is measured, and does no work for "three"** [measured]: δ > 0 on every link, reproduced to 1%; the
   same at every depth (edge links 0.0100–0.0103 from depth 2 to 6; far and corner links 0.0071–0.0074) and
   δ = (0.093–0.101) × Corr(x_q, S) on every bulk link, i.e. the ordinary positive equal-time correlation of a cell
   with the rest of its reader's neighbourhood. Layer 4 is as "in step" with layer 2 (0.0074) as layer 3 with layer
   1 (0.0074).
6. **"Four layers by a near-cancellation" (claim 5)** [measured + arithmetic]: `E24 > A4` reproduces, but `E24` is a
   private coin, a different perturbation, not a part of `A4`; `only4 − A4` = +0.003 ± 0.005 (theirs +0.007 ± 0.004).
   The d = 4 excess per layer-4 coin cell is the same within errors at the 45-cell hull (mine), the 63-cell hull
   (four codes) and the 63-cell wrapped face, about 0.001 per cell (χ² 1.5 on 2); the agent's own forecast (+0.0005
   per core cell) misses the wrapped face by 3.9 σ. "Four layers" at 45 cells is a small number in a small hull,
   not exact and not shown to be a cancellation.
7. **Lean**: the four theorems check (`lake env lean`, no `sorry`), with the axioms the README states, and say what it
   says. The README's "The cause is reading [proved]" labels a causal reading as proved.

## Program

`rf.c` [measured]: written from `reference/oracle.py` and `research/blast/ref-density/rd.c` (geometry, step, RNG,
life protocol unchanged), not from `ec.c`/`nzd.c`. Gump mode equals the oracle bit for bit (R = 9, seeds 101, 202,
3 soups × 1,200 generations; `RF_NEGCTL=1` fails at generation 1) and rd.c's stored rows bit for bit (seed 9601,
500,000 generations: same exposure, deaths, maxage). Each replacement mode (full replacement of a core layer; reader
images of coins or of the state G generations back; the 3 central and the 6 other core cells of layer 4, as coins or
as images) equals a Python step written here, with negative controls that fail (`data/validate_300.txt`,
`data/validate_core_300.txt`). Two routes to the same chain agree bit for bit: rd.c's full replacement of core ≥ 4
(`full9_A_d4_s9604`), rf's, and rf's "every reader reads a coin image" (`data/rows/x*`); a delay-0 image is gump bit
for bit. `RF_DMG` leaves the run bit-identical and gives exact zeros inside the light cone.

```sh
S=research/scratch/blast/ref-four; gcc -O3 -march=native -o $S/rf research/blast/ref-four/rf.c -lm
python3 research/blast/ref-four/validate.py $S/rf 300; python3 research/blast/ref-four/validate.py $S/rf 300 core
```

`ec.c` read afterwards: its `only*` rows are `NZD_EDGE=0-99:j-j` (every reader reads a coin image), the same law as
my full replacement (bit-identical in rf); delays read the history pushed before each step, as mine; `M = 0` in
every row; `NZD_DAMAGE` picks one of the nine core cells uniformly per flip, so its layer-4 average includes the six
cells that cannot answer at t = 2. No defect found in the code for the rows I re-ran.

## The table (`python3 research/blast/ref-four/collect.py` → `data/table.txt`)

Δ = ln τ − gump's, 45-cell face; mine against gump 9.8192 ± 0.0020 (my 3 × 10⁶-generation row pooled with rd.c's
three R = 9 rows, which rf reproduces bit for bit); theirs against their 9.8173 ± 0.0020 (the two references differ
by 0.0019 ± 0.0028, which moves every "diff/σ" below by about −0.3). Errors 1/√deaths, reference included.
```
gump reference: pooled 9.8192 ± 0.0020 (239973 deaths); rd.c's three rows 9.8193 ± 0.0025; my row(s) 9.8190 ± 0.0036 (3M gen.)
row                 theirs             mine  diff/σ  gens   ln τ
only1      +0.3640 ± 0.0050  +0.3436 ± 0.0077   -2.22   1.0M 10.1629 ± 0.0074  (1 seed)
only2      +0.2270 ± 0.0050  +0.2286 ± 0.0073   +0.18   1.0M 10.0478 ± 0.0070  (1 seed)
only3      +0.1850 ± 0.0050  +0.1764 ± 0.0040   -1.35   4.0M 9.9956 ± 0.0034  (1 seed)
only4      +0.0114 ± 0.0028  +0.0072 ± 0.0037   -0.91   4.0M 9.8264 ± 0.0031  (1 seed)
only5      +0.0030 ± 0.0050  +0.0002 ± 0.0049   -0.40   2.0M 9.8195 ± 0.0044  (1 seed)
only6      +0.0140 ± 0.0050  +0.0086 ± 0.0042   -0.82   3.0M 9.8279 ± 0.0036  (1 seed)
A4         +0.0046 ± 0.0028  +0.0044 ± 0.0041   -0.04   3.0M 9.8236 ± 0.0036  (1 seed)
E24        +0.0271 ± 0.0028  +0.0237 ± 0.0042   -0.68   3.0M 9.8429 ± 0.0037  (1 seed)
U3         +0.1970 ± 0.0050  +0.2065 ± 0.0060   +1.22   1.5M 10.0257 ± 0.0056  (1 seed)
U3del1     +0.2850 ± 0.0050  +0.2761 ± 0.0062   -1.11   1.5M 10.0954 ± 0.0058  (1 seed)
U3del2     +0.1410 ± 0.0050  +0.1378 ± 0.0058   -0.41   1.5M 9.9571 ± 0.0055  (1 seed)
U3del64    +0.1920 ± 0.0050  +0.1783 ± 0.0059   -1.77   1.5M 9.9975 ± 0.0056  (1 seed)
E13        +0.0950 ± 0.0050  +0.0917 ± 0.0057   -0.43   1.5M 9.9109 ± 0.0053  (1 seed)
E23        +0.1680 ± 0.0050  +0.1593 ± 0.0059   -1.12   1.5M 9.9786 ± 0.0055  (1 seed)
only4c                   —  +0.0023 ± 0.0037    +nan   4.0M 9.8215 ± 0.0031  (1 seed)
only4r                   —  +0.0108 ± 0.0037    +nan   4.0M 9.8300 ± 0.0031  (1 seed)

E24 − A4: mine +0.0193 ± 0.0051 (+3.8 σ from 0); theirs +0.0225 ± 0.004
E24 − only4: mine +0.0165 ± 0.0048 (+3.4 σ from 0); theirs +0.0157 ± 0.004
only4 − A4: mine +0.0028 ± 0.0048 (+0.6 σ from 0); theirs +0.0068 ± 0.004
U3del1 − U3: mine +0.0696 ± 0.0081 (+8.6 σ from 0); theirs +0.088 ± 0.007
U3 − U3del2: mine +0.0687 ± 0.0079 (+8.7 σ from 0); theirs +0.056 ± 0.007
U3 − U3del64: mine +0.0282 ± 0.0079 (+3.6 σ from 0); theirs +0.005 ± 0.007
only3 − only4: mine +0.1692 ± 0.0046 (+36.5 σ from 0); theirs +0.174 ± 0.006
only4c − only4r: mine -0.0085 ± 0.0044 (-1.9 σ from 0); theirs —
only3 / only4 = 24.6 (1σ range 15.8 .. 52.8); theirs 16 ± 4
```

## Defects, ranked (each with the command that shows it)

1. **Claim 4's cliff (layer 3 : layer 4 = 12, "unexplained beyond 3.3") is the number of two-step walks in the
   45-cell hull** [proved: the walk counts and the zeros; measured: the per-walk answers].
   `python3 research/blast/ref-four/fit.py | head -4` (walks face → core: 36 and 3 at R = 9; 72 and 9 at R = 11; 120
   and 18 at R = 13) and `python3 research/blast/ref-four/dmg.py research/blast/ref-four/data/rows/dmg_s41041.txt`
   (per cell: the six non-tip cells of layer 4 give 0.00000 at t = 2, the three tips +0.00871 ± 0.00017; layer 3
   +0.0330 ± 0.0002 = 4 × 0.00825). The README's comparison of products for one walk with an average over nine
   cells is a factor-3 error in the denominator.
2. **The layer-4 coin costs at 45 cells (claims 1 and 5) are not the watched face's reading of layer 4**
   [measured, first seeds; exact counts]. `collect.py` rows `only4c`, `only4r`, `only6`; the exact count:
   `python3 -c "import sys; sys.path.insert(0,'research/blast/ref-four'); import fit; c,d,n,k=fit.hull(); print(sum(1 for p in k if min(d[p][1:])==3), len(k))"`.
3. **Claim 2's "texture is worth nothing" compares images at the chain's density with coins at gump's**
   [measured]: `grep 'DENS core 3' research/blast/ref-four/data/rows/U3*` (0.4228–0.4236 in every image and coin
   chain; coins drawn at 0.41448). My first seeds put the 64-late image 0.028 ± 0.008 below the coins. Pending:
   seeds 2–3 and `U3hi` (coins at 0.4232).
4. **"Near-cancellation" is a reading of a difference between two different perturbations** [measured +
   arithmetic]: `python3 research/blast/ref-four/scale.py 0.0044 0.0041`.
5. **"In step" is a uniform equal-time correlation** [measured]: `python3 research/blast/ref-four/delta.py
   research/blast/ref-four/data/rows/jt_s41021.txt research/blast/ref-four/data/rows/jt_s41022.txt`.
6. **Labels** [read]: README "In brief": "The cause is reading [proved]"; section 7's sum is called "a model, no
   fitted number" and its failure at two links is then explained by the conjectured mechanism.

## The reading (item 3)

**Is "in step" measured or an interpretation?** The sign and size of δ are measured and reproduce [measured; mine
from my own joint counts, two seeds of 1.5 × 10⁵ generations, against theirs from `jtgump`]: face ← layer 1 0.01418
(theirs 0.01418), face ← layer 2 0.00885 (0.00884), 1 ← 3 0.00744 (0.00746), 2 ← 3 0.01000 (0.01003), 2 ← 4 0.00740
(0.00740); positive on every link and in all three parts (birth, survival, crowding). δ is, exactly, −Cov(x_q,
f(x_c,S+1) − f(x_c,S)) [proved: algebra], and on every bulk link δ = (0.093–0.101) × Corr(x_q, S) [measured]. So the
measured content of "in step" is that a cell is positively correlated (Corr 0.077–0.11) with the other eleven
neighbours of each of its readers, at equal time, uniformly in depth. "Layers 1 to 3 are in step with the face, coins
are not" is therefore true of every layer: layer 4 with layer 2 (δ 0.00740) exactly as layer 3 with layer 1 (0.00744).
What makes three special cannot be δ; it is in how many short walks lead from a layer to the face, which the next
paragraphs make exact.

**Is "four layers" exact, a cancellation, or a small number that grows with the face?** At 45 cells my d = 4 chain is
−0.0007 ± 0.0033 (two seeds; theirs +0.0046 ± 0.0028): four layers are indistinguishable from gump there. But
measured per layer-4 coin cell that is the tip of a face cell's cone (3 at 45 cells, 9 at 63, all 63 on the wrapped
face), the excess is constant within errors: 45-cell hull −0.0002 ± 0.0011 (mine) or +0.0015 ± 0.0009 (theirs),
63-cell hull +0.0023 ± 0.0008 (four codes pooled), 63-cell wrapped +0.00106 ± 0.00014 (χ² 3.6 and 2.4 on 2;
`data/scale_mine.txt`, `data/scale_theirs.txt`). Per core cell instead (the agent's measure) the 45-cell value is
2.9 σ off with my rows. So the data fit "a small number, about 0.001 per tip cell, that grows with the number of
layer-4 cells the face can see in two generations" [conjectured; 3 points]; the agent's +0.0005 per core cell misses
the wrapped face by 3.9 σ. Nothing in the rows requires a cancellation: `E24` (+0.025 ± 0.003) is a private coin read
by layer 2 only, a perturbation that also puts layers 2 and 3 out of agreement about layer 4, and is not a term of
`A4`; the README's −0.026 "given back" is δ-shifts charged at coin-row prices, a model.

**A simpler account by links.** For the face's answer at first arrival (claim 4) it is exact: the answer of a cell
is the number of its shortest walks to the face times a value per walk that depends on the walk's length and
hardly on its links: one link 0.053 (edge) or 0.085 (far); two links 0.00825 (edge·far, far·edge) and 0.0087 (far·far)
at 45 cells, 0.0079 and 0.0068 at 63 cells. Summed over a layer's core this gives 36 : 3 = 12 at 45 cells
(measured 11.7) and 72 : 9 = 8 at 63 cells (measured 9.3 ± 0.3, `data/dmg_R11.txt`); on an infinite face 4. Under
that account the factor 12 is not anomalous: it is the walk count of a 45-cell hull, and the cliff in the answer
softens with the face. The account as the brief states it (2, 2, 3, 4 links for layers 2–5, one factor per link)
fails: it makes layers 2 and 3 equal per cell (measured 2.6× apart in claim 4, 3.7× in claim 1; worst misfit ×2–2.8,
`data/fit.txt`); with shortest-walk lengths alone (1, 1, 2, 2) layers 3 and 4 should be equal. **For the coin costs
(claim 1) the walk account fails** [measured]: per two-step walk a layer-3 coin costs 0.176 / 36 = 0.0049, so the
three tips of layer 4 should cost +0.015; they cost +0.002 ± 0.004 (first seed), while the six cells with no short
walk cost +0.011 ± 0.004. The cost of layer 4 at 45 cells does not follow the face's answer; the agent's conjecture
"the cost of a coin cell is proportional to the face's answer to that cell" fails at the tip cells by about 3 σ.
