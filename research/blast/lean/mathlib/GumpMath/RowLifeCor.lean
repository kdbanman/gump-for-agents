/-
The "in particular" of Theorem 1 (`research/blast/b2free/PROOF.md` §0): ln τ(Λ_L) ≥ L·ln(1/(2ε)) − 3 ln L − 2, so at
ε = 1/5, ln τ ≥ 0.916·L − 3 ln L − 2.

  `lntau_simple`   for L ≥ 3, ρ1, ρ2 < 1, ρ1²ρ2 ≥ 4/5, every quasi-stationary law of the line:
                   L·ln(1/(2ε)) − 3·ln L − 2 ≤ ln τ ≤ L·ln(1/β);
  `lntau_rate`     for every η > 0 there is L₀ such that ln τ ≥ (ln(1/(2ε)) − η)·L for every L ≥ L₀ and every
                   quasi-stationary law: liminf ln τ/L ≥ ln(1/(2ε)) > 0, the lifetime is exponential in L.
-/
import GumpMath.RowLifeSharp
import Mathlib.Analysis.Complex.ExponentialBounds

set_option linter.unusedSectionVars false

namespace Gump
namespace RowLife
open Finset Skin Peierls Gump.Chain

/-- (1 + L/4)(4 ln 2 + 2L² ln(1/q)) ≤ e²·L³ for L ≥ 3 and q ≥ 4/5. -/
theorem log_terms_le {q : ℝ} (hq : 4 / 5 ≤ q) (hq1 : q ≤ 1) {L : ℝ} (hL : 3 ≤ L) :
    Real.log (1 + L / 4) + Real.log (4 * Real.log 2 + 2 * L ^ 2 * Real.log (1 / q)) ≤ 3 * Real.log L + 2 := by
  have hq0 : 0 < q := by linarith
  have hl2 : Real.log 2 < 0.6931471808 := Real.log_two_lt_d9
  have hl2' : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hlq0 : 0 ≤ Real.log (1 / q) := Real.log_nonneg (by rw [le_div_iff₀ hq0]; linarith)
  have hlq : Real.log (1 / q) ≤ 1 / 4 := by
    have := Real.log_le_sub_one_of_pos (show 0 < 1 / q by positivity)
    have : 1 / q ≤ 5 / 4 := by rw [div_le_iff₀ hq0]; linarith
    linarith
  have hA : 0 < 1 + L / 4 := by linarith
  have hB : 0 < 4 * Real.log 2 + 2 * L ^ 2 * Real.log (1 / q) := by positivity
  have he : (7 : ℝ) ≤ Real.exp 2 := by
    have := Real.add_one_le_exp 1
    have h1 : (2.7182818283 : ℝ) < Real.exp 1 := Real.exp_one_gt_d9
    rw [show (2 : ℝ) = 1 + 1 by norm_num, Real.exp_add]
    nlinarith
  have hprod : (1 + L / 4) * (4 * Real.log 2 + 2 * L ^ 2 * Real.log (1 / q)) ≤ Real.exp 2 * L ^ 3 := by
    have h1 : 4 * Real.log 2 + 2 * L ^ 2 * Real.log (1 / q) ≤ 2.8 + L ^ 2 / 2 := by nlinarith
    have h2 : (1 + L / 4) * (2.8 + L ^ 2 / 2) ≤ 7 * L ^ 3 := by nlinarith
    have h3 : 7 * L ^ 3 ≤ Real.exp 2 * L ^ 3 := mul_le_mul_of_nonneg_right he (by positivity)
    calc (1 + L / 4) * (4 * Real.log 2 + 2 * L ^ 2 * Real.log (1 / q))
        ≤ (1 + L / 4) * (2.8 + L ^ 2 / 2) := mul_le_mul_of_nonneg_left h1 hA.le
      _ ≤ 7 * L ^ 3 := h2
      _ ≤ Real.exp 2 * L ^ 3 := h3
  have := Real.log_le_log (by positivity) hprod
  rw [Real.log_mul hA.ne' hB.ne', Real.log_mul (by positivity) (by positivity), Real.log_exp,
    Real.log_pow] at this
  push_cast at this
  linarith

variable {L : ℕ} [NeZero L]

