/-
**One returning class: the quasi-stationary law with λ > 0 is unique**, and a kernel-checkable certificate for it
on a skin chain.

`qsd_exists_unique` (`ChainPerron.lean`) needs every state outside the class to die surely in one step; the skin
chains are not like that (on the thin wrapped face at d = 4, 2,665 living states lie outside the class of the
top eigenvalue, many of them several steps from death). Here the abstract statement for the shape they have:

  `OneClass cl dn r`  the states with `cl` form one irreducible class C; a transition out of C goes to a state
                      with `dn` ("downstream"); a downstream state only goes to downstream states, never into C;
                      outside C every transition lowers the rank r (so no state outside C returns to itself).
                      The other states outside C ("upstream") may lead into C.
  `OneClass.qsd_unique`  then any two quasi-stationary laws with λ > 0 are equal (and have the same λ). Proof: a
                      law with λ > 0 vanishes on the upstream states (look at the one of highest rank that it
                      charges: nothing it charges can lead there); it charges C; restricted to C it is a left
                      eigenvector of the irreducible block, so Perron's uniqueness fixes it on C up to a factor c
                      (`left_eigen_unique`); on the downstream states it is then fixed by the eigen-equation, by
                      descending rank; the total mass makes c = 1.
  `OneClass.dominant` with a state of C that returns to itself in one step: the dominant law has λ > 0, is the only
                      law with λ > 0, and is positive on C.

For a skin chain killed on entering `kl` (`SkinKill.lean`), `Data.oneOK` checks, by the tables, every pair (x, ω)
(the conditions on cl, dn and r for y = next x ω whenever x and y are living) and a spanning in-tree and out-tree
of C at a root u (each state of C has a coin pattern that leads to a state of C closer to u, and a state of C
closer to u that leads to it): `Data.oneClass_of` turns the check into `OneClass`.
-/
import GumpMath.SkinKillCert
import GumpMath.ChainInst

set_option linter.unusedSectionVars false

namespace Gump
namespace Chain
namespace KilledChain
open Finset Matrix

variable {σ : Type*} [Fintype σ] [DecidableEq σ]

/-- A killed chain with one returning class C (`cl`), downstream states `dn` and a rank r decreasing along every
transition outside C. -/
structure OneClass (K : KilledChain σ) (cl dn : σ → Bool) (r : σ → ℕ) : Prop where
  irr : Irreducible (K.block (fun x => cl x = true))
  out_dn : ∀ x y, cl x = true → cl y = false → 0 < K.Q x y → dn y = true
  dn_dn : ∀ x y, dn x = true → cl x = false → 0 < K.Q x y → cl y = false ∧ dn y = true
  rank : ∀ x y, cl x = false → cl y = false → 0 < K.Q x y → r y < r x

variable {K : KilledChain σ} {cl dn : σ → Bool} {r : σ → ℕ}

theorem pos_of_ne {a : ℝ} (h0 : 0 ≤ a) (h : a ≠ 0) : 0 < a := lt_of_le_of_ne h0 (Ne.symm h)

