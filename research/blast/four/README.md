# research/blast/four: why four layers, and why a cliff

Agent `four`, 2026-12-02 (04:14–08:45 UTC). Question: with every cell from depth d down a fresh coin each generation,
a hull face's ln τ exceeds gump's by +0.56, +0.34, +0.169, +0.004 (45 cells) for d = 1 … 4. Why does the fourth real
layer remove everything, and what do layers 1–3 give a face that coins do not?

Status of every claim: **[proved]**, **[measured]**, **[conjectured]**. All rows are the 45-cell face of the R = 9
hull unless said otherwise; Δ = ln τ − gump's on the same program and estimator (`gump` rows: 9.8173 ± 0.0020, 255,818
deaths; density's 9.8177 ± 0.0036, the referee's 9.8190 ± 0.0026). Errors are 1/√deaths, the reference's included.
Every row is one seed unless two are listed; the table is `python3 research/blast/four/collect.py`.

## Files

- `ec.c`: `research/blast/density/nzd.c` (copied, not edited there) plus **edge images**: for chosen (reader, read
  cell) pairs the reader's rule sees an image of the cell instead of its state, while the cell itself goes on being
  stepped and every other reader sees it as it is. The image is a fresh coin, the cell's own state g generations
  ago, a past state at a random time, each cell's own history shifted against the others, or the same cell in
  another hull (header comment = exact statement). Also `NZD_EPOP` (image only while the face's population is in a
  window), `NZD_XC` (lagged correlations along links) and `NZD_JT` (the joint law of a reader, the rest of its
  neighbourhood and one neighbour).
