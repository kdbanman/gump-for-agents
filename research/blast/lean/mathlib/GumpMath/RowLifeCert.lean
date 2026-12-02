/-
**Theorem 1′ of `research/blast/b2free/PROOF.md` (sharper rates by certificates), machine-checked, for the line.**

For any certificate (z, f) at ε₀ (u₀ = ε₀z ≤ 1, Q = f/z², 1 − u₀ − Qu₀³ > 0,
(1 + Q(1 + u₀ + u₀²)) ≤ (1 + f)(1 − u₀ − Qu₀³)), every ε = 1 − ρ1²ρ2 ≤ ε₀ and every L:

  `line_peierls_cert`  P(alive at t, dead at t + 1) ≤ z^{−L}·(u₀^L + L·Q·max(u₀³, u₀⁶(1 + f)))  =: δ;
  `lntau_cert`         if δ ≤ 1/4: ln τ ≥ L·ln z − ln(u₀^L + L·Q·M₀) − ln(4 ln 2 + 2L²·ln(1/q)) for every
                       quasi-stationary law;
  `lntau_tenth`        the instance (z, f) = (79/10, 9) at ε₀ = 1/10: **if ρ1²ρ2 ≥ 9/10 then for every L ≥ 1,
                       ln τ ≥ L·ln(7.9) − ln((0.79)^L + c·L) − ln(4 ln 2 + 2L² ln(1/q))**, c = (900/6241)·10·(0.79)^6
                       < 0.351: the rate ln 7.9 = 2.0669 of the paper's Theorem 1′ at ε = 1/10.
-/
import GumpMath.RowLifeSharp

set_option linter.unusedSectionVars false

namespace Gump
namespace RowLife
open Finset Skin Peierls Gump.Chain

variable {L : ℕ} [NeZero L]

/-- A certificate at ε₀ is a certificate at every ε ∈ [0, ε₀] (same z, f). -/
theorem cert_mono {ε ε₀ z f : ℝ} (hε : 0 ≤ ε) (hεε : ε ≤ ε₀) (hz : 0 < z) (hf : 0 ≤ f)
    (hden : 0 < 1 - ε₀ * z - f / z ^ 2 * (ε₀ * z) ^ 3)
    (hcert : 1 + f / z ^ 2 * (1 + ε₀ * z + (ε₀ * z) ^ 2) ≤ (1 + f) * (1 - ε₀ * z - f / z ^ 2 * (ε₀ * z) ^ 3)) :
    0 < 1 - ε * z - f / z ^ 2 * (ε * z) ^ 3 ∧
    1 + f / z ^ 2 * (1 + ε * z + (ε * z) ^ 2) ≤ (1 + f) * (1 - ε * z - f / z ^ 2 * (ε * z) ^ 3) := by
  have hQ : 0 ≤ f / z ^ 2 := by positivity
  have hu : ε * z ≤ ε₀ * z := mul_le_mul_of_nonneg_right hεε hz.le
  have hu0 : 0 ≤ ε * z := mul_nonneg hε hz.le
  have h3 : (ε * z) ^ 3 ≤ (ε₀ * z) ^ 3 := pow_le_pow_left₀ hu0 hu 3
  have h2 : (ε * z) ^ 2 ≤ (ε₀ * z) ^ 2 := pow_le_pow_left₀ hu0 hu 2
  have hd : 1 - ε₀ * z - f / z ^ 2 * (ε₀ * z) ^ 3 ≤ 1 - ε * z - f / z ^ 2 * (ε * z) ^ 3 := by
    have := mul_le_mul_of_nonneg_left h3 hQ; linarith
  refine ⟨lt_of_lt_of_le hden hd, ?_⟩
  calc 1 + f / z ^ 2 * (1 + ε * z + (ε * z) ^ 2) ≤ 1 + f / z ^ 2 * (1 + ε₀ * z + (ε₀ * z) ^ 2) := by
        have : 1 + ε * z + (ε * z) ^ 2 ≤ 1 + ε₀ * z + (ε₀ * z) ^ 2 := by linarith
        have := mul_le_mul_of_nonneg_left this hQ; linarith
    _ ≤ (1 + f) * (1 - ε₀ * z - f / z ^ 2 * (ε₀ * z) ^ 3) := hcert
    _ ≤ (1 + f) * (1 - ε * z - f / z ^ 2 * (ε * z) ^ 3) := mul_le_mul_of_nonneg_left hd (by linarith)

