/-
Kernel-checkable certificates for the rate of a skin chain killed at an arbitrary set of states (`killedBy`,
`SkinKill.lean`), in one pass over the coin patterns.

`SkinChain.lean` checks the upper and the lower vector in two passes, each recomputing `next x ω` for every state
and coin pattern (the expensive part). Here both vectors are evaluated in one sum: the summand is
U(y)·2^E + V(y) (y = next x ω, both vectors set to zero on the killing set), so the sum s over the coin patterns
is (Σ wnum·U)·2^E + Σ wnum·V, and when Σ wnum·V < 2^E (guaranteed by V ≤ wmax and D^M·wmax < 2^E) the two
row sums are s / 2^E and s % 2^E.
  `Data.rowK`      the check at one state: killed, or both row inequalities hold;
  `Data.rateK`     from the checks to the rate: every quasi-stationary law has λ ≤ Lu/Mu; every dominant one
                   has Ll/Ml ≤ λ ≤ Lu/Mu; P_x(T > t) ≤ (U(x)/vmin)(Lu/Mu)^t from every living state.
-/
import GumpMath.SkinKill
import GumpMath.SkinRate

set_option linter.unusedSectionVars false

namespace Gump
namespace Skin
open Finset Matrix Gump.Chain Gump.Dice

namespace Data
variable (c : Data)

/-- A vector on the states, set to zero on the killing set. -/
def vecK (kl : ℕ → Bool) (g : ℕ → ℕ) (y : ℕ) : ℕ := if kl y then 0 else g y

/-- Two vectors packed in one number: U(y)·2^E + V(y). -/
def pairK (kl : ℕ → Bool) (E : ℕ) (gu gl : ℕ → ℕ) (y : ℕ) : ℕ :=
  Nat.add (Nat.mul (vecK kl gu y) (Nat.pow 2 E)) (vecK kl gl y)

/-- Σ_ω wnum(ω)·(U(next x ω)·2^E + V(next x ω)), by the tables. -/
def rowPairK (kl : ℕ → Bool) (A M E : ℕ) (gu gl : ℕ → ℕ) (x : ℕ) : ℕ :=
  c.sumCoins (fun ω => pairK kl E gu gl (c.next A x ω)) M 0 1

/-- Both row inequalities from the packed sum s: Mu·(s / 2^E) ≤ Lu·W·U(x) and Ll·W·V(x) ≤ Ml·(s % 2^E). -/
def chk (E Lu Mu Ll Ml W ux vx s : ℕ) : Bool :=
  Nat.ble (Nat.mul Mu (Nat.div s (Nat.pow 2 E))) (Nat.mul (Nat.mul Lu W) ux) &&
  Nat.ble (Nat.mul (Nat.mul Ll W) vx) (Nat.mul Ml (Nat.mod s (Nat.pow 2 E)))

/-- The check at the state x: killed, or both row inequalities hold. -/
def rowK (kl : ℕ → Bool) (A M E Lu Mu Ll Ml : ℕ) (gu gl : ℕ → ℕ) (x : ℕ) : Bool :=
  kl x || chk E Lu Mu Ll Ml (Nat.pow c.D M) (gu x) (gl x) (c.rowPairK kl A M E gu gl x)

/-- The entries at the state x: killed, or vmin ≤ U(x) ≤ vmax and V(x) ≤ wmax. -/
def entK (kl : ℕ → Bool) (gu gl : ℕ → ℕ) (vmin vmax wmax : ℕ) (x : ℕ) : Bool :=
  kl x || (Nat.ble vmin (gu x) && Nat.ble (gu x) vmax && Nat.ble (gl x) wmax)

/-- The integer row sum of one vector. -/
def sumK (kl : ℕ → Bool) (A M : ℕ) (g : ℕ → ℕ) (x : ℕ) : ℕ :=
  ∑ ω ∈ range (2 ^ M), c.wnum M ω * vecK kl g (c.next A x ω)

theorem next_lt (A x ω : ℕ) : c.next A x ω < 2 ^ A := bits_lt _ _

theorem rowPairK_eq (kl : ℕ → Bool) (A M E : ℕ) (gu gl : ℕ → ℕ) (x : ℕ) :
    c.rowPairK kl A M E gu gl x = c.sumK kl A M gu x * 2 ^ E + c.sumK kl A M gl x := by
  rw [rowPairK, c.sumCoins_eq _ M 0 1 (fun j _ => Nat.zero_testBit j), one_mul, sumK, sumK, sum_mul,
    ← sum_add_distrib]
  refine sum_congr rfl fun ω _ => ?_
  simp only [pairK, Nat.zero_add, Nat.add_eq, Nat.mul_eq, Nat.pow_eq]
  ring

