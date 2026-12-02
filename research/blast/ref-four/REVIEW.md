# Review of research/blast/four (commit 416014e): why four layers, and why a cliff

Referee `ref-four`, 2026-12-02. Program `rf.c` written from `reference/oracle.py` and `ref-density/rd.c`, not from
`ec.c`/`nzd.c`; my seeds; forecasts in `PREDICTIONS.md`, each block committed before the rows it scores. Labels:
[proved], [measured], [conjectured]. All rows: the 45-cell face of the R = 9 hull unless said otherwise.

## In brief

1. **The headline numbers reproduce** [measured]: the coin cost of the core of layer 3 alone (+0.1745 ± 0.0032) and
   of layer 4 alone (+0.0059 ± 0.0030), the d = 4 chain (−0.0007 ± 0.0033), `E24` (+0.0247 ± 0.0033), `E24 − A4`
   (+0.025 ± 0.004), `U3del1 > U3` and `U3del2 < U3` (11 and 11 σ), the face's answer to one cell at first arrival
   (−0.1056, −0.0847, +0.0330, +0.0029) and δ on every link (to 1%). My Δ's run 0.8 σ below theirs on average over
   14 rows (the two gump references differ by 0.0019 ± 0.0028, i.e. 0.3 σ, and enter every row alike); `only1` is 2.5 σ below theirs on two seeds (raw ln τ
   10.1659 ± 0.0043 against their 10.1817 ± 0.0053: not resolved; their row is one seed).
2. **Claim 2 does not reproduce: gump's spatial law is worth something, its memory nothing** [measured]: layers 0–2
   reading the core of layers ≥ 3 as it was 64 generations ago cost +0.185 ± 0.003, coins +0.203 ± 0.003 (three
   seeds each; difference +0.017 ± 0.004, 4.9 σ; theirs +0.005 ± 0.007). Split: a snapshot from a random past time,
   the same for all cells (spatial law, no continuity), +0.179 ± 0.004, 5.1 σ below coins; each cell its own past at
   its own delay (memory, no spatial law) +0.211 ± 0.005, at or slightly above coins; the two differ by
   +0.032 ± 0.006 (5.7 σ; forecasts 36–38, committed first). Coins at the chain's own density (0.423, not 0.4145) cost
   as coins do (+0.199 ± 0.005): density is not the reason. Their own rows show the same order with half the size
   (`U3rnd` +0.188, `U3cell` +0.201); "neither memory nor in-plane structure nor density" should read "not memory,
   not density; in-plane structure is worth about a tenth of the coins' excess".
3. **The cliff in the face's answer (claim 4) is a count of two-step walks, and it softens with the face**
   [proved: counts and zeros; measured: values]. At R = 9 only 3 of the 9 core cells of layer 4 are at the tip of any
   face cell's two-generation cone; the other 6 answer exactly 0 at t = 2. Walks from the face: 36 into the core of
   layer 3, 3 into the core of layer 4: 12, measured 11.7 (theirs), 11.4 (mine). Per walk the answer is the same
   (+0.00825 against +0.00871 ± 0.00017). At 63 cells the counts are 72 : 9 = 8, measured 9.3 ± 0.3 (forecast,
   committed first: 6.5–9.5). The README compares a product of mean answers for one walk (+0.0072) with an average over
   nine cells of which six have no walk (+0.0028): per tip cell the measured value is +0.0087, and "12 where the
   products give 3.3" is 3.8 against 3.3.
4. **The coin costs at layer 4 do not follow that cone** [measured, two seeds]: coins at the 3 tip cells cost
   +0.0048 ± 0.0030, at the 6 cells the face cannot see for three generations +0.0123 ± 0.0030: per cell the same
   (0.0016 ± 0.0010 against 0.0021 ± 0.0005). A coin layer under the OPPOSITE face (layer 6 at R = 9 is its layer 3)
   costs the watched face +0.009 ± 0.004 (theirs +0.014 ± 0.005), the size of layer 4's. At R = 9, 36 of the 42 core
   cells are in layer 3 of some other face [exact]. The README's account of layer 4 (seen through one far link into
   the support, the tip of the cone) is not what carries its cost, and the agent's conjecture "the cost of a coin cell
   is proportional to the face's answer to that cell" fails at the tip cells by 3.4 σ. The same split of `E24`
   ("layer 4 is seen: read as coins by layer 2 alone it costs +0.027"): the 3 layer-2 cells that the face reads,
   reading coins at their tips, cost +0.0065 ± 0.0033; the 6 layer-2 cells that NO face cell reads (each is in layer 1
   of another face) cost +0.0190 ± 0.0033 (difference 3.4 σ, two seeds each; per read 0.0022 ± 0.0011 against
   0.0032 ± 0.0006). Two thirds of what claim 5 calls "layer 4 seen by the face through layer 2's far link" is, at 45
   cells, carried by cells the face does not read, and a read the face can see costs no more than one it cannot.
