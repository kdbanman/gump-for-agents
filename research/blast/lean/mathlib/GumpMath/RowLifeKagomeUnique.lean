/-
The quasi-stationary law of the kagome row over shared coins is unique (`research/blast/b2free/PROOF.md` §6: Lemma 5 (a)
for the row, "for a pair of one cube all four patterns have positive probability").

  `fullR_to_all`     from the full row every state has positive one-step probability (each cell's private coin one
                     layer in decides it, the shared coin and the deeper coins tails);
  `row_qsd_unique`   for 0 < ρ1, ρ2 < 1 the row killed at its death has exactly one quasi-stationary law, positive
                     on every living state.
-/
import GumpMath.RowLifeKagomeQSD
import GumpMath.ChainInst

set_option linter.unusedSectionVars false

namespace Gump
namespace RowLife
namespace Row
open Finset Skin Peierls Gump.Chain

variable {N : ℕ} [NeZero N]

/-- The coins with the private coin one layer in of cell m heads iff m is alive in y, every other coin tails. -/
def toCoinsR (N y : ℕ) : ℕ :=
  bits (fun j => (decide (j % 5 = 1) && y.testBit (2 * (j / 5))) || (decide (j % 5 = 3) && y.testBit (2 * (j / 5) + 1)))
    (5 * N)

theorem next_fullR_toCoins (y : StR N) : (row N).next (fullR N) (toCoinsR N y) = y := by
  have hN : 0 < N := NeZero.pos N
  apply Nat.eq_of_testBit_eq
  intro m
  by_cases hm : m < 2 * N
  · rw [rowR_next hN _ _ hm]
    have hfull : ∀ j < 2 * N, (fullR N : ℕ).testBit j = true := fun j hj => by
      simp [fullR, Nat.testBit_two_pow_sub_one, row_A, hj]
    have hc : ∀ r < 5, (toCoinsR N y).testBit (5 * (m / 2) + r) =
        ((decide (r = 1) && (y : ℕ).testBit (2 * (m / 2))) || (decide (r = 3) && (y : ℕ).testBit (2 * (m / 2) + 1))) := by
      intro r hr
      simp only [toCoinsR, testBit_bits]
      have h1 : 5 * (m / 2) + r < 5 * N := by omega
      have h2 : (5 * (m / 2) + r) / 5 = m / 2 := by omega
      have h3 : (5 * (m / 2) + r) % 5 = r := by omega
      simp [h1, h2, h3]
    have hc0 := hc 0 (by norm_num); have hc1 := hc 1 (by norm_num); have hc2 := hc 2 (by norm_num)
    have hc3 := hc 3 (by norm_num); have hc4 := hc 4 (by norm_num)
    simp only [add_zero] at hc0
    unfold bR
    simp only [bit, hfull _ (Nat.mod_lt _ (by omega)), hfull m hm, hc0, hc1, hc2, hc3, hc4, ite_true]
    rcases Nat.even_or_odd' m with ⟨k, rfl | rfl⟩
    · have e1 : 2 * k / 2 = k := by omega
      simp only [show 2 * k % 2 = 0 by omega, e1, ite_true]
      cases (y : ℕ).testBit (2 * k) <;> simp
    · have e1 : (2 * k + 1) / 2 = k := by omega
      simp only [show (2 * k + 1) % 2 = 1 by omega, e1, one_ne_zero, ite_false]
      cases (y : ℕ).testBit (2 * k + 1) <;> simp
  · rw [Skin.next, testBit_bits]
    have hy : (y : ℕ) < 2 ^ m := lt_of_lt_of_le (by simpa [row_A] using y.2)
      (Nat.pow_le_pow_right (by norm_num) (by omega))
    simp [row_A, hm, Nat.testBit_lt_two_pow hy]

theorem biasR_pos {ρ1 ρ2 : ℚ} (h1 : 0 < ρ1) (h2 : 0 < ρ2) (j : ℕ) : 0 < biasR ρ1 ρ2 j := by
  unfold biasR; split <;> assumption

theorem biasR_lt_one {ρ1 ρ2 : ℚ} (h1 : ρ1 < 1) (h2 : ρ2 < 1) (j : ℕ) : biasR ρ1 ρ2 j < 1 := by
  unfold biasR; split <;> assumption

theorem fullR_to_all {ρ1 ρ2 : ℚ} (h1 : 0 < ρ1) (h1' : ρ1 < 1) (h2 : 0 < ρ2) (h2' : ρ2 < 1) (y : StR N) :
    0 < (row N).P (biasR ρ1 ρ2) (fullR N) y :=
  (row N).P_pos_of_next (biasR_pos h1 h2) (biasR_lt_one h1' h2') (by rw [row_M]; exact bits_lt _ _)
    (next_fullR_toCoins y)

