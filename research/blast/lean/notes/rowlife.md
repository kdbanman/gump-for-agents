# Exponential lifetime, machine-checked: the line face of gump (Lean arm, agent `leanrow`, 2026-12-02)

Source: `research/blast/b2free/PROOF.md` (Theorem 1, agent `b2free`), refereed on paper in
`research/blast/ref-b2/REVIEW.md` (correct as stated for the closed-form chain; defect F1: L = 4 is not realised in
the oracle's array torus). Files (all new): `mathlib/GumpMath/RowLifeDef.lean`, `RowLifeUpper.lean`,
`RowLifePeierls.lean`, `RowLifeMain.lean`, `RowLifeQSD.lean`, `RowLifeRoot.lean`, `RowLifeSharp.lean`,
`RowLifeKagome.lean`, `RowLifeKagomeH.lean`, `RowLifeKagomeMain.lean`, `RowLifeKagomeQSD.lean`,
`mathlib/AxiomsRowLife.lean`, `statements_rowlife.json`,
this note.

**Also Theorem 2** (§4): the same for the kagome row over gump's real shared coins, ε̃ in place of ε, every even
L ≥ 4 (`lntau_row`, `row_peierls2`).

**What is now a theorem of Lean's kernel, about gump's own rule** (`Gump.step`, through the skin of `SkinDef.lean`):
**Theorem 1 of the paper, as stated there** (`lntau_paper`). On a ring of L ≥ 3 cells of one orientation along a line
of a {111} layer, over fresh coins with 0 ≤ ρ1, ρ2 < 1 and q = ρ1²ρ2 ≥ 4/5, the chain killed at the line's death has a
dominant quasi-stationary law, and every quasi-stationary law has

    L·ln(1/(2ε)) − ln(1 + L/4) − ln(4 ln 2 + 2L²·ln(1/q))  ≤  ln τ  ≤  L·ln(1/β),

ε = 1 − q, β = (1 − ρ1)²(1 − ρ2), τ = E_μ T; and from the full line P(alive at t, dead at t + 1) ≤ (2ε)^L·(1 + L/4)
at every t, for every L ≥ 1 (`line_peierls2`). **The lifetime grows exponentially in L.** It is the first lower bound
on a lifetime in the repository that the kernel has checked (until now: upper bounds, and certified numbers at fixed
sizes). The formalisation found **no hole** in the paper's proof; it re-organises it (no genealogy trees, no path
space: an induction over time on families of gaps, §2) and on the way proves the root bound slightly sharper
(ε^L + (5/2)ε²·L·(2ε)^L ≤ (2ε)^L(1 + L/4)).

Kernel tier only: no `native_decide`, no `sorry`, no new axiom. `lake env lean AxiomsRowLife.lean` prints
`[propext, Classical.choice, Quot.sound]` for 60 theorems and `[propext, Quot.sound]` for `maxgap_overlap`.
Labels: **[proved]** = kernel-checked Lean theorem. Not refereed.

## 1. The object (`RowLifeDef.lean`)

`line L : Skin`: real cells p_j = (1, 2j, −2j), j < L; coins the three cells beneath each, (0, 2j−1, −2j) and
(0, 2j, −2j−1) one layer in, (1, 2j−2, −2j−2) two layers in (coin 3j + k is the k-th cell beneath p_j); `red L` reduces
a point modulo the single period (0, 2L, −2L) to the representative with 0 ≤ y < 2L. So `Skin.cfg x ω` is the
configuration of the **whole lattice, periodic under (0, 2L, −2L)**, in which the line cells and the coins are as
x and ω say and every other point is dead (the other two orientations of the layer, everything above, everything
deeper). One generation is `Gump.step` on it, read at the line (`Skin.next`); the kernel is `Skin.P` with biases
`bias ρ1 ρ2` (ρ1 for k = 0, 1; ρ2 for k = 2).

**Which realisation, exactly.** This is the one-period quotient, the repair of `ref-b2` defect F1. It is not the
oracle's array torus H = 2L: there, at L = 4, a coin two layers beneath p_{j+2} is the cell above p_j and the closed
form fails (33,974 of 65,536 comparisons, `ref-b2/geom.py line 4 full`). Nothing here is claimed about array tori.

