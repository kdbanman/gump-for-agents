# The skin chain: the first lifetime theorems about gump's own rule (Lean arm, agent `leanskin`, 2026-12-02)

Every earlier lifetime theorem here is about the dice surrogate (private coins; not gump). This note is about the
chain that the measurements of 2026-11-24 say **is** a face of gump: d real layers evolving by gump's rule itself
over cells that are fresh independent coins every generation. It is now a Lean object defined through `Gump.step`,
with its first theorems. Files (all new): `mathlib/GumpMath/Skin*.lean`, `mathlib/AxiomsSkin.lean`,
`statements_skin.json`, `skin_lib.py`, `skin_cert.py`, `skin_numpy.py`, this note.

Kernel tier only: every check is `decide +kernel`; no other decision tier, no new axiom; `lake env lean
AxiomsSkin.lean` prints `[propext, Classical.choice, Quot.sound]` for all 39 theorems listed there. Labels:
**[proved]** = kernel-checked Lean theorem, **[measured]** = computed by a program (numpy), not proved.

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
`reference/oracle.py` and to the 2012 logs. The wrapped skins read a cell through `red`, i.e. they are `Gump.step`
on a configuration of the whole lattice that repeats; this is the right-hand side of `Torus.lift_tstep`, not the
oracle's array torus (see "not proved").

**[proved]**, every skin, all biases: `skin_rows_sum_one` (rows sum to 1), `skin_kernel_nonneg`,
`weight_cylinder` (**the coins are independent with biases ρ**: for any choice of faces of any subset of the coins,
the total weight of the patterns that agree is the product of those coins' probabilities; the probability space
is the finite set of coin patterns with these weights, nothing more), `P_eq_filter` (P(x, y) is the weight of the
event "the next real state is y").

