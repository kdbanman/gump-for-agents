# Review of the Lean RowLife modules (agent `leanrow`, 18 modules `GumpMath/RowLife*.lean` at 200fc4c)

Referee `ref-rowlife`, 2026-12-02. Objects: `research/blast/lean/notes/rowlife.md`, the 18 modules,
`mathlib/AxiomsRowLife.lean`, `statements_rowlife.json`; the paper `research/blast/b2free/PROOF.md` (Theorems 1, 1′, 2).
Every script here is written from `reference/oracle.py` and the definitions; no code of `b2free`, `ref-b2` or
`leanrow` was imported or run. The RowLife files and all 32 modules of their import closure are unchanged between
200fc4c and the reviewed tree, and nothing in it is uncommitted (`python3 closure.py` → `closure.out`). Commands from this directory unless
stated; Lean files with `cd research/blast/lean/mathlib && lake env lean /home/user/gump-for-agents/research/blast/ref-rowlife/<file>`.

## Verdict per group

| group | the Lean statement against its row and the paper | status |
|---|---|---|
| 1. The objects: `line_step`, `row_step_Y`, `row_step_X`, `rowR_next`, `coinPt_inj`, `coinR_inj`, `line_cfg_periodic`, `row_cfg_periodic` | **the same as the paper's Lemma 1 and geometry, in the one-period quotient.** Lean's real and coin lists (L ≤ 6, N ≤ 4) equal the cells found from the oracle's offsets, coin order and biases included; the 12 neighbours of every real cell through `red` equal the oracle's as multisets; Lean's `next` tables (line L ≤ 3, row N ≤ 2, every (x, ω): 4,368 + 16,512 entries) equal `oracle.step` and the closed form; the closed form equals `oracle.step` for every (x, ω) at L ≤ 4, N ≤ 2 and on 3,000 random pairs for L ≤ 12, N ≤ 6 (negative controls fail). `step` commutes with the period (proved here, `RefRowPeriodic.lean`). **Line: the dead rest of the layer is not an imposition** (no non-vessel cell has more than 2 vessel neighbours, so gump's own step never makes one alive). **Row: it is** (D2). | holds; D2 |
| 2. Peierls: `line_peierls2`, `line_peierls_cert`, `dead_le2`, `ET_full_ge`, `row_peierls2` | **the same** as Corollary 3 / Thm 1 (P(T = t) ≤ (2ε)^L(1 + L/4), E_full T ≥ (2ε)^−L/(8(1 + L/4))) and Thm 2's survival bound, for every t; **more** in L (every L ≥ 1, the paper L ≥ 3); `L / 4` is real division (elaborated statements, `RefRowStatements.out`). Only rational densities (D1). Numbers: no violation; truth/bound ≤ 7.3·10⁻⁴ (`line_peierls2`), ≤ 1.5·10⁻³ (certificate bounds), ≤ 1.2·10⁻⁶ (row) over L ≤ 12 and 15 densities, the largest at L = 1. | holds; D1 |
| 3. Lifetime: `lntau_paper`, `lntau_simple`, `lntau_rate`, `lntau_cert` and the six instances, `lntau_wide`, `lntau_row` | **the same as Theorem 1 / Theorem 2 with the paper's constants, for rational densities; less than the paper for irrational ones** (D1). τ = `lifetime μ` = Σ_t P_μ(T > t) = E_μ T, T = first generation with every ring cell dead (`killed … L` / `killed … (2N)`: F = A); for every quasi-stationary law (∀ μ lam, IsQSD μ lam → …), with existence of a dominant one. `lntau_rate`'s L₀ depends on η only (`exists_nat_gt (144/η² + 4/η + 3)`, RowLifeCor.lean). Junk values excluded: ρ < 1 gives β > 0, so λ < 1 and the tsum converges; every log argument is positive. Hypotheses satisfiable at the thresholds (kernel-checked instances, `RefRowInstances.lean`: q = 4/5 exactly with (9/10, 80/81); q = 793/1000 with (9/10, 793/810); the row at 193/200). Numbers: no violation at L ≤ 12. | holds; D1, D3 |
| 4. Uniqueness: `line_qsd_unique`, `row_qsd_unique` | **absolute** uniqueness (∀ ν lam', IsQSD ν lam' → ν = μ ∧ lam' = lam), μ > 0 on every living state, λ > 0, for 0 < ρ1, ρ2 < 1. The same as the paper's §4. | holds |
| 5. `osp_peierls`, `I_of_classes`, `osp_cor7` | **the same as their rows, less than Corollary 7** (as the rows say: the comparison chain only; no domination of an arbitrary process, no mean). The row law `w` is not required to sum to 1; (I) at S = ∅ makes it a sub-probability, so nothing is lost. | holds |
| 6. Hygiene | 879 constants of the 18 RowLife modules (718 theorems, 161 definitions): axioms ⊆ {propext, Classical.choice, Quot.sound}; no declared axiom, opaque, `implemented_by`, `extern`; no `sorry`, `native_decide`, `admit`, `set_option` other than one linter. The four `_unsafe_rec` are compiler auxiliaries of structural recursion. The same sweep over the closure (SkinDef, SkinChain, Chain*, DiceDef, DiceCert, Gump.Basic/Layers/Sealed): no nonstandard axiom. `AxiomsRowLife.lean`: 77 names, 74 × the three axioms, 1 × [propext, Quot.sound], 2 × [propext], as the notes say; the 77 names and the 77 json rows are the same set and each resolves to one constant. The only Skin modules in RowLife's import closure are `SkinDef` (last changed in 4ede87a) and `SkinChain` (332df83); both commits are ancestors of d353469, the version `ref-skin` reviewed, and the files are identical there and at HEAD; nothing uncommitted in the closure; 990df65 touched `SkinTorus1014FwUnique.lean`, which RowLife does not import. | holds |

## Defects, ranked

**D2 (interpretation of Theorem 2: the row is gump's rule on a vessel with a dead wall that gump's rule would
break).** [proved by enumeration over one period; frequencies measured] Every cube of the row contributes a third
face in the layer, the Z face (2k, −2k, 1), whose neighbours include r_{2k}, r_{2k+1} and the two private one-layer-in
coins 5k + 1, 5k + 3 (`python3 objects.py potential row N`, N = 1–4, 6: one cell per pair with 4 vessel neighbours;
listed by `python3 objects.py bearable row 3`). `Row.row` (RowLifeKagome.lean:47-50, through `Skin.cfg`) holds it dead, as the paper's
"two in-layer neighbours in the vessel" does. Gump's own step from the vessel's configuration makes it alive whenever
all four are alive: along the vessel chain at ρ = 0.965 (Theorem 2's range), 5.58 of the 6 such cells per generation
at N = 6 (5.76 at ρ = 0.98; 0.47 at gump's (0.44, 0.42)) (`python3 objects.py wall row 6 2000 0.965 0.965`). Were it
alive, it would be a fourth in-layer neighbour of both pair cells: n = 6 for a live pair cell with s = 3 and b = 3,
which then dies, so Lemma 1 and (O) fail. **The wall carries most of the lifetime** [measured, exact chains]: the
"freed row" (the 2N row cells and the N third faces all real under gump's rule, the same 5N fresh coins, everything else
dead; closed: no other cell can be born, `python3 freed.py check N`, N = 2, 3, 4; generic stepper = `oracle.step` on
1,000 random pairs, negative control fails) has ln τ = 2.72, 4.32, 5.09 at 2N = 4, 6, 8 and ρ = 0.965, against 27.06,
39.90, 52.51 for Theorem 2's walled row; 3.05, 4.53, 5.42 against 32.46, 48.22, 63.60 at ρ = 0.98; 4.28, 5.57, 6.89
against 45.41, 68.27, 90.16 at ρ = 0.995 (`python3 freed.py tau ρ ρ 4` → `freed_tau.out`; the same code with the
third faces held dead returns Theorem 2's kernel to 4·10⁻¹⁶). Whether the freed row's ln τ grows linearly in L is not
decided by 2N ≤ 8. For the line the opposite holds: every non-vessel cell, in or above the
layer, has at most 2 vessel neighbours (`potential line L`, enumerated at L = 1–5, 8, 12; for L ≥ 3 a cell's
neighbours span less than one period, so the count is the same for every L ≥ 3), so the dead complement is
invariant under `Gump.step` and the line chain is gump's step on (line ∪ fresh coins) with nothing held
(`outside line 4`: 65,536 pairs, no live cell outside the line in layers ≥ 1; `wall line 6`: 0). That property needs
the coins to be only the cells beneath the line: with full coin layers an in-layer neighbour could reach 4
(`fullcoins line 6`). **Repair:** in the notes §0 and the rows of `row_step_Y`, `row_peierls2`, `lntau_row`, after
"gump's real shared cells beneath": "with the third face of each cube in the layer held dead (gump's rule would make it
alive in most generations at these densities)". The mathematics is unaffected.

**D1 (scope: every theorem is for rational densities only).** [proved by reading the types] `Skin.weight` and
`Skin.P` take biases in ℚ (SkinDef.lean:78, 82); `bias`, `biasR` and every RowLife theorem take `ρ1 ρ2 : ℚ`
(e.g. RowLifeSharp.lean:180, RowLifeKagomeQSD.lean:492). The paper's theorems are for real densities, and its own
named example, ρ1 = ρ2 = (4/5)^{1/3} (ε = 1/5 exactly; irrational, since 100 = (5ρ)³ is not a cube), is not an
instance of `lntau_paper`; no monotonicity or continuity in ρ is proved that would reach it. The json rows of
`lntau_paper` (statements_rowlife.json:148) and `lntau_row` (:338) say "**Same statement**", and notes §0/§3 "as
stated in the paper", without the restriction. **Repair:** "for rational ρ1, ρ2" in those rows and in notes §0, §3;
or real biases in `Skin.P`.

**D3 (stale row).** statements_rowlife.json:168 and STATEMENTS.md:1946 (`lntau_tenth`): "The other rates of the paper
(1.504, 2.888, 3.870, 4.585) are not instantiated". They are: `lntau_3_20`, `lntau_1_20`, `lntau_1_50`, `lntau_1_100`
(RowLifeCert.lean; rows of their own, and notes §4 says so). **Repair:** delete the sentence.

## Remarks

- **R1. Degenerate small rings are included and are what gump does in the quotient.** `line_peierls2`, the
  certificate theorems and `row_peierls2` hold for L = 1, 2 and N = 1. In the quotient the line's two neighbours of
  p_0 are p_0 itself (L = 1) or the same cell twice (L = 2); Lean's tables at L = 1, 2 and N = 1 equal
  `oracle.step` on the periodic configuration (`lean_compare.out`). At L = 1 the upper bound is an equality:
  ln τ = ln(1/β) [proved: the one cell has s = 3 and dies iff b = 0; measured 8.9996 = 9.000 at (9/10, 80/81)].
- **R2. The array torus.** In the oracle's own torus H = 2L the closed form fails at L = 2 (site collisions) and
  L = 4 (1,553 of 3,000), and for the row at H = 2N = 4 (2,611 of 3,000); it holds at L = 3, 5…12 and N = 3…6
  (`objects.out`). The Lean objects are the quotient objects, as the notes say; ref-b2 F1 is reproduced.
- **R3. The certificate condition** of `Wseq_gf`/`lntau_cert`, (1 + Q(1 + u + u²))/(1 − u − Qu³) ≤ 1 + f, is the
  paper's Ψ(f) ≤ f times (1 − u)(1 − u − Qu³) [proved here by expansion: both are u(1 − u) + Q(1 − u⁴) ≤
  f(1 − u)(1 − u − Qu³)]. Lean's δ uses Q·max(u³, u⁶(1 + f)) in place of the paper's κf/(1 − κf) = Qu³/(1 − u − Qu³);
  at the instantiated certificates it is the smaller (0.1 against 0.25 at (5/2, 5); 0.3506 against 0.512 at (7.9, 9)).
- **R4. How loose the bounds are** [measured, L ≤ 12]. At q = 4/5, L = 12 (ρ = (9/10, 80/81)): ln τ = 69.31 against
  `lntau_paper`'s 5.40 … 108.0; true per-cell slope ≈ 5.5 against the proved 0.916 and ln(1/β) = 9.0. The Peierls
  probabilities are between 1.5·10⁻³ (L = 1) and 10⁻⁷³ of their bounds. No inequality is close to binding anywhere in the tested range, so these
  numbers test the reading of the definitions, not the sharpness of the proofs.
- **R5.** `line_cfg_periodic` states only that the configuration repeats; that the next configuration repeats too is
  `line_step_periodic` / `row_step_periodic` here (from `Gump.step_act` with the identity of O_h; standard axioms).

## Checks (each reproducible; outputs beside the scripts)

1. **Objects from the oracle** (`objects.py`, `run_objects.sh` → `objects.out`; `run_vessel.sh` → `vessel.out`).
   The line and the row as cell sets with their coins under the period, embedded in the oracle's array torus with H a
   multiple of the period and ≥ 12 (a transversally bounded periodic configuration; H = 12 and H = 24 give identical
   results, `twoH`), stepped by `oracle.step` itself. Exhaustive: line L = 1…4 (16, 256, 4,096, 65,536 pairs), row
   N = 1, 2 (128, 16,384): 0 mismatches with the closed form. Random 3,000: line L = 5…12, row N = 3…6: 0. Negative
   control (cell 0 reads a coin of cell 1): 234–331 of 2,000 mismatch (0 at L = 1, where cell 1 is cell 0).
2. **Lean's own evaluation** (`RefRowEval.lean` → `RefRowEval.out`; `python3 objects.py lean RefRowEval.out` →
   `lean_compare.out`): lists, neighbours through `red`, biases, and the full `next` tables, all equal: `LEAN
   COMPARISON PASS`.
3. **Statements as elaborated** (`RefRowStatements.lean` → `.out`), **step periodicity** (`RefRowPeriodic.lean`),
   **non-vacuity** (`RefRowInstances.lean`): compile; standard axioms.
4. **Numbers** (`lifenum.py run 12` → `lifenum_run12.out`, condensed by `summary.py` → `summary.out`): exact
   chains from the closed form (dense kernels, 2^L states), quasi-stationary λ by power iteration with 1 − λ =
   Σ μ(x)P(x, ∅) from positive terms; checked against 50-digit decimal arithmetic at L = 3, 4 (`lifenum.py mp 3 0`,
   `mp 4 11`: ln τ to 1·10⁻¹² absolute, inc_max to 7·10⁻¹⁰ relative) and against b2free's published values (line ρ = 0.9655,
   L = 12: 14.431 ≤ 92.044 ≤ 121.205; row ρ = 0.965: 6.162 ≤ 77.808 ≤ 120.687; line ρ = 0.965: 91.516). Densities:
   q = 4/5 exactly (four splits from ρ1 = 0.8945 to 0.999), q = 0.793 exactly (two), q = 17/20, 9/10, 19/20, 49/50,
   99/100 exactly, and equal ρ = 0.9284, 0.965, 0.9655, 0.98; L = 1…12, row 2N = 2…12. Every applicable bound of
   `line_peierls2`, `line_peierls_cert` (six certificates), `ET_full_ge`, `lntau_paper` (both sides), `lntau_simple`,
   `lntau_cert` instances, `lntau_wide`, `row_peierls2`, `lntau_row` (both sides): **NO VIOLATION**. The checker
   catches false bounds (`lifenum.py neg`).
5. **Hygiene** (`RowAxiomSweep.lean` → `.out`, `rowlife_names.txt`; `names_check.py` → `names_check.out`;
   `AxiomsRowLife.out`; `closure.py`).

## Not checked

- The internal Lean definitions of the Peierls induction (`Wseq`, `Tf`, `shapesF`, `rootTerms`, `rootW`) were not
  re-derived: no headline statement mentions them, and the kernel checked their use.
- `check.sh --mathlib` and `lake build` were not run (an integrator runs them).
- Numbers only for L ≤ 12 and the listed densities; the vessel-wall frequency at N = 6 from one seed (2,000 steps).
- Corollary 7 and Proposition 6 (not formalised); the notes' grid search of rates (§3) was not rerun.
- Whether the freed row lives exponentially long (2N ≤ 8 only: 2^{3N} states).
