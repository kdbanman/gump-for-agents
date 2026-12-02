# Outside referee's report on `research/blast/b2free/PROOF.md` (the row theorems of the blast of 2026-12-02)

Referee: a subagent of the lead, outside the blast session, 2026-12-02. Code and outputs: `research/audit/blastrow/`
(`geom.py`, `chain.py`, `peierls.py`, `sim.py`, `out_*.txt`), written from `docs/AUTOMATON.md`, `reference/oracle.py`
and the text of the proof; nothing is imported from `research/blast/`. All commands run from
`research/audit/blastrow/`. Marks: **[proved here]** = I give or re-derived the argument; **[checked: cmd]** = a
computation of mine; **[session's claim]** = not verified by me.

## 0. Verdicts

| result | verdict | how far checked |
|---|---|---|
| Theorem 1, lower bound | **stands** (no repair to the mathematics; one detail supplied in Lemma 2 (b); the geometry claim needs the repair of §1) | every step re-derived (§3); Lemmas 2–3 tested exhaustively; no violation against exact chains, L = 3…12 |
| Theorem 1, upper bound | **stands** | re-derived (three lines); no violation |
| Theorem 1′ | **stands as stated in §5**; §0's wording needs two small repairs (hypothesis δ₁ ≤ 1/4; three quoted rates are rounded up, one above what the method can give) | six certificates re-checked in exact rationals; (i), (ii) against exact chains, L = 3…10 |
| Theorem 2 | **stands as a statement about the closed-form chain**; as a statement about gump it needs a wall in the row's own layer that gump's rule breaks (§1) | (0), the domination and the proof re-derived; sharing pattern re-derived from the oracle; no violation, L = 4…12 |
| Corollary 7 | **stands** (statement meaningful; §0's wording of the independence to be repaired) | key steps re-derived; not tested numerically; applied to nothing |
| Proposition 6 | **stands** | re-derived by hand; the constants on a grid of densities; the inclusion ζ_t ⊂ X_t not simulated |

No inequality of any theorem was violated in any computation. Nothing in these theorems is about gump's own
dynamics or gump's own densities (§6).

## 1. The object, and whether it is gump

**The process [proved here that this is what the text defines].** State x ∈ {0,1}^{ℤ_L}. Coins b_{j,t} (j ∈ ℤ_L,
t ≥ 1) independent, b = B₁ + B₁′ + B₂ with B₁, B₁′ ~ Bernoulli(ρ1), B₂ ~ Bernoulli(ρ2). X_t(j) = 1{X_{t−1}(j−1) +
X_{t−1}(j) + X_{t−1}(j+1) + b_{j,t} ≥ 4}. T = first t with X_t = 0 (absorbing). τ = E_μ T = 1/(1 − λ), μ the
quasi-stationary law of the chain killed at 0 (left Perron vector of the kernel restricted to the 2^L − 1 non-empty
states); the theorem also bounds P_full(T = t) and E_full T from the full line. q = P(b = 3) = ρ1²ρ2, ε = 1 − q,
β = P(b = 0).

**The line in the lattice.** Cells p_j = (1, 2j, −2j) (normal x, layer x + y + z = 1). From `oracle.offsets`
(`python3 geom.py roles`): the 12 neighbours of p_j are p_{j±1} (offsets (0, ±2, ∓2)); four more in the layer
((±1, ∓1, 0), (±1, 0, ∓1)); three beneath: (−1, −1, 0), (−1, 0, −1) one layer in and (0, −2, −2) two layers in;
three above. As the text says.

**For which L, in which quotient [proved here; enumerated: `python3 geom.py exist 14`].**
- *Lattice periodic under the single vector (0, 2L, −2L)* (equivalently: gump on the infinite lattice restricted
  to configurations with that period). A cell of the quotient is named by (x, y + z, y mod 2L). The roles have
  (x, y + z) = (1, 0) for the line, (1, −4) and (0, −1) for the coins, (1, 4), (2, ±1), (0, 1) for the seven dead
  neighbours: pairwise different classes, so no cell plays two roles; within a class cells of different j differ in
  y mod 2L; p_{j+1} ≠ p_{j−1} iff L ≥ 3. **The object exists for every L ≥ 3**, the 3L coin cells are distinct, none
  is shared.
- *The oracle's cubic torus H = 2L.* The same classes read modulo 2L: (1, −4) and (1, 4) coincide iff L | 4. **Realised
  iff L ≥ 3 and L ≠ 4**; at L = 4 the cell two layers above p_j is the coin two layers beneath p_{j+2}
  (`geom.py validate 4 1500`: 1049 mismatches). L = 4 is realised in the oracle's torus H = 16 on states and coins of
  period 4 (`geom.py validate 4 1500 2`: 0 mismatches).
- *The row R_L* (cells (1 + m, −m, 0), L even): classes (z, x + y) = (0, 1) row; (−2, −1), (0, −1), (−1, 0) coins;
  seven dead classes. On the lattice periodic under (L, −L, 0): exists for every even L ≥ 4, 2.5 L distinct coin
  cells, the only shared ones are one cell one layer in for each pair (p_{m−1}, p_m), m even (the two faces of one
  cube). In the oracle's torus H = L: realised iff L ≥ 6.

**It is gump's rule there [checked].** `python3 geom.py validate L 1500`, L = 3, 5, 6, 7, 8, 11 (torus H = 2L), and
`rowvalidate L 1500`, L = 6, 8, 12, and L = 4 with two periods: the configuration (vessel state, coins on the cells
beneath, everything else dead) put through one call of `oracle.step` agrees with the closed form at every vessel
cell in every one of 1500 random generations; a wrong-neighbour control fails (`out_geom_validate.txt`). Exactly:
the whole kernel summed over **all** (state, coin pattern) pairs through `oracle.step` equals the closed-form kernel,
to 5·10⁻¹⁵ at L = 3 (4096 pairs, torus H = 6; `python3 sim.py kernel 3 0.7 0.6`) and to 1.5·10⁻¹³ at L = 5
(1,048,576 pairs, torus H = 10; `python3 sim.py kernel 5 0.7 0.7`, 12 min; `out_sim_kernel_L5.txt`). Over many
generations: the line of 5 cells at ρ = (0.7, 0.7) driven literally by `oracle.step` (torus rebuilt every
generation; `python3 sim.py oracle 5 0.7 0.7 N seed`) dies from the full line after 247.1 ± 6.3 generations on
average in one run of 1500 deaths (z = −2.7 against the exact E_full T = 264.05) and after 262.7 ± 4.8 in a second
of 3000 (z = −0.3); pooled 257.5 ± 3.8, z = −1.7. The first run alone would be a warning; the exact kernel at
L = 5 settles it as a fluctuation. The closed form simulated directly gives 263.89 ± 0.57 over 200,000 deaths
(`python3 sim.py fast 5 0.7 0.7 200000`).

**What "everything else dead" costs [checked: `python3 geom.py wall L`, L = 3…16, `geom.py open 8`; `out_wall.txt`,
`out_wall_summary.txt`].**
- *Line.* Every cell outside (line ∪ its 3L coin cells) has at most 2 of its 12 neighbours in that set, in every
  layer. So gump's rule itself never makes another cell alive: **the line needs no wall in its own layer or above.**
  The chain is exactly: gump on the half-space x + y + z ≥ 1 (periodic), started on the line, with the half-space
  beneath overwritten every generation — the 3L cells beneath the line by coins, *every other cell beneath by a dead
  cell*. That last clause matters: if the cells beneath the *other* cells of the layer were coins too (a full layer
  of real cells over a full layer of coins), the line would not stay a line — the cell p_0 + (1, −1, 0) is born in
  one oracle step when p_0 and its own three cells beneath are alive (`geom.py open 8`). PROOF.md §0's "'one real
  layer over coins' (object 1 with d = 1) is the same chain" is true only with the real layer = the line.
- *Row.* The third face of each cube, (m, −m, 1) for m even, lies in the row's own layer and has 4 neighbours in
  (row ∪ coins): the two row cells of its cube and one private coin of each. Gump's rule makes it alive whenever
  those four are (6 such births in one `oracle.step` from the full row with all coins alive at L = 12), and it is
  an in-layer neighbour of both row cells. **Theorem 2's chain is gump's rule at the row's cells with a wall of L/2
  cells in the row's own layer held dead against the rule.** (Found by the session's Lean referee `ref-rowlife`, D2;
  confirmed here independently; `ref-b2` did not see it.)
- *Not the hull's edge row [proved here].* On the hull |x| + |y| + |z| ≤ R, for a cell of the edge row z = 0 of the
  face x + y + z = R, the two cells beneath whose offsets have a negative z-component ((−1, 0, −1) and (0, −2, −2)
  for a cell of normal x; (0, −1, −1) and (−2, 0, −2) for normal y) leave x + y − z unchanged: they lie in the
  surface layer of the adjacent face x + y − z = R, where they are live cells of that face, not coins (`ref-b2`
  F-R4; agreed).

## 2. My own reading, then the session's referee

**Before opening `ref-b2/REVIEW.md`** (list committed at 5f0d090) I had found no wrong step and meant to press on:
the vessel is not a piece of gump's dynamics (other cells of the layer held dead); ring closure at L = 4 in the
torus; §0's Theorem 1′ hides δ₁ ≤ 1/4; Lemma 3's injection (to be tested where it is tight); Lemma 2 (b) around the
ring; τ is quasi-stationary and 1 − λ is below double precision; the row's sharing pattern and identity (0);
Corollary 7's "independent for different n"; Proposition 6's α₋; the distance from gump.

**Where I agree with `ref-b2`** (each re-established by my own code or argument): F1 (L = 4; I add the proof for all
L and both quotients, §1); F3 (Corollary 7's wording); F-R1 (certificates exist exactly for ε ≤ (√2 − 1)/2 = 0.207107:
`python3 peierls.py cert` finds 0.207107 by an independent closed-form search); F-R3 (the bounds are loose for the
gump chains, the method is tight for the percolation chain: Lemma 3's right-hand side equals P(T = 1) exactly);
F-R4; all its verdicts on Theorems 1, 1′, 2, Corollary 7, Proposition 6. Its exhaustive test of Lemmas 2–3 and mine
(written separately) agree on every count of own-site sets where both ran: at (L, t) = (7, 4) both find 1, 28, 336, 3472
sets of 7, 9, 11, 13 own sites; its Lemma-3 coefficients there (357, 4193) are smaller than mine (364, 4550) because
mine are the literal right-hand side of Lemma 3, which also counts abstract parents longer than the ring (364 =
7·(6 + 10 + 15 + 21) by hand). Both dominate. F2 (the threshold "between 0.66 and 0.70" is conjecture): agreed on
the logic; I did not recompute those sizes.

**Where I differ.** Nowhere on the mathematics. On the identification with gump its verdict "correct as stated for
the closed-form chain, repair at L = 4" is incomplete for Theorem 2: see the wall above.

**What it missed.**
1. The row's wall (above). For the line, conversely, that no wall is needed, and the exact clause that is
   (dead cells, not coins, beneath the rest of the layer).
2. Three of the six rates quoted in §0 for Theorem 1′ are rounded *up* from what the session's certificates give
   (2.067 for 2.06686, 2.888 for 2.88759, 4.585 for 4.58446), and 4.585 exceeds the supremum over all certificates
   at ε = 1/100, which is 4.584963. A lower bound should be rounded down: 2.066, 2.887, 4.584. [checked:
   `python3 peierls.py cert`, exact rationals, `out_cert.txt`]
3. §0 states Theorem 1′ without the hypothesis δ₁ ≤ 1/4 of §5. For the six certificates it holds from L = 3
   [checked, same command]. It can fail for a valid certificate at small L: ε = 3/20, (z, f) = (2, 50) has κf = 0.482,
   Ψ(f) = 49.69 ≤ 50 and δ₁ = 0.3525 at L = 3 [checked, exact rationals: `out_misc.txt` (a)]; the displayed bound of §5
   is then not proved by the text (it is below 0.37 there, so nothing of substance is lost, and §0's
   "L ln z − O(ln L)" survives because ln τ ≥ 0).
4. The Lean statements (it checked none): §7.

## 3. Theorem 1, step by step

Every row is **[proved here]** in the sense that I re-derived the step from the definitions before reading any
referee; the argument is the text's own unless a detail is given. The numerical support is in §5.

| step (PROOF.md) | verdict |
|---|---|
| Lemma 1: n = k + b ≤ 5, so B45/S345 is "s + b ≥ 4" | correct as written [proved here; checked against the oracle, §1] |
| (D), (O), display (1) | correct as written |
| E(G) = ⋃ γ° for G ≠ ℤ_L, L ≥ 3 | correct as written |
| every gap of length ≥ 3 of G_{s−1} is the parent of exactly one node | correct as written (uses G_s ≠ ℤ_L for s < t, i.e. that the empty line is absorbing and X_0 is full) |
| Lemma 2 (a), (c), (d) | correct as written |
| Lemma 2 (b) | correct, with a detail I supply: for a non-root gap γ of G_s take a site w ∉ G_s; w is interior to no gap of G_{s−1} (interiors lie in E(G_{s−1}) ⊂ G_s), so all parent interiors lie in the path ℤ_L ∖ {w}, in which γ is an interval; hence the sites b₁, …, a₂ between two consecutive interiors are in γ, at least three (b₁, a site outside G_{s−1}, a₂), and none is in E(G_{s−1}) since a further interior there would be a parent in between. For the root the same cyclically; one parent: L − (|γ′| − 2) ≥ 3 |
| the encoding, and that it determines S | correct as written; the abstract trees also contain shapes no ring realises (parents longer than L − 1), which only enlarges the bound |
| Lemma 3 (union bound) | correct as written. Independence is used once, as P(all sites of a *fixed* set S closed) = ε^{|S|}; the sites (j, s), s ≥ 1, read disjoint coin triples. The sum is over the finite family of sets S, mapped injectively to encodings of equal weight (Lemma 2 (c)) |
| Lemma 4 (certificate) | correct as written: the identity for F_{d+1} (two free end runs, r interiors, r − 1 inner runs ≥ 3), all terms ≥ 0, monotone in Q_d, Q_d ≤ F_d/z² |
| Proposition 2 | correct as written (a coefficient of a series with non-negative coefficients is at most z^{−L} times its value; t = 1 gives ε^L) |
| Corollary 3 | correct as written: u = 1/2, κ = ε², Ψ(5) = 1 + 80ε²/(1 − 5ε²) ≤ 5 iff ε ≤ 1/5; κf/(1 − κf) ≤ 1/4 |
| Lemma 5 (a), (b); irreducibility, the quasi-stationary law | correct as written (uniqueness is not used by the bounds) |
| Theorem 1′ (i): P(T ≤ n) ≤ nδ₁; E T ≥ 1/(8δ₁) | correct as written (n = ⌊1/(2δ₁)⌋ ≥ 1/(4δ₁) needs δ₁ ≤ 1/4) |
| Theorem 1′ (ii): from the full line to every quasi-stationary law | correct as written: Markov property at s₀, {X_{s₀} = full} ⊂ {T > s₀}, λ^{s₀+n} ≥ q^{s₀L}/2, 1 − λ ≤ ln(1/λ) |
| Theorem 1′ (iii), the **upper bound** | correct as written: from every state all coins dead (probability β^L) empties the line, so 1 − λ = Σ μ(x)P(x, ∅) ≥ β^L |
| Theorem 1: δ₁ ≤ (2/5)^L(1 + L/4) ≤ 0.112 for L ≥ 3; s₀L ≤ L²/2 | correct as written (the product decreases in L: ratio (2/5)(5 + L)/(4 + L) < 1) |
| "ln τ ≥ 0.916 L − 3 ln L − 2 at ε = 1/5" | correct [proved here for every L ≥ 3: 1 + L/4 ≤ (7/12)L and 4 ln 2 + 2L² ln(5/4) ≤ 0.755 L², product ≤ 0.44 L³ < e² L³, and ln(5/2) > 0.916] |

No step is wrong. The passage from one step to a lifetime is (i) + (ii) and costs exactly the factors 8 and
4 ln 2 + 2L² ln(1/q).

## 4. Theorem 1′, Theorem 2, Corollary 7, Proposition 6

**Theorem 1′ [proved in §5 of the text; re-derived].** The statement that is proved is the one in §5 (certificate,
δ₁ ≤ 1/4, then (i)–(iii)). The condition Ψ(f) ≤ f, κf < 1 is a quadratic inequality in f; it is solvable for some
z > 1 iff ε ≤ (√2 − 1)/2 = 0.207107 [checked: float search over the closed-form roots, `out_cert.txt`; `ref-b2`
gives the algebra]. The session's six certificates are valid in exact rationals and give δ₁ ≤ 1/4 from L = 3.
Repairs to §0: add the hypothesis; round the rates down (§2, item 2).

**Theorem 2 [proved in the text for the chain; re-derived].** (0): both open = shared coin and four private ones,
ρ1³ρ2²; both closed = 1 − 2q + ρ1³ρ2² by inclusion–exclusion; ε ≤ ε̃ iff q² ≤ ρ1³ρ2² iff ρ1 ≤ 1. Sites of different
cubes or different times read disjoint coins (sharing pattern from the oracle, §1), so P(S closed) ≤ ε̃^{|S|} and
P(S open) ≥ q^{|S|}; Lemmas 3, 4, Proposition 2 go through with ε̃ (Lemma 4 is analysis in one variable); Lemma 5
(b) with q; (iii) with (1 − ρ1)^{3L/2}(1 − ρ2)^L ≥ β^L. ε̃ ≤ 1/5 at equal densities iff ρ ≥ 0.964652 [checked:
1 − 2ρ³ + ρ⁵ is decreasing, 0.040066 at 0.9646, 0.039940 at 0.9647; `out_misc.txt` (b)]. As gump: needs the wall of §1.

**Corollary 7 [proved in the text; key steps re-derived].** The statement is meaningful: sets 𝓗_n and events O(J, n)
on one probability space with the sure implication (O′) and the joint bound (I). The comparison set ξ_n (defined
from the O's alone) is inside 𝓗_n by induction, satisfies (D) and (O) with "closed" = "O fails", its emptiness is
absorbing, so §2–§3 give P(ξ_n = ∅, ξ_{n−1} ≠ ∅) ≤ δ₁ and Theorem 1′ (i) gives both conclusions. (I) from
residue classes: in each time row at least a third of the sites of S lie in one class mod 3 (needs 3 | N), the
families {O(·, n)} for different n must be independent *as families* (§0 says "the events being independent for
different n"; repair the wording), so P ≤ ε^{|S|/3}. 124/125 ⇒ ε̃ = 1/5 ⇒ (5/2)^N/(8(1 + N/4)). It is applied to
nothing; for a deterministic automaton events at successive block steps are not independent families, so (I) would
have to be proved directly.

**Proposition 6 [proved in the text; re-derived].** a(0,1) = a(1,0) = P(b=3), a(0,5) = a(1,5) = P(b=0), the other
values with k ≤ 5 and (s,k) ≠ (0,0) are at least min(P(b=0), P(b=3)) (for a(0,3) = P(b ∈ {1,2}): otherwise P(b=0) and
P(b=3) would both exceed 1/3, against their product ≤ 1/64). α₋ = m, α₊ = 1 − m, m ≤ 1/8. Along a path the events
at successive times read different variables except that the dead neighbour of j_{s+1} cannot be j_s, which
replaces 1 − α₊⁶ by 1 − α₊⁵; 7m(1 − (1 − m)⁶) ≤ 0.4823. The values of α₋, α₊ and the constant 0.482304 hold on a
199 × 199 grid of densities [checked: `out_misc.txt` (d)]; ζ_t ⊂ X_t was not simulated by me. The statement excludes
one comparison process, as it says.

## 5. Numerical tests (attempts to break)

| test | command | result |
|---|---|---|
| Theorem 1, both bounds, against exact ln τ | `python3 chain.py thm 12` (1 min; `out_thm_L12.txt`) | 140 rows, L = 3…12, 14 densities (four on the edge q = 4/5, four inside, six outside): **0 violations inside the hypothesis**; the two inequalities also hold as formulas at every row outside it |
| the same on random densities | `python3 chain.py scan` (`out_scan.txt`) | 18,000 points (ρ1, ρ2, L), half on the edge q = 4/5, L = 3…8: 0 violations; smallest ln τ − lower = 17.83 (L = 3, q = 0.8); smallest (upper − ln τ)/upper = 0.095 |
| from the full line: max_t P_full(T = t) ≤ δ₁ ≤ (2ε)^L(1 + L/4), E_full T ≥ 1/(8δ₁) | `python3 chain.py full 10` (`out_full.txt`) | line chain and percolation chain, ε = 0.2, 0.15, 0.1, 0.05, 0.02, L = 3…10, t ≤ 80: 0 violations; largest ratio max_t P/δ₁ = 0.954 (percolation chain, ε = 0.02, L = 3) |
| the same in exact rationals | `python3 chain.py rational` (`out_rational.txt`) | L = 3…6, ε = 1/5 (ρ = (9/10, 80/81)) and 1/10: 0 violations; e.g. percolation ε = 1/5, L = 6: 1.015138·10⁻⁴ at t = 7 against δ₁ = 6.208·10⁻³ |
| Lemma 2 and Lemma 3's injection, exhaustively | `python3 peierls.py exhaust` (80 s; `out_exhaust.txt`) | every trajectory full → … → empty of a process with (D): (L, t) for L = 3…9, t ≤ 3; L ≤ 7, t = 4; (4, 5), (5, 5), (4, 6) (up to 970,775 trajectories): (1), Lemma 2 (a)–(d), "parent of exactly one node", encode/decode all hold; for every k, #{own-site sets of size k} ≤ coefficient of ε^k in Lemma 3's right-hand side, **with equality at the lowest orders** (e.g. L = 9, t = 2: 1/1, 54/54) |
| the same on longer rings (up to four parents at the root) | `python3 peierls.py exhaust 10,2 11,2 12,2 13,2 14,2 16,2 10,3` (30 s; `out_exhaust_long.txt`) | all assertions hold; e.g. L = 16, t = 2: 1/1, 208/208, 1320/2640, 672/2016, 4/16 — a root with r parents is counted r times by Lemma 3 (once for each choice of the parent the ring is read from), a harmless over-count |
| Lemma 3's right-hand side against the exact percolation chain | `python3 peierls.py chainrule` (`out_chainrule.txt`) | P_full(T = t) ≤ RHS ≤ δ₁ for ε = 0.02…0.2, L = 3…10, t ≤ 40; equality at t = 1 |
| Theorem 1′ with the session's certificates | `python3 peierls.py cert` (`out_cert.txt`) | 48 rows, L = 3…10: δ₁ ≤ 1/4, max_t P_full(T = t) ≤ δ₁, bound (ii) ≤ exact ln τ: 0 failures |
| Theorem 2, both bounds | `python3 chain.py row 12` (`out_row.txt`), `out_row_edge.txt` | row over shared coins, L = 4…12: 0 violations, including ε̃ = 1/5 exactly (ρ = (32/33, 297/320)) |
| the dependent-sites form of Proposition 2 (used by Theorem 2 and Corollary 7) on its extreme case | `python3 chain.py pperc` (`out_pperc.txt`) | percolation chain whose sites are closed in pairs together with probability ε̃² (so P(S closed) ≤ ε̃^{|S|} with equality on pairs), ε̃ = 0.2, 0.1, 0.05, 0.02, L = 4…12: max_t P_full(T = t) ≤ δ₁(ε̃), largest ratio 0.886 (ε̃ = 0.02, L = 4); 0 violations |
| precision of "exact ln τ" | `python3 chain.py prec` (`out_prec.txt`) | the float method (power iteration to componentwise relative convergence, 1 − λ = Σ μ(x)P(x, ∅), a sum of positive terms) agrees with 60-digit decimal arithmetic to 2·10⁻¹³ in ln τ, L = 3…6 |
| plain simulation at a larger L | `python3 sim.py big 16 0.2 20000 1000` (`out_sim_big.txt`) | L = 16, ε = 0.2, 2·10⁷ replica-generations from the full ring: 0 deaths for the line (smallest population seen 14) and 0 for the percolation chain (smallest 2); the theorem allows ≤ 43 in expectation — consistent, not a sharp test |

Selected rows (exact ln τ of the quasi-stationary law; lower and upper are Theorem 1's):

| L | ρ1 | ρ2 | ε | in hypothesis | lower | exact ln τ | upper |
|---|---|---|---|---|---|---|---|
| 3 | 0.92832 | 0.92832 | 0.2000 | edge | 0.274 | 18.099 | 23.720 |
| 8 | 0.92832 | 0.92832 | 0.2000 | edge | 2.787 | 44.070 | 63.252 |
| 12 | 0.92832 | 0.92832 | 0.2000 | edge | 5.404 | 64.912 | 94.878 |
| 8 | 0.90000 | 0.98765 | 0.2000 | edge | 2.787 | 47.152 | 71.997 |
| 8 | 0.99000 | 0.81624 | 0.2000 | edge | 2.787 | 57.704 | 87.236 |
| 8 | 0.89447 | 0.99990 | 0.2000 | edge | 2.787 | 53.093 | 109.663 |
| 8 | 0.96549 | 0.96549 | 0.1000 | yes | 8.988 | 62.105 | 80.796 |
| 8 | 0.99666 | 0.99666 | 0.0100 | yes | 28.797 | 118.436 | 136.810 |
| 8 | 0.92443 | 0.92443 | 0.2100 | no | 2.347 | 42.748 | 61.986 |
| 8 | 0.80 | 0.80 | 0.488 | no | −5.387 | 17.395 | 38.627 |
| 12 | 0.44 | 0.42 | 0.919 | no (gump) | −15.273 | 0.423 | 20.452 |

These reproduce the session's table where they overlap (23.163, 33.623, 44.064 at ρ = 0.9283; 32.117, 47.121, 62.113 at
0.9655; 0.770, 0.510, 0.424 at gump's densities; row 77.808 at ρ = 0.965, L = 12) with a code written separately:
the session's "one floating-point code" caveat is lifted for these entries.

The lower bound is never close: at the edge it claims e^{0.27} generations for L = 3 where the truth is e^{18.1};
over the 80 rows inside the hypothesis lower/exact lies between 0.011 and 0.25 and exact/upper between 0.46 and
0.90 (`out_misc.txt` (c)). A violation of the lower bound would need an error of the proof at the level of the
Peierls count, and that count is the part tested exhaustively and found tight (on the percolation chain, for which
it is sharp).

## 6. Scope: what this says about gump

- The theorems are about a Markov chain on 2^L states: gump's update rule at L cells of one row, the three cells
  beneath each **redrawn independently every generation**. In gump the cells beneath are cells: deterministic,
  correlated in space and time, and themselves neighbours of the row (the row feeds back on them). The proof uses
  independence over space-time sites in Lemma 3 and nowhere survives without it (Corollary 7's (I) is the place a
  dependent version would have to enter, and it is not applied to anything).
- The vessel is one-dimensional. A face of gump is a kagome layer with six in-layer neighbours per cell; (O) — "all
  three cells beneath alive and one live neighbour suffice" — is false as soon as a cell can have three live
  in-layer neighbours (n = 6 kills it). The session says so (§7 of the text) and proves that the obvious one-step
  comparison dies on such faces (Proposition 6).
- The densities. The hypothesis is P(all three cells beneath alive) = ρ1²ρ2 ≥ 0.8 (≥ 0.7929 by Theorem 1′'s method),
  i.e. ρ ≥ 0.928 for equal densities, ≥ 0.9647 for the row. Gump's layers run at 0.41–0.43: ρ1²ρ2 = 0.069–0.080, ten
  times too small. There the same chain dies at once: exact ln τ = 0.338, 0.373, 0.410 at ρ = 0.41, 0.42, 0.43, the
  same at L = 8, 10, 12 [checked: `out_gump_density.txt`]; 0.423 (line) and 0.495 (row) at (0.44, 0.42). So the
  result cannot be pushed to gump on these vessels by sharpening constants: the one-row chain is short-lived at
  gump's densities, whatever is proved about it.
- What it is: a correct, self-contained Peierls argument (oriented site percolation with three parents on a ring,
  explicit constant 1/5, extended to ε̃-dominated dependent sites), and a finite-size criterion (Corollary 7) that a
  future block argument could use if it could supply block events of probability ≥ 124/125 that are independent
  in time.

## 7. The Lean statements, by reading only (nothing was built)

Files read: `research/blast/lean/mathlib/GumpMath/RowLifeSharp.lean` (`lntau_paper`, line 180; `line_peierls2`,
line 28), `RowLifeDef.lean` (`red`, `lcell`, `under`, `coinPt`, `line`, `bias`, `line_step`), `SkinDef.lean` (`cfg`,
`next`, `weight`, `P`), `SkinChain.lean` (`Living`, `killed`), `ChainTilt.lean` (`IsQSD`, `survival`, `lifetime`),
`ChainExist.lean` (`IsDominantQSD`), `Gump/Basic.lean` (`offsets`, `rule`, `step`), `RowLifeCert.lean`,
`RowLifeET.lean`, `RowLifeKagomeQSD.lean` (`lntau_row`), `RowLifeMain.lean`, `lean/notes/rowlife.md`.

**Theorem 1 against `lntau_paper`: the same theorem, for rational densities.**
- Process: `line L` has real cells (1, 2j, −2j), coins (0, 2j−1, −2j), (0, 2j, −2j−1) with bias ρ1 and
  (1, 2j−2, −2j−2) with bias ρ2; `cfg x ω` is a configuration of the whole lattice, periodic under (0, 2L, −2L)
  (`red`), dead off the real and coin cells; `next` reads `Gump.step (cfg x ω)` at the real cells; `P` sums the
  product weights of the coin patterns. `Gump.offsets` and `Gump.rule` are the oracle's twelve offsets and B45/S345
  [compared by reading]. This is the process of §1 in the one-period quotient — the realisation that exists for every
  L, not the oracle's array torus.
- τ: `lifetime μ = ∑' t, ∑ y, (μ Q^t) y` for **every** μ with `IsQSD μ lam` (μ ≥ 0, Σ μ = 1, μQ = lam μ) on the
  non-empty states: E_μ T, as in the paper (which speaks of the unique law; Lean adds that a dominant one exists and
  proves uniqueness separately, `line_qsd_unique`, for 0 < ρ1, ρ2 < 1). `lifetime` is a `tsum` (0 by convention if
  the series diverged); `IsQSD.lifetime_eq` turns it into 1/hazard when the hazard is positive, which holds here
  since ρ1, ρ2 < 1 (β > 0), so the convention does not bite.
- Constants and range: `L * log (1/(2ε)) − log (1 + L/4) − log (4 log 2 + 2 L² log (1/q)) ≤ log τ ≤ L * log (1/β)`,
  `3 ≤ L`, `4/5 ≤ ρ1^2 * ρ2`: identical.
- **Hypothesis the paper lacks: `ρ1 ρ2 : ℚ`.** Every Lean theorem here is for rational densities; the paper's own
  example ρ1 = ρ2 = (4/5)^{1/3} is not an instance. (`0 ≤ ρ` in place of `0 < ρ` is immaterial given q ≥ 4/5.)
- From the full line: `line_peierls2` is P(alive at t, dead at t + 1) ≤ (2ε)^L(1 + L/4) for every t ≥ 0, i.e. the
  paper's P(T = t) bound for t ≥ 1; `ET_full_ge` is E_full T ≥ 1/(8(2ε)^L(1 + L/4)), L ≥ 3. Same.
  (`RowLifeMain.lean`'s `line_peierls`, with (5/2)·L·(2ε)^L, is an earlier weaker version kept in the tree.)

**Theorem 1′ against `lntau_cert`: same rate, not the same inequality.** The certificate hypotheses
(`0 < 1 − u − (f/z²)u³`, `1 + (f/z²)(1 + u + u²) ≤ (1 + f)(1 − u − (f/z²)u³)`) are algebraically the paper's κf < 1
and Ψ(f) ≤ f [proved here: 1 − κf = (1 − u − Qu³)/(1 − u) with Q = f/z², and (1 − u³)/(1 − u) = 1 + u + u²]. But
the O(ln L) term is `log (u^L + L·(f/z²)·max(u³, u⁶(1 + f)))`, not the paper's ln(u^L + L κf/(1 − κf)), the hypothesis
δ ≤ 1/4 is explicit (`hδ`), and the instances at ε = 1/20 and 1/100 use z = 179/10 and 97: rates 2.885 and 4.575
where the paper quotes 2.888 and 4.585.

**Theorem 2 against `lntau_row`:** `row N` is the paper's row shifted by one cell, in the one-period quotient, with
the wall of §1 built in (every non-real, non-coin point dead); `epsT = sqrt(1 − 2q + ρ1³ρ2²) ≤ 1/5`, `2 ≤ N`, the
same two bounds with L = 2N; extra explicit hypothesis `0 < ρ1^2 * ρ2`; rational densities.

**Corollary 7, Proposition 6:** not formalised (the session says so); only the comparison process
(`RowLifeOSP.lean`).

**Escape hatches [checked by grep].** In the 18 `RowLife*.lean` files and the 14 further project modules they import,
directly or not (`Gump.Basic`, `Layers`, `Sealed`, `SkinDef`, `SkinChain`, six `Chain*`, `DiceDef`, `DiceCert`,
`Certificate`): no
`sorry`, `admit`, `axiom`, `native_decide`, `implemented_by`, `unsafe`, `opaque`, `extern`. That the files compile
and that `#print axioms` gives the standard three is **[session's claim]**; I did not build.

## 8. Proposed wording for the ledger

> **[proved on paper; every step re-derived by two referees, one outside the session; the Peierls count tested
> exhaustively on small rings; never violated against exact chains for L ≤ 12; a Lean statement of the same theorem
> for rational densities exists, read but not rebuilt outside the session]** For the Markov chain that applies
> gump's rule to a ring of L ≥ 3 cells of one orientation on a line of a {111} layer (lattice periodic under
> (0, 2L, −2L); in the oracle's torus H = 2L for L ≠ 4), the three cells beneath each cell being redrawn every
> generation as independent coins of densities ρ1, ρ1, ρ2 and every other cell dead: if ρ1²ρ2 ≥ 4/5 then
> L·ln(1/(2ε)) − ln(1 + L/4) − ln(4 ln 2 + 2L² ln(1/q)) ≤ ln τ ≤ L·ln(1/β) — a theorem about a one-row chain over
> coins at densities ≥ 0.93, which at gump's own densities (0.41–0.44) dies in about one generation, and which says
> nothing about gump's faces or about gump with real cells beneath.

Grade: mathematics **verified to the standard of an independent line-by-line reading plus exhaustive small-case
tests**; relevance to gump **none claimed and none found**. Theorem 2 should carry "with the third face of each cube
held dead (a wall gump's rule would break)".

## 9. Not checked

- Lean: nothing built; the proofs inside the Lean files were not read, only statements and definitions.
- Corollary 7: no numerical test of mine (hand derivation only). Proposition 6: only its constants were computed.
- The session's §7 "sandwich chain floods" and §8 "threshold between 0.66 and 0.70": not examined (not part of any
  theorem; `ref-b2` F2 calls the second a conjecture and I agree with its reasoning without recomputing).
- "the line is the set of X cells of the girth-one tube (1,0),(0,L) of `rigour/geom.py`": not checked.
- Exact chains beyond L = 12; Lemma 2–3 exhaustively beyond the sizes listed; rings with free ends.
- The exact kernel through the oracle was summed in full only at L = 3 and L = 5 (line); for other L and for the
  row the identification rests on the role analysis of §1 (a proof) and on random one-step comparisons.
