# Referee's report: the proof of the call law for every count

2026-12-02. Refereed: `research/audit/REVIEW-signals-9.md` section 3 ("A proof of the call law for every k") and
its base facts `research/audit/signals9/proof9.py`; ledger row SG38. Code and commands of this report:
`research/audit/callproof/` (run from there; one process; times on the shared 4-core machine; outputs in `out/`):
`cp.py` (stepper, objects), `check_stepper.py`, `base.py`, `direct.py`, `lean_front.py`, `front.py`, `phase.py`.
Nothing of `research/audit/signals9/` or `research/signals/` is imported by that code.

Tags: **[cp]** = `cp.py`, a sparse stepper on the infinite lattice written for this report from
`reference/oracle.py`'s semantics and compared with `oracle.step` (section 3); **[oracle]** = `oracle.step` itself on
an array in which nothing wraps; *read* = checked by reading the argument.

## 0 Verdict

**Stands with repairs.** The theorem is true as stated and no step of the argument fails. The repairs are of
exposition: one lemma that the induction uses three times is neither cited nor among the base facts (the store
stands for every k on the infinite wire; proved in `research/signals/push8/README.md` section 1, re-derived here as
lemma S); two sentences are missing (the seam after generation 124 at odd generations; why the collar of a finite
run is plain wire); and the statement leaves two things to be inferred (the phases at generation 0, which matter:
at the other relative phase of wire and line the same two cells release nothing; and that the *whole* state is
"train + line at rest" only from max(2k + 34, 42), which matters for k = 1, 2, 3). Section 7 is a replacement text
for the section with every repair written in.

No counterexample: the whole call was run at k = 1..64, 80, 100, 128, 200, 333 [cp], 19 of them also [oracle] (13,
14, 15, 17, 18, 19, 21, 22, 23, 24, 26, 27, 28, 29, 31, 35, 45, 50, 64: none of these was run by the review), with (a)
compared at every generation and (b) at every even generation.

**Grade for SG38's proof part: A.** Every finite fact the proof rests on, and the law itself at 69 counts, was
re-derived by a second agent with different code checked bit for bit against the oracle; the argument was read step
by step; and part (b) was proved a second way (section 5) that shares no base run with the review's.

## 1 The statement, exact

Doubled coordinates; the rule of `reference/oracle.py` on the infinite lattice. All cells are those of
`research/signals/push9/objects/call9.json`.

- **Wire.** Unit u = the cells with x in {2u, 2u + 1} (a slab: every y and z). τ = the move (x, y, z) → (x + 2, y,
  z − 2). A letter with hex digit h on unit u = the stators (0,1,2), (0,1,4) and those of the sites (1,0,0), (1,0,2),
  (1,0,4), (0,2,3) whose bit (0, 1, 2, 3) is set in h, moved by τ^u. `7` = plain wire B, `d`, `f` the stretch and its
  edge, `b` = a left-going pulse.
- **Store.** c = 35, w = c + 1. S_k = the bi-infinite word with `d` on units w .. w + k − 1, `f` on unit w + k and `7`
  on every other unit of ℤ. This is the wire at the phase in which it is a word of letters (an even generation).
- **Line.** LINE = the 162 cells of run 0, `extra` (the push's capped wire C of 26 units along (1,1,0), at rest, at
  the phase stored in the file). CALL = (40,−23,−72), (42,−23,−70), two dead cells beside the line (in the line's own
  frame the cells (0,0,1), (2,−2,1) of its unit 6, 15 line units before the crossing: `a9.py`'s assertion, not
  rebuilt here). e1 = (71, 2, −70), the cell (1,2,0) of unit c.
- **Three orbits.** X_k(0) = S_k ∪ LINE ∪ CALL; Lf(0) = LINE ∪ CALL; both continued by the rule. V_k(t) = the
  orbit of S_k alone for t ≤ 28; V_k(29) = step(V_k(28)) ∪ {e1}; continued by the rule from 29 on.
  lead(t) = c + 3 − (t − 28)/2.

**Theorem.** For every integer k ≥ 1:

- (a) at every generation t ≥ 0, X_k(t) = V_k(t) ∪ Lf(t) and V_k(t) ∩ Lf(t) = ∅;
- (b) at every even t ≥ 2k + 34, V_k(t) is the word with `b` on the k units lead(t) + 2j, j = 0 .. k − 1, and `7` on
  every other unit.

With the finite fact that Lf(t) is the line at rest at every t ≥ 41 (LINE at even t ≥ 42): **at every even
t ≥ max(2k + 34, 42) the whole state is LINE and plain wire B carrying exactly k pulses two units apart, the leading
one at unit lead(t)**, and one generation later the step of that. For k = 1, 2, 3 the train is exact at 36, 38, 40
while the pair is still on the line; the whole state is "train + line at rest" from 42.