5. **"In step" is measured and does no work for "three"** [measured]: δ > 0 on every link, reproduced to 1%, the same
   at every depth (readers at depths 2–5: edge-sharing links 0.0100–0.0114, far and corner 0.0071–0.0080), and δ = (0.091–0.103) ×
   Corr(x_q, S) on every link read from depth ≥ 2 (0.095–0.131 from depths 0–1): the ordinary equal-time positive correlation of a cell with the other neighbours
   of its reader. Layer 4 is as "in step" with layer 2 (0.00740) as layer 3 with layer 1 (0.00744).
6. **"Four layers by a near-cancellation" is not shown** [measured + arithmetic]: `E24` is a private coin, a different
   perturbation, not a term of `A4`. **Four layers are not enough at 63 cells** [measured]: my d = 4 chain on the
   63-cell hull face is +0.0235 ± 0.0090 (21 × 10⁶ generations, stopped by the clock as declared, against 13.633;
   forecast 0.003–0.025 committed first); with the four published codes +0.0216 ± 0.0056 (3.9 σ). At 45 cells it is
   −0.0007 ± 0.0033 (mine) and +0.0046 ± 0.0028 (theirs); on the 63-cell wrapped face +0.067 ± 0.009. The excess
   grows with the face; neither "per layer-4 core cell" (χ² 9.1 on 2) nor "per tip cell" (χ² 5.9) fits all three
   vessels exactly (`data/scale_final.txt`); the agent's own forecast (+0.0005 per core cell) is 2.2 σ low at the
   63-cell hull and 3.9 σ low on the wrapped face.
7. **Lean** [proved]: the four theorems check with the agent's route (`lake env lean`, nothing built), no `sorry`,
   axioms as the README states, and they say what it says. "The cause is reading [proved]" overreaches its label.

## Program [measured]

Gump mode equals the oracle bit for bit (R = 9, seeds 101, 202, 3 soups × 1,200 generations; `RF_NEGCTL=1` fails at
generation 1) and rd.c's stored rows bit for bit (seed 9601, 500,000 generations: same exposure, deaths, maxage).
Each replacement mode (full replacement of a core layer; reader images of coins or of the state G generations back;
the 3 central and the 6 other core cells of layer 4, as coins or as images) equals a Python step written here, with
negative controls that fail (`data/validate_300.txt`, `data/validate_core_300.txt`). Two routes to one chain agree
bit for bit: rd.c's full replacement of core ≥ 4 (`full9_A_d4_s9604`), rf's, and rf's "every reader reads a coin
image" (`data/rows/x*`); a delay-0 image is gump bit for bit. `RF_DMG` leaves the run bit-identical and gives exact
zeros inside the light cone. The rows ran on successive binaries, each adding an option; the final one (identical to a
fresh compile of the committed `rf.c`) passes all three validators and reproduces rows of the first binary bit for bit
at 500,000 generations (`only4_s41004`, `U3_s41007`, `U3del64_s41010`: `data/rerun_final_binary.txt`).

```sh
S=research/scratch/blast/ref-four; gcc -O3 -march=native -o $S/rf research/blast/ref-four/rf.c -lm
python3 research/blast/ref-four/validate.py $S/rf 300; python3 research/blast/ref-four/validate.py $S/rf 300 core
sh research/blast/ref-four/run.sh research/blast/ref-four/q1b.txt; sh research/blast/ref-four/run2.sh research/blast/ref-four/q2.txt
```

`ec.c`, read afterwards: its `only*` rows are `NZD_EDGE=0-99:j-j` (every reader reads a coin image), the same law as
a full replacement (bit-identical in rf); its delays read a history pushed before each step, as mine; `M = 0` in every
row; `NZD_DAMAGE` draws one of the nine core cells uniformly per flip, so its layer-4 average includes the six cells
that cannot answer at t = 2. I found no coding defect in the rows I re-ran; the defects are in what the numbers are
taken to mean.

