# ref-b2: referee report on b2free (and b2tube, b2drift)

Referee `ref-b2`, 2026-12-02. Object of review: `research/blast/b2free/PROOF.md` at commit 3994c78 (Theorems 1, 1′, 2,
Corollary 7, Proposition 6); `b2tube/PROOF.md` and `b2drift/PROOF.md` below once committed. All scripts here are
written from `reference/oracle.py` and the definitions in the proofs, without the authors' code. Commands run from
`research/blast/ref-b2/`; outputs in `data/`.

## Verdicts (b2free)

| result | verdict |
|---|---|
| Theorem 1 (line, ρ1²ρ2 ≥ 4/5) | **correct as stated** for the chain defined by the closed form, every L ≥ 3 [proved: every step re-derived; Lemmas 2–3 checked exhaustively, below]. One named repair on the *identification with gump* at L = 4 (defect 1). |
| Theorem 1′ (certificates) | **correct**; the six certificates hold in exact rationals. The method reaches further than stated: a certificate exists iff ε ≤ (√2 − 1)/2 = 0.20711 (remark R1). |
| Theorem 2 (row over shared coins) | **correct as stated** for the chain; (0) and the domination P(S closed) ≤ ε̃^{\|S\|} re-derived; geometry and sharing pattern re-derived from the oracle. R_4 is a gump vessel only in a one-period quotient, as the author says (defect 1). |
| Corollary 7 | **correct as stated** (proof re-derived; constant checked). Satisfiable by a real event only trivially (single cells of the line); for any face with ≥ 3 in-layer neighbours no event is known (remark R2). |
| Proposition 6 | **correct as stated** (narrow: it kills one comparison, not all) [proved; checked numerically]. |
| §8 "line threshold between 0.66 and 0.70" | **overclaim**: [conjectured], not [measured] (defect 2). |

No inequality of any theorem was violated in any computation below. The theorems are about one-row chains (two
in-layer neighbours per cell) at coin densities ≥ 0.928 (0.965 for the row); they say nothing about gump's faces at
gump's densities, which the author states.

## Defects, ranked

1. **The line of L = 4 cells is not realised in the oracle's torus** (`PROOF.md` §1, "Geometry [checked by script]";
   §0 "for every L ≥ 3"). In the cubic torus H = 2L = 8 the cell above p_j at offset (0, 2, 2) is the coin two
   layers beneath p_{j+2}, so a coin feeds two cells and the closed form fails: `python3 geom.py line 4 full` →
   65,536 one-step comparisons against `oracle.step`, **33,974 mismatches** (`data/geom.txt`); b2free's own
   `python3 line.py geom 4` and `line.py validate 4 50` stop on their assertion (`AssertionError` at line.py:56).
   L = 4 is the only bad size: a coin equals an above cell of another line cell iff L | 4
   (`python3 -c "import geom; print([L for L in range(3,17) if geom.cubic_collision(L)])"` → `[4]`, `data/quotient.txt`).
   In the quotient of the lattice by the single period (0, 2L, −2L) the line has the stated structure for every
   L = 3…16, and the row by (L, −L, 0) for L = 4, 6, 8, 10 with the stated sharing pattern (`geom.quotient_check`,
   `geom.row_quotient_check`). **Repair:** say "realised in the oracle's torus H = 2L for L ≥ 3, L ≠ 4 (validated
   L = 3, 5, 6, 8 here; 3, 5, 8, 11 by the author); for every L in the quotient by (0, 2L, −2L)". The mathematics is
   unaffected: the theorems are about the closed-form chain.
2. **§8 and README claim 6: "the line's true threshold for equal densities is between 0.66 and 0.70 [measured,
   exact]".** The data (L ≤ 13) show the per-cell step of ln τ falling at every density from 0.66 to 0.70
   (0.022 → 0.011 at 0.66; 0.413 → 0.289 at 0.70); nothing at these sizes excludes the step reaching 0 at 0.70, nor
   staying positive at 0.65. The only proved statement is the upper end from Theorem 1′ with R1: supercritical for
   ρ1²ρ2 > 1 − 0.20711, i.e. ρ ≥ 0.9256 for equal densities. **Repair:** label the interval [conjectured].