/-- **Theorem 1′, the survival bound with any certificate**: for every L ≥ 1 and every t,
P(alive at t, dead at t + 1) ≤ z^{−L}·(u₀^L + L·Q·max(u₀³, u₀⁶(1 + f))). -/
theorem line_peierls_cert {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1)
    {ε₀ z f : ℝ} (hz : 0 < z) (hf : 0 ≤ f) (hu₀ : ε₀ * z ≤ 1)
    (hden : 0 < 1 - ε₀ * z - f / z ^ 2 * (ε₀ * z) ^ 3)
    (hcert : 1 + f / z ^ 2 * (1 + ε₀ * z + (ε₀ * z) ^ 2) ≤ (1 + f) * (1 - ε₀ * z - f / z ^ 2 * (ε₀ * z) ^ 3))
    (hε : ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ) ≤ ε₀) (t : ℕ) :
    ∑ y, (PL (L := L) ρ1 ρ2 ^ t) (full L) y *
        (ind (∃ i, liveL y i = true) * ∑ x, PL ρ1 ρ2 y x * ind (∀ i, dry liveL x i)) ≤
      ((ε₀ * z) ^ L + L * (f / z ^ 2 * max ((ε₀ * z) ^ 3) ((ε₀ * z) ^ 6 * (1 + f)))) / z ^ L := by
  obtain ⟨hP0, hD, hH⟩ := line_hyps (L := L) h1 h1' h2 h2'
  set ε : ℝ := ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ)
  have hq1 : ρ1 ^ 2 * ρ2 ≤ 1 := by
    calc ρ1 ^ 2 * ρ2 ≤ 1 ^ 2 * 1 := by gcongr
      _ = 1 := by norm_num
  have hε0 : 0 ≤ ε := by simp only [ε]; exact_mod_cast (by linarith : (0 : ℚ) ≤ 1 - ρ1 ^ 2 * ρ2)
  have hε1 : ε ≤ 1 := by
    simp only [ε]; exact_mod_cast (by nlinarith : 1 - ρ1 ^ 2 * ρ2 ≤ (1 : ℚ))
  obtain ⟨hden', hcert'⟩ := cert_mono hε0 hε hz hf hden hcert
  have hu : ε * z ≤ ε₀ * z := mul_le_mul_of_nonneg_right hε hz.le
  have hu0 : 0 ≤ ε * z := mul_nonneg hε0 hz.le
  have hdeath := death2_le liveL (PL ρ1 ρ2) hε0 hε1 hP0 hD hH (full L) full_live t
  have hgf := death2_gf (L := L) hε0 hz hf (hu.trans hu₀) hden' hcert' t
  set S := ∑ i ∈ range (L - 3), Wseq ε t (i + 1 + 2) * rootW ε (Wseq ε t) L i
  have hM : max ((ε * z) ^ 3) ((ε * z) ^ 6 * (1 + f)) ≤ max ((ε₀ * z) ^ 3) ((ε₀ * z) ^ 6 * (1 + f)) :=
    max_le_max (pow_le_pow_left₀ hu0 hu 3)
      (mul_le_mul_of_nonneg_right (pow_le_pow_left₀ hu0 hu 6) (by linarith))
  have hQ : 0 ≤ f / z ^ 2 := by positivity
  have hzL : 0 < z ^ L := pow_pos hz L
  have hS : S ≤ f / z ^ 2 * max ((ε₀ * z) ^ 3) ((ε₀ * z) ^ 6 * (1 + f)) / z ^ L := by
    rw [le_div_iff₀ hzL]
    exact hgf.trans (mul_le_mul_of_nonneg_left hM hQ)
  have hεL : ε ^ L ≤ (ε₀ * z) ^ L / z ^ L := by
    rw [le_div_iff₀ hzL, ← mul_pow]; exact pow_le_pow_left₀ hu0 hu L
  refine hdeath.trans ?_
  rw [add_div, mul_div_assoc]
  exact add_le_add hεL (mul_le_mul_of_nonneg_left hS (Nat.cast_nonneg L))