## The table (`python3 research/blast/ref-four/collect.py` → `data/table.txt`)

Δ = ln τ − gump's. Mine against gump 9.8192 ± 0.0020 (my 3 × 10⁶-generation row, 9.8190 ± 0.0036, pooled with rd.c's
three R = 9 rows, which rf reproduces bit for bit); theirs against their 9.8173 ± 0.0020. Errors 1/√deaths, the
reference's included; "diff/σ" = (mine − theirs)/σ. Rows of one tag and several seeds are pooled.

```
gump reference: pooled 9.8192 ± 0.0020 (239973 deaths); rd.c's three rows 9.8193 ± 0.0025; my row(s) 9.8190 ± 0.0036 (3M gen.)
row                 theirs             mine  diff/σ  gens   ln τ
only1      +0.3640 ± 0.0050  +0.3467 ± 0.0047   -2.51   3.0M 10.1659 ± 0.0043  (2 seeds)
only2      +0.2270 ± 0.0050  +0.2286 ± 0.0073   +0.18   1.0M 10.0478 ± 0.0070  (1 seed)
only3      +0.1850 ± 0.0050  +0.1745 ± 0.0032   -1.77   8.0M 9.9937 ± 0.0024  (2 seeds)
only4      +0.0114 ± 0.0028  +0.0059 ± 0.0030   -1.33   8.0M 9.8252 ± 0.0022  (2 seeds)
only5      +0.0030 ± 0.0050  +0.0002 ± 0.0049   -0.40   2.0M 9.8195 ± 0.0044  (1 seed)
only6      +0.0140 ± 0.0050  +0.0086 ± 0.0042   -0.82   3.0M 9.8279 ± 0.0036  (1 seed)
A4         +0.0046 ± 0.0028  -0.0007 ± 0.0033   -1.23   6.0M 9.8185 ± 0.0025  (2 seeds)
E24        +0.0271 ± 0.0028  +0.0247 ± 0.0033   -0.56   6.0M 9.8439 ± 0.0026  (2 seeds)
U3         +0.1970 ± 0.0050  +0.2027 ± 0.0032   +0.96   7.5M 10.0219 ± 0.0025  (3 seeds)
U3del1     +0.2850 ± 0.0050  +0.2761 ± 0.0062   -1.11   1.5M 10.0954 ± 0.0058  (1 seed)
U3del2     +0.1410 ± 0.0050  +0.1378 ± 0.0058   -0.41   1.5M 9.9571 ± 0.0055  (1 seed)
U3del64    +0.1920 ± 0.0050  +0.1853 ± 0.0032   -1.12   7.5M 10.0045 ± 0.0025  (3 seeds)
E13        +0.0950 ± 0.0050  +0.0917 ± 0.0057   -0.43   1.5M 9.9109 ± 0.0053  (1 seed)
E23        +0.1680 ± 0.0050  +0.1593 ± 0.0059   -1.12   1.5M 9.9786 ± 0.0055  (1 seed)
only4c                   —  +0.0048 ± 0.0030    +nan   8.0M 9.8240 ± 0.0022  (2 seeds)
only4r                   —  +0.0123 ± 0.0030    +nan   8.0M 9.8315 ± 0.0022  (2 seeds)
E24c                     —  +0.0065 ± 0.0033    +nan   6.0M 9.8257 ± 0.0026  (2 seeds)
E24r                     —  +0.0190 ± 0.0033    +nan   6.0M 9.8383 ± 0.0026  (2 seeds)
U3hi                     —  +0.1991 ± 0.0045    +nan   3.0M 10.0183 ± 0.0040  (1 seed)
U3rnd      +0.1880 ± 0.0050  +0.1790 ± 0.0044   -1.35   3.0M 9.9982 ± 0.0039  (1 seed)
U3cell     +0.2010 ± 0.0050  +0.2111 ± 0.0045   +1.50   3.0M 10.0303 ± 0.0040  (1 seed)

E24 − A4: mine +0.0254 ± 0.0036 (+7.0 σ from 0); theirs +0.0225 ± 0.004
E24 − only4: mine +0.0188 ± 0.0034 (+5.5 σ from 0); theirs +0.0157 ± 0.004
only4 − A4: mine +0.0066 ± 0.0034 (+2.0 σ from 0); theirs +0.0068 ± 0.004
U3del1 − U3: mine +0.0734 ± 0.0064 (+11.5 σ from 0); theirs +0.088 ± 0.007
U3 − U3del2: mine +0.0649 ± 0.0060 (+10.8 σ from 0); theirs +0.056 ± 0.007
U3 − U3del64: mine +0.0174 ± 0.0036 (+4.9 σ from 0); theirs +0.005 ± 0.007
only3 − only4: mine +0.1686 ± 0.0033 (+51.5 σ from 0); theirs +0.174 ± 0.006
only4c − only4r: mine -0.0075 ± 0.0031 (-2.4 σ from 0); theirs —
E24c − E24r: mine -0.0125 ± 0.0036 (-3.4 σ from 0); theirs —
U3hi − U3del64: mine +0.0138 ± 0.0047 (+2.9 σ from 0); theirs —
U3 − U3hi: mine +0.0036 ± 0.0047 (+0.8 σ from 0); theirs —
U3 − U3rnd: mine +0.0237 ± 0.0047 (+5.1 σ from 0); theirs +0.009 ± 0.007
U3 − U3cell: mine -0.0084 ± 0.0047 (-1.8 σ from 0); theirs −0.004 ± 0.007
U3cell − U3rnd: mine +0.0321 ± 0.0056 (+5.7 σ from 0); theirs +0.013 ± 0.007
A4 at R = 11 (63 cells): ln τ 13.6565 ± 0.0089 (21.0M gen.); against the anchor 13.633 ± 0.001: +0.0235 ± 0.0090; against rd.c's two R = 11 gump rows 13.6336 ± 0.0108: +0.0228 ± 0.0140
only3 / only4 = 29.4 (1σ range 19.2 .. 61.0); theirs 16 ± 4
```

