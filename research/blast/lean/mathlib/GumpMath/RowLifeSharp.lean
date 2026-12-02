/-
**Theorem 1 of `research/blast/b2free/PROOF.md` with the paper's constants, machine-checked.**

With the root read from a parent (`RowLifeRoot.lean`), the survival bound is the paper's Corollary 3,
P(T = t) ≤ (2ε)^L (1 + L/4) at every t, for every L ≥ 1, and the lower bound on ln τ holds for every L ≥ 3 in the
paper's form:

  `line_peierls2`  from the full line, P(alive at t, dead at t + 1) ≤ (2ε)^L·(1 + L/4), if ρ1²ρ2 ≥ 4/5;
  `dead_le2`       P_full(dead at generation n) ≤ n·(2ε)^L·(1 + L/4);
  `lntau_of_dead`  for any δ ∈ (0, 1/4] with P_full(dead at n) ≤ n·δ for every n, every quasi-stationary law has
                   ln τ ≥ ln(1/δ) − ln(4 ln 2 + 4·⌊L/2⌋·L·ln(1/q))  (Theorem 1′ (ii));
  `lntau_paper`    **L·ln(1/(2ε)) − ln(1 + L/4) − ln(4 ln 2 + 2L²·ln(1/q)) ≤ ln τ ≤ L·ln(1/β)** for every L ≥ 3,
                   every quasi-stationary law, and a dominant one exists: the statement of Theorem 1.
-/
import GumpMath.RowLifeQSD
import GumpMath.RowLifeRoot

set_option linter.unusedSectionVars false

namespace Gump
namespace RowLife
open Finset Skin Peierls Gump.Chain

variable {L : ℕ} [NeZero L]

/-- **Corollary 3 of the paper, machine-checked**: if ρ1²ρ2 ≥ 4/5 (ε = 1 − ρ1²ρ2 ∈ (0, 1/5]), from the full line,
for every L ≥ 1 and every generation t, P(alive at t, all dead at t + 1) ≤ (2ε)^L·(1 + L/4). -/
theorem line_peierls2 {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1)
    (hq : 4 / 5 ≤ ρ1 ^ 2 * ρ2) (hq1 : ρ1 ^ 2 * ρ2 < 1) (t : ℕ) :
    ∑ y, (PL (L := L) ρ1 ρ2 ^ t) (full L) y *
        (ind (∃ i, liveL y i = true) * ∑ x, PL ρ1 ρ2 y x * ind (∀ i, dry liveL x i)) ≤
      (2 * ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ)) ^ L * (1 + L / 4) := by
  obtain ⟨hP0, hD, hH⟩ := line_hyps (L := L) h1 h1' h2 h2'
  set ε : ℝ := ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ)
  have hε : 0 < ε := by simp only [ε]; exact_mod_cast (by linarith : (0 : ℚ) < 1 - ρ1 ^ 2 * ρ2)
  have hε5 : ε ≤ 1 / 5 := by
    simp only [ε]; rw [show (1 / 5 : ℝ) = ((1 / 5 : ℚ) : ℝ) by norm_num]
    exact_mod_cast (by linarith : 1 - ρ1 ^ 2 * ρ2 ≤ (1 : ℚ) / 5)
  obtain ⟨hden, hcert⟩ := cert_fifth hε hε5
  have hz : 0 < 1 / (2 * ε) := by positivity
  have hu : ε * (1 / (2 * ε)) = 1 / 2 := by field_simp
  have hdeath := death2_le liveL (PL ρ1 ρ2) hε.le (by linarith) hP0 hD hH (full L) full_live t
  have hgf := death2_gf (L := L) hε.le hz (by norm_num) (by rw [hu]; norm_num) hden hcert t
  rw [hu] at hgf
  have hM : max ((1 / 2 : ℝ) ^ 3) ((1 / 2) ^ 6 * (1 + 5)) = 1 / 8 := by norm_num
  have hQ : (5 : ℝ) / (1 / (2 * ε)) ^ 2 = 20 * ε ^ 2 := by field_simp; ring
  rw [hM, hQ] at hgf
  set S := ∑ i ∈ range (L - 3), Wseq ε t (i + 1 + 2) * rootW ε (Wseq ε t) L i
  have hzL : (1 / (2 * ε)) ^ L * (2 * ε) ^ L = 1 := by rw [← mul_pow]; field_simp; simp
  have hS : S ≤ 20 * ε ^ 2 * (1 / 8) * (2 * ε) ^ L := by
    have := mul_le_mul_of_nonneg_right hgf (by positivity : (0 : ℝ) ≤ (2 * ε) ^ L)
    rwa [mul_assoc, hzL, mul_one] at this
  refine hdeath.trans ?_
  have hεL : ε ^ L ≤ (2 * ε) ^ L := pow_le_pow_left₀ hε.le (by linarith) L
  have hε2 : 20 * ε ^ 2 * (1 / 8) ≤ 1 / 4 := by nlinarith
  have hL0 : (0 : ℝ) ≤ L := Nat.cast_nonneg L
  have h2L : 0 ≤ (2 * ε) ^ L := by positivity
  calc ε ^ L + L * S ≤ (2 * ε) ^ L + L * (20 * ε ^ 2 * (1 / 8) * (2 * ε) ^ L) :=
        add_le_add hεL (mul_le_mul_of_nonneg_left hS hL0)
    _ ≤ (2 * ε) ^ L + L * (1 / 4 * (2 * ε) ^ L) := by gcongr
    _ = (2 * ε) ^ L * (1 + L / 4) := by ring