theorem wnum_sum (h0 : c.n ≤ c.D) (M : ℕ) : ∑ ω ∈ range (2 ^ M), c.wnum M ω = c.D ^ M := by
  have h := sum_prod_bits (fun _ b => if b then (c.n : ℚ) else ((c.D - c.n : ℕ) : ℚ)) M
  have e : ∀ ω, ((c.wnum M ω : ℕ) : ℚ) = ∏ j ∈ range M, (if ω.testBit j then (c.n : ℚ) else ((c.D - c.n : ℕ) : ℚ)) := by
    intro ω
    rw [wnum]; push_cast
    refine prod_congr rfl fun j _ => ?_
    split <;> rfl
  have : ((∑ ω ∈ range (2 ^ M), c.wnum M ω : ℕ) : ℚ) = ((c.D ^ M : ℕ) : ℚ) := by
    push_cast
    simp only [← Nat.cast_sum] at *
    rw [Nat.cast_sum]
    simp only [e, h, Bool.false_eq_true, ite_false, ite_true, prod_const, card_range]
    congr 1
    rw [Nat.cast_sub h0]; ring
  exact_mod_cast this

theorem sumK_le (h0 : c.n ≤ c.D) (kl : ℕ → Bool) (A M : ℕ) (g : ℕ → ℕ) (wmax : ℕ)
    (hb : ∀ y < 2 ^ A, kl y = false → g y ≤ wmax) (x : ℕ) : c.sumK kl A M g x ≤ c.D ^ M * wmax := by
  rw [sumK, ← c.wnum_sum h0 M, sum_mul]
  refine sum_le_sum fun ω _ => Nat.mul_le_mul_left _ ?_
  unfold vecK
  split
  · exact Nat.zero_le _
  · rename_i hk
    exact hb _ (c.next_lt A x ω) (by simpa using hk)

end Data

section Sound
variable {K : Skin} (c : Data) (kl : ℕ → Bool)

/-- The chain of the certificate: the skin with every coin of bias n/D, killed on entering `kl`. -/
def Data.chainK (K : Skin) (h : c.tabOK K = true) : KilledChain (K.LivingBy kl) :=
  K.killedBy c.ρ kl c.ρ_nonneg (c.ρ_le_one h)

/-- A vector on the living states. -/
def Data.vK (K : Skin) (g : ℕ → ℕ) : K.LivingBy kl → ℝ := fun x => (g x.1 : ℝ)

/-- (Q v)(x) is the integer row sum over D^M. -/
theorem Data.mulVecK (h : c.tabOK K = true) (g : ℕ → ℕ) (x : K.LivingBy kl) :
    ((c.chainK kl K h).Q *ᵥ Data.vK kl K g) x = (c.sumK kl K.A K.M g x.1 : ℝ) / (c.D : ℝ) ^ K.M := by
  obtain ⟨h0, hn, -⟩ := c.tabOK_spec h
  have e1 : ((c.chainK kl K h).Q *ᵥ Data.vK kl K g) x =
      ∑ y : Fin (2 ^ K.A), ((K.P c.ρ x.1 y : ℚ) : ℝ) * ((Data.vecK kl g y : ℕ) : ℝ) := by
    simp only [Matrix.mulVec, dotProduct, Data.chainK, killedBy, Data.vK]
    rw [← Finset.sum_subtype (univ.filter fun y : Fin (2 ^ K.A) => kl y = false) (by simp)
      (fun y => ((K.P c.ρ x.1 y : ℚ) : ℝ) * ((g y : ℕ) : ℝ)), Finset.sum_filter]
    refine sum_congr rfl fun y _ => ?_
    unfold Data.vecK
    cases hy : kl y <;> simp
  have e2 : ∑ y : Fin (2 ^ K.A), K.P c.ρ x.1 y * ((Data.vecK kl g y : ℕ) : ℚ) =
      (c.sumK kl K.A K.M g x.1 : ℚ) / (c.D : ℚ) ^ K.M := by
    rw [K.P_mul c.ρ x.1 (fun y => ((Data.vecK kl g y : ℕ) : ℚ)), Data.sumK]
    push_cast
    rw [sum_div]
    refine sum_congr rfl fun ω _ => ?_
    rw [show c.ρ = (fun _ => (c.n : ℚ) / c.D) from rfl, c.weight_eq K h0 hn ω, c.next_eq h]
    ring
  rw [e1]
  have := congrArg (fun q : ℚ => (q : ℝ)) e2
  simp only [Rat.cast_sum, Rat.cast_mul, Rat.cast_div, Rat.cast_pow, Rat.cast_natCast] at this
  exact this

