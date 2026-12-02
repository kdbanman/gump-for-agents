# The top of the argument in ordinary language, as far as the statements determine it

Agent `rh`, second pass, 2026-12-02. Companion to `README.md` (the map). For a number theorist.

**Status.** Nothing was built or run. This is an exposition of *statements* in the archive and of the few short
proofs I read in full (`lemmaL`, `landau_window`, `landau_window_key`). It does not say the argument is correct, and
where I explain why something "works" I am explaining what the formal text asserts, not vouching for it.

**Convention.** A sentence marked **⟦I⟧** is my inference: an interpretation, a piece of standard mathematics I
supply, or a guess at a role. Every unmarked sentence paraphrases a definition or statement at the cited file and
line, which I read. Paths are relative to `lean/src/`; `D/AA/` = `Development/AutomorphicArithmetic/`,
`F/` = `Formalism/`, `LT/` = `D/AA/DedekindLFunctions/LandauTheorems/`, `SWB/` = `F/SizeWindowBrackets/`.

## 1. The windowed Landau lemma

### 1.1 The objects (`D/AA/DedekindLFunctions/CharFamily.lean:10–41`)

For f : ℕ → ℂ and real y, `ramp f y = Σ_{n ≤ y} Λ(n) f(n) · max(y/n − 1, 0)`. For a Dirichlet character χ,

- if χ = 1: `Gchi χ y = ramp χ y − y log y + (1 + γ) y`;
- otherwise: `Gchi χ y = ramp χ y + y · L′(1, χ)/L(1, χ)`.

A `CharFamily` F is a finite index set with characters χ_i of levels N_i, weights a_i > 0, and the condition
"N_i = 1 or χ_i ≠ 1" for each i. Then `Gm F y = Σ_i a_i · Re Gchi(χ_i)(y)` and
`ZeroFree F θ` means L(s, χ_i) ≠ 0 for all i and all s with Re s > θ.

### 1.2 The statement (`LT/ZeroFreeOfRpowWindow.lean:11`)

> Let F be a character family, 0 < θ < 1, δ > 0, C real. Suppose that for every Y₀ there is Y ≥ Y₀ with
> `Gm F y ≤ C·y^θ` for all y in [Y, Y^(1+δ)]. Then `ZeroFree F θ`.

The hypothesis is one-sided (an upper bound, no absolute value) and is asked only on a sequence of windows whose
length is a fixed power of their left end. The intermediate form actually proved (`WindowHyp`, `CharFamily.lean:41`;
`lemmaL`, `LT/lemmaL.lean:13`) is weaker still: for every η > 0 and arbitrarily large Y there is a nonnegative
majorant R ≥ Gm on [Y, Y^(1+δ)] with ∫_Y^{Y^(1+δ)} R(y) y^(−θ−1) dy ≤ Y^η. `windowHyp_of_rpow`
(`LT/WindowHypOfRpow.lean:27`) passes from the pointwise bound to this integral form.

### 1.3 How the proof goes (read: `lemmaL.lean`, `LandauZeroFreeCriterion.lean:9–29`, `LT/landauWindow.lean`)

Put g(u) = Gm F (e^u). `poleData F` (`LT/poleData.lean:248`) produces Φ with `PoleData g Φ Z`, Z = the set of ρ
with Re ρ > 0 such that ρ or ρ̄ is a zero of some L(s, χ_i). `PoleData` (`LandauZeroFreeCriterion.lean:15`) says:
g is measurable with |g(u)| ≤ C e^{2u}; Φ(s) = ∫_0^∞ g(u) e^{−su} du for Re s > 2; Φ is holomorphic on
{Re s > 0} minus Z; Z is discrete there; and at each ρ in Z, Φ(s) = c/(s − ρ) + holomorphic with c ≠ 0, and
**c real and positive when ρ is real**.

⟦I⟧ Concretely Φ(s) must be, up to the weights and the symmetrisation under conjugation that taking real parts
causes, Σ_i a_i · (−L′/L)(s, χ_i) / (s(s − 1)) corrected at s = 1: the Mellin transform of (y/n − 1)₊ is
n^{−s}/(s(s−1)). ⟦I⟧ The subtracted terms y log y − (1+γ)y (trivial character) and the added y·L′/L(1, χ)
(nontrivial) are exactly what cancels the double, respectively simple, pole at s = 1, so that the only singularities
in Re s > 0 are at zeros. ⟦I⟧ At a real zero β in (0, 1) the residue of −L′/L is −(multiplicity) and
1/(β(β−1)) < 0, which is where the positive sign of c comes from; that sign is the whole content of "one-sided".

The engine is `landau_window_key` (`landauWindow.lean:40`): there are σ > 2 and C such that for every η > 0 and
arbitrarily large U there is an integer k ≥ U with, for every real γ,

  ‖(−1)^k Φ^(k)(σ + iγ)/k!‖ + Re[(−1)^k Φ^(k)(σ)/k!] ≤ C · e^{ηU} / (σ − θ)^k.

Its proof in the file: the k-th Taylor coefficient is ∫ g(u) u^k e^{−(σ+iγ)u}/k! du (`landau_coeff`); the kernel
u^k e^{−σu}/k! has all but C/σ^k of its mass in the window [U, (1+δ)U] for a suitable k ≥ U once σ is large in
terms of δ (`landau_tails`, `LT/landauTails.lean:80`; outside the window only the trivial bound |g| ≤ C e^{2u} is
used); on the window g ≤ R with R ≥ 0, so |g| ≤ 2R − g, which turns the one-sided bound into a bound for the
absolute value at the price of subtracting the coefficient at the real point (`landau_window_ineq`,
`LT/landauWindowIneq.lean:27`); and u^k e^{−(σ−θ)u}/k! ≤ (σ − θ)^{−k} (`landau_kernel_max`).

`landau_window` (`landauWindow.lean:83`) then shows Re ρ ≤ θ for every ρ in Z. Suppose some ρ₀ in Z has Re ρ₀ > θ.
`landau_dichotomy` (`LT/LandauDichotomy.lean:24`) gives two cases.

- *A real pole comes first.* There is a real β > θ in Z which is the only point of Z in a disc around σ of radius
  r with σ − β < r ≤ σ − θ. Then (−1)^k Φ^(k)(σ)/k! = c/(σ−β)^{k+1} + O(M/e^k) with e > σ − β
  (`landau_pole_asym`), and c > 0. Taking γ = 0 in the key inequality, c/(σ−β)^{k+1} ≤ M/e^k + C e^{ηU}/(σ−θ)^k.
- *Otherwise.* Some disc of radius D ≤ σ − θ about σ is free of Z while some ρ₁ in Z has σ − Re ρ₁ < D. Choosing
  the height γ and the pole ρ nearest to z = σ + iγ (`landau_nearest`), at distance d < D, the coefficients at z
  are c/(z−ρ)^{k+1} + O(M/e^k) with e > d, while those at σ are O(M′/e′^k) by Cauchy on the pole-free disc. The key
  inequality gives |c|/d^{k+1} ≤ (M + M′)/e^k + C e^{ηU}/(σ−θ)^k.

In both cases the left side grows like d^{−k} and the right like e^{−k} e^{ηU} with e > d and k ≥ U; for η small
and U large this is impossible (`landau_growth_contra`, `LT/LandauGrowthContra.lean:9`). Zeros with Re s ≥ 1 are
excluded classically (`charFamily_LFunction_ne_zero_of_one_le_re`).

### 1.4 What the weight and the family are doing

⟦I⟧ *The weight (y/n − 1)₊.* It is the smoothing whose Mellin transform is 1/(s(s−1)): it makes the transform
absolutely convergent and of size O(|s|^{−2}) on vertical lines, makes g continuous, and makes the "explicit
formula" Gchi(χ)(y) = −Σ_ρ y^ρ/(ρ(ρ−1)) + (bounded terms) absolutely convergent. ⟦I⟧ A bound Gm ≤ y^{1/2+ε} is then
equivalent in strength to the Riemann hypothesis for the family, in both directions. This sum, with its main term
y log y − (1+γ)y, is word for word item 5 of the note's timeline.

⟦I⟧ *Why windows suffice.* The Taylor kernel u^k e^{−σu} is concentrated near u = k/σ on the logarithmic scale
u = log y, with relative width about k^{−1/2}; a window [U, (1+δ)U] in u, that is [Y, Y^{1+δ}] in y, catches it.
Nothing is needed between windows except the trivial bound. ⟦I⟧ This matters for the rest of the argument because
the arithmetic construction only delivers the inequality on windows of scales (`Scales la`, with `la = 3/2` at
`D/AA/CharacterBoxes/EveryCharacter.lean:10`), not for all large x.

