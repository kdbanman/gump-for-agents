# A map of the Lean archive announced as a formalisation of RH and of GRH for Dirichlet L-functions

Agent `rh`, 2026-12-02. For a reader who knows Lean and graduate analytic number theory and has an hour.

**What this is.** A reading map of `lean.tar.gz` (the fourteen parts linked from the four-page note): 175,187 Lean
files, 17,549,402 lines, 980 MB, Lean `v4.33.1`, Mathlib at `0df444a3…` (the manifest names the
`leanprover-community` repositories). **What it is not.** The archive was not built here, nothing in it was run, and
nothing below says whether the proof is correct. Reading cannot settle that; only a clean build against the pinned
Mathlib and `#print axioms` on the five theorems of `Main.lean` can. Everything below is about how the thing is put
together.

**Labels.** [read] = I opened the file and the text is quoted or paraphrased from it. [measured] = a count by regular
expression over the source text, with its command (section 7); not by Lean's parser, so trust two digits.
[conjectured] = my interpretation. Paths are relative to `lean/src/`. `D/` abbreviates `Development/`,
`D/AA/` = `Development/AutomorphicArithmetic/`, `D/AVT/` = `Development/AbelianVarietyTheory/`,
`F/` = `Formalism/`.

## 0. The five-minute version

1. `Main.lean` is 13 lines and `Statements.lean` 17; both read in a minute. The four non-Mathlib statements are
   ordinary and say what their names say [read].
2. From `Main` down, seven hops of one-line proofs reduce everything to: **zero-freeness of every primitive
   Dirichlet L-function in Re s > 1/2**, obtained from **a windowed Landau oscillation lemma** applied to **an upper
   bound `Gm(x) ≤ x^(1/2 + O(ε))`** for a positively weighted sum of smoothed Chebyshev functions
   `Σ_{n≤y} Λ(n)χ(n)(y/n − 1)` over a finite set of characters. That upper bound is the theorem. It is deduced from
   the existence, for every small ε, of a "family" of arithmetic data (definite Hermitian lattices over CM fields,
   chains of theta lifts, levels) satisfying about sixty listed properties (`HypsAlt`), plus two named inputs: Green's
   parametrisation of cuspidal characters of GL_d(F_g), and a bound on lengths of Tate–Shafarevich groups of
   Tate-twisted cyclotomic characters over subfields of cyclotomic fields (`VWin`, the note's "weakening of
   Vandiver") [read].
3. The archive does not cite the literature: it contains theorems named after it. A structure of "open literature
   statements" was whittled down to three fields, and the last ones (local Langlands for GL_n; Galois representations
   for polarised regular algebraic cuspidal representations over CM fields, with local-global compatibility) are
   discharged by in-archive theorems. So most of the 17.5 million lines is theory of other people's theorems
   (abelian schemes and their moduli, p-adic Hodge theory, automorphic representations, theta correspondence,
   Galois cohomology, resolution of singularities), not the new argument [read for the top; conjectured for "most"].
4. The text has been machine-processed after it was written: no comment or docstring survives anywhere, 46,070
   files are one-line wrappers of identical shape, file names are cut at 48 characters, directory names do not match
   namespaces and often not the contents [measured].
5. `UpperTheory.Top.plugAll`, the reduction named in my brief, is imported by `Main` but **is not the theorem the
   final proof term goes through**: the term uses its renamed twin `UpperTheory.Top.every_character_of_green_v_win`
   (`HypsAlt`, `DefiniteSideCondition` in place of `Hyps`, `DRS`). "Every file is reachable from `Main`" is a
   statement about imports, not about use (section 6). A name-level use graph shows at least 1,505 files that no
   chain of mentions from `Main` reaches; the true number cannot be had without elaborating.

## 1. The top of the proof

Each level: statement verbatim, file:line, one sentence. All [read].

**Level 0, `Main.lean`.**
```lean
theorem riemannHypothesis : RiemannHypothesis := rhOfAll
theorem riemannZeta_eq_zero_re : RiemannZetaZerosOnLine := rhOfAll
theorem LFunction_ne_zero_of_half_lt_re : DirichletLNonvanishingRightOfHalf := allChi
theorem LFunction_eq_zero_re : DirichletLZerosOnLine := claimAll.2.1
theorem LFunction_eq_zero_re_of_isPrimitive : PrimitiveDirichletLZerosOnLine := critAll
```
`RiemannHypothesis` is Mathlib's; the other four are `def … : Prop` in `Statements.lean` (which imports only
Mathlib), e.g. `DirichletLNonvanishingRightOfHalf := ∀ N [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
1/2 < s.re → (χ ≠ 1 ∨ s ≠ 1) → DirichletCharacter.LFunction χ s ≠ 0`. `DirichletLZerosOnLine` is stated for all χ,
primitive or not, in the open strip 0 < Re s < 1, which is right: the extra zeros of an imprimitive L-function sit on
Re s = 0.

**Level 1, `Supplements/Kernels/MainTheorems.lean`** (16 lines).
```lean
theorem allChi : UpperTheory.EveryCharacter := UpperTheory.FinalTheorems.everyCharacter
theorem rhOfAll : RiemannHypothesis := Formalism.VW.rh_of_every allChi
theorem critAll … : s.re = 1 / 2 := Formalism.VW.critLine allChi N χ hχ s h0 h1 hz
theorem claimAll : Claim.HalfPlane ∧ Claim.Strip ∧ Claim.Zeta := ⟨allChi, Claim.strip allChi, Claim.zeta allChi⟩
```
`UpperTheory.EveryCharacter` (`D/AA/CharacterBoxes/EveryCharacter.lean:13`) is word for word
`DirichletLNonvanishingRightOfHalf`. Everything hangs on `allChi`.

**Level 2: from the half-plane to RH, and from "a row" to the half-plane.**
- `F/GammaFactorNonvanishing/CritLine.lean:29`
  `theorem Formalism.VW.rh_of_every (h : UpperTheory.EveryCharacter) : RiemannHypothesis`: take N = 1, then
  `rh_of_right` (`…/RhOfRight.lean:5`, `(hz : ∀ s, 1/2 < s.re → s ≠ 1 → riemannZeta s ≠ 0) : RiemannHypothesis`),
  which is the functional equation and the Gamma factor. Classical, 60 lines.
- `D/AA/CharacterBoxes/MainConclusion.lean:7,10`
  ```lean
  theorem UpperTheory.FinalTheorems.everyCharacter_of_row
      (h : UpperTheory.GalStar.Row0b fun h rc => UpperTheory.Zero.LLC.IsRecT h rc) : UpperTheory.EveryCharacter :=
    UpperTheory.LiteratureTheorems.every_character_of_literature_of_vWin ⟨h, UpperTheory.Zero.LLC.recTExists, h⟩
      (UpperTheory.One.vwin_of_row h)
  theorem UpperTheory.FinalTheorems.everyCharacter : UpperTheory.EveryCharacter :=
    UpperTheory.FinalTheorems.everyCharacter_of_row UpperTheory.Gal.Int.galoisLocalGlobalStrong_recParameter
  ```
  GRH for Dirichlet characters follows from one hypothesis `Row0b` ("the row"), used three times: twice inside the
  anonymous constructor `⟨h, recTExists, h⟩` and once to produce `VWin`.
