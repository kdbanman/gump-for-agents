# Exponential lifetime, machine-checked: the line face and the kagome row of gump (Lean arm, agent `leanrow`, 2026-12-02)

Source: `research/blast/b2free/PROOF.md` (Theorems 1, 1′, 2, agent `b2free`), refereed on paper in
`research/blast/ref-b2/REVIEW.md` (correct as stated for the closed-form chains; defect F1: L = 4 is not realised in the
oracle's array torus). Files (all new): `mathlib/GumpMath/RowLifeDef.lean`, `RowLifeUpper.lean`, `RowLifePeierls.lean`,
`RowLifeMain.lean`, `RowLifeQSD.lean`, `RowLifeRoot.lean`, `RowLifeSharp.lean`, `RowLifeCert.lean`, `RowLifeCor.lean`,
`RowLifeUnique.lean`, `RowLifeET.lean` (the line); `RowLifeKagome.lean`, `RowLifeKagomeH.lean`, `RowLifeKagomeMain.lean`,
`RowLifeKagomeQSD.lean`, `RowLifeKagomeUnique.lean` (the row); `RowLifePeriodic.lean`; `RowLifeOSP.lean`; `mathlib/AxiomsRowLife.lean`, `statements_rowlife.json`,
this note.

## 0. What is now a theorem of Lean's kernel, about gump's own rule

Both chains are skins of `SkinDef.lean`: one generation is `Gump.step` (the function `check.sh` ties to
`reference/oracle.py` and the 2012 logs) on a configuration of the whole lattice, with the cells beneath replaced by
fresh independent coins. Nothing is transcribed.

**Theorem 1, as stated in the paper** (`lntau_paper`). On a ring of L ≥ 3 cells of one orientation along a line of a
{111} layer, over fresh coins with 0 ≤ ρ1, ρ2 < 1 and q = ρ1²ρ2 ≥ 4/5, the chain killed at the line's death has a
dominant quasi-stationary law, and every quasi-stationary law has

    L·ln(1/(2ε)) − ln(1 + L/4) − ln(4 ln 2 + 2L²·ln(1/q))  ≤  ln τ  ≤  L·ln(1/β),

ε = 1 − q, β = (1 − ρ1)²(1 − ρ2), τ = E_μ T. From the full line P(alive at t, dead at t + 1) ≤ (2ε)^L·(1 + L/4) at
every t, every L ≥ 1 (`line_peierls2`), and E_full T ≥ (2ε)^{−L}/(8(1 + L/4)) (`ET_full_ge`, `RowLifeET.lean`). For 0 < ρ1, ρ2 the law is unique (`line_qsd_unique`). In the paper's "in
particular" form: ln τ ≥ L·ln(1/(2ε)) − 3 ln L − 2 (0.916·L − 3 ln L − 2 at ε = 1/5, `lntau_simple`), and for every
η > 0, ln τ ≥ (ln(1/(2ε)) − η)·L for all large L (`lntau_rate`). **The lifetime grows exponentially in L.**

**Theorem 1′** (`lntau_cert`, `line_peierls_cert`): the same with any certificate (z, f); instances at every ε of the
paper's list (`lntau_3_20`, `lntau_tenth`, `lntau_1_20`, `lntau_1_50`, `lntau_1_100`; rates 1.504, 2.067, 2.885,
3.870, 4.575), e.g. `lntau_tenth`: for ρ1²ρ2 ≥ 9/10, ln τ ≥ L·ln 7.9 − ln(0.79^L + 0.3506·L) − ln(4 ln 2 + 2L² ln(1/q)),
the paper's rate 2.067; and
**beyond the paper's 4/5** (`lntau_wide`, the referee's remark that the certificate reaches ε ≈ 0.2071): for
ρ1²ρ2 ≥ 0.793, ln τ ≥ L·ln 2 − ln(0.414^L + 0.0798·L) − ln(4 ln 2 + 2L² ln(1/q)) for every L ≥ 1.

**Theorem 2, as stated in the paper** (`lntau_row`, `row_peierls2`, `row_qsd_unique`): the same for the kagome row of
L = 2N ≥ 4 cells over gump's **real shared** cells beneath (two cells of one cube read one coin), with
ε̃ = (1 − 2q + ρ1³ρ2²)^{1/2} ≤ 1/5 in place of ε.

