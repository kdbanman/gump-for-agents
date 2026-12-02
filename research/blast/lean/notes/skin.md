# The skin chain: the first lifetime theorems about gump's own rule (Lean arm, agent `leanskin`, 2026-12-02)

Every earlier lifetime theorem here is about the dice surrogate (private coins; not gump). This note is about the
chain that the measurements of 2026-11-24 say **is** a face of gump: d real layers evolving by gump's rule itself
over cells that are fresh independent coins every generation. It is now a Lean object defined through `Gump.step`,
with its first theorems. Files (all new): `mathlib/GumpMath/Skin*.lean` (13 modules), `mathlib/AxiomsSkin.lean`,
`statements_skin.json` (39 rows in `STATEMENTS.md`, one for each theorem of `AxiomsSkin.lean`), `skin_lib.py`,
`skin_cert.py`, `skin_numpy.py`, `skin_validate.py`, this note.

Kernel tier only: every check is `decide +kernel`; no other decision tier, no new axiom; `lake env lean
AxiomsSkin.lean` prints `[propext, Classical.choice, Quot.sound]` for each of its 39 theorems.
`sh research/blast/lean/check.sh --mathlib` passed at 05:35 UTC on 2026-12-02 with these files (about 80 s, everything
already built: "mathlib package: 279 theorems, no sorry, no axiom beyond the standard three", "lean: all checks
passed"). Labels: **[proved]** = kernel-checked Lean theorem; **[measured]** = computed by a program (numpy), not
proved. Not refereed.

## 1. The definition (`SkinDef.lean`): nothing is transcribed

A `Skin` is two lists of points of gump's lattice, `real` (A cells) and `coin` (M cells), and a map `red` (the
identity on a free skin; the representative modulo the period lattice on a wrapped one). For a state x < 2^A (bit
i = real cell i alive) and a coin pattern ω < 2^M (bit j = coin j heads):

- `cfg x ω : Gump.Config`: a point is alive iff its representative is a real cell whose bit is set in x or a coin
  cell whose bit is set in ω; every other point is dead;
- `next x ω`: the bit mask of `Gump.step (cfg x ω)` at the real cells;
- `weight ρ ω = Π_j (ρ_j if bit j of ω else 1 − ρ_j)`; `P ρ x y = Σ_{ω < 2^M} [next x ω = y] · weight ρ ω`, a matrix
  over ℚ on `Fin (2^A)`.

So the tie to gump is the definition: `P` calls `Gump.step` of `Gump/Basic.lean`, the function `check.sh` ties to
`reference/oracle.py` and to the 2012 logs. A wrapped skin reads a cell through `red`: it is `Gump.step` on a
configuration of the whole lattice that repeats, the right-hand side of `Torus.lift_tstep`, not the oracle's array
torus (§7).

