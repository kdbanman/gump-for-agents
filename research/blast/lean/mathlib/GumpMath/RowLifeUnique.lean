/-
The quasi-stationary law of the line is unique (`research/blast/b2free/PROOF.md` §4: Lemma 5 (a), (b) and the
Darroch–Seneta argument, here `Gump.Chain.KilledChain.one_class` of `ChainInst.lean`).

  `full_to_all`    **Lemma 5 (a)**: from the full line every living state has positive one-step probability
                   (each cell is alive next iff one of its coins shows heads; choose the coins);
  `qsd_lam_pos`    every quasi-stationary law has λ > 0 (from every living state all coins heads keeps a live cell);
  `line_qsd_unique` for 0 < ρ1, ρ2 < 1: the line killed at its death has exactly one quasi-stationary law, and it
                   charges every living state.
-/
import GumpMath.RowLifeQSD
import GumpMath.ChainInst

set_option linter.unusedSectionVars false

namespace Gump
namespace RowLife
open Finset Skin Peierls Gump.Chain

variable {L : ℕ} [NeZero L]

/-- The coin pattern with coin 3i heads iff cell i of y is alive, every other coin tails. -/
def toCoins (L y : ℕ) : ℕ := bits (fun j => decide (j % 3 = 0) && y.testBit (j / 3)) (3 * L)

/-- From the full line, the coins `toCoins y` give exactly y. -/
theorem next_full_toCoins (y : St L) : (line L).next (full L) (toCoins L y) = y := by
  have hL : 0 < L := NeZero.pos L
  apply Nat.eq_of_testBit_eq
  intro i
  by_cases hi : i < L
  · rw [line_next_testBit hL _ _ hi]
    have hfull : ∀ j < L, (full L : ℕ).testBit j = true := fun j hj => by
      simp [full, Nat.testBit_two_pow_sub_one, line_A, hj]
    have hc : ∀ k < 3, (toCoins L y).testBit (3 * i + k) = (decide (k = 0) && (y : ℕ).testBit i) := by
      intro k hk
      simp only [toCoins, testBit_bits]
      have h1 : 3 * i + k < 3 * L := by omega
      have h2 : (3 * i + k) / 3 = i := by omega
      have h3 : (3 * i + k) % 3 = k % 3 := by omega
      simp [h1, h2, h3, Nat.mod_eq_of_lt hk]
    have hc0 := hc 0 (by norm_num); have hc1 := hc 1 (by norm_num); have hc2 := hc 2 (by norm_num)
    simp only [add_zero] at hc0
    simp only [bit, hfull _ (Nat.mod_lt _ hL), hfull i hi, hc0, hc1, hc2, ite_true]
    cases (y : ℕ).testBit i <;> simp
  · rw [Skin.next, testBit_bits]
    have hy : (y : ℕ) < 2 ^ i := lt_of_lt_of_le (by simpa [line_A] using y.2)
      (Nat.pow_le_pow_right (by norm_num) (by omega))
    simp [line_A, hi, Nat.testBit_lt_two_pow hy]

theorem toCoins_lt (y : ℕ) : toCoins L y < 2 ^ (line L).M := by
  rw [line_M]; exact bits_lt _ _

theorem bias_pos {ρ1 ρ2 : ℚ} (h1 : 0 < ρ1) (h2 : 0 < ρ2) (j : ℕ) : 0 < bias ρ1 ρ2 j := by
  unfold bias; split <;> assumption

theorem bias_lt_one {ρ1 ρ2 : ℚ} (h1 : ρ1 < 1) (h2 : ρ2 < 1) (j : ℕ) : bias ρ1 ρ2 j < 1 := by
  unfold bias; split <;> assumption

/-- **Lemma 5 (a)**: from the full line every state has positive one-step probability. -/
theorem full_to_all {ρ1 ρ2 : ℚ} (h1 : 0 < ρ1) (h1' : ρ1 < 1) (h2 : 0 < ρ2) (h2' : ρ2 < 1) (y : St L) :
    0 < (line L).P (bias ρ1 ρ2) (full L) y :=
  (line L).P_pos_of_next (bias_pos h1 h2) (bias_lt_one h1' h2') (toCoins_lt (L := L) y)
    (next_full_toCoins y)

