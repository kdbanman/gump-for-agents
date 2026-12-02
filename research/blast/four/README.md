# research/blast/four: why four layers, and why a cliff

Agent `four`, 2026-12-02 (04:14–06:20 UTC; the deadline was moved up from 08:45). Question: with every cell from depth d down a fresh coin each generation,
a hull face's ln τ exceeds gump's by +0.56, +0.34, +0.169, +0.004 (45 cells) for d = 1 … 4. Why does the fourth real
layer remove everything, and what do layers 1–3 give a face that coins do not?

Status of every claim: **[proved]**, **[measured]**, **[conjectured]**. All rows are the 45-cell face of the R = 9
hull unless said otherwise; Δ = ln τ − gump's on the same program and estimator (`gump` rows: 9.8173 ± 0.0020, 255,818
deaths; density's 9.8177 ± 0.0036, the referee's 9.8190 ± 0.0026). Errors are 1/√deaths, the reference's included.
Every row is one seed unless two are listed; the table is `python3 research/blast/four/collect.py`.

## In brief (05:50 UTC; the deadline was moved from 08:45 to 06:20, so several queued rows were not run: see "State and next steps")

**The mechanism in one paragraph [the numbers measured, the reading conjectured].** What gump's layers 1 to 3 give a
face that coins do not is that they are *in step* with it. A real cell is tied, generation by generation, to the
rest of the neighbourhood of every cell that reads it: rarer than its mean where that neighbourhood is thin,
commoner where it is crowded (δ > 0 on every link, the same size in every layer; section 6). The rule remakes that
tie within two generations and nothing else carries it: a layer's own past, its texture, even the same cells of
another hull cost exactly what coins cost (+0.193 ± 0.003 against +0.197; section 3). A coin stands under a thin
spot as often as anywhere, so the cells that read it are propped up when gump would let them go, and the face above,
which leans on what is under it mostly while it is low (three fifths of layer 3's effect falls in the 9% of the time
the face has ≤ 15 of its 45 cells; section 5), is harder to kill. What a coin costs goes with how strongly the
face answers the STATE of its cell, and that answer has the cliff in it [measured, `NZD_DAMAGE`, section 9c]: at the first generation a flip can
arrive, the face's population answers one cell of layer 1, 2, 3, 4 by 0.106, 0.085, 0.033, 0.0028 (all time) and by
0.25, 0.08, 0.044, 0.0015 (face low), against a cost per coin cell of 0.121, 0.076, 0.021, 0.0013. The cause is
reading [proved]: the face reads layers 1 and 2 and nothing else; layers 3 and 4 both need two generations, but
layer 3 arrives by four shortest walks through both layers the face reads and layer 4 by ONE walk of two corner
links (the tip of the cone), and every link passes on only the rule's weak mean answer to one more live neighbour
(−0.08 [measured]). The product of those mean answers along the walks gives a factor 3.3 between layers 3 and
4 where 12 is measured; the rest is not explained. For the 2D relative the same product sum,
computed from its own law before any of its coin rows, put the cliff one row deeper, and it is there (section 9a).
**Why layer 4 gives almost nothing:** it reaches the cells the face reads through one link
only, layer 2's corner link, the one link that closes no triangle [proved]; that is worth +0.027 for nine cells,
and in the chain it is given back, because layer 3, propped by the coins beneath it, comes 6–13% more tightly into
step with layers 1–2: the chain's +0.0046 ± 0.0028 is a near-cancellation, not a zero (section 8). **Why three:**
the face reads two layers; the rule's answer to a neighbour is weak enough that one link beyond what the face reads
still counts (the face answers layer 3 at 0.4 of layer 2) and two links do not (0.03). Layer 3 is the last layer
that both layers of the support read, layer 4 the last that either reads, and only by the link that closes no
triangle.