- `validate_base.py` (density's `validate.py` pointed at `ec.c`), `validate_edge.py` (the edge images against a
  Python step written from `reference/oracle.py`'s offsets and rule), outputs in `data/validate_*.txt`.
- `run.py BATCH` runs the rows of a batch file one after another (live output in scratch, finished rows copied to
  `data/rows/`); `collect.py` prints the table; `links.py` the link diagnostics; `batch*.txt` are the rows as run.
- `structure.py`: the exact layer facts from the oracle's offsets. `Four.lean`: the same facts proved against
  `Gump.step` (core Lean, kernel-checked).
- `PREDICTIONS.md`: forecasts, each block committed before its rows were looked at; scores at the end of this file.

## Validation [measured]

- `python3 research/blast/four/validate_base.py 1200` → `VALIDATION PASSED` (`data/validate_base_1200.txt`): the
  stepper is `reference/oracle.py` bit for bit at R = 11 and 9 (3 soups × 1,200 generations; a swapped neighbour
  fails at generation 4 and 7), and every check of density's validator holds on `ec.c`.
- `python3 research/blast/four/validate_edge.py 300` → `EDGE VALIDATION PASSED` (`data/validate_edge_300.txt`): one
  step with random states and random images equals the Python reference for nine edge specifications (negative
  controls: another specification, a swapped neighbour); a 120-generation run on the program's own coin images
  follows the reference cell for cell; the coin images have the stated bias per depth or per cell, are zero outside
  the listed cells and are independent between generations and cells (negative control: bias + 0.01); the delayed,
  shifted, other-lane, random-time and population-windowed images are the states they are said to be (negative
  controls); a delay of 0 prints gump's own lines for three specifications, a delay of 1 does not.
- In law: "every reader sees a coin at depth ≥ d of the core" is density's column A. `A3` = +0.164 ± 0.005 against
  the published +0.169 ± 0.008 (referee +0.169 ± 0.005); dips and deadliness agree to the third decimal.
- Binaries: rows of batch 1 ran on the source at commit 6639e84, batch 2 on 815b5c7 and later; later sources only
  add options and diagnostics, and each new binary was checked to print the same lines on a row without them.

## 1. Structure, exactly [proved]

Depth k of a cell under the face with outward diagonal d: k = (C − d·p)/2. From `reference/oracle.py`'s offsets
(`python3 research/blast/four/structure.py`) and, against `Gump.step`, in `Four.lean`
(`cd research/blast/lean && lake env lean ../four/Four.lean`: kernel-checked, no `sorry`; `two_steps_tip` rests on
Lean's three standard axioms, `far_shares_none` and `far_unique` on none):

- **S1 (T1 with names).** A cell reads 6 cells of its own layer, 2 one layer down, 2 one layer up, 1 two layers
  down, 1 two layers up. The two one layer down are perpendicular faces that share an edge with it and with each
  other (a triangle); each has 2 neighbours in common with the cell. The one two layers down (the *far* cell,
  `far a d`) is the coplanar face that touches it at the corner pointing into the bulk; it is the only neighbour at
  that depth (`far_unique`) and **it has no neighbour in common with the cell** (`far_shares_none`).
- **S2 (who reads coins).** With coins from depth d on, a cell of depth d − 1 reads 3 coins (its triangle below and
  its far cell), a cell of depth d − 2 reads 1 (its far cell), shallower cells none. A face cell reads depths 0, 1,
  2 only. So the cells the face reads (its *support*, layers 1 and 2) read coins as follows: d = 3: one per layer-1
  cell and three per layer-2 cell; **d = 4: one per layer-2 cell, through the far link; d ≥ 5: none.** A cell of
  depth 3 has three links into the support (far to layer 1, the triangle to layer 2), a cell of depth 4 one (far to
  layer 2), a cell of depth ≥ 5 none.
- **S3 (the tip of the cone; `two_steps_tip`).** If two configurations agree on every cell less than four layers
  below a cell p and on the single cell p + 2·far, then p has the same state in both after two generations. So a
  face cell, for two generations, sees layer 4 through one cell and nothing deeper. In general the g-step
  dependency set of a face cell meets depth 2g in exactly one cell and depth 2g − 1 in 2g cells (`structure.py`,
  g ≤ 4; and on random configurations: the face cell's state after two generations changed in 0 of 400 trials when
  everything at depth ≥ 4 but the tip was redrawn, in 42 of 400 when the tip alone was flipped).
- Walks from a face cell: 4 two-step walks reach depth 3 (2 through layer 1, 2 through layer 2), 1 reaches depth 4
  (far, far). Coin reads met within two steps of a face cell: 3 + 18 (d = 1), 1 + 12 (d = 2), 0 + 5 (d = 3),
  0 + 1 (d = 4), none (d ≥ 5).

Proof of S3 (the Lean proof, in words). One generation at p reads p and its 12 neighbours, two generations the
cells p + o₁ + o₂. By T1, d·o ≥ −4 for every neighbour offset, so d·(o₁ + o₂) ≤ −8 forces d·o₁ = d·o₂ = −4, and
the only offset with d·o = −4 is `far`; the far cell has p's orientation (its offset is even), hence the same far
offset. ∎ What is exact stops here: nothing in the dynamics is literally independent of layer 4 beyond two
generations, and the measured smallness of layer 4 (section 2) is a statement about sizes, not an identity.

## 2. Which layer, which read [measured]

"Core of layer j" = the cells at depth j under the watched face and ≥ 3 under the other seven: 3, 3, 9, 9, 9, 9
cells for j = 1 … 6. Coins have gump's mean density of their depth (0.42799, 0.41040, 0.41451, 0.41679, 0.41679,
0.41451); where cells outside the core are imaged, each cell's own density (`NZD_CELLBIAS`, density's layer run).
A specification "a-b:c-d" reads: every cell of depth a..b sees an image in place of each core neighbour of depth
c..d. 2 × 10⁶ generations (± 0.005) unless given.