/-- **Theorem 1′, the lower bound on ln τ with any certificate.** -/
theorem lntau_cert {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 < 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 < 1)
    (hq : 0 < ρ1 ^ 2 * ρ2) {ε₀ z f : ℝ} (hz : 0 < z) (hf : 0 ≤ f) (hu₀ : ε₀ * z ≤ 1)
    (hden : 0 < 1 - ε₀ * z - f / z ^ 2 * (ε₀ * z) ^ 3)
    (hcert : 1 + f / z ^ 2 * (1 + ε₀ * z + (ε₀ * z) ^ 2) ≤ (1 + f) * (1 - ε₀ * z - f / z ^ 2 * (ε₀ * z) ^ 3))
    (hε : ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ) ≤ ε₀)
    (hδ : ((ε₀ * z) ^ L + L * (f / z ^ 2 * max ((ε₀ * z) ^ 3) ((ε₀ * z) ^ 6 * (1 + f)))) / z ^ L ≤ 1 / 4)
    {μ : (line L).Living L → ℝ} {lam : ℝ}
    (hμ : ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).IsQSD μ lam) :
    L * Real.log z - Real.log ((ε₀ * z) ^ L + L * (f / z ^ 2 * max ((ε₀ * z) ^ 3) ((ε₀ * z) ^ 6 * (1 + f)))) -
        Real.log (4 * Real.log 2 + 2 * (L : ℝ) ^ 2 * Real.log (1 / ((ρ1 ^ 2 * ρ2 : ℚ) : ℝ))) ≤
      Real.log (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).lifetime μ) := by
  set A := (ε₀ * z) ^ L + L * (f / z ^ 2 * max ((ε₀ * z) ^ 3) ((ε₀ * z) ^ 6 * (1 + f)))
  have hq1 : ρ1 ^ 2 * ρ2 < 1 := by
    calc ρ1 ^ 2 * ρ2 ≤ ρ1 ^ 2 * 1 := by gcongr
      _ < 1 := by nlinarith
  have hε0 : 0 ≤ ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ) := by exact_mod_cast (by linarith : (0 : ℚ) ≤ 1 - ρ1 ^ 2 * ρ2)
  have hε₀ : 0 < ε₀ := lt_of_lt_of_le (by exact_mod_cast (by linarith : (0 : ℚ) < 1 - ρ1 ^ 2 * ρ2)) hε
  have hA : 0 < A := by
    have : 0 < (ε₀ * z) ^ L := pow_pos (mul_pos hε₀ hz) L
    have : 0 ≤ (L : ℝ) * (f / z ^ 2 * max ((ε₀ * z) ^ 3) ((ε₀ * z) ^ 6 * (1 + f))) :=
      mul_nonneg (Nat.cast_nonneg _) (mul_nonneg (by positivity)
        (le_trans (pow_nonneg (mul_pos hε₀ hz).le 3) (le_max_left _ _)))
    linarith
  set δ := A / z ^ L
  have hδ0 : 0 < δ := div_pos hA (pow_pos hz L)
  have hdead : ∀ n, deadP (L := L) ρ1 ρ2 n ≤ n * δ := by
    intro n
    induction n with
    | zero => rw [deadP_zero h1 h1'.le h2 h2'.le]; simp
    | succ n ih =>
      rw [deadP_succ h1 h1'.le h2 h2'.le, Nat.cast_succ, add_mul, one_mul]
      exact add_le_add ih (line_peierls_cert h1 h1'.le h2 h2'.le hz hf hu₀ hden hcert hε n)
  have hmain := lntau_of_dead h1 h1' h2 h2' hq hδ0 hδ hdead hμ
  set q : ℝ := ((ρ1 ^ 2 * ρ2 : ℚ) : ℝ)
  have hqpos : 0 < q := by simp only [q]; exact_mod_cast hq
  have hqle : q ≤ 1 := by simp only [q]; exact_mod_cast hq1.le
  have hlogq : 0 ≤ Real.log (1 / q) := Real.log_nonneg (by rw [le_div_iff₀ hqpos]; linarith)
  have hs0 : 4 * ((L / 2 : ℕ) : ℝ) * L ≤ 2 * (L : ℝ) ^ 2 := by
    have : (((L / 2 : ℕ) : ℝ)) * 2 ≤ L := by exact_mod_cast Nat.div_mul_le_self L 2
    nlinarith [Nat.cast_nonneg (α := ℝ) L]
  have hpos : 0 < 4 * Real.log 2 + 4 * ((L / 2 : ℕ) : ℝ) * L * Real.log (1 / q) := by
    have : 0 < Real.log 2 := Real.log_pos (by norm_num)
    positivity
  have hmono : Real.log (4 * Real.log 2 + 4 * ((L / 2 : ℕ) : ℝ) * L * Real.log (1 / q)) ≤
      Real.log (4 * Real.log 2 + 2 * (L : ℝ) ^ 2 * Real.log (1 / q)) :=
    Real.log_le_log hpos (by nlinarith)
  have hδlog : Real.log δ = Real.log A - L * Real.log z := by
    simp only [δ]; rw [Real.log_div hA.ne' (pow_pos hz L).ne', Real.log_pow]
  linarith