## Defects, ranked

1. **Claim 4's cliff is the walk count of a 45-cell hull, and the README's comparison with the products is off by
   the factor 3 of unreachable cells** [proved + measured].
   `python3 research/blast/ref-four/fit.py | head -3`; `python3 research/blast/ref-four/dmg.py research/blast/ref-four/data/rows/dmg_s41041.txt`;
   the same at 63 cells: `python3 research/blast/ref-four/dmg.py research/blast/ref-four/data/rows/dmg11_s42001.txt`.
   Consequence for the README: "the factor 12–16 between layers 3 and 4 … unexplained" and "why three: one link
   beyond what the face reads still counts (0.4 of layer 2's answer) while two do not (0.03)" both rest on it. Layers
   3 and 4 are both one link beyond the support (S3 itself says both arrive at t = 2); per walk they answer alike.
2. **Layer 4's coin cost is not its tip, and claim 5's "seen through layer 2's far link" is carried by layer-2 cells the
   face does not read** [measured; exact counts]: `collect.py` rows `only4c`, `only4r`, `only6`, `E24c`, `E24r`. With 36 of 42 core cells in another face's layer 3
   (`python3 -c "import sys; sys.path.insert(0,'research/blast/ref-four'); import fit; c,d,n,k=fit.hull(); print(sum(1 for p in k if min(d[p][1:])==3), len(k))"`),
   the single-layer costs at layers 4–6 (+0.006, +0.000, +0.009 mine) do not isolate the watched face's reading.
3. **Claim 2 ("texture is worth nothing") is refuted at 4.9–5.7 σ** [measured]. `collect.py`: rows `U3` (3 seeds),
   `U3del64` (3 seeds), `U3hi`, `U3rnd`, `U3cell`. The README's test pooled eleven images of two kinds (with and
   without the spatial law) against one coin row of ± 0.005; separated, the two kinds differ by 5.7 σ in my rows.
4. **"Near-cancellation" reads a difference between two different perturbations** [measured + arithmetic]:
   `python3 research/blast/ref-four/scale.py -0.0007 0.0033 0.0235 0.0090` (my 45- and 63-cell rows) and without
   arguments (theirs); the 63-cell row is `data/rows/A4R11_s43005.txt` (one seed, stopped by the clock at 10:45 as
   declared in `q3.txt`; 12,586 deaths).