These are the first lower bounds on a lifetime in the repository that the kernel has checked (until now: upper
bounds, and certified numbers at fixed sizes). **The formalisation found no hole in the paper's proofs.** It
re-organises them (no genealogy trees and no path space: an induction over time on families of gaps, §2), proves the
root bound slightly sharper (ε^L + (5/2)ε²·L·(2ε)^L ≤ (2ε)^L(1 + L/4)), and states exactly which realisation the
closed form is about (§1, the referee's F1).

Kernel tier only: no `native_decide`, no `sorry`, no new axiom. `lake env lean AxiomsRowLife.lean` prints
`[propext, Classical.choice, Quot.sound]` for 74 theorems, `[propext, Quot.sound]` for `maxgap_overlap` and
`[propext]` for the two periodicity lemmas.
Labels: **[proved]** = kernel-checked Lean theorem; **[measured]** = computed by a program. Not refereed.

`sh research/blast/lean/check.sh --mathlib` **passed** at 09:57–09:59 UTC on 2026-12-02 ("lean: all checks passed":
STATEMENTS.md current, 370 rows; 214 core headline theorems; the 2012 logs identical; three soups equal to the oracle;
the whole Mathlib package builds). Its count "117 theorems" was read while another agent's run was rewriting the same
`.lake/axioms.txt`; the same loop run separately at 10:00 UTC gives 418 lines, 73 of them from `AxiomsRowLife.lean`,
none beyond the allowed axiom sets. (An earlier run, 09:31–09:39, failed only on another agent's then-unfinished
`GumpMath/SkinMarg.lean`.)

## 1. The objects and Lemma 1 (`RowLifeDef.lean`, `RowLifeKagome.lean`)

`line L : Skin`: real cells p_j = (1, 2j, −2j), j < L; coins the three cells beneath each, (0, 2j−1, −2j) and
(0, 2j, −2j−1) one layer in, (1, 2j−2, −2j−2) two layers in (coin 3j + k is the k-th cell beneath p_j); `red L` reduces
a point modulo the single period (0, 2L, −2L) to the representative with 0 ≤ y < 2L. So `Skin.cfg x ω` is the
configuration of the **whole lattice, periodic under (0, 2L, −2L)**, in which the line cells and the coins are as x and
ω say and every other point is dead (the other two orientations of the layer, everything above, everything deeper).
The kernel is `Skin.P` with biases `bias ρ1 ρ2` (ρ1 for k = 0, 1; ρ2 for k = 2).

`Row.row N`: the 2N cells r_m = (m, 1 − m, 0) (normal y for m even, x for m odd; consecutive cells nearest
neighbours), closed by the single period (2N, −2N, 0) (`redR`); coins the 5N cells beneath, pair k = (r_{2k}, r_{2k+1})
owning five: coin 5k = (2k, −2k, −1) beneath **both**, 5k + 1, 5k + 2 beneath r_{2k} only, 5k + 3, 5k + 4 beneath
r_{2k+1} only (`biasR`: ρ2 for the two two layers in). This is the paper's row (1 + m, −m, 0) shifted by one cell.

**Which realisation, exactly.** Both are one-period quotients, the referee's repair of F1. Neither is the oracle's
array torus: there, at L = 4, a coin two layers beneath p_{j+2} is the cell above p_j and the closed form fails
(33,974 of 65,536 comparisons, `ref-b2/geom.py line 4 full`). In the quotient Lemma 1 holds for every L ≥ 1 (line)
and every N ≥ 1 (row). `line_cfg_periodic`, `row_cfg_periodic` (`RowLifePeriodic.lean`) **[proved]**: the
configuration repeats under the period at every point of the lattice. Nothing here is claimed about array tori.

| paper | Lean | |
|---|---|---|
| Lemma 1: x′_j = 1 ⟺ x[j−1] + x[j] + x[j+1] + b_j ≥ 4 | `line_step`: `step ((line L).cfg x ω) (lcell i) = decide (4 ≤ bit x ((i + L - 1) % L) + bit x i + bit x ((i + 1) % L) + (bit ω (3 * i) + bit ω (3 * i + 1) + bit ω (3 * i + 2)))` for `0 < L`, `i < L` | **[proved]**, every L ≥ 1 |
| the same for the row, sharing pattern of `line.py rowgeom` | `row_step_Y` (r_{2k}: coins 5k + 1, 5k, 5k + 2), `row_step_X` (r_{2k+1}: coins 5k + 3, 5k, 5k + 4), `rowR_next` | **[proved]**, every N ≥ 1 |
| the cells beneath are distinct, none on the line/row | `coinPt_inj`, `coinR_inj`; every one of the twelve neighbours is computed in the proofs | **[proved]** |
| (D), (O) | `dry_stays`, `open_lives`; `rowR_dry`, `rowR_open` | **[proved]** |
| independence; identity (0) for the row | `weight_heads`, `dead_set_le` (H with ε); `blocks` (the pairs' coins are independent), `block_E` (P(both of a pair closed) = 1 − 2q + ρ1³ρ2², one: 1 − q), `rowR_dead_le`, `prod_Ek_le` (H with ε̃) | **[proved]** |

The proofs of `line_step`, `row_step_*` compute the twelve neighbours: the two in-row neighbours read modulo L, the
three beneath are the cell's coins (`cfg_under`, `cfgR_raw`), and the other seven have an invariant that `red`
preserves ((x, layer) for the line, (z, layer) for the row) different from every real cell's and coin's
(`cfg_dead`, `cfgR_dead`). n ≤ 5, so B45/S345 is the threshold (`rule_le_five`).

## 2. The Peierls bound, as an induction over time (`RowLifePeierls.lean`, `RowLifeRoot.lean`)

**Abstract setting.** L sites (`ZMod L`), a finite state set σ with `live : σ → ZMod L → Bool`, a kernel P ≥ 0 and two
hypotheses: (D) `P y x ≠ 0 → inE y i → dry x i` (`inE y i`: i − 1, i, i + 1 dry in y) and (H) for every S with no
site in `inE y`, `∑ x, P y x * ind (∀ i ∈ S, dry x i) ≤ ε ^ S.card`. The line satisfies them with ε
(`line_hyps`), the row with ε̃ (`row_hyps`); everything in this section is proved once, for both.

**How the proof is organised (the paper's argument, without trees or path space).**

1. `pal` (scanning lemma; the paper's Lemma 2 (a), (b) at one node): for one state y and a segment of n < L sites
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
4. The root. `root2_le` (the paper's root): the ring is read from the start a of a run of `inE y`; the parent is a
   maximal gap of y, the three sites after the run and the three before a are own sites (`own_after`,
   `own_before`), the rest is a segment for `pal`. With a certificate (`death2_gf`) the root sum is at most
   ε^L + L·z^{−L}·(f/z²)·max(u³, u⁶(1 + f)); at (1/(2ε), 5) that is ε^L + (5/2)ε²·L·(2ε)^L ≤ (2ε)^L(1 + L/4). The
   paper bounds the same sum by ε^L + L z^{−L} κf/(1 − κf), summing over all lengths after the first parent; here
   that length is fixed by L and a sup is taken, hence the smaller constant. (A first, cruder root, `root_le`, cut
   the ring at any site outside `inE y` and gave (5/2)·L·(2ε)^L: `line_peierls`, `lntau_ge`, superseded.)
5. `Wseq_gf` (Lemma 4): if u = εz < 1, Q = f/z², 1 − u − Qu³ > 0 and (1 + Q(1 + u + u²))/(1 − u − Qu³) ≤ 1 + f
   (the paper's Ψ(f) ≤ f, rearranged), then Σ_{1 ≤ m ≤ N} W_s(m) z^m ≤ f for every s, N: partial sums,
   P_{N+1} ≤ 1 + uP_N + Q(1 + u + u² + u³P_N) by a truncated Cauchy product (`sum_range_diag_flip`).
6. `cert_fifth`: (z, f) = (1/(2ε), 5) is a certificate for 0 < ε ≤ 1/5 (Corollary 3); `cert_mono`: a certificate
   at ε₀ is one at every ε ≤ ε₀.

## 3. The theorems, beside the paper's

| paper | Lean | difference |
|---|---|---|
| Cor. 3 / Thm 1: from the full line P(T = t) ≤ (2ε)^L (1 + L/4), every t ≥ 1 | `line_peierls2 : … (hq : 4 / 5 ≤ ρ1 ^ 2 * ρ2) (hq1 : ρ1 ^ 2 * ρ2 < 1) (t : ℕ) : ∑ y, (PL ρ1 ρ2 ^ t) (full L) y * (ind (∃ i, liveL y i = true) * ∑ x, PL ρ1 ρ2 y x * ind (∀ i, dry liveL x i)) ≤ (2 * ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ)) ^ L * (1 + L / 4)` | same, every L ≥ 1 |
| Thm 1′ (iii): 1 − λ ≥ β^L, ln τ ≤ L ln(1/β) | `lifetime_le` (every quasi-stationary law) | same |
| Thm 1′ (i): P(T ≤ n) ≤ nδ₁, E T ≥ 1/(8δ₁) | `dead_le2` (P_full(dead at n), the dead line being absorbing: `dead_stays`); `ET_full_ge` (E_full T ≥ (2ε)^{−L}/(8(1 + L/4)), summable by `surv_full_le`) | same |
| Lemma 5 (a), (b) | `full_to_all`; `reach_full` (all coins heads for ⌊L/2⌋ generations) | same |
| §4: unique quasi-stationary law, charging every state | `line_qsd_unique` (0 < ρ1, ρ2 < 1; through `KilledChain.one_class`) | same |
| Thm 1′ (ii) | `lam_pow_ge`, `lntau_of_dead` (any δ ∈ (0, 1/4] with P_full(dead at n) ≤ nδ) | same |
| **Theorem 1**, L ≥ 3 | `lntau_paper : (∃ μ lam, … IsDominantQSD μ lam) ∧ ∀ {μ lam}, … IsQSD μ lam → (L : ℝ) * Real.log (1 / (2 * ε)) - Real.log (1 + L / 4) - Real.log (4 * Real.log 2 + 2 * (L : ℝ) ^ 2 * Real.log (1 / q)) ≤ Real.log (lifetime μ) ∧ Real.log (lifetime μ) ≤ L * Real.log (1 / β)` (ε, q, β written as casts of the rationals) | **same**; ρ1, ρ2 < 1 assumed (β > 0) |
| Thm 1, "in particular": ln τ ≥ 0.916·L − 3 ln L − 2 at ε = 1/5; liminf ln τ/L ≥ ln(1/(2ε)) | `lntau_simple` (L·ln(1/(2ε)) − 3 ln L − 2 ≤ ln τ, every ε ≤ 1/5, L ≥ 3), `lntau_rate` (∀ η > 0, ∃ L₀, ln τ ≥ (ln(1/(2ε)) − η)L for L ≥ L₀) | same |
| **Theorem 1′** (certificates; rate 2.067 at ε = 1/10) | `line_peierls_cert`, `lntau_cert`; `lntau_tenth` ((z, f) = (79/10, 9): ln τ ≥ L·ln 7.9 − ln(0.79^L + 0.3506·L) − ln(4 ln 2 + 2L² ln(1/q)), every L ≥ 1) | instantiated at ε ≤ 3/20, 1/10, 1/20, 1/50, 1/100 (`lntau_3_20`, `lntau_tenth`, `lntau_1_20`, `lntau_1_50`, `lntau_1_100`: rates 1.504, 2.067, 2.885, 3.870, 4.575 against the paper's 1.504, 2.067, 2.888, 3.870, 4.585) and, beyond the paper, at ε ≤ 0.207 (`lntau_wide`, (z, f) = (2, 9/2), rate ln 2) |
| **Theorem 2**: if ε̃ ≤ 1/5, P(T = t) ≤ (2ε̃)^L (1 + L/4) | `row_peierls2 : … (hq1 : ρ1 ^ 2 * ρ2 < 1) (hε : epsT ρ1 ρ2 ≤ 1 / 5) (t : ℕ) : ∑ y, (PR ρ1 ρ2 ^ t) (fullR N) y * (…) ≤ (2 * epsT ρ1 ρ2) ^ (2 * N) * (1 + ((2 * N : ℕ) : ℝ) / 4)` | same, every L = 2N ≥ 2 |
| **Theorem 2**, every even L ≥ 4: L·ln(1/(2ε̃)) − ln(1 + L/4) − ln(4 ln 2 + 2L² ln(1/q)) ≤ ln τ(R_L) ≤ L·ln(1/β) | `lntau_row` (with `reach_fullR`: (ρ1³ρ2²)^(N·N) ≥ q^(L·L/2); `hazard_geR`; `lntau_of_deadR`); `row_qsd_unique` | **same**; 0 ≤ ρ1, ρ2 < 1, q > 0 |

**[measured]**, a consistency check of the formulas, not of the proofs: b2free's `check_peierls.py thm` (lower ≤ exact
ln τ ≤ upper on 14 (ρ, L) pairs, `b2free/data/check_thm.txt`) evaluates exactly the two bounds of `lntau_paper` and
`lntau_row`, e.g. line ρ = 0.9655, L = 12: 14.431 ≤ 92.044 ≤ 121.205. The certificate condition of `Wseq_gf`
reproduces the paper's rates: a grid search (z geometric with ratio 1.002 from 1.01, f in steps of 0.01 up to 40, the
script below) gives ln z = 0.915, 1.507, 2.072, 2.889, 3.870, 4.575 at ε = 1/5, 3/20, 1/10, 1/20, 1/50, 1/100, against
the paper's 0.916, 1.504, 2.067, 2.888, 3.870, 4.585 (the same condition up to the grids).

    import math
    ok = lambda e, z, f: (1 - e*z - f/z**2*(e*z)**3 > 0 and
                          1 + f/z**2*(1 + e*z + (e*z)**2) <= (1 + f)*(1 - e*z - f/z**2*(e*z)**3))
    for e in [0.2, 0.15, 0.1, 0.05, 0.02, 0.01]:
        z, best = 1.01, None
        while z < 1/e:
            if any(ok(e, z, k/100) for k in range(1, 4000)): best = z
            z *= 1.002
        print(e, best, math.log(best))

## 4. Not proved here, not checked

- Corollary 7 (the finite-size criterion for any process) and Proposition 6: not formalised. What is formalised is its
  comparison process, for any row law (`RowLifeOSP.lean`, `osp_peierls`: oriented site percolation on ℤ/N × ℕ with
  three parents, open sets drawn afresh each generation from a law w with P(O misses S) ≤ ε^|S|; from the full row
  P(ξ_t ≠ ∅, ξ_{t+1} = ∅) ≤ (2ε)^N(1 + N/4) for ε ≤ 1/5) **[proved]**, with Corollary 7's residue-class step
  (`I_of_classes`: (I) on each residue class mod 3 with ε gives (I) with ε^{1/3}) and its threshold (`osp_cor7`: ε ≤ 1/125
  on the classes gives (2/5)^N(1 + N/4)) **[proved]**. Missing for Corollary 7: the domination of an arbitrary process
  by ξ (a coupling on path space) and the mean (5/2)^N/(8(1 + N/4)). The
  paper's (I) is a joint space-time bound; the induction over time of §2 uses it row by row (independent rows).
- Theorem 1′ is instantiated at ε = 3/20, 1/10, 1/20, 1/50, 1/100 and 0.207 (every rate of the paper's list); at
  1/20 and 1/100 the instantiated rates are 0.003 and 0.010 below the paper's (coarser certificates); the general
  `lntau_cert` takes any certificate as a hypothesis. The referee's full range (ρ1²ρ2 > 0.79289) would need a certificate family with ε₀ → 0.2071.
- Array tori (the oracle's H = 2L) are not covered; nor is any face with more than two in-layer neighbours per cell,
  nor gump's own densities (where these faces die in O(1) generations, `b2free` §8 [measured]).
- No referee has read these files. Definitions to read first: `RowLife.red`, `lcell`, `under`, `coinPt`, `line`,
  `bias`, `PL`, `liveL`, `full`; `Row.redR`, `rc`, `raw`, `coinR`, `row`, `biasR`, `epsT`, `PR`, `liveR`, `fullR`;
  `Peierls.inE`, `maxgap`, `shapesF`, `Tf`, `Wseq`, `rootTerms`, `rootW`.
- The superseded first versions (`line_peierls`, `dead_le`, `lntau_ge`, `line_lifetime`, `root_le`) are kept: they
  are true and their proofs are reused.

## Reproduce

    cd research/blast/lean/mathlib
    lake build GumpMath.RowLifeSharp        # the line (RowLifeDef … Sharp; a few minutes, < 2 GB)
    lake build GumpMath.RowLifeKagomeQSD    # the row (RowLifeKagome … KagomeQSD)
    lake build GumpMath.RowLifeCert GumpMath.RowLifeCor GumpMath.RowLifeUnique GumpMath.RowLifeKagomeUnique
    lake build GumpMath.RowLifePeriodic GumpMath.RowLifeET GumpMath.RowLifeOSP
    lake env lean AxiomsRowLife.lean
    cd .. && python3 statements.py --check
    sh research/blast/lean/check.sh --mathlib   # from the repository root