- `Row0b` (`D/AA/Foundations/GaloisRepresentations/TypeConditions/WeightsConjBis.lean:69`):
  ```lean
  def Row0b : Prop :=
    ∀ (E Ω : Type) [Field E] [NumberField E] [IsCMField E] [Field Ω] [Algebra E Ω] [IsAlgClosure E Ω]
      (l : ℕ) [Fact l.Prime] (ι : Qbar l ≃+* ℂ) (a : ℕ), 1 ≤ a →
      ∀ (π : CuspSub E a) (χ : HChar (maximalRealSubfield E)), (CG.mk π).IsRegAlg →
        GlobalTheory.ContraPair.PolarizedPair π χ →
        ∃ (r : G E Ω →* GL (Fin a) (Qbar l)) (wt : ℤ) (HT : (E →+* Qbar l) → Multiset ℤ), PropsB Rc π ι r wt HT
  ```
  This is the existence of l-adic Galois representations attached to polarised regular algebraic cuspidal
  automorphic representations of GL_a over a CM field, with (`PropsB`, same file :54) continuity, semisimplicity,
  local-global compatibility away from l against a local Langlands correspondence `rc`, Hodge–Tate weights, and a
  crystalline/potentially semistable clause above l. In the literature this is Harris–Taylor, Shin,
  Chenevier–Harris, Caraiani and others. Here it is **proved in the archive**:
  `…/IntegralStructures/RowSrc.lean:6` `galoisLocalGlobalStrong_recParameter := galoisRepresentations_of_thetaLift
  UpperTheory.TP.K.tLiftK`, i.e. from `GeoOne` ("weight-one geometric realization",
  `…/GeometricFlagBases/WeightOneGeometricRealization.lean:11`) and `TLiftK` (existence of theta lifts between
  unitary groups for d ≥ d₀, `…/ThetaParseval/HalfIndexLattices/TLiftK.lean:12`). I did not read below this.
- `UpperTheory.Zero.LLC.recTExists` (`D/AA/Foundations/LocalLanglands/LocalCentralUnits/RecTExists.lean:20`): a
  local Langlands correspondence for GL_n over the completions of a number field exists (`IsRecT`,
  `…/LocalLanglands/IsRecTOfIsRec.lean:76`), also proved in the archive.

**Level 3: the ledger of literature.** `D/AA/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/
EveryCharacterOfLiteratureOfVWin.lean` (815 lines, 208 imports). The line numbers in the comments are mine; the archive has no comments.
```lean
structure UpperTheory.LiteratureTheorems.OpenLiteratureStatements : Prop where        -- line 215
  caraianiLocalGlobalDual : _root_.UpperTheory.One.M.Row
  localLanglandsExists : _root_.UpperTheory.Zero.LLC.RecTExists
  galoisRepOfPolarizedPairLit : _root_.UpperTheory.One.M.Row
theorem UpperTheory.LiteratureTheorems.every_character_of_literature_of_vWin                 -- line 810
    (O : …OpenLiteratureStatements) (hV : UpperTheory.Top.VWin) : UpperTheory.EveryCharacter := …
```
Between the two sit 193 theorems, 176 of them named `…_of_literature (O : OpenLiteratureStatements) :
GlobalTheory.Published.X`, one per named theorem: Deligne–Ribet, Bhatt–Scholze integral comparison, Casselman–Wallach, Kawamata–Viehweg, Nadel
vanishing, Flath, Jacquet–Shalika, Bernstein–Zelevinsky, Howe duality, Siegel–Weil, Poitou–Tate, Greenberg–Wiles,
Linnik, Grothendieck–Messing, arithmetic Hilbert–Samuel, resolution and principalisation in characteristic zero, and
so on. Almost all ignore `O` and point at an in-archive proof (`:219 logDerivOne (O) :=
GlobalTheory.LogDerOneProof.logDerOne_holds`). This file is the fossil of how the proof was closed: a conditional
theorem over a record of assumed statements, emptied one field at a time until three were left, then those too. The
`Published.X` are real statements, not `True` (I read `DeligneRibet`, `KawamataViehweg`, `GreenRegularCharacters`,
`BhattScholzeIntegral`, `Linnik`; each quantifies over the expected objects), but whether each says what the
literature says is not something I checked.

**Level 4: three inputs.** `…/ThirdPlaceSeries/SiegelEisensteinSecondTermHypotheses.lean:69`
```lean
theorem every_character_of_theta_integrals_local_matching (P : …UnitaryGroupThirdPlaceHypotheses)
    (F : …ThetaLocalInputs) (hA : …ThetaIntegralsAgree) (hM : …LocalMatching) (hX : …CovolumeBoundOfX)
    (hL : …RecTExists) (hV : VWin) : UpperTheory.EveryCharacter :=
  UpperTheory.Top.every_character_of_green_v_win (GlobalTheory.GreenBridge.green_of_regular P.greenRegularCharacters) hV
    (nonempty_hyps_definite_side_of_closed_bound P F hA hM hX hL fun cDep => boundAtTwoThree_linked_of_recT P.nLink …)
```
and `…/ThirdPlaceSeries/TopPlug.lean:12,16`
```lean
theorem UpperTheory.Top.zero_free_all_of_green_v_win (hG : GlobalTheory.GLq.Green) (hV : UpperTheory.Top.VWin)
    (h : Nonempty (GlobalTheory.Fc.HypsAlt (fun 𝒞 => Closed 𝒞 fun Fm _ => LinkN Fm) GlobalTheory.Fc.DefiniteSideCondition)) :
    Formalism.HC.ZeroFreeAll := …
theorem UpperTheory.Top.every_character_of_green_v_win … : UpperTheory.EveryCharacter :=
  UpperTheory.Top.imprimitive (UpperTheory.Top.zero_free_all_of_green_v_win hG hV h)
```
These are the twins of `plugWin` and `plugAll` (`D/AA/CharacterBoxes/EveryCharacter.lean:8,16`), which have the same
statements with `Hyps` and `DRS`. What the pieces are:

| object | where defined | what it says | where proved |
|---|---|---|---|
| `GlobalTheory.GLq.Green` | `D/AVT/Definitions/NonGaloisDescent/LabelDatum.lean:108` | For every prime g and d > 0 there is a map τ from polynomials over F_g to class functions on GL_d(F_g) such that monic irreducible P of degree d give cuspidal characters with τ P 1 = ∏_{i=1}^{d−1}(g^i − 1), τ is injective on them, and every cuspidal character is some τ P. J. A. Green, 1955. | `green_of_regular` (`D/AVT/Proofs/InertiaEigenvalues/SumRangeEqRoots.lean:225`) from `Published.GreenRegularCharacters`, itself `PositivityTheory.Stage1.PM.greenRegularCharacters` |
| `UpperTheory.Top.VWin` | `D/AA/CharacterBoxes/ExistsPageN.lean:12–49` | `∀ ψ : PChar, VWinAt ψ 401`. For a primitive character ψ, every small ε, and every pair of primes q ≡ 3 (8), d ≡ 7 (16) in a window (`WinPair`), there is a scale Y such that for all x in [Y, Y²] and every number field E cut out of a cyclotomic field Q(ζ_N) by the conditions "a ≡ ±1 mod 2^(e+2), ψ(a) = 1, (a/q) = (a/d) = 1" (`IsChiField`), one has `VVle E ⌊x^401⌋ √exp(x^ε)`: the groups `Sha` of the l-adic cyclotomic character twisted e times are finite for 0 < e < t, and Σ_l log l · Σ_{1≤e<t} length_{Z_l} Sha(l, e) ≤ B. (`shaLen`: `F/GaloisCohomology/Statement.lean:78`.) | `UpperTheory.One.vwin_of_row` (`…/DenseThresholdCases/VwinOfRow.lean:4`) from the row; the route is `v_window_of_automorphy_csd_ss_mono_odd` (`…/WindowBoundOfLiteratureLevel.lean:30`) in namespace `UpperTheory.V` (26,288 declarations under `D/AA/AutomorphicVarieties/ModularityArgument/`: automorphy lifting, patching modules, a trace formula) |
| `Hyps` / `HypsAlt` | `D/AVT/Definitions/GlobalTwisting/APerTw.lean:23` / `…/ThirdPlaceSeries/Hyps.lean:22` | A `Type 1` record: a class 𝒜 of families (`FamClass`), a selection σ, constants, and about sixty fields saying that along the families of 𝒜 the following hold eventually: a class-number formula (`hn4`), genus mass and volume identities (`hU`, `hG`, `hInstR`), admissibility of twisted points and periods (`aPt0 … aAtG`), divisibility rows (`hDivG`, `hDcPtG`), counting of points (`h30`), surjectivity of certain lattice maps (`zL`), and existence of the families given Minkowski's theorem that the order of every finite subgroup of GL_n(ℚ) divides M(n) (`hEx : MinkDiv → ExS 𝒜 cT`; `MinkMult`, `F/SharpRestriction/GlobalSchurBounds/MainIn.lean:51`). | `nonempty_hyps_definite_side_of_closed_bound` (`…/SiegelEisensteinSecondTermHypotheses.lean:44`) from the literature record, theta-integral matching, a covolume bound and local Langlands |
| `Closed 𝒞 P` | `F/SharpRestriction/ParamsHeightRankConstant.lean:159` | A quantifier pattern: `∃ ε₁ > 0, ∀ eps ≤ ε₁, ∃ K, ∀ Fm ∈ 𝒞 large w.r.t. K, P Fm`. "P holds for all sufficiently large families of the class." | |
| `LinkN Fm` | `F/SharpRestriction/GlobalTheoremInputs.lean:45` | For each lift j of each datum of the family, a ramification-weighted sum `etaSum` is at most `dZ0 j · (C·(f·m·b·L² + log²x·Nc) + Σ_l vvTerm l)`, where `vvTerm l` = (sum of Sha lengths at l) · log l. The link between loss of divisibility and the Sha lengths that `VWin` bounds. | the argument `N` of `HypsAlt`; supplied through `boundAtTwoThree_linked_of_recT` (`…/At23OfAll.lean:24`) |
| `DRS` / `DefiniteSideCondition` | `D/AVT/Definitions/GlobalTwisting/DRS.lean:21` / `…/ThirdPlaceSeries/DefiniteSideCondition.lean:25` | A 15-line predicate on one datum: given covolume and isometry conditions, numerical facts and a three-sided division-compatibility datum, the rows `RowsU` hold for every word u. The "definite side" (totally definite unitary group) half of the comparison. | field `rRows` of the record |

**Level 5: the analytic end**, where the reduction stops and one can name the mathematics.
- `D/AA/CharacterBoxes/Imprimitive.lean:5`: zero-freeness for primitive characters gives it for all (Euler factors).
- `D/AA/CharacterBoxes/ZeroFreeAllOfTopG.lean:26`
  `theorem zeroFreeAll_of_topG {la : ℝ} (hla : 1 < la) (h : TopG) (hS : ∀ ψ : PChar, HostExW la (GChi ψ).req) :
  ZeroFreeAll`, by `zeroFreeOn_of_tiedWin_cyc` (`F/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/
  TopWin.lean:90`) with two ingredients:
- **Landau.** `UpperTheory.Comparison₂.formB : ∀ Λ : Level, Λ.FormB` (`D/AA/PrimitiveCosets/Imports.lean:8`), which
  is `Deduction.zeroFree_of_rpow_window` (`D/AA/DedekindLFunctions/LandauTheorems/ZeroFreeOfRpowWindow.lean:11`):
  ```lean
  theorem zeroFree_of_rpow_window (F : CharFamily) {θ δ C : ℝ} (hθ : 0 < θ) (hθ1 : θ < 1) (hδ : 0 < δ)
      (h : ∀ Y₀ : ℝ, ∃ Y : ℝ, Y₀ ≤ Y ∧ ∀ y ∈ Set.Icc Y (Y ^ (1 + δ)), Gm F y ≤ C * y ^ θ) : ZeroFree F θ
  ```
  with (`…/DedekindLFunctions/CharFamily.lean:24–41`) `F` a finite family of Dirichlet characters, each nontrivial
  or of level 1, with weights `a i > 0`; `Gm F y = Σ_i a_i · Re Gchi(χ_i)(y)`; `ZeroFree F θ = ∀ i s, θ < s.re →
  LFunction (χ_i) s ≠ 0`. Here (`F/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/Analytic.lean:14–24`)
  `G y = Σ_{n≤y} Λ(n)·max(y/n − 1, 0) − y(log y − 1 − γ)` for the trivial character and
  `gChi χ y = Σ_{n≤y} Λ(n)χ(n)·max(y/n − 1, 0) + y·L′/L(1, χ)` otherwise. In words: **an upper bound y^θ for the
  weighted real part, on windows [Y, Y^(1+δ)] arbitrarily far out, forces every L(s, χ_i) to be zero-free in
  Re s > θ.** A Landau-type oscillation theorem with the hypothesis only on windows; 32 files in that directory.
  Its proof (`lemmaL.lean`, 26 lines) reads: `poleData F` gives a function Φ attached to the Mellin transform of
  `Gm` whose poles are the zeros (`PoleData (gm F) Φ (zeroSet F)`); `landau_window` (`landauWindow.lean:83`, with
  `landau_dichotomy`, `landau_kernel_max`, `landau_growth_contra`) excludes zeros with θ < Re s < 1 from the window
  hypothesis; Re s ≥ 1 is the classical non-vanishing. This is the lemma to read first on paper.
- **The inequality.** `level_gm_le_on_family_scales` (`D/AA/PrimitiveCosets/LevelGmLeOnFamilyScales.lean:28`) and
  `core_gm` (`…/CoreGm.lean:12`): if a family of data is "tied" at scale x (`ChainTied`,
  `F/SharpRestriction/GlobalSchurBounds/TieGlobal.lean:97`: an existential over a base datum, a chain `Dd` of lifts
  with size data `LChain.SizeData₂`, error windows, `CostWindows`, an identity `Ident` between an arithmetic
  functional `ell` on additive characters and the chain), then
  `Λ.Gm x ≤ x ^ (1/2 + (eD + eL + 7)·eps)`. Under `core_gm` is `Deduction.ch_core`
  (`D/AA/DedekindLFunctions/LandauTheorems/ChCore.lean:343`, a 100-line proof): for a finite abelian group `H` with
  arithmetic data, a chain of `m` steps with `m ≤ x^(1/2 + ε/2)` and `x·m ≤ k`, size, thin-scale and cost
  conditions, and the hypothesis that for every `u` in a subgroup `A0`
  `gapA D N ell TT a w u ≤ x^(C·ε) · errorBracketSizeWindows x ε …`, the conclusion is
  `GmA D ell Kp c x ≤ x^(1/2 + (C+3)·ε) + SigA D ell A0 Kp x`. So the inequality comes from a bound on a "gap"
  for each element of a subgroup, with a chain whose length is pinned to √x from both sides (`RestSize` gives
  `x^(1/2 − ε) ≤ m`). Everything arithmetic in the archive serves to produce data satisfying `gapA ≤ …`. `Level` is a finite set of primitive characters closed under inverse
  with weight 1 on at most one real odd character and 1/(3o+1) on the others
  (`…/TotientGaloisClasses/ExplicitFormulaErrorOfHostConditions.lean:8–38`).