Skins under faces (`SkinFaces.lean`), listed face first:
- `ofHull R d`: real = the cells of |x|+|y|+|z| ≤ R in the layers x+y+z = R, …, R − 2(d−1); coins = the layers
  R − 2d and R − 2d − 2; no reduction (`mem_octCells`: the list is exactly the hull's cells).
- `ofTorus H K D d`: real = layers 1, −1, …, 3 − 2d of the slab modulo the period lattice (H,K),(0,D) (the dice
  arm's `gridCells`, `torus`, moved layer by layer by (−2,0,0)); coins = the next two layers.

## 2. What is proved for every size and every depth (`SkinDef.lean`, `SkinGeom.lean`)

All **[proved]**; d ≥ 1; every R, every H, K, D; every bias.

| statement | Lean |
|---|---|
| the empty state is absorbing whenever no real cell is a coin and each has at most three coin neighbours | `empty_of_three` |
| under a hull face and under a wrapped face every real cell has at most three coin neighbours (T1: 2 + 1) | `Layered.coin_nbrs_le_three`, `ofHull_three`, `ofTorus_three` |
| a state dead above a level stays dead above it, whatever the coins show (T2 for the skin) | `Layered.dead_above` |
| P(∅, ∅) = 1 under every hull face and every wrapped face | `ofHull_empty`, `ofTorus_empty` |
| **a dead face stays dead**: the states with an empty top layer are closed | `ofHull_face_closed`, `ofTorus_face_closed` |
| live cells more than three layers above the coins evolve as if every coin showed tails (T3 for the skin) | `Layered.next_of_firewall`, `still_of_firewall` |
| the chain is a `KilledChain` (`ChainTilt.lean`), killed at the death of its first F cells, and has a dominant quasi-stationary law | `Skin.killed`, `exists_dominant`, `skin_face_death` |

**Which killing.** The brief asked for the chain killed at the empty skin. Its eigenvalue is not the face's rate:
on the thinnest wrapped face the chain killed at ∅ has λ = 0.5976835775 for d = 1, 2 and 3 alike **[measured]**
(`skin_numpy.py`), because a face that has died leaves the layers beneath it running as the skin one layer
thinner, and for d = 2, 3 that remnant outlives the face. The lifetime the measurements are about is the face's:
T = the first generation at which the top layer is empty. `Skin.killed ρ F` kills at "the first F real cells are
dead"; with F = the face's size that is the face's death (absorbing by `face_closed`), with F = A the empty skin.
Every number below is for the face's death.

## 3. Death is certain? Not from depth four on **[proved]**

The brief's item 2 asked for a proof that the empty state is reached from every state, or a counterexample.
**It is false for every hull face of odd radius R ≥ 5 at every depth d ≥ 4** (`SkinGeom.lean`):

- `ring_still`: the six cells (R−5,1,4), (R−5,2,3), (R−4,0,4), (R−4,2,2), (R−3,0,3), (R−3,1,2) of the layer
  x+y+z = R (a hexagon ring: each sees three of the others) are a still life of gump in the whole lattice;
- `ofHull_ring_fixed`: in `ofHull R d`, the state "the ring alive in the face, every other real cell dead" is
  sent to itself by **every** coin pattern, so P(ring, ring) = 1 for all biases. Reason: the three real layers
  under the face are dead and are a firewall (T3, `band_sealed`); the coins sit beneath it;
- `ofHull_ring_forever`: P_ring(T > t) = 1 for every t in the face chain; `ofHull_lambda_one`: every dominant
  quasi-stationary law of that chain has **λ = 1 exactly**.

d = 4 is the least depth with room for a one-layer still life over three dead layers, and d = 4 is the depth at
which the skin reproduces gump's face to 1% (brief, item 1). So the measured rate of the d = 4 skin is **not** the
dominant eigenvalue of its chain (that is 1, carried by debris such as the ring): it is the eigenvalue of the
chaotic class, a subdominant one. Any theorem "ln τ = −ln(1 − λ)" for skins of depth ≥ 4 has to name that class.
The same holds on wrapped faces large enough to hold a one-layer still life **[measured]**: with all coins tails
the 12-cell face (2,0),(0,2) has 56 one-layer still lifes and the 9-cell face (1,1),(0,3) has 3
(scratch computation with `skin_lib.py`; not in Lean).

For d ≤ 3 no three dead layers fit under a live face. Death is certain **[proved]** for the four skins of §4
(survival ≤ C·r^t from every state, r < 1). For d ≤ 3 in general it is **open**; the obstruction to a one-step
argument at d = 1, as a fact: the two coins one layer down are each shared by two face cells, a live cell with
two live neighbours needs all three of its coins tails to die and a live cell with three needs all three heads,
so adjacent cells of those two kinds cannot be killed in the same generation. [measured]: on the 6-cell faces
(1,0),(0,2) and (1,1),(0,2) at d = 1, 2 and on the thin face at d = 4 every state can reach a dead face.

## 4. Numbers, kernel-checked (`skin_cert.py`; `SkinTorus1011/1012/1013.lean`, `SkinHull11.lean`)

Coins of bias 21/50 = 0.42 (gump's mean density at depths 3 to 5 under the 63-cell hull face is 0.4149 to
0.4166). Chain killed at the face's death. Each theorem `<name>_rate` says **[proved]**: a dominant
quasi-stationary law exists; **every** dominant law has λ in the interval and ln τ in the interval
(τ = E_μ T = Σ_t P_μ(T > t)); every quasi-stationary law has λ ≤ the upper end; and P_x(T > t) ≤ C·r^t from
every state with a live face cell.

| skin (real cells, living states, coins) | λ ∈ **[proved]** | ln τ ∈ **[proved]** | numpy ln τ **[measured]** | survival | build |
|---|---|---|---|---|---|
| `ofTorus 1 0 1 1` (3, 7, 6) | [0.5976835774988624412, …413] | (0.9105163793, 0.9105163794) | 0.9105163793 | ≤ 45·0.62^t | 13 s |
| `ofTorus 1 0 1 2` (6, 56, 6) | [0.5452064232196401457, …458] | (0.7879116403, 0.7879116404) | 0.7879116404 | ≤ 59·0.57^t | 24 s |
| `ofTorus 1 0 1 3` (9, 448, 6) | [0.5962191688977803352, …353] | (0.9068830454, 0.9068830455) | 0.9068830455 | ≤ 217·0.62^t | 267 s |
| `ofHull 1 1` (3, 7, 3) | [0.4507005050804512386, …387] | (0.5991114581, 0.5991114582) | 0.5991114581 | ≤ 36·0.48^t | 11 s |

(numpy: `python3 research/blast/lean/skin_numpy.py`, dense eigenvalues; agreement to the 10 digits printed. The
constants C and rates r of the survival column are in the theorems verbatim.)

The certificate (as in `DiceHull3.lean`, with three differences). (i) The kernel is not a product, so a row is
(Q v)(x) = Σ_ω weight(ω) v(next x ω), a sum over the 2^M coin patterns (`Data.sumCoins`), with `next` computed
from tables the kernel first checks against the definition (`Data.tabOK`, `next_eq`). (ii) The chains have many
classes (257 at d = 3, one of them dominant: 192 states) and many states that cannot reach the dominant class
(256 at d = 3), where the Perron vector vanishes; the upper vector is the Perron vector plus a resolvent solution
on those states, and the lower bound is proved for the **dominant** law through its decay clause
(`dominant_ge`), not for every law. (iii) Vectors are packed into one natural number (`Data.pk`, 256 bits per
state), one shift and one remainder per lookup.

**What the kernel cost, as a fact.** A first version with list-valued tables and a binary tree for the vector took
164 s for the 56 × 64 × 3 row terms of d = 2 (15 ms per term). Counts by shifts and the rule as one shift
(`rule_code`: bit 2n + s of 3968) brought it to 43 s, the packed vector to 24 s. The d = 3 check in one
declaration per pass passed 8.5 GB of memory after 100 s of CPU and was stopped: the kernel keeps every reduced
term of a declaration, about 85 MB per CPU-second here. Split into chunks of 64 rows (one declaration each,
`Data.rowsFrom`, joined by `rows_step`) it builds in 267 s with no memory pressure. So 4,096 states (d = 4 on
the thin face, 3,584 living) is a matter of time, not memory: about 190 chunks of 13 s by this method; it was
not run. The 9-cell hull face at d = 1 reads 15 coins (2^15 patterns per state, 512 states): about 50 million
row terms for three passes, out of reach of this method; it needs the sum over coins factored along the face
(each cell reads three coins), not written.

## 5. The skin against the dice surrogate **[measured]**

`skin_numpy.py` also prints, for d = 1, the dice surrogate on the same face at the same bias (each cell's coin
neighbours made private: the product kernel of the skin's one-cell marginals):

| face | skin ln τ | dice ln τ | largest total variation between a row of the two kernels |
|---|---|---|---|
| torus (1,0),(0,1) | 0.9105163793 | 1.3917177982 | 0.1735 |
| hull R = 1 | 0.5991114581 | 0.3609897420 | 0.2458 |
| torus (1,0),(0,2) | 2.3213686405 | 2.3946157252 | 0.2154 |

Sharing the coins shortens the life on the two wrapped faces and lengthens it on the hull face of three cells.
The exact relation (equal one-cell marginals, different joint law) is not stated in Lean.

## 6. Not proved, not checked

- **Uniqueness** of the quasi-stationary law of these chains (item 4 of the brief). The chains are not one class
  plus surely-dying states, which is what `one_class` and `qsd_exists_unique` need: on the four certified skins
  every class but the dominant one is a single state that cannot return to itself [measured], so the law with
  λ > 0 should be unique, but the abstract lemma for "one returning class, the rest transient" is not written.
- **Death certain for d ≤ 3** in general; any infinite family. Only the four skins of §4.
- **The chaotic class's eigenvalue** for d ≥ 4, which is what the measurements see (§3).
- That `ofTorus`'s `red` identifies exactly the points differing by the period lattice (the dice arm proves it for
  its own layer; here it is applied layer by layer and only `red`'s layer-preservation is proved), and any
  identification with the oracle's array torus `Torus.tstep`.
- That the chain killed at the empty skin has the d = 1 eigenvalue at d = 2, 3 on the thin face ([measured] only).
- The Python mirror `skin_lib.py` was not run against `reference/oracle.py`; it is trusted for nothing in Lean (the
  kernel checks every table against `Gump.step`), and its eigenvalues agree with the certified ones to 10 digits
  on the four skins.
- No referee has read these statements. `Skin.Living`, `faceChain`, `Data.rate` are new definitions: read them.

## Reproduce

    cd research/blast/lean
    python3 skin_cert.py torus 1 0 1 3        # certificate + theorem file; also torus 1 0 1 1, torus 1 0 1 2, hull 1 1
    python3 skin_numpy.py                     # the floating-point table
    cd mathlib && lake build GumpMath.SkinTorus1013 && lake env lean AxiomsSkin.lean   # one module at a time
    sh research/blast/lean/check.sh --mathlib