/-- **Theorem 1′ at ε = 1/10, machine-checked**: if ρ1²ρ2 ≥ 9/10 (and ρ1, ρ2 < 1), then for every L ≥ 1 and every
quasi-stationary law of the line, ln τ ≥ L·ln(79/10) − ln((79/100)^L + L·c) − ln(4 ln 2 + 2L²·ln(1/q)) with
c = (900/6241)·max((79/100)³, (79/100)⁶·10) ≈ 0.3506. (ln(7.9) = 2.0669; the paper's rate at ε = 1/10 is 2.067.) -/
theorem lntau_tenth {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 < 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 < 1)
    (hq : 9 / 10 ≤ ρ1 ^ 2 * ρ2) {μ : (line L).Living L → ℝ} {lam : ℝ}
    (hμ : ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).IsQSD μ lam) :
    L * Real.log (79 / 10) -
        Real.log ((79 / 100 : ℝ) ^ L + L * (900 / 6241 * max ((79 / 100) ^ 3) ((79 / 100) ^ 6 * 10))) -
        Real.log (4 * Real.log 2 + 2 * (L : ℝ) ^ 2 * Real.log (1 / ((ρ1 ^ 2 * ρ2 : ℚ) : ℝ))) ≤
      Real.log (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).lifetime μ) := by
  have hε : ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ) ≤ 1 / 10 := by
    rw [show (1 / 10 : ℝ) = ((1 / 10 : ℚ) : ℝ) by norm_num]
    exact_mod_cast (by linarith : 1 - ρ1 ^ 2 * ρ2 ≤ (1 : ℚ) / 10)
  have hu : (1 / 10 : ℝ) * (79 / 10) = 79 / 100 := by norm_num
  have hQ : (9 : ℝ) / (79 / 10) ^ 2 = 900 / 6241 := by norm_num
  have h1f : (1 : ℝ) + 9 = 10 := by norm_num
  have hL1 : (1 : ℝ) ≤ L := by exact_mod_cast NeZero.one_le
  have hδ : ((1 / 10 * (79 / 10) : ℝ) ^ L + L * (9 / (79 / 10) ^ 2 *
      max ((1 / 10 * (79 / 10)) ^ 3) ((1 / 10 * (79 / 10)) ^ 6 * (1 + 9)))) / (79 / 10) ^ L ≤ 1 / 4 := by
    rw [hu, hQ, h1f]
    have hc : (900 / 6241 : ℝ) * max ((79 / 100) ^ 3) ((79 / 100) ^ 6 * 10) ≤ 36 / 100 := by norm_num
    have hpow : (79 / 100 : ℝ) ^ L ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
    have hbern : 1 + (L : ℝ) * (69 / 10) ≤ (79 / 10 : ℝ) ^ L := by
      have := one_add_mul_le_pow (show (-2 : ℝ) ≤ 69 / 10 by norm_num) L
      rw [show (1 : ℝ) + 69 / 10 = 79 / 10 by norm_num] at this
      linarith
    rw [div_le_iff₀ (by positivity)]
    have hL0 : (0 : ℝ) ≤ L := Nat.cast_nonneg L
    nlinarith [mul_le_mul_of_nonneg_left hc hL0]
  have := lntau_cert h1 h1' h2 h2' (by linarith) (by norm_num : (0 : ℝ) < 79 / 10) (by norm_num : (0 : ℝ) ≤ 9)
    (by norm_num : (1 / 10 : ℝ) * (79 / 10) ≤ 1) (by norm_num) (by norm_num) hε hδ hμ
  rw [hu, hQ, h1f] at this
  exact this

theorem two_mul_le_two_pow : ∀ L : ℕ, 1 ≤ L → 2 * L ≤ 2 ^ L := by
  intro L hL
  induction L, hL using Nat.le_induction with
  | base => norm_num
  | succ k hk ih =>
    have : 2 ≤ 2 ^ k := by
      calc 2 = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ k := Nat.pow_le_pow_right (by norm_num) hk
    rw [pow_succ]; omega