**What is proved, what is measured, what is conjecture.** Proved (Lean, section 1): the layer facts. Measured: every
Δ, δ and answer coefficient here (45 cells, mostly one seed). Conjectured: that the cost of a coin cell is proportional to the
face's answer to that cell (four layers compared, no test beyond them); that the four-layer chain's excess grows
with the face (+0.0005 per core cell of layer 4). Refuted here: that a neighbour's answer to its reader's own
state (the closed walk c → q → c) is what counts (forecast 8); the product of mean answers as a quantitative rule
at two links (it has the wrong sign for layers 3 and 4 while the face is low, forecasts 33–34) and for stale reads
one generation late (forecasts 25, 26). Not explained: the factor 12–16 between layers 3 and 4 beyond 3.3; why a
far cell one generation late costs 1.8 times a coin.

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
  add options and diagnostics, each new binary was checked to print the same lines on a row without them, and the
  three validators were re-run on the final source (05:43 UTC, all passed). The batch files hold the rows as last
  queued; rows run from earlier versions of them (`W15lo`, `E12`, `D312`, the `jt*` rows …) are specified by the
  `EDGE` line of their output files and by `git log -p research/blast/four/batch*.txt`.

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
link. The converse row `G3` (the core of layer 3 hears ONLY layers 1 and 2 and reads coins at
every neighbour in layers 3, 4, 5; 2 × 10⁶ generations): **+0.142 ± 0.005**, more than `D312`; the two add up to
about what it costs when the layers above do not hear layer 3 at all (+0.235 against +0.199 and +0.224). What
layers 0–2 need from layer 3 is made a little less by its direct answer to them than by what reaches it through
its own layer and from below (`G3` also changes layer 3's own density, so the split is rough).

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

## 7. Why the reader's depth decides: a sum of products of mean answers [a model, no fitted number; tested in section 9]

The rule's exact mean answer of a cell c to one more live neighbour is A = P(c dead, S = 3) + P(c alive, S = 2) −
P(S = 5). In gump (`python3 research/blast/four/answer.py`) A = −0.075 to −0.085 on every link of every layer from 1
down (one more neighbour mostly crowds), and for the face −0.053 (layer 1) and −0.085 (layer 2) over all time but
**+0.124 and +0.082 while the face has ≤ 15 cells**: a low face is the only reader whose mean answer to one more
live neighbour is positive. Summing the answers over all walks from a cell to the face (I = a + B I: a_k = (face cells reading a layer-k
cell) × A, B_kj = (layer-j cells reading it) × A plus the cell's own persistence P(n = 3) = 0.124), the importance
of the STATE of a layer-k cell for the face is, relative to layer 2:

| layer | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| all-time coefficients | +1.37 | 1 | −0.211 | −0.041 | +0.017 | +0.001 |
| coefficients of the low face | +4.91 | 1 | −0.225 | −0.033 | +0.017 | 0.000 |
| measured: cost of one coin layer, per cell (section 2) | 1.60 | 1 | 0.272 | 0.0168 ± 0.004 | 0.004 ± 0.007 | 0.02 ± 0.007 |
| measured: cost of a coin read per unit δ, by the reader's layer (section 6) | 1.5 | 1 | 0.21 | | | |

Two layers are read by the face; every further layer is one more link away, and a link passes on |A| × (number of
links) ≈ a fifth. No parameter is fitted. **The signs of this sum are not to be trusted**: measured directly
(section 9c), the face answers a live cell of layer 3 or 4 POSITIVELY while it is low, where the sum says
negatively, and the sum's layer-4 size is 2.5 times the measured one; it is a product of mean answers and ignores
how successive answers along a walk depend on each other. The sum gives the 1.4–1.6 : 1 : 0.2–0.3 of the
first three layers; from layer 3 to layer 4 it gives a factor 5 where the coin rows show 16 ± 4, so the linear sum
explains a cliff but not all of this one (the rest of that factor is not explained; why coins in layers 4, 5 and 6
together cost less than coins in layer 4 alone is the subject of section 8).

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

## 9. Tests of the reading on numbers it had not seen [measured; forecasts in `PREDICTIONS.md`]

**(a) The 2D relative** (B34/S234 on the range-2 cross, `research/toy2d`; here `toy4.c`, a strip 20 wide and 16
rows deep, the watched edge row 0; `validate_toy.py 300` → `TOY VALIDATION PASSED`: the stepper against a numpy
step written from the rule, a swapped neighbour, the coins, the chain). Its importance sum was computed from its own
joint law WITHOUT coins and committed (block 8b) before any coin row ran:

| rows 1 … 5, relative to row 2 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| importance sum (`toyanswer.py`) | +0.73 | 1 | −0.129 | −0.075 | +0.016 |
| measured: Δ with that row alone coins (`row1` … `row5`, 10⁶ generations, ± 0.005 to 0.007) | +0.9355 | +0.7016 | +0.1102 | +0.0749 | +0.0129 |
| the same relative to row 2 | 1.33 | 1 | 0.157 | 0.107 | 0.018 |

Chain: rows ≥ 3 coins +0.1002 ± 0.005, rows ≥ 4 coins +0.0665 ± 0.005 (reference 9.1649 ± 0.0018, both edges of the
strip without coins; `python3 research/blast/four/toycollect.py`). **In the relative the cliff is one row deeper,
where its own importance sum put it**: row 3 : row 4 = 1.47 ± 0.12 (sum: 1.7; gump's layers 3 : 4 = 16), row 4 :
row 5 = 5.8 (sum: 4.7), and four real rows over coins keep 66% of the three-row excess (gump: 3%). "Three layers
below the face" is a fact about gump's neighbourhood and rule, not about faces. The sum fails on the order of the two
rows the edge reads itself (row 1 costs 1.33 of row 2; the sum says 0.73). As in gump, coins in all deeper rows cost
less than coins in the first of them alone (+0.100 against +0.110; +0.0665 against +0.0749).

**(b) Gump's link costs from δ** (forecasts 16, 17 and section 6): `E12` predicted +0.096, measured +0.122 ± 0.004;
δ(2←3) in the chain where layer 3 cannot hear layer 2: 0.50 of gump's (forecast: between 0.3 and 0.75).

**(c) The face's answer to one cell** (`NZD_DAMAGE`; forecasts 33, 34): the mean signed change of the watched
face's population t generations after ONE core cell of layer k is made alive rather than dead, over all counted lanes and over those whose face had
≤ 15 cells; the run itself is not disturbed (`python3 research/blast/four/damage.py`; `dmg1` … `dmg4`):

| layer | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| first generation the flip can arrive (S3) | 1 | 1 | 2 | 2 |
| all time, measured | −0.1061 ± 0.0006 | −0.0848 ± 0.0004 | **+0.0328 ± 0.0002** | **+0.0028 ± 0.0001** |
| all time, product of mean answers along the shortest walks (committed, block 11) | −0.1055 | −0.0849 | +0.0237 | +0.0072 |
| face ≤ 15 cells, measured | +0.2518 ± 0.0018 | +0.0815 ± 0.0012 | +0.0442 ± 0.0008 | +0.0015 ± 0.0002 |
| face ≤ 15 cells, product | +0.2503 | +0.0815 | −0.0200 | −0.0062 |
| face ≤ 15 cells, summed over the first 8 generations | +1.97 ± 0.03 | +0.67 ± 0.03 | +0.144 ± 0.011 | +0.039 ± 0.008 |
| cost of one coin cell (section 2) | 0.121 | 0.076 | 0.021 | 0.0013 |

At one link the product is an identity and holds to three digits. At two links it fails: +39% at layer 3, −61% at
layer 4, and the wrong sign at both while the face is low. **The face's own answer has the cliff: layer 3 : layer 4
= 12 (all time), 29 (face low), 3.7 (summed over 8 generations, where the flip has begun to spread as any flip does
in chaos); the coin rows: 16 ± 4.** Before the first arrival the answer is exactly zero (layer 3 at t = 1: 0.00000),
as S3 says. (The errors of the 8-generation sums add the generations in quadrature and ignore their correlation.
Flips: 2.2 × 10⁶, 2.2 × 10⁶, 8.8 × 10⁶, 1.5 × 10⁷ for layers 1 … 4, a tenth of them under a low face.)

**(d) Forcing a layer's cells** (`NZD_PROP`: each core cell set alive with probability 0.02 per generation; forecasts
27–30; only two of ten rows ran, 10⁶ generations): layer 1 (3 cells) **+0.0435 ± 0.0067**, layer 3 (9 cells) +0.0029 ±
0.0066. Per forced cell layer 3 is below a tenth of layer 1 (1 σ). The forecast that a live layer-3 cell SHORTENS
the life (29) is not supported, and by (c) its premise is wrong.

## What `Four.lean` asserts, in words [proved; kernel-checked, no `sorry`]

For every orientation of a cell and every body diagonal d (depth = layers below a face of outward normal d):
- `far_unique`: exactly one of the twelve neighbours lies two layers deeper (the *far* cell, coplanar, touching at
  a corner); `far_mem`, `far_dot`: it is a neighbour and it is two layers down.
- `far_shares_none`: no cell is a neighbour of both a cell and its far cell (the link closes no triangle);
  `far_not_two_steps`: nor does any walk of two neighbour steps join them: the link is their only connection of
  length ≤ 2.
- `two_steps_tip`: if two configurations agree on every cell less than four layers below p and on the one cell
  p + far + far, then `step (step c) p = step (step c') p`. For a face cell: for two generations it sees layers 0–3
  and a single cell of layer 4; whatever else lies at depth ≥ 4 cannot matter to it in that time.
- `far_late_invisible`: if two configurations differ at most at the far cell of p, then after one generation every
  OTHER neighbour of p has the same state in both. The eleven cells p counts besides its far cell are no function
  of what the far cell held a generation earlier (false for an edge-sharing neighbour: two of the eleven read it).
- `step_congr`, `two_step_congr`: a cell's next state depends only on itself and its neighbours; after two
  generations only on its two-step ball. `two_down`: two neighbour steps reach four layers down only by far twice.
Not proved anywhere: anything about lifetimes; any exact independence of the face from layer 4 beyond two
generations (there is none: section 8).

## Forecasts: which confirmed the reading, which contradicted it (`PREDICTIONS.md`; item numbers)

Times written in the blocks run a few minutes ahead of the clock; the order of the commits is the record.

| | items |
|---|---|
| **Confirmed** | 1 (the cliff is layer 3's own: +0.364, +0.227, +0.185, then +0.011, +0.003, +0.014); 2 (it is what layers 0–2 see there: +0.199); 5 (random-time, shifted and other-hull images all equal coins); 6 (layer 2's far read of layer 4 is real: +0.026 on the repeat); 10 (62% of the effect in the 9% of time the face is low); 14 (δ > 0 on every link); 16 (`E12` from δ and `E13`: predicted +0.096, measured +0.122 ± 0.004); 17 (δ(2←3) falls to 0.50 where layer 3 cannot hear layer 2); 18 except its last clause (pooled stale curve: r₁ −0.34, r₂ +0.33 against the rows' −0.45, +0.28); 25b, 26c (two generations late, per link: +0.047 and +0.133 predicted, +0.0615 and +0.128 measured) |
| **Contradicted** | 4 (I gave 20% to "texture is what coins lack" and 60% to a monotone loss with the lag: texture is worth nothing and the loss is not monotone); 8 (the "echo" reading: cutting the walk c → q → c from the other side should cost the same; it costs +0.0275 where the first side costs +0.095, and +0.091 where it costs +0.168); 12 (layer 3 deaf to both layers above: +0.0925, I expected ≥ 0.10); 15 (δ does not separate far from edge-sharing links as the costs do: 1.36 against 3.1); 19 (a layer 3 that hears only the support costs MORE, +0.142, than one that hears all but the support); 25a, 26a, 26b (one generation late, per link: the far cell costs 1.8 times a coin, predicted 1.0; the edge-sharing cell 1.3, predicted 1.6); 3b, 7, 9a, 13a (sizes and signs of smaller things) |
| **Confirmed, the 2D relative (blocks 8, 8b)** | 22b (row 3 : row 4 = 1.47, window 1.2–4, sum 1.7); 24, 24b (row 5 = 0.17 of row 4); 23, 32 (four real rows keep 66% of the three-row excess); 21 as far as run (d = 3: +0.100) |
| **Contradicted, later blocks** | 22 as first written (window 2.5–9, from counting links; the ratio is 1.47); 31 (row 1 costs MORE than row 2); 33, 34 (the product of mean answers at two links: wrong sign while the face is low, +39% and −61% over all time, ratio 12 where it says 3.3); 29 (a live layer-3 cell does not shorten the life: +0.003 ± 0.007) |
| not run (deadline) | 10c (`W10lo`), 11b (`E01`, `E02`), 20 (63 cells), 27, 28, 30 (eight of the ten forcing rows) |

## State and next steps (for a successor; the deadline moved from 08:45 to 06:20 UTC)

Where it stands: the measured facts of sections 2–6 and 8 are solid at the stated errors; the reading of section 7
(importance by reading distance) is a model with no fitted number that gets the first three layers and is off by
2.4 at layer 4; sections 4 and 6 hold two results the reading did not predict (`G3`; stale reads one generation
late). Everything runs from the batch files; rows already present are skipped.

1. **Rows prepared and not run** (deadline; the specifications are in git history of `batch5.txt` … `batch7.txt`
   and in `PREDICTIONS.md`): the forcing rows `NZD_PROP=j:0.02:mode` for layers 2, 4, 5 and the set-dead mode at
   every layer (forecasts 27–30; only `propA1`, `propA3` ran); the face's answer at layer 5 and longer runs at
   layers 3, 4 (`NZD_DAMAGE=k:16:32`); `E01`, `E02` ("0-0:1-1", "0-0:2-2": the face's own reads, needed to close the
   accounting of section 8); `W10lo`, `W10hi` (`NZD_EPOP=0-10`, `11-99`); the 63-cell pair `R11_U3`, `R11_U3del64`
   (forecast 20; R = 11, bias `1:0.4301,2:0.4094,3:0.4149,4:0.4166,5:0.4157,6:0.4157,7:0.4165,8:0.4150`); in the
   relative the chains with rows ≥ 1, 2, 5 coins (slow: the coins of 14 rows dominate the cost), `row6`, a second
   edge length, and its own answer-to-one-cell measurement (not written).
2. **Does the four-layer chain drift from gump as the face grows?** Section 8 says its excess is a difference of two
   terms that both grow with the face. Measure `A4` at 63 and 84 cells to ± 0.005 (forecast: +0.009 at 63 cells) and
   δ(2←3), δ(1←3) in those chains. This is the question the PI listed as not known.
3. **The factor 12–16.** The face's measured answer falls by 12 from layer 3 to layer 4 (29 while it is low);
   products of mean answers give 3.3. The single walk from layer 4 (two corner links) carries 0.39 of its product,
   the four walks from layer 3 carry 1.39 of theirs. Wanted: the joint law of two successive answers along a walk
   (is a cell that has just been tipped by its far cell less likely to tip the cell that reads it by its far
   link?), which is one more histogram in `NZD_JT`; and the same measurement in the relative, where the product
   sum did find the cliff.
4. **One generation late.** Why is a far cell read one generation late 1.8 times as costly as a coin? A two-step
   version of δ (the reader's state at t + 2 given the same stale value twice) is the obvious next measure.
5. **A theorem worth trying**: with coins from depth 5 down, no cell the face reads reads a coin (S2), so the pair
   (face, support) is driven only through layers 3–4; a comparison of that chain with gump under a coupling that
   uses `two_steps_tip` might bound the excess by the probability that the single tip cell is pivotal twice.

## Rows a referee should re-run with a second code

1. **The cliff, one layer at a time**: every reader sees a fresh coin at the nine core cells of layer 3 (`only3`,
   +0.185 ± 0.005) and of layer 4 (`only4`, +0.0114 ± 0.0028, two seeds); `research/blast/ref-density/rd.c` needs
   only a depth mask on its full replacement.
2. **Texture is worth nothing**: layers 0–2 see the core of layers ≥ 3 as it was 64 generations ago (`U3del64`,
   +0.192 ± 0.005) against coins on the same reads (`U3`, +0.197 ± 0.005) and one generation ago (`U3del1`, +0.285).
   This needs "a reader sees an image, the cell goes on living": the part of `ec.c` no second code has.
3. **Layer 4 is seen, and the chain cancels it**: `E24` (+0.0271 ± 0.0028) against `A4` (+0.0046 ± 0.0028), at
   10⁷ generations each; and δ(2←3), δ(1←3) in the chain (`jtA4`: 1.06 and 1.13 of gump's), which rest on a
   diagnostic checked only by identities.

## Not checked, and what is weak

- Most rows are one seed (the three pairs of seeds that exist agree to 0.005); everything is the 45-cell face and
  the core cells under its middle; nothing on wrapped faces; 63 cells not run here.
- `NZD_XC`, `NZD_JT`, `NZD_DAMAGE` are checked by identities (coins give δ = 0, frozen cells autocorrelation 1, the
  run is not disturbed by the damage measurement), not recounted in Python. `NZD_PROP` is checked in `validate_edge.py`
  (part 5). All three validators were re-run on the final source at 05:43 UTC and passed (`data/validate_*.txt`).
- The importance sum is a linear, mean-field object: products of mean answers along walks, correlations between
  successive answers ignored; its inputs come from one 400,000-generation run.
- `only6` reads +0.014 ± 0.005 although layer 6 is the third layer under the OPPOSITE face: not understood (2.8 σ).
- The accounting of section 8 leaves out the face's own two links (`E01`, `E02` not run).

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
python3 research/blast/four/damage.py                    # the face's measured answer to one cell, by layer
python3 research/blast/four/toyrun.py research/blast/four/toybatch1.txt; python3 research/blast/four/toycollect.py
python3 research/blast/four/toyanswer.py research/blast/four/data/toy_jt_nocoins_s77.txt   # the relative's importance profile
```

A row is one line of a batch file: `TAG R SEED GENS DW DO BIAS ENV=…`; the program's `EDGE` line in each output file
repeats the specification. One hull row of 2 × 10⁶ generations at 45 cells takes 30 s on a free core.