| paper (PROOF.md §1) | Lean | |
|---|---|---|
| Lemma 1: x′_j = 1 ⟺ x[j−1] + x[j] + x[j+1] + b_j ≥ 4 | `line_step`: `step ((line L).cfg x ω) (lcell i) = decide (4 ≤ bit x ((i + L - 1) % L) + bit x i + bit x ((i + 1) % L) + (bit ω (3 * i) + bit ω (3 * i + 1) + bit ω (3 * i + 2)))` for `0 < L`, `i < L` | **[proved]** for every L ≥ 1 (paper: L ≥ 3) |
| geometry: the 3L cells beneath are distinct, none on the line | `coinPt_inj`, and in `line_step` every one of the twelve neighbours is computed | **[proved]** |
| (D) dry closed neighbourhood ⇒ dry next | `dry_stays` | **[proved]** |
| (O) three heads and a live cell in the closed neighbourhood ⇒ alive | `open_lives` | **[proved]** |
| independence of sites | `weight_heads` (P(all three heads at every cell of A) = q^|A|), `dead_set_le` (H) | **[proved]** |

The proof of `line_step` computes the twelve neighbours of p_i: (0, ±2, ∓2) give p_{i±1} read modulo L, the three
beneath are coins 3i, 3i + 1, 3i + 2 (`cfg_under`), and the other seven have (x, layer) different from every real
cell's (1, 1) and every coin's (0, −1), (1, −3), which `red` preserves (`cfg_dead`). n ≤ 5, so B45/S345 is the
threshold (`rule_le_five`).

## 2. The Peierls bound, as an induction over time (`RowLifePeierls.lean`)

**Abstract setting.** L sites (`ZMod L`), a finite state set σ with `live : σ → ZMod L → Bool`, a kernel
P ≥ 0 and two hypotheses: (D) `P y x ≠ 0 → inE y i → dry x i` (`inE y i`: i − 1, i, i + 1 dry in y) and (H) for
every S with no site in `inE y`, `∑ x, P y x * ind (∀ i ∈ S, dry x i) ≤ ε ^ S.card`.