3. **§0 Corollary 7, wording:** "the events being independent for different n" must read "the families
   {O(·, n)} independent for different n" (as §6 states and the proof uses). Pairwise independence across n is not
   enough for the product over time rows in (I).

## Remarks (not defects)

- **R1. The certificate's exact range [proved here].** Writing A = u/(1−u), B = 1/(z²(1−u)²), Ψ(f) ≤ f with κf < 1 is
  the quadratic −κf² + (1 + κA − B)f − A ≥ 0, solvable iff 1 − √(κA) ≥ √B, i.e. z(1 − u) ≥ 1 + u², i.e.
  **ε ≤ u(1 − u)/(1 + u²)** with u = εz. The maximum over u is at u = √2 − 1 and equals **(√2 − 1)/2 = 0.207107**;
  the best rate at given ε is ln z* with z* = u*/ε, u* = (1 + √(1 − 4ε(1+ε)))/(2(1+ε)) (at ε = 1/5: z* = 5/2, the
  author's; at ε = 1/10: ln z* = 2.0728 against the author's 2.0669). Numerical check: bisection over a grid of
  (z, f) gives the last certified ε = 0.2071063 (grid 3000 × 1500 in (z, f), floats);
  exact rationals: ε = 41/200 has the certificate (z, f) = (903/500, 23/5) (`python3 cert.py`). So Theorem 1′ holds
  for ε < 0.20711 (q > 0.79289), slightly beyond the stated 1/5; the author's "no certificate for ε ≥ 0.21" is right.
- **R2. Corollary 7's hypothesis.** It is met by a real event only trivially: on Λ_N with blocks = cells,
  O(J, n) = "site open" satisfies (O′) by (O) and (I) with ε̃ = ε directly (no residue classes needed), giving a
  weaker form of Theorem 1. The residue-class route costs ε → ε^{1/3} (hence 124/125 instead of 4/5). At N = 3 the
  conclusion (mean ≥ 1.116) is weaker than the trivial T ≥ 1 plus one step; it becomes informative from N = 6
  (12.2), N = 9 (146.7) (`python3 cert.py`). For a face with ≥ 3 in-layer neighbours no block event with "whatever
  the rest of the state" is exhibited, and Proposition 6 with the sandwich measurement says one-step versions fail.
- **R3. Where the bound is tight.** For gump's line and row chains the bounds are very loose: max_t P_full(T = t) /
  ((2ε)^L(1 + L/4)) ≤ 1.3 × 10⁻⁷ over L = 3…12 at four threshold densities (largest at L = 3), and ≤ 1.9 × 10⁻¹⁰ for
  the row at ε̃ = 1/5 (L = 4…12) (`data/pt_threshold.txt`). The method itself is sharp: for the percolation chain
  (the extreme process with (D) and (O)) Lemma 3's right-hand side is attained exactly at t = 1 and to 0.9999 at
  t = 2 (L = 3, ε = 0.05), 0.9911 at L = 8 (`data/l3_perc.txt`); never exceeded over ε ∈ {0.05, …, 0.9},
  L ∈ {3, 4, 6, 8, 10}, t ≤ 40.

## What was checked, with commands