5. **"In step" is a uniform equal-time correlation** [measured]: `python3 research/blast/ref-four/delta.py
   research/blast/ref-four/data/rows/jt_s41021.txt research/blast/ref-four/data/rows/jt_s41022.txt` (`data/delta_gump.txt`).
6. **Labels** [read]: "The cause is reading [proved]" (In brief); the per-cell product sum of section 7 is offered as
   "a model, no fitted number" whose failures are then attributed to the conjectured mechanism.

## The reading (item 3)

**Is "in step" measured or an interpretation?** Its sign and size are measured and reproduce: face ← 1 0.01418
(theirs 0.01418), face ← 2 0.00885 (0.00884), 1 ← 3 0.00744 (0.00746), 2 ← 3 0.01000 (0.01003), 2 ← 4 0.00740
(0.00740), positive in all three parts (birth, survival, crowding). Exactly, δ = −Cov(x_q, f(x_c, S+1) − f(x_c, S))
[proved: algebra]; on every link read from depth ≥ 2, δ = (0.091–0.103) × Corr(x_q, S) [measured]. Its measured content is that a
cell is positively correlated (0.075–0.112) with the other eleven neighbours of each of its readers, at one time,
uniformly in depth. That every layer has it is the README's own finding ("the same size in every layer"); as an
explanation of why three layers, it does no work: layer 4 is in step with layer 2 exactly as layer 3 with layer 1.
"A coin props the support up exactly where gump lets it go" is an interpretation of δ's sign; the stale-read rows
(one generation late costs more than a coin) are not predicted by it, as the README says. The texture split
fits this reading of δ better than the README's: a layer-2 cell reads three image cells (its two triangle cells in
layer 3 and its far cell in layer 4); an out-of-step snapshot keeps those three correlated with one another as in
gump, which restores part of the correlation inside the reader's neighbourhood that coins destroy, and costs less
(+0.179 against +0.203); images with no common time do not, and cost as coins do [the numbers measured; the
mechanism conjectured].

**Is "four layers" exact, a cancellation, or a small number that grows with the face?** A small number that grows
with the face [measured]: 45-cell hull −0.0007 ± 0.0033 (mine, two seeds) and +0.0046 ± 0.0028 (theirs);
63-cell hull +0.0235 ± 0.0090 (mine, one seed of 21 × 10⁶ generations) and +0.0216 ± 0.0056 with the four published
codes; 63-cell wrapped face +0.067 ± 0.009. So "four layers" is exact at neither size and fails at 63 cells by 3.9 σ.
How it grows is not settled: per layer-4 cell that is the tip of a face cell's cone (3, 9, 63 such cells) the
excess is −0.0002 ± 0.0011, +0.0024 ± 0.0006 and +0.00106 ± 0.00014 (χ² 5.9 on 2); per core cell of layer 4 (the
agent's measure: 9, 18, 63) −0.00008 ± 0.00037, +0.0012 ± 0.0003, +0.00106 ± 0.00014 (χ² 9.1 on 2;
`data/scale_final.txt`). Both say "about 0.001 per layer-4 cell, once there are more than a handful" [conjectured];
the 45-cell hull, where most layer-4 core cells sit under another face's rim, is the outlier. Nothing requires a
cancellation:
`E24` (+0.025) is a coin read by layer 2 alone, which also puts layers 2 and 3 out of agreement about layer 4, and is
not a term of `A4`; the README's −0.026 "given back" is δ-shifts charged at coin-row prices, a model. My
`only4 − A4` = +0.0066 ± 0.0034 (theirs +0.0068 ± 0.004): coins in layers 5–6 do lower the cost of layer 4's coins,
at 2 σ.