⟦I⟧ *The family and the positive weights.* A single upper bound on Σ_i a_i Re Gchi(χ_i) forbids zeros of *every*
L(s, χ_i) to the right of θ because all residues enter with the same sign pattern (c = −a_i·mult/(ρ(ρ−1)) summed
over i), so positive weights cannot cancel a pole. No positivity of Dirichlet coefficients is assumed anywhere.
At the top the family is the cyclic group generated by one primitive character ψ (`Level.cyc ψ`,
`F/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/ExplicitFormulaErrorOfHostConditions.lean:121`),
with weight 1 on the trivial character and on at most one real odd character `psK`, and 1/(3o+1) on the others
(`Level.wt`, same file :36). ⟦I⟧ The slot `psK` looks like the usual separate treatment of a possible exceptional
real character.

## 2. The core inequality

There are two layers: an analytic one that turns a bound on a certain sum over inert primes into the bound on Gm,
and an "arithmetic-geometric" one that produces the bound on the sum over inert primes. I describe the first from
the Mathlib-only statement files in `SWB/`, where it is stated for ζ alone, and then say what changes for
characters.

### 2.1 An exact identity (`SWB/FirstPrimeNeSecondPrime.lean:38–106`)

Let H be a finite abelian group, written additively, and `E0 = ZMod 2 × ZMod 2`
(`F/ThickAverageLoss/PartnersToFactorsAt.lean:13`). `ArithData H` (:38) is two primes `q1`, `d`, and for each prime
p an inertia subgroup and a Frobenius element of E0 × H. ⟦I⟧ This is the Galois group of an abelian extension of ℚ
that is the compositum of a biquadratic field (the two ℤ/2 factors, with quadratic characters `chC` and `psC`) and
a field with group H, described purely group-theoretically. `HostFacts` (:47) says q1, d are distinct odd primes,
only 2, q1, d ramify, 2 and q1 have inertia and Frobenius in the subset `InPhi`, and inertia at d is {0, sgc0}.
⟦I⟧ `InPhi` is the kernel of `chC`, i.e. "splits in the quadratic field ℚ(√−d)".

For an additive character ψ of E0 × H, `GPsi D ell ψ y` (:68) is `Gz y` if ψ = 0, and otherwise
Σ_{n ≤ y} Λ(n)·primVal(ψ, n)·(y/n − 1) + y·ell(ψ), where `primVal` is the value of the Dirichlet character
attached to ψ and `ell ψ` plays the role of L′/L(1, ·). So GPsi is `Gchi` for the characters of this field.

A prime p is `IsInert` (:72) if it is unramified and its Frobenius is not in `InPhi`. For a real a > 0, t in H and a
positive function w on E0 × H (`ASK`, :75–88):

  ASK(a, t, w) = Σ_{p inert, p ≤ N} 2 log p · Σ_{1 ≤ i ≤ N, i·Frob_p ∉ InPhi} max(a/p^i − w(partner_t(i·Frob_p)), 0)
        + log d · (the analogous sum over powers of d),

where `partner t g = cconj + g + t` shifts a class by complex conjugation and by t. And (`MAIN`, :89)

  MAIN(a, w) = a · (log a − 1 − γ + ell(chC) − (1/|Φ|) Σ_{ρ ∈ Φ} log w(ρ)),  Φ = InPhi.

`AskMainBalance` (:98) is the identity

  ASK(a, t, w) − MAIN(a, w) = (1/|Φ|) Σ_{g ∉ Φ} Σ_ψ ψ̄(g) · w(partner_t g) · GPsi(ψ)(a / w(partner_t g)).

⟦I⟧ This is orthogonality of characters and nothing else: the left side counts prime powers p^i with
log-weight in Frobenius classes outside Φ, each class g with its own cutoff a/w(·) and ramp weight; the right side
is the same count expanded in characters, with the main terms of the trivial and of the quadratic character `chC`
collected into MAIN. ⟦I⟧ The factor 2 log p is the log-norm of an inert prime of the quadratic field, and "i odd"
is what "i·Frob ∉ Φ" means there.

### 2.2 From a bound on ASK − MAIN to a bound on the ramp sum (`SWB/GrowthBoundGivesRiemannHypothesis.lean`)

Take a family of cutoff functions w(u0, j, ·) indexed by u0 in H and j = 1, …, m, and a finite set TT of
translates t in H with heights a_t. The hypotheses (`GrowthInequalityHypotheses`, :78) are: |a_t/b − x| ≤ 1; the
cutoffs are **thick** on a set of classes cut out by a subset T2 of H (there w ≈ b, so a/w ≈ x) and **thin**
elsewhere (there w ≤ 2b′ with b′X′ ≤ xb, so a/w ≥ X′/2 is a much larger scale) (`NodeSizes`, :71; cf. `SizesA`,
`D/AA/DedekindLFunctions/SplitInertia.lean:42`); on the large scales every GPsi is small, |GPsi(ψ)(y)| ≤ yθ for
y ≥ X′/3 (`ThinScales`, :55); and

  `topExcess` = (1/|H|) Σ_{u0} Σ_{t ∈ TT} Σ_{j ≤ m} [ASK(a_t, t, w(u0, j)) − Re MAIN(a_t, w(u0, j))] ≤ Err.

The conclusion (`GrowthInequalityForm`, :99, under `SmallCosts`, :96) is

  |TT| · m · b · (δ₂/2) · (Gz(x) − 4x^{1/2+ε}) ≤ Err + 2|TT| m b / x,   δ₂ = |T2|/|H|.

`ThickPartTranslateMean` (:43) is the step that produces Gz: the mean over u0 of the thick part of the right side of
the identity of 2.1 equals (δ₂ b/2)·Gsig(A/b), with `Gsig = G_0 + G_psC − G_chC − G_chpsC` (:33).
⟦I⟧ So each of the m·|TT| terms contributes a copy of Gsig(x) with weight about δ₂ b/2: the cutoffs are arranged so
that a positive proportion of Frobenius classes are read at the one scale x, the rest at harmless large scales.

**Where √x enters** (`SizeWindows`, :109, and `GrowthSizeBound`, :119). The size conditions are a_E ≤ 2xb,
|TT| ≥ x^{−ε/8}|H|/2, δ₂ ≥ x^{−ε}, x·m ≤ k ≤ |H|² x^{1/2−ε},

  **x^{1/2 − ε} ≤ m ≤ x^{1/2 + ε/2}**,

and Err ≤ x^{Cε} · ( |TT|·a_E·(1 + m²/k) + m·( 2|H|·m·b·x^ε + |T2|·k·b·x^ε / (|H|·|H| x^{−ε}) ) ).
`GrowthSizeBound` states that these together with the displayed inequality give `Gx ≤ x^{1/2 + (C+3)ε}`.
⟦I⟧ Divide by |TT|·m·b·δ₂/2. The first error term becomes about x/m: it is a cost of size |TT|·x·b paid once for
the whole chain of m steps, while the gain is collected m times. ⟦I⟧ The second becomes about m·|H|/|TT| ≈ m: a
cost growing linearly in the step. ⟦I⟧ The two balance at m = √x and give x^{1/2}; a chain of length m gives the
exponent max(1 − log_x m, log_x m), so no other length reaches 1/2. This is the note's sentence "for the von
Mangoldt sum of length X, Claude's suggested length of chain of theta lifts … was √X", in the form the code has it.
The statements `GrowthBoundGivesRiemannHypothesis` (:139) and `ChainGivesRiemannHypothesis` (`SWB/SChain.lean:92`)
record the consequence for ζ.

### 2.3 The version with characters, used at the top (`LT/ChCore.lean:343`, `D/AA/PrimitiveCosets/CoreGm.lean:12`)

`Deduction.ch_core`: with the same data, a subgroup A0 of H, a set Kp of characters trivial on A0, 0 < b,
m ≤ x^{1/2+ε/2}, x·m ≤ k, `SizesA`, `ThinScales`, `CostWindows`, `RestSize` (which contains x^{1/2−ε} ≤ m),
`CharsA`, and

  for every u in A0:  `gapA(u)` := Σ_{t ∈ TT} Σ_{j ≤ m} [ASK(a_t, t, w(u, j)) − Re MAIN(a_t, w(u, j))]
              ≤ x^{Cε} · `errorBracketSizeWindows`(x, ε, |H|, |TT|, |T2|, m, b, k, a_E),