/-- **Theorem 1, "in particular", machine-checked**: for L ≥ 3, every quasi-stationary law of the line has
L·ln(1/(2ε)) − 3 ln L − 2 ≤ ln τ ≤ L·ln(1/β) (at ε = 1/5: ln τ ≥ 0.916·L − 3 ln L − 2). -/
theorem lntau_simple {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 < 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 < 1)
    (hq : 4 / 5 ≤ ρ1 ^ 2 * ρ2) (hL3 : 3 ≤ L) {μ : (line L).Living L → ℝ} {lam : ℝ}
    (hμ : ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).IsQSD μ lam) :
    (L : ℝ) * Real.log (1 / (2 * ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ))) - 3 * Real.log L - 2 ≤
        Real.log (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).lifetime μ) ∧
      Real.log (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).lifetime μ) ≤
        L * Real.log (1 / (((1 - ρ1) ^ 2 * (1 - ρ2) : ℚ) : ℝ)) := by
  obtain ⟨lo, hi⟩ := (lntau_paper h1 h1' h2 h2' hq hL3).2 hμ
  refine ⟨?_, hi⟩
  have hq1 : ρ1 ^ 2 * ρ2 ≤ 1 := by
    calc ρ1 ^ 2 * ρ2 ≤ 1 ^ 2 * 1 := by gcongr <;> linarith
      _ = 1 := by norm_num
  have hqr : (4 / 5 : ℝ) ≤ ((ρ1 ^ 2 * ρ2 : ℚ) : ℝ) := by
    rw [show (4 / 5 : ℝ) = ((4 / 5 : ℚ) : ℝ) by norm_num]; exact_mod_cast hq
  have hq1r : ((ρ1 ^ 2 * ρ2 : ℚ) : ℝ) ≤ 1 := by exact_mod_cast hq1
  have := log_terms_le hqr hq1r (show (3 : ℝ) ≤ L by exact_mod_cast hL3)
  linarith

/-- **The lifetime is exponential in L**: for every η > 0 there is L₀ such that for every L ≥ L₀ and every
quasi-stationary law of the line, ln τ ≥ (ln(1/(2ε)) − η)·L (so liminf ln τ/L ≥ ln(1/(2ε)) > 0). -/
theorem lntau_rate {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 < 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 < 1)
    (hq : 4 / 5 ≤ ρ1 ^ 2 * ρ2) {η : ℝ} (hη : 0 < η) :
    ∃ L₀ : ℕ, ∀ (L : ℕ) [NeZero L], L₀ ≤ L → ∀ {μ : (line L).Living L → ℝ} {lam : ℝ},
      ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).IsQSD μ lam →
      (Real.log (1 / (2 * ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ))) - η) * L ≤
        Real.log (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).lifetime μ) := by
  -- 3 ln L + 2 ≤ η L for L large: ln L ≤ 2√L ≤ ηL/6 once √L ≥ 12/η, and 2 ≤ ηL/2 once L ≥ 4/η
  obtain ⟨L₁, hL₁⟩ := exists_nat_gt (144 / η ^ 2 + 4 / η + 3)
  refine ⟨L₁, fun L _ hL {μ lam} hμ => ?_⟩
  have hLr : (144 / η ^ 2 + 4 / η + 3 : ℝ) < L := lt_of_lt_of_le hL₁ (by exact_mod_cast hL)
  have hL3 : 3 ≤ L := by
    have : (3 : ℝ) < L := by
      have : 0 ≤ 144 / η ^ 2 + 4 / η := by positivity
      linarith
    exact_mod_cast this.le
  obtain ⟨lo, -⟩ := lntau_simple h1 h1' h2 h2' hq hL3 hμ
  have hL0 : (0 : ℝ) < L := by linarith [show (0 : ℝ) ≤ 144 / η ^ 2 + 4 / η by positivity]
  have hlog : Real.log L ≤ 2 * Real.sqrt L := by
    have := Real.log_le_rpow_div hL0.le (show (0 : ℝ) < 1 / 2 by norm_num)
    rw [← Real.sqrt_eq_rpow] at this
    linarith
  have hsq : 12 / η ≤ Real.sqrt L := by
    rw [Real.le_sqrt (by positivity) hL0.le]
    have : (12 / η) ^ 2 = 144 / η ^ 2 := by ring
    rw [this]
    have : 0 ≤ 4 / η := by positivity
    linarith
  have hs0 : 0 < Real.sqrt L := Real.sqrt_pos.mpr hL0
  have hLs : Real.sqrt L * Real.sqrt L = L := Real.mul_self_sqrt hL0.le
  have h6 : 6 * Real.sqrt L ≤ η * L / 2 := by
    have : 12 ≤ η * Real.sqrt L := by rw [div_le_iff₀ hη] at hsq; linarith
    nlinarith
  have h2 : 2 ≤ η * L / 2 := by
    have : 4 / η < L := by
      have : 0 ≤ 144 / η ^ 2 := by positivity
      linarith
    rw [div_lt_iff₀ hη] at this
    linarith
  nlinarith

end RowLife
end Gump