| check | command | result |
|---|---|---|
| line and row rebuilt from `oracle.offsets`; closed form against `oracle.step` | `python3 geom.py line 3 full`; `geom.py line L` (L = 5, 6, 8); `geom.py row L` (L = 6, 8, 10) | 0 mismatches: L = 3 all 4,096 (state, coin-subset) pairs; L = 5, 6, 8: all 2^L states × 300 random coin subsets; row L = 6, 8, 10 the same. Sharing at L = 6: `[(0, 5), (1, 2), (3, 4)]` = (p_{m−1}, p_m), m even (`data/geom.txt`) |
| negative controls | `python3 geom.py neg 5 line`; `geom.py neg 6 row` | 204 / 1,280 and 368 / 2,560 mismatches: fail as they must |
| Lemma 2 (a)–(d), the encoding, its decoding, its membership in the family of Lemma 3, and N_t(k) ≤ R_t(k) for every k | `python3 gen.py enum L t` for (L, t) = (3, 2…4), (4, 2…5), (5, 2…4), (6, 2…4), (7, 2…3), (8, 2…3) | **every** dry-set sequence G_0 = ∅, …, G_t = ℤ_L with E(G_{s−1}) ⊂ G_s (up to 133,935 sequences): 0 violations; leading coefficients equal (e.g. L = 8, t = 3: N/R = 1/1, 40/40, 612/640, 96/264, 12/288) (`data/gen_enum.txt`) |
| Lemma 3's RHS vs exact P(T = t), percolation chain | `python3 exact.py l3 perc ε L 40` | max over t ≥ 2 of the ratio 0.9999 (L = 3, ε = 0.05); never > 1 (`data/l3_perc.txt`) |
| Theorem 1/2 "every t" bound, exact rationals | `python3 exact.py ptq line 9/10 80/81 6 25`; `ptq row 32/33 297/320 6 25`; `ptq perc 1/5 5 25`; `ptq pperc 1/25 6 25` | ε = 1/5 and ε̃ = 1/5 exactly: the bound holds; ratios 2.1 × 10⁻¹⁴ (line, L = 6), 5.8 × 10⁻¹⁵ (row, L = 6), 0.018 (percolation, L = 5), 0.0063 (pair-correlated percolation, L = 6) |
| the same in floats, L ≤ 12 | `python3 exact.py pt KIND args L 200` (batch in `data/pt_threshold.txt`) | see R3 |
| certificates, Corollary 3, constants of Theorems 1, 2, Corollary 7, Proposition 6 | `python3 cert.py` | all six certificates valid in exact rationals; (1/(2ε), 5) valid at ε = 1/5 and 199/1000, invalid at 201/1000; ρ = 0.964652 for ε̃ = 1/5; 3 ln L + 2 dominates the O(ln L) terms for 3 ≤ L < 10⁵ (margin ≥ 2.82); Prop. 6 constant 0.482304 (`data/cert.txt`) |
| Proposition 6 | `python3 prop6.py table`; `prop6.py sim r1 r2 12 8` | α claims hold on a 99 × 99 density grid; max of 7α₋(1 − α₊⁶) = 0.48230 (at ρ = (½, ½)); at (0.44, 0.42) it is 0.2270; on a 6-regular torus, ζ_t ⊂ X_t in 200 runs × 8 steps at three densities (0 exceptions); mean \|ζ_t\| far below 7\|ζ_0\|·0.4823^{t−1} (`data/prop6.txt`) |
| quasi-stationary ln τ against Theorems 1, 2 | `python3 exact.py tau KIND args 4 12` | `data/tau.txt` |

Proof steps re-derived by hand (no defect found): Lemma 1; (D), (O) and (1); E(G) = ⋃γ°; Lemma 2 (a)–(d) including
the three own sites between consecutive parents and the root with one parent; the injectivity of S ↦ encoding;
Lemma 4's identity for F_{d+1} and the monotonicity in Q_d; the coefficient extraction of Proposition 2;
Corollary 3's algebra and the threshold remark (15ε² + 2ε − 1 = (5ε − 1)(3ε + 1)); Theorem 1′ (i) (n = ⌊1/(2δ₁)⌋,
E T ≥ 3n/4 ≥ 1/(8δ₁)), (ii) (Lemma 5 (b), the Markov property at s₀, ln(1/λ) ≤ (ln 2 + s₀L ln(1/q))/n), (iii);
(0) and P(S closed) ≤ ε̃^{|S|} (needs ε ≤ ε̃, true since q² ≤ ρ1³ρ2²) and P(S open) ≥ q^{|S|} for the row;
Corollary 7's residue-class bound; Proposition 6 (a), (b) including the dependence between consecutive path sites
(factorising by time rows: the certified-dead neighbour at time s − 1 cannot be j_{s−1}, whose U ≤ α₋ < α₊, so each
row costs at most α₋(1 − α₊⁵) ≤ α₋(1 − α₊⁶); the stated bound even drops one factor α₋).