What the section states and what its steps establish are the same theorem. Readings that are *not* in it:

- "exact from 2k + 34 **and at no earlier generation**": measured (review: k ≤ 40; here k = 1 .. 64, 80, 100, 128,
  200, 333), and it follows from the closed form of section 5; the review says it is not part of the theorem.
- a finite store wire (the cell with its caps), a seed at another unit of the line, k = 0, anything else on the
  wire: not covered. Every hypothesis is fixed except k.
- **the phase is a hypothesis, and a necessary one.** Wire and line are two objects of period 2 that do not
  interact while they stand, so the pair stands at two relative phases; the theorem is for the one of `call9.json`
  (both as stored at generation 0, operations at even generations). With the wire one generation on
  (start = step(S_k) ∪ LINE ∪ CALL) the pair passes and **nothing is released**: at every generation 0 .. 200 the
  state is the standing store ∪ Lf(t), e1 is never born (k = 1, 2, 3, 5, 8 [cp]; k = 3 [oracle] to 120;
  `python3 phase.py`, 4 s). The review's "only one arrival phase exists" (its section 2.1) is true of the object as
  laid from letters at generation 0; it is not a property of the two wires.
- "two adjacent pulses on the line release the stretch": the theorem is about the two cells of `call9.json` made
  live at generation 0, not about a pair however made.

**Where the infinite wire is used.** (i) In (b) itself: the train goes on for ever (a cap would swallow it).
(ii) In the tape theorem and in lemma S, which speak of bi-infinite words. (iii) In the gluing: both charts reach
to infinity, so there is no boundary term. Part (a) does not need it. The base runs are finite capped wires; they are
carried to the infinite wire by the collar argument (step "fin" below).

## 2 The argument, step by step

Locality, used everywhere: every neighbour offset has |Δx| ≤ 2, so a cell's neighbours lie in its own unit and the
two adjacent units. Hence two states that agree on units ≤ U (or ≥ U) agree one generation later on units ≤ U − 1
(≥ U + 1), and an event in unit u at generation g can have changed only units u − j .. u + j at g + j.

