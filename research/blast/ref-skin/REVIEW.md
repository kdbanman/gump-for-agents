# Review of the Lean skin chain (agent `leanskin`, `research/blast/lean/mathlib/GumpMath/Skin*.lean` at d353469)

Referee `ref-skin`, 2026-12-02. Everything below was rebuilt from `reference/oracle.py` and the prose of
`notes/skin.md` / `docs/AUTOMATON.md`; `skin_lib.py`, `skin_numpy.py`, `skin_cert.py` were not imported or run.
Commands from the repository root; Lean files with `cd research/blast/lean/mathlib && lake env lean <file>`.

## Verdict per group

| group (headline claim) | the Lean statement against its row and the plain claim | status |
|---|---|---|
| 1. `SkinDef`: P, rows sum to 1, independent coins, ∅ absorbing, dominant law | **the same.** P is `Gump.step` on `cfg x ω`, and every entry of the four certified kernels equals the oracle's (check 2). `weight_cylinder` is the product formula on every cylinder: mutual independence with the given marginals, nothing weaker. `exists_dominant` is `exists_qsd` with the strong `IsDominantQSD` (max over all QSDs, λ ≥ Q u u, decay rate); when λ = 1 it can be a point mass on debris (D4). Killing at the face's death removes the states with a dead face and live layers below; that is right for T = the first generation with an empty face, because `face_closed` makes that event absorbing (at d = 2, 3 such remnants outlive the face: the chain killed at ∅ has the d = 1 λ, check 5). | holds |
| 2. `SkinGeom`: ≤ 3 coin neighbours, P(∅,∅) = 1, a dead face stays dead; every R, every H, K, D, every d ≥ 1 | **the same as the rows; less than "every hull face"**: `ofHull R` is the octahedron centred at a cube centre, even R gives an empty skin, vertex-centred hulls (even-side cubes) are not covered, H = 0 or D = 0 give an empty skin (D4). **Is it gump?** Wrapped: `ofTorus` is exactly the measured slab chain (neighbour lists identical under a lattice symmetry), but the 45-cell slab rows it would be compared with count frozen lanes (D6). Hull: `ofHull` is NOT the measured chain (its rim is coins, it has no other face; D1); measured, it lives like gump at d = 4 (−0.02 at 45 cells, +0.04 ± 0.05 at 63) and unlike every measured chain at d ≤ 3 (−0.79, +0.21, +0.77 against gump at d = 1, 2, 3; column A: +0.56, +0.34, +0.17). | holds; D1, D4, D6 |
| 3. Death not certain from depth four on (the ring) | **the same as the rows**: every coin pattern fixes the one state "ring alive, every other real cell dead"; the three dead layers are part of that state. `ofHull_lambda_one` follows for `faceChain` (killed at the face's death). The ring is the kagome hexagon `KS6a`, gump's commonest ash. **The notes read it too narrowly** (D2): the closed cube `S6a` at an octahedron vertex is also fixed by every coin pattern at d ≥ 4 **with the layer under the face alive** (kernel-checked here for R = 5, d = 4; for every odd R at d = 4 by the successor's `SkinCorner`), is reached from soups at 18 and 45 cells, and survives the repair the notes propose (§8 step 1). | holds; D2 |
| 4. Four certified rates at 21/50 | **the same**: every certified digit of λ (19) and ln τ (10) agrees with an independent 30-digit computation on the oracle's kernel; the survival constants hold (loosely); a corrupted certificate is rejected in all six ways tried; the "killed at ∅" remark (0.5976835775 at d = 1, 2, 3) holds to 30 digits and is exact by translation; §6's d = 4 thin face (0.9287984539, 2.6422407461, at the face or at ∅ alike) holds. | holds |
| hygiene | 716 constants of the 13 Skin modules: axioms ⊆ {propext, Classical.choice, Quot.sound}; no declared axiom, opaque, `implemented_by`, `extern`, `sorry`, `native_decide` (the four `_unsafe_rec` are compiler auxiliaries of structural recursion). The 39 names of `AxiomsSkin.lean` and `statements_skin.json` resolve, one to one. | holds; D5 |

## Defects, ranked

**D1 (major for "this IS a face of gump", hull faces only). `ofHull R d` is not the hull chain that was measured.**
[proved by reading the definitions; counts measured] `SkinFaces.lean:46-49` makes every hull cell at depth d and d+1
under the watched face a coin, rim included, and has no other face. The measured hull chains behind BRIEF item 1
(`research/blast/density/README.md`, third task §2) are: column A, coins at depth ≥ d under the watched face **and ≥ 3
under each of the other seven faces**; column B, coins at depth ≥ d under **every** face; in both all eight faces are
real and another face's death ends a life. The brief's sentence "replace every cell at depth ≥ d under the watched hull
face" is what Lean implements; the measuring code did not do that. Size (`python3 research/blast/ref-skin/rim_freeze.py
rim`, `rim_freeze.out`):

| R (face cells) | d | ofHull coins | of them real gump cells in A / in B | ofHull real cells reading one of those |
|---|---|---|---|---|
| 9 (45) | 1 | 99 | 93 / 39 | A: 45 of 45; B: 27 |
| 9 (45) | 4 | 114 | 96 / 108 | A: 87 of 198; B: 99 |
| 11 (63) | 4 | 162 | 123 / 144 | A: 111 of 276; B: 132 |

(At R = 9, d = 4, B's only coins are the six faces of the central cube: depth ≥ 4 under every face ⇔ |x|+|y|+|z| ≤ 1.)
**What it costs: the Lean hull skin lives like gump at d = 4 and unlike the measured chains at d ≤ 3** [measured].
The face of `ofHull 9 d` (45 cells, coins 0.42) run with `clife.py` (2,048 lanes, bit-sliced; checked against
`oracle.step` on 150 random (x, ω) at each d with a mutant that fails, and along 150-generation trajectories of 3
lanes, `clife_check.out`; protocol of `nz.c`/`slab.c`: soup 0.35, 200 generations of ageing, τ = exposure/deaths,
error from 8 lane groups; forecasts in `PREDICTIONS.md`, each committed before its run; the same protocol code in
`tlife.py` reproduces a measured row end to end, the wrapped L = 3 row, to 0.001, see D6):

| d | ln τ of `ofHull 9 d` (chain C) | C − gump (9.8177 ± 0.0036) | column A − gump | column B − gump | command, output |
|---|---|---|---|---|---|
| 1 | 9.0293 ± 0.0042 (28,707 deaths) | **−0.789** | +0.564 ± 0.009 | +2.338 ± 0.020 | `clife.py run 9 1 120000 15`, `clife_R9d1.out` |
| 2 | 10.0262 ± 0.0105 (10,755) | **+0.208** | +0.342 ± 0.008 | +0.884 ± 0.010 | `run 9 2 120000 13`, `clife_R9d2.out` |
| 3 | 10.5875 ± 0.0094; 10.5816 ± 0.0137 (two seeds) | **+0.767** | +0.169 ± 0.008 | = A | `run 9 3 120000 12` and `14` |
| 4 | 9.7971 ± 0.0100 (13,494) | **−0.021 ± 0.011** | +0.004 ± 0.007 | −0.006 ± 0.007 | `run 9 4 120000 11`, `clife_R9d4.out` |
| 4, 63 cells (R = 11) | 13.674 ± 0.050 (400 deaths, two seeds pooled) | **+0.041 ± 0.050** (gump 13.633 ± 0.001) | +0.016 ± 0.012 | — | `run 11 4 85000 21` and `22` |

So at d = 4 the Lean object is a face of gump to 0.02 at 45 cells and to 0.05 (the error) at 63 cells, and the
claim survives there; at d = 1, 2, 3
it is a different chain from every measured one, off by −1.35, −0.13, +0.60 from column A and not even monotone in
d. Any future Lean rate for `ofHull R d` with d ≤ 3 must not be compared with BRIEF item 1's numbers. (Caveat: gump's
and A's numbers come from the 8-face vessel, where another face's death ends a life; chain C has no other face. The
differences at d ≤ 3 are far beyond what that could explain; at d = 4 it is not excluded. One lane of the d = 4 run
was frozen, alive and unchanged at the end, see D2.) At 63 cells only d = 4 was run; other sizes not measured.
`ofTorus` has no rim and is the slab chain of `density/slab.c` (layers ≥ L coins, the top layer the face), up to the
per-depth biases [measured: identical neighbour lists under a lattice symmetry, `slab_iso.py`, and the wrapped
L = 3 row reproduced to 0.001 with the row's biases; see D6]. Fix: call `ofHull` a third chain in the notes and rows
("C: the watched face's d layers real, everything under them coins, no other face"), or define A and B in Lean.

**D2 (major for §3's reading and for §8 step 1). Debris that no coin reaches does not need three dead layers.**
The state "the six faces of the cube centred at (R−1, 0, 0) alive, every other real cell dead" (three cells in the
face, three in the layer under it) is fixed by **every** coin pattern in `ofHull R d`:
- R = 5, d = 4: **[proved, kernel]** `vertex/RefVertexCube.lean` (`vertex_fixed : ∀ ω, (ofHull 5 4).next xv ω = xv`,
  `vertex_P` P(x, x) = 1 for every bias, `xv_face` a face cell alive, `xv_layer1` + `layer1_cells` the layer x+y+z = 3
  alive, `vertex_lambda_one`; standard axioms; 100 s). The tables come from Lean's own `#eval` (`VertexGen.lean`) and
  are checked against the definition by `Data.tabOK`; a real cell reads ω only through the count of heads among its own
  ≤ 3 coins, and the rule is checked for every value of that count.
- R = 5, 7, 9, 11 and d = 4, 5: fixed; d = 2, 3: moved by some pattern [proved by exhaustive check in Python:
  every real cell stepped by `oracle.step` under all ≤ 8 patterns of its own coins; `vertex.py`, `vertex.out`].
- It is reached from soups: `ofHull 5 4`, coins 0.42, soup 0.35: 1 life of 400 ends in exactly this state (seed 11,
  `capped.py 400 11 2000`, `capped.out`); in a census of 1,500 more lives (`capped.py 1500 21 1000`, `census.out`)
  6 froze (0.4 ± 0.16%), each in a state fixed by every coin pattern: five single vertex cubes (all three vertices
  occur) and one 16-cell state with two vertex cubes joined along an edge; 1,492 died, 2 reached a firewall. At 45
  cells one of the ~15,500 lives of the d = 4 run of D1 froze into the vertex cube at (0, 9, 0) (cells (0,9,0), (0,8,±1), (±1,8,0), (0,7,0)), at generation 101,816, after
  37,700 generations of chaotic life (rerun of the same seed with the state printed, `clife_R9d4_rerun.out`). Every step of such a run has positive
  probability, so from those soup states P(T = ∞) > 0 and E T = ∞ [proved by the exhibited runs], not only from the
  ring.

Consequences. `notes/skin.md` §8 step 1 (line 200) proposes killing at "the face is dead **or** the three real layers
above the coins are all dead" and says "λ < 1 is then the right conjecture". **False on hull faces**: the vertex cube
has the layer under the face alive, so that rule does not kill it at d = 4, and P(x, x) = 1 there; the repaired chain
still has λ = 1 at d = 4 (R = 5 in the kernel here; R = 5 … 17 by the exhaustive check; every odd R in the successor's
`SkinCorner`). At d = 5 the cube sits above a dead band (layers 2–4) and the repair does kill it; there the successor's
hexagon (`hull75_fw_lambda_one`) plays the same part. It is gump's own ash: the legacy side-11
cube ends as six cubes at the octahedron's vertices (NOTEBOOK, "Legacy ash"). A wrapped face has no vertex, and there a
coin-proof FIXED state must have depths 1-3 dead [proved by hand: a dead cell at depth 3 with a live depth-1 neighbour
above has 3 coins + 1 = 4 with all heads; a live depth-2 cell has two depth-3 cells under it with 3 coins each; a
depth-3 cell's count ranges over 4 consecutive values as its coins vary, so it can neither stay alive nor stay dead for
all patterns unless its real count is ≥ 6 or 0]; coin-proof oscillators were not searched for.

**D6 (major for BRIEF item 1's "wrapped faces agree"; a defect of the measuring code, not of Lean). The 45-cell
wrapped-face rows count exposure of frozen lanes.** `ofTorus H K D d` is exactly the slab chain of
`density/slab.c`: `slab_iso.py` maps the slab torus (1,4),(0,15) (and (1,4),(0,21)) onto `ofTorus 1 4 15 4`
(`1 4 21 4`) by p ↦ σ(−p) + (2,0,0) (σ the cyclic permutation of the axes) and finds every neighbour list of the 180
(252) real cells equal [measured]. Yet `ofTorus 1 4 15 4` with the row's biases (0.3779, 0.3728) run by `tlife.py`
(2,048 lanes, checked against `oracle.step`, mutant fails) gives ln τ = 9.3229 ± 0.0077 and 9.3218 (two seeds;
`tlife_1415_4*.out`) against the row's 9.3554 ± 0.0048 (`density/data/slab/slab_skin45_L4_s7404.txt`); `slab.c`
itself, rebuilt from the repository, reproduces the row bit for bit and gives 9.3225 ± 0.0105 over 200,000
generations with another seed. Where nothing can freeze the two agree: at L = 3, `ofTorus 1 4 15 3` with the row's
biases gives 9.5035 ± 0.0074 against the row's 9.5026 ± 0.0052 (`tlife_1415_3.out`; forecast F11). The cause at L = 4
[measured]: `slab.c` has no guard against a lane that never dies (`nzd.c`
has one), and on the 45-cell face at d ≥ 4 a dead band under a one-layer still life is absorbing
(`still_of_firewall`). An instrumented copy (`slab_diag.py` writes it under `research/scratch`; the original is not
touched; `slab_rows.sh`, outputs `slab_diag_*.txt`) counts lanes whose layers 0–3 stood still for ≥ 4,096 generations:

| row (`density/data/slab/`) | reported ln τ (watched) | lanes settled at the end (of 512) | exposure counted while settled | ln τ without it | the same with `nzd.c`'s face guard (period 1, 2, 12) |
|---|---|---|---|---|---|
| 45 cells, gump, s7002 | 9.3508 | 75 | 7.5% | 9.2724 | 84 lanes, 9.2606 |
| 45 cells, gump, s7003 | 9.3448 | 84 | 7.9% | 9.2626 | 92 lanes, 9.2530 |
| 45 cells, L = 3 | 9.5026 | 0 | 0 | 9.5026 | 0, 9.5026 |
| 45 cells, L = 4 | 9.3554 | 22 | 2.3% | 9.3322 | 22, 9.3322 |
| 45 cells, L = 5 | 9.3366 | 49 | 4.8% | 9.2877 | 56, 9.2819 |
| 63 cells: gump s7001, L = 4, L = 5 | 13.1599, 13.1872, 13.1608 | 0, 0, 0 | 0 | unchanged | (not rerun) |

At L = 4 all 22 settled lanes have layers 1–3 dead (the firewall: from then on the face runs alone and never
dies); in the gump row s7002 only 5 of the 75 do, the others are standing ash in layers 0–3 above deeper layers
(rerun with the band test, same numbers). In a skin row a frozen lane never ends, so the reported τ grows with the
run's length: the L = 4 row's own command at 250,000, 500,000, 1,000,000 and 2,000,000 generations reports ln τ =
9.3303, 9.3392, 9.3554, 9.3802 with 6, 11, 22, 45 frozen lanes at the end, while with the face guard it gives
9.3220, 9.3267, 9.3322, 9.3330 (`slab_runlength.out`); in a gump row it ends only
when the other face dies. Without the settled exposure the 45-cell Δ ln τ (skin − gump, both corrected) are L = 3:
+0.235, L = 4: **+0.065**, L = 5: +0.020, against the reported +0.150, +0.003, −0.016; with the face guard the hull
rows use (`nzd.c`'s `settled()`, last column): +0.245, **+0.075**, +0.025; correcting only the skin rows gives
L = 4: −0.020. The 45-cell wrapped anchor itself (gump 9.3524, both rows' faces pooled) moves to ≈ 9.26 under the
face guard, which moves the one-layer p* = 0.3550 (slope 30 per unit p) by about −0.003 [derived, not run]. So "four real layers match gump to ±0.03 on the wrapped face" holds at 63 cells (clean rows) but
at 45 cells it depends on how frozen exposure is treated, by up to 0.07; the README's "not understood" higher face
population at L = 4 (22.7 against 21.4) is the same contamination's sign. The successor's §9.3 sentence "All 117 rows
... print `settled 0` ... no simulated life got stuck" covers the `nzd.c`/`rd.c` rows only: the slab rows have no
such field. (The settled criterion is a proxy: four population counts unchanged for 4,096 generations. `nzd.c`'s guard,
`settled()`, tests the watched face's population for period 1, 2 or 12 over 4,096 generations and restarts the lane,
so the hull rows cannot carry this contamination for long. Forecasts F7–F10 in `PREDICTIONS.md`.)

**D3 (minor). The ring theorem is about one state.** `ofHull_ring_fixed` (SkinGeom.lean:326) fixes `ringState R d`
(every other real cell dead) under every ω and says nothing about the ring with cells alive below it. Under the oracle,
ring + random cells (density 0.42) at depths 1–3 under coins 0.42: after 300 generations the ring is intact in 0/40,
1/40, 0/40 runs at R = 5, 7, 9 (`still_ring.py`, part B). The rows say "every other real cell dead"; the notes' "three
dead real layers are a firewall" is the proof, not a hypothesis on other states. No defect in Lean; flagged because
"a still life that every coin pattern fixes" reads as if it were robust.

**D4 (minor). Vacuous and junk instances** [proved, `RefSkinProbe.lean`, standard axioms]:
- even R: `hFace 4 = 0`, `(ofHull 4 3).A = 0`, `(ofHull 6 2).A = 0`, no living state; the hull statements hold
  vacuously there ("every R" is every odd R in substance). `(ofTorus 0 3 2 2).A = 0`, `(ofTorus 2 1 0 2).A = 0`.
- λ = 1: the point mass on the ring state is a QSD of the face chain of `ofHull R d` (`ringMass_qsd`), and
  `Real.log (lifetime μ) = 0` for it (`ringMass_log_lifetime`: the `tsum` of the constant 1 is 0 in Lean). The rate
  theorems are safe (λ < 1 is proved before `log_lifetime` is used), but row 34's "So E T = ∞" is prose: Lean's
  `lifetime` says 0 there.
- `ofHull_lambda_one` is not vacuous: `∃ μ, IsDominantQSD μ 1` for `ofHull 5 4` (last `example`).

**D5 (hygiene).** `.lake/build/lib/lean/GumpMath/SkinTorus1011{,Data}.olean` are older than their sources (source
mtime 05:34, olean ≈ 05:25; sources equal to the committed ones). The committed source re-checks from scratch:
`cert/RefT1011_ok.lean` (data + theorem in one file) passes (24 s).

## Part 2: the successor's additions (§9 of the notes)

First read at commit 2ceef39 (07:29 UTC), then at db46bdc (09:46 UTC), when all 27 Skin modules had built `.olean`s
(14 of them the successor's: `SkinKill`, `SkinKillCert`, `SkinDepth`, `SkinDepthSmall`, `SkinTorus1014Fw(Data)`,
`SkinHullFrozen`, `SkinCorner`, `SkinUnique`, `SkinUniqueSmall`, `SkinTorus1014FwUnique`, `SkinDice`, `SkinMarg`,
`SkinDeaf`).

| addition | the Lean statement against its row and the plain claim | checked here |
|---|---|---|
| `SkinKill`: `killedBy`, `ClosedBy`, `closed_absorbing`, `bandDead`, `band_closed`, `deaf`, `fw_closed`, `fixed_lambda_one`, `frozenOK`/`frozen_spec` | **the same.** `frozenOK` asks every count of heads 0 … (number of coin neighbours, with multiplicity): sufficient, and conservative where one coin is two neighbours (row 46 says so). | read; the same `frozenOK` idea is used in `vertex/RefVertexCube.lean` |
| `SkinDepth`: `ofTorus/ofHull_firewall` (d ≥ 4), `_fw_closed` (d ≥ 1), `_no_firewall` (d = 2, 3), `_firewall_iff` | **the same as the rows; less than true for the hull**: the hull theorems need odd R ≥ 9 only because of the chosen witness cell; with the oracle the same witnesses give births at R = 5 and 7 as well (`succ_check.py`, part b: e.g. hull 5 3, face alive, all heads: 9 births in layer 2). The `iff` is structural (a closed set of dead layers exists iff d ≥ 4), and the rows say it implies nothing about rates. The successor's later `SkinDepthSmall` extends it to R = 5, 7 and says it is false at R = 3 (with d = 3, "layers 1 and 2 dead" is closed, the coin layers being cut by the hull): confirmed, 0 of the 262,144 (state, coin pattern) pairs of `ofHull 3 3` with layers 1–2 dead revives them (`r3_check.py`, `r3_check.out`). | witnesses at R = 5, 7, 9, 11 and on 5 tori, by `oracle.step` [measured] |
| `SkinTorus1014Fw`: firewall chain, thin face, d = 4 | **the same as the row**: λ ∈ [0.9287984539159817, 0.9287984539170896], ln τ ∈ (2.6422407461, 2.6422407462); built by 08:27, standard axioms (`SuccAxioms.lean`). Its data module's `.olean` is older than its source by mtime (06:09 against 06:12), the D5 pattern; the theorem's `.olean` is newer than both. | independent value from the oracle's table (`skin_ref.py fw4`, `fw4.out`): λ = 0.928798453916001212365, ln τ = 2.6422407461370625, both inside; 3,577 living states; the killing set has 0 exits; one cyclic class (912 states); the firewall chain's λ equals the face chain's to 30 digits [measured] |
| `SkinHullFrozen`: `hull54_fw_lambda_one`, `hull75_fw_lambda_one` | **the same**: both states (the vertex cube at (0,0,5); the hexagon through layers 0–2 at R = 7, d = 5) fixed by every coin pattern and living for `fwKill`. This is D2 of Part 1, found independently. | both by the exhaustive oracle check (`succ_check.py`, part a): fixed, face and band alive, still lifes of the empty lattice |
| `SkinCorner`: `vcube_fixed` (every odd R ≥ 7), `ofHull4_fw_lambda_one` (every odd R ≥ 5) | **the same**: D2 for every hull face at d = 4, by a translation to the vertex frame and a 7 × 7 × 7 kernel check; `#check` of both statements and their axioms in `SuccAxioms.out`. | exhaustive oracle check R = 5 … 17 (`vertex.py`, `vertex_z.py`); not re-proved |
| `SkinUnique`: `OneClass`, `qsd_unique`, `Data.oneClass_of` | **the same, one wording slip**: rows 62/66 call every state outside C and outside the downstream set "upstream (may lead into C)"; for `ofTorus 1 0 1 3` none of the 24 such states reaches C (classes by Tarjan, `skin_ref.py classes`, `classes.out`: C 192, downstream 232, upstream 0, neither 24). The mathematics allows both. Firewall chain at d = 4: C 912, upstream 63, downstream 2,182, neither 420 (the notes' "63 that reach it, 2,602 that cannot"). | class counts [measured] |
| `SkinDice`: `Pd`, `Pd_marg`, `Pd_rows`, `hull1_dice`, `hull1_ne`, `torus1_dice`, `torus1_ne` | **the same**: `Pd` is the product of the skin's one-cell marginals, equal to the dice arm's `Face.P` on the two 3-cell faces only (the rows say so). | the four values of `hull1_ne`/`torus1_ne` from the oracle's tables (`dice_ne.out`): 24389/125000 and 594823321/15625000000; 2198936629/15625000000 and 9125184567461/122070312500000, all equal; §6's ln τ and total variations reproduced (`dice.out`) |

| `SkinDepthSmall`: `ofHull_firewall_iff5` (every odd R ≥ 5) | **the same**; it removes the R ≥ 9 restriction noted above. | the witness cells at R = 5, 7 born under all heads (`depthsmall_check.py`, `.out`) |
| `SkinUniqueSmall`, `SkinTorus1014FwUnique`: `<name>U_unique`, `_unique_lambda` | **the same**: every QSD with λ > 0 is the dominant one, for the four face chains and the d = 4 firewall chain. | the class structure their `OneClass` marks encode: one cyclic class, every other state on no cycle (`classes.out`) |
| `SkinMarg`: `sum_heads`, `marg_binom` | **the same**: the number of heads among distinct coins of one bias is binomial; a real cell with m distinct coins has the one-cell law of a dice cell with m private coins (Vandermonde to the dice arm's two depths is not written; the docstring says so). | read only |
| `SkinDeaf`: `Deaf`, `deaf_closed`, `deaf_of_fixed`, `deaf_of_band`, `deafKill_closed`, `fw_le_deaf`, `vcube_deaf` | **the same**: "deaf" (every coin pattern gives the all-tails step along the all-tails orbit) is closed and contains the fixed and band-dead states; the vertex cube is deaf (R ≥ 7). Whether the chain killed at `deafKill` has λ < 1 is stated as open. | read only |
| added after db46bdc: `SkinDiceAll` (`pd_eq_faceP` on the 9-cell faces), `SkinMarg2` (`pd_eq_faceP2`: the dice surrogate at ρ₁ = 11/25, ρ₂ = 21/50 is the product of the one-layer skin's one-cell marginals), `SkinMarg2More` (R = 5, 7 and torus (2,0),(0,2)), `SkinDeafB` (`Deaf` decidable) | statements read; in the final axiom sweep below. The link it makes is checkable: if `Pd` = the dice arm's `Face.P` on the hull face R = 3, the lifetime of `Pd` must be the dice arm's certified one. | from `oracle.step` (marginals of each face cell under every pattern of its own coins, `marg2_check.py`, `.out`): ln τ of the product kernel = 2.483715746333, inside `hull3_tau`'s (2.4837157463, 2.4837157464) [measured] |
Axioms [proved]: the final sweep (`SkinAxiomSweep4.lean`, `SkinAxiomSweep4.out`, names in `skin_names4.txt`) over
all 31 Skin modules at 15bd178 (10:42 UTC; the four modules added after db46bdc included), 1,805 constants: axioms ⊆
{propext, Classical.choice, Quot.sound}, no declared axiom, opaque, `implemented_by`, `extern` (five `_unsafe_rec`
compiler auxiliaries of structural recursions); `grep` finds no `sorry` or `native_decide` in `GumpMath/Skin*.lean`.
At db46bdc `AxiomsSkin.lean` printed 99 theorems, all within the three (`AxiomsSkin_final.out`), and the 78 rows of
`statements_skin.json` all resolved and all appeared in it (`SkinAxiomSweep3.out` for the 27 modules then).
Rows to correct: 34 ("So E T = ∞": Lean's `lifetime` is 0 there, D4) and 62/66 ("upstream" for states that need not
lead into C).

## Checks that passed (all [measured] unless marked)

1. **Cell sets.** `python3 research/blast/ref-skin/gen_eval.py`, then Lean `#eval`s the definitions (`SkinEval.lean` →
   `SkinEval.out`); `skin_ref.py sets` (`sets.out`): for 16 skins (hull R = 1, 3, 5, 7, 9, d = 1, 2, 4; tori (1,0,1)
   d = 1–4, (2,0,2), (1,1,3), (3,2,2), (2,1,3), (4,3,2)) Lean's lists equal the sets built from the prose, no
   duplicates, face first; each wrapped layer holds one representative of each of the 3HD classes.
2. **Kernel entries.** `skin_ref.py kernel` (`kernel.out`): Lean's `Skin.next x ω` against `oracle.step` (hull: an array
   where nothing wraps; wrapped: side N = 2tHD ≥ 2d + 8, so (N/2)E1, (N/2)E2 are periods and the array holds the
   periodic configuration; each array site checked against its class) for **every (x, ω) of the four certified skins**
   and 120 random pairs on each of 12 larger skins: 38,880 pairs, 0 differences. P(x, y) is by definition the weight of
   {ω : next x ω = y}, so every kernel entry of the four certified skins equals the oracle's exactly. Negative control
   (`skin_ref.py mutant`, one offset doubled): 10,914 differ (`mutant.out`).
3. **`red` is the quotient** [measured, not proved]: `skin_ref.py red` (`red.out`): 1,200 cells of layers 3 … −2d−3 on
   four lattices: Lean's `red p` lies in p's layer and differs from p by a period vector, 1,200/1,200.
4. **What a real cell reads.** `skin_ref.py reads` (`reads.out`): in all 16 skins no real cell reads a cell of the
   vessel that is neither real nor coin; the deepest layer reads below it only coins and, on the hull, cells outside
   |x|+|y|+|z| ≤ R (dead for ever by T2).
5. **Rates.** `skin_ref.py rates` (`rates.out`): kernels from the oracle's tables, classes by Tarjan, the dominant
   class's Perron root refined by exact-residual Newton steps (residual < 1e-74):

   | skin | λ (30 digits) | Lean's λ interval | ln τ = −ln(1 − λ) | Lean's ln τ interval |
   |---|---|---|---|---|
   | torus 1 0 1 1 | 0.597683577498862441271875149 | [..4412, ..4413] ✓ | 0.910516379330518615 | (..793, ..794) ✓ |
   | torus 1 0 1 2 | 0.545206423219640145719809862 | [..1457, ..1458] ✓ | 0.787911640379719794 | (..403, ..404) ✓ |
   | torus 1 0 1 3 | 0.596219168897780335264348056 | [..3352, ..3353] ✓ | 0.906883045497606645 | (..454, ..455) ✓ |
   | hull 1 1 | 0.450700505080451238600121090 | [..2386, ..2387] ✓ | 0.599111458132348878 | (..581, ..582) ✓ |

   d = 3: 448 living states, 257 classes, the dominant one 192 states, every other class of spectral radius 0 (as the
   notes say). Killed at the empty skin, thin face: λ = 0.597683577498862441271875149 at d = 1, 2, 3 (a 6-state class);
   exact [proved by hand]: with the upper layers dead (closed by `face_closed`) the bottom layer over its coins is the
   d = 1 skin moved by (−2(d−1), 0, 0), a translation of gump that commutes with `red`. d = 4 (`skin_ref.py thin4`,
   `thin4.out`; a batched copy of `oracle.step` checked against it, mutant fails): λ = 0.928798453916001212365, ln τ =
   2.642240746137, at the face and at ∅ alike, 2,673 classes, all but the dominant one (912 states) of radius 0: every
   state dies. Survival (`skin_ref.py surv`): max over x, t ≤ 400 of P_x(T > t)/r^t = 1.51, 2.76, 6.64, 2.03 against
   Lean's constants 45, 59, 217, 36.
6. **The ring.** `still_ring.py` (`still_ring.out`): step(ring) = ring in an empty lattice (R = 5 … 11), each ring cell
   sees 3 (2 kagome neighbours + 1 across the hexagon), no dead cell more than 2: the kagome hexagon `KS6a` (NOTEBOOK,
   "Still lifes": one of the four 6-cell still lifes, ~38% of kagome ash, on all eight faces of the legacy side-9 ash).
   Ring state under fresh coins (0.42, all heads, all tails, random biases), R = 5, 7, 9, d = 4, 5: fixed every
   generation; d = 3: moved. `vertex.py` confirms "fixed by every pattern" exhaustively, R = 5 … 11, d = 4, 5.
7. **Certificates.** `make_cert_copies.py` (`cert/`): `torus1011` re-checked from source (passes) and corrupted six
   ways, each rejected: an upper-vector entry at a state that dies surely (`vu_0`), an upper entry in the dominant class
   lowered 1% (`up_0`), a lower entry raised 1% (`lo_0`), Lup one unit of 1e-19 below λ with the statement's literal
   moved too (`up_0`), Llo one unit above (`lo_0`), one coin index of the table (`tab`).
8. **Axioms.** `SkinAxiomSweep.lean` (`SkinAxiomSweep.out`, names in `skin_names.txt`); `AxiomsSkin.lean`
   (`AxiomsSkin.out`): 39 × [propext, Classical.choice, Quot.sound].
9. **The notes' other measured rows**, each reproduced by code of this directory: §3's one-layer still lifes with
   every coin tails, hull face R = 5: 7 (sizes 6, 6, 6, 9, 11, 11, 11; `face_still.py`, a face stepper checked against
   `oracle.step`, mutant fails); wrapped (2,0),(0,2): 56; (1,1),(0,3): 3; (1,0),(0,3): 15; (1,0),(0,1): 0
   (`wrapped_still.py`, oracle on the array torus); §6's dice surrogate (`skin_ref.py dice`, `dice.out`): skin/dice ln τ
   0.91051637933/1.39171779818 (torus (1,0),(0,1)), 0.59911145813/0.36098974196 (hull R = 1),
   2.32136864047/2.39461572523 (tori (1,0),(0,2) and (1,1),(0,2)), largest row total variation 0.1735, 0.2458,
   0.2154: all as printed in the notes.

## Not checked

- D1 at 63 cells for d ≤ 3, and at sizes other than 45 and 63 cells; any Lean definition of the measured chains A
  and B; why chain C is not monotone in d.
- Coin-proof oscillators (period > 1) on hull or wrapped faces; the successor's SAT claims (`skin_frozen.py`) beyond
  the instances re-checked here; a kernel proof of D2 beyond R = 5 (the successor's `SkinCorner` has it at d = 4).
- D6: whether the gump slab rows' settled stretches are permanent (only 5 of 75 have a dead band); freezes shorter
  than 4,096 generations in any row; the 45-cell wrapped rows at L = 1, 2 (they cannot freeze, but they are compared
  with the contaminated gump anchor); `rd.c`'s wrapped mode.
- `ofTorus` periodicity on lattices other than the ten tried (five with Lean's `red`, three in `wrapped_still.py`,
  (1,4),(0,15) and (1,4),(0,21) in `slab_iso.py`); no proof that `red` is the quotient in general.
- §5's and §9.6's kernel costs; the proofs of `SkinMarg` and `SkinDeaf` (statements read only).
- The chunk joining of `SkinTorus1013.lean` and `SkinTorus1014Fw.lean` was trusted to the kernel; `ChainExist.lean`
  (existence of the dominant law) was not re-read (refereed in `ref-chain/`).
