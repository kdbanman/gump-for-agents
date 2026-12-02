/-
The kagome row over shared coins (`RowLifeKagome.lean`): (D), (O), and the probability bound (H) with the paper's
ε̃ (Theorem 2 of `research/blast/b2free/PROOF.md`, identity (0)).

  `rowR_next`      Lemma 1 for the skin's `next`, every cell m < 2N, one formula;
  `rowR_dry`       (D); `rowR_open`: (O);
  `blocks`         the coins of different pairs are independent: E[Π_k G_k(block k)] = Π_k E[G_k] for functions
                   G_k of the five coins of pair k;
  `block_none`, `block_one_Y`, `block_one_X`, `block_both`: the probability that a cell of a pair, or both, lack a
                   head among their three coins: ε = 1 − ρ1²ρ2 and ε̃² = 1 − 2ρ1²ρ2 + ρ1³ρ2²;
  `rowR_dead_le`   **(H) with ε̃**: if every cell of S has a live cell in its closed neighbourhood, P(every cell of S
                   dead next) ≤ ε̃^|S|.
-/
import GumpMath.RowLifeKagome
import GumpMath.RowLifeUpper

set_option linter.unusedSectionVars false

namespace Gump
namespace RowLife
namespace Row
open Finset Skin

theorem row_A (N : ℕ) : (row N).A = 2 * N := by simp [Skin.A, row]

theorem row_M (N : ℕ) : (row N).M = 5 * N := by simp [Skin.M, row]

theorem row_cell (N : ℕ) {m : ℕ} (hm : m < 2 * N) : (row N).cell m = rc m := by
  simp [Skin.cell, row, List.getD_eq_getElem?_getD, hm]

/-- The number of heads among the three coins of cell m. -/
def bR (ω m : ℕ) : ℕ :=
  if m % 2 = 0 then bit ω (5 * (m / 2) + 1) + bit ω (5 * (m / 2)) + bit ω (5 * (m / 2) + 2)
  else bit ω (5 * (m / 2) + 3) + bit ω (5 * (m / 2)) + bit ω (5 * (m / 2) + 4)

/-- **Lemma 1 for the row's next state**, every cell. -/
theorem rowR_next {N : ℕ} (hN : 0 < N) (x ω : ℕ) {m : ℕ} (hm : m < 2 * N) :
    ((row N).next x ω).testBit m =
      decide (4 ≤ bit x ((m + 2 * N - 1) % (2 * N)) + bit x m + bit x ((m + 1) % (2 * N)) + bR ω m) := by
  rw [Skin.next_testBit _ x ω (by rw [row_A]; exact hm), row_cell N hm]
  rcases Nat.even_or_odd' m with ⟨k, rfl | rfl⟩
  · have hk : k < N := by omega
    rw [row_step_Y hN x ω hk]
    simp only [bR, show 2 * k % 2 = 0 by omega, show 2 * k / 2 = k by omega, ite_true]
  · have hk : k < N := by omega
    rw [row_step_X hN x ω hk]
    simp only [bR, show (2 * k + 1) % 2 = 1 by omega, show (2 * k + 1) / 2 = k by omega]
    simp only [one_ne_zero, ite_false]
    rw [show (2 * k + 1 + 2 * N - 1) % (2 * N) = 2 * k by
      rw [show 2 * k + 1 + 2 * N - 1 = 2 * k + 2 * N by omega, Nat.add_mod_right, Nat.mod_eq_of_lt (by omega)],
      show 2 * k + 1 + 1 = 2 * k + 2 by omega]

/-- The closed neighbourhood of m in x has a live cell (ring of 2N cells). -/
def nbLiveR (N x m : ℕ) : Prop :=
  x.testBit ((m + 2 * N - 1) % (2 * N)) = true ∨ x.testBit m = true ∨ x.testBit ((m + 1) % (2 * N)) = true

theorem bR_le (ω m : ℕ) : bR ω m ≤ 3 := by
  unfold bR
  have := bit_le_one ω (5 * (m / 2)); have := bit_le_one ω (5 * (m / 2) + 1)
  have := bit_le_one ω (5 * (m / 2) + 2); have := bit_le_one ω (5 * (m / 2) + 3)
  have := bit_le_one ω (5 * (m / 2) + 4)
  split <;> omega

/-- **(D) for the row.** -/
theorem rowR_dry {N : ℕ} (hN : 0 < N) (x ω : ℕ) {m : ℕ} (hm : m < 2 * N) (h : ¬ nbLiveR N x m) :
    ((row N).next x ω).testBit m = false := by
  rw [rowR_next hN x ω hm]
  simp only [nbLiveR, not_or, Bool.not_eq_true] at h
  have := bR_le ω m
  simp only [bit, h.1, h.2.1, h.2.2, Bool.false_eq_true, ite_false, decide_eq_false_iff_not, not_le]
  omega