| step | what it says | rests on | status |
|---|---|---|---|
| S | S_k has period 2 for every k, so V_k(t) is the standing store for t ≤ 28 | **not cited in the text, not among the base facts of `proof9.py`**; it is push 8's (`push8/README.md` section 1: runs of five, k ≤ 5 directly) | **gap of citation, closed**: lemma S (section 7); base re-derived, `base.py S` |
| A | every word over {7, b} moves one unit towards −v per 2 generations | a ring with all 32 runs of five; locality (2 generations see 5 units) | sound; base re-derived two ways |
| fin | a finite capped run is the run of the infinite wire on its inner units | at every generation the four end units on each side are those of the standing capped object (D, E, F) | sound; needs also that those end units are plain infinite wire at both phases, which the text does not say: `base.py G` |
| D | (b) for k ≤ 13 from 2k + 34 to 124; W(k): V_k(t) is a word over {7, b} on all units ≤ c + 5 at even t ≥ 44 | direct runs; A continues both for ever | re-derived, k ≤ 20 |
| E | H(12): a path m(t), t ≥ 31, steps ≤ 1, m(t) ≤ m(t − 2) + 1, w + 3 ≤ m(31) ≤ w + 7, m(44) ≥ w + 3, lead + 2 ≤ m ≤ lead + 22 at even t ≥ 60, on which V_12(t) = τV_12(t − 2) on units m − 1 .. m + 1 | a search on V_12 to 124; after 124 the tape theorem | re-derived (my search finds another path; the review's own path also passes my test); the odd generations after 124 are not argued in the text: one line, section 7; checked to 160 |
| glue | Y(t) = V_k(t) on units ≤ m + 1, τV_k(t − 2) on units ≥ m, is an orbit from 31 on | H(k); locality; τV_k(t − 2) is an orbit only for t − 2 ≥ 29 (e1 is forced at 29), which is why the path starts at 31 | sound (*read*): a unit ≤ m(t) has its neighbourhood in the left chart and is ≤ m(t + 1) + 1; a unit ≥ m(t) + 1 has it in the right chart and is ≥ m(t + 1). The overlap of two units (m, m + 1) is exactly what a three-unit neighbourhood and a seam step ≤ 1 need; H asks agreement on three units, one more than the gluing or the passage to k + 1 uses |
| start | Y(31) = V_{k+1}(31) | S; locality: V_k, V_{k+1} differ at 28 on units ≥ w + k, at 31 on units ≥ w + k − 3; e1 has reached units ≤ w + 1; beyond it both are the standing store, whose letters from unit w + 1 on are those of τS_k | sound. Needs w + 2 ≤ m(31) ≤ w + k − 5; the text asks w + 3 ≤ m(31) ≤ w + K0 − 5 |
| H(k+1) | the same path serves V_{k+1} | m(t) ≤ m(t − 2) + 1 for t ≥ 33; for t = 31, 32 locality: needs m(31) ≤ w + k − 2 and m(32) ≤ w + k − 3 | sound |
| (b), k+1 | at even t ≥ 2k + 36 both charts are trains (b at lead + 2j and at lead + 2 + 2j, j < k) and glue to k + 1 pulses | (b) for k at t and t − 2; the seam between lead − 1 and lead + 2k | sound (the path's bound lead + 2 .. lead + 22 is inside that range for k ≥ 12) |
| W(k+1) | | m(44) ≥ w + 3; W(k) at t and t − 2 ≥ 44 | sound |
| P2 disjoint | V_k stays in the tube 1 ≤ x + y + z ≤ 5, −1 ≤ x − y + z ≤ 5; Λ (cells ever live in Lf) misses it | T2 on the four diagonal half-spaces across the wire, valid for an infinite configuration; B | sound; Λ = 287 cells re-derived |
| P2 criterion | the union of two disjoint sets steps to the union of their steps at every cell whose closed neighbourhood does not meet both | a cell with no live closed neighbour stays dead | sound |
| P2 Q | 29 cells have a closed neighbour in Λ and one in the tube; their closed neighbourhoods meet the tube only on units c − 1 .. c + 3; e1 is one of them | B | re-derived |
| P2, t < 44, k ≤ 18 | (a) at t = 0 .. 46 | F (direct) | re-derived |
| P2, t < 44, k > 18 | every step is decided as for k = 18 | S; locality: V_k, V_18 differ at 28 on units ≥ w + 18, so at t ≤ 43 on units ≥ w + 3 = c + 4 | sound. 18 is the least count for which this works (w + K − 15 ≥ c + 4) |
| P2, t ≥ 44 | lemma T: a word over {7, b} near the crossing and the line at rest step as a union, twice | C (512 words on c − 3 .. c + 5); W(k); Lf at rest | sound: the first step sees units c − 1 .. c + 3 at an even t, the second sees them at t + 1, i.e. c − 2 .. c + 4 at t; nine units are more than needed |

**The induction step and its range.** The step k → k + 1 needs the window w + 3 ≤ m(31) ≤ w + K0 − 5 to be
non-empty, i.e. K0 ≥ 8, and H(K0). `base.py E`: a path with all the conditions of H(K0) exists in V_K0 for K0 = 8, 9,
10, 11, 12; for K0 ≤ 7 the window is empty. So the review's K0 = 12 has room (a window of five units), the induction
could start at 8, and the counts it reaches (k ≥ 13) overlap the direct runs at k = 13.

**Parities and generations, each checked.** 28 is even (the wire is a word of letters) and is the last generation at
which V_k is the standing store; e1 is put in the state of generation 29; τV_k(29) and V_{k+1}(31) are compared at
the same (odd) phase; the path conditions bind at 31 (start), 33 on (m(t) ≤ m(t − 2) + 1), 44 (W), even t ≥ 60 (inside
the train); (b) for k + 1 uses V_k at t and t − 2 ≥ 2k + 34, hence t ≥ 2(k + 1) + 34; the cone of the start runs from
28 to 31 (3 generations, 3 units), the cone of P2 from 28 to 43 (15 generations, from unit w + 18 to w + 3), and the
direct runs of F reach 46. No off-by-one found.

**`proof9.py` read against the text.** It checks what the text says, on the oracle:

- A compares the whole torus (side 64; the wire closes on itself as one ring of 32 units, the nearest other pass of
  it 32 sites away) after 2j generations with the start rolled j units, j = 1 .. 40.
- B takes Λ over t = 0 .. 60 (Lf is periodic from 41, so that is all of it), `rest` = first generation equal to LINE
  (42) with every even generation to 60 equal; Q and the units as in the text.
- C steps the capped wire `7^11` + nine letters + `7^10` with and without the line and compares whole states after
  one and two generations; the array is reused between words and the four guard planes are asserted at every step.
- D decides "train" by reading every slab from first + 4 to last − 4 as exactly a `7` or a `b` (all cells of the slab)
  and the eight end units by equality with the standing object: a whole-state test. W(k) likewise on first + 4 ..
  c + 5.
- E compares whole slabs of V_12(t) and V_12(t − 2) one unit apart and searches the path by the pairs
  (m(t − 1), m(t)) with exactly the conditions of the text; then tests the glued orbit against V_13.
- F compares X_k(t) with V_k(t) ∪ Lf(t) and tests disjointness, k = 1 .. 18, t = 0 .. 46, on wires with 26 units to the
  left.
- Not in it: that V_k is the standing store up to 28 (lemma S; its `collar` test compares with `[W, step W]`
  alternately, which presupposes period 2 and would fail without it only near the ends); the path at odd generations
  after 124. Its docstring points to "section 2" of the review; the proof is in section 3.
- Re-run here: `python3 proof9.py` from `research/audit/signals9/`: ALL PASS, 36 PASS lines (105 s).

## 3 Base facts by my own code

**Stepper.** `cp.py`: live cells as int64 keys; each live cell adds one count to each of its 12 neighbours (offsets
written from the rule: four coplanar corner neighbours, eight perpendicular edge neighbours); `np.unique` counts;
B45/S345. Infinite lattice, or the oracle's torus of even side for the comparison. Reused from the repository: the
initial cells in `call9.json` (capL, capR, stators, sites, run 0 `extra` and `ops[3][2]`, `crossings[0]` + 4) and
the conventions of its note (unit = x >> 1, one unit = (+2, 0, −2), a letter = stators + sites by bit, capL four
units before the first letter, capR after the last). Nothing else.

`python3 check_stepper.py` (19 s, ALL PASS):

- the 12 offsets per axis equal `oracle.offsets`;
- 18 soups filling the oracle's torus (H = 16, 20, 24; densities 0.2, 0.35, 0.5), 60 generations each: equal to
  `oracle.step` at every generation, every site (final populations 614 .. 2,243);
- 9 soups in a cube inside a torus of side 72, 80 generations, the oracle's four outer planes asserted dead: the
  infinite-lattice mode equals the oracle at every generation (final populations 2,887 .. 4,611);
- three wrong rules (B45/S34, B4/S345, one neighbour missing) are noticed at the first generation;
- X_3 (wire, line, CALL; 413 cells) on the oracle, array (128, 94, 128): equal at every generation 0 .. 110;
- V_12 and V_13 (the orbits the seam is searched in and glued to; e1 made live at 29) on the oracle: equal at every
  generation 0 .. 124.

Beyond that, cp equals `oracle.step` at every generation of the 19 whole-call runs of section 4.

`python3 base.py` (8 s, ALL PASS, 52 PASS lines; parts `S A B C D E F G H`; output in `out/base_all.txt`):

| part | fact | result |
|---|---|---|
| S | capped stores `7^8 d^k f 7^8`, k = 1 .. 6, and the line: period exactly 2; the runs of five letters of `7^∞ d^k f 7^∞`, k = 1 .. 40, are 17 and all occur in those six words | PASS |
| A | each of the 512 words over {7, b} on nine units of a capped plain wire is, two generations later, the same wire with the word one unit towards −v (whole state); and the ring of 32 units with all 32 runs of five (torus mode, side 64), 40 moves | PASS (two different finite facts; the review has the ring) |
| B | Lf is the line at rest at every generation from 41 (the review: from 42; two cells differ at 40); Λ has 287 cells, none in the tube; Q has 29 cells; their closed neighbourhoods meet the tube in units 34 .. 38 = c − 1 .. c + 3; e1 is in Q and in unit c | PASS |
| C | lemma T, 512 words on c − 3 .. c + 5 | PASS |
| D | k = 1 .. 20: V_k is the standing store to 28; whole state = capped plain wire with k units b at lead(t) + 2j at every even t from 2k + 34 to 124 and at no earlier even t; W(k) on 44 .. 124; end units standing | PASS |
| E | H(12) by my own search (path m − w = 3 4 4 5 5 6 6 7 7 8 8 9 9 10 10 … then down and along the train); the review's printed path passes my agreement test and every condition; H(K0) paths exist for K0 = 8 .. 12, none for 6, 7; V_12 glued along the path = V_13 at every generation 31 .. 124; the path is a seam of V_k for k = 13 .. 20; continued by m = lead + 3 (even t), m(t − 1) (odd t) it stays a seam with its conditions to generation 160, both parities (wire with 96 units to the left); control: a path moved two units aside for ten generations is not a seam and does not glue to V_13 | PASS |
| F | k = 1 .. 18: X_k(t) = V_k(t) ∪ Lf(t), disjoint, t = 0 .. 46; e1 is born by the rule in X_k at 29 and not in the wire alone; V_k = V_18 on units ≤ c + 3 for t ≤ 43, k = 19 .. 24 | PASS |
| G | in the standing capped object the units first + 1 .. first + 3 and last − 3 .. last − 1 are those of plain infinite wire at both phases | PASS |
| H | the induction step itself at every k = 12 .. 40, not only at 12: the review's path (continued) is a seam of V_k, and V_k glued along it is V_{k+1} at every generation 31 .. 2k + 60 | PASS |

## 4 Attempts to break it

`python3 direct.py` (16 s, [cp], ALL PASS): for k = 1 .. 64, 80, 100, 128, the capped wire `7^nL d^k f 7^14` (nL so
that the train stays 10 units from the left collar), line and CALL, to T = 2k + 74:

- (a) at every generation 0 .. T;
- whole state = [capped plain wire with k units b at lead(t) + 2j] ∪ Lf(t) at every even t from 2k + 34 to T and at no
  earlier even t; = that wire ∪ LINE from max(2k + 34, 42);
- W(k) at every even t in 44 .. T; end units standing throughout.

`python3 direct.py --k 200,333 --extra 20` (8 s): the same.

`python3 direct.py --orc --extra 20 --k 13,14,15,17,18,19,21` (55 s) and
`--k 22,23,24,26,27,28,29,31,35,45,50,64` (257 s): the same with the run of X_k made also by `oracle.step` on an array
in which nothing wraps (up to (308, 94, 308)) and equal to cp at every generation 0 .. 2k + 54. ALL PASS. These are
counts the review did not run: 13 (the first the induction produces), 14 (the first with no direct run of V_k in
`proof9.py`), 18 and 19 (the two sides of the count at which P2 changes from direct runs to the cone).

Variations inside the hypotheses (the only freedom is the truncation of the infinite wire):
`python3 direct.py --nR N --k 1,2,3,7,12,13,19,33 --extra 20`, N = 5, 6, 9, 30 (and N = 4 for k = 1, 5): ALL PASS.

Outside the hypotheses: the other relative phase (`phase.py`, section 1): nothing is released. So the law is not
robust to the one thing the statement left implicit.

Tried against the argument: a different seam (mine runs up the standing stretch to w + 10 before the front arrives;
the review's stays within w − 1 .. w + 3 until 48): the gluing, H(13 .. 20) and the continuation hold for it too.
The induction step run as such at every k = 12 .. 40 (`base.py H`): V_k glued along the review's path is V_{k+1}.
The smallest base, above. The lemma the text does not cite (S) is true.

## 5 A second proof of (b), and the Lean files

**The closed form** (the Lean session's, not this report's). `Gump/CallProof.lean` (read-only checkout
`research/scratch/blast-wt3/research/blast/lean/`; nothing built, Lean is not installed here) proves (b) by an
induction on **time**, not on k. With the crossing at unit 0, V_k(28 + 2n) is for 2 ≤ n ≤ k the word

    … 7 7 [b at 3 − n, 5 − n, .., n − 3, with 7 between]  f b 9  [d on n + 1 .. k]  f  7 7 …
                                                          (units n − 2, n − 1, n)       (unit k + 1)

then `… b 7 b f b 7 …` (f at k − 1, b at k) for n = k + 1, `… b 7 b f 7 …` (f at k) for n = k + 2, and the train for
n ≥ k + 3. A front `f b 9` runs right through the stretch one unit per two generations and leaves one pulse for every
unit it passes; the pulses leave at the same speed the other way, which is why they are two units apart.

- `python3 lean_front.py` (2 s, [cp], ALL PASS): `Gump/CallData.lean`'s `line`, `callCells`, `cross` are the cells of
  `call9.json`; V_k(28 + 2n) **is** that word, whole state, k = 1 .. 40, n = 2 .. k + 8; in it the first train is at
  n = k + 3 (t = 2k + 34) and for n ≥ 8 every unit ≤ c + 5 holds `7` or `b` (the review's W(k)).
- `python3 front.py` (1 s, [cp], ALL PASS): the induction on time redone with my stepper. (i) V_k(32) is the word
  for n = 2 and differs from the standing store only on units c − 3 .. c + 3, where it depends on the store's letters
  on c − 7 .. c + 7 only, the same for every k ≥ 7. (ii) The pairs (run of five letters of the word at n, letter of the
  word at n + 1 on the middle unit) over k = 1 .. 40, n = 2 .. k + 8 are 49, all present by k = 7; two generations turn
  the middle unit of each run into exactly its letter, whatever stands beyond the five units (three surroundings).
  That the list of runs is complete for every k is a short argument (the word has five pieces: plain wire, pulses
  two apart, the front, the stretch, the edge; once the pulses and the remaining stretch are each longer than a run,
  a run and its letter depend only on its place relative to the nearest end of a piece, and so occur for smaller k
  and n), observed to k = 40; Lean carries it out formally.

This is a proof of (b) with no seam, no tape theorem and no induction on k, and it gives more: the state at every
even generation from 32, hence "at no earlier even generation than 2k + 34" (the words for n ≤ k + 2 contain an `f`).

**The Lean statement** (`Gump/Call.lean`, `CallLaw`; `call_law` in `Gump/CallUnionLocal.lean`): the same theorem.
Same rule (`Gump/Basic.lean`: the twelve offsets, B45/S345); same wire (`storeAt k`: `d` = 13 on units 36 .. 35 + k,
`f` = 15 on 36 + k, `7` elsewhere, on all of ℤ; unit = x / 2 rounded down, as its lemma `unitOf_shiftPt` needs); same
line and CALL, both in the state of generation 0, hence the same relative phase; same V_k (`run (storeAt k) t` for
t < 29, e1 = (71, 2, −70) added to the state of generation 29, then run); (a) for every t with disjointness; (b) for
every n ≥ k + 17 at t = 2n with lead c + 3 − (n − 14); k ≥ 1. `LineRest` is "Lf(2n) = line for n ≥ 21". Nothing in it
about earlier generations, a finite wire or other seeds.

**Is the Lean proof an independent check?** For (b), yes: a different induction (time, on an explicit front) with
different finite facts (local windows; one start run), sharing with the review's proof only the rule's locality;
its content is re-derived above. For (a), it is the review's argument instantiated differently: disjoint supports
from confinement, the union law outside an interaction set, finite checks on it, lemma T after 44; but its set is 44
cells (from the line's diagonal hull, not from the cells ever live), before 44 it checks the closed-form words
through min(k, 8) where the review runs k ≤ 18 and uses a cone, and its lemma T has 256 words on eight units. Whether
the files compile was not checked here (`research/audit/REVIEW-blast-lean.md`, section 6).

## 6 Repairs, in short

1. **Lemma S** (the store stands, every k, infinite wire) is used three times ("the standing stores" in the gluing
   and in P2; V_k before 29) and is neither cited nor checked by `proof9.py`. It is push 8's
   (`research/signals/push8/README.md`, section 1). Stated and proved in section 7; base `base.py S`.
2. **Finite runs.** Add: the collar units are plain infinite wire at both phases (`base.py G`), so the glued
   configuration is a state of the infinite wire.
3. **The seam after 124.** Add the odd generations: both charts are trains at every even t ≥ 60 and agree on units
   lead + 1 .. lead + 23, hence one generation later on lead + 2 .. lead + 22, which contains m − 1 .. m + 1 for
   m = lead + 3.
4. **Statement.** Say that S_k is taken at its letter phase and LINE at the phase of the file, and that at the
   other relative phase nothing is released; that (b) is about the store wire; and that the whole state is "train +
   line at rest" from max(2k + 34, 42).
5. Lf is at rest from 41 (not needed). `proof9.py`'s docstring: section 3.

## 7 Replacement text for section 3 of `REVIEW-signals-9.md`

> ## 3 A proof of the call law for every k
>
> **Setting.** Unit u = the cells with x in {2u, 2u + 1}; τ = the move by one unit, (x, y, z) → (x + 2, y, z − 2);
> c = 35, w = c + 1. S_k is the infinite wire B with the stretch `d^k f` on units w .. w + k (letters `d` on
> w .. w + k − 1, `f` on w + k, `7` on every other unit), at the phase in which it is a word of letters. LINE is the
> call line at rest (the 162 cells of `call9.json`), CALL its two cells of `call9.json`, e1 = (71, 2, −70) the cell
> (1,2,0) of unit c. X_k is the orbit of S_k ∪ LINE ∪ CALL, Lf the orbit of LINE ∪ CALL, and V_k the orbit of S_k
> alone in which e1 is made live in the state of generation 29. lead(t) = c + 3 − (t − 28)/2. The relative phase of
> wire and line is part of the hypothesis: with the wire one generation on at generation 0 the same two cells
> release nothing (`research/audit/callproof/phase.py`).
>
> **Theorem.** For every k ≥ 1:
> (a) X_k(t) = V_k(t) ⊔ Lf(t) at every generation t;
> (b) at every even t ≥ 2k + 34, V_k(t) is plain wire B carrying exactly k units `b`, at units lead(t) + 2j,
> j = 0 .. k − 1.
> Lf is the line at rest at every even generation from 42 (part B; in fact at every generation from 41). So at every
> even t ≥ max(2k + 34, 42) the whole state is the line at rest and k pulses two units apart moving left (for k ≤ 3
> the train is exact before the pair has left the line).
>
> **Used.** T2 (`docs/AUTOMATON.md`), for an infinite configuration. Locality: a cell's neighbours lie in its own
> unit and the two next to it; so two states that agree on the units ≤ U (≥ U) agree one generation later on the
> units ≤ U − 1 (≥ U + 1), and two generations of a unit are decided by five units.
>
> **Base facts**, all finite runs: `python3 proof9.py [A B C D E F]` on the oracle; again with other code,
> `research/audit/callproof/base.py [S A B C D E F G H]`.
>
> **Lemma S (the store stands;** push 8, `research/signals/push8/README.md` section 1**).** S_k has period 2 for
> every k ≥ 1. *Proof.* The capped stores `7^8 d^k f 7^8`, k = 1 .. 6, have period 2 (part S). Every run of five
> letters of S_k, for every k, occurs inside one of those six words (there are 17 runs: for k ≥ 5 the eleven of
> `7^∞ d^5 f 7^∞`), and two generations of a unit are decided by five units. ∎
> Consequently V_k(t) = S_k at even t ≤ 28, and for k < k′ the states V_k(t), V_k′(t) differ at generation 28 only on
> units ≥ w + k and at generation 28 + j only on units ≥ w + k − j (e1 is put into both).
>
> **Lemma A (tape).** On a ring of 32 units holding all 32 runs of five letters over {7, b}, every word moves one
> unit towards −v every 2 generations (part A). By locality every word over {7, b} on the infinite wire does, for
> ever.
>
> **Finite runs.** Each base run is a finite capped wire. In every run, at every generation, the four end units on
> each side are those of the undisturbed standing object (checked in D, E, F), and the inner three of them are units
> of plain infinite wire at both phases (part G). So the run with plain wire glued on at a fixed seam inside each
> collar is an orbit of the infinite wire and equals the finite run on all inner units.
>
> **P1: V_k obeys (b) for every k.**
>
> - *Direct* (part D), k = 1 .. 13: (b) at every even t from 2k + 34 to 124; and W(k): on all units ≤ c + 5, V_k(t) is
>   a word over {7, b} at every even t in 44 .. 124. By lemma A both continue for ever.
> - *Seam* (part E), K0 = 12. H(k): there is a path m(t), t ≥ 31, with |m(t + 1) − m(t)| ≤ 1; m(t) ≤ m(t − 2) + 1
>   for t ≥ 33; w + 3 ≤ m(31) ≤ w + K0 − 5; m(44) ≥ w + 3; lead + 2 ≤ m ≤ lead + 2K0 − 2 at even t ≥ 2K0 + 36; such
>   that V_k(t) and τV_k(t − 2) agree on the units m(t) − 1 .. m(t) + 1 for every t ≥ 31. H(12) holds: a path is found
>   for t = 31 .. 124 with m(124) = lead + 3; at every even t ≥ 60 both V_12(t) and τV_12(t − 2) are trains (D, then
>   lemma A) and agree on the units lead + 1 .. lead + 23, hence one generation later on lead + 2 .. lead + 22; so
>   m(t) = lead(t) + 3 at even t > 124 and m(t) = m(t − 1) at odd t > 124 continues the path with all its conditions.
> - *Gluing.* Assume H(k) and (b), W(k) for k, with k ≥ 12. Let Y(t) = V_k(t) on units ≤ m(t) + 1 and τV_k(t − 2) on
>   units ≥ m(t), t ≥ 31. The two agree on the overlap; both are orbits from 31 on (t − 2 ≥ 29); a unit ≤ m(t) has its
>   three-unit neighbourhood in the left chart and is ≤ m(t + 1) + 1, a unit ≥ m(t) + 1 has it in the right chart and
>   is ≥ m(t + 1). So Y(t) steps to Y(t + 1).
>   Y(31) = V_{k+1}(31): by lemma S, V_k and V_{k+1} differ at 31 only on units ≥ w + k − 3 > m(31) + 1; and e1 has
>   changed V_k(29) only in unit c and V_{k+1}(31) only in units ≤ w + 1, so on units ≥ w + 2, in particular on units
>   ≥ m(31), τV_k(29) and V_{k+1}(31) are both the standing store S_{k+1} at its odd phase (the letters of τS_k and
>   of S_{k+1} are equal from unit w + 1 on). Hence Y = V_{k+1} from 31 on.
> - H(k + 1) with the same path: on units m − 1 .. m + 1, V_{k+1}(t) = V_k(t) (left chart); τV_{k+1}(t − 2) =
>   τV_k(t − 2) there because V_{k+1}(t − 2) = V_k(t − 2) on units ≤ m(t): for t ≥ 33 by m(t) ≤ m(t − 2) + 1, for
>   t = 31, 32 by lemma S (they differ at 29, 30 only on units ≥ w + k − 1, w + k − 2, and m(31) ≤ w + k − 5,
>   m(32) ≤ w + k − 4).
> - (b) for k + 1: at even t ≥ 2(k + 1) + 34 both charts are trains, V_k(t) with `b` at lead + 2j and τV_k(t − 2) at
>   lead + 2 + 2j, j < k; the seam lies between lead + 2 and lead + 2K0 − 2, so the leading pulse is in the left chart
>   and the last one in the right: k + 1 units `b` at lead + 2j. W(k + 1): at t = 44 every unit ≤ c + 5 is in the left
>   chart because m(44) ≥ w + 3; at even t ≥ 46 a unit ≤ c + 5 in the right chart holds what V_k(t − 2) holds one unit
>   to its left, with t − 2 ≥ 44.
> - A test of the gluing itself: V_12 glued along the path is the oracle's own V_13 at every generation 31 .. 124.
>
> **P2: (a) for every k.** A union of two disjoint sets steps to the union of their steps at every cell whose
> closed neighbourhood does not meet both. Let Λ be the set of cells ever live in Lf (287 cells) and the tube the
> wire's hull with e1 (1 ≤ x + y + z ≤ 5, −1 ≤ x − y + z ≤ 5), which V_k never leaves (T2). No cell of Λ is in the tube,
> so the two parts are always disjoint. The cells with a closed neighbour in Λ and one in the tube number 29, e1
> among them, and their closed neighbourhoods meet the tube only on the units c − 1 .. c + 3 (part B). So whether
> X_k(t) = V_k(t) ⊔ Lf(t) passes from t to t + 1, the birth of e1 at 29 included, is decided by Lf(t) and by V_k(t)
> on those five units.
>
> - t < 44, k ≤ 18: (a) at every generation 0 .. 46 (part F, direct).
> - t < 44, k > 18: by lemma S, V_k(t) = V_18(t) on units ≤ c + 3 for t ≤ 43, so every step up to 43 → 44 is decided
>   as for k = 18.
> - t ≥ 44: the line is at rest and, by W(k), V_k(t) is a word over {7, b} on all units ≤ c + 5 at every even t.
>   **Lemma T** (part C): for each of the 512 words over {7, b} on the nine units c − 3 .. c + 5 the wire with the line
>   at rest is, after one and after two generations, the union of the wire alone and the line alone. The first step
>   is decided by the units c − 1 .. c + 3 and the second by c − 2 .. c + 4, all inside the nine. So (a) continues for
>   ever.
>
> **What is proved.** (a) and (b) for every k ≥ 1, for the infinite store wire, the line, the seed place and the
> phases of `call9.json`, given the finite runs S, A to G, T2 and locality.
>
> **What is left.** (ii) The finite cell: that the left cap takes a train of any length. (iii) Other seed places and
> the shortened lines: direct runs only. (iv) "At no earlier generation": measured (k = 1 .. 64 and five larger
> counts to 333); it follows from the closed form of V_k (`REVIEW-call-proof.md`, section 5). (v) The other relative
> phase of wire and line: nothing is released there (k = 1, 2, 3, 5, 8); no theorem.

## 8 Bearing on the owner's journal

The entry of 2026-11-18 ("a memory"): "two pulses on a wire laid across it do the same without a hand (rebuilt by a
reviewer and proved for every count, the proof not yet refereed; the pair itself is still made by a hand)". The
proof is now refereed: it stands, the count comes out exactly for every count, and its finite facts were rebuilt
with other code. Two things to add to that sentence. The call needs wire and line in step: laid one generation
apart, the same pair passes and nothing comes out. And the Lean session's closed form, confirmed here by runs to
k = 40, shows how the count leaves: a three-unit front `f b 9` walks through the stretch at pulse speed and leaves
one pulse behind for every unit it passes.

## 9 Not checked

- Whether the Lean files compile; no Lean was run. The Lean statement and the outline of its proof were read; the
  closed form and the window facts it rests on were re-derived with cp for k ≤ 40.
- The completeness of the 49 runs of five for k > 40 is the argument of section 5, not a machine check.
- The base facts were re-derived with cp, not with `oracle.step`; cp's equality with the oracle rests on
  `check_stepper.py` (soups, X_3, V_12, V_13) and on the 19 whole-call runs. (`proof9.py` itself, on the oracle, was
  re-run.)
- The other relative phase beyond k = 1, 2, 3, 5, 8 and 200 generations; why it fails was not looked into.
- T2 and the tape theorem's wider statements were taken as in `docs/AUTOMATON.md` (T2's proof read; it is local and
  holds for infinite configurations).
- The finite cell and its caps for every k; a seed at another line unit; another phase; shortened lines; k = 0;
  anything else on the wire. The rest of `REVIEW-signals-9.md` (sections 2, 4, 5) was not refereed.