Skins under faces (`SkinFaces.lean`), real cells listed face first:
- `ofHull R d`: real = the cells of |x|+|y|+|z| ≤ R in the layers x+y+z = R, …, R − 2(d−1); coins = the layers
  R − 2d and R − 2d − 2; no reduction (`mem_octCells`: the list is exactly the hull's cells).
- `ofTorus H K D d`: real = layers 1, −1, …, 3 − 2d of the slab modulo the period lattice (H,K),(0,D) (the dice
  arm's `gridCells`, `torus`, moved layer by layer by (−2,0,0)); coins = the next two layers.

## 2. What is proved, and for which skins

**For every skin** (any two lists, any `red`), all biases **[proved]**: `skin_rows_sum_one` (rows sum to 1);
`skin_kernel_nonneg`; `weight_cylinder` (**the coins are independent with biases ρ**: for any choice of faces of
any subset of the coins, the total weight of the patterns that agree is the product of those coins'
probabilities; the probability space is the finite set of coin patterns with these weights, nothing more);
`P_eq_filter` (P(x, y) is the weight of the event "the next real state is y"); `empty_of_three` (the empty state
is absorbing whenever no real cell is a coin cell and each has at most three coin neighbours); `Skin.killed`,
`exists_dominant`, `skin_face_death` (the chain killed at the death of its first F real cells is a `KilledChain` of
`ChainTilt.lean` and has a dominant quasi-stationary law; needs one living state).

**For every skin whose coins lie at or below a level along a body diagonal** (`Layered`) **[proved]**:
`Layered.coin_nbrs_le_three` (a real cell above the coins has at most three coin neighbours: T1's 2 + 1);
`Layered.dead_above` (T2 for the skin: a state dead above a level stays dead above it whatever the coins show);
`Layered.empty_absorbing`; `Layered.face_closed`; `Layered.next_of_firewall`, `Layered.still_of_firewall` (T3 for
the skin: live cells more than three layers above the coins evolve as if every coin showed tails).

**For `ofHull R d` and `ofTorus H K D d`, every R, every H, K, D, every d ≥ 1, all biases** **[proved]**:

| statement | Lean |
|---|---|
| the coins are the two layers under the real ones | `ofHull_layered`, `ofTorus_layered` |
| every real cell has at most three coin neighbours | `ofHull_three`, `ofTorus_three` |
| P(∅, ∅) = 1: every coin pattern sends ∅ to ∅ | `ofHull_empty`, `ofTorus_empty` |
| **a dead face stays dead**: the states with an empty top layer are closed | `ofHull_face_closed`, `ofTorus_face_closed` |

**For `ofHull R d`, odd R ≥ 5, d ≥ 4** **[proved]**: death is not certain (§3).
**For four small skins** **[proved]**: λ, ln τ and certain death (§4).

**Which killing.** The brief asked for the chain killed at the empty skin. Its eigenvalue is not the face's rate:
on the thinnest wrapped face it is 0.5976835775 for d = 1, 2 and 3 alike **[measured]** (`skin_numpy.py`),
because a face that has died leaves the layers beneath it running as the skin one layer thinner, and at d = 2, 3
that remnant outlives the face. The lifetime the measurements are about is the face's: T = the first generation
at which the top layer is empty. `Skin.killed ρ F` kills at "the first F real cells are dead": with F = the
face's size that is the face's death (absorbing by `face_closed`), with F = A the empty skin. Every number in §4
is for the face's death.

## 3. The still life no coin reaches: death is not certain from depth four on **[proved]**

*Which skin.* `ofHull R d` for every odd R ≥ 5 and every d ≥ 4: the hull face x+y+z = R with d real layers
(4 layers is the depth at which the skin reproduces gump's face to 1%, brief item 1).

*Which cells.* The six face cells (R−5,1,4), (R−5,2,3), (R−4,0,4), (R−4,2,2), (R−3,0,3), (R−3,1,2)
(`ringCfg_iff`): a hexagon ring in the layer x+y+z = R, each cell seeing exactly three of the others.

*What is proved.*
- `ring_still`: the ring is a still life of gump in the whole lattice (kernel at R = 5, then `step_act`).
- `ofHull_ring_fixed`: the state `ringState R d` (the ring alive, every other real cell dead) is sent to itself by
  **every** coin pattern; P(ring, ring) = 1 for all biases. The three real layers under the face are dead and are
  a firewall (T3, `band_sealed`); the coins sit beneath it and can neither be felt by the ring nor start a birth.
- `ofHull_ring_forever`: in the face chain, P_ring(T > t) = 1 for every t. `ringState_living`: the ring state has
  a live face cell. `ofHull_lambda_one`: every dominant quasi-stationary law of that chain has **λ = 1 exactly**.

*What it means for "death is certain".* The brief's item 2 (from every state the empty state is reached with
positive probability, hence λ < 1 and E T < ∞) is **false** for these skins: from the ring state the face never
dies and E T = ∞. So for d ≥ 4 the rate that the measurements see is **not** the dominant eigenvalue of the
skin chain (that is 1, carried by debris such as the ring): it is the eigenvalue of the chaotic class, a
subdominant one, and a theorem "ln τ = −ln(1 − λ)" for d ≥ 4 has to name that class (§8, step 1). For d ≤ 3
three dead layers do not fit under a live face; there death is certain **[proved]** on the four skins of §4 and
**open** in general.

Also **[measured]** (`python3 skin_numpy.py --still`): with all coins tails the 18-cell hull face R = 5 has 7
one-layer still lifes (three rings among them), the wrapped faces (2,0),(0,2), (1,1),(0,3), (1,0),(0,3) have 56, 3
and 15. So the same holds on wrapped faces of 9 cells and more at d ≥ 4 by `still_of_firewall`; no wrapped
instance is stated in Lean. On the thin face (three cells a layer) there is none: at d = 4 every state reaches a
dead face [measured]. The obstruction to a one-step proof of certain death at d = 1, as a fact: the two coins
one layer down are each shared by two face cells; a live cell with two live neighbours dies only if its three
coins all show tails, a live cell with three only if all show heads, so neighbours of those two kinds cannot
both be killed in one generation.

## 4. The four certified rates (`skin_cert.py`; `SkinTorus1011/1012/1013.lean`, `SkinHull11.lean`)

Coins of bias 21/50 = 0.42 (gump's mean density at depths 3 to 5 under the 63-cell hull face is 0.4149 to
0.4166). Chain killed at the face's death (`faceChain`). Each theorem `<name>_rate` says **[proved]**: a dominant
quasi-stationary law exists; **every** dominant law has λ in the interval and ln τ in the interval
(τ = E_μ T = Σ_t P_μ(T > t)); every quasi-stationary law has λ ≤ the upper end; and P_x(T > t) ≤ C·r^t from
every state with a live face cell (so the face dies with probability 1 and E_x T < ∞).

| skin (real cells, living states, coins) | theorem | λ ∈ **[proved]** | ln τ ∈ **[proved]** | numpy λ, ln τ **[measured]** | survival **[proved]** | build |
|---|---|---|---|---|---|---|
| `ofTorus 1 0 1 1` (3, 7, 6) | `torus1011_rate` | [0.5976835774988624412, …413] | (0.9105163793, 0.9105163794) | 0.5976835774989, 0.9105163793 | ≤ 45·0.62^t | 13 s |
| `ofTorus 1 0 1 2` (6, 56, 6) | `torus1012_rate` | [0.5452064232196401457, …458] | (0.7879116403, 0.7879116404) | 0.5452064232196, 0.7879116404 | ≤ 59·0.57^t | 24 s |
| `ofTorus 1 0 1 3` (9, 448, 6) | `torus1013_rate` | [0.5962191688977803352, …353] | (0.9068830454, 0.9068830455) | 0.5962191688978, 0.9068830455 | ≤ 217·0.62^t | 267 s |
| `ofHull 1 1` (3, 7, 3) | `hull11_rate` | [0.4507005050804512386, …387] | (0.5991114581, 0.5991114582) | 0.4507005050805, 0.5991114581 | ≤ 36·0.48^t | 11 s |

numpy: `python3 research/blast/lean/skin_numpy.py` (dense eigenvalues of the kernel built by `skin_lib.py`,
seconds). The numpy λ is each certified interval rounded to 13 digits, and the numpy ln τ is an end of each
certified interval (10 digits): no disagreement at the precision numpy prints. `ofHull 1 1` is the three cells (1,0,0), (0,1,0), (0,0,1) over the three
cells of the opposite face of one cube as coins: the smallest hull skin with any coin. (`ofHull 1 2` has no coin:
it is the six faces of one cube, deterministic, and the cube's still life never dies.)

The certificate (in the style of `DiceHull3.lean`, with three differences). (i) The kernel is not a product, so a
row is (Q v)(x) = Σ_ω weight(ω) v(next x ω), a sum over the 2^M coin patterns (`Data.sumCoins`), with `next`
computed from tables the kernel first checks against the definition (`Data.tabOK`, `next_eq`: the table stepper
is `Gump.step` on `cfg x ω`). (ii) The chains have many classes (257 at d = 3, one of them dominant, 192 states)
and many states that cannot reach the dominant class (256 at d = 3), where the Perron vector vanishes; the upper
vector is the Perron vector plus a resolvent solution on those states, and the lower bound is proved for the
**dominant** law through its decay clause (`dominant_ge`), not for every law. (iii) Vectors are packed into one
natural number (`Data.pk`, 256 bits per state): one shift and one remainder per lookup.

## 5. What the kernel cost, as facts

- List-valued tables and a binary tree for the vector: 164 s for the 56 × 64 × 3 row terms of d = 2 (15 ms a
  term). Counts by shifts and the rule as one shift (`rule_code`: bit 2n + s of 3968): 43 s. Packed vector: 24 s.
- **Memory is per declaration.** The d = 3 check with one declaration per pass passed 8.5 GB after 100 s of CPU and
  was stopped: the kernel keeps every reduced term of a declaration (about 85 MB per CPU-second here). In chunks
  of 64 rows, one declaration each (`Data.rowsFrom`, joined by `rows_step`), it builds in 267 s with no memory
  pressure. So 4,096 states (d = 4 on the thin face, 3,584 living) is a matter of time, not memory: about 190
  chunks of about 13 s by this method. Not run.
- Each arithmetic operation written with notation costs the kernel about 10 µs (instance unfolding); a packed
  lookup costs about 20 µs; the recursion over coins about 85 µs per pattern [measured on scratch files, load 7].
- The 9-cell hull face at d = 1 reads 15 coins: 2^15 patterns for each of 512 states, about 50 million row terms
  for three passes. Out of reach of this method; it needs the sum over coins factored along the face. Not written.

## 6. The skin against the dice surrogate **[measured]**

`skin_numpy.py` (`--long` for the 6-cell face) prints, for d = 1, the dice surrogate on the same face at the same
bias (each cell's coin neighbours made private: the product kernel of the skin's one-cell marginals):

| face | skin ln τ | dice ln τ | largest total variation between a row of the two kernels |
|---|---|---|---|
| torus (1,0),(0,1) | 0.9105163793 | 1.3917177982 | 0.1735 |
| hull R = 1 | 0.5991114581 | 0.3609897420 | 0.2458 |
| torus (1,0),(0,2) and (1,1),(0,2) | 2.3213686405 | 2.3946157252 | 0.2154 |

Sharing the coins shortens the life on the wrapped faces and lengthens it on the hull face of three cells.
Also [measured]: thin face d = 4, λ = 0.9287984539, ln τ = 2.6422407461 (killed at the face or at ∅ alike);
torus (1,0),(0,2) d = 2, ln τ = 2.3221275893. The exact relation (equal one-cell marginals, different joint law)
is not stated in Lean.

## 7. Not proved, not checked

- **Uniqueness** of the quasi-stationary law (brief item 4). These chains are not "one class plus surely-dying
  states", which is what `one_class` and `qsd_exists_unique` need. On the four certified skins every class but the
  dominant one is a single state that cannot return to itself [measured], so the law with λ > 0 should be unique;
  the abstract lemma for "one returning class, the rest transient" is not written.
- **Death certain for d ≤ 3** in general; any infinite family. Only the four skins of §4.
- **The chaotic class's eigenvalue** for d ≥ 4, which is what the measurements see (§3).
- That `ofTorus`'s `red` identifies exactly the points differing by the period lattice (the dice arm proves it for
  its own layer, `Tr_shift`, `Tr_sub` in `DiceTorusReg.lean`; here it is applied layer by layer and only its
  layer-preservation is proved), and any identification with the oracle's array torus `Torus.tstep`.
- That the chain killed at the empty skin has the d = 1 eigenvalue at d = 2, 3 on the thin face ([measured] only).
- The dice relation (brief item 4) and every row of §6: numpy only.
- `skin_lib.py` (the Python mirror; Lean trusts it for nothing, the kernel checks every table against
  `Gump.step`) equals `reference/oracle.py` state for state **[measured]** (`python3 skin_validate.py`, 10 s: 300
  random (state, coins) pairs each on the thin wrapped face at d = 1 to 4 and on hull skins R = 1, 3, 5, no
  mismatch; with one neighbour index changed it fails on 36 to 64 pairs of 300). Wrapped faces other than the
  thin one are not covered by that test; the [measured] rows for (1,0),(0,2) and the still-life counts rest on
  the same code without it.
- No referee has read these statements. New definitions to read first: `Skin.cfg`, `Skin.next`, `Skin.P`,
  `Skin.Living`, `Skin.killed`, `faceChain`, `ofHull`, `ofTorus`, `ringState`.

## 8. State and next steps (for a successor)

State: everything above is committed; `check.sh --mathlib` passes; all `Skin*` modules are built in the shared
tree. Build one module at a time (`lake build GumpMath.SkinTorus1013`; the others in seconds). A change to
`SkinDef.lean` or `SkinChain.lean` rebuilds the four certified modules (about 6 minutes in all). `skin_cert.py`
rewrites a data file and a theorem file per skin and verifies the certificate in exact arithmetic first.

Next steps, in the order of what they would buy:
1. **The chain the measurements are about for d ≥ 4.** Kill at "the face is dead **or** the three real layers
   above the coins are all dead" (both closed sets: `face_closed`, `next_of_firewall`). After the second event the
   layers above evolve deterministically for ever, so this is the chaotic class with debris removed; λ < 1 is then
   the right conjecture, and the measured ln τ is −ln(1 − λ) of this chain. `Skin.killed` takes a number F of
   leading cells; it needs a version with an arbitrary decidable closed set.
2. **d = 4 on the thin face** (4,096 states): `python3 skin_cert.py torus 1 0 1 4` needs a faster Perron step
   (the second eigenvalue is 0.927 against 0.929: exact power iteration is too slow; take the float eigenvector
   and 10 digits), then about 40 minutes of kernel in 64-row chunks. Faster kernel: evaluate all cells at once on
   a number with 16-bit fields (counts added per coin, thresholds by adding constants, the alive bits gathered
   by one remainder modulo 2^16 − 2); the correctness proof of that packing is the work.
3. **The 9-cell hull face** (`ofHull 3 1`, 15 coins read): factor the sum over coins (each cell reads three), or
   check rows up to the triangle's six symmetries; neither is written.
4. **Uniqueness**: an abstract lemma for a killed chain with one returning class and transient states elsewhere,
   then a reachability certificate per skin (the `Link*` files show the pattern).
5. **Death certain for d ≤ 3**: a coin strategy that empties the face from every state. At d = 1 the private
   coin two layers down gives each cell one free head; a two-generation argument is the first thing to try.
6. **The dice relation in Lean**: Σ_{y ∋ i} P(x, y) = `Face.a` for d = 1 (use `P_mul` with an indicator and
   `aliveProb_eq`), and one entry where the two kernels differ.
7. `ofTorus` periodicity from `Tr_shift`; `skin_validate.py` for wrapped faces other than the thin one (they need
   an array torus whose periods contain the face's lattice).

## Reproduce

    cd research/blast/lean
    python3 skin_cert.py torus 1 0 1 3        # certificate + theorem file; also torus 1 0 1 1, torus 1 0 1 2, hull 1 1
    python3 skin_numpy.py                     # floating-point λ and ln τ; --long, --still as in §3 and §6
    python3 skin_validate.py                  # the Python mirror against reference/oracle.py, with a mutant
    cd mathlib && lake build GumpMath.SkinTorus1013 && lake env lean AxiomsSkin.lean   # one module at a time
    sh research/blast/lean/check.sh --mathlib

## 9. The firewall chain, and three layers against four (2026-12-02, the successor of `leanskin`)

**In short.** (1) With d ≥ 4 real layers the three just above the coins, once dead, stay dead and make the skin
deaf to the coins; with d = 2, 3 no set of real layers below the face is closed: a closed one exists iff d ≥ 4, on
every wrapped face and every hull face of odd R ≥ 5 [proved]. (2) The chain killed at "face dead or band dead" has
a certified rate on the thin wrapped face at d = 4 (λ = 0.928798453916 to 12 digits, the face chain's) and a
unique quasi-stationary law there [proved]; on hull skins it still has λ = 1, for every R at d = 4 (the cube at
the hull's vertex) and at d = 5 (a ring on the next face), because the hull truncates the coin layers [proved];
the next closed set, deaf states, is closed, decidable and contains all of these [proved]; the simulations are not
affected (their vessel is the whole hull; no stuck run in 117 rows) [measured]. (3) Uniqueness of the
quasi-stationary law for every chain with one returning class, and for the five certified skins [proved].
(4) The skin's one-cell marginals are the dice surrogate's cell laws for every skin, and the dice arm's certified
surrogates (9 to 30 cells, ρ₁ = 11/25, ρ₂ = 21/50) are exactly the product of gump's one-layer skin's one-cell
marginals; the skin's own joint law is different (proved on two 3-cell faces) [proved].

New files: `mathlib/GumpMath/SkinKill.lean`, `SkinKillCert.lean`, `SkinDepth.lean`, `SkinTorus1014Fw.lean` with
`SkinTorus1014FwData.lean`, `SkinHullFrozen.lean`, `SkinCorner.lean`, `SkinUnique.lean`, `SkinUniqueSmall.lean`,
`SkinTorus1014FwUnique.lean`, `SkinDice.lean`, `SkinMarg.lean`, `SkinDiceAll.lean`, `SkinMarg2.lean`, `SkinMarg2More.lean`, `SkinDeaf.lean`, `SkinDeafB.lean`,
`SkinDepthSmall.lean`; `skin_fwcert.py`, `skin_frozen.py`, `skin_unique.py`; rows in
`statements_skin.json` (sections "The chain killed at a closed set …" to "Item 4 …"), theorems in `AxiomsSkin.lean`. Nothing of sections 1 to 8 was changed. Labels as above: **[proved]** = kernel-checked
Lean theorem (kernel tier only, `decide +kernel`, standard axioms); **[measured]** = exact or floating-point
computation by a program, not checked by Lean; **[argument]** = a proof written here, not formalised.
`sh research/blast/lean/check.sh --mathlib` passed at 10:14 UTC on 2026-12-02 with all of these files built ("mathlib
package: 431 theorems, no sorry, no axiom beyond the standard three", "lean: all checks passed", about 2 min with
everything built; the count includes other agents' modules); every new theorem named in this section is printed
by `mathlib/AxiomsSkin.lean`.

### 9.1 The chain killed at a closed set (`SkinKill.lean`) [proved]

`killedBy ρ kl` is the skin chain killed on entering any set of states given by a Boolean test `kl` (a
`KilledChain` on the states with `kl x = false`). `ClosedBy kl`: no coin pattern leads out of the set;
`closed_absorbing`: then P(x, y) = 0 from every killed x to every living y, for every bias, so T (the first
entrance) is the time after which the chain never returns to a living state. The firewall: `bandDead δ L x` (every
real cell with δ·p ≤ L + 6 dead; for d real layers over coins at level L these are the real layers d − 3, d − 2,
d − 1) is preserved by every coin pattern whatever the cells above do (`Layered.band_closed`, T3's count), and
from it every coin pattern gives the all-tails step (`Layered.deaf`). `fwKill F δ L` = "the first F real cells
(the face) are dead, or the band is dead", closed (`Layered.fw_closed`). `fixed_lambda_one`: a living state with
Q(u, u) = 1 makes λ = 1 for every dominant law. `Data.frozenOK` / `frozen_spec`: a kernel test that every coin
pattern fixes a state (each real cell keeps its state for every number of heads among its coin neighbours).

### 9.2 Three real layers against four, for every face (`SkinDepth.lean`) [proved]

For every wrapped face (H, D ≥ 1, any K) and every hull face (every R for d ≥ 4; odd R ≥ 5 for d ≤ 3, by a general
proof for R ≥ 9 and the kernel for R = 5, 7):

| d | statement | Lean |
|---|---|---|
| ≥ 4 | the band (layers d − 3 … d − 1) lies strictly below the face; once dead it stays dead whatever the coins and the face do, and every coin pattern gives the same next state, i.e. the whole skin, face included, evolves by a rule that reads no coin | `ofTorus_firewall`, `ofHull_firewall` (every R) |
| ≥ 1 | "face dead or band dead" is closed | `ofTorus_fw_closed`, `ofHull_fw_closed` (every R) |
| 2, 3 | for EVERY nonempty set S of real layers strictly below the face, a state with S dead goes, under all coins heads, to a state with a live cell in S | `ofTorus_no_firewall`, `ofHull_no_firewall` (R ≥ 9), `hull52_nf` … `hull73_nf` (R = 5, 7) |
| ≥ 1 | a nonempty set of real layers strictly below the face whose death is closed exists **iff d ≥ 4** | `ofTorus_firewall_iff`, `ofHull_firewall_iff` (R ≥ 9), `ofHull_firewall_iff5` (every odd R ≥ 5) |

The witnesses for d ≤ 3, all coins heads (counts by T1, `countP_offsets_dot`): at d = 3, "the face alive, every
other real cell dead": a cell of layer 2 sees its one face neighbour two layers up and its three coins, 4, and is
born (the brief's state); at d = 2 the same state gives a layer-1 cell 2 + 3 = 5; at d = 3 with S = {layer 1},
"face and layer 2 alive, layer 1 dead" gives a layer-1 cell 2 + 2 + 1 = 5. On wrapped faces the states are
uniform in each layer (the reduction modulo the period lattice puts every cell of a layer at the same count,
`ofTorus_cfg_layer`, via the dice arm's `red_mem`); on hull faces the witness cell (R − 4 − 2j, 2, 2) is away from
the hull's other faces (R ≥ 9 for d = 3); R = 5 and 7 are checked by the kernel at witness cells
(`SkinDepthSmall.lean`), so the iff holds for every odd R ≥ 5. At R = 3 it fails [argument, not in Lean]: with d = 3 the state
"layers 1 and 2 dead" is closed there, because the hull cuts the coin layers (a layer-2 cell sees at most one face
cell and two coins, a layer-1 cell two face cells and one coin: at most 3, no birth).

**What this says about the measurements, and what it does not.** Proved: with three real layers there is no
closed set of dead layers between the face and the coins (the coins can reach every real layer from states
in which everything below the face is dead); with four there is one, the band, and behind it the coins are
unheard. That is a structural difference between d = 3 and d = 4 at every size. Not proved: anything about rates.
The measured cliff (ln τ − gump's = +0.169/+0.295 at d = 3 against +0.004/+0.016 at d = 4, at 45/63 cells;
`BRIEF-2026-12-02` item 1) is *consistent* with the picture "at d = 3 the coins inject births up to the face's
own neighbourhood through every dead layer; at d = 4 a dead band seals it", but the chaotic class lives mostly
with the band alive, where the firewall theorem says nothing, and no inequality between the two rates is derived.
That four is also the depth at which the dead band first fits strictly below the face is the content of the
`_iff` theorems; that it is the depth at which the rates agree to 1% is a measurement.

### 9.3 Is λ < 1 for the firewall chain? Wrapped faces: yes where checked. Hull faces: no.

**Thin wrapped face, d = 4** (`torus1014Fw_rate`, `skin_fwcert.py 1 0 1 4`) [proved]: the chain of item 1,
`ofTorus 1 0 1 4` (12 real cells, 4,096 states, 3,577 living), coins of bias 21/50, killed by `fwKill`:
**0.9287984539159817 ≤ λ ≤ 0.9287984539170896** for every dominant law, **2.6422407461 < ln τ < 2.6422407462**,
λ ≤ the upper end for every quasi-stationary law, and P_x(T > t) ≤ 1.52·10^23 · λ_up^t from every living state:
the killing set is reached with probability 1 from every state, so λ < 1. Twelve digits of λ (the second
eigenvalue is 0.92697 against 0.92880; the certificate uses the float eigenvector, not refined); the survival
constant is the ratio of the upper vector's extreme entries and is useless as a number. One kernel pass per
64 states evaluates both vectors (`Data.rowK`). numpy [measured]: λ = 0.928798453916, the same to 15 digits as
the chain killed at the face alone (`skin_numpy.py --long`, §6: 0.9287984539, ln τ 2.6422407461): on this face
the firewall removes no class of positive eigenvalue; the killed chain has one class of 912 states (λ), 63 states
that reach it and 2,602 that cannot (all transient, spectral radius 0). On this face the band-dead states with a
live face run deterministically to a dead face (§3: every state of the face chain at d = 4 reaches a dead face),
so killing them early changes no eigenvalue.

**Wrapped faces in general**: λ < 1 is not proved. [measured, `skin_frozen.py torus`, SAT with a positive
control]: on the tori (1,0),(0,1); (1,0),(0,2); (1,1),(0,2); (2,0),(0,2); (1,0),(0,3); (1,1),(0,3); (2,1),(0,3);
(3,0),(0,3); (2,0),(0,4); (4,1),(0,4) at d = 4 and 5 there is no state with a live face cell and a live band cell
that every coin pattern fixes, and no pair x → y → x with every coin pattern; at d = 4 on the nine tori with
H·D ≤ 9, no coin-proof cycle of period 3, 4 or 6 either (the same encoding finds the hull's at period 4). [argument, not in Lean] for fixed
states on every wrapped face: a live cell of layer d − 1 has three coin neighbours, so all tails and all heads
give it r and r + 3 live neighbours, not both in {3, 4, 5}: dead; a dead one with r live real neighbours sees r,
r + 1 (only the coin layer d + 1 heads) and r + 3, none of which may be 4 or 5, and r ≤ 3 (its in-layer
neighbours are dead), so r = 0; every cell of layers d − 2 and d − 3 is a neighbour of a cell of layer d − 1, so
the band is dead. Oscillators of longer period and coin-dependent ("flickering") closed classes are not excluded
by any argument here; that is what a general proof of λ < 1 on wrapped faces has to rule out.

**Hull faces: the firewall chain still has λ = 1** [proved: every odd R at d = 4, one instance at d = 5;
measured, more]. `SkinCorner.lean`, `SkinHullFrozen.lean`:
- `ofHull4_fw_lambda_one`: **for every odd R ≥ 5**, in `ofHull R 4` the six faces of the cube centred at
  (0, 0, R − 1) (`vcube R`) are fixed by every coin pattern (`vcube_fixed`) and alive in the face and in the band
  (`vcube_living`), so every dominant law of the firewall chain has λ = 1. Proof: in the frame of the vertex,
  u ↦ u + (0, 0, R − 1) (an even translation), the hull near the vertex does not depend on R (for u.z ≥ 1 − R,
  |u + (0,0,R−1)|₁ ≤ R iff |u.x| + |u.y| + u.z ≤ 1, `frame_oct`); the kernel checks every real cell of the box
  |u.x|, |u.y|, |u.z| ≤ 3 against every number of coin heads it can see (`local_check`); a real cell outside the
  box has no live neighbour and at most three coins. R = 5 (where the box reaches z < 1 − R) is the instance below.
- `hull54_fw_lambda_one`: in `ofHull 5 4` the six faces of the cube centred at (0, 0, 4), at the hull's vertex
  (0, 0, 5) (three cells in the face, three in layer 1, i.e. in the band), are fixed by every coin pattern. The
  one real cell of layer 3 that sees the cube has two coin neighbours, not three (the coin layers are cut by the
  hull near its vertex): 1 + 2 < 4. Living for `fwKill`, so every dominant law of the firewall chain has λ = 1.
- `hull75_fw_lambda_one`: in `ofHull 7 5` a hexagon ring in the hull's adjacent face −x + y + z = 7, through
  layers 0, 1, 2 of our face (the band at d = 5 is layers 2 to 4).
- [measured, SAT, `skin_frozen.py search`]: the least such states have 6 cells at (R, d) = (5,4), (7,4), (9,4)
  (the same vertex cube), (7,5), (9,5), (11,5); 8 cells at (9, 6); 10 cells at (11, 7); without the face clause,
  6-cell coin-proof structures touching the band exist at d = 4 … 7 for every R tried (5 to 13). All sit on the
  hull's boundary (|p|₁ = R): cells of the hull's other faces near its vertices and edges, where the coin layers
  are truncated by the hull.

So for hull skins "face dead or band dead" is not the right killing set at any depth checked: the obstruction is
the boundary of the hull, not the depth. **What the next closed set must be.** It must contain every state from
which the face's future is the same for every coin sequence; the firewall set and the states above are both in
it. The natural candidate is D = {x : along the all-tails orbit x = x₀, x₁, … every coin pattern gives x_{t+1}}
("deaf" states), and the chain to certify is the one killed at "face dead or deaf". [proved, `SkinDeaf.lean`]
`deaf_closed` (deaf states stay deaf under every coin pattern), `deaf_of_fixed` (coin-proof fixed states are
deaf), `Layered.deaf_of_band` (dead-band states are deaf), `deafKill_closed` ("face dead or deaf" is closed
whenever a dead face stays dead), `fw_le_deaf` (it contains the firewall chain's killing set), `vcube_deaf` (the
vertex cube is deaf, every odd R ≥ 7), `ring_deaf` (the ring of §3, every odd R ≥ 5, d ≥ 4), `hull54_deaf`,
`hull75_deaf`. `deafKill` uses classical decidability; `SkinDeafB.lean` gives the kernel-checkable test:
`deaf_iff_upTo` (x < 2^A is deaf iff the first 2^A + 1 all-tails steps are coin-proof for every pattern below
2^M: the orbit repeats within 2^A + 1 steps) and `deafKillB_eq`. [measured, exact Python on the tables, numpy for
λ] On the thin wrapped face at d = 4, 404 states with a live face are deaf, 397 of them with a live band (they run
deterministically to a dead face); the chain killed at `deafKill` (3,180 living states) has λ = 0.92879845391600,
the same as the firewall chain and the face chain. Whether λ < 1 for that chain on hull
skins is open.

**Other skins for hull faces** [measured, SAT, `skin_frozen.py surround`; not in Lean]. Two other skins under
the hull face x + y + z = R, both with real cells only in the face's own pyramid (hull cells with x, y, z ≥ 0 in
layers 0 … d − 1): "pyramid" (coins only in the pyramid's layers d, d + 1, everything else dead) is worse,
coin-proof states with a live face and band at every (R, d) tried; "surround" (every other hull cell of layers
0 … d + 1 is a coin too, standing for the neighbouring faces' own chaos) has **none**: no coin-proof fixed state
with a live face and a live band for R = 7 … 13, d = 4, 5, 6, and no coin-proof period-2 pair for R = 7 … 11,
d = 4, 5, 6 (the same encoding finds the hull skin's states, `skin_frozen.py torus`'s control). Caveats [argument]:
in the surround skin coins sit beside the band, so a dead band is NOT closed there (a band cell next to the
pyramid's side sees side coins) and `Layered` does not apply. But [measured, same script] for R = 9, 11, 13 at
d = 4, 5 the surround skin has no coin-proof fixed state with a live face AT ALL (band alive or not): coins sit
in every real layer at the pyramid's sides, so no part of the skin is shielded by a fully dead band, and the
predecessor's ring argument (§3) does not apply there. So the surround skin's plain face chain (killed at the
face's death, closed by T2's count since nothing lies above the face) is the candidate whose λ < 1 is plausible
on hull faces; nothing in Lean.

**For the measurements** [measured, read from the rows]: the simulations are not this chain. In
`density/nzd.c` and `ref-density/rd.c` the vessel is the whole hull under gump's rule, the coins replace only the
cells deep under the watched face, and (as `ref-density/REVIEW.md` states the protocol) a life ends when any face
is empty; the cells near the hull's vertices and edges belong to the neighbouring faces' own chaos there, where `ofHull R d` makes them real cells over truncated
coins with everything beyond dead. All 117 rows in `density/data` and `ref-density/data` print `settled 0`
(`grep -rho "settled [0-9]*" research/blast/density/data research/blast/ref-density/data | sort | uniq -c`;
nzd.c's guard resets a lane whose population stands still for 4,096 generations): no simulated life got stuck.
So the λ = 1 of this section is a defect of the Lean object `ofHull R d` as a model of a hull face (its
truncation at the hull's boundary), not a statement about gump's faces.

### 9.4 Uniqueness of the quasi-stationary law (brief item 4, first half) [proved]

`SkinUnique.lean`: `OneClass.qsd_unique` for any finite killed chain with one irreducible class C, transitions out
of C going to "downstream" states that never come back, and a rank dropping along every transition outside C
(so no state outside C returns to itself): **any two quasi-stationary laws with λ > 0 are equal**. Upstream
states (outside C, leading into C) are allowed, and states outside C may live many steps; the earlier
`qsd_exists_unique` needed every state outside C to die in one step. The proof: a law with λ > 0 vanishes on the
upstream states (the one of highest rank that it charges could only be fed by C or by downstream states, which
cannot reach it); it charges C (else the downstream state of highest rank that it charges is fed by nothing); on
C it is a left eigenvector of the irreducible block, fixed up to a factor by Perron's uniqueness; on the
downstream states the eigen-equation fixes it by descending rank; the mass makes the factor 1. No matrix inverse
and no spectral radius of the transient part is needed: the rank does the work. `OneClass.dominant` adds that the
dominant law has λ > 0 (from a state of C that returns in one step) and is positive on C. `Data.oneClass_of` turns
kernel checks (`pairOK` on every pair (state, coin pattern), `treeOK` for two spanning trees of C) into `OneClass`
for a skin chain (`skin_unique.py` finds the marks by exact reachability).

For the five certified chains (`SkinUniqueSmall.lean`, `SkinTorus1014FwUnique.lean`): `<name>U_unique`, every
quasi-stationary law with λ > 0 is the dominant one; `<name>U_unique_lambda`, hence it has λ in the certified
interval. So the λ intervals of §4 and §9.3 are those of THE quasi-stationary law with λ > 0.

| chain | living | C | downstream | upstream | max rank |
|---|---|---|---|---|---|
| `ofTorus 1 0 1 1`, face | 7 | 6 | 1 | 0 | 0 |
| `ofTorus 1 0 1 2`, face | 56 | 39 | 17 | 0 | 1 |
| `ofTorus 1 0 1 3`, face | 448 | 192 | 232 | 24 | 2 |
| `ofHull 1 1`, face | 7 | 4 | 3 | 0 | 0 |
| `ofTorus 1 0 1 4`, firewall | 3,577 | 912 | 2,182 | 483 | 3 |

### 9.5 The skin at d = 1 against the dice surrogate (brief item 4, second half) (`SkinDice.lean`)

[proved] For every skin and every bias, `Pd` (the product of the skin's one-cell marginals `marg`: every real cell
alive next independently with its own marginal) has the skin's one-cell marginals (`Pd_marg`) and rows summing
to 1 (`Pd_rows`). For the hull face of radius 1 at d = 1 (three face cells over three coin cells, each coin seen
by two face cells), bias 21/50: `Pd` is the dice arm's `Face.P (hull 1)` with ρ₁ = ρ₂ = 21/50 entry for entry
(`hull1_dice`, kernel), so the skin and the dice surrogate have equal one-cell marginals; and the joint laws
differ: from the full face the face is empty one generation later with probability (29/50)³ = 24389/125000 in
the skin (every coin tails: each face cell keeps only its two live neighbours) and 594823321/15625000000 ≈ 0.038
in the dice surrogate (`hull1_ne`). The same on the thinnest wrapped face (1,0),(0,1) at d = 1 (`torus1_dice`:
`Pd` = `Face.P (torus 1 0 1)`; `torus1_ne`: from the state with one live cell, the face is empty next with
probability 2198936629/15625000000 ≈ 0.1407 in the skin against 9125184567461/122070312500000 ≈ 0.0748 in the dice
surrogate). [measured] the largest total variation between a row of the two kernels is 0.2458 on the hull face
and 0.1735 on the torus (§6). [proved, in general, `SkinMarg.lean`] `sum_heads`: the heads among any set of coins of
one bias are binomial; `Data.marg_binom`: for every skin (tables checked) with coins of one bias r, a real cell
whose coin neighbours are m distinct coins has the one-cell law Σ_h C(m, h) r^h (1 − r)^(m − h) [B45/S345 at
k + h] of a cell with m private coins; `aliveProb_eq`: that is the dice surrogate's cell law `aliveProb r r m₁ m₂`
for any m₁ + m₂ = m (Pascal's rule); `Data.marg_dice`: **the skin's one-cell marginals are the dice surrogate's
cell laws**, for every skin with checked tables whose cells see distinct coins. `SkinDiceAll.lean`:
`pd_eq_faceP` turns that into the matrix identity `Pd` = `Face.P` (ρ₁ = ρ₂ = r) whenever a Boolean test on the
tables passes (`dcheck`: per cell, real neighbours a permutation of the face's in-layer neighbours, distinct coins
as many as m₁ + m₂), and the kernel passes it on the dice arm's 9-cell faces: `hull3_pd_dice` (hull triangle of
radius 3), `torus113_pd_dice`, `torus103_pd_dice` (cells equal as lists). So **on those faces the dice surrogate
at one bias is exactly the product of the skin's one-cell marginals**. With two densities (`SkinMarg2.lean`:
`sum_heads2`, `Data.marg_two`, `pd_eq_faceP2`): `hull3_pd_dice2`, `torus113_pd_dice2`, `torus103_pd_dice2`, at the
dice arm's own ρ₁ = 11/25 (one layer down) and ρ₂ = 21/50 (two layers down). **So the chain whose lifetime the
dice arm certified on the 9-cell hull triangle (`hull3_tau`, ln τ ∈ (2.4837157463, 2.4837157464)) is exactly the
product of the one-cell marginals of gump's own skin of one real layer over coins of those densities**; the skin's
kernel itself is a different matrix (shown on the 3-cell faces, `hull1_ne`, `torus1_ne`). The same identity on the
18- and 30-cell hull faces and the 12-cell torus (2,0),(0,2) (`SkinMarg2More.lean`: `hull5_pd_dice2`,
`hull7_pd_dice2`, `torus202_pd_dice2`; only table checks, so larger faces cost little). In general it needs a binomial lemma for
the heads among distinct coins and Vandermonde for the two depths at one bias, and the two definitions' in-layer
counts to agree (on the thinnest wrapped face each cell is its own neighbour twice; there the kernel check shows
they do).

### 9.6 Not done, not checked; next steps

- λ < 1 for the firewall chain on any wrapped face but the thinnest, and any general argument for it (what it
  must exclude: coin-proof cycles of every period with a live face and band, and closed classes in which coins
  keep acting but never reach the face; SAT excludes periods 1 and 2 on ten small tori, §9.3).
- λ < 1 for the chain killed at `deafKill` on any hull skin (`ofHull 5 4` has 78 real cells: beyond enumeration;
  `ofHull 3 4` has no coin at all). For hull faces the next object may be the "surround" skin (§9.3) with its
  plain face chain: no coin-proof state with a live face was found there (R = 9 … 13, d = 4, 5).
- Whether the rates of the face chain and of the firewall chain coincide beyond the thin face (they do there to
  15 digits, numpy).
- `Pd` = `Face.P` for every hull face R (instances to R = 7; a general proof needs `tabOK` for `ofHull R 1` in
  general); the skin's own rate on a 9-cell face at d = 1 (2^15 coin patterns per state read; §5).
- The firewall certificate's λ has 12 digits (float eigenvector; exact refinement not done); its survival constant
  (1.5·10²³) is useless as a number.
- Kernel cost, as facts (load 12 to 16 on 4 cores): `SkinTorus1014Fw` 10.2 min CPU, 37 min wall (3,577 states ×
  64 coin patterns, both vectors in one pass); `SkinHullFrozen` 3.2 min CPU (`tabOK` for 78 and 168 real cells);
  `SkinUniqueSmall` 1.2 min CPU; `SkinTorus1014FwUnique` about 10 min CPU, 32 min wall. A module that fails at its last theorem loses its
  whole kernel time: test a generated module with its chunk proofs replaced by `sorry` in a scratch copy first
  (`lake env lean scratch.lean`), as was done here for the rate module after one loss.
- No referee has read sections 9.1 to 9.5. New definitions to read first: `killedBy`, `ClosedBy`, `bandDead`,
  `fwKill`, `layerState`, `LayersDead`, `LayersClosed`, `vcube`, `OneClass`, `Pd`, `Deaf`, `deafKill`.

### Reproduce (section 9)

    cd research/blast/lean
    python3 skin_fwcert.py 1 0 1 4        # firewall-chain certificate, thin face d = 4 (1.5 min; numpy, exact checks)
    python3 skin_frozen.py lean           # SkinHullFrozen.lean; `search 5 4 7 5 9 6` (SAT, pip python-sat), `torus`
    python3 skin_unique.py small          # SkinUniqueSmall.lean; `fw` for SkinTorus1014FwUnique.lean
    cd mathlib && lake build GumpMath.SkinDepth GumpMath.SkinCorner GumpMath.SkinDice GumpMath.SkinDeaf
    lake build GumpMath.SkinTorus1014Fw       # 37 min wall at load 14; then GumpMath.SkinTorus1014FwUnique
    lake env lean AxiomsSkin.lean
    grep -rho "settled [0-9]*" research/blast/density/data research/blast/ref-density/data | sort | uniq -c