/-- **Theorem 1 beyond the paper's 4/5** (the referee's remark: the certificate reaches ε ≈ 0.2071): if
ρ1²ρ2 ≥ 793/1000 (ε ≤ 0.207), then for every L ≥ 1 and every quasi-stationary law of the line,
ln τ ≥ L·ln 2 − ln((207/500)^L + L·(9/8)·max((207/500)³, (207/500)⁶·(11/2))) − ln(4 ln 2 + 2L² ln(1/q)):
the lifetime is still exponential, at rate ln 2. Certificate (z, f) = (2, 9/2) at ε₀ = 207/1000. -/
theorem lntau_wide {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 < 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 < 1)
    (hq : 793 / 1000 ≤ ρ1 ^ 2 * ρ2) {μ : (line L).Living L → ℝ} {lam : ℝ}
    (hμ : ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).IsQSD μ lam) :
    L * Real.log 2 -
        Real.log ((207 / 500 : ℝ) ^ L + L * (9 / 8 * max ((207 / 500) ^ 3) ((207 / 500) ^ 6 * (11 / 2)))) -
        Real.log (4 * Real.log 2 + 2 * (L : ℝ) ^ 2 * Real.log (1 / ((ρ1 ^ 2 * ρ2 : ℚ) : ℝ))) ≤
      Real.log (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).lifetime μ) := by
  have hε : ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ) ≤ 207 / 1000 := by
    rw [show (207 / 1000 : ℝ) = ((207 / 1000 : ℚ) : ℝ) by norm_num]
    exact_mod_cast (by linarith : 1 - ρ1 ^ 2 * ρ2 ≤ (207 : ℚ) / 1000)
  have hu : (207 / 1000 : ℝ) * 2 = 207 / 500 := by norm_num
  have hQ : ((9 / 2 : ℝ)) / 2 ^ 2 = 9 / 8 := by norm_num
  have h1f : (1 : ℝ) + 9 / 2 = 11 / 2 := by norm_num
  have hL1 : 1 ≤ L := NeZero.one_le
  have hδ : ((207 / 1000 * 2 : ℝ) ^ L + L * ((9 / 2) / 2 ^ 2 *
      max ((207 / 1000 * 2) ^ 3) ((207 / 1000 * 2) ^ 6 * (1 + 9 / 2)))) / 2 ^ L ≤ 1 / 4 := by
    rw [hu, hQ, h1f]
    have hc : (9 / 8 : ℝ) * max ((207 / 500) ^ 3) ((207 / 500) ^ 6 * (11 / 2)) ≤ 8 / 100 := by norm_num
    have hc0 : (0 : ℝ) ≤ 9 / 8 * max ((207 / 500) ^ 3) ((207 / 500) ^ 6 * (11 / 2)) := by positivity
    have hpow : (207 / 500 : ℝ) ^ L ≤ 207 / 500 := pow_le_of_le_one (by norm_num) (by norm_num) (by omega)
    have h2L : (2 : ℝ) * L ≤ 2 ^ L := by exact_mod_cast two_mul_le_two_pow L hL1
    have h22 : (2 : ℝ) ≤ 2 ^ L := by
      calc (2 : ℝ) = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ L := pow_le_pow_right₀ (by norm_num) hL1
    rw [div_le_iff₀ (by positivity)]
    have hL0 : (0 : ℝ) ≤ L := Nat.cast_nonneg L
    nlinarith [mul_le_mul_of_nonneg_left hc hL0]
  have := lntau_cert h1 h1' h2 h2' (by linarith) (by norm_num : (0 : ℝ) < 2) (by norm_num : (0 : ℝ) ≤ 9 / 2)
    (by norm_num : (207 / 1000 : ℝ) * 2 ≤ 1) (by norm_num) (by norm_num) hε hδ hμ
  rw [hu, hQ, h1f] at this
  exact this