one has `GmA D ell Kp c x ≤ x^{1/2 + (C+3)ε} + SigA D ell A0 Kp x`. Here (`SplitInertia.lean:30–40`)
GmA = Σ_{ψ ∈ Kp} wt(ψ)·Re GPsi(ψ)(x) with weight 1 on the characters trivial on H and c on the others, and
SigA = Σ ‖GPsi(ψ)(x)‖ over the characters trivial on A0 that are **not** in Kp. `CharsA` (:56) asks that
|Σ_{t ∈ TT} ψ(t) − c|TT|| be small for the nontrivial ψ in Kp. ⟦I⟧ So the weights of the Landau family are
manufactured by biasing the set of translates TT towards A0, and the price of working in a large group is the
remainder SigA over all the other characters trivial on A0.

`core_gm` applies this to a `Level` Λ and obtains `Λ.Gm x ≤ x^{1/2 + (eD+eL+7)·eps}` from two hypotheses:
`CoreAtH` (`D/AA/PrimitiveCosets/CoreAtH.lean:29`, the chain data, see 2.4) and `EAtH`
(`…/TotientGaloisClasses/ExplicitFormulaErrorOfHostConditions.lean:144`), whose field `bdG` is
`BoundedCharsPointwise` (`…/TotientGaloisClasses/Analytic.lean:154`):

  for every character θ of the host group that is not kept, ‖gChi χ_θ (x)‖ ≤ x^{1/2 + eps}.

That is a bound of Riemann-hypothesis quality, at the single point x, for the *other* characters. It is supplied by
the choice of the field (`UpperTheory.Top.hostOfField`, `D/AA/CharacterBoxes/HostOfField.lean:8`) from the
hypothesis `PairGood M eps Y X q d` (`D/AA/CharacterBoxes/PairGood.lean:18`): q, d are primes in a window
(q ≡ 3 mod 8, d ≡ 7 mod 16, log q ≈ Y^{eps/5}; `WinPair`, `ExistsPageN.lean:27`) such that for every character ξ
mod M and every nontrivial twist ξ·(·/q)^i(·/d)^j the primitive character χ satisfies
‖gChi χ(y)‖ ≤ y^{1/2 + eps/2} for all Y ≤ y ≤ X, and |L′/L(1, χ)| ≤ 4 log y, plus zero-free boxes near 1 for the
real ones. `PairEx` (:28) asserts that such pairs exist for all large Y with X = Y^A.
⟦I⟧ This is the note's "kill via twisting": every character other than the powers of ψ is pushed, by twisting with
Jacobi symbols of primes q, d that are enormous compared with the scale (log q is a power of Y), into a range where
its sum over n ≤ Y^A involves only n far below the conductor, and one asks for a twist for which all those sums
are small throughout a window. `PairEx` is proved as `pairEx` (`D/AA/MeanSquareBounds/pairEx.lean:112`) from `pair_exists` and `kappa4`, in a
directory of 35 files with names such as `MeanSqAbs`, `meanSqK`, `CountBad`, `BadShare`, `SmallZeros`,
`GaussSumFunctionEq`. ⟦I⟧ So it is proved by a mean-square estimate over the twists and a count of the bad ones,
as one would expect for an existence statement of this shape. I read only the first lines of that proof; a reader
should read all of it, because it is the one place at this level where a square-root bound for L-functions is an
*input*. ⟦I⟧ It is also the origin of the windows.

A second, multiplicative formulation of the same package sits in
`D/AA/DedekindLFunctions/RunBaseDimensionLeRankAddGenusTerm.lean` (`BFrame` :33, `Rows` :183) with explicit
sizes: the group has n ≈ x^{2+8ε} elements; x^{1/2−ε/8} ≤ m ≤ x^{1/2}; k ≈ x^{9/2+10ε}; heights
a_t ≈ x·exp(x^ε); thick cutoffs in [exp(x^ε), exp(x^ε) + om]; thin cutoffs so small that the arguments exceed
exp(x^{ε/3}), where ‖G_θ(y)‖ ≤ y·exp(−c·x^{ε/8}) is assumed (`AnHost.character_prime_sum_bound`, :174).
⟦I⟧ The last is the classical zero-free region at scale exp(x^{ε/3}) against conductors of size exp(x^{ε/5}·…),
the range where Siegel–Walfisz-type bounds apply; the archive has `ThinH` (`PairGood.lean:36`) for it.
I did not check which of the two formulations the final proof term uses beyond `core_gm` calling `ch_core`.

### 2.4 Where the bound on the gap comes from (`LT/ChTop.lean:37`, `F/RankGapBounds/MeanBoundSecondForm.lean`)

`ch_top`: if abstract chain data `Dd` satisfy `IdentU` (the heights, cutoffs, γ, L′/L(1, chC) and the quantity
`Dd.ASK` of the chain are the ones above; `SplitInertia.lean:67`, `SWB/SChain.lean:26`), `SizeData₂`, `ErrWindows`
and `BNBoundsU`, then gapA(u) ≤ x^{CErr·ε}·errorBracketSizeWindows. `SizeData₂` (`SChain.lean:17`) is the
conjunction `HidaSetting ∧ DIV ∧ EComp5 ∧ HComp ∧ Count5 ∧ Slopes ∧ QuotientSlopeBoundsWith ∧ LossBounds ∧
SlopeIneq ∧ HHBound ∧ FParams`.

The file `F/RankGapBounds/MeanBoundSecondForm.lean` (229 lines, imports only Mathlib) states the whole mechanism
for real numbers. A `Data U0 W Top m f` (:37) is a record of reals: x, ε, a, b, k, …; heights `aT`; cutoffs `w`;
and, for each base class u0 and each u in a finite set W u0, numbers called `d, T, muN, muMaxN, h, muM, muMaxM`,
and per u0 `muCC, muMinCC, Fo, Ga, Ta, ASK, IO, HH`. With ph(y) = y log y − y and
`logOm = gam + log(π/v) − LpL`:

- `DIV` (:118): muCC(u0) + h(u0,u) − Fo(u0) ≤ Σ_t [ m·(ph(a_t) − a_t·logOm) − a_t·log T(u0,u) ] + errors.
- `SlopesN` (:143): muM + Ga + Fo − Ee − Lo ≤ muN, and muMaxN ≤ muMaxM + Ga + Fo − Ee + error.
- `Slopes` (:139): two-sided bounds for muM, muMaxM. `Count` (:131): two-sided bounds for log T in terms of the
  cutoffs, Σ_j (1/f) Σ_ρ log(w·v/π).
- `SlopeIneq` (:151): with s(u0) the d-weighted mean over u of muN − h,
  s(u0) − log|W u0| − (1 − del)^{−1}(4·uF·log(1 + HH/uF) + (η + 4√e)·HH) ≤ muCC(u0).
- `Losses` (:148): mean over u0 of (ASK − Ga) ≤ LoP.
- Conclusion `MeanBoundSecondForm` (:187): **mean_{u0} ASK ≤ mean_{u0} Main + ErrX**, where Main(u0) =
  Σ_j Σ_t a_t (log a_t − 1 − gam + LpL − (1/f) Σ_ρ log w(u0, j, ρ)) is the MAIN of 2.1 summed over the chain.

⟦I⟧ Read as mathematics this is a slope-method argument. The mu's are slopes (normalised arithmetic degrees) of
Hermitian lattices N, M, CC attached to each (u0, u); `SlopeIneq` is a slope inequality for a map from a sum of the
N's to CC (source slope minus log of the rank minus a defect bounds the target slope from below); `SlopesN` says
the slope of N exceeds that of M by a gain Ga; `Losses` says the gain is at least ASK on average; `DIV` bounds the
target from above. Chaining them: ASK ≲ Ga ≲ slope(N) − slope(M) ≲ slope(CC) + … ≲ Main.
⟦I⟧ `DIV` is the divisibility statement: m·Σ_t (a_t log a_t − a_t − a_t log Ω) is m times the logarithm of
a_t!/Ω^{a_t}, the size of an a_t-th derivative normalised by a period Ω, and `logOm = γ + log(π/v) − L′/L(1, χ_d)`
has the shape of the Chowla–Selberg formula for the logarithm of a CM period. ⟦I⟧ The factor m in front is the
"multiplicity m" of the note: one unit of log(a!/Ω^a) per step of the chain. ⟦I⟧ ASK, the sum over inert primes p
of 2 log p·Σ_i (a/p^i − w)₊, is the amount of divisibility by inert primes that such derivatives carry (the note's
item 2: D^p ≡ 0 at p inert, hence p-divisibility a/p + a/p² + … of D^a θ(0)/Ω^a), and the inequality
ASK ≤ Main + Err is "a nonzero integral object is not more divisible than it is large". ⟦I⟧ That is the sense in
which the argument descends from Stepanov: vanishing to high order at many places against a degree bound, with
inert primes in the role of points and the lattice slope inequality in the role of counting zeros of the auxiliary
polynomial. None of the last four sentences is stated in the archive; the names `DIV`, `Slopes`, `SlopeIneq`,
`HidaSetting`, `Losses` are.