| row | what sees coins where | Δ |
|---|---|---:|
| `only1` … `only6` | everybody, at the core of layer j alone (deeper layers real) | +0.364, +0.227, **+0.185**, **+0.0114 ± 0.0028** (10⁷ gen., two seeds), +0.003, +0.014 |
| `A3`, `A4` | everybody, at the core from depth 3 (4) down: column A | +0.164, **+0.0046 ± 0.0028** (10⁷ gen., two seeds; dips +0.5%, deadliness −0.9%) |
| `U33` | layers 0–2, at layer 3 (layer 3 and below stay real and read real cells) | +0.199 |
| `E13` | layer 1's one read of layer 3 (far link), alone | +0.095 |
| `E23` | layer 2's two reads of layer 3 (triangle), alone | +0.168 |
| `E24` | layer 2's one read of layer 4 (far link), alone | +0.0271 ± 0.0028 (10⁷ gen., two seeds) |
| `E34` | layer 3's two reads of layer 4, alone (layer 2 sees the real layer 4) | +0.0160 ± 0.0030 (8 × 10⁶) |

- **The cliff is a property of layer 3 itself**: nine coin cells there cost +0.185, nine in layer 4 cost +0.011, a
  factor 16 ± 4, and the whole d = 3 excess is what layers 0–2 see at those nine cells (`U33`).
- **Layer 4 is small, not nothing**: +0.0114 ± 0.0028 for layer 4 alone (4 σ), +0.027 when only layer 2 reads the
  coins. The published d = 4 rows (+0.004 ± 0.007, +0.007 ± 0.004) could not resolve it.
- The costs do not add: the two reads of layer 3 cost 0.095 + 0.168 separately and 0.199 together; at layer 4 a
  coin read by layer 2 alone (+0.027) or by layer 3 alone (+0.016) costs MORE than the same coin read by both
  (+0.011): a private coin also breaks what its readers have in common.

## 3. Texture is worth nothing; only being in step with the layers above counts [measured]

Layers 0–2 see the core of layers ≥ 3 ("0-2:3-99") not as coins but through an image with gump's own law:

| image seen by layers 0–2 | Δ |
|---|---:|
| fresh coins (`U3`) | +0.197 |
| the cells as they really were g generations ago, g = 1, 2, 3, 4, 5, 6 (`U3del*`) | **+0.285**, **+0.141**, +0.202, +0.191, +0.192, +0.189 |
| … g = 8, 16, 64, 128 | +0.183, +0.193, +0.192, +0.195 |
| a past state at a random time 64–191 generations ago, redrawn every generation (`U3rnd`: gump's spatial law in every generation, no continuity in time) | +0.188 |
| each cell's own history, the cells shifted against one another by up to 127 generations (`U3cell`: every cell's memory, no spatial law) | +0.201 |
| the same cells of another, independent hull (`U3twin`: gump's whole space-time law) | +0.193 |

Eleven images that have gump's own statistics in full or in part and are not in step with the present give the
same excess as coins: weighted mean +0.1926 ± 0.0025, χ² 12.7 on 10 (g ≥ 3, random time, shifted cells, other hull;
`collect.py --pool 9 U3del3 U3del4 U3del5 U3del6 U3del8 U3del16 U3del64 U3del128 U3rnd U3cell U3twin`) against
+0.197 ± 0.005. **What coins lack is neither memory nor in-plane structure nor density: it is being in step with layers
0–2 now.** That link is two generations long: a lag of one generation is worse than coins (+0.285), a lag of two
keeps 28% of it (+0.141), three or more keep nothing (± 0.007).

## 4. Which side must hear which [measured]

The same nine cells of layer 3, cut the other way: the core of layer 3 reads coins in place of its neighbours above
while everybody reads layer 3 itself as it is (4 × 10⁶ generations, ± 0.004):

| row | cut | Δ |
|---|---|---:|
| `D31` | layer 3 does not hear layer 1 (its far-up cell) | +0.0275 |
| `D32` | layer 3 does not hear layer 2 (its triangle above) | +0.091 |
| `D312` | layer 3 hears neither layer 1 nor layer 2 | +0.0925 |
| `UD33` | both: layers 0–2 see coins at layer 3 and layer 3 sees coins at layers 1–2 | +0.224 |

A layer 3 that is real, present and read by everybody still costs the face +0.09 when it cannot hear layer 2: it is
then out of step with what layer 2 holds. Hearing layer 1 as well adds nothing once layer 2 is not heard (+0.0925
against +0.091), and alone it costs +0.03, although being heard by layer 1 through the same link costs +0.095. Layer
3 reading coins from BELOW (`E34`) costs +0.016: six times less than reading them from above, on the same kind of
link. Roughly half of what layers 0–2 need from layer 3 is its direct answer to layer 2; the rest reaches it through
its own layer.

## 5. When the coupling is used [measured]

Layers 0–2 see coins at layer 3 only while the watched face's population is in a window; otherwise they see gump
(`NZD_EPOP`; the face has 21.6 ± 4.5 of 45 cells alive; 4 × 10⁶ generations, ± 0.004):

| row | window | share of the time | Δ | Δ ln dips, Δ ln deadliness |
|---|---|---:|---:|---|
| `U33` | always | 1 | +0.199 | −0.069, −0.130 |
| `W15lo` | face ≤ 15 cells | 0.09 | **+0.1245** | −0.026, −0.099 |
| `W15hi` | face ≥ 16 cells | 0.91 | +0.083 | −0.048, −0.036 |

The two windows add up (+0.208 against +0.199). **Three fifths of what layer 3 does to the face's lifetime it does
in the tenth of the time when the face is low**, and there it acts on how deadly a dip is; in the other nine tenths
it acts mostly on how often a dip starts. (Shares of the time: 0.0918 at ≤ 15 cells, 0.0129 at ≤ 10, from the `BYPOP face` line of density's gump layer run,
`research/blast/density/data/layers/lay3_gump_R9_s9901.txt`.)


## 6. What "in step" is: the dependence a reader loses when it is handed a coin [measured]

In gump, and without any coin, let c read q, let S be the number of live cells among c's other neighbours, and

    δ(c ← q) = Σ_{x,S} P(x_c = x, S) · [ρ_q − P(x_q = 1 | x, S)] · [f(x, S + 1) − f(x, S)],        f = the rule,

the change in c's chance to be alive next generation if q were replaced by an independent coin of its own density
(`NZD_JT`; `jtgump`, 400,000 generations; `python3 research/blast/four/links.py data/rows/jtgump_s4301.txt`). Checked
by identities, not recounted: with coins in place of the cells δ = 0.0000 ± 0.0001 on every link (`jtnull`), frozen
cells have autocorrelation 1.0000 at every lag (`xcfrozen`).

- **δ > 0 on every link, and nearly the same in every layer**: 0.0100–0.0115 through an edge-sharing link (0.0142
  for the face's read of layer 1), 0.0072–0.0075 through a far link (0.0088 for the face's read of layer 2). A real
  neighbour is rarer than its mean when the rest of its reader's neighbourhood is thin and commoner when it is
  crowded; a coin is neither, so a coin props a thin spot up and relieves a crowded one. The three parts (a birth
  it grants at S = 3, a survival at S = 2, a crowding it spares at S = 5) are all positive.
- Equal-time correlation of a cell with a neighbour: +0.018 to +0.035 across an edge-sharing link, −0.020 to −0.030
  across a far link; one generation apart −0.08 to −0.11 on every link, in both directions.
- **A stale read keeps the share r_g = δ_g / δ_0** (δ_g: the same sum with q as it was g generations ago):

  | link | r₁ | r₂ | r₃ | r₄ |
  |---|---:|---:|---:|---:|
  | far (1←3; 2←4 the same within 0.05) | −0.03 | +0.51 | +0.21 | +0.11 |
  | edge-sharing (2←3) | −0.58 | +0.21 | +0.04 | 0.00 |

  By this measure a far cell one generation late carries nothing. Part of that is exact: none of the eleven other
  cells its reader counts is its neighbour (**[proved]**, `far_late_invisible` in `Four.lean`: if two configurations
  differ at most at p + far, every other neighbour of p has the same state in both one generation later), so what
  is left is its tie to the reader's own state, which has parts of both signs (births −0.0023, survivals +0.0020).
  An edge-sharing cell one generation late is tied the wrong way round: two of the eleven read it, and they answer
  it negatively.
- **Stale reads against Δ(coins) × (1 − r_g)** (`python3 research/blast/four/theory.py`; forecasts 18, 25, 26):

  | read, g generations late | coins | g = 1: predicted, measured | g = 2: predicted, measured |
  |---|---:|---|---|
  | layer 1 reads layer 3 (far), `E13del*` | +0.095 | +0.098, **+0.173** | +0.047, +0.0615 |
  | layer 2 reads layer 3 (edge-sharing), `E23del*` | +0.168 | +0.265, **+0.2175** | +0.133, +0.128 |
  | layers 0–2 read all of layers ≥ 3 (links weighted by `E13`, `E23`, `E24`), `U3del*` | +0.197 | +0.265, +0.285 | +0.132, +0.141 |

  (± 0.005 on every measured value; for the last row also g = 3, 4: predicted +0.175, +0.188, measured +0.202,
  +0.191.) **Two generations late the measure predicts both links (within 0.015). One generation late it fails on
  both**: the far cell is 1.8 times as costly as a coin although the measure gives it a coin's value, the
  edge-sharing cell 1.3 times where the measure says 1.6; the agreement of the pooled row at g = 1 is two errors
  of opposite sign. Not explained. (At a lag of one the reader meets a value it has, in gump's law, already been
  made from; δ, a one-step quantity, does not see that.)
- **A real layer that cannot hear** (`jtD32`: the chain of `D32`, where the core of layer 3 does not hear layer 2):
  δ(2←3) falls to 0.50 of gump's and δ(1←3) to 0.73, every other link stays within 3%. Charging the lost shares at
  the coin rows' prices gives 0.168 × 0.50 + 0.095 × 0.27 = +0.109 (+0.082 with the 0.757 by which the two coin rows
  together fall short of their sum); the row `D32` is +0.091 ± 0.004.