/-- δ ≤ 1/4 for every L ≥ 1 from two linear conditions (Bernoulli: z^L ≥ 1 + L(z − 1)). -/
theorem delta_le {u c z : ℝ} (hu0 : 0 ≤ u) (hu1 : u ≤ 1) (hc : 0 ≤ c) (hz : 1 ≤ z)
    (h1 : 4 * u + 4 * c ≤ z) (h2 : 4 * c ≤ z - 1) {L : ℕ} (hL : 1 ≤ L) : (u ^ L + L * c) / z ^ L ≤ 1 / 4 := by
  have hpow : u ^ L ≤ u := pow_le_of_le_one hu0 hu1 (by omega)
  have hbern : 1 + (L : ℝ) * (z - 1) ≤ z ^ L := by
    have := one_add_mul_le_pow (show (-2 : ℝ) ≤ z - 1 by linarith) L
    rw [show (1 : ℝ) + (z - 1) = z by ring] at this
    linarith
  have hL1 : (1 : ℝ) ≤ L := by exact_mod_cast hL
  rw [div_le_iff₀ (by positivity)]
  nlinarith

/-- **Theorem 1′ with a numerical certificate**: the hypotheses of `lntau_cert` reduced to checks on numbers. -/
theorem lntau_inst {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 < 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 < 1)
    (hq : 0 < ρ1 ^ 2 * ρ2) {ε₀ z f : ℝ} (hε : ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ) ≤ ε₀) (hε₀ : 0 ≤ ε₀) (hz : 1 ≤ z)
    (hf : 0 ≤ f) (hu₀ : ε₀ * z ≤ 1)
    (hden : 0 < 1 - ε₀ * z - f / z ^ 2 * (ε₀ * z) ^ 3)
    (hcert : 1 + f / z ^ 2 * (1 + ε₀ * z + (ε₀ * z) ^ 2) ≤ (1 + f) * (1 - ε₀ * z - f / z ^ 2 * (ε₀ * z) ^ 3))
    (hc1 : 4 * (ε₀ * z) + 4 * (f / z ^ 2 * max ((ε₀ * z) ^ 3) ((ε₀ * z) ^ 6 * (1 + f))) ≤ z)
    (hc2 : 4 * (f / z ^ 2 * max ((ε₀ * z) ^ 3) ((ε₀ * z) ^ 6 * (1 + f))) ≤ z - 1)
    {μ : (line L).Living L → ℝ} {lam : ℝ}
    (hμ : ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).IsQSD μ lam) :
    L * Real.log z - Real.log ((ε₀ * z) ^ L + L * (f / z ^ 2 * max ((ε₀ * z) ^ 3) ((ε₀ * z) ^ 6 * (1 + f)))) -
        Real.log (4 * Real.log 2 + 2 * (L : ℝ) ^ 2 * Real.log (1 / ((ρ1 ^ 2 * ρ2 : ℚ) : ℝ))) ≤
      Real.log (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).lifetime μ) := by
  have hz0 : 0 < z := by linarith
  have hu0 : 0 ≤ ε₀ * z := mul_nonneg hε₀ hz0.le
  have hc0 : 0 ≤ f / z ^ 2 * max ((ε₀ * z) ^ 3) ((ε₀ * z) ^ 6 * (1 + f)) :=
    mul_nonneg (by positivity) (le_trans (pow_nonneg hu0 3) (le_max_left _ _))
  exact lntau_cert h1 h1' h2 h2' hq hz0 hf hu₀ hden hcert hε
    (delta_le hu0 hu₀ hc0 hz hc1 hc2 NeZero.one_le) hμ

/-- **Theorem 1′ at ε = 3/20** (rate ln 4.5 = 1.504, the paper's 1.504): certificate (9/2, 289/50). -/
theorem lntau_3_20 {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 < 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 < 1)
    (hq : 17 / 20 ≤ ρ1 ^ 2 * ρ2) {μ : (line L).Living L → ℝ} {lam : ℝ}
    (hμ : ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).IsQSD μ lam) :
    L * Real.log (9 / 2) - Real.log ((3 / 20 * (9 / 2) : ℝ) ^ L + L * ((289 / 50) / (9 / 2) ^ 2 *
          max ((3 / 20 * (9 / 2)) ^ 3) ((3 / 20 * (9 / 2)) ^ 6 * (1 + 289 / 50)))) -
        Real.log (4 * Real.log 2 + 2 * (L : ℝ) ^ 2 * Real.log (1 / ((ρ1 ^ 2 * ρ2 : ℚ) : ℝ))) ≤
      Real.log (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).lifetime μ) := by
  have hε : ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ) ≤ 3 / 20 := by
    rw [show (3 / 20 : ℝ) = ((3 / 20 : ℚ) : ℝ) by norm_num]
    exact_mod_cast (by linarith : 1 - ρ1 ^ 2 * ρ2 ≤ (3 : ℚ) / 20)
  exact lntau_inst h1 h1' h2 h2' (by linarith) hε (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num) (by norm_num) hμ