The bridge from actual arithmetic objects to this record is `ChainTied`
(`F/SharpRestriction/GlobalSchurBounds/TieGlobal.lean:97`): for a family `Fm` and scale x there exist a base datum,
a chain `Dd`, and `TiePts`, `TieGlobal`, `TieLocal`, `TieArith`, `Ident`, `SizeData₂`, `ErrWindows`, `BNBounds`,
`CostWindows`, `RestSize`. `TopG` (`D/AA/CharacterBoxes/ZeroFreeAllOfTopG.lean:12`) asserts that tied families exist
for every requirement; it is the conclusion of the 60-hypothesis theorem `shape_closed_link_n_of_green`
(`D/AA/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/TopShape.lean:33`).

### 2.5 The named inputs and what each is for

Statements are quoted in `README.md` §1; here one line each and the role. The wiring (which theorem consumes
which) is read from the proof terms; the description of the role is ⟦I⟧ unless a file is cited for it.

| input | statement, in a line | where it enters | role |
|---|---|---|---|
| `GlobalTheory.GLq.Green` (`D/AVT/Definitions/NonGaloisDescent/LabelDatum.lean:108`) | cuspidal characters of GL_d(F_g) are parametrised injectively and exhaustively by irreducible polynomials of degree d, with degree ∏_{i<d}(g^i − 1) | first argument of `shape_closed_link_n_of_green` | ⟦I⟧ local representation theory at the level primes: choosing vectors of a prescribed depth-zero type in the lifts (`ESerTie`, same file :114, ties "eSer" series to label data) |
| `VWin` (`D/AA/CharacterBoxes/ExistsPageN.lean:49`) | for fields E cut out of ℚ(ζ_N) by ψ, (·/q), (·/d) and the 2-power layer: Σ_l log l · Σ_{1≤e<t} length Ш(E, ℚ_l/ℤ_l(−e)) ≤ √exp(x^ε), t = ⌊x^401⌋ | `supplyOfAdm` (`HostOfField.lean:17`): gives `HostExW (3/2)` with `VVle H.E R.t √s.b` beside `EAtH` | bounds the term Σ_l `vvTerm` in `LinkN`, i.e. the part of the divisibility error that is not killed by twisting; √exp(x^ε) is negligible against b ≈ exp(x^ε) ⟦I⟧ |
| `LinkN` (`F/SharpRestriction/GlobalTheoremInputs.lean:45`) | for each lift j: etaSum ≤ dZ0·(C·(f·m·b·L² + log²x·Nc) + Σ_l vvTerm l), given the Ш's are finite | the class-predicate argument `N` of `HypsAlt`; supplied by `boundAtTwoThree_linked_of_recT` | ⟦I⟧ converts lengths of Selmer-type groups into the error term `(B0 + Nc)·x^{eDiv·ε}` of `DIV` |
| `HypsAlt … DefiniteSideCondition` (`…/ThirdPlaceSeries/Hyps.lean:22`, `…/DefiniteSideCondition.lean:25`) | a class of families of data (CM field, Hermitian spaces, lattices, levels, characters) with about sixty properties: class number formula, genus mass and volume identities, admissible twisted points and periods, divisibility rows, point counts, existence given Minkowski | `zero_free_all_of_green_v_win` (`TopPlug.lean:12`) | ⟦I⟧ everything needed to build, for each ε and each scale in a window, the chain of theta lifts and its lattices with the properties `SizeData₂` |
| `Row0b` (`D/AA/Foundations/GaloisRepresentations/TypeConditions/WeightsConjBis.lean:69`) | l-adic Galois representations for polarised regular algebraic cuspidal π on GL_a over CM fields, with local-global compatibility | `vwin_of_row` (to prove `VWin`) and the literature record | ⟦I⟧ the automorphy-lifting proof of the Ш bound, and identification of Galois parameters of the lifts |
| `RecTExists` (`D/AA/Foundations/LocalLanglands/IsRecTOfIsRec.lean:78`) | a local Langlands correspondence for GL_n over completions of number fields | `nonempty_hyps_definite_side_of_closed_bound` (argument `hL`), `boundAtTwoThree_linked_of_recT` | ⟦I⟧ the meaning of "compatibility" in `Row0b` and the parametrisation of local components of the lifts |
| `PairEx` / `EAtH.bdG` (`PairGood.lean:28`; `…/ExplicitFormulaErrorOfHostConditions.lean:144`) | good prime pairs exist; the non-kept characters are ≤ x^{1/2+eps} at x | `hostOfField`, then `core_gm` | controls `SigA` in `ch_core` (2.3) |
| `MinkDiv` (`F/SharpRestriction/DesignExistsOfChoices.lean:12`) | orders of finite subgroups of GL_n(ℚ) divide M(n) | field `hEx` of `HypsAlt` | ⟦I⟧ uniform control of torsion (stabilisers) in the lattices |

## 3. One level down on the two inputs that look least classical

### 3.1 `VWin`: the "weakening of Vandiver"

*Definition.* For a number field F, a prime l, S = the places above l, and χ the l-adic cyclotomic character of
G_S, `Sha D e` (`F/GaloisCohomology/Statement.lean:75`) is the subgroup of H¹(G_S, ℚ_l/ℤ_l(χ^{−e})) of classes
that are trivial at every place of S, and `shaLen` its length over ℤ_l (:78). This is exactly the note's item 17,
"classes in H¹(o_E[1/ℓ], ℚ_ℓ/ℤ_ℓ(−e)) that we couldn't kill by twisting". `VVle E t B`
(`ExistsPageN.lean:12`): all these are finite for 0 < e < t and Σ_{l ∈ S} log l Σ_{1≤e<t} shaLen(l, e) ≤ B for
every finite set S of primes. ⟦I⟧ For E = ℚ(ζ_l)⁺ and suitable e the vanishing of such groups is equivalent to
pieces of Vandiver's conjecture, and the groups are l-parts of even K-groups of rings of integers; the statement
asks not for vanishing but for a bound on the total log-size, summed over all l and all twists up to x^401, by a
quantity that is tiny compared with the main scale, in fields of degree about x² over ℚ.

*How it is proved, as far as the top proof terms show.*
`UpperTheory.V.HV.Core.of_four_alt`
(`D/AA/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/HVCore.lean:18`):
`VWin` follows from the literature record, `LemmaK`, and four statements `CountI`, `CountII`, `CountIII`, `CountV`;
its body also uses `FW.ferreroWashington`, a `thmBab_of_lemmaK`, an `Odd.thmBcFree_of` and `countZ X.propZ`.
The counts (`D/AA/AutomorphicVarieties/HeightAndVanishing/Counts.lean:53–69`) split the pairs (l, component ψ of
the module `V`) into cases I, II, III, V, Z of a `Host`, and each bounds the length of the ψ-component by a
polynomial `((l·N·e)^C)` (`CountShape`, :60), or, in case I, the log-weighted sum over l by `(N·t)^C`.
`LemmaK` (`…/GeneratorCountTuples/LemmaK.lean:13`): for totally complex L satisfying `HasMuQ l L`,
H²(G_S, ℤ_l(e+1)) is finite of order at most exp((2e·[L:ℚ])^C · log(2·disc L)). `PropZ` (`Counts.lean:49`): a
vanishing for the trivial character when l − 1 divides 2e. The hypotheses record `HypothesesH′`
(`…/DenseThresholdCases/AfDesc.lean:17`) adds to the literature items a weak descent (`descU`), two cyclic base
change statements (`cyc`, `cyc2`), existence of definite quaternion algebras (`quat`) and semisimplicity of real
cusp forms (`ssR`); the proof term of `vwin_of_hypotheses_H_E_alt` (`…/WindowBoundOfLiteratureLevel.lean:25`) names
`katoTwoW`, `automorphyUnramified`, `sp4In0`, `count_v_of_printed_bound_k_reduced_unitary_lift`.
⟦I⟧ So the bound is assembled prime by prime from several different sources according to the behaviour of l in the
field: Iwasawa-theoretic input (Ferrero–Washington, μ = 0), a bound on H² of K-theoretic flavour, something
attributed to Kato, automorphy lifting for unitary groups and GSp₄, and a counting argument that the exceptional
(l, ψ) are few. ⟦I⟧ This is where `Row0b` is consumed, and it is consistent with the note's footnote that the
weakening "is still pretty strong" and yields vanishing of some K-groups of ℤ. I read none of the proofs.