- Per read and per unit of δ a coin costs (`theory.py`, part 2): 1.80 (1←2), 1.41 (1←3), 0.93 (2←3), 0.41 (2←4),
  0.09 (3←4): it falls with the depth of the READER by 1.5 from layer 1 to layer 2 and by 5 from layer 2 to layer 3,
  and with the depth of the cell read as well (2.3 from layer 3 to layer 4 for the same reader).

## 7. Why the reader's depth decides: the importance of a cell's state [derived from gump's measured law; tests in 8]

The rule's exact mean answer of a cell c to one more live neighbour is A = P(c dead, S = 3) + P(c alive, S = 2) −
P(S = 5). In gump (`python3 research/blast/four/answer.py`) A = −0.075 to −0.085 on every link of every layer from 1
down (one more neighbour mostly crowds), and for the face −0.053 (layer 1) and −0.085 (layer 2) over all time but
**+0.124 and +0.082 while the face has ≤ 15 cells**: a low face is the only place where a live cell underneath
helps. Summing the answers over all walks from a cell to the face (I = a + B I: a_k = (face cells reading a layer-k
cell) × A, B_kj = (layer-j cells reading it) × A plus the cell's own persistence P(n = 3) = 0.124), the importance
of the STATE of a layer-k cell for the face is, relative to layer 2:

| layer | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| all-time coefficients | +1.37 | 1 | −0.211 | −0.041 | +0.017 | +0.001 |
| coefficients of the low face | +4.91 | 1 | −0.225 | −0.033 | +0.017 | 0.000 |
| measured: cost of one coin layer, per cell (section 2) | 1.60 | 1 | 0.272 | 0.0168 ± 0.004 | 0.004 ± 0.007 | 0.02 ± 0.007 |
| measured: cost of a coin read per unit δ, by the reader's layer (section 6) | 1.5 | 1 | 0.21 | | | |

Two layers are read by the face; every further layer is one more link away, and a link passes on |A| × (number of
links) ≈ a fifth, with the sign reversed. No parameter is fitted. The sum gives the 1.4–1.6 : 1 : 0.2–0.3 of the
first three layers; from layer 3 to layer 4 it gives a factor 5 where the coin rows show 16 ± 4, so the linear sum
explains a cliff but not all of this one (not explained: the rest of that factor, and why coins in layers 4, 5 and
6 together, +0.0046, cost less than coins in layer 4 alone, +0.0114).

## 8. Layer 4: seen a little, and nearly cancelled in the chain [measured]

| row | Δ (10⁷ or 8 × 10⁶ generations) |
|---|---:|
| `E24`: layer 2 alone reads coins at layer 4 (its far link) | +0.0271 ± 0.0028 |
| `E34`: layer 3 alone reads coins at layer 4 | +0.0160 ± 0.0030 |
| `only4`: everybody reads coins at layer 4 | +0.0114 ± 0.0028 |
| `A4`: everybody reads coins at layers 4, 5, 6 (the d = 4 chain) | +0.0046 ± 0.0028 |

Layer 4 is not invisible to the face: the nine far links through which layer 2 reads it are worth +0.027. In the
d = 4 chain that is given back. There (`jtA4`, the same diagnostic run on the chain) layer 3's core is denser than
gump's (0.436 against 0.4145: the coins under it prop it up, as coins do) and tighter in step with the support:
δ(1←3) × 1.13, δ(2←3) × 1.06, δ(1←2) × 1.03, δ(0←2) × 1.06, δ(0←1) × 0.99. Charged at the coin rows' prices,
−0.095 × 0.129 − 0.168 × 0.058 − 0.122 × 0.029 = −0.026 against the +0.027 (the face's own two links not charged:
their coin rows are `E01`, `E02`, section 9). When the coin is private to layer 2 (`jtE24`) the opposite happens: δ(2←3) falls to
0.93 of gump's, because layer 3 then follows a layer 4 that layer 2 does not see; a coin that both read keeps them
in step with each other. That difference alone, 0.124 of `E23`'s price, is 0.021 of the 0.0225 ± 0.004 between
`E24` and `A4`. **"Four layers reproduce gump" is a near-cancellation at ± 0.003, not an identity**: the published +0.004 ± 0.007 and +0.007 ± 0.004 agree with +0.0046 ± 0.0028. Both terms are sums over
the cells under the face, so the excess of the four-layer chain should grow with the face, by about +0.0005 per core
cell of layer 4 (0.3% of the price per cell) [conjectured; at 63 cells, 18 such cells, that is +0.009, and the
published rows there are +0.016 ± 0.012 and +0.013 ± 0.018].

## Reproduce

```sh
python3 research/blast/four/validate_base.py 1200; python3 research/blast/four/validate_edge.py 300   # both PASSED
python3 research/blast/four/validate_toy.py 300                                                         # TOY VALIDATION PASSED
python3 research/blast/four/structure.py                 # the exact layer facts, the cone, its brute-force check
(cd research/blast/lean && lake env lean ../four/Four.lean)   # prints the axioms of four theorems, nothing else
python3 research/blast/four/run.py research/blast/four/batch1.txt      # … batch7.txt: every hull row, as run
python3 research/blast/four/collect.py                   # the table (Δ against the pooled `gump` rows)
python3 research/blast/four/collect.py --pool 9 U3del3 U3del4 U3del5 U3del6 U3del8 U3del16 U3del64 U3del128 U3rnd U3cell U3twin
python3 research/blast/four/links.py research/blast/four/data/rows/jtgump_s4301.txt        # δ and link correlations in gump
python3 research/blast/four/links.py research/blast/four/data/rows/jtgump_s4301.txt research/blast/four/data/rows/jtA4_s4306.txt
python3 research/blast/four/theory.py; python3 research/blast/four/answer.py               # stale reads; answers and importance
python3 research/blast/four/toyrun.py research/blast/four/toybatch1.txt; python3 research/blast/four/toycollect.py
python3 research/blast/four/toyanswer.py research/blast/four/data/toy_jt_nocoins_s77.txt   # the relative's importance profile
```

A row is one line of a batch file: `TAG R SEED GENS DW DO BIAS ENV=…`; the program's `EDGE` line in each output file
repeats the specification. One hull row of 2 × 10⁶ generations at 45 cells takes 30 s on a free core.