/-- A law with λ > 0 vanishes on the upstream states. -/
theorem OneClass.up_zero (h : K.OneClass cl dn r) {ν : σ → ℝ} {l : ℝ} (hν : K.IsQSD ν l) (hl : 0 < l) :
    ∀ y, cl y = false → dn y = false → ν y = 0 := by
  by_contra hc
  push Not at hc
  set S := univ.filter (fun y => cl y = false ∧ dn y = false ∧ ν y ≠ 0) with hS
  have hne : S.Nonempty := by
    obtain ⟨y, h1, h2, h3⟩ := hc
    exact ⟨y, by simp [hS, h1, h2, h3]⟩
  obtain ⟨y, hyS, hmax⟩ := exists_max_image S r hne
  simp only [hS, mem_filter, mem_univ, true_and] at hyS
  obtain ⟨hy1, hy2, hy3⟩ := hyS
  have hsum : ∑ x, ν x * K.Q x y = 0 := by
    refine sum_eq_zero fun x _ => ?_
    by_contra hx
    have hνx : ν x ≠ 0 := fun e => hx (by rw [e, zero_mul])
    have hQ : 0 < K.Q x y := pos_of_ne (K.nonneg x y) (fun e => hx (by rw [e, mul_zero]))
    cases hcx : cl x with
    | true => rw [h.out_dn x y hcx hy1 hQ] at hy2; contradiction
    | false =>
      cases hdx : dn x with
      | true => rw [(h.dn_dn x y hdx hcx hQ).2] at hy2; contradiction
      | false =>
        have := hmax x (by simp [hS, hcx, hdx, hνx])
        have := h.rank x y hcx hy1 hQ
        omega
  rw [hν.eigen y] at hsum
  exact hy3 ((mul_eq_zero.mp hsum).resolve_left hl.ne')

/-- On C the eigen-equation involves only C. -/
theorem OneClass.eigen_C (h : K.OneClass cl dn r) {ν : σ → ℝ} {l : ℝ} (hν : K.IsQSD ν l) (hl : 0 < l)
    (y : σ) (hy : cl y = true) :
    ∑ a : {x // cl x = true}, ν a * K.Q a y = l * ν y := by
  rw [← hν.eigen y, ← Finset.sum_subtype (univ.filter fun x => cl x = true) (by simp)
    (fun x => ν x * K.Q x y), ← sum_filter_add_sum_filter_not univ (fun x => cl x = true)]
  have : ∑ x ∈ univ.filter (fun x => ¬ cl x = true), ν x * K.Q x y = 0 := by
    refine sum_eq_zero fun x hx => ?_
    simp only [mem_filter, mem_univ, true_and, Bool.not_eq_true] at hx
    cases hdx : dn x with
    | false => rw [h.up_zero hν hl x hx hdx, zero_mul]
    | true =>
      by_contra hne
      have hQ : 0 < K.Q x y := pos_of_ne (K.nonneg x y) (fun e => hne (by rw [e, mul_zero]))
      rw [(h.dn_dn x y hdx hx hQ).1] at hy
      contradiction
  rw [this, add_zero]

/-- A law with λ > 0 charges C. -/
theorem OneClass.mass_C (h : K.OneClass cl dn r) {ν : σ → ℝ} {l : ℝ} (hν : K.IsQSD ν l) (hl : 0 < l) :
    0 < ∑ a : {x // cl x = true}, ν a := by
  rcases (sum_nonneg (fun a _ => hν.nonneg a) : 0 ≤ ∑ a : {x // cl x = true}, ν a).lt_or_eq with h0 | h0
  · exact h0
  exfalso
  have hC : ∀ x, cl x = true → ν x = 0 := fun x hx =>
    (sum_eq_zero_iff_of_nonneg (s := (univ : Finset {x // cl x = true})) (f := fun a : {x // cl x = true} => ν a)
      (fun a _ => hν.nonneg a)).mp h0.symm ⟨x, hx⟩ (mem_univ _)
  have hall : ∀ y, ν y = 0 := by
    by_contra hc
    push Not at hc
    set S := univ.filter (fun y => ν y ≠ 0) with hS
    have hne : S.Nonempty := by obtain ⟨y, hy⟩ := hc; exact ⟨y, by simp [hS, hy]⟩
    obtain ⟨y, hyS, hmax⟩ := exists_max_image S r hne
    simp only [hS, mem_filter, mem_univ, true_and] at hyS
    have hcy : cl y = false := by
      cases e : cl y with
      | false => rfl
      | true => exact absurd (hC y e) hyS
    have hdy : dn y = true := by
      cases e : dn y with
      | true => rfl
      | false => exact absurd (h.up_zero hν hl y hcy e) hyS
    have hsum : ∑ x, ν x * K.Q x y = 0 := by
      refine sum_eq_zero fun x _ => ?_
      by_contra hx
      have hνx : ν x ≠ 0 := fun e => hx (by rw [e, zero_mul])
      have hQ : 0 < K.Q x y := pos_of_ne (K.nonneg x y) (fun e => hx (by rw [e, mul_zero]))
      cases hcx : cl x with
      | true => exact hνx (hC x hcx)
      | false =>
        have := hmax x (by simp [hS, hνx])
        have := h.rank x y hcx hcy hQ
        omega
    rw [hν.eigen y] at hsum
    exact hyS ((mul_eq_zero.mp hsum).resolve_left hl.ne')
  have := hν.total
  simp [hall] at this

/-- **Any two quasi-stationary laws with λ > 0 are equal.** -/
theorem OneClass.qsd_unique (h : K.OneClass cl dn r) {ν ν' : σ → ℝ} {l l' : ℝ} (hν : K.IsQSD ν l)
    (hν' : K.IsQSD ν' l') (hl : 0 < l) (hl' : 0 < l') : ν = ν' ∧ l = l' := by
  set p : σ → Prop := fun x => cl x = true
  have hs := h.mass_C hν hl
  have hs' := h.mass_C hν' hl'
  set s := ∑ a : {x // cl x = true}, ν a
  set s' := ∑ a : {x // cl x = true}, ν' a
  have hNe : Nonempty {x // cl x = true} := by
    by_contra hn
    rw [not_nonempty_iff] at hn
    simp [s] at hs
  set μ : {x // cl x = true} → ℝ := fun a => ν a / s
  set μ' : {x // cl x = true} → ℝ := fun a => ν' a / s'
  have hμ : IsProb μ := ⟨fun a => div_nonneg (hν.nonneg a) hs.le, by
    simp only [μ, ← sum_div]; exact div_self hs.ne'⟩
  have hμ' : IsProb μ' := ⟨fun a => div_nonneg (hν'.nonneg a) hs'.le, by
    simp only [μ', ← sum_div]; exact div_self hs'.ne'⟩
  have he : μ ᵥ* K.block p = l • μ := by
    funext b
    simp only [Matrix.vecMul, dotProduct, block, μ, Pi.smul_apply, smul_eq_mul, div_mul_eq_mul_div]
    rw [← sum_div, h.eigen_C hν hl b b.2]
    ring
  have he' : μ' ᵥ* K.block p = l' • μ' := by
    funext b
    simp only [Matrix.vecMul, dotProduct, block, μ', Pi.smul_apply, smul_eq_mul, div_mul_eq_mul_div]
    rw [← sum_div, h.eigen_C hν' hl' b b.2]
    ring
  haveI := hNe
  obtain ⟨hll, hμμ⟩ := left_eigen_unique (A := K.block p) (fun a b => K.nonneg a b) h.irr hμ hμ' he he'
  set c := s' / s
  have hC : ∀ x, cl x = true → ν' x = c * ν x := by
    intro x hx
    have := congrFun hμμ ⟨x, hx⟩
    simp only [μ, μ'] at this
    field_simp at this
    simp only [c]
    field_simp
    linarith
  -- descending rank on the downstream states
  set M := univ.sup r
  have key : ∀ n, ∀ y, M - r y = n → ν' y = c * ν y := by
    intro n
    induction n using Nat.strong_induction_on with
    | _ n ih =>
      intro y hy
      cases hcy : cl y with
      | true => exact hC y hcy
      | false =>
        cases hdy : dn y with
        | false => rw [h.up_zero hν' hl' y hcy hdy, h.up_zero hν hl y hcy hdy, mul_zero]
        | true =>
          have e1 := hν'.eigen y
          have e2 := hν.eigen y
          have hterm : ∀ x, ν' x * K.Q x y = c * (ν x * K.Q x y) := by
            intro x
            rcases (K.nonneg x y).lt_or_eq with hQ | hQ
            · cases hcx : cl x with
              | true => rw [hC x hcx]; ring
              | false =>
                cases hdx : dn x with
                | false => rw [h.up_zero hν' hl' x hcx hdx, h.up_zero hν hl x hcx hdx]; ring
                | true =>
                  have hr := h.rank x y hcx hcy hQ
                  have hrx : r x ≤ M := le_sup (f := r) (mem_univ x)
                  rw [ih (M - r x) (by omega) x rfl]; ring
            · rw [← hQ]; ring
          rw [sum_congr rfl (fun x _ => hterm x), ← mul_sum, e2, hll] at e1
          have : l' * ν' y = l' * (c * ν y) := by linarith
          exact mul_left_cancel₀ hl'.ne' this
  have hall : ∀ y, ν' y = c * ν y := fun y => key _ y rfl
  have hc1 : c = 1 := by
    have t1 := hν'.total
    simp only [hall, ← mul_sum, hν.total, mul_one] at t1
    exact t1
  refine ⟨funext fun y => by rw [hall y, hc1, one_mul], hll⟩

/-- **The dominant law is the only one with λ > 0**, when some state of C returns to itself in one step; it is
positive on C. -/
theorem OneClass.dominant [Nonempty σ] (h : K.OneClass cl dn r) (u : σ) (hu : cl u = true) (huu : 0 < K.Q u u) :
    ∃ μ lam, K.IsDominantQSD μ lam ∧ 0 < lam ∧ (∀ x, cl x = true → 0 < μ x) ∧
      ∀ ν l, K.IsQSD ν l → 0 < l → ν = μ ∧ l = lam := by
  obtain ⟨μ, lam, hd⟩ := K.exists_qsd
  have hlam : 0 < lam := lt_of_lt_of_le huu (hd.diag u)
  refine ⟨μ, lam, hd, hlam, ?_, fun ν l hν hl => (h.qsd_unique hν hd.qsd hl hlam)⟩
  -- positivity on C: the restriction is a left eigenvector of the irreducible block
  intro x hx
  have hs := h.mass_C hd.qsd hlam
  have hNe : Nonempty {x // cl x = true} := ⟨⟨u, hu⟩⟩
  set w : {x // cl x = true} → ℝ := fun a => μ a
  have he : w ᵥ* K.block (fun x => cl x = true) = lam • w := by
    funext b
    simp only [Matrix.vecMul, dotProduct, block, w, Pi.smul_apply, smul_eq_mul]
    exact h.eigen_C hd.qsd hlam b b.2
  have hpos : ∃ a, 0 < w a := by
    by_contra hn
    push Not at hn
    have : ∑ a : {x // cl x = true}, μ a ≤ 0 := sum_nonpos fun a _ => hn a
    linarith
  exact left_eigen_pos (A := K.block (fun x => cl x = true)) (fun a b => K.nonneg a b) h.irr
    (fun a => hd.qsd.nonneg a) hpos he ⟨x, hx⟩

/-- Irreducibility of a block from paths to and from one state. -/
theorem irreducible_of_root (K : KilledChain σ) (p : σ → Prop) [DecidablePred p] (u : {x // p x})
    (hto : ∀ a, ∃ k, 0 < (K.block p ^ k) a u) (hfrom : ∀ b, ∃ k, 0 < (K.block p ^ k) u b) :
    Irreducible (K.block p) := by
  intro a b
  obtain ⟨k1, h1⟩ := hto a
  obtain ⟨k2, h2⟩ := hfrom b
  refine ⟨k1 + k2, ?_⟩
  rw [pow_add, Matrix.mul_apply]
  exact lt_of_lt_of_le (mul_pos h1 h2)
    (single_le_sum (f := fun w => (K.block p ^ k1) a w * (K.block p ^ k2) w b)
      (fun w _ => mul_nonneg (pow_entry_nonneg (A := K.block p) (fun a b => K.nonneg a b) k1 _ _)
        (pow_entry_nonneg (A := K.block p) (fun a b => K.nonneg a b) k2 _ _)) (mem_univ u))

theorem pow_pos_step_left (K : KilledChain σ) (p : σ → Prop) [DecidablePred p] {a b c : {x // p x}} {k : ℕ}
    (hab : 0 < K.block p a b) (hbc : 0 < (K.block p ^ k) b c) : 0 < (K.block p ^ (k + 1)) a c := by
  rw [pow_succ', Matrix.mul_apply]
  exact lt_of_lt_of_le (mul_pos hab hbc)
    (single_le_sum (f := fun w => K.block p a w * (K.block p ^ k) w c)
      (fun w _ => mul_nonneg (K.nonneg _ _) (pow_entry_nonneg (A := K.block p) (fun a b => K.nonneg a b) k _ _))
      (mem_univ b))

theorem pow_pos_step_right (K : KilledChain σ) (p : σ → Prop) [DecidablePred p] {a b c : {x // p x}} {k : ℕ}
    (hab : 0 < (K.block p ^ k) a b) (hbc : 0 < K.block p b c) : 0 < (K.block p ^ (k + 1)) a c := by
  rw [pow_succ, Matrix.mul_apply]
  exact lt_of_lt_of_le (mul_pos hab hbc)
    (single_le_sum (f := fun w => (K.block p ^ k) a w * K.block p w c)
      (fun w _ => mul_nonneg (pow_entry_nonneg (A := K.block p) (fun a b => K.nonneg a b) k _ _) (K.nonneg _ _))
      (mem_univ b))

end KilledChain
end Chain

/-! ### The certificate for a skin chain -/

namespace Skin
open Finset Gump.Chain Gump.Chain.KilledChain

namespace Data
variable (c : Data)

/-- Every coin pattern below 2^M passes the test. -/
def allW (M : ℕ) (f : ℕ → Bool) : Bool := (List.range (2 ^ M)).all f

/-- The pair conditions at the living state x: for every coin pattern with y = next x ω living, a transition out
of C goes downstream, downstream goes downstream outside C, and outside C the rank drops. -/
def pairOK (kl : ℕ → Bool) (A M : ℕ) (cl dn : ℕ → Bool) (r : ℕ → ℕ) (x : ℕ) : Bool :=
  kl x || allW M (fun ω =>
    let y := c.next A x ω
    kl y || ((!cl x || cl y || dn y) && (!dn x || cl x || (!cl y && dn y)) &&
      (cl x || cl y || Nat.blt (r y) (r x))))

/-- The tree conditions at x: if x is in C it is living, and unless x is the root it has a coin pattern `nt x`
to a state of C with smaller `dt`, and a predecessor `pr x` in C with smaller `df` and a coin pattern `nf x`
from it to x. -/
def treeOK (kl : ℕ → Bool) (A M u : ℕ) (cl : ℕ → Bool) (dt df pr nt nf : ℕ → ℕ) (x : ℕ) : Bool :=
  !cl x || (!kl x && (x == u ||
    (Nat.blt (nt x) (2 ^ M) && cl (c.next A x (nt x)) && Nat.blt (dt (c.next A x (nt x))) (dt x) &&
     Nat.blt (nf x) (2 ^ M) && Nat.blt (pr x) (2 ^ A) && cl (pr x) && (c.next A (pr x) (nf x) == x) &&
     Nat.blt (df (pr x)) (df x))))

end Data

section Cert
variable {K : Skin} (c : Data) (kl : ℕ → Bool) {q : Fin (2 ^ K.A) → Prop} [DecidablePred q]
  (C : KilledChain {x // q x}) (hQ : ∀ x y, C.Q x y = ((K.P bias x.1 y.1 : ℚ) : ℝ))
  (hkl : ∀ x : Fin (2 ^ K.A), q x ↔ kl x = false)
include hQ

theorem chainQ_pos {x y : {x // q x}} {ω : ℕ} (hω : ω < 2 ^ K.M) (hn : K.next x.1 ω = (y.1 : ℕ)) :
    0 < C.Q x y := by
  rw [hQ]
  exact_mod_cast K.P_pos_of_next bias_pos bias_lt_one hω hn

theorem chainQ_next {x y : {x // q x}} (hQp : 0 < C.Q x y) : ∃ ω < 2 ^ K.M, K.next x.1 ω = (y.1 : ℕ) := by
  have hP : K.P bias x.1 y.1 ≠ 0 := by
    intro e
    rw [hQ, e] at hQp
    simp at hQp
  rw [P] at hP
  obtain ⟨ω, hω, hne⟩ := Finset.exists_ne_zero_of_sum_ne_zero hP
  refine ⟨ω, mem_range.mp hω, ?_⟩
  by_contra hc
  exact hne (if_neg hc)

include hkl in
/-- **From the kernel checks to `OneClass`** for a skin chain whose living states are those with `kl x = false`
and whose transition matrix is `P` (coins of bias 21/50) on them: the chain killed at the face's death
(`killed`, `faceChain`) and the chains of `killedBy` alike. -/
theorem Data.oneClass_of (h : c.tabOK K = true) (cl dn : ℕ → Bool) (r dt df pr nt nf : ℕ → ℕ)
    (u : {x // q x}) (hu : cl u.1 = true)
    (hpair : ∀ x < 2 ^ K.A, c.pairOK kl K.A K.M cl dn r x = true)
    (htree : ∀ x < 2 ^ K.A, c.treeOK kl K.A K.M u.1 cl dt df pr nt nf x = true) :
    C.OneClass (fun x => cl x.1) (fun x => dn x.1) (fun x => r x.1) := by
  have hnext : ∀ x ω, K.next x ω = c.next K.A x ω := c.next_eq h
  have hpair' : ∀ (x y : {x // q x}), 0 < C.Q x y →
      ((!cl x.1 || cl y.1 || dn y.1) && (!dn x.1 || cl x.1 || (!cl y.1 && dn y.1)) &&
        (cl x.1 || cl y.1 || Nat.blt (r y.1) (r x.1))) = true := by
    intro x y hQp
    obtain ⟨ω, hω, hn⟩ := chainQ_next C hQ hQp
    have hp := hpair x.1 x.1.2
    simp only [Data.pairOK, (hkl x.1).mp x.2, Bool.false_or, Data.allW, List.all_eq_true, List.mem_range] at hp
    have := hp ω hω
    rw [← hnext, hn, (hkl y.1).mp y.2, Bool.false_or] at this
    exact this
  refine ⟨?_, ?_, ?_, ?_⟩
  · set p : {x // q x} → Prop := fun x => cl x.1 = true
    have ht : ∀ x < 2 ^ K.A, cl x = true → kl x = false ∧ (x = u.1 ∨
        (nt x < 2 ^ K.M ∧ cl (c.next K.A x (nt x)) = true ∧ dt (c.next K.A x (nt x)) < dt x ∧
         nf x < 2 ^ K.M ∧ pr x < 2 ^ K.A ∧ cl (pr x) = true ∧ c.next K.A (pr x) (nf x) = x ∧
         df (pr x) < df x)) := by
      intro x hx hcx
      have := htree x hx
      simp only [Data.treeOK, hcx, Bool.not_true, Bool.false_or, Bool.and_eq_true, Bool.not_eq_true',
        Bool.or_eq_true, beq_iff_eq, Nat.blt_eq, and_assoc] at this
      exact this
    set U : {x // p x} := ⟨u, hu⟩
    have hto : ∀ n, ∀ a : {x // p x}, dt a.1.1 = n → ∃ k, 0 < (C.block p ^ k) a U := by
      intro n
      induction n using Nat.strong_induction_on with
      | _ n ih =>
        intro a ha
        obtain ⟨-, hor⟩ := ht a.1.1 a.1.1.2 a.2
        rcases hor with e | ⟨h1, h2, h3, -⟩
        · refine ⟨0, ?_⟩
          have : a = U := Subtype.ext (Subtype.ext (Fin.ext e))
          rw [this, pow_zero, Matrix.one_apply_eq]; exact one_pos
        · set y := c.next K.A a.1.1 (nt a.1.1)
          have hyA : y < 2 ^ K.A := c.next_lt _ _ _
          have hyl : kl y = false := (ht y hyA h2).1
          set b : {x // p x} := ⟨⟨⟨y, hyA⟩, (hkl _).mpr hyl⟩, h2⟩
          have hab : 0 < C.block p a b := chainQ_pos C hQ (x := a.1) (y := b.1) h1 ((hnext _ _).trans rfl)
          obtain ⟨k, hk⟩ := ih _ (ha ▸ h3) b rfl
          exact ⟨k + 1, pow_pos_step_left C p hab hk⟩
    have hfrom : ∀ n, ∀ b : {x // p x}, df b.1.1 = n → ∃ k, 0 < (C.block p ^ k) U b := by
      intro n
      induction n using Nat.strong_induction_on with
      | _ n ih =>
        intro b hb
        obtain ⟨-, hor⟩ := ht b.1.1 b.1.1.2 b.2
        rcases hor with e | ⟨-, -, -, h4, h5, h6, h7, h8⟩
        · refine ⟨0, ?_⟩
          have : b = U := Subtype.ext (Subtype.ext (Fin.ext e))
          rw [this, pow_zero, Matrix.one_apply_eq]; exact one_pos
        · have hpl : kl (pr b.1.1) = false := (ht _ h5 h6).1
          set a : {x // p x} := ⟨⟨⟨pr b.1.1, h5⟩, (hkl _).mpr hpl⟩, h6⟩
          have hab : 0 < C.block p a b := chainQ_pos C hQ (x := a.1) (y := b.1) h4 ((hnext _ _).trans h7)
          obtain ⟨k, hk⟩ := ih _ (hb ▸ h8) a rfl
          exact ⟨k + 1, pow_pos_step_right C p hk hab⟩
    exact irreducible_of_root C p U (fun a => hto _ a rfl) (fun b => hfrom _ b rfl)
  · intro x y hx hy hQp
    have := hpair' x y hQp
    simp only [hx, hy, Bool.not_true, Bool.false_or, Bool.and_eq_true] at this
    exact this.1.1
  · intro x y hdx hcx hQp
    have := hpair' x y hQp
    simp only [hdx, hcx, Bool.not_true, Bool.false_or, Bool.and_eq_true, Bool.not_eq_true'] at this
    exact this.1.2
  · intro x y hx hy hQp
    have := hpair' x y hQp
    simp only [hx, hy, Bool.false_or, Bool.and_eq_true, Nat.blt_eq] at this
    exact this.2

end Cert

end Skin
end Gump