### 3.2 The chain: what `HypsAlt` must deliver

The abstract inequality of 2.4 needs, for each scale, real numbers satisfying `DIV`, `SlopesN`, `SlopeIneq`,
`Losses`, `Count`, and so on. The corresponding fields and definitions on the arithmetic side that I read:

- `TLiftK` (`D/AA/Foundations/GaloisRepresentations/ThetaParseval/HalfIndexLattices/TLiftK.lean:12`): for a CM
  field E, a definite Hermitian space X of dimension n and skew-Hermitian spaces W of every dimension d ≥ d₀, and
  Hecke characters χ_X, χ_W with the usual parity conditions, every automorphic representation U of the unitary
  group of X with weights satisfying d + m_W ≤ 2λ has a lift U′ on U(W) (`IsLift`). ⟦I⟧ This is existence of
  theta lifts in the stable range; in the top chain it is used to construct Galois representations
  (`galoisRepresentations_of_thetaLift`), not directly in the inequality.
- `ThetaLiftIndep` (`F/ThetaLiftIndependence/Statement.lean:167`): the theta lift of an isometry-invariant
  function on the lattices of a genus does not depend on the class representatives; `RallisHyp` (:232): the inner
  product of lifts is c·L·∏_v Z_v times the inner product; `DetChain` (:266): a determinant identity for a chain
  of m maps with eigenvalues κ·∏_j λ_j(s) on isotypic blocks. ⟦I⟧ These are the seesaw, the Rallis inner product
  formula and the multiplicativity of norms along the chain (note, items 8, 9, 12).
- `Formalism.HN.SlopeIneq` (`F/HarderNarasimhan/Statement.lean:91`): for lattices L, M in Euclidean spaces and a
  linear map φ of operator norm ≤ C, μ_min(L) − log C ≤ μ_min(range φ), μ_min(L) ≤ μ_max(M) + log C, and for
  injective φ, μ_max(L) ≤ μ_max(M) + log C. ⟦I⟧ The source of `Data.SlopeIneq` (note, item 13).
- In `HypsAlt` (`…/ThirdPlaceSeries/Hyps.lean:22–94`): `hn4` (a class number formula at each level), `hU`, `hG`
  (mass ratio under volume, genus mass), `hDivG`, `hDcPtG` (divisibility rows), `aPt0 … aAtG` (twisted point
  integrals and periods are admissible, bounded numbers of used tuples), `h30` (counting all points), `irrC`
  (injective labelling and counts of rows with density exp-small), `zL` (surjectivity of projections of lattices),
  `rRows` (the definite-side condition for every datum), `hEx` (existence of the families).
  ⟦I⟧ `hn4`, `hU`, `hG` feed `Count` (the size log T of the lifted lattices via mass formulas); `hDivG`, `hDcPtG`
  with `LinkN` feed `DIV`; the admissibility fields feed `Slopes`/`SlopesN`; `irrC` and `h30` feed `Losses` and
  the count of classes. I did not verify any of these attributions against the proof of
  `shape_closed_link_n_of_green`; they are matched by name and shape only.

What I cannot give is the definition of the lattices N, M, CC themselves: they live in `D7`
(`F/LocalRingCardinality/RhoDetPrimeEqMuTildeMulChiPow.lean:76`) and `Rows.Data`, which I did not read.

## 4. The note's account beside the code

**Where they agree, with the code giving the precise form.**
1. *The sum.* Note item 5: Σ_{n≤X} Λ(n)(X/n − 1)₊ − X log X + (1+γ)X. Code: `Gz`, `Gchi` (1.1), identical.
2. *One-sided bound gives zero-freeness.* Note item 6: a sign condition "gives > 1 − η". Code: 1.2, an upper bound
   y^θ gives zero-freeness right of θ. ⟦I⟧ The note phrases it through positivity of Weil's functional W on a test
   function; the code never mentions W and uses Landau's method directly.
3. *Chain of length √X.* Note: "length of chain of theta lifts, in view of each mimicking multiplicity, was √X".
   Code: x^{1/2−ε} ≤ m ≤ x^{1/2+ε/2} in `SizeWindows`/`RestSize`/`ch_core`, and the balance of 2.2.
4. *Multiplicity from iterated lifts.* Note items 8, 10. Code: the factor m in `DIV` and the sum over j ≤ m in
   `gapA`; `chainOp`, `DetChain` in `F/ThetaLiftIndependence/Statement.lean`. ⟦I⟧ as to the identification.
5. *Divisibility at inert primes of a CM field.* Note item 2. Code: ASK is a sum over primes inert in the quadratic
   field of `chC`, d ≡ 3 mod 4 (`BFrame.d_mod`), with weights (a/p^i − w)₊. ⟦I⟧ as to the identification.
6. *Chowla–Selberg, Weyl, Siegel mass* (item 9): `logOm`, `FdegWeyl`, `SiegelMassRatioThm`, fields `hn4`, `hG`.
7. *Slope inequality* (item 13): `Data.SlopeIneq`, `HN.SlopeIneq`.
8. *Iwasawa tower, Behrend* (items 11, 19): the host field contains a layer of the 2-adic cyclotomic tower with
   2^e ≈ x^{2+8ε} (`PageN`, `ExistsPageN.lean:39`; `IsChiField` :19), and `F/BehrendSets/Statement.lean` builds
   sets without three-term linear relations inside (ℤ/2^{s+2})ˣ/±1. ⟦I⟧ The thick set T2 of 2.2 is presumably
   such a set, and the tower is what supplies a group of order x² to average over, as an extension of constants
   does for Stepanov; I did not trace T2 to `BehrendSets`.
9. *Twisting, extra averaging* (items 14, 15): `PairGood`, `WinPair`, the biased translates TT (`CharsA`),
   `ChebyshevWeightedAverageOverJacobiFamily` (`F/WideWeightTheorem/Statement.lean:57`).
10. *Weakening of Vandiver* (item 17): `VWin`, 3.1.

**What the code says that the note does not.**
- The inequality is needed, and obtained, only on windows [Y, Y^{3/2}] of scales, and the Landau lemma is proved
  in a windowed form for that reason.
- The argument at scale x works in a field of conductor about exp(x^{ε/5}) and reads most Frobenius classes at
  scales beyond exp(x^{ε/3}), where classical zero-free regions suffice; only a proportion x^{−ε} of classes is
  read at scale x.
- A Riemann-hypothesis-quality bound at the point x for all the twisted characters is an input (`PairGood.bounds`),
  to be met by choosing the twist.
- A possible exceptional real character is carried along with weight 1 (`psK`).
- Explicit numerology: ε < 1/52, t = ⌊x^401⌋, q ≡ 3 (8), d ≡ 7 (16), group order x^{2+8ε}, k ≈ x^{9/2+10ε}.
- Green's cuspidal characters and Minkowski's theorem are inputs; the Galois representations of `Row0b` and local
  Langlands for GL_n are proved in the archive rather than cited.
- The archimedean and automorphic theory the note calls "natively automorphic" is, in the final statement, entirely
  hidden behind real numbers: `MeanBoundSecondForm` is an inequality between finitely many reals.

**What I cannot connect.**
- "Stepanov determinant" (items 1, 4, 7 as determinants): no determinant appears in the statements of section 2;
  the slope method has replaced it, or it is inside `D7`. ⟦I⟧
- qN = M^k + R, the path quadric and the sixfold cover of GL₅ (item 3); the relative trace formula and Poincaré
  series (item 16); "stop at 2/3 a priori" (item 14). The archive has Poincaré-series and GL₅ modules (README §3)
  but I could not place them in the chain above.
- Why the weights of the kept characters must be 1/(3o+1), and what `o` (the index of A0 in A) measures.
- What the "bootstrap" of the note's item 4 refers to; the mean-square proof of `PairEx` (2.3) is my only
  candidate and I did not read it.

## 5. Ten statements to read first

1. `Deduction.zeroFree_of_rpow_window`, `D/AA/DedekindLFunctions/LandauTheorems/ZeroFreeOfRpowWindow.lean:11`,
   with the definitions in `D/AA/DedekindLFunctions/CharFamily.lean:10–41`. The analytic exit.
2. `PoleData` and `landau_window_key`, `D/AA/DedekindLFunctions/LandauZeroFreeCriterion.lean:15` and
   `…/LandauTheorems/landauWindow.lean:40`. The one-sided-to-absolute step and the windows; 170 lines in all.