**What was changed on the way (the proof is the paper's, organised differently).** The paper builds a genealogy
tree per outcome on path space and takes a union bound over encodings. Here no path space and no tree is built:

1. `pal` (scanning lemma, the paper's Lemma 2 (a), (b) at one node): for one state y and a segment of n < L sites
   whose two neighbouring sites are outside `inE y`, ε^(own sites) ≤ Σ over the segment's shapes of
   ε^(own) · Π 1{parent is a maximal gap of y}. Shapes (`shapesF`) are generated left to right: an own site, or a
   parent interior followed by min(r, 3) own sites (the "three own sites between parents" of Lemma 2 (b) is proved
   inside `pal`: the site after a run of `inE` is outside it, the next is alive, the next has a live neighbour).
2. `one_step`: from y, for pairwise disjoint arcs, P(all maximal gaps next) ≤ Π (shape sums in y), by (D) (the
   arcs' end sites are outside `inE y`) and (H) on the union of their own sites.
3. `bound_all`: **for every s and every list Γ of distinct arcs, P_{x₀}(every arc of Γ is a maximal gap at time s)
   ≤ Π W_s(|γ|)**, W_0 = 0, W_{s+1}(m) = Tf(W_s)(m) (the shape sum with parent weights W_s(ℓ + 2)). Induction on s
   with one generation at a time (`pow_succ` of the matrix). Families whose arcs overlap have probability 0
   (`maxgap_overlap`); the parents of distinct arcs are distinct because their interiors are (`prodTerms_parents`).
   This is the paper's Lemma 3 below the root, with its abstract trees folded into the recursion of W.
4. The root, two ways. `root_le` (first version, cruder): the ring is cut at one site b outside `inE y`, so
   P(all dead next) ≤ ε·Σ_b (shape sum of the L − 1 sites after b); bound ε·L·W_{t+1}(L − 1), giving (5/2)·L·(2ε)^L.
   `root2_le` (`RowLifeRoot.lean`, the paper's root): the ring is read from the start a of a run of `inE y`; the
   parent is a maximal gap of y, the three sites after the run and the three before a are own sites (`own_after`,
   `own_before`), the rest is a segment for `pal`. With the certificate (`death2_gf`) the root sum is at most
   ε^L + L·z^{−L}·(f/z²)·max(u³, u⁶(1 + f)); at (1/(2ε), 5) that is ε^L + (5/2)ε²·L·(2ε)^L ≤ (2ε)^L(1 + L/4).
   (The paper bounds the same sum by ε^L + L z^{−L} κf/(1 − κf) summing over all lengths after the first parent;
   here the length is fixed by L and the sup is taken, which is why the constant comes out smaller.)
5. `Wseq_gf` (Lemma 4): if u = εz < 1, Q = f/z², 1 − u − Qu³ > 0 and (1 + Q(1 + u + u²))/(1 − u − Qu³) ≤ 1 + f
   (this is the paper's Ψ(f) ≤ f, rearranged), then Σ_{1 ≤ m ≤ N} W_s(m) z^m ≤ f for every s, N. Proved on partial
   sums: P_{N+1} ≤ 1 + uP_N + Q(1 + u + u² + u³P_N) by a truncated Cauchy product (`sum_range_diag_flip`).
6. `cert_fifth`: (z, f) = (1/(2ε), 5) is a certificate for 0 < ε ≤ 1/5 (Corollary 3).

| paper | Lean | difference |
|---|---|---|
| Prop. 2 + Cor. 3: from the full line P(T = t) ≤ (2ε)^L (1 + L/4), every t ≥ 1 | `line_peierls2 : … (hq : 4 / 5 ≤ ρ1 ^ 2 * ρ2) (hq1 : ρ1 ^ 2 * ρ2 < 1) (t : ℕ) : ∑ y, (PL ρ1 ρ2 ^ t) (full L) y * (ind (∃ i, liveL y i = true) * ∑ x, PL ρ1 ρ2 y x * ind (∀ i, dry liveL x i)) ≤ (2 * ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ)) ^ L * (1 + L / 4)` (`RowLifeSharp.lean`) | same, every L ≥ 1 |
| (first version) | `line_peierls`: the same with (5/2)·L·(2ε)^L, L ≥ 2 (`RowLifeMain.lean`) | weaker, superseded |

## 3. The quasi-stationary lifetime (`RowLifeUpper.lean`, `RowLifeQSD.lean`)

| paper | Lean | difference |
|---|---|---|
| Thm 1′ (iii): 1 − λ ≥ β^L, ln τ ≤ L ln(1/β) | `lifetime_le` (every quasi-stationary law; τ ≤ β^{−L} and ln τ ≤ L·ln(1/β)) | same |
| Thm 1′ (i): P(T ≤ n) ≤ nδ₁ | `dead_le2`: P_full(dead at n) ≤ n·(2ε)^L·(1 + L/4) (`dead_le`: with (5/2)L) | same |
| Lemma 5 (b): P_x(X_{s₀} = full) ≥ q^{s₀L}, s₀ = ⌊L/2⌋ | `reach_full` | same |
| Thm 1′ (ii), first display | `lam_pow_ge`: `lam ^ (L / 2 + n) ≥ q^(L·(L/2)) * (1 - deadP n)` | same |
| Thm 1′ (ii): δ₁ ≤ 1/4 ⇒ ln τ ≥ ln(1/δ₁) − ln(4 ln 2 + 4s₀L ln(1/q)) | `lntau_of_dead` (any δ ∈ (0, 1/4] with P_full(dead at n) ≤ nδ) | same |
| **Theorem 1**, L ≥ 3: L ln(1/(2ε)) − ln(1 + L/4) − ln(4 ln 2 + 2L² ln(1/q)) ≤ ln τ ≤ L ln(1/β) | `lntau_paper : (∃ μ lam, … IsDominantQSD μ lam) ∧ ∀ {μ lam}, … IsQSD μ lam → (L : ℝ) * Real.log (1 / (2 * ε)) - Real.log (1 + L / 4) - Real.log (4 * Real.log 2 + 2 * (L : ℝ) ^ 2 * Real.log (1 / q)) ≤ Real.log (lifetime μ) ∧ Real.log (lifetime μ) ≤ L * Real.log (1 / β)` (ε, q, β written out as casts of the rationals) | **same**; ρ1, ρ2 < 1 assumed (β > 0) |
| (first version) | `lntau_ge`, `line_lifetime`: L ≥ 5, ln((5/2)L) in place of ln(1 + L/4) | weaker, superseded |

`line_lifetime` also gives the existence of a dominant quasi-stationary law (`exists_dominant`), so the bounds are not
about an empty set; it assumes 0 ≤ ρ1, ρ2 < 1 (β > 0, hence λ < 1 and τ finite) and 4/5 ≤ ρ1²ρ2.



### Theorem 1′: sharper rates by certificates (`RowLifeCert.lean`)

`line_peierls_cert`, `lntau_cert`: for any certificate (z, f) at ε₀ (`cert_mono`: then at every ε ≤ ε₀),
P(alive at t, dead at t + 1) ≤ z^{−L}(u₀^L + L·Q·M₀) and ln τ ≥ L·ln z − ln(u₀^L + L·Q·M₀) − ln(4 ln 2 + 2L² ln(1/q))
when that δ is ≤ 1/4 (u₀ = ε₀z, Q = f/z², M₀ = max(u₀³, u₀⁶(1 + f))). **Instance** `lntau_tenth`: (z, f) = (79/10, 9)
at ε₀ = 1/10, so for ρ1²ρ2 ≥ 9/10 and every L ≥ 1, ln τ ≥ L·ln 7.9 − ln(0.79^L + 0.3506·L) − ln(4 ln 2 + 2L² ln(1/q))
**[proved]**: the paper's rate 2.067 at ε = 1/10. **[measured]** (a grid search over this file's certificate
condition, z on a geometric grid of ratio 1.002 from 1.01, f on a grid of 0.01 up to 40; the script, run with
`python3 -c`, is below): the best rates ln z are 0.915, 1.507, 2.072, 2.889, 3.870, 4.575 at ε = 1/5, 3/20, 1/10, 1/20, 1/50,
1/100, against the paper's 0.916, 1.504, 2.067, 2.888, 3.870, 4.585: the same condition up to the grids.

    import math
    ok = lambda e, z, f: (1 - e*z - f/z**2*(e*z)**3 > 0 and
                          1 + f/z**2*(1 + e*z + (e*z)**2) <= (1 + f)*(1 - e*z - f/z**2*(e*z)**3))
    for e in [0.2, 0.15, 0.1, 0.05, 0.02, 0.01]:
        z, best = 1.01, None
        while z < 1/e:
            if any(ok(e, z, k/100) for k in range(1, 4000)): best = z
            z *= 1.002
        print(e, best, math.log(best))


### "In particular" and the rate (`RowLifeCor.lean`)

`lntau_simple`: for L ≥ 3, L·ln(1/(2ε)) − 3 ln L − 2 ≤ ln τ ≤ L·ln(1/β) (at ε = 1/5: ln τ ≥ 0.916·L − 3 ln L − 2,
the paper's §0 sentence) **[proved]**. `lntau_rate`: for every η > 0 there is L₀ (any L₀ > 144/η² + 4/η + 3) with
ln τ ≥ (ln(1/(2ε)) − η)·L for all L ≥ L₀ and every quasi-stationary law: liminf ln τ/L ≥ ln(1/(2ε)) > 0
**[proved]**.


### Uniqueness of the quasi-stationary law (`RowLifeUnique.lean`)

`full_to_all` (Lemma 5 (a)) and `line_qsd_unique`: for 0 < ρ1, ρ2 < 1 the line killed at its death has exactly one
quasi-stationary law, positive on every living state **[proved]** (through `KilledChain.one_class`, with `reach_full`
for Lemma 5 (b); λ > 0 for every law because all coins heads keeps a live cell). So τ in `lntau_paper` is a single
number. The same for the row: `fullR_to_all`, `row_qsd_unique` (`RowLifeKagomeUnique.lean`) **[proved]**.

## 4. Theorem 2: the kagome row over gump's real shared coins (`RowLifeKagome.lean`, `RowLifeKagomeH.lean`, `RowLifeKagomeMain.lean`)

**The object.** `Row.row N`: the 2N cells r_m = (m, 1 − m, 0) of the layer x + y + z = 1 (normal y for m even, x for
m odd; consecutive cells nearest neighbours), closed by the single period (2N, −2N, 0); coins the 5N cells beneath,
pair k = (r_{2k}, r_{2k+1}) owning five: coin 5k = (2k, −2k, −1) beneath **both** (one layer in), 5k + 1, 5k + 2
beneath r_{2k} only, 5k + 3, 5k + 4 beneath r_{2k+1} only. This is the paper's row (1 + m, −m, 0) shifted by one
cell. Real coins of gump: the shared cell is one coin, read by both cells.

| paper | Lean | |
|---|---|---|
| Lemma 1 for the row, sharing pattern of `line.py rowgeom` | `row_step_Y`, `row_step_X` (against `Gump.step`, every N ≥ 1), `coinR_inj`, `rowR_next` | **[proved]** |
| (D), (O) | `rowR_dry`, `rowR_open` | **[proved]** |
| the b's independent for different cubes | `blocks` (E[Π_k G_k] = Π_k E[G_k] over the skin's product weights) | **[proved]** |
| identity (0): P(both closed) = 1 − 2q + ρ1³ρ2² = ε̃², one closed: ε ≤ ε̃; so P(all of S closed) ≤ ε̃^|S| | `block_E`, `rowR_dead_le`, `prod_Ek_le` | **[proved]** |
| **Theorem 2, survival**: if ε̃ ≤ 1/5, from the full row P(T = t) ≤ (2ε̃)^L (1 + L/4) | `row_peierls2 : … (hq1 : ρ1 ^ 2 * ρ2 < 1) (hε : epsT ρ1 ρ2 ≤ 1 / 5) (t : ℕ) : ∑ y, (PR ρ1 ρ2 ^ t) (fullR N) y * (ind (∃ i, liveR y i = true) * ∑ x, PR ρ1 ρ2 y x * ind (∀ i, dry liveR x i)) ≤ (2 * epsT ρ1 ρ2) ^ (2 * N) * (1 + ((2 * N : ℕ) : ℝ) / 4)` | **[proved]**, every L = 2N ≥ 2 |

| Lemma 5 (b) for the row, Theorem 1′ (i)–(iii) | `reach_fullR` ((ρ1³ρ2²)^(N·N) ≥ q^(L·L/2)), `dead_leR`, `lam_pow_geR`, `hazard_geR`, `lntau_of_deadR` (`RowLifeKagomeQSD.lean`) | **[proved]** |
| **Theorem 2**: if ε̃ ≤ 1/5, for every even L ≥ 4, L·ln(1/(2ε̃)) − ln(1 + L/4) − ln(4 ln 2 + 2L² ln(1/q)) ≤ ln τ(R_L) ≤ L·ln(1/β) | `lntau_row : (∃ μ lam, … IsDominantQSD μ lam) ∧ ∀ {μ lam}, … IsQSD μ lam → ((2 * N : ℕ) : ℝ) * Real.log (1 / (2 * epsT ρ1 ρ2)) - Real.log (1 + ((2 * N : ℕ) : ℝ) / 4) - Real.log (4 * Real.log 2 + 2 * ((2 * N : ℕ) : ℝ) ^ 2 * Real.log (1 / q)) ≤ Real.log (lifetime μ) ∧ Real.log (lifetime μ) ≤ ((2 * N : ℕ) : ℝ) * Real.log (1 / β)` | **[proved]**, same statement; 0 ≤ ρ1, ρ2 < 1, q > 0 |

The abstract Peierls theorems (`death2_le`, `death2_gf`) are used unchanged: only (H) changes (ε̃ for ε), which is
the paper's "remark on dependent sites" made literal. The consequences for τ are the line's proofs carried over
(`RowLifeKagomeQSD.lean` was produced from `RowLifeQSD.lean` by renaming, with the row's own all-heads and all-tails
weights).

## 5. Not proved here, not checked

- Theorem 1′ with other certificates as named numbers (the general
  certificate lemma `Wseq_gf` is there, the numbers 1.504 … 4.585 are not instantiated), Corollary 7, Proposition 6.
- No referee has read these files. Definitions to read first: `RowLife.red`, `lcell`, `under`, `coinPt`, `line`,
  `bias`, `PL`, `liveL`, `full`, `Peierls.inE`, `maxgap`, `shapesF`, `Tf`, `Wseq`.

## Reproduce

    cd research/blast/lean/mathlib
    lake build GumpMath.RowLifeSharp      # the line: RowLifeDef, Upper, Peierls, Main, QSD, Root, Sharp (minutes, < 2 GB)
    lake build GumpMath.RowLifeKagomeQSD  # the row: RowLifeKagome, KagomeH, KagomeMain, KagomeQSD
    lake env lean AxiomsRowLife.lean
    cd .. && python3 statements.py --check