theorem dead_le2 {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1)
    (hq : 4 / 5 ≤ ρ1 ^ 2 * ρ2) (hq1 : ρ1 ^ 2 * ρ2 < 1) (n : ℕ) :
    deadP (L := L) ρ1 ρ2 n ≤ n * ((2 * ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ)) ^ L * (1 + L / 4)) := by
  induction n with
  | zero => rw [deadP_zero h1 h1' h2 h2']; simp
  | succ n ih =>
    rw [deadP_succ h1 h1' h2 h2', Nat.cast_succ, add_mul, one_mul]
    exact add_le_add ih (line_peierls2 h1 h1' h2 h2' hq hq1 n)

/-- **Theorem 1′ (ii)**: a per-generation survival bound δ ≤ 1/4 gives ln τ ≥ ln(1/δ) − ln(4 ln 2 + 4⌊L/2⌋L ln(1/q))
for every quasi-stationary law (ρ1, ρ2 < 1, q = ρ1²ρ2 > 0). -/
theorem lntau_of_dead {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 < 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 < 1)
    (hq : 0 < ρ1 ^ 2 * ρ2) {δ : ℝ} (hδ0 : 0 < δ) (hδ : δ ≤ 1 / 4)
    (hdead : ∀ n, deadP (L := L) ρ1 ρ2 n ≤ n * δ) {μ : (line L).Living L → ℝ} {lam : ℝ}
    (hμ : ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).IsQSD μ lam) :
    -Real.log δ - Real.log (4 * Real.log 2 + 4 * ((L / 2 : ℕ) : ℝ) * L * Real.log (1 / ((ρ1 ^ 2 * ρ2 : ℚ) : ℝ))) ≤
      Real.log (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).lifetime μ) := by
  set K := (line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)
  have hq1 : ρ1 ^ 2 * ρ2 < 1 := by
    calc ρ1 ^ 2 * ρ2 ≤ ρ1 ^ 2 * 1 := by gcongr
      _ < 1 := by nlinarith
  set q : ℝ := ((ρ1 ^ 2 * ρ2 : ℚ) : ℝ)
  have hq0 : 0 < q := by simp only [q]; exact_mod_cast hq
  have hqle : q ≤ 1 := by simp only [q]; exact_mod_cast hq1.le
  set n := ⌊1 / (2 * δ)⌋₊
  have hn_le : (n : ℝ) ≤ 1 / (2 * δ) := Nat.floor_le (by positivity)
  have hn_ge : 1 / (4 * δ) ≤ (n : ℝ) := by
    have := Nat.sub_one_lt_floor (1 / (2 * δ))
    have h4 : 1 ≤ 1 / (4 * δ) := by rw [le_div_iff₀ (by positivity)]; linarith
    have : 1 / (2 * δ) = 2 * (1 / (4 * δ)) := by field_simp; ring
    linarith
  have hn1 : (1 : ℝ) ≤ n := le_trans (by rw [le_div_iff₀ (by positivity)]; linarith) hn_ge
  have hnδ : n * δ ≤ 1 / 2 := by
    calc n * δ ≤ 1 / (2 * δ) * δ := by gcongr
      _ = 1 / 2 := by field_simp
  set s0 := L / 2
  have hpow := lam_pow_ge h1 h1'.le h2 h2'.le hμ n
  set c : ℝ := ((((ρ1 ^ 2 * ρ2) ^ L : ℚ)) : ℝ) ^ s0
  have hc : c = q ^ (L * s0) := by simp only [c, q]; push_cast; ring
  have hc0 : 0 < c := by rw [hc]; positivity
  have hlam : c / 2 ≤ lam ^ (s0 + n) := by
    refine le_trans ?_ hpow
    have : deadP (L := L) ρ1 ρ2 n ≤ 1 / 2 := (hdead n).trans hnδ
    nlinarith
  have hlam0 : 0 < lam := by
    rcases (hμ.lam_nonneg).lt_or_eq with h | h
    · exact h
    · exfalso
      have hn1' : 1 ≤ n := by exact_mod_cast hn1
      rw [← h, zero_pow (by omega)] at hlam
      linarith
  have hhaz := hazard_ge h1 h1'.le h2 h2'.le hμ
  have hβ : 0 < ((((1 - ρ1) ^ 2 * (1 - ρ2) : ℚ)) : ℝ) ^ L := by
    have : (0 : ℚ) < (1 - ρ1) ^ 2 * (1 - ρ2) := by
      have : 0 < 1 - ρ1 := by linarith
      have : 0 < 1 - ρ2 := by linarith
      positivity
    positivity
  have hlam1 : lam < 1 := by have := hμ.lam_eq; linarith
  set C : ℝ := Real.log 2 + s0 * L * Real.log (1 / q)
  have hlogq : 0 ≤ Real.log (1 / q) := Real.log_nonneg (by rw [le_div_iff₀ hq0]; linarith)
  have hC : 0 < C := by
    have : 0 < Real.log 2 := Real.log_pos (by norm_num)
    positivity
  have hlog : (s0 + n) * (-Real.log lam) ≤ C := by
    have := Real.log_le_log (by positivity) hlam
    rw [Real.log_pow, Real.log_div hc0.ne' (by norm_num), hc, Real.log_pow] at this
    simp only [C, one_div, Real.log_inv]
    push_cast at this ⊢
    nlinarith
  have hneglog : 1 - lam ≤ -Real.log lam := by
    have := Real.log_le_sub_one_of_pos hlam0; linarith
  have hlognn : 0 ≤ -Real.log lam := by
    have := Real.log_nonpos hlam0.le hlam1.le; linarith
  have h1l : 1 - lam ≤ 4 * δ * C := by
    have h' : (n : ℝ) * (1 - lam) ≤ C := by
      calc (n : ℝ) * (1 - lam) ≤ n * (-Real.log lam) := by gcongr
        _ ≤ (s0 + n) * (-Real.log lam) := by
            gcongr; have : (0 : ℝ) ≤ s0 := Nat.cast_nonneg _; linarith
        _ ≤ C := hlog
    have hn0 : (0 : ℝ) < n := by linarith
    have : 1 - lam ≤ C / n := by rw [le_div_iff₀ hn0]; linarith
    refine this.trans ?_
    rw [div_le_iff₀ hn0]
    have : 1 ≤ 4 * δ * n := by
      have := mul_le_mul_of_nonneg_left hn_ge (by positivity : (0 : ℝ) ≤ 4 * δ)
      rwa [show 4 * δ * (1 / (4 * δ)) = 1 by field_simp] at this
    nlinarith
  have hhpos : 0 < K.hazard μ := by have := hμ.lam_eq; linarith
  have hτ : K.lifetime μ = 1 / (1 - lam) := by
    rw [hμ.lifetime_eq hhpos]; congr 1; have := hμ.lam_eq; linarith
  have hτge : 1 / (4 * δ * C) ≤ K.lifetime μ := by
    rw [hτ]; exact one_div_le_one_div_of_le (by linarith) h1l
  have hfin := Real.log_le_log (by positivity) hτge
  have h4C : 4 * Real.log 2 + 4 * ((L / 2 : ℕ) : ℝ) * L * Real.log (1 / q) = 4 * C := by simp only [C, s0]; ring
  have hlast : Real.log (1 / (4 * δ * C)) = -(Real.log δ + Real.log (4 * C)) := by
    rw [one_div, Real.log_inv, show 4 * δ * C = δ * (4 * C) by ring, Real.log_mul hδ0.ne' (by positivity)]
  rw [h4C]
  linarith

theorem small_L3 (L : ℕ) (hL : 3 ≤ L) : (2 / 5 : ℝ) ^ L * (1 + L / 4) ≤ 1 / 4 := by
  induction L, hL using Nat.le_induction with
  | base => norm_num
  | succ k hk ih =>
    have hk' : (3 : ℝ) ≤ k := by exact_mod_cast hk
    push_cast
    have ha : (1 + ((k : ℝ) + 1) / 4) ≤ 8 / 7 * (1 + k / 4) := by linarith
    calc (2 / 5 : ℝ) ^ (k + 1) * (1 + ((k : ℝ) + 1) / 4) ≤ (2 / 5) ^ (k + 1) * (8 / 7 * (1 + k / 4)) := by gcongr
      _ = (2 / 5) * (8 / 7) * ((2 / 5) ^ k * (1 + k / 4)) := by ring
      _ ≤ (2 / 5) * (8 / 7) * (1 / 4) := by gcongr
      _ ≤ 1 / 4 := by norm_num

/-- **Theorem 1 of the paper, as stated there, machine-checked.** On the line of L ≥ 3 cells of gump over fresh
coins (the one-period quotient, `RowLifeDef.line`), 0 ≤ ρ1, ρ2 < 1 and q = ρ1²ρ2 ≥ 4/5, ε = 1 − q,
β = (1 − ρ1)²(1 − ρ2): the line killed at its death has a dominant quasi-stationary law, and every quasi-stationary
law has
  L·ln(1/(2ε)) − ln(1 + L/4) − ln(4 ln 2 + 2L²·ln(1/q)) ≤ ln τ ≤ L·ln(1/β). -/
theorem lntau_paper {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 < 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 < 1)
    (hq : 4 / 5 ≤ ρ1 ^ 2 * ρ2) (hL3 : 3 ≤ L) :
    (∃ μ lam, ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2)
      (bias_le_one h1'.le h2'.le)).IsDominantQSD μ lam) ∧
    ∀ {μ : (line L).Living L → ℝ} {lam : ℝ},
      ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).IsQSD μ lam →
      (L : ℝ) * Real.log (1 / (2 * ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ))) - Real.log (1 + L / 4) -
          Real.log (4 * Real.log 2 + 2 * (L : ℝ) ^ 2 * Real.log (1 / ((ρ1 ^ 2 * ρ2 : ℚ) : ℝ))) ≤
        Real.log (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).lifetime μ) ∧
      Real.log (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).lifetime μ) ≤
        L * Real.log (1 / (((1 - ρ1) ^ 2 * (1 - ρ2) : ℚ) : ℝ)) := by
  have hq1 : ρ1 ^ 2 * ρ2 < 1 := by
    calc ρ1 ^ 2 * ρ2 ≤ ρ1 ^ 2 * 1 := by gcongr
      _ < 1 := by nlinarith
  refine ⟨?_, fun {μ lam} hμ => ⟨?_, ?_⟩⟩
  · have : Nonempty ((line L).Living L) := ⟨fullL⟩
    exact (line L).exists_dominant _ _ _ _
  rotate_left
  · have hβ : (0 : ℚ) < (1 - ρ1) ^ 2 * (1 - ρ2) := by
      have : 0 < 1 - ρ1 := by linarith
      have : 0 < 1 - ρ2 := by linarith
      positivity
    exact (lifetime_le (NeZero.pos L) h1 h1'.le h2 h2'.le hβ hμ).2
  set ε : ℝ := ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ)
  set q : ℝ := ((ρ1 ^ 2 * ρ2 : ℚ) : ℝ)
  have hε : 0 < ε := by simp only [ε]; exact_mod_cast (by linarith : (0 : ℚ) < 1 - ρ1 ^ 2 * ρ2)
  have hε5 : ε ≤ 1 / 5 := by
    simp only [ε]; rw [show (1 / 5 : ℝ) = ((1 / 5 : ℚ) : ℝ) by norm_num]
    exact_mod_cast (by linarith : 1 - ρ1 ^ 2 * ρ2 ≤ (1 : ℚ) / 5)
  have hq0 : 0 < q := by simp only [q]; exact_mod_cast (by linarith : (0 : ℚ) < ρ1 ^ 2 * ρ2)
  have hqle : q ≤ 1 := by simp only [q]; exact_mod_cast hq1.le
  set δ : ℝ := (2 * ε) ^ L * (1 + L / 4)
  have hδ0 : 0 < δ := by positivity
  have hδ : δ ≤ 1 / 4 := by
    have h2e : (2 * ε) ^ L ≤ (2 / 5) ^ L := pow_le_pow_left₀ (by positivity) (by linarith) L
    calc δ ≤ (2 / 5) ^ L * (1 + L / 4) := mul_le_mul_of_nonneg_right h2e (by positivity)
      _ ≤ 1 / 4 := small_L3 L hL3
  have hmain := lntau_of_dead h1 h1' h2 h2' (by linarith) hδ0 hδ
    (fun n => dead_le2 h1 h1'.le h2 h2'.le hq hq1 n) hμ
  have hlogq : 0 ≤ Real.log (1 / q) := Real.log_nonneg (by rw [le_div_iff₀ hq0]; linarith)
  have hs0 : 4 * ((L / 2 : ℕ) : ℝ) * L ≤ 2 * (L : ℝ) ^ 2 := by
    have : (((L / 2 : ℕ) : ℝ)) * 2 ≤ L := by exact_mod_cast Nat.div_mul_le_self L 2
    nlinarith [Nat.cast_nonneg (α := ℝ) L]
  have hpos : 0 < 4 * Real.log 2 + 4 * ((L / 2 : ℕ) : ℝ) * L * Real.log (1 / q) := by
    have : 0 < Real.log 2 := Real.log_pos (by norm_num)
    positivity
  have hmono : Real.log (4 * Real.log 2 + 4 * ((L / 2 : ℕ) : ℝ) * L * Real.log (1 / q)) ≤
      Real.log (4 * Real.log 2 + 2 * (L : ℝ) ^ 2 * Real.log (1 / q)) :=
    Real.log_le_log hpos (by nlinarith)
  have hδlog : Real.log δ = L * Real.log (2 * ε) + Real.log (1 + L / 4) := by
    simp only [δ]; rw [Real.log_mul (by positivity) (by positivity), Real.log_pow]
  have hlog1 : Real.log (1 / (2 * ε)) = -Real.log (2 * ε) := by rw [one_div, Real.log_inv]
  rw [hlog1]
  linarith

end RowLife
end Gump