3. `AskMainBalance` with `ArithData`, `GPsi`, `ASK`, `MAIN`, `Formalism/SizeWindowBrackets/
   FirstPrimeNeSecondPrime.lean:38–106`. The exact identity between the inert-prime sum and the character sums.
4. `GrowthInequalityForm`, `SizeWindows`, `GrowthSizeBound`,
   `Formalism/SizeWindowBrackets/GrowthBoundGivesRiemannHypothesis.lean:99, 109, 119`. Where √x is.
5. `Data.MeanBoundSecondForm` with `DIV`, `SlopesN`, `SlopeIneq`, `Losses`,
   `Formalism/RankGapBounds/MeanBoundSecondForm.lean:118–187`. The whole mechanism as an inequality between reals;
   the file imports only Mathlib.
6. `Deduction.ch_core`, `D/AA/DedekindLFunctions/LandauTheorems/ChCore.lean:343`, with `GmA`, `SigA`, `CharsA`,
   `D/AA/DedekindLFunctions/SplitInertia.lean:30–62`. The inequality actually used, with its remainder.
7. `PairGood`, `PairEx`, `D/AA/CharacterBoxes/PairGood.lean:18, 28`, and `EAtH`,
   `Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/ExplicitFormulaErrorOfHostConditions.lean:144`.
   The square-root input for the twisted characters. Read the proof of `PairEx` before anything deeper.
8. `VVle`, `VWinAt`, `D/AA/CharacterBoxes/ExistsPageN.lean:12–49`, with `Sha`,
   `Formalism/GaloisCohomology/Statement.lean:54–78`, and `LinkN`,
   `Formalism/SharpRestriction/GlobalTheoremInputs.lean:45`. The Vandiver-type input and where it is spent.
9. `ChainTied`, `Formalism/SharpRestriction/GlobalSchurBounds/TieGlobal.lean:97`, and `HypsAlt`,
   `D/AA/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/Hyps.lean:22`. What the arithmetic must produce.
10. `Row0b` and `PropsB`, `D/AA/Foundations/GaloisRepresentations/TypeConditions/WeightsConjBis.lean:54–73`, with
    `OpenLiteratureStatements`, `…/ThirdPlaceSeries/EveryCharacterOfLiteratureOfVWin.lean:215`. The largest
    borrowed theorem and the ledger that shows it was first assumed and then proved in the archive.

## 6. What this exposition rests on

Read in full: the proofs of `lemmaL`, `landau_window`, `landau_window_key` (about 200 lines), and every statement
and definition cited with a line number. Not read: `poleData`, `landau_tails`, `ch_core`'s proof (I read its
statement and first lines), `ch_top`'s proof, `core_gm` beyond its statement and the lines calling `ch_core`,
`pairEx` beyond its first twenty lines, `hostOfField`, anything below `of_four_alt`, the definitions of `D7` and of the lattices. Every sentence
marked ⟦I⟧ could be wrong without any statement in the archive being wrong. Lookups were made with `show.py` and
the index of `README.md` §7.

---

# Third pass: the twists, the skeleton of `ch_core`, the lattices, and where to look hardest

Same convention: **⟦I⟧** marks my inference; unmarked sentences paraphrase statements at the cited lines.
Read in full for this part: `pair_exists` and `pairEx` (`D/AA/MeanSquareBounds/PairExists.lean`, `pairEx.lean`),
the definitions in `…/PrimeSetTwoBounds.lean`, `ch_top` (`LT/ChTop.lean`), the statements of every lemma in
`LT/ChCore.lean`, `TieGlobal.lean:1–96`, `F/LocalRingCardinality/DataArith.lean:61–197`,
`F/HarderNarasimhan/StatementPl.lean`, and the definitions of `F/LocalRingCardinality/DataParams₂.lean:76–274`.
Read as statements only: `pair_share`, `bad_share`, `count_bad`, `meanSqK`, `meanSq_abs`, `box_of_S`, `g_integral`.

## 7. How the square-root bound for every nontrivial twist is obtained

All in `D/AA/MeanSquareBounds/` (35 files, 4,301 lines), namespace `QH`.

**What is to be shown.** `Box Q C τ Y X ψ` (`PrimeSetTwoBounds.lean:35`): ψ ≠ 1, conductor ≤ Q, `ZeroFreeBox Q ψ`,
|L′/L(1, ψ)| ≤ C log Y, and ‖Gchi ψ y‖ ≤ y^{1/2+τ} for all y in [Y, X]. `GoodQ N₀ C τ Y X z q` (:48): every
primitive character induced by ξ·(·/q), ξ mod N₀, has `Box` with Q = N₀·e^z. `GoodD` (:51): the same for
ξ·(·/q)^a·(·/d), a ≤ 1, with Q = N₀·e^{z+z′}. `PairGood` is these two together (`pairEx`, `pairEx.lean:112`,
through `pairEx_box`, :17).

**What is averaged over what.** The average is over the prime modulus of the twisting Jacobi symbol, with the
base character ξ and the scale y fixed. `pair_share` (`PairShare.lean:26`): for every η > 0 and Y large, a subset
G₁ of the primes q ≡ 3 mod 8 up to exp(Y^{ε/5}) (`primePairSetFirst`, :41) of proportion ≥ 1 − η consists of
`GoodQ` primes, and for each such q a proportion ≥ 1 − η of the primes d ≡ 7 mod 16 in
(exp(z′/2), exp(z′)], with d + 1 divisible by an auxiliary modulus `oddM z q` (`primeSetTwoBounds`, :45), is
`GoodD`. It is proved from two stages (`stage1`, `stage2`), first q, then d given q. `pair_exists`
(`PairExists.lean:9`) takes η = 1/2 and picks one element of each set; nothing more.

**The statement that carries it.** `S Z y q κ = Σ_{n ≤ Z} c_N(y, n) κ(n) (n/q)` (:13) is the truncation at
Z = (Y^K)^400 of the twisted sum. `MeanSq C Z P A` (:26): for every y in A and every κ with |κ| ≤ 1,

  Σ_{q ∈ P} ‖S Z y q κ‖² ≤ C · y · log y · |P|.

`meanSqK` (`meanSqK.lean:51`) proves `MeanSq` on [Y, Y^K] for P = the primes ≡ a₀ mod m₀ up to U, when
`admitted ε Y U m₀ a₀` (:18): 8 ∣ m₀, Y^{ε/6} ≤ log U ≤ Y^{ε/5}·log²Y, and (1/4)·log²Y·log m₀ ≤ log U.
Under it is `meanSq_abs` (`MeanSqAbs.lean:8`), a pure large-sieve-type inequality for real characters: if every
q in P is a prime ≡ a₀ mod m₀ with **q > ⌊Z⌋²**, and for every odd squarefree s ≤ ⌊Z⌋² prime to m₀, with at most
one exception `nstar`, |Σ_{q ∈ P} (q/s)| ≤ η|P|, then Σ_{q∈P} ‖S‖² ≤ (diagonal terms + η·(Σ_n c_N(y,n))²)·|P|.
⟦I⟧ Expanding the square gives Σ_{n,n′} c c′ κ κ̄ · Σ_q (nn′/q); the pairs with nn′ a square are the diagonal, and
for the others quadratic reciprocity turns (nn′/q) into (q/s) with s the squarefree part of nn′, s ≤ Z².

Then `bad_share` (`BadShare.lean:251`): given `MeanSq` on [Y, X], the set B of q in P for which **some** y in
[Y, X] has ‖S Z y q κ‖ > y^{1/2+τ}/2 satisfies |B| ≤ η|P| once Y is large; the proof sums a geometric series with
ratio 2^{−τ} over dyadic ranges of y (first lines read). And `box_of_S` (`BoxOfS.lean:28`): if χ(n) = κ(n)(n/q),
χ has `GoodC Q χ` with Y^{ε/6} ≤ log Q ≤ Y^{ε/4}, and ‖S((Y^K)^400, y, q, κ)‖ ≤ y^{1/2+τ}/2 on [Y, Y^K], then
`Box Q C τ Y (Y^K) χ`; it uses `kappaC` (the bound for L′/L(1, χ)) and `tailK` (the part n > Z).
`g_integral` (`GIntegral.lean:229`) is the identity G0 χ y = −y ∫_y^∞ ψ₀(χ, u) u^{−2} du.
The zero-free boxes come from `count_bad` (`CountBad.lean:9`): the number of primes q for which some primitive ψ
of modulus f·q ≤ Q, f ≤ F < q, fails `ZeroFreeBox Q` is at most C·Q^{1/4}; `ZeroBox`
(`D/AA/CharacterBoxes/PairGood.lean:12`) is "no zero with Re s > 1 − 1/400 and |Im s| ≤ Q".

