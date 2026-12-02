# Review of the Lean skin chain (agent `leanskin`, `research/blast/lean/mathlib/GumpMath/Skin*.lean` at d353469)

Referee `ref-skin`, 2026-12-02. Everything below was rebuilt from `reference/oracle.py` and the prose of
`notes/skin.md` / `docs/AUTOMATON.md`; `skin_lib.py`, `skin_numpy.py`, `skin_cert.py` were not imported or run.
All commands from the repository root; Lean files with `cd research/blast/lean/mathlib && lake env lean <file>`.

## Verdict per group

| group (headline claim) | Lean says, against the row and the plain claim | status |
|---|---|---|
| 1. `SkinDef`: P, rows sum to 1, independent coins, ∅ absorbing, dominant law | **the same.** P is `Gump.step` on `cfg x ω`; `weight_cylinder` is the full product formula on every cylinder (mutual independence with the given marginals), nothing weaker; `exists_dominant` is `exists_qsd` with the chain arm's strong `IsDominantQSD` (max over all QSDs, λ ≥ Q u u, decay rate). When λ = 1 it may return a point mass on debris (probe 3). | holds [proved, kernel; the definition matches the oracle, measured] |
| 2. `SkinGeom`: ≤ 3 coin neighbours, P(∅,∅) = 1, a dead face stays dead, every R and every H, K, D, d ≥ 1 | **the same as the rows, a little less than "every hull face"**: `ofHull R` is the octahedron centred at a cube centre; even R gives an empty skin (statements vacuous); hulls centred at a vertex (even-side cubes) are not covered; H = 0 or D = 0 give an empty skin. **For hull faces the Lean skin is not the chain that was measured** (D1). | holds; D1, D4 |
| 3. Death not certain from depth four on (the ring) | **the same as the rows**, quantified over every coin pattern for the single state "ring alive, every other real cell dead" (the three dead layers are in the state, not a hypothesis on others). `ofHull_lambda_one` follows for `faceChain` (killed at the face's death, bias 21/50). The ring is the kagome hexagon `KS6a`, the commonest ash of gump. **The notes' reading of it is too narrow**: a second debris, the closed cube `S6a` at the octahedron's vertex, is also fixed by every coin pattern at d ≥ 4 with a LIVE layer under the face, is reached from soups, and defeats the proposed repair (§8 step 1) (D2). | holds; D2 |
| 4. Four certified rates at 21/50 | **the same**: every certified digit of λ (19) and ln τ (10) agrees with an independent 30-digit computation from the oracle's own kernel; survival constants are valid (loose); a corrupted certificate is rejected in all six ways tried. The "killed at ∅" remark (0.5976835775 at d = 1, 2, 3) is right to 30 digits (and exact by translation). | holds |
| hygiene | 716 constants of the 13 Skin modules: axioms ⊆ {propext, Classical.choice, Quot.sound}; no declared axiom, opaque, `implemented_by`, `extern`, `sorry`, `native_decide`; the four `_unsafe_rec` are compiler auxiliaries of structural recursions. All 39 names of `AxiomsSkin.lean` and `statements_skin.json` resolve, one-to-one. | holds; D5 |

## Defects, ranked

**D1 (major, for "IS a face of gump", hull faces only). `ofHull R d` is not the hull chain the measurements ran.**
[proved by reading the definitions; counts measured] `SkinFaces.lean:44-47` puts every hull cell at depth d and d+1
under the watched face, rim included, into coins, and has no other face. The measured hull chains
(`research/blast/density/README.md`, third task §2, the source of BRIEF item 1's numbers) are column A: coins at depth ≥ d
under the watched face **and ≥ 3 under each of the other seven faces**; column B: coins at depth ≥ d under **every**
face; in both all eight faces are real and another face's death ends a life. The brief's sentence ("replace every cell
at depth ≥ d under the watched hull face") is what Lean implements; the code did not do that. Size of the difference
(`python3 research/blast/ref-skin/rim_freeze.py rim`, output `rim_freeze.out`):

| R (face) | d | ofHull coins | of them real gump cells in A / in B | ofHull real cells that read one of those (of all real) |
|---|---|---|---|---|
| 9 (45) | 1 | 99 | 93 / 39 | A 45 of 45, B 27 |
| 9 (45) | 4 | 114 | 96 / 108 | A 87 of 198, B 99 |
| 11 (63) | 4 | 162 | 123 / 144 | A 111 of 276, B 132 |

At R = 9, d = 4, column B's coins are only the six faces of the central cube (depth ≥ 4 under every face ⇔
|x|+|y|+|z| ≤ 1). How much the lifetime of `ofHull 9 4` differs from A's is **not measured**. The wrapped skin
`ofTorus` has no rim and is the slab chain of `density/slab.c` (layers ≥ L coins, top layer the face) up to the
per-depth biases [checked by reading `slab.c`'s header only]. Fix: say in the notes and rows that `ofHull` is a third
chain ("C": watched face's d layers real, everything under them coins, no other faces), or define A and B in Lean.

**D2 (major, for §3's reading and for next step 1). A vertex cube is debris no coin reaches, with a live layer under
the face, and it is reached from soups.** The state "the six faces of the cube centred at (R−1, 0, 0) alive, every other
real cell dead" (three cells in the face, three at depth 1) is fixed by **every** coin pattern in `ofHull R d` for
R = 5, 7, 9, 11 and d = 4, 5, and moved by some pattern for d = 2, 3 [proved by exhaustive check: each real cell's next
state depends on x and its own ≤ 3 coins (`ofHull_three`), and every real cell was stepped by `oracle.step` under all
≤ 8 patterns of its own coins; `python3 research/blast/ref-skin/vertex.py`, `vertex.out`; not in Lean]. It is the
closed cube `S6a` at an octahedron vertex, the legacy side-11 ash (NOTEBOOK, "Legacy ash"). Consequences:
- From soups the face of `ofHull 5 4` freezes into it: 1 of 400 lives (seed 11, `capped.py 400 11 2000`, `capped.out`:
  the live cells at generation 2,000 are exactly (3,0,0), (4,±1,0), (4,0,±1), (5,0,0), fixed by every pattern),
  2 of 300 others ended neither by death nor by a firewall within 20,000 generations (`rim_freeze.py freeze`; mean
  life 50.7). Every transition of such a run has positive probability, so from those soup states P(T = ∞) > 0 and
  E T = ∞ [proved by the exhibited run], not only from the ring.
- `notes/skin.md` §8 step 1 proposes killing at "the face is dead or the three real layers above the coins are all
  dead" and says "λ < 1 is then the right conjecture". **False on hull faces**: the vertex-cube state has depth 1
  alive, so it is not killed by that rule, and P(x, x) = 1 at it; the repaired chain still has λ = 1 for every odd
  R ≥ 5 checked, d = 4, 5. Any repair must remove absorbing (and, likely, other coin-proof) debris, not only firewalls.
- §3's "for d ≥ 4 the rate the measurements see ... is the eigenvalue of the chaotic class": the chaotic class must be
  isolated from more than the firewall states; not addressed.

**D3 (minor). The ring theorem is about one state.** `ofHull_ring_fixed` (SkinGeom.lean:326) fixes `ringState R d` (every
other real cell dead) under every ω; it says nothing about the ring with anything alive below it, and the oracle
shows that is not a theorem one could hope for: ring + random cells (density 0.42) in depths 1–3 under coins 0.42,
after 300 generations the ring is intact in 0/40, 1/40, 0/40 runs at R = 5, 7, 9 (`still_ring.py`, part B). The rows say
this correctly ("every other real cell dead"); the notes' "three dead real layers are a firewall" is the proof, not a
hypothesis on other states. No defect in Lean; flagged because the headline "a still life that every coin pattern
fixes" reads as if it were robust.

**D4 (minor). Vacuous and junk instances.** [proved, `RefSkinProbe.lean`, compiles, standard axioms]
- even R: `hFace 4 = 0`, `(ofHull 4 3).A = 0`, `(ofHull 6 2).A = 0`, and the face chain has no living state, so
  `ofHull_three/empty/face_closed` hold vacuously ("every R" is every odd R in substance); `(ofTorus 0 3 2 2).A = 0`,
  `(ofTorus 2 1 0 2).A = 0`.
- with λ = 1 the point mass on the ring is a QSD (`ringMass_qsd`), and `Real.log (lifetime μ) = 0` for it
  (`ringMass_log_lifetime`: the `tsum` of the constant 1 is 0 in Lean). The rate theorems are safe (they prove λ < 1
  first, `log_lifetime` needs it), but row 34's "So E T = ∞" is a gloss: Lean's `lifetime` would say 0 there.
- `ofHull_lambda_one` is not vacuous: `∃ μ, IsDominantQSD μ 1` for `ofHull 5 4` (last `example` of the probe).

**D5 (hygiene, minor).** `GumpMath/SkinTorus1011.olean` and `SkinTorus1011Data.olean` are older than their sources
(source mtime 05:34, olean ≈ 05:25; content equal to the committed 332df83). The committed source re-checks from scratch:
`cert/RefT1011_ok.lean` (data + theorem in one file) passes in 24 s.

## What was checked, with commands (all [measured] unless marked)

1. **Cell sets.** `python3 research/blast/ref-skin/gen_eval.py` writes `SkinEval.lean`; Lean `#eval`s the definitions
   (`SkinEval.out`); `python3 research/blast/ref-skin/skin_ref.py sets` (`sets.out`): for 16 skins (hull R = 1, 3, 5, 7, 9
   with d = 1, 2, 4; tori (1,0,1) d = 1–4, (2,0,2), (1,1,3), (3,2,2), (2,1,3), (4,3,2)) Lean's real and coin lists equal
   the sets built from the prose, no duplicates, face first; each wrapped layer holds one representative of each of the
   3HD classes. 0 mismatches.
2. **The kernel.** `skin_ref.py kernel` (`kernel.out`): Lean's `Skin.next x ω` against `oracle.step` on an array torus
   (hull: nothing wraps; wrapped: side N = 2tHD ≥ 2d + 8, so that (N/2)E1, (N/2)E2 lie in the period lattice and the
   array holds the periodic configuration; every array site checked to agree with its class). **Every (x, ω) of the four
   certified skins** (64 + 512 + 4,096 + 32,768) and 120 random pairs on each of 12 larger skins: 38,880 pairs, 0
   differences. Since P(x, y) is by definition the weight of {ω : next x ω = y}, every kernel entry of the four
   certified skins equals the oracle's exactly. Negative control (`skin_ref.py mutant`, one coplanar offset of axis X
   doubled): 10,914 of 38,880 differ (`mutant.out`).
3. **`red` is the quotient** [measured, not proved]: `skin_ref.py red` (`red.out`): 1,200 cells of layers 3 … 1 − 2(d+2)
   on four lattices: Lean's `red p` is in p's layer and differs from p by a period vector, 1,200/1,200. Together with 2,
   the wrapped `cfg` is gump on the periodic configuration, for the lattices tried.
4. **What a real cell reads.** `skin_ref.py reads` (`reads.out`): no real cell of any of the 16 skins reads a cell of the
   vessel that is neither real nor coin; the deepest layer reads below it only coins and, on the hull, cells outside
   |x|+|y|+|z| ≤ R (dead for ever by T2).
5. **Rates.** `skin_ref.py rates` (`rates.out`): kernels from the oracle's tables (not Lean's), classes by Tarjan, the
   dominant class's Perron root refined by exact-residual Newton steps (residual < 1e-74):

   | skin | λ (oracle, 30 digits) | Lean's interval | ln τ = −ln(1−λ) | Lean's interval |
   |---|---|---|---|---|
   | torus 1 0 1 1 | 0.597683577498862441271875149 | [..412, ..413] ✓ | 0.910516379330518615 | (..793, ..794) ✓ |
   | torus 1 0 1 2 | 0.545206423219640145719809862 | [..457, ..458] ✓ | 0.787911640379719794 | (..403, ..404) ✓ |
   | torus 1 0 1 3 | 0.596219168897780335264348056 | [..352, ..353] ✓ | 0.906883045497606645 | (..454, ..455) ✓ |
   | hull 1 1 | 0.450700505080451238600121090 | [..386, ..387] ✓ | 0.599111458132348878 | (..581, ..582) ✓ |

   Class structure as the notes say (d = 3: 448 living, 257 classes, dominant 192; every other class has spectral
   radius 0). Killed at the empty skin, thin face: λ = 0.597683577498862441271875149 at d = 1, 2, 3 (dominant class of 6
   states), equal to 30 digits; exact [proved, by hand]: with the upper layers dead (closed by `face_closed`) the bottom
   layer over its coins is the d = 1 skin moved by (−2(d−1), 0, 0), a translation of gump commuting with `red`.
   Survival: `skin_ref.py surv` (`surv.out`): max over x and t ≤ 400 of P_x(T > t)/r^t = 1.51, 2.76, 6.64, 2.03 against
   Lean's 45, 59, 217, 36.
6. **The ring.** `still_ring.py` (`still_ring.out`): step(ring) = ring in an empty lattice (R = 5…11), each ring cell
   has 3 live neighbours (2 kagome + 1 across), no dead cell more than 2: the kagome hexagon `KS6a`
   (NOTEBOOK "Still lifes": one of the four 6-cell still lifes; ~38% of kagome ash; on all eight faces of the legacy
   side-9 ash). Ring state under fresh coins (0.42, all heads, all tails, random biases), 1,000/200 generations × 5
   seeds, R = 5, 7, 9, d = 4, 5: fixed every generation; d = 3: some draws move it. `vertex.py` confirms "fixed by
   every pattern" exhaustively for R = 5…11, d = 4, 5, and "moved" for d = 2, 3.
7. **Certificates.** `make_cert_copies.py` (`cert/`): `torus1011` re-checked from its source (passes) and corrupted:
   one upper-vector entry at a state that dies surely (rejected by `vu_0`), an upper entry in the dominant class
   lowered 1% (rejected by `up_0`), a lower entry raised 1% (`lo_0`), Lup one unit of 1e-19 below λ with the statement's
   literal moved too (`up_0`), Llo one unit above (`lo_0`), one coin index of the table (`tab`, then the row checks).
8. **Axioms.** `SkinAxiomSweep.lean` (`SkinAxiomSweep.out`, names in `skin_names.txt`); `lake env lean AxiomsSkin.lean`
   (`AxiomsSkin.out`): 39 × [propext, Classical.choice, Quot.sound].

## Not checked

- Any Lean proof of D2 (the vertex cube is checked exhaustively in Python with the oracle, not in the kernel); other
  coin-proof debris (edge structures, oscillators) was not searched for; how often soups freeze at R ≥ 7 (0 of 100 at
  R = 7 in 20,000-generation lives).
- The lifetime of `ofHull 9 4` or `ofHull 11 4` against columns A and B (D1's size in ln τ).
- `notes/skin.md` §3's still-life counts (7, 56, 3, 15), §6's dice comparison, §6's d = 4 thin-face λ (see
  `thin4.out` if present), §5's kernel costs.
- `ofTorus` periodicity was tested on 5 lattices only; no proof that `red` is the quotient in general.
- Lean statements were read for the four rate theorems, `SkinDef`, `SkinChain`, `SkinGeom`, `SkinFaces`, `SkinRate`;
  the chunked row theorems of `SkinTorus1013.lean` were trusted to the kernel (their joining is by `rows_step`).
- The `IsDominantQSD` existence proof (`ChainExist.lean`) was not re-read (refereed earlier, `ref-chain/`).