/-- **The quasi-stationary law of the row over shared coins is unique** (and positive), for 0 < ρ1, ρ2 < 1. -/
theorem row_qsd_unique {ρ1 ρ2 : ℚ} (h1 : 0 < ρ1) (h1' : ρ1 < 1) (h2 : 0 < ρ2) (h2' : ρ2 < 1) :
    ∃ μ lam, ((row N).killed (biasR ρ1 ρ2) (2 * N) (biasR_nonneg h1.le h2.le)
        (biasR_le_one h1'.le h2'.le)).IsQSD μ lam ∧
      0 < lam ∧ (∀ x, 0 < μ x) ∧
      ∀ ν lam', ((row N).killed (biasR ρ1 ρ2) (2 * N) (biasR_nonneg h1.le h2.le)
        (biasR_le_one h1'.le h2'.le)).IsQSD ν lam' → ν = μ ∧ lam' = lam := by
  set K := (row N).killed (biasR ρ1 ρ2) (2 * N) (biasR_nonneg h1.le h2.le) (biasR_le_one h1'.le h2'.le)
  have hqL : (0 : ℝ) < ((((ρ1 ^ 3 * ρ2 ^ 2) ^ N : ℚ)) : ℝ) := by
    have : (0 : ℚ) < (ρ1 ^ 3 * ρ2 ^ 2) ^ N := by positivity
    exact_mod_cast this
  have hu : ∀ y, 0 < K.Q fullLR y := fun y => by
    have e := killed_powR h1.le h1'.le h2.le h2'.le 1 fullLR y
    rw [pow_one, pow_one] at e
    rw [e]
    have := fullR_to_all (N := N) h1 h1' h2 h2' y.1
    have h' : (0 : ℝ) < (((row N).P (biasR ρ1 ρ2) (fullR N) y.1 : ℚ) : ℝ) := by exact_mod_cast this
    exact h'
  have hreach : ∀ x, K.CanSurvive x → ∃ k, 0 < (K.Q ^ k) x fullLR := fun x _ => by
    refine ⟨N, ?_⟩
    rw [killed_powR h1.le h1'.le h2.le h2'.le]
    exact lt_of_lt_of_le (pow_pos hqL _)
      (reach_fullR h1.le h1'.le h2.le h2'.le x.1 ((living_iffR x.1).mp x.2))
  obtain ⟨μ, lam, hμ, hlam, hpos, huniq⟩ := KilledChain.one_class K fullLR hu hreach
  refine ⟨μ, lam, hμ, hlam, hpos, fun ν lam' hν => huniq ν lam' hν ?_⟩
  have hdil : ∀ x : (row N).Living (2 * N), (dilR x.1 : ℕ) % 2 ^ (2 * N) ≠ 0 := fun x => by
    rw [living_iffR]
    obtain ⟨i, hi⟩ := (living_iffR x.1).mp x.2
    exact ⟨i, (dil_liveR _ _).mpr (Or.inr (Or.inl hi))⟩
  have hstay : ∀ x : (row N).Living (2 * N), ((((ρ1 ^ 3 * ρ2 ^ 2) ^ N : ℚ)) : ℝ) ≤ ∑ y, K.Q x y := fun x => by
    have e := killed_powR h1.le h1'.le h2.le h2'.le 1 x ⟨dilR x.1, hdil x⟩
    rw [pow_one, pow_one] at e
    calc ((((ρ1 ^ 3 * ρ2 ^ 2) ^ N : ℚ)) : ℝ) ≤ PR ρ1 ρ2 x.1 (dilR x.1) := P_dilR h1.le h1'.le h2.le h2'.le x.1
      _ = K.Q x ⟨dilR x.1, hdil x⟩ := e.symm
      _ ≤ ∑ y, K.Q x y :=
        single_le_sum (f := fun y => K.Q x y) (fun y _ => K.nonneg x y)
          (mem_univ (⟨dilR x.1, hdil x⟩ : (row N).Living (2 * N)))
  have e1 : ∑ y, ∑ x, ν x * K.Q x y = lam' := by simp_rw [hν.eigen, ← mul_sum, hν.total, mul_one]
  rw [sum_comm] at e1
  obtain ⟨x₀, hx₀⟩ := exists_pos_of_isProb hν.isProb
  have : 0 < ∑ x, ν x * ∑ y, K.Q x y := by
    refine lt_of_lt_of_le (mul_pos hx₀ (lt_of_lt_of_le hqL (hstay x₀))) ?_
    exact single_le_sum (f := fun x => ν x * ∑ y, K.Q x y)
      (fun x _ => mul_nonneg (hν.nonneg x) (sum_nonneg fun y _ => K.nonneg x y)) (mem_univ x₀)
  simp only [mul_sum] at this
  linarith

end Row
end RowLife
end Gump