⟦I⟧ So the square-root bound is not a statement about zeros of the twisted L-functions near the critical line. It
is a statement about the sum of Λ(n)χ(n) over n ≤ Y^{400K}, a range that is minute compared with the conductor
q ≈ exp(Y^{ε/5}), where the values (n/q) for varying prime q behave like independent signs; a second moment over q
and Chebyshev's inequality give it for most q, uniformly in y by the dyadic sum. ⟦I⟧ The tail n > Z is handled
not by cancellation but by the zero-free box of width 1/400: Z^{−1/400} = Y^{−K} ≤ 1/y, which is where the
exponent 400 comes from, and a zero-density count (`count_bad`, exponent 1/4) shows few q lack the box.

**Where log q ≈ Y^{ε/5} comes from.** From `admitted` and `Rows` (:55: z/2 < log q ≤ z with z = Y^{ε/5}; for d,
z′ between Y^{ε/5}·log²Y and K² times that).
⟦I⟧ The lower constraint is forced twice by `meanSq_abs`: q must exceed Z² = Y^{800K}, and the primes up to U must
be equidistributed in the classes of every modulus s ≤ Z², which is unconditional only when s is at most a power
of log U (the Siegel–Walfisz range, with its one exceptional modulus, here `nstar`); so log U must be a positive
power of Y. ⟦I⟧ The upper constraint is `box_of_S`'s log Q ≤ Y^{ε/4} and the thin scales: the conductor must stay
so small that at y ≥ exp(x^{ε/3}) the classical zero-free region already gives ‖G_θ(y)‖ ≤ y·exp(−c·x^{ε/8})
(`ThinH`, `PairGood.lean:36`, asks log(conductor) ≤ 2x^{ε/5}·log²x). ⟦I⟧ ε/5 sits between ε/6 and ε/4 < ε/3 for
exactly these two reasons, and the windows [Y, Y^A] are the ranges of y over which one twist can be good.

## 8. The proof skeleton of `ch_core` as a dependency list

From the statements in `LT/ChCore.lean`, `LT/ChBalance.lean`, `LT/ChTop.lean`,
`D/AA/PrimitiveCosets/CoreGm.lean`. One line each; the order is the order of use.

1. `ch_balance` (`ChBalance.lean:200`): the proved form of `AskMainBalance` under `HostFactsS`: ASK − MAIN = `De`.
2. `askExp`, `lunram`, `lsplit`, `ld` (`ChBalance.lean:55–122`): the pieces of 1, for unramified, split-ramified
   primes and the prime d.
3. `lipschitz_weight_all`: `LipW`, the character-sum side is Lipschitz in the cutoff w.
4. `th_le` (`ChCore.lean:75`): the thick part `Th` (sum over T2-translates at the common scale A/b) is at most
   Re `De` plus 2·f·(3(x+1)(η+1) + (x+1)·b·θ), using thick/thin sizes and `ThinScales`.
5. `sum_A`, `sum_Th` (`:28`, `:56`): summing `Th` over u0 in the subgroup A0 keeps exactly the characters
   trivial on A0 (`PsiA A0`).
6. `core` (`:283`): if gapA(u0) ≤ Err for all u0 in A0 and |TT|·Y ≤ Σ_t Re Σ_{ψ ∈ PsiA A0} ψ(e1 t)·GPsi ψ (a_t/b),
   then |TT|·m·b·(δ₂/2)·Y ≤ Err + 2|TT|·m·b/x. Steps 1–5 assembled; `CostWindows` absorbs the thin terms.
7. `derivative_integral_all`: `DerivInt`, a bound for the variation of GPsi between two arguments.
8. `move` (`:154`): ‖GPsi ψ y − GPsi ψ x‖ ≤ log(x+1) + Cd + ‖ell ψ‖ for |y − x| ≤ 1.
9. `triv` (`:167`): the trivial bound ‖GPsi ψ x‖ ≤ x(log x + Cd + ‖ell ψ‖).
10. `one_char` (`:202`): for each ψ in `PsiA A0`, |TT|·(vv(ψ) − R) ≤ Σ_t Re ψ(e1 t)·GPsi ψ (y_t); for ψ in Kp it
    uses the bias |Σ_t ψ(t) − c|TT|| ≤ ρ|TT|, for ψ outside Kp only 8 and the norm.
11. `sum_vv` (`:187`): Σ_ψ vv(ψ) is `GmA` minus `SigA`.
12. `proposition_size_bound`: the proved `GrowthSizeBound` of 2.2; turns 6 with Y = GmA − SigA − R into
    GmA ≤ x^{1/2+(C+3)ε} + SigA.
13. `ch_core` (`:343`): 6, 10, 11, 12 with the constants fixed.
14. `ch_top_main_eq` (`ChTop.lean:11`): under `IdentU`, the chain's `Main u` equals Σ_t Σ_j Re MAIN.
15. `each_unit_bound_statement`: the per-class form of `MeanBoundSecondForm`: from the eleven conjuncts of
    `SizeData₂`, `Dd.ASK u − Dd.Main u ≤ ErrX5at`.
16. `errX5at_le`: under `ErrWindows` and `LargeX`, ErrX5at ≤ x^{CErr·ε}·`ErrText`.
17. `ch_top` (`ChTop.lean:37`): 14–16 and `BNBoundsU` give gapA(tr u) ≤ x^{CErr·ε}·errorBracketSizeWindows.
18. `charsA`, `gmA_eq`, `sigA_le` (`D/AA/PrimitiveCosets/`): from `EAtH`, the hypothesis `CharsA`, the identity
    GmA = `Λ.Gm x`, and SigA ≤ (number of characters)·x^{1/2+eps} from `bdG`.
19. `core_gm` (`CoreGm.lean:12`): 13, 17, 18.
20. `windowInequality_of_artinInputs`, `tiedCore_of_chainTied`
    (`D/AA/PrimitiveCosets/WindowInequalityOfArtinInputs.lean:17`, `LevelGmLeOnFamilyScales.lean:13`): 19 for
    every scale of a window of a tied family; then the Landau lemma.

⟦I⟧ Items 1–13 are finite Fourier analysis and bookkeeping of sizes; nothing in them is specific to automorphic
forms. All of the arithmetic is in item 15's hypotheses.
⟦I⟧ The one-line descriptions of items 3, 7, 12 and 18 are taken from the names and from how the proofs I read
use them, not from their statements, which I did not open.

## 9. The lattices, and where "divisibility ≤ size" is an inequality between a covolume and a norm

**The lattices.** `HLat K` (`F/LocalRingCardinality/DataArith.lean:61`): a K-vector space V with a basis b, a
matrix X_v at each infinite place of K (a Hermitian frame), and an 𝓞_K-submodule L of V. Its `mu`, `muMax`,
`muMin` (:84–88) are `Formalism.HN.muDef` etc., and `lcv = (2/[K:ℚ])·log ht` (:90). In
`F/HarderNarasimhan/StatementPl.lean`: `ht b X L = 2^{n·rk}·|disc K|^{−rk/2}·covol(L)` (:29, n the number of
infinite places, covolume in the Euclidean structure given by the frames), `muDef = 2·slope − log 2 +
log|disc K|/[K:ℚ]` (:64), and `bridge_hn_mu` (`DataArith.lean:106`) records mu = −lcv/rank.
So a slope is minus a normalised log-covolume.

`DivData K Words` (`DataArith.lean:139`): one lattice `RR`, a lattice `Nu u` for each word u, K-linear maps
`Bk u : (Nu u).V → Dual(RR.V)`, heights `h u`, and constants. `cc` (:168) is the dual lattice of RR. The field
`div : DivData what₂.LL what₂.Word` of `D7` is this, over a number field `what₂.LL`; `TieLocal`
(`F/SharpRestriction/GlobalSchurBounds/TieGlobal.lean`) sets, for the abstract chain of 2.4,

  muN = (div.Nu u).mu, muM = ((fm u).lat 0).mu, muCC = div.RR.muDual, muMinCC = div.RR.muMinDual,
  d = rank of Nu u, h = div.h u, T = (mem u).A.T, Ga = (L).Ga, Fo = (L).Fo.