**A simpler account by links.** For the face's answer at first arrival (claim 4) it is exact: a cell's answer is the
number of its shortest walks to the face times a value per walk that depends on the walk's length and little on its
links: one link 0.053 (edge) or 0.085 (far); two links +0.00825 (edge·far and far·edge) and +0.0087 (far·far) at 45
cells, +0.0079 and +0.0068 at 63 (over all time; while the face has ≤ 15 cells the two-link walks differ, +0.0109
against +0.0059, `data/dmg_R9.txt`). Summed over a layer's core it gives 12 at 45 cells (measured 11.4–11.7), 8 at 63
(measured 9.3 ± 0.3), 4 on an infinite face; under it the factor 12 is not anomalous, it is the 45-cell hull's walk
count. The account in the brief's words (2, 2, 3, 4 links for layers 2–5 and one factor per link) fits worse: it
makes layers 2 and 3 equal per cell (measured 2.6× apart in claim 4, 3.7× in claim 1; worst misfit ×2.0–2.8,
`data/fit.txt`); with plain shortest-walk lengths (1, 1, 2, 2) layers 3 and 4 should be equal. **For the coin costs
(claim 1) neither works** [measured]: per two-step walk a layer-3 coin costs 0.1745 / 36 = 0.0048, so the three tips
of layer 4 should cost +0.015; they cost +0.0048 ± 0.0030, and the six cells without any two-step walk cost as much
per cell. What the coin rows do support is a count of reads by the support with a price per read: per private coin
read, layer 1's far read of layer 3 0.0102, layer 2's edge read of layer 3 0.0089, layer 2's far read of layer 4 0.0026
(mine; theirs 0.0106, 0.0093, 0.0030); layer 3 has three such reads per cell, layer 4 one, and the one is 3.4–3.9
times cheaper. That decomposes the cliff (3 reads against 1, × 3.6 per read, × the sharing discounts) but does not
explain why a far read from layer 2 is cheap.

## Lean (`Four.lean`, item 6) [proved; checked, nothing built]

`cd research/blast/lean && export PATH=$HOME/.elan/bin:$PATH && lake env lean /home/user/gump-for-agents/research/blast/four/Four.lean`
(the agent's route: core package `Gump`, `.olean`s of 18 Nov from the committed sources; `Four.lean` identical to
416014e): exit 0, no error, no `sorry`; `#print axioms`: `two_steps_tip` and `far_late_invisible` use `propext,
Classical.choice, Quot.sound`; `far_shares_none` and `far_unique` none (`data/lean_four.txt`). The statements say what
the README says: `far_unique` (with `far_mem`, `far_dot`: exactly one of the 12 offsets has d·o = −4);
`far_shares_none` (no s = p + o₁ = p + far + o₂; p + far has p's orientation); `two_steps_tip` (agreement on every q
with d·q > d·p − 8 and on p + 2·far gives equal states after two steps); `far_late_invisible` (a change at p + far
alone leaves every other neighbour of p unchanged one step later). They are statements about the infinite lattice; in
the 45-cell hull the tip p + 2·far is a coin of the d = 4 chain for only 3 of the 45 face cells (outside the hull for
9, a real cell outside the core for 33), which the README's use of them does not say. "The cause is reading
[proved]" labels the reading, not the facts.

## My forecasts, scored (`PREDICTIONS.md`)