/-- One row check gives both integer inequalities. -/
theorem Data.rowK_sound (h : c.tabOK K = true) (E Lu Mu Ll Ml : ℕ) (gu gl : ℕ → ℕ) (wmax : ℕ)
    (hE : c.D ^ K.M * wmax < 2 ^ E) (hb : ∀ y < 2 ^ K.A, kl y = false → gl y ≤ wmax)
    (x : ℕ) (hx : kl x = false) (hr : c.rowK kl K.A K.M E Lu Mu Ll Ml gu gl x = true) :
    Mu * c.sumK kl K.A K.M gu x ≤ Lu * c.D ^ K.M * gu x ∧
      Ll * c.D ^ K.M * gl x ≤ Ml * c.sumK kl K.A K.M gl x := by
  obtain ⟨-, hn, -⟩ := c.tabOK_spec h
  have hlt : c.sumK kl K.A K.M gl x < 2 ^ E := lt_of_le_of_lt (c.sumK_le hn kl K.A K.M gl wmax hb x) hE
  have hdiv : c.rowPairK kl K.A K.M E gu gl x / 2 ^ E = c.sumK kl K.A K.M gu x := by
    rw [c.rowPairK_eq, Nat.add_comm, Nat.add_mul_div_right _ _ (by positivity), Nat.div_eq_of_lt hlt,
      Nat.zero_add]
  have hmod : c.rowPairK kl K.A K.M E gu gl x % 2 ^ E = c.sumK kl K.A K.M gl x := by
    rw [c.rowPairK_eq, Nat.add_comm, Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt hlt]
  have hr' : Data.chk E Lu Mu Ll Ml (c.D ^ K.M) (gu x) (gl x) (c.rowPairK kl K.A K.M E gu gl x) = true := by
    have := hr
    simp only [Data.rowK, hx, Bool.false_or] at this
    exact this
  simp only [Data.chk, Bool.and_eq_true, Nat.ble_eq] at hr'
  obtain ⟨h1, h2⟩ := hr'
  have h1' : Mu * (c.rowPairK kl K.A K.M E gu gl x / 2 ^ E) ≤ Lu * c.D ^ K.M * gu x := h1
  have h2' : Ll * c.D ^ K.M * gl x ≤ Ml * (c.rowPairK kl K.A K.M E gu gl x % 2 ^ E) := h2
  rw [hdiv] at h1'
  rw [hmod] at h2'
  exact ⟨h1', h2'⟩