- `TopG` (`ZeroFreeAllOfTopG.lean:12`) says such tied families exist for every requirement `G`; it is what
  `HypsAlt` + `Green` deliver through `shape_closed_link_n_of_green` (`…/ThirdPlaceSeries/TopShape.lean:33`), a
  60-argument theorem whose body is the assembly of the argument.

**So the first nameable mathematics, going down:** (i) the functional equation (level 2); (ii) the windowed Landau
lemma and the smoothed sum Σ Λ(n)(y/n − 1)₊ (level 5; the note's step 5 has exactly this sum with its main term
X log X − (1+γ)X); (iii) Green's cuspidal characters; (iv) Sha of Tate twists over layers of the 2-adic cyclotomic
tower; (v) Minkowski's bound for finite subgroups of GL_n(ℚ); and, as proved inputs, (vi) Galois representations for
polarised regular algebraic cuspidal representations over CM fields and local Langlands for GL_n. Between (ii) and
(iii)–(vi) lies `ChainTied`/`HypsAlt`, which I can describe but not name.

## 2. The shape of the whole

**Directories** [measured: `shape.py`; purposes judged from subdirectory names and sampled statements, so
conjectured].

| directory | files | lines | root namespaces of its declarations | what it is for |
|---|---:|---:|---|---|
| `Development` | 141,928 | 12,374,591 | `GlobalTheory` 535k, `UpperTheory` 56k, `PositivityTheory` 47k, `LateralTheory` 10k, `FunctorialResolution` 8k | Everything that discharges a hypothesis. `AbelianVarietyTheory` (99,187 files; 95,418 under `Proofs/`, of which `DivisorProofs` 42,424): one statement per file. `AutomorphicArithmetic` (18,431): the top assembly (`CharacterBoxes`, `PrimitiveCosets`, `DedekindLFunctions`), Galois representations (`Foundations/GaloisRepresentations` 2,965), theta lifts (`ThetaCorrespondence/ThetaPairLifts` 2,998), automorphy lifting (`AutomorphicVarieties/ModularityArgument` 2,515, `PatchingModules` 441). `AutomorphicSpectrum` (15,147): adelic analysis, cusp forms. `WeilBound` (7,051): Siegel–Weil, unitary dual, p-adic Hodge comparison. `EtaleCohomology` (1,398). `ResolutionOfSingularities` (499; embedded resolution). `DiscreteGroups` (215). |
| `Formalism` | 18,254 | 3,219,002 | `Formalism` 206k, `PI` 28k | 107 packages, 82 of them with `Statement*.lean` at their root: the argument cut into self-contained problems stated over Mathlib alone (below). The largest: `LocalToGlobal` 5,501, `PeriodIntegrals` 4,350 (unitary mass formula 3,615), `SharpRestriction` 3,093, `HermitianCurvature` 1,922. |
| `GroundTheory` | 8,507 | 1,127,645 | `GroundTheory` 75k | General theory: `HeightsAndTheta` 6,410 (lattice heights, covolumes, Chowla–Selberg), `AutomorphicForms` 542 (GL₂, Whittaker, multiplicity one), `ProfiniteCohomology` 450, `GlobalFields` 384 (Tate's thesis, complex multiplication), `PAdicHodge` 226, `ArithmeticGeometry` 218, `LocalFields` 159, `TateCohomology`, `Brauer`. |
| `ReciprocityTheory` | 3,845 | 566,861 | `ReciprocityTheory` 36k | General theory: `ReductiveGroups` 2,799 (abelian and semiabelian schemes, toroidal compactification, discrete series), `L2DbarEstimates` 227, `AnalyticForms` 192, `ClassFieldTheory` 91, `Chebotarev` 47, `GeometryOfNumbers` 39. |
| `CompanionTheory` | 2,027 | 196,245 | `GlobalTheory.CompanionTheory`, `CompanionTheory` | Analysis that accompanies `Development`: `SpectralGeometry/LocalGlobalProofs` 1,250 (adelic analysis), `AutomorphicTheory` 457, `RealGroups` 155, `HarishChandraModules` 130. |
| `PositivityTheory` | 449 | 55,579 | `UpperTheory`, `Ad3` | `AutomorphicForms/PublishedInputs`: late assembly files for the published inputs (median import depth 97, maximum 111). |
| `Lemmata` | 167 | 9,399 | `Bl` | 145 of them leaves: isolated lemmas, most named `Bl.<Topic>.goal1`. |
| `Supplements`, `BuildAid`, root | 3 + 5 + 2 | 80 | | The three kernel files under `Main`; five files that add namespaces to a deny list of Lean's library-suggestion engine; `Main`, `Statements`. |

Directory names are not a guide to content. Namespaces `GlobalTheory` and `UpperTheory` live in `Development`;
namespace `Formalism.FourierDecayAlt` lives in `Formalism/HermitianCurvature/`; Linnik's theorem is at
`D/AA/ThetaCorrespondence/Linnik.lean:142` and its Turán power-sum input under
`F/GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/`; the central record `Hyps` is in
`D/AVT/Definitions/GlobalTwisting/APerTw.lean`. The namespaces look original and the directories assigned afterwards
[conjectured].

**Import depth** [measured: `shape.py`; depth of a module = longest chain of in-archive imports below it].
`Main` is at depth 202 (a chain of 203 modules). Modules per band of 25 levels:

| depth | 0–24 | 25–49 | 50–74 | 75–99 | 100–124 | 125–149 | 150–174 | 175–199 | 200–202 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| modules | 61,596 | 42,070 | 30,679 | 26,053 | 12,209 | 2,225 | 273 | 79 | 3 |

The widest layers are at the bottom (35% of all modules below depth 25; 5,927 leaves) and the graph narrows to a
needle: 355 modules above depth 150. Maximum depth by directory: `GroundTheory` 68, `ReciprocityTheory` 76,
`Formalism` 93, `PositivityTheory` 111, `CompanionTheory` 114, `Development` 198. The longest chain does not run
through the analytic argument: from `Main` it goes through Galois representations (depth 193), then 90 levels of
`D/AVT/Proofs/DivisorProofs` whose file names read as the moduli of polarised abelian schemes (Siegel families,
dual abelian scheme, theorem of the cube over an arbitrary base), then semistable reduction, Mumford's line-bundle
cohomology, Serre vanishing, and bottoms out in `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/
SemiabelianSchemes`. Fan-in is thin: median in-degree 1, 99th percentile 54, maximum 3,088; a file imports a median
of 3 archive modules (90th percentile 9, maximum 370), and 136,003 files import all of `Mathlib`.

**General theory against the argument proper** [conjectured from names; the split cannot be read off paths].
Directories that are wholly theory Mathlib lacks (`GroundTheory`, `ReciprocityTheory`, `CompanionTheory`,
`PositivityTheory`, and `Development/{AutomorphicSpectrum, WeilBound, EtaleCohomology, ResolutionOfSingularities,
DiscreteGroups}`) hold 4.3 million lines, 24%. `Formalism` (3.2 million, 18%) is the argument's own packages, though
several are classical too (Siegel–Walfisz, Harder–Narasimhan, Minkowski's second theorem, a unitary mass formula).
The remaining 10.0 million lines (`D/AVT`, `D/AA`) mix both; by the subdirectory names (abelian schemes, moduli,
degenerations, coherent cohomology, Satake parameters, patching) and by the roughly 190 named literature statements of section 1, the larger
part is again the literature. My estimate is that well over half of the archive formalises existing mathematics that
the argument uses, and that the new argument is of the order of `Formalism` plus the assembly directories.

## 3. The note's twenty steps against the code

Found by name search over 1,061,531 declaration names and 175,187 module names (`where.py`), then by opening the
statement files. "Names only" means I did not read the statement. Dates are the note's.

| # | step (note) | where it seems to live | statement that looks like its conclusion |
|---|---|---|---|
| 1 | Stepanov determinant | **not found**: no name contains "stepanov". Determinant-flavoured candidates: `F/SmithDeterminants/`, `DetChain` (`F/ThetaLiftIndependence/Statement.lean:266`) | none identified |
| 2 | D^p ≡ 0 on a CM curve, p inert; divisibility of D^a θ(0)/Ω^a | `F/GaussJetBounds/Statement{A,B,E}.lean` (namespace `DworkPowerSeriesWeights`), `F/ArtinHasse/`, `F/FormalGroupLog/`, `F/TorsionNormIteration/` (Lubin–Tate), `F/FrobeniusBaseCase/`; CM curves in `GroundTheory/GlobalFields/ComplexMultiplication/` | [read] `FrobCong` (B:21): Σ_a u_a^(l^(j+β)) w_a^(l^β) ≡ (Σ_a u_a^(l^j) w_a)^(l^β) mod l in any commutative ring. `ThmAJet` (E:16): an l-adic bound for jets of integral power series over an ultrametric field with a primitive (l^d − 1)-th root of unity, d even (the unramified, "inert" situation). `D^p ≡ 0` and the exponent a/p + a/p² + … **not located** as such |
| 3 | qN = M^k + R, the path quadric x₁x₂+…+x_{k−1}x_k, sixfold cover of GL₅ | `F/LocalToGlobal/GlobalTheory/GL5/` (15 modules), `GL5LogLValueBoundByZeta` (`F/SharpRestriction/CuspSpanNormBounds/AuxiliaryNormPrimes.lean:46`); quadric point counts by Gauss sums in `CompanionTheory/SpectralGeometry/…/FiniteFieldQuadraticFormPointCount.lean` | **not found** as such: nothing named sixfold or metaplectic cover of GL₅ |
| 4 | W(1_S) ≥ 0 via a determinant | **not found** under any Weil-positivity name | |
| 5 | switch to Σ_{n≤X} Λ(n)(X/n − 1)₊ − X log X + (1+γ)X | `F/StatementOC.lean:11–13` (`Sz`, `Gz`), `F/Statement.lean:21` (`G`); at the top `Formalism.HC.An.G` | the function itself, verbatim; it is the object of the final inequality |
| 6 | W(1_(0,1] + X^η 1_(0,1/X]) ≥ 0 gives > 1 − η | `F/Statement.lean:32` `LandauStep`, `F/StatementOC.lean:39` `OCAvg`, `F/StatementU.lean:14` `ZetaLandau`; proved form `Deduction.zeroFree_of_rpow_window` (section 1) | "a one-sided bound x^θ gives zero-freeness right of θ". The root files bound G from below, the final theorem bounds `Gm` from above; I did not reconcile the conventions |
| 7 | determinants containing GGP periods, interlacing weights | `F/PeriodIntegrals/BesselPeriodGGP.lean` (`InterlacingCondition` :27), `F/FormalDegreeBessel/StatementDS.lean` (`GapAtLeast` :16, `FdegWeyl` :59), `D/AVT/Proofs/TwistedOperators/ExistsGanGrossPrasad{Row,Column}WeightsStatement.lean:7`; 860 names contain "interlac" | names only |
| 8 | iterated theta lifts U(X₀) → … → U(X_m) between definite unitary groups, m like √X | `F/ThetaLiftIndependence/Statement.lean` (`chainOp`, `downChain`), `F/SizeWindowBrackets/` (namespace `LFunctionChainParameters.LChain…`, `SChain.lean:60` `ChainCore`), `ChainTied` (section 1), existence of lifts `TLiftK` | `ChainTied` [read]. The length is there: `RestSize` (`F/SizeWindowBrackets/SChain.lean:53–58`), a conjunct of `ChainTied`, contains `x ^ (1/2 − ε) ≤ m` for the number m of steps of the chain, and `ch_core` (`…/LandauTheorems/ChCore.lean:347`) assumes `m ≤ x ^ (1/2 + ε/2)`: the note's "m like √X" |
| 9 | norms of the lifts: Chowla–Selberg, Weyl, Siegel mass | `GroundTheory/HeightsAndTheta/Heights/ChowlaSelberg/` (58 modules), `ChowlaSelbergFamily` (`F/SharpRestriction/Divisibility/WeightFamilies.lean:493`), `FdegWeyl`, `SiegelMassRatioThm` (`F/GL3MeanSquares/MassLowerBoundClosed.lean:10`), `unitary_class_mass` (`F/PeriodIntegrals/UnitaryGroupMassFormula/UnitaryClassMass/UnitaryClassMass.lean:18`) | the three named inputs are all present; fields `hn4`, `hU`, `hG` of `HypsAlt` consume them |
| 10 | lower bound on divisibility of the m-fold lift | `F/SharpRestriction/Divisibility/` (274 modules), `F/LocalToGlobal/Divisibility/` (96), `LChain6.divisibility_of_inner_divisibility` (`F/SizeWindowBrackets/ChainSlopeWindows/AnalyticFirstToLatticeDiscriminant.lean:42`), `DIVinN` (`F/SharpRestriction/GlobalTheoremInputs.lean`) | names only |
| 11 | Iwasawa tower, by analogy with pigeonhole on F_{q^n}/F_q | `F/TameInertiaTowers/StatementField.lean:32` `LayerExists`, `StatementGroup.lean:51` `TwoAdicOrder` (namespace `TwoAdicCyclotomicDecomposition`); `IsChiField` requires 2^(e+2) ∣ N | layers of the 2-adic cyclotomic tower. (8,141 module paths contain "Iwasawa", but that is a directory called `IwasawaDecomposition`.) |
| 12 | seesaw: the period of the iterated lift is a Bessel period independent of the Hecke characters; Rallis | `F/ThetaLiftIndependence/Statement.lean`: `ThetaLiftIndep` :167, `LatSeeSaw` :186, `RallisHyp` :232; `GlobalTheory.SeeSaw` (441 declarations) | `ThetaLiftIndep` [read]: for a Hermitian lattice and an isometry-invariant function f on lattices, the theta lift does not depend on the choice of class representatives |
| 13 | Bost's slope inequality | `F/HarderNarasimhan/Statement.lean:91` `SlopeIneq`, proved as `Formalism.HN.slope_inequality_general` (`…/HarderNarasimhanProofs/SlopeIneq.lean:507`); `F/LatticeSlopes/Statement.lean:75`; `F/MeanHeightDescent/StatementA.lean:35` `CovolumeFromSlope` | `SlopeIneq` [read]: for lattices L, M and φ : L → M of operator norm ≤ C, `muMin L − log C ≤ muMin (range φ)`, `muMin L ≤ muMax M + log C`, and for injective φ `muMax L ≤ muMax M + log C`. "Bost" occurs in no name |
| 14 | the cost of each lift; stopping at 2/3 a priori | `CostWindows` (`F/SizeWindowBrackets/SChain.lean:50`), `StatCostKills` (`F/WachLatticeTwists/LagrangeExtensionCocycles/Statement.lean:113`), `BoundAtTwoThreeFamilyFonAlt` (`…/ThirdPlaceSeries/BoundAtTwoThreeFamilyFon.lean:25`), used on the top path | [read] `CostWindows x f b η θ := 2f(x+1)θ ≤ 1/x ∧ 6f(x+1)(η+1) ≤ b/x`. The exponent 2/3 is **not found**: `BoundAtTwoThree` (`D/AVT/Definitions/NonGaloisDescent/BoundAtTwoThreeFamily.lean:52`) is a bound at the primes l = 2 and l = 3, not at the exponent 2/3 |
| 15 | glue an integral structure across Hecke characters for a "gcd", extra averaging | `F/WideWeightTheorem/Statement.lean:57,66` (`ChebyshevWeightedAverageOverJacobiFamily`, `WeightedSieveImpliesRHThreeParameter`), `F/ThickAverageLoss/Statement.lean:129`, `F/TwistFamilyExistence/Statement.lean:26`; the weights of `Level`; 4,220 names contain "Glue" | [read] `ChebyshevWeightedAverageOverJacobiFamily`: for a family of Jacobi-symbol characters χ_d, d in a set `DD` with an exceptional subset of density κ, if the weighted average of `Gz − GJ d χ_d` is ≤ E + B·\|ell χ_d\| off the exceptional set, then the weighted average of `Gz` is ≤ E + C log x + C·B·log²D + C·κ·x·log²D. The averaging over twists; the "gcd" **not located** |
| 16 | relative trace formula; Cauchy–Schwarz to the norm of a projected Poincaré series; approximate orthogonality of the columns | `PoincareSeriesHypotheses` (`F/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/KerJoinS.lean:50`), `F/PeriodIntegrals/OrbitalBoundsConclusion/` (380 small modules), `F/LocalToGlobal/Columns/` (376) | names only; "relative trace" as a name occurs once, in an unrelated algebraic lemma |
| 17 | classes in H¹(o_E[1/ℓ], Q_ℓ/Z_ℓ(−e)) not killed by twisting: a weakening of Vandiver | `VVle`, `VWin` (`D/AA/CharacterBoxes/ExistsPageN.lean:12,49`), `F/GaloisCohomology/Statement.lean`, `LinkN`; proof in `UpperTheory.V` | `VWin` (section 1). "Vandiver" occurs in no name |
| 18 | covolumes, the theta series' index, congruences between lifts and forms | `GroundTheory/HeightsAndTheta/Heights/` (245 modules with "Covol"), `D/AVT/Proofs/CovolumeBounds/`, `GlobalTheory.CovTop.CovolumeBoundOfX` (an input of level 4) | covolume bound found; congruences **not located** |
| 19 | the precise Iwasawa tower, using Behrend | `F/BehrendSets/Statement.lean` | [read] `BehrendBound` (:54): there is C > 0 such that for all K, N ≥ 1 some T ⊆ range N has no nontrivial solution of αx₁ + βx₂ + γx₃ = 0 with α+β+γ = 0, 0 < \|α\|,\|β\|,\|γ\| ≤ K, and \|T\| ≥ N·exp(−C√(log N · log(K+1))). `ThickSet` (:58) transports it to orders of Frobenius in (Z/2^(s+2))ˣ/±1 |
| 20 | GRH | `Main.lean` | section 1 |

Fourteen of twenty steps have an identifiable home, most of them a `Formalism` package whose `Statement` file reads
like the step. Steps 1, 3 and 4 (Stepanov's determinant, the quadric and the cover of GL₅, positivity of Weil's
functional by a determinant) I could not find: either they are the heuristics that led to the argument and are not
in its final form, or they sit under names I did not guess.

## 4. How it is written

All [measured] (`scan.py`, `scan2.py`, `shape.py`, the index) unless marked.

**Sizes.** Median file 59 lines (quartiles 18 and 133; 99th percentile 561; largest 17,982,
`F/HermitianCurvature/HermitianCurvatureProofs/IsAdmissibleSplittingCharPairMulTwist.lean`). 78,866 files hold exactly
one declaration; the median is 2. About 1.06 million declarations: 784,092 `theorem`, 34,663 `lemma`, 212,819
`def`, 13,202 `abbrev`, 8,286 `structure`, 8,199 `instance`, 43 `class`. Length of a theorem, in lines up to the
next declaration: ≤ 3 lines 13%; 4–10 45%; 11–30 30%; 31–100 12%; 101–300 1.1% (8,359); over 300: 64. Proofs are
tactic blocks four times out of five (652,612 `:= by` against 165,912 terms). First tactics: `have` 131,731,
`intro` 107,512, `rw` 64,559, `obtain` 59,621, `first` 45,977, `unfold` 33,692. Automation is ordinary Mathlib:
`simp` 730,855 uses, `omega` 136,571, `ring` 111,918, `linarith` 72,371, `positivity` 45,465, `norm_num` 26,839,
`linear_combination` 25,896, `nlinarith` 20,834, `field_simp` 19,686; `grind` 126, `aesop` 28, `decide` 8,185,
no `native_decide`. Long proofs are long chains of `have`, not search.

**Props as interfaces.** 80,275 `def … : Prop :=` (46,905 with no arguments) and 2,977 `structure … : Prop`.
31,024 theorems have a single name as their statement (`theorem recTExists : RecTExists`), and 8,567 have only
named Props as hypotheses and conclusion (`theorem green_of_regular (hG : Published.GreenRegularCharacters) :
GLq.Green`). 5,570 names end in `_holds`, 96,618 contain `_of_`. The argument is a graph of named propositions;
proving one and using one are separate events, and the top is assembled from implications between names.

**Statement files.** In `Formalism`, 290 package-level `Statement*.lean` files (41,625 lines; 5,668 `def`, 61
`theorem`), 80 of which import nothing from the archive. A package is `Statement.lean` (definitions and target
Props over Mathlib), then a proofs directory, then `Final*.lean`. `F/BehrendSets/Statement.lean` is a good first
one to read. In `Development`, the same idea file by file: 46,027 pairs `X.lean` / `XStatement.lean`, where the
second restates the result under a long descriptive name in namespace `GlobalTheory.T` and proves it by one line of
fixed shape,
```lean
set_option maxHeartbeats 1000000 in
theorem _root_.GlobalTheory.T.hermitianSystemSlopeBound_of_determinantSlopeInequality : ∀ (T D : ℕ) … := by
  first | exact @GlobalTheory.HSShortNum.claimS_to_hsClaimS | exact GlobalTheory.HSShortNum.claimS_to_hsClaimS
        | (intros; apply GlobalTheory.HSShortNum.claimS_to_hsClaimS <;> assumption)
```
(`D/AVT/Proofs/DivisorProofs/HermitianSystemSlopeBoundOfDeterminantSlopeInequStatement.lean`). 46,070 files have
this line. My reading [conjectured]: targets were posted first under descriptive names, workers proved them under
their own names, and the wrapper checks that the worker's theorem closes the posted target.

**Naming.** Two registers side by side: terse codes (`UpperTheory.V.Z.Win.RR.rigII_a_alt`, `GlobalTheory.Fc.DRS`,
`qS`, `pkOf`) and long descriptive names (`packageOfPrimitiveLinks`, `DefiniteSideCondition`; the longest last
component is 111 characters). 1,607 pairs `X` / `X_alt`, 224 `X` / `XAlt`, 219 names ending `_alt_alt`: a renaming
pass that produced a descriptive twin beside the original, and the final theorem is routed through the twins. A
subscript `₂` is appended in 45,713 names (`Heights₂`, `Hypotheses₂`, the field `what₂`), and the von Mangoldt
function appears as `abelian₂` (`…/TotientGaloisClasses/Analytic.lean:9`, `abbrev abelian₂ (n : ℕ) : ℝ :=
ArithmeticFunction.vonMangoldt n`): identifiers went through a substitution table.

**Options.** `lakefile.toml` sets `autoImplicit = false`, `maxSynthPendingDepth = 3`, `maxHeartbeats = 4000000`
(twenty times Lean's default), `--tstack=400000`, and `synthInstance.maxHeartbeats = 400000` for two libraries.
In the sources, 88,139 `set_option` lines:
- `maxHeartbeats 1000000`: 50,873 times, 45,725 of them in the wrapper files. It *lowers* the limit from the
  project's 4,000,000. A per-declaration budget stamped by the generator of the wrappers, not a sign of hard proofs.
  The real heavy ones: 1,738 at 4,000,000 (again the default), 160 at 8,000,000, 14 at 16,000,000, 10 at
  20,000,000, 4 at 40,000,000.
- `autoImplicit false`: 11,203 (redundant with the lakefile; 8,824 in `D/AVT`). `maxSynthPendingDepth 1`: 7,477,
  of which 6,202 in `GroundTheory/HeightsAndTheta`: files that need Lean's default back, i.e. written under a
  different configuration than the one they are now built in [conjectured].
- `synthInstance.maxHeartbeats 200000 / 400000`: 4,094 + 3,182. Instance search over deep algebraic hierarchies.
- `backward.isDefEq.respectTransparency false`: 1,877 (843 in `D/AutomorphicSpectrum`, 487 in `D/WeilBound`), and
  `….types false` 87. A backward-compatibility switch: it lets definitional unfolding ignore the transparency a
  tactic asked for, as before a change in Lean. Its presence marks proofs written against the older behaviour, or
  leaning on unfolding through definitions that are not reducible. `allowUnsafeReducibility true` 37 times and
  61 `attribute [local irreducible]` belong to the same struggle; 50,200 `attribute [local instance]` say instances
  are mostly supplied by hand, locally.
- `genSizeOfSpec false`, `genInjectivity false` (≈180 each) before large structures, to save elaboration time.

**Metaprograms.** Three, all small; each leaves the checking to the kernel, which sees every term they produce.
- `kexactB e` (`F/LocalToGlobal/IndefiniteReal/HeckeNonvanishing/Imports.lean:5`, four lines): elaborate `e` and
  assign it to the goal without asking the elaborator to unify its type with the goal. Problem solved: `exact e`
  timing out in `isDefEq` on types that agree only after heavy unfolding. Used through `kc% e` in 32 files (400
  uses) and 278 times directly.
- `kcopy t` (`F/LocalToGlobal/NumberFieldFamilies/OwnStruct.lean:53`): given `t` of a structure type and a goal of
  the "same" structure with different (defeq) parameters, rebuild the term field by field (recursing through
  `Formalism` structures, `And`, `Prod`, `Sigma`, `Subtype`, `Iff` and binders). Problem solved: transporting a
  record across a definitional change of its indices without a cast. `#kcopy_probe` reports the leaves the kernel
  would refuse. Used in 4 files.
- `cpt_copy_thms` (`F/HermitianCurvature/HermitianCurvatureProofs/CutCptCopy.lean:87`, invoked once at
  `CutMainCpt.lean:945`): walk the dependency cone of six root theorems, find every declaration that depends on
  three listed definitions, and add a copy of each with those definitions replaced and the name suffixed `Cpt`.
  Problem solved: a theory proved for one set of hypotheses is needed for a variant (compact support), and
  proving the cone a second time by hand would be the alternative. The copies go through
  `addDecl`, so the kernel checks them.
There are also 87 small `macro`s, mostly local (`tr_clause`, `tie_cases`, `obt`, `fin_tac`), and `BuildAid/D1–D5`,
which register five namespaces in `Lean.LibrarySuggestions.nameDenyListExt` so that library suggestion does not
propose their lemmas.

**What looks machine-generated or machine-processed, and how one can tell.**
- No comment and no docstring in 17.5 million lines (0 lines beginning `--`, 0 occurrences of `/-`). Nobody writes
  that way; they were stripped.
- 46,070 wrapper proofs identical up to the name.
- Module basenames cut at fixed widths: 4,681 basenames are exactly 48 characters
  (`HermitianSystemSlopeBoundOfDeterminantSlopeInequ`) and 3,863 exactly 40, two spikes beside the natural mode at
  6 to 10 characters.
- 375 files called `Imports.lean`, then `ImportsAlt` 82, `ImportsBis` 47, `ImportsTer` 32, `ImportsMore` 23,
  `ImportsFurther` 22.
- 1,291 uses of the name `goal1`.
- The twin and `₂` renamings above; directory names that do not match contents.
- Leftovers of a workflow: `#print axioms` in two files, `#check` in one, the keyword `private` 65,786 times, lemmas
  named `key` 45 times and `core` 85 times in different namespaces.
None of this bears on correctness. It does mean the archive is the output of a pipeline, and that its names and
layout were partly assigned by that pipeline rather than by whoever proved each lemma.

## 5. What we could take for our own Lean work

Our development (`research/blast/lean/`, about 130 modules) already has one command that checks everything and a
generated `STATEMENTS.md`. Three practices from the archive that would change how it is built:

1. **Claims as Props in a file that imports nothing of ours; the final file is a list of one-liners.**
   Shown by `src/Statements.lean` + `src/Main.lean` (30 lines together) and by `F/BehrendSets/Statement.lean`.
   For us: a `Gump/Statements.lean` (and one for the Mathlib package) holding `def T2 : Prop := …`, `def
   DiceUpperHull : Prop := …`, and a `Main.lean` with `theorem t2 : Statements.T2 := confinement`. A referee then
   reads two short files to know exactly what is claimed, `STATEMENTS.md` no longer depends on a script parsing
   sources (it went stale once), and a proof can be rewritten without touching any module that only needs the
   statement.
2. **The open problem as a record of named hypotheses, with the summit theorem proved now, conditionally.**
   Shown by `OpenLiteratureStatements` and its 193 dischargers
   (`D/AA/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/EveryCharacterOfLiteratureOfVWin.lean:215–810`) and by
   the earlier conditional version still in the tree (`…/FockModels/EveryCharacterE.lean:67`). For us: `structure
   Open : Prop` with fields such as the lower bound ln τ ≥ c·A for the DICE surrogate and the four-layer skin
   statement for gump, and `theorem lifetime_law (O : Open) : …`. Each night's result is then a field removed, the
   distance to the summit is the field list, and a referee can attack each field's statement separately. The
   archive also shows the hazard: its record ends with two fields of one type under two names (section 6), so the
   field list must be read, not counted.
3. **A stated budget on every declaration, and kernel-facing escape hatches where the elaborator is the
   bottleneck.** Shown by `set_option maxHeartbeats 1000000 in` on 50,384 declarations (any
   `…Statement.lean`) and by `kexactB` (`F/LocalToGlobal/IndefiniteReal/HeckeNonvanishing/Imports.lean`). For us:
   our Dice exit modules peak near 7 GB and must be built one at a time. A per-theorem `maxHeartbeats … in` (and
   `maxRecDepth`) makes the expensive ones greppable and stops a regression from hiding in a generous global
   limit; and where a certificate check is slow in unification rather than in the kernel, a four-line `kexactB`
   moves the work to the kernel without adding anything to the trusted base. Splitting to one theorem per file, as
   the archive does (78,866 single-declaration files, median in-degree 1), is what makes its 202-deep graph
   buildable in parallel; for 130 modules the gain is smaller, but the heavy data modules are candidates.

## 6. What I could not determine, and statements that say less than their names

**Not determined.**
- Whether it compiles, and with which axioms. Not built; the Mathlib revision was not fetched or compared.
- Which files the final proof term uses. Reachability from `Main` is by `import`. `plugAll` and `plugWin`
  (`D/AA/CharacterBoxes/EveryCharacter.lean`) are imported, but `plugAll` is referenced in exactly one place
  (`D/AA/ThetaCorrespondence/FockModels/EveryCharacterE.lean:70`, theorem `everyE₂`, an earlier conditional form
  taking `Published.LocalLanglandsGL` as a hypothesis), and the final term goes through the twins. A name-level
  use graph (`uses.py`: A may use B if A's text contains the last component of a name declared in B and B is lower
  in the import order; every file declaring an instance, attribute, notation or macro counted as used) leaves
  **1,505 files (0.9%; 62,075 lines) unreached from `Main`** [measured], among them `EveryCharacterE.lean` and 577
  `…Statement` wrappers nobody cites. That is a lower bound on sediment and a weak one, because homonyms all count
  as uses. Keeping only names declared in at most three files leaves 29,918 files (17.1%) unreached, but that
  variant drops real uses of common names (it loses 4,480 files of `GroundTheory/HeightsAndTheta`, whose theorems
  are all called `full`), so it is an indication and not an estimate. The 1,831 twin pairs are a lower bound on
  duplicated declarations. How much of the archive the final term really needs is open.
- Whether the `Published.*` propositions (about 190 are used at the top) and `Row0b`, `RecTExists` state the literature's theorems faithfully.
  They are intermediate: since the final statements are Mathlib's and four plain definitions, an unfaithful
  intermediate cannot make the final theorem false, but it does mean the names are not evidence that, say,
  Bhatt–Scholze has been formalised.
- The mathematical content of `HypsAlt`'s sixty fields and of `ChainTied` beyond the descriptions in section 1; the
  meaning of most short codes; where the chain length √X is chosen; steps 1, 3, 4 of the timeline.
- The windowed Landau lemma's proof (I read its statement, not `lemmaL`).
- Who or what wrote which part, and when: the tar has no dates (mtime 1970) and no version-control data.
- All counts are regular expressions over text. Declaration counts differ from the investigator's `audit.json` by
  about 700 in a million (different handling of `instance` and attributes).

**On the path from `Main`, things whose names promise more than the statement gives.** None of these is a gap in
the logic; each is a place where a reader skimming names would be misled.
1. `…/ThirdPlaceSeries/EveryCharacterOfLiteratureOfVWin.lean:215–218`: `OpenLiteratureStatements` has fields
   `caraianiLocalGlobalDual` and `galoisRepOfPolarizedPairLit` of the same type `UpperTheory.One.M.Row`;
   `MainConclusion.lean:8` fills both with the same `h`. Two names, one proposition.
2. Same file, lines 219–809: `…_of_literature (O : …)` theorems that do not use `O` (there are 185 more named
   `…_of_open` in `…/DenseThresholdCases/TemperedProductOfSquareIntegrable.lean:207–`). "Of literature" is history,
   not a dependency. Line 505 has a `Published.UnusedSlot72`.
3. `D/AVT/Definitions/NonGaloisDescent/LabelDatum.lean:108`: `GlobalTheory.GLq.Green` is the degree, injectivity
   and exhaustion of the cuspidal characters only, not Green's character table; the fuller statement is
   `Published.GreenRegularCharacters` (`D/AVT/PublishedTheorems/GaloisCohomology₂/GreenRegularCharacters.lean:13`).
4. `D/AA/CharacterBoxes/ExistsPageN.lean:41–49`: `VWin` is a statement about *all* number fields `E` with
   `IsChiField ψ e q d E` (lines 19–25). For a pair (q, d) for which no such field existed it would hold vacuously.
   I did not check where the existence of these fields is proved; `supplyChi` (`…/SupplyChi.lean:8`) is the
   consumer. The constant 401 and the window [Y, Y²] are part of the statement.
5. `…/ThirdPlaceSeries/Hyps.lean:22`: `HypsAlt` is a `Type 1` record whose first field is a class 𝒜 of families,
   and the top theorem needs only `Nonempty (HypsAlt …)`. Most fields are of the form "for every family in 𝒜, …",
   easy for a small class; the content that 𝒜 is rich enough is carried by `hEx : MinkDiv → ExS 𝒜 cT` (line 26)
   and by `TopG`'s demand for families (`ZeroFreeAllOfTopG.lean:12`). I did not follow `ExS` to its proof.
6. `D/AA/Foundations/GaloisRepresentations/TypeConditions/WeightsConjBis.lean:69–86`: the hypothesis used is
   `Row0b`, the "B" weakening of `Row0` (`Props.big`); the theorem named `galoisLocalGlobalStrong_recParameter`
   proves the B form.
7. Generally, the 47,813 `GlobalTheory.T.*` names are sentences
   (`hermitianSystemSlopeBound_of_determinantSlopeInequality`), and the one I opened is an implication between two
   explicit numerical inequalities. A descriptive name is a label put on a target, not a summary of a theorem of
   the literature.

## 7. Reproduce

Scripts are in this directory; they read the tree and write only to the index directory. `SRC` =
`…/scratchpad/rh/x/lean/src`, `IDX` = any empty directory (mine: `…/scratchpad/rhmap`, 460 MB, not in git).

```sh
python3 -I index.py SRC IDX        # 65 s: files, imports, declarations, namespaces, options
python3 -I fullnames.py IDX        # namespace-qualified names (approximate), mods.txt, names.txt
python3 -I shape.py IDX            # directory sizes, import-depth profile, longest chain, cross-imports, quantiles
python3 -I where.py IDX 'behrend'  # where names matching a regex live
python3 -I show.py SRC IDX Top.VWin HC.ZeroFreeAll -n 20     # print declarations by name suffix
python3 -I scan.py SRC IDX/scan.json   # 225 s: tactic and identifier counts, comment lines, declaration lengths
python3 -I scan2.py SRC            # 72 s: Prop-as-interface counts, wrapper proofs
python3 -I uses.py SRC IDX         # 85 s: name-level use graph from Main (needs shape.py's depth.tsv)
```
Not checked by a second code: every number here comes from these scripts alone. `fullnames.py` tracks `namespace`
and `end` but not `open … in` or `_root_` inside sections, so a few thousand qualified names are wrong; the
verbatim statements were read from the files themselves.