| # | forecast (P) | outcome |
|---|---|---|
| 1 | `only3` agrees (0.85) | yes (−1.8 σ, two seeds) |
| 2 | `only4` agrees, in [0.003, 0.020] (0.8) | yes (+0.0059, −1.3 σ) |
| 2b | `only4` > 0 by ≥ 2 σ (0.6) | no (1.97 σ) |
| 3 | `only1`, `only2`, `only5` all agree (0.7) | no (`only1` −2.5 σ on two seeds; `only2` +0.2 σ, `only5` −0.4 σ) |
| 4 | `U3` agrees (0.85) | yes (+1.0 σ) |
| 5 | `U3del64` agrees with theirs and with my `U3` (0.8) | no (agrees with theirs, −1.1 σ; 4.9 σ below my `U3`) |
| 6 | `U3del1` above my `U3` by ≥ 3 σ (0.75) | yes (11.5 σ) |
| 7 | `U3del2` agrees and below my `U3` by ≥ 3 σ (0.7) | yes (−0.4 σ; 10.8 σ) |
| 8 | `E24` agrees (0.75) | yes (−0.6 σ) |
| 9 | `A4` agrees (0.8) | yes (−1.2 σ) |
| 10 | `E24 − A4` > 0 by ≥ 3 σ (0.6) | yes (7.0 σ) |
| 11 | my gump agrees with rd.c's (0.95) | yes (9.8190 ± 0.0036 against 9.8193 ± 0.0025) |
| 12 | δ > 0 on every downward link (0.8) | yes (every link) |
| 13 | δ has the sign of Cov(x_q, S) on every link (0.6) | yes |
| 14 | `only4c` in [0.004, 0.014] (0.6) | yes on two seeds (+0.0048), no on the first alone |
| 15 | `only4r` < 0.006 (0.65) | no (+0.0123) |
| 16 | `only4c` > `only4r` (0.7) | no (−2.4 σ) |
| 17 | per cell, central ≥ 2 × other (0.65) | no (0.0016 against 0.0021) |
| 18 | per tip cell at t = 2 within 2 σ of +0.0084 (0.85) | yes (+0.00871 ± 0.00017, 1.2 σ) |
| 19 | layer 3 at t = 2 within 2 σ of +0.0328 (0.85) | yes (+0.0330 ± 0.0002) |
| 20 | per walk, layer 3 and the layer-4 tip within 15% (0.65) | yes (5.6%) |
| 21 | `only6` > 0 by ≥ 2 σ (0.4) | yes, barely (2.05 σ) |
| 22 | `only6` agrees with theirs (0.7) | yes (−0.8 σ) |
| 23 | 63 cells: layer 3 : layer 4 at t = 2 in [6.5, 9.5] (0.7) | yes (9.3 ± 0.3) |
| 24 | 63 cells: tip / layer-3 cell in [0.2, 0.32] (0.65) | yes (0.215) |
| 25 | `A4R11` in [+0.003, +0.025] (0.7) | yes (+0.0235 ± 0.0090) |
| 26 | `A4R11` > 0 by ≥ 2 σ (0.45) | yes (2.6 σ) |
| 27 | two seeds: central three cost more than the other six (0.55) | no |
| 28 | `U3 − U3del64` > 0 by ≥ 2 σ, three seeds (0.5) | yes (4.9 σ) |
| 29 | `U3hi` within 2 σ of `U3del64` (0.5) | no (2.9 σ above) |
| 30 | `U3hi` below `U3` by ≥ 2 σ (0.4) | no (0.8 σ) |
| 31 | `E24r` > `E24c` (0.6) | yes (one seed each: +0.0147 against +0.0018, 2.5 σ) |
| 32 | `E24c` < +0.010 (0.6) | yes (one seed: +0.0018 ± 0.0042) |
| 33 | `only6` > 0 by ≥ 2 σ (0.5) | yes, barely (2.05 σ) |
| 34 | two seeds: E24r − E24c > 0 by ≥ 2 σ (0.6) | yes (3.4 σ) |
| 35 | two seeds: E24c within 2 σ of 0 (0.75) | yes, barely (1.97 σ) |
| 36 | `U3rnd` below my pooled `U3` by ≥ 2 σ (0.6) | yes (5.1 σ) |
| 37 | `U3cell` within 2 σ of my pooled `U3` (0.55) | yes (−1.8 σ: slightly above coins) |
| 38 | `U3rnd` < `U3cell` (0.65) | yes (5.7 σ) |

## Not checked

- Claim 3 (62% of layer 3's effect in the 9.2% of time with ≤ 15 face cells; `NZD_EPOP`) and section 4 (`D31`,
  `D32`, `D312`, `G3`, `UD33`): not re-run.
- Claim 2's other images (`U3del3`–`U3del128` except 64, `U3twin`; my `U3rnd`, `U3cell` use delays 64–127, theirs
  up to 191): not re-run; nor the stale-read curves r_g and section 6's predictions from them. One seed each for
  `U3del1`, `U3del2`, `U3hi`, `U3rnd`, `U3cell`.
- The face-low regime of the answers beyond what `RF_DMG` prints (t ≤ 3); summed answers over 8–16 generations.
- The 2D relative (`toy4.c`, section 9a) and the forcing rows (`NZD_PROP`).
- Wrapped faces; 84 cells. The 63-cell hull: only the answer per cell and one d = 4 row.
- `ec.c`'s `NZD_JT` and `NZD_XC` were not recounted; δ was recomputed from my own counts.
- Whether the coin cost of the six non-tip cells of layer 4 goes through the other faces or through the watched
  face's rim: not separated.
- Whether layer 3's own coin cost (+0.175) goes through the watched face only: all 9 core cells of layer 3 at R = 9 are
  also at depth 3 under another face, so the other-face channel (about +0.01 per coin layer, `only6`) cannot be split
  off there; at R = 11, 3 of the 18 can.
- The 2.5 σ between my `only1` and theirs: not resolved (a third code or more seeds would).