/-- **From a kernel-checked certificate to the rate of a skin killed on entering `kl`.** With the tables checked
(`tabOK`), and at every state either killed or both row inequalities and the entry bounds holding, with
D^M·wmax < 2^E and a living state x₀ where the lower vector is positive:
* every quasi-stationary law has λ ≤ Lu/Mu;
* P_x(T > t) ≤ (vmax/vmin)·(Lu/Mu)^t from every living state, every t;
* every dominant quasi-stationary law has Ll/Ml ≤ λ ≤ Lu/Mu. -/
theorem Data.rateK (h : c.tabOK K = true) (E Lu Mu Ll Ml vmin vmax wmax : ℕ) (gu gl : ℕ → ℕ)
    (hrows : ∀ x < 2 ^ K.A, c.rowK kl K.A K.M E Lu Mu Ll Ml gu gl x = true)
    (hent : ∀ x < 2 ^ K.A, Data.entK kl gu gl vmin vmax wmax x = true)
    (hE : c.D ^ K.M * wmax < 2 ^ E) (hMu : 0 < Mu) (hMl : 0 < Ml) (hmin : 0 < vmin)
    (x0 : K.LivingBy kl) (hx0 : 0 < gl x0.1) :
    (∀ μ lam, (c.chainK kl K h).IsQSD μ lam → lam ≤ (Lu : ℝ) / Mu) ∧
    (∀ t x, (c.chainK kl K h).survFrom t x ≤ (vmax : ℝ) / vmin * ((Lu : ℝ) / Mu) ^ t) ∧
    (∀ μ lam, (c.chainK kl K h).IsDominantQSD μ lam → (Ll : ℝ) / Ml ≤ lam ∧ lam ≤ (Lu : ℝ) / Mu) := by
  obtain ⟨h0, -, -⟩ := c.tabOK_spec h
  have hent' : ∀ x : K.LivingBy kl, vmin ≤ gu x.1 ∧ gu x.1 ≤ vmax ∧ gl x.1 ≤ wmax := by
    intro x
    have := hent x.1 x.1.2
    simp only [Data.entK, x.2, Bool.false_or, Bool.and_eq_true, Nat.ble_eq] at this
    exact ⟨this.1.1, this.1.2, this.2⟩
  have hb : ∀ y < 2 ^ K.A, kl y = false → gl y ≤ wmax := fun y hy hk => (hent' ⟨⟨y, hy⟩, hk⟩).2.2
  have hD : (0 : ℝ) < (c.D : ℝ) ^ K.M := by positivity
  have hrow : ∀ x : K.LivingBy kl, Mu * c.sumK kl K.A K.M gu x.1 ≤ Lu * c.D ^ K.M * gu x.1 ∧
      Ll * c.D ^ K.M * gl x.1 ≤ Ml * c.sumK kl K.A K.M gl x.1 := fun x =>
    c.rowK_sound kl h E Lu Mu Ll Ml gu gl wmax hE hb x.1 x.2 (hrows x.1 x.1.2)
  have hMuR : (0 : ℝ) < Mu := by exact_mod_cast hMu
  have hMlR : (0 : ℝ) < Ml := by exact_mod_cast hMl
  have hU : ∀ x, ((c.chainK kl K h).Q *ᵥ Data.vK kl K gu) x ≤ (Lu : ℝ) / Mu * Data.vK kl K gu x := by
    intro x
    rw [c.mulVecK kl h gu x, Data.vK, div_le_iff₀ hD, div_mul_eq_mul_div, div_mul_eq_mul_div, le_div_iff₀ hMuR]
    have : ((Mu * c.sumK kl K.A K.M gu x.1 : ℕ) : ℝ) ≤ ((Lu * c.D ^ K.M * gu x.1 : ℕ) : ℝ) := by
      exact_mod_cast (hrow x).1
    push_cast at this
    linarith
  have hL : ∀ x, (Ll : ℝ) / Ml * Data.vK kl K gl x ≤ ((c.chainK kl K h).Q *ᵥ Data.vK kl K gl) x := by
    intro x
    rw [c.mulVecK kl h gl x, Data.vK, le_div_iff₀ hD, div_mul_eq_mul_div, div_mul_eq_mul_div, div_le_iff₀ hMlR]
    have : ((Ll * c.D ^ K.M * gl x.1 : ℕ) : ℝ) ≤ ((Ml * c.sumK kl K.A K.M gl x.1 : ℕ) : ℝ) := by
      exact_mod_cast (hrow x).2
    push_cast at this
    linarith
  have hminR : (0 : ℝ) < vmin := by exact_mod_cast hmin
  have hvge : ∀ x : K.LivingBy kl, (vmin : ℝ) ≤ Data.vK kl K gu x := fun x => by
    unfold Data.vK; exact_mod_cast (hent' x).1
  have hvpos : ∀ x : K.LivingBy kl, 0 < Data.vK kl K gu x := fun x => lt_of_lt_of_le hminR (hvge x)
  have hq : ∀ μ lam, (c.chainK kl K h).IsQSD μ lam → lam ≤ (Lu : ℝ) / Mu := fun μ lam hq =>
    qsd_le _ (Data.vK kl K gu) _ hvpos hU hq
  refine ⟨hq, fun t x => ?_, fun μ lam hd => ⟨?_, hq μ lam hd.qsd⟩⟩
  · refine le_trans (surv_le _ (Data.vK kl K gu) _ vmin (by positivity) hminR hvge hU t x) ?_
    have : Data.vK kl K gu x ≤ (vmax : ℝ) := by unfold Data.vK; exact_mod_cast (hent' x).2.1
    gcongr
  · exact dominant_ge _ (Data.vK kl K gl) _ wmax (by positivity) (fun x => by unfold Data.vK; positivity)
      (fun x => by unfold Data.vK; exact_mod_cast (hent' x).2.2) hL x0 (by unfold Data.vK; exact_mod_cast hx0) hd

theorem Data.chainK_eq (h : c.tabOK K = true) (hρ : c.ρ = bias) :
    c.chainK kl K h = K.killedBy bias kl bias_nonneg bias_le_one := by
  unfold Data.chainK
  congr 1

end Sound

/-- The states whose live real cells are all among the first n: x % 2^m < 2^n (m real cells, n ≤ m). -/
theorem low_bits_iff (x n m : ℕ) (h : n ≤ m) :
    (∀ i < m, x.testBit i = true → i < n) ↔ x % 2 ^ m < 2 ^ n := by
  constructor
  · intro hx
    apply Nat.lt_pow_two_of_testBit
    intro i hi
    rw [Nat.testBit_mod_two_pow]
    by_cases him : i < m
    · cases hb : x.testBit i with
      | false => simp
      | true => exact absurd (hx i him hb) (by omega)
    · simp [him]
  · intro hx i him hb
    by_contra hin
    have h1 : (x % 2 ^ m).testBit i = true := by rw [Nat.testBit_mod_two_pow]; simp [him, hb]
    have h2 : x % 2 ^ m < 2 ^ i := lt_of_lt_of_le hx (Nat.pow_le_pow_right (by norm_num) (by omega))
    rw [Nat.testBit_lt_two_pow h2] at h1
    contradiction

end Skin
end Gump
