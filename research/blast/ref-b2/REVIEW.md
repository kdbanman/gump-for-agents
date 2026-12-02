# ref-b2: referee report on b2free, b2tube, b2drift

Referee `ref-b2`, 2026-12-02. Objects: `research/blast/b2free/PROOF.md` at 3994c78 (Theorems 1, 1′, 2, Corollary 7,
Proposition 6); `b2tube/PROOF.md` (Theorems B, R, Lemma A, Proposition L, Lemma P, Corollary) and `b2drift/PROOF.md`
(Lemma C, N1, N2, N3, Theorem R, Lemma P) as committed at the time of reading (b2tube af67e46 and the PI snapshots
after it, and `PROOF2.md` at 2bdc41b by b2tube's successor; b2drift b195537). All scripts here are written from `reference/oracle.py` and the definitions in the
proofs, not from the authors' code. Commands run from `research/blast/ref-b2/`; outputs in `data/`.

## Summary of verdicts

| result | verdict |
|---|---|
| b2free Theorem 1 (line, ρ1²ρ2 ≥ 4/5) | **correct as stated** for the closed-form chain, every L ≥ 3 [proved; every step re-derived; Lemmas 2–3 checked exhaustively]. Named repair to its *identification with gump* at L = 4 (defect F1). |
| b2free Theorem 1′ | **correct**; all six certificates valid in exact rationals. The method reaches ε < (√2 − 1)/2 = 0.20711, not only 1/5 (remark F-R1). |
| b2free Theorem 2 (row, shared coins) | **correct as stated** for the chain [proved; (0) and the domination re-derived; sharing pattern re-derived from the oracle]. Not a statement about a hull face's edge row (F-R4). |
| b2free Corollary 7 | **correct as stated**; satisfiable by a real event only trivially (F-R2). |
| b2free Proposition 6 | **correct as stated** (it excludes one comparison, not all). |
| b2free §8 "line threshold between 0.66 and 0.70" | **overclaim** (defect F2): [conjectured]. |
| b2tube Theorem B | **correct as stated** [proved; re-derived; exhaustive checks]. |
| b2tube Lemma A, Claims 1–2, Theorem R, Lemma P, Corollary | **correct as stated** [proved; re-derived]. The dependence structure is right: only sequential conditional product bounds are used, never independence in space-time. |
| b2tube Proposition L | **correct**; the table reproduced by independent code to 1–2·10⁻⁶ below every stated upper bound. |
| b2tube `PROOF2.md`: Theorem B* (threshold 1/9), Lemma M, the ceiling ε_c ≈ 0.2945 | **correct as stated** (the ceiling given p_c ≈ 0.7055) [re-derived; B*'s count checked exhaustively; nec at 12 cells reproduced]. |
| b2tube statement S | finite and decidable in principle; **not decidable by any computation in reach** at the sizes where it might hold; the author's own measurement refuted S at u = 12 under Theorem B's φ⁻⁵ (T-R1), no longer under B*'s 1/9 (T-R4). Margin at u = 16 unknown. |
| b2drift Lemma C, N1, N2, N3 | **correct as stated** [proved; re-derived]. Each excludes one class of certificates, as stated. |
| b2drift Theorem R, Lemma P | **correct given the quoted planar fact (PF)** [deterministic part checked exhaustively at small sizes and at random at t = 8n, n ≤ 10]. Threshold 10^(−12321): no use in practice, as the author says. |

No inequality of any theorem was violated in any computation below. Nothing here proves an exponential lifetime
for gump, or for the dice surrogate on any face with more than two in-layer neighbours per cell: b2free's theorems
are about one-row chains at coin densities ≥ 0.926; b2tube's and b2drift's reductions await an unproved finite
statement.

---

## 1. b2free

### Defects, ranked

**F1. The line of L = 4 cells is not realised in the oracle's torus** (`PROOF.md` §1, "Geometry [checked by
script]"; §0 "for every L ≥ 3"). In the cubic torus H = 2L = 8 the cell above p_j at offset (0, 2, 2) is the coin two
layers beneath p_{j+2}, so a coin feeds two cells and the closed form fails: `python3 geom.py line 4 full` → 65,536
one-step comparisons against `oracle.step`, **33,974 mismatches** (`data/geom.txt`). b2free's own
`python3 line.py geom 4` and `python3 line.py validate 4 50` stop on their assertion (`AssertionError`, line.py:56).
L = 4 is the only bad size: a coin is an above cell of another line cell iff L | 4
(`python3 -c "import geom; print([L for L in range(3,17) if geom.cubic_collision(L)])"` → `[4]`; `data/quotient.txt`).
In the quotient of the lattice by the single period (0, 2L, −2L) the line has the stated structure for every
L = 3…16, and the row (by (L, −L, 0)) for L = 4, 6, 8, 10 with the stated sharing pattern (`geom.quotient_check`,
`geom.row_quotient_check`). **Repair:** "realised in the oracle's torus H = 2L for L ≥ 3, L ≠ 4; for every L in the
quotient by (0, 2L, −2L)". The mathematics is unaffected (the theorems are about the closed-form chain).

**F2. "The line's true threshold for equal densities is between 0.66 and 0.70 [measured, exact]"** (§0, §8; README
claim 6). Over L ≤ 13 the per-cell step of ln τ is still falling at every density 0.66–0.70 (0.022 → 0.011 at 0.66;
0.413 → 0.289 at 0.70); these sizes exclude neither a step that reaches 0 at 0.70 nor one that stays positive at
0.65. The only proved statement is Theorem 1′ with F-R1: supercritical (ln τ ≥ c L − O(ln L), c > 0) for
ρ1²ρ2 > 0.79289, i.e. ρ > 0.9256 for equal densities. **Repair:** label the interval [conjectured].

**F3. Wording of Corollary 7 in §0:** "the events being independent for different n" must read "the families
{O(·, n)}, n ≥ 1, independent" (as §6 states and the proof of (I) uses: the product over time rows needs it).

### Remarks

**F-R1. The exact range of the certificate [proved here].** With A = u/(1−u), B = 1/(z²(1−u)²), the condition
Ψ(f) ≤ f, κf < 1 is −κf² + (1 + κA − B)f − A ≥ 0, solvable iff 1 − √(κA) ≥ √B; since √(κA) = u²/(z(1−u)) and
√B = 1/(z(1−u)), this is z(1 − u) ≥ 1 + u², i.e. **ε ≤ u(1 − u)/(1 + u²)**, u = εz (and then κf = √(κA) < 1 at the
double root). The maximum over u is at u² + 2u − 1 = 0, u = √2 − 1, value **(√2 − 1)/2 = 0.207107**. At given ε the
best rate is ln z*, z* = u*/ε, u* = (1 + √(1 − 4ε(1+ε)))/(2(1+ε)): ε = 1/5 gives z* = 5/2 (the author's); ε = 1/10
gives ln z* = 2.0728 (author 2.0669). Checks: `python3 cert.py range` (65 s; `data/cert_range.txt`): bisection over a
(z, f) grid of 3000 × 1500 points puts the last certified ε at 0.2071063; in exact rationals ε = 41/200 has the certificate (z, f) = (903/500, 23/5) and
(1/(2ε), 5) is valid at 199/1000, invalid at 201/1000 (`python3 cert.py`, `data/cert.txt`). So Theorem 1′ gives an
exponential lifetime for ε < 0.20711; the author's "no certificate for ε ≥ 0.21" is right. The limit is the
certificate's, not the union bound's [measured, numerical, truncated at m ≤ 500]: summing the abstract-tree weights
directly, sup_d F_d(5/2) = 1.3335 at ε = 1/5 (the certificate uses f = 5); F_d(z) stays bounded at ε = 0.23 for
z = 2 and diverges for every z ≥ 1.05 at ε ≥ 0.245 (`python3 lemma4.py 0.2 2.5 5 40 400`; `lemma4.F_values`). A
sharper certificate (keeping the m ≤ 2 terms of F in Q) could take Lemma 3 to ε ≈ 0.235; the "linear part" limit
1/4 is not reached.

**F-R2. Corollary 7's hypothesis.** Met by a real event only trivially: on Λ_N with blocks = cells and
O(J, n) = "site open", (O′) is (O) and (I) holds with ε̃ = ε directly; the residue-class route costs ε → ε^{1/3}
(124/125 instead of 4/5). The conclusion is 1.116 at N = 3 (empty), 12.2 at N = 6, 146.7 at N = 9 (`python3 cert.py`).
For a face with ≥ 3 in-layer neighbours no block event with "whatever the rest of the state" is exhibited anywhere.

**F-R3. Where the bounds are tight.** For gump's line and row chains the "every t" bound is extremely loose:
max_t P_full(T = t) / ((2ε)^L(1 + L/4)) ≤ 1.3·10⁻⁷ over L = 3…12 at the four threshold densities
ρ1 = ρ2 = (4/5)^{1/3}; (0.9, 80/81); (0.99, 0.8162); and ≤ 1.9·10⁻¹⁰ for the row at ε̃ = 1/5, L = 4…12
(`data/pt_threshold.txt`). The quasi-stationary bounds: lower 5.40 against exact 64.91 at ε = 1/5, L = 12; the
upper bound's tightest ratio exact/bound is 0.795 (ρ = 0.9655, L = 4) over 83 (density, L) pairs
(`data/tau.txt`). The method itself is sharp: for the percolation chain (the extreme process with (D) and (O))
Lemma 3's right-hand side equals P(T = 1) and is reached to 0.9999 at t = 2 (L = 3, ε = 0.05) and 0.9911 at L = 8;
never exceeded over ε ∈ {0.05, 0.2, 0.3, 0.5, 0.7, 0.9}, L ∈ {3, 4, 6, 8, 10}, t ≤ 40 (`data/l3_perc.txt`).

**F-R4. The row is not the hull's edge row.** README and §0 call R_L "the row that runs along an edge of a hull
face". On the octahedral hull |x| + |y| + |z| ≤ R, the edge row of the face x + y + z = R (cells with z = 0) has two of
its three cells beneath (the ones at z = −1 and z = −2, among them every shared one) on the adjacent face's own
layer x + y − z = R (R = 9: `(1,8,0)` → `(1,6,−2)`, `(0,8,−1)`; `(2,7,0)`, `(3,6,0)` share `(2,6,−1)`; command in
the list at the end). On a hull they are live cells of the other face, not coins. Theorem 2 is about fresh coins;
the phrase is description, not a claim of the theorem, but it should not be read as one.

### What was checked (b2free)

| check | command | result |
|---|---|---|
| line and row rebuilt from `oracle.offsets`; closed form against `oracle.step` | `python3 geom.py line 3 full`; `geom.py line L` (L = 5, 6, 8); `geom.py row L` (L = 6, 8, 10) | 0 mismatches: L = 3 all 4,096 (state, coin subset) pairs; L = 5, 6, 8 and row L = 6, 8, 10: all 2^L states × 300 random coin subsets. Sharing at L = 6: `[(0, 5), (1, 2), (3, 4)]` (`data/geom.txt`) |
| negative controls | `python3 geom.py neg 5 line`; `geom.py neg 6 row` | 204 / 1,280 and 368 / 2,560 mismatches |
| Lemma 2 (a)–(d), encoding, decoding, membership in Lemma 3's family, N_t(k) ≤ R_t(k) for every k | `python3 gen.py enum L t`, (L, t) = (3, 2…4), (4, 2…5), (5, 2…4), (6, 2…4), (7, 2…4), (8, 2…3) | **every** dry-set sequence ∅ = G_0, …, G_t = ℤ_L with E(G_{s−1}) ⊂ G_s (up to 970,775 sequences at (7, 4)): 0 violations; leading coefficients equal (L = 7, t = 4: N/R = 1/1, 28/28, 336/357, 3472/4193) (`data/gen_enum.txt`, `data/gen_enum_7_4.txt`) |
| the same on long rings (Lemma 2, encoding in Lemma 3's family, decoding; not the counts) | `python3 gen.py rand L t N seed`, (L, t) = (12, 6), (16, 8), (20, 10), (9, 12) | 4,500 random admissible sequences, 0 violations (`data/gen_rand.txt`) |
| Lemma 3's RHS against exact P(T = t), percolation chain | `python3 exact.py l3 perc ε L 40` | see F-R3 |
| "every t" bound in exact rationals at ε = 1/5, ε̃ = 1/5 exactly | `python3 exact.py ptq line 9/10 80/81 6 25`; `ptq row 32/33 297/320 6 25`; `ptq perc 1/5 5 25`; `ptq pperc 1/25 6 25` | holds; ratios 2.1·10⁻¹⁴, 5.8·10⁻¹⁵, 0.018, 0.0063 (pperc: pairs closed together, the extreme case of the "dependent sites" remark) |
| the same in floats, L ≤ 12 | `python3 exact.py pt KIND args L 200` | `data/pt_threshold.txt` |
| quasi-stationary ln τ against Theorems 1, 2 | `python3 exact.py tau KIND args 4 12` | no violation in 83 rows; reproduces b2free's table (0.4231, 7.8060, 24.5959, 92.0436 for the line at L = 12; 0.4948, 21.4542, 77.8084 for the row) (`data/tau.txt`) |
| certificates, constants | `python3 cert.py` | all valid; ρ = 0.964652 for ε̃ = 1/5; 3 ln L + 2 dominates the O(ln L) terms for 3 ≤ L < 10⁵ with margin ≥ 2.82; Prop. 6 constant 0.482304 |
| Proposition 6 | `python3 prop6.py table`; `prop6.py sim r1 r2 12 8` | α claims hold on a 99 × 99 density grid, max 7α₋(1 − α₊⁶) = 0.48230 (at ρ = (½, ½)), 0.2270 at (0.44, 0.42); ζ_t ⊂ X_t in 200 runs × 8 steps at three densities on a 6-regular torus; mean \|ζ_t\| below the bound (`data/prop6.txt`) |

Caution for anyone recomputing ln τ at high density: power iteration stopped on the ℓ¹ change of μ gives ln τ = 73.50
instead of 92.04 (ρ = 0.9655, L = 12), because 1 − λ = μ·kill is carried by states of tiny mass; stop on the
relative change of μ·kill, starting from the full state (`exact.qsd`).

Re-derived by hand, no defect: Lemma 1; (D), (O), (1); E(G) = ⋃γ°; Lemma 2 (a)–(d); injectivity of S ↦ encoding;
Lemma 4's identity and monotonicity; the coefficient extraction (Proposition 2); Corollary 3
(15ε² + 2ε − 1 = (5ε − 1)(3ε + 1)); Theorem 1′ (i)–(iii); (0), P(S closed) ≤ ε̃^{|S|} (uses ε ≤ ε̃, i.e.
q² ≤ ρ1³ρ2²) and P(S open) ≥ q^{|S|}; Corollary 7 and (I); Proposition 6 (a), (b) (by time rows each factor is at
most α₋(1 − α₊⁵) ≤ α₋(1 − α₊⁶); the stated bound even drops one α₋).

---

## 2. b2tube

### Verdict on the reduction

Theorem R ("S(u, T, H, ε) with ε < φ⁻⁵ ⟹ P(T_ext ≤ tT) ≤ t(n+1)x⁻ⁿ on the tubes (1,1),(0,2un)"; Corollary:
ln τ ≥ (ln x/2u)L − 3 ln L − C) is **proved**. Steps re-derived:
- **Lemma A**: E[M_{s+1} | X_s = x] = Π_j Σ_y P_{z_j}(x|_{R_j}, y)V_{T−s−1}(y) ≤ M_s uses only that, given X_s, the
  restrictions to disjoint segments are independent (product kernel) with the true outside z_j = x|_{∂R_j} as one
  admissible action. Correct for any outside, including one that depends on the other blocks.
- **Claim 1** is a sequential conditional bound: conditional on 𝓕_{tT}, P(K ⊂ C_t) ≤ ε^{|K|} on the event that the
  blocks are occupied (Lemma A + S), then induction over stages. This is exactly what Theorem B asks
  (P(𝒮 closed) ≤ ε^{|𝒮|}); no space-time independence is claimed or needed.
- **Claim 2** (both parities) and D̂_t ⊂ D_t by monotonicity of er; X_{tT} = ∅ ⇒ D̂_t = ℤ_n (H has no empty state).
- **Theorem B**: Steps 1–5, including Lemma B2 (d)'s removal argument, the factorisation of Step 3 (parents of the
  runs of an eroded set are disjoint and non-adjacent), Φ(g) = (c + g + 2cg)/(1 − cg), the fixed point
  (β² ≥ 4yc² ⟺ ε ≤ (v − 1)/(v²(v + 1)); maximum φ⁻⁵ at v = φ), and the ring closure.
- **Lemma P** path (i)–(v) on the tube's neighbour lists; **Corollary**: μ(y_0) ≥ α^{3Lm}, and
  t = ⌊xⁿ/(2(n+1))⌋ ≥ xⁿ/(4(n+1)) because ⌊a⌋ ≥ a/2 for a ≥ 1.

| check | command | result |
|---|---|---|
| Lemma B2 (a)–(e) and \|M\| = n + Σ #runs(E_s) on every minimal history | `python3 vB.py enum n t`, (n, t) = (2, 2), (3, 3), (3, 5), (4, 3), (4, 4), (5, 3), (5, 4), (6, 3) | up to 1,048,576 histories, 556 minimal: 0 violations; Σ_M ε^{\|M\|} below the bound at ε = 1/20, 1/12, 0.09 (`data/vB.txt`) |
| Theorem B against exact independent closures | `python3 vB.py chain n ε 60`, n = 4, 6, 8 | ratio truth/bound ≤ 0.028 |
| x(ε) quoted in §4 | `python3 vB.py x` | 17.56, 10.60, 4.000, 2.778; φ⁻⁵ = 0.09017 |
| tube (1,1) neighbour lists from `oracle.offsets` | `python3 tubegame.py nb` | identical to §1 |
| Proposition L, independent float code | `python3 tubegame.py game 40` (26 s) | V_t(x_X) = 0.2938388, 0.6458411, 0.8273405, 0.9159701, 0.9591082, 0.9801008, 0.9932448, 0.9988841 at t = 4, 8, …, 40: each 1–2·10⁻⁶ below the stated upper bound |
| §6 (ii) / README 4: the optimal adversary at 12 cells | `python3 tubegame.py game 30` (`data/tubegame.txt`) | from the best start P(empty at T = 10) = 0.684140 (stated 0.684); decay rate of 1 − V_t at t = 30: 0.180 per generation, i.e. hazard 1 − e^{−0.180} = 0.165 (stated 0.165; §2's "0.18" is the same number as a rate) |

### Remarks on S and its margin

**T-R1. The author's own data refute S at u = 12 for the H used.** A fixed adversary and a fixed start give a lower
bound on V^f_T, so the Monte Carlo can refute S, never support it. At u = 12, T = 60, θ = 6 the re-measured worst
failure is 0.103 ± 0.007 > φ⁻⁵ = 0.0902 (§6 table; 1.9σ): S(12, 60, H_6, ε) is false for every admissible ε
[measured]. At u = 16 the lower bounds are 0.035–0.044 ± 0.005; the margin against the optimal adaptive adversary is
**unknown** (on 12 cells the optimal adversary empties the segment 12.7× faster than a dead outside and 2.75× faster
than the best myopic one, §6 (ii)).

**T-R2. Decidability.** S is a finite statement: the recursion of §2 over 2^{6u} states, ≤ 2^{10} actions, T steps, in
rational arithmetic, decides it. The computation stops near 24 cells (u = 4); S can only hold at u ≳ 14 (84+ cells),
so no computation described decides it. The author says so.

**T-R3. What S would give.** If S held at u = 16, T = 90 with ε = 0.044: x(0.044) = 12.80 (§6 says 12), rate
ln x/32 = 0.0797 per unit of length (against the measured 0.67–0.69), and the Corollary's bound
n ln x − ln 4(n+1) + ln T − ln(ln 2 + 3L(⌈L/2⌉ + 5) ln(1/α)) is −2.68, −1.18, 0.60, 2.53 at L = 64, 96, 128, 160
units: vacuous below 128 units (384 cells) (command in the list at the end).


### b2tube, second part (`PROOF2.md`, commit 2bdc41b)

| result | verdict |
|---|---|
| Theorem B* (threshold 1/9) and Theorem R* | **correct as stated** [proved; re-derived]: the runs of D ∩ par_s(I) are runs of D (a site next to par_s(I) lies in no parent), so the eroded constraint survives the factorisation; Ψ(g) = c + ĉ²g/(1 − c₂g); (C*) is the discriminant condition multiplied by (1 − a); c₂g* ≤ β/(2y) < ½ because cc₂ < ĉ². |
| Lemma M (a)–(d) | **correct as stated** [proved; re-derived]: f_H ≥ f_0 because H has no empty half; so nec bounds every H. |
| "ceiling of the method" ε_c ≈ 0.2945 | **correct given p_c^site ≈ 0.7055** (numerical literature value, as stated). |
| §4 tables | 12-cell nec at gump's densities **reproduced** with independent code; the rest not rerun. |

| check | command | result |
|---|---|---|
| (C*) threshold and best x | `python3 vB.py bstar` | bisection ε = 0.11111111 = 1/9, maximiser x = 2.25000; (C*) at (1/9, 9/4) exactly 3/8 = 3/8; best x = 18.468, 11.532, 5.246, 4.532, 3.585 at ε = 0.035, 0.05, 1/12, 0.09, 0.1 (as stated) (`data/bstar.txt`) |
| B*'s count against every minimal history | `python3 vB.py bstar` (independent G′ recursion) | (n, t) = (3, 2), (3, 3), (4, 2), (4, 3), (4, 4), (5, 2), (5, 3), (6, 2): number of minimal histories of size k ≤ the coefficient of ε^k of Σ_D ε^{n−\|D\|}ΠG′ for every k, with **equality at the two lowest orders** (e.g. n = 4, t = 4: 1/1, 8/8, 32/36, 120/172); Σ_M (1/9)^{\|M\|} ≤ (1/9)ⁿ + n(9/4)⁻ⁿ |
| nec(2, T) at (0.44, 0.42), 12 cells | `python3 tubegame.py nec 8` | 0.4420, 0.5208, 0.6063, 0.6638, 0.7183, 0.7645, 0.8031, 0.8354 for T = 1…8 (stated 0.442, 0.521, 0.606, 0.664, …, 0.835) (`data/nec12.txt`) |

**T-R4.** With B*, T-R1 no longer excludes u = 12: 0.103 ± 0.007 lies 1.2σ below 1/9 = 0.1111 — not excluded, not
supported (the Monte Carlo is a lower bound on the game value). The successor's §0 says so correctly.

---

## 3. b2drift

### Verdicts

- **Lemma C** [proved; re-derived]: β^k ≤ (M/m)λ^{kT−1} for all k gives β ≤ λ^T; Bernoulli gives the T/(1 − β) cap.
- **N1** [proved; re-derived]. (i) uses (F1)–(F3) and the light cone: under P_y with y dead on R_{k−1}, cells of R_{k−1}
  farther than T from its complement have a_i(X_{T−1}) = 0. (ii) the forced chain: P(Y_{k−1} ∈ G, Y_k ∉ G) ≤
  max_{x∈G} P_x(X_T ∉ G)/κ. The corollary's w_T ≤ 3D(2T+1) + 3: ∂_T R_{k−1} lies in columns [a_k − T, a_k] ∪ [0, T − 1]
  (the wrap of column H − 1 to column 0 included). Correct; it limits *return sets with bounded look-ahead* only.
- **N2** [proved; re-derived]. The induction on t covers λ ∈ [1 − (t−1)δ/8, 1]; Lemma A's half-empty states (light cone,
  finite-range dependence, Chebyshev over the 2^{|W|+1} coordinates) are sound. Limited to fixed (W, T, δ) and the
  family of covers (nH, nK),(0, nD), as stated.
- **N3** [proved; re-derived], including Lemma J (Taylor bound with e^{−u_max}, Var Y ≥ p_0 m²) and the choice
  ϵ = ½ min(ū/4, c_1ū²/16) in both branches of step (3); the strip of step (4) counts j·p copies of x_1 (with
  (j/p)N_n = j·n·n_1·N_1).
- **Theorem R** [proved given (PF)]. The sparseness bound q = ε^{1/χ} (greedy selection at block distance ≥ 2m + 1,
  χ = (4m+1)²), W_{s+1} ⊇ N[W_s ∖ C_s] along the snake, the certificate through Lemma C, and the constants
  (16·3¹⁴·10⁻⁹ = 0.0765; 8n·0.0766^{n/2} = 0.188 at n = 4; 0.81 e^{1.2846n}; ε_0 = 10^{−12321} at T = 8L;
  L ≈ 238 from exp(1.5 − 0.5L²) = ε_0) re-derived. Lemma P's deterministic part re-derived (h_a = |A ∩ D| + h_b column
  by column; run ends charged at most twice; ℓ_A ≤ 6h_a + 4k_A − 2|A ∩ D| + 2 ≤ 10k_A + 6d_0 − 2|A ∩ D| + 2; the three
  cases; no holes because every other component reaches 𝒪 through its lowest, necessarily wet, site).

| check | command | result |
|---|---|---|
| Lemma P deterministic part, exhaustive: minimal K′, (c1), no holes, K′ ∩ A determined by A, ℓ_A ≤ 10k_A + 6d_0 − 2\|A∩D\| + 2, ℓ_A ≤ 14k_A, Σk_A ≥ min(\|D\|, n/2) | `python3 lemmaP.py n t`, (n, t) = (3, 2), (3, 4), (3, 6), (4, 2), (4, 3), (4, 4), (5, 2), (5, 3), (6, 2) | 38,373 bad instances in all, 0 violations; largest ℓ_A/k_A = 6.0 (`data/lemmaP.txt`) |
| the same at the lemma's s_1 = 8n (all three cases, ℓ_A ≤ 14k_A claimed for every A) | `python3 lemmaP.py rand n N seed` (closures i.i.d. at wet sites), n = 4, 6, 8, 10; `python3 lemmaP.py wall n N seed` (a block of columns closed at every wet site), n = 6, 8, 10, 12 | 35,328 bad instances: 30,453 case E, 4,875 case N, 2,142 of them with a component reaching level 0; 0 violations; largest ℓ_A/k_A = 6.0 (`data/lemmaP_rand.txt`) |
| §2 table: ln τ and the best return-set certificate, 9 and 12 cells (exact) | `python3 facecheck.py 1 1 3 6`; `python3 facecheck.py 2 0 2 3` (face graph from `oracle.offsets`, peeling) | ln τ = 2.6946 and 3.9818; certified 1.081, 1.626, 1.791, 1.948, 2.052, 2.131 (9 cells, T = 1…6) and 1.546, 2.163, 2.488 (12 cells, T = 1…3): identical to the table (`data/facecheck.txt`) |

Not checked: (PF) itself (quoted from Kesten); the circuit count 2·3^ℓ (the standard non-reversing-walk bound is
4·3^{ℓ−1}, smaller); the 12-cell table at T = 4…6; §5 and §7 (conjectured / measured, not part of any theorem).

---

## Commands for numbers quoted only in the text

- F-R1: `python3 cert.py range` (analytic maximum, grid bisection, best rates); `python3 cert.py` (exact-rational
  witnesses 41/200, 199/1000, 201/1000).
- F-R4: `python3 -c "import sys; sys.path.insert(0,'../../../reference'); import oracle; R=9; row=[(x,R-x,0) for x in range(R+1) if (x%2)+((R-x)%2)==1]; [print(p, [tuple(p[i]+o[i] for i in range(3)) for o in oracle.offsets([i for i in range(3) if p[i]%2][0]) if sum(o)<0]) for p in row[1:4]]"`
- T-R3: `python3 -c "import math, vB; x=vB.xof(0.044); print(x, [round(n*math.log(x)-math.log(4*(n+1))+math.log(90)-math.log(math.log(2)+3*32*n*(16*n+5)*math.log(31250/2541)),2) for n in range(2,6)])"`.

## Not checked (all three)

- b2free: L > 12 for the kernels; Lemma 2 exhaustively beyond L = 8 (t ≤ 3) and L = 7 (t ≤ 4); the sandwich
  measurement (§7, one size, one code); the "exact ln τ" near the threshold (`line_tau_crit.txt`).
- b2tube: `gameup.py`'s integer rounding (only the float values reproduced); the Monte Carlo of §6 (not rerun);
  the 15-cell game; Lemma 0 (quoted from the Lean arm). `PROOF2.md`: the 128-density scan, ε*, the 18-cell and
  girth-one tables (only nec at 12 cells and gump's densities rerun); §6's first bullet (a sketch, as labelled).
- b2drift: (PF); the cloned front exponents; `run_drop.sh`.
- No result was checked in Lean.