Three conditions connect them: `OneMapIntoCC` (:180): **Bk u maps the lattice of Nu u into cc**; `HBound` (:182):
`htMap(Bk u) ≤ h u`, where `htMap` (`StatementPl.lean:60`) is the mean over infinite places of the log of the
squared operator norm; and `bridge_ccb_dual` (:114): mapping into the dual lattice is the same as the pairing
B(φ, F) being 𝓞_K-valued on N × A. `D7` also carries `jN u : (Nu u).V → Mu u` and `jEE : RR.V → EE`
(`F/LocalRingCardinality/RhoDetPrimeEqMuTildeMulChiPow.lean`, fields `jN`, `jEE`), and `BesselId`
(`F/SharpRestriction/GlobalTheoremInputs.lean`) says the bilinear form `Bu u φ F` is a nonzero multiple of a form
`besS u`.
⟦I⟧ So RR is a lattice of "rows" (forms F on the definite side), Nu u a lattice of forms φ in the u-th lift, Bk u
the period pairing between them (a Bessel period by `BesselId`), `OneMapIntoCC` its integrality, h u the logarithm
of its archimedean size. The lattice M = `(fm u).lat 0` is a reference lattice of the same space, and Nu differs
from it by local factors at finite places.

**The statement that says "covolume against norm".** `Formalism.HN.SizeIneq` (`StatementPl.lean:121`): for a
totally complex K, a K-linear φ : V → W, lattices A ⊂ V, B ⊂ W with φ(A) ⊂ B and φ(A) ≠ 0,

  leastSize(B) / largestSize(A) ≤ (∏_v ‖φ‖_v)^{1/n},

where `size L = ht(L)^{1/(2·n·rk L)}` (:33), `leastSize B` is the infimum of sizes of nonzero sublattices of B and
`largestSize A` the supremum of sizes of quotients of A by saturated sublattices. Its logarithmic form is
`SlopeIneqMean` (:148): muMin(A) − htMap(φ) ≤ muMin(φ(A)), muMin(A) ≤ muMax(B) + htMap(φ), and for injective φ
muMax(A) ≤ muMax(B) + htMap(φ). The abstract `Data.SlopeIneq` of 2.4 is this applied to the Bk u on the Nu u with
target cc (`F/MeanHeightDescent/` and `F/CorankShare/` hold intermediate forms; names only).

**Where the inert primes are.** In `SizeData₂ D` (`F/LocalRingCardinality/DataParams₂.lean:76`): for each lift
j ≤ m and each finite place w of LL there are reals `gain j w`, `F j w`, `E u j w`, `tau w`, `io w`; the field
`not_inert` (:110) says gain, tau and io vanish unless the residue characteristic of w is in the inert class (or
is a "signal" prime); `gain_g` says gains vanish at the two level primes. With
`sz w y = 2·lw(w)·e_w·y` (:205), the local log-norm weight,

  Ga = Σ_w sz w (Σ_{j ≤ m} gainD j w − tau w),  Fo = Σ_j Σ_w sz w (F j w),  Ee u = Σ_j Σ_w sz w (E u j w)

(:218–222), and `QuotientSlopeBoundsWith` (`SWB/QuotientSlopeBoundsWith.lean:19`) is
muM + Ga + Fo − Ee − Lo ≤ muN. The prime sum itself is there too: `vonMangoldtClassSum j t p =
Σ_{i odd} max(0, a_t/p^i − wPart j t p i)` (:240), and `MAIN u = Σ_t (m·(phF(a_t) − a_t·logOm) − a_t·log T_u)`
(:232), which is the right side of `DIV`. The heights a_t are integers `aT t` tied by `top_u` (:85) to the first
entry of a parameter `(hc τ).u` shifted by (k − 1)/2.
⟦I⟧ So "divisibility at inert primes" is, formally: the lattice Nu u is larger than the reference lattice M at
the inert places by local exponents `gain j w`, one family per lift, so its covolume is smaller and its slope
larger by Ga; "size" is the upper bound `DIV` for the slope of cc plus the height; and the comparison is
`SizeIneq` for the integral period map Nu u → cc. ⟦I⟧ The a_t are archimedean weights (Harish-Chandra parameters
of a group of rank k, hence the shift (k−1)/2), which is why a_t! and Ω^{a_t} appear in the size. ⟦I⟧ The prime
sum ASK enters only through `Losses` (mean of ASK − Ga ≤ LoP): the gains are at least the inert-prime sum.

What I still cannot give: the definition of the spaces `Mu u`, `EE`, of `NuLat`, and the construction of
`gain`. Records with `gain := …` are built in `F/SharpRestriction/InertJacobiLevels/SizeDataAt.lean` and
`F/LocalRingCardinality/SpanPowerMembership/SizeData₂.lean` (found by search, not read).

## 10. Updated: what I cannot connect to the note, and where I would look hardest

**Connected since the second pass.** "Kill via twisting", "pigeonhole/Turán over twists" and the windows:
section 7. The slope inequality as covolume against operator norm: `SizeIneq`. Multiplicity m: the sum over
`lifts D = {1, …, m}` in Ga, Fo, Ee, and the factor m in `MAIN u`.

**Still not connected.**
1. A Stepanov *determinant* (items 1, 4, 7): the comparison in the code is a slope inequality for a map of
   lattices, with `DetChain` and Gram determinants appearing only in auxiliary packages. ⟦I⟧ A slope inequality is
   the determinant argument in other clothes, but no statement says so.
2. qN = M^k + R, the path quadric, the sixfold cover of GL₅ (item 3). ⟦I⟧ Probably the heuristic stage only.
3. Positivity of Weil's functional W (items 4, 6, 7): replaced by the Landau lemma; no W in the archive.
4. The relative trace formula and Poincaré series (item 16), and "approximate orthogonality of the columns":
   `PoincareSeriesHypotheses`, `F/LocalToGlobal/Columns/` exist; ⟦I⟧ they would belong to the proof of
   `SlopesN`/`Count`, which I did not open.
5. "Stop at 2/3 a priori" (item 14): no 2/3 found; ⟦I⟧ with one error term only, the balance of 2.2 would give
   a worse exponent, and 2/3 may be such an intermediate stage.
6. The "bootstrap" (item 4): nothing in sections 1, 2, 7 is inductive in x or in the conductor.
7. Behrend sets to the thick set T2 (item 19): `ThickSet` exists, the wiring to `host.T2` not traced.
8. The weight 1/(3o+1) and the index o.

**Where I would look hardest, as a referee with a week.** The transfer inequality `Losses`
(`F/RankGapBounds/MeanBoundSecondForm.lean:148`; in the arithmetic, `LossBounds` and the construction of `gain`
and `NuLat` in `F/SharpRestriction/InertJacobiLevels/SizeDataAt.lean`), together with the last clause of `Ident`
(`SWB/SChain.lean:31`).
Reasons, all read off the statements: (a) in `MeanBoundSecondForm` the prime sum ASK occurs in exactly one
hypothesis, `Losses`; every other hypothesis is about lattices and real parameters only. The whole passage from
"the lift is divisible" to "a sum over inert primes is bounded" is that one inequality. (b) `gain` is a *field*
of `SizeData₂`, a family of real numbers constrained by the other fields; it is not defined from the lattices.
What "the divisibility of the m-fold lift at w" means is therefore fixed only by the hypotheses that tie `gain`
to `NuLat` on one side (`QuotientSlopeBoundsWith`, `NprimeMuR`) and to the prime sum on the other (`Losses`), and
a reader must check that the object for which integrality (`OneMapIntoCC`) and the height bound (`HBound`) hold
is the same lattice whose slope receives the gain: `SizeData₂.NuH` (:236) replaces the lattice of `div.Nu u` by
`NuLat u`, so there are two lattices per word. (c) The cutoffs w(u0, j, ·) are part of the data as well; `Losses`
is useful only if the same cutoffs are ≈ b on a proportion δ₂ ≥ x^{−ε} of classes (`SizesA`), and the gains are
dropped at a set of primes `drop` (:113, `gainD` :212). (d) It is an inequality in the mean over u0, with an
allowed loss `LoP = cLoss·|TT|·m·b·x^{eLoss·ε}`, of the same shape as the main term |TT|·m·b·δ₂·Gz(x)/2 and
smaller only by the factor x^{1/2−O(ε)}.
⟦I⟧ In a paper this is the lemma "the m-th lift is divisible by p^{Σ_i (a/p^i − w)₊} at inert p, uniformly in the
class", the note's items 2 and 10, and it is where I would expect the statement actually proved to be for a
slightly different lattice, cutoff or set of primes than the one a reader has in mind. In a checked development
such a mismatch cannot make the final theorem false; it would show up as this statement being about less than
its name, with the difference paid for elsewhere. I did not read its proof and I am not saying there is one.
