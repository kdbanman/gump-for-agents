# Review of CLAIMS rows Z13 and Q4 (2026-12-02)

Independent re-derivation of two ledger rows that rested on one agent's code. All code is new and in
`research/audit/zooq/`; nothing is imported from `research/clockwork/` or `research/audit/shape3/` (the shape3 slab
file format is decoded from its documentation). The states and catalogue objects are read as data only.

## Verdicts

| row | part | verdict | proposed grade |
|---|---|---|---|
| Z13 | 37 settled states, periods 9–52, small twisted-torus slabs | stands (tori: (1,3,12) ×15, (1,4,12) ×20, (1,5,15) ×1, (2,2,8) ×1) | A |
| Z13 | none needs the walls [proved] | stands; it is a finite check and also a direct consequence of T2 for any slab state | A |
| Z13 | 14 are finite free-space objects [proved] | stands | A (13 by own lifts; state 23 by checking the producer's lift C52.33a) |
| Z13 | 21 are wires: infinite *oscillating* lines, periods 9, 11, 13, 16, 19, 22 | **stands with correction**: in 3 of the 21 (states 11, 12, 24) the oscillation is a finite catalogued object (P16.15a, P13.22a, P22.20a) and only a *still* line wraps the torus; period 22 is not a wire period | A for the line orbits; "no finite lift" stays C (search only) |
| Z13 | 2 are sheets that close only on their own torus | **stands with correction**: only state 27 has a moving part that is a sheet; state 13's moving part is a P9 line along (3,−3,0) (exact alone), and only its still stator closes in two directions | A for the decomposition; "no strip lift" of 27 stays C |
| Z13 | P48 sheet is a mirror-twisted cycle of (1,4,12) [proved] | **stands with precision**: true for the 28-cell moving part (phase t+24 = (x,y,z)↦(z,y,x) of phase t, no translation); the whole 40-cell state is not symmetric because of the 12-cell still life beside it | A |
| Q4 | birth at 3 breaks confinement; B3x/S345 invade vacuum across {111} | stands; the confinement failure is provable (T2's counting step fails exactly at min B = 3), the invasion is measured; not every seed grows | A (re-measured with oracle.step) |

Count with the corrections: 14 + 3 + 19 + 1 = 37 (finite; finite oscillator beside a still line; oscillating line; sheet).

## Stepper and validation

`research/audit/zooq/lat.py`: a sparse stepper written from `docs/AUTOMATON.md` §1–2, periodic modulo any full-rank
lattice of translations (Hermite form, canonical representatives), with optional dead walls outside s ∈ [smin, smax],
and any outer-totalistic B/S rule. Neighbour offsets are derived by filtering {−2..2}³ with the §2 definition.
Free space is a lattice of translations 4000 doubled units long; twisted slab tori are the lattice of the cube vectors
(a,k,−a−k), (0,b,−b) plus a far vector across the slab.

`python3 research/audit/zooq/validate.py` (2.9 s; output `validate_out.txt`): random soups on even array tori
H = 10, 12, 14, 16 (densities 0.3, 0.2, 0.45, 0.1), 40 generations, set equality with `oracle.step` at every
generation, for B45/S345 and for B3, B34, B35, B345 /S345 (oracle.step takes the birth/survival sets): 20/20 agree.
Sensitivity: B4/S345, B45/S45, B345/S345 and the edge-sharing coplanar neighbourhood each diverge from the oracle at
generation 1. PASS. (The H = 16, density 0.1 gump soup dies; the other three gump soups are alive at 40.)

The twisted slab tori are additionally checked against the oracle in every Z13 run: each slab state is written into a
cubic array torus of side H (the smallest even H ≥ 22 with H(e1−e2), H(e1−e3) in the torus lattice: 24, 30, 32), as
slabs stacked every H along e1 with ≥ 3 dead layers between them (T3), and stepped with `oracle.step`; 37/37 agree
with lat.py at every generation of a period.

`python3 research/audit/zooq/controls.py` (0.2 s; PASS): the oracle box test rejects the P9 piece of state 3 with
one cell removed or with two phases swapped; the projection test rejects a translate by a non-lattice vector; the
strip exactness test rejects the P19 line of state 0 with one cell removed.

## Z13

**Data.** `research/audit/shape3/zombie_states.txt`, 37 non-comment lines, numbered 0–36 in file order (the
producer's numbering). Column 3 is the period; columns 6– are cell indices into the 8-layer slab enumeration of
`research/audit/shape3/geom.py` (X in [0,2a), Y in [0,2b), t in [0,8), s = 2t+1, Z = s−X−Y, one odd coordinate),
decoded in `z13.py`. The stated period of all 37 decoded states is reproduced, which also confirms the decoding.

**What "needs the walls" means in the producer's write-up:** the cycle changes when the 8-layer slab is widened to
24 layers on the same torus (dead walls further away).

### Checks

| check | command | time | result |
|---|---|---|---|
| period on its torus (lat.py, walls) | `python3 research/audit/zooq/z13.py` | 2.5 s | 37/37 minimal period = file period; periods {9, 11, 13, 16, 19, 22, 48, 52} |
| same orbit on the oracle (stacked slabs, no walls) | same | | 37/37 agree every generation |
| walls | same | | 37/37: orbit without any walls (s unbounded) identical for 2 periods |
| decomposition | `python3 research/audit/zooq/wiresearch.py --pieces` | 1 s | each state splits into direct-link pieces (live cells linked when neighbours at the same time, or the same cell or neighbours at consecutive times); 37/37: the pieces partition the orbit and each piece alone reproduces its restriction on the torus |
| finite pieces | `python3 research/audit/zooq/objcheck.py` | 13 s | every moving rank-0 piece: exact free orbit on lat.py, one-to-one projection, exact on `oracle.step` in a padded box (H 20–28), and identified in the catalogues (below) |
| C52.33a | same | | `research/clockwork/objects/C52.33a.cells`: period 52 on lat.py and oracle; an O_h image, phase and translate projects one-to-one onto state 23 phase by phase |
| whole-state lifts | `python3 research/audit/zooq/statelift.py` | 1.2 s | pieces placed rigidly at torus-lattice translates (|a|,|b| ≤ 3): free-space lifts of states 1, 2, 3, 4, 6, 7, 8, 14, 22, 28, 32, 34, 36; strip lifts of 0, 5, 10, 11, 12, 15–21, 23, 24, 25, 26, 29, 30, 31, 33, 35; none for 13 (49 placements); 9 has lines along two directions; 27 has a sheet piece |
| lines on the oracle | `python3 research/audit/zooq/wireoracle.py` | 1.6 s | each moving rank-1 piece written into the 48-array torus as its line plus 48Z³ copies, stepped one period with oracle.step: 20/20 exact (19 line states + state 23) |
| symmetry of state 27 | `python3 research/audit/zooq/symsearch.py 27 --moving` (and without `--moving`) | 0.3 s | all 48 O_h elements × 12 torus translations × 48 time shifts: moving part has exactly one nontrivial symmetry, (x,y,z)↦(z,y,x), τ = 0, time shift 24, fixing 4 cells (1 still, 3 of period 24); the whole state has none |
| segment search (lines) | `python3 research/audit/zooq/wiresearch.py` | 50 s | finite segments of 1–5 repeats of each line, every start phase, up to 1500 gens: none reproduces its rotor (many settle at the line's own period with a different rotor) |
| band search (sheet 27) | `python3 research/audit/zooq/sheetsearch.py` | 3.5 s | bands 1–3 wide along the 3 shortest torus vectors on a strip, 48 start phases: none reproduces the sheet's rotor |

### What the 37 are

Finite (whole state lifts to free space; certificate = exact orbit + one-to-one projection):

| object | states | check |
|---|---|---|
| P9.20a | 3, 4, 32, 36 | own lift |
| P13.22a | 2 | own lift |
| P16.15a | 1, 7, 28; 14 (with P3.13a) | own lift |
| C9.24a | 6 | own lift |
| C9.28a | 34 | own lift |
| C11.29a | 22 | own lift |
| C13.24a | 8 | own lift |
| C52.33a | 23 | producer's lift, re-checked (my rigid-piece method does not find it; state 23 also has an exact line lift along (3,0,−3), so a finite and a line lift coexist) |

Finite oscillator beside a still line that wraps the torus (claimed "wires"): state 11 = P16.15a + 17-cell still line
along (3,−3,0); state 12 = P13.22a + 13-cell still line along (3,−3,0); state 24 = **P22.20a** (an atlas object) +
12-cell still line along (3,0,−3). Each oscillator alone is an exact free orbit on the oracle.

Oscillating lines (moving piece exact as a single infinite line on lat.py and on the oracle), by period and vector:
P9 along (3,0,−3) class: 13, 18, 19, 21, 30, 31; P11 along (1,3,−4): 5, 10; P13 along (3,0,−3): 35; P16 along
(2,−4,2): 15, 16, 17, 20, 25, 26, 29, 33; P19 along (1,3,−4): 0, 9. (15 also holds a free P4.14e, 29 a free P2.6a.)
State 13's 17-cell still piece is not a still life alone in free space, and no rigid placement next to one line copy
is exact on a strip: that stator closes only on the torus, as the producer said; its rotor is the P9 line.

Sheet: state 27, 28-cell moving piece (cells: 7 still, 3 of period 24, 18 of period 48), rank-2 with stabiliser equal
to the torus lattice, beside a 12-cell still life.

### Are the "proved" tags proofs?

- Walls: a finite stepping check, and more: T2 applied to d = ±(1,1,1) is a local count that holds for any
  configuration, so a state inside s ∈ [1,15] never puts a live cell outside it, with or without walls. Holds for
  every slab state, not only these 37.
- 14 finite lifts: a finite exact certificate (an exact free orbit whose projection is one-to-one and equal to the
  slab orbit). Holds; re-derived.
- Twist: an exhaustive finite check over phases. Holds for the moving part.
- "No finite lift" for wires and sheets is the result of searches: the producer's (one-preimage BFS lifts of every
  phase from every start cell, run to their cycle in free space; then strips along the 8 shortest vectors 48 wide,
  then covers up to 3 × 3) and mine (rigid placement of direct-link pieces; segments of 1–5 repeats; sheet bands
  1–3 wide). My segment search fails its positive control (it does not find C52.33a from state 23's line), so it is
  weak evidence.

### Proposed wording for Z13

"Of 37 settled states (periods 9–52) from 8-layer slabs on the twisted tori (1,3,12), (1,4,12), (1,5,15), (2,2,8),
none needs the walls (true of every slab state, by T2); 14 lift whole to finite free-space oscillators; in 3 more the
oscillator is a finite catalogued object (P16.15a, P13.22a, P22.20a) and only a still line wraps the torus; in 19 the
moving part is an infinite line periodic along one short torus vector (periods 9, 11, 13, 16, 19), one of them
(state 13) with a still stator that closes only on the torus; 1 (state 27, P48) is a sheet whose 28-cell moving part
is a mirror-twisted cycle of the torus (1,4,12): phase t + 24 is phase t under (x,y,z) ↦ (z,y,x)."
Tag: "proved (walls; the 14 finite lifts and the 3 finite oscillators; the lines are exact orbits; the twist);
measured (no finite lift of the 19 lines and the sheet: searches only)". Grade A for the proved parts (`research/audit/zooq/`),
C for the negative.

## Q4

**What is claimed** (NB 2026-11-12 "the chaotic state as a phase", line 260; `docs/WHAT-I-SEE.md` line 22): with survival 345, the rules
B3, B34, B35, B345 sustain chaos on tori and "invade vacuum across {111} planes too (a 24-cube vacuum gap filled
within 40 gens). No confinement, no octahedra." It is contrasted with T2: for min B ≥ 4 a {111} half-space that is dead
stays dead, so a finite pattern stays in its diagonal hull.

| check | command | time | result |
|---|---|---|---|
| T2's counting step | `python3 research/audit/zooq/q4.py` | 54 s | a dead cell 1 layer (Δs = 2) outside a {111} half-space has at most 3 live neighbours inside it (1 layer further: 1). With 3 ∈ B the 3-cell witness below cell (1,2,0) gives a birth at s = 3 under all 7 B3 rules tried, none under gump: T2 holds iff min B ≥ 4 |
| finite seeds, free space (oracle.step, array 96, stop 6 from the edge or at gen 60) | same | | gump: no seed ever exceeds its diagonal hull. Random 6³-cube soups (d = 0.4, 4 seeds) exceed the hull by (doubled units, max over 8 diagonals): B3 36–40 at gen 60; B34 42–44 at the edge (gen 43–45); B35 46–52 at gen 58–60; B345 38–40 at the edge (gen 37–38); B36 42–44 at gen 60; B37 38–42 at gen 60; B3456 38–42 at the edge (gen 37); growth roughly linear, about 0.6–0.9 per gen, still growing when stopped |
| not every seed | same | | one cube (6 faces) and the 12 faces at a vertex are still under all 8 rules; a closed cube of side 3 grows without bound under B34, B345, B3456 but under B3, B35, B36, B37 crosses its hull by only 2–6 and stops (pop 48–72 at gen 60) |
| vacuum slab on a torus | `python3 research/audit/zooq/q4gap.py` | 1.9 s | 48-array torus, soup d = 0.4 in the 12 layers s mod 48 < 24, the other 12 empty: gump leaves the vacuum empty to gen 40; every B3 rule has 3,962–7,351 live cells there by gen 10 and reaches its middle layer by gen 10–20 |

No B3x/S345 rule tried (B3, B34, B35, B345, B36, B37, B3456) kept soups confined.

**Proposed wording for Q4:** "Birth at 3 breaks confinement: T2's counting step fails exactly at min B = 3 (a dead cell
one layer outside a {111} half-space can see 3 live cells inside it) [proved]; under B3, B34, B35, B345, B36, B37, B3456
/S345 random soups outgrow their diagonal hull steadily (36–52 doubled units in 37–60 gens) and fill a 12-layer {111}
vacuum slab within 10–20 gens [measured]; small seeds can stay bounded." Grade A (re-derived with oracle.step).

## Not checked

- That the 19 lines and the sheet have no finite lift (and that the sheet has no strip lift): only searches; mine
  are weak (segment search fails its positive control).
- Whether lines of the same period and direction are the same line up to symmetry.
- Whether the still lines of states 9, 11, 12, 24 have a finite lift as still lifes.
- State 13 on strips beyond rigid placements within ±3 torus generators.
- Novelty of C9.24a, C9.28a, C11.29a, C13.24a, C52.33a against the census lists (the parts match the producer's own
  catalogue entries; the census files were not consulted); the compound structure of C52.33a (cell periods 4 and 13,
  frame dependence).
- Q4: the phase study's torus numbers (densities 0.36–0.43, chaos from every p0 including 0.7, the "24-cube gap within
  40 gens" setup) were not re-run as stated; rules with other survival sets, B2 rules, and growth beyond 60 gens or an
  array of 96.