/-- **The quasi-stationary law of the line is unique** (and positive), for 0 < ρ1, ρ2 < 1. -/
theorem line_qsd_unique {ρ1 ρ2 : ℚ} (h1 : 0 < ρ1) (h1' : ρ1 < 1) (h2 : 0 < ρ2) (h2' : ρ2 < 1) :
    ∃ μ lam, ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1.le h2.le) (bias_le_one h1'.le h2'.le)).IsQSD μ lam ∧
      0 < lam ∧ (∀ x, 0 < μ x) ∧
      ∀ ν lam', ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1.le h2.le)
        (bias_le_one h1'.le h2'.le)).IsQSD ν lam' → ν = μ ∧ lam' = lam := by
  set K := (line L).killed (bias ρ1 ρ2) L (bias_nonneg h1.le h2.le) (bias_le_one h1'.le h2'.le)
  have hqL : (0 : ℝ) < ((((ρ1 ^ 2 * ρ2) ^ L : ℚ)) : ℝ) := by
    have : (0 : ℚ) < (ρ1 ^ 2 * ρ2) ^ L := by positivity
    exact_mod_cast this
  have hu : ∀ y, 0 < K.Q fullL y := fun y => by
    have e := killed_pow h1.le h1'.le h2.le h2'.le 1 fullL y
    rw [pow_one, pow_one] at e
    rw [e]
    have := full_to_all (L := L) h1 h1' h2 h2' y.1
    have h' : (0 : ℝ) < (((line L).P (bias ρ1 ρ2) (full L) y.1 : ℚ) : ℝ) := by exact_mod_cast this
    exact h'
  have hreach : ∀ x, K.CanSurvive x → ∃ k, 0 < (K.Q ^ k) x fullL := fun x _ => by
    refine ⟨L / 2, ?_⟩
    rw [killed_pow h1.le h1'.le h2.le h2'.le]
    exact lt_of_lt_of_le (pow_pos hqL _) (reach_full h1.le h1'.le h2.le h2'.le x.1 ((living_iff x.1).mp x.2))
  obtain ⟨μ, lam, hμ, hlam, hpos, huniq⟩ := KilledChain.one_class K fullL hu hreach
  refine ⟨μ, lam, hμ, hlam, hpos, fun ν lam' hν => huniq ν lam' hν ?_⟩
  -- every quasi-stationary law has λ' > 0: all coins heads keeps a live cell
  have hdil : ∀ x : (line L).Living L, (dil x.1 : ℕ) % 2 ^ L ≠ 0 := fun x => by
    rw [living_iff]
    obtain ⟨i, hi⟩ := (living_iff x.1).mp x.2
    exact ⟨i, (dil_live _ _).mpr (Or.inr (Or.inl hi))⟩
  have hstay : ∀ x : (line L).Living L, ((((ρ1 ^ 2 * ρ2) ^ L : ℚ)) : ℝ) ≤ ∑ y, K.Q x y := fun x => by
    have e := killed_pow h1.le h1'.le h2.le h2'.le 1 x ⟨dil x.1, hdil x⟩
    rw [pow_one, pow_one] at e
    calc ((((ρ1 ^ 2 * ρ2) ^ L : ℚ)) : ℝ) ≤ PL ρ1 ρ2 x.1 (dil x.1) := P_dil h1.le h1'.le h2.le h2'.le x.1
      _ = K.Q x ⟨dil x.1, hdil x⟩ := e.symm
      _ ≤ ∑ y, K.Q x y :=
        single_le_sum (f := fun y => K.Q x y) (fun y _ => K.nonneg x y)
          (mem_univ (⟨dil x.1, hdil x⟩ : (line L).Living L))
  have e1 : ∑ y, ∑ x, ν x * K.Q x y = lam' := by simp_rw [hν.eigen, ← mul_sum, hν.total, mul_one]
  rw [sum_comm] at e1
  obtain ⟨x₀, hx₀⟩ := exists_pos_of_isProb hν.isProb
  have : 0 < ∑ x, ν x * ∑ y, K.Q x y := by
    refine lt_of_lt_of_le (mul_pos hx₀ (lt_of_lt_of_le hqL (hstay x₀))) ?_
    exact single_le_sum (f := fun x => ν x * ∑ y, K.Q x y)
      (fun x _ => mul_nonneg (hν.nonneg x) (sum_nonneg fun y _ => K.nonneg x y)) (mem_univ x₀)
  simp only [mul_sum] at this
  linarith

end RowLife
end Gump