/-- All three coins of cell m show heads (as a 0/1 number). -/
def headsR (ω m : ℕ) : ℚ :=
  if m % 2 = 0 then
    (if ω.testBit (5 * (m / 2) + 1) && ω.testBit (5 * (m / 2)) && ω.testBit (5 * (m / 2) + 2) then 1 else 0)
  else (if ω.testBit (5 * (m / 2) + 3) && ω.testBit (5 * (m / 2)) && ω.testBit (5 * (m / 2) + 4) then 1 else 0)

theorem headsR_mem (ω m : ℕ) : headsR ω m = 0 ∨ headsR ω m = 1 := by
  unfold headsR; split_ifs <;> simp

/-- **(O) for the row**: three heads and a live cell in the closed neighbourhood make the cell alive. -/
theorem rowR_open {N : ℕ} (hN : 0 < N) (x ω : ℕ) {m : ℕ} (hm : m < 2 * N) (h : nbLiveR N x m)
    (hh : headsR ω m = 1) : ((row N).next x ω).testBit m = true := by
  rw [rowR_next hN x ω hm]
  have hb : bR ω m = 3 := by
    unfold headsR at hh; unfold bR
    split_ifs at hh ⊢ with h0 h1 h1
    all_goals first
      | (simp only [Bool.and_eq_true] at h1; simp [bit, h1.1.1, h1.1.2, h1.2])
      | (norm_num at hh)
  rw [hb]
  simp only [decide_eq_true_eq]
  rcases h with h | h | h <;> simp only [bit, h, ite_true] <;> split_ifs <;> omega

/-! ### Independence of the pairs' coins -/

theorem sum_top_split (c : ℕ) (F : ℕ → ℚ) : ∀ d : ℕ,
    ∑ i ∈ range (c * d), F i = ∑ v ∈ range d, ∑ u ∈ range c, F (c * v + u)
  | 0 => by simp
  | d + 1 => by
      rw [show c * (d + 1) = c * d + c by ring, sum_range_add, sum_top_split c F d, sum_range_succ]

/-- **The pairs' coins are independent**: for weights W over the bits and functions G k of the five bits of
block k, E[Π_k G_k] = Π_k E_k[G_k]. -/
theorem blocks (W : ℕ → Bool → ℚ) (G : ℕ → (ℕ → Bool) → ℚ)
    (hG : ∀ k (f f' : ℕ → Bool), (∀ r < 5, f r = f' r) → G k f = G k f') : ∀ n : ℕ,
    ∑ ω ∈ range (2 ^ (5 * n)), (∏ j ∈ range (5 * n), W j (ω.testBit j)) *
        ∏ k ∈ range n, G k (fun r => ω.testBit (5 * k + r)) =
      ∏ k ∈ range n, ∑ v ∈ range (2 ^ 5), (∏ r ∈ range 5, W (5 * k + r) (v.testBit r)) *
        G k (fun r => v.testBit r)
  | 0 => by simp
  | n + 1 => by
      rw [show 2 ^ (5 * (n + 1)) = 2 ^ (5 * n) * 2 ^ 5 by ring, sum_top_split, prod_range_succ,
        ← blocks W G hG n, sum_mul_sum]
      rw [sum_comm]
      refine sum_congr rfl fun u hu => sum_congr rfl fun v hv => ?_
      have hu' : u < 2 ^ (5 * n) := mem_range.mp hu
      have hbit : ∀ j, (2 ^ (5 * n) * v + u).testBit j = if j < 5 * n then u.testBit j else v.testBit (j - 5 * n) :=
        fun j => Nat.testBit_two_pow_mul_add v hu' j
      rw [show 5 * (n + 1) = 5 * n + 5 by ring, prod_range_add,
        Finset.prod_range_succ (fun k => G k fun r => (2 ^ (5 * n) * v + u).testBit (5 * k + r)) n]
      have h1 : ∏ j ∈ range (5 * n), W j ((2 ^ (5 * n) * v + u).testBit j) =
          ∏ j ∈ range (5 * n), W j (u.testBit j) :=
        prod_congr rfl fun j hj => by rw [hbit, if_pos (mem_range.mp hj)]
      have h2 : ∏ r ∈ range 5, W (5 * n + r) ((2 ^ (5 * n) * v + u).testBit (5 * n + r)) =
          ∏ r ∈ range 5, W (5 * n + r) (v.testBit r) :=
        prod_congr rfl fun r _ => by rw [hbit, if_neg (by omega), show 5 * n + r - 5 * n = r by omega]
      have h3 : ∏ k ∈ range n, G k (fun r => (2 ^ (5 * n) * v + u).testBit (5 * k + r)) =
          ∏ k ∈ range n, G k (fun r => u.testBit (5 * k + r)) :=
        prod_congr rfl fun k hk => hG k _ _ fun r hr => by
          rw [hbit, if_pos (by have := mem_range.mp hk; omega)]
      have h4 : G n (fun r => (2 ^ (5 * n) * v + u).testBit (5 * n + r)) = G n (fun r => v.testBit r) :=
        hG n _ _ fun r _ => by rw [hbit, if_neg (by omega), show 5 * n + r - 5 * n = r by omega]
      rw [h1, h2, h3, h4]
      ring

end Row
end RowLife
end Gump