/-- **Theorem 1′ at ε = 1/20** (rate ln 17.9 = 2.885, the paper's 2.888): certificate (179/10, 721/50). -/
theorem lntau_1_20 {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 < 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 < 1)
    (hq : 19 / 20 ≤ ρ1 ^ 2 * ρ2) {μ : (line L).Living L → ℝ} {lam : ℝ}
    (hμ : ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).IsQSD μ lam) :
    L * Real.log (179 / 10) - Real.log ((1 / 20 * (179 / 10) : ℝ) ^ L + L * ((721 / 50) / (179 / 10) ^ 2 *
          max ((1 / 20 * (179 / 10)) ^ 3) ((1 / 20 * (179 / 10)) ^ 6 * (1 + 721 / 50)))) -
        Real.log (4 * Real.log 2 + 2 * (L : ℝ) ^ 2 * Real.log (1 / ((ρ1 ^ 2 * ρ2 : ℚ) : ℝ))) ≤
      Real.log (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).lifetime μ) := by
  have hε : ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ) ≤ 1 / 20 := by
    rw [show (1 / 20 : ℝ) = ((1 / 20 : ℚ) : ℝ) by norm_num]
    exact_mod_cast (by linarith : 1 - ρ1 ^ 2 * ρ2 ≤ (1 : ℚ) / 20)
  exact lntau_inst h1 h1' h2 h2' (by linarith) hε (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num) (by norm_num) hμ

/-- **Theorem 1′ at ε = 1/100** (rate ln 97 = 4.575, the paper's 4.585): certificate (97, 747/20). -/
theorem lntau_1_100 {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 < 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 < 1)
    (hq : 99 / 100 ≤ ρ1 ^ 2 * ρ2) {μ : (line L).Living L → ℝ} {lam : ℝ}
    (hμ : ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).IsQSD μ lam) :
    L * Real.log 97 - Real.log ((1 / 100 * 97 : ℝ) ^ L + L * ((747 / 20) / 97 ^ 2 *
          max ((1 / 100 * 97) ^ 3) ((1 / 100 * 97) ^ 6 * (1 + 747 / 20)))) -
        Real.log (4 * Real.log 2 + 2 * (L : ℝ) ^ 2 * Real.log (1 / ((ρ1 ^ 2 * ρ2 : ℚ) : ℝ))) ≤
      Real.log (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).lifetime μ) := by
  have hε : ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ) ≤ 1 / 100 := by
    rw [show (1 / 100 : ℝ) = ((1 / 100 : ℚ) : ℝ) by norm_num]
    exact_mod_cast (by linarith : 1 - ρ1 ^ 2 * ρ2 ≤ (1 : ℚ) / 100)
  exact lntau_inst h1 h1' h2 h2' (by linarith) hε (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num) (by norm_num) hμ

/-- **Theorem 1′ at ε = 1/50** (rate ln 47.95 = 3.870, the paper's 3.870): certificate (959/20, 199/5). -/
theorem lntau_1_50 {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 < 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 < 1)
    (hq : 49 / 50 ≤ ρ1 ^ 2 * ρ2) {μ : (line L).Living L → ℝ} {lam : ℝ}
    (hμ : ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).IsQSD μ lam) :
    L * Real.log (959 / 20) - Real.log ((1 / 50 * (959 / 20) : ℝ) ^ L + L * ((199 / 5) / (959 / 20) ^ 2 *
          max ((1 / 50 * (959 / 20)) ^ 3) ((1 / 50 * (959 / 20)) ^ 6 * (1 + 199 / 5)))) -
        Real.log (4 * Real.log 2 + 2 * (L : ℝ) ^ 2 * Real.log (1 / ((ρ1 ^ 2 * ρ2 : ℚ) : ℝ))) ≤
      Real.log (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).lifetime μ) := by
  have hε : ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ) ≤ 1 / 50 := by
    rw [show (1 / 50 : ℝ) = ((1 / 50 : ℚ) : ℝ) by norm_num]
    exact_mod_cast (by linarith : 1 - ρ1 ^ 2 * ρ2 ≤ (1 : ℚ) / 50)
  exact lntau_inst h1 h1' h2 h2' (by linarith) hε (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num) (by norm_num) hμ

end RowLife
end Gump
