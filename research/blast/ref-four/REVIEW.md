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
   +0.009 ± 0.004 (theirs +0.014 ± 0.005). At R = 9, 33 of the 42 core cells are in layer 3 of some other face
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
TABLE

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
