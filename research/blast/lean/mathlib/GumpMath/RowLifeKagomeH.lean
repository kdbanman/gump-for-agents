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

/-! ### One pair's five coins -/

/-- The weight factor of coin j: ρ_j if heads, 1 − ρ_j if tails. -/
def Wb (ρ1 ρ2 : ℚ) (j : ℕ) (b : Bool) : ℚ := if b then biasR ρ1 ρ2 j else 1 - biasR ρ1 ρ2 j

theorem Wb_block (ρ1 ρ2 : ℚ) (k r : ℕ) (hr : r < 5) : Wb ρ1 ρ2 (5 * k + r) = Wb ρ1 ρ2 r := by
  funext b; simp only [Wb, biasR, show (5 * k + r) % 5 = r % 5 by omega]

/-- E[Π_{r ∈ T} (coin r heads)] over the five coins of a pair = Π_{r ∈ T} ρ_r. -/
theorem block_prod (ρ1 ρ2 : ℚ) (T : Finset ℕ) :
    ∑ v ∈ range (2 ^ 5), (∏ r ∈ range 5, Wb ρ1 ρ2 r (v.testBit r)) *
        ∏ r ∈ range 5, (if r ∈ T then (if v.testBit r then (1 : ℚ) else 0) else 1) =
      ∏ r ∈ range 5, (if r ∈ T then biasR ρ1 ρ2 r else 1) := by
  have := sum_prod_bits (fun r b => Wb ρ1 ρ2 r b * (if r ∈ T then (if b then (1 : ℚ) else 0) else 1)) 5
  simp only [← prod_mul_distrib]
  rw [this]
  refine prod_congr rfl fun r _ => ?_
  by_cases h : r ∈ T <;> simp [h, Wb]

theorem hY_eq (f : ℕ → Bool) : (if f 1 && f 0 && f 2 then (1 : ℚ) else 0) =
    ∏ r ∈ range 5, (if r ∈ ({0, 1, 2} : Finset ℕ) then (if f r then (1 : ℚ) else 0) else 1) := by
  simp only [prod_range_succ, prod_range_zero]
  cases f 0 <;> cases f 1 <;> cases f 2 <;> simp

theorem hX_eq (f : ℕ → Bool) : (if f 3 && f 0 && f 4 then (1 : ℚ) else 0) =
    ∏ r ∈ range 5, (if r ∈ ({0, 3, 4} : Finset ℕ) then (if f r then (1 : ℚ) else 0) else 1) := by
  simp only [prod_range_succ, prod_range_zero]
  cases f 0 <;> cases f 3 <;> cases f 4 <;> simp

theorem hYX_eq (f : ℕ → Bool) : (if f 1 && f 0 && f 2 then (1 : ℚ) else 0) * (if f 3 && f 0 && f 4 then 1 else 0) =
    ∏ r ∈ range 5, (if r ∈ ({0, 1, 2, 3, 4} : Finset ℕ) then (if f r then (1 : ℚ) else 0) else 1) := by
  simp only [prod_range_succ, prod_range_zero]
  cases f 0 <;> cases f 1 <;> cases f 2 <;> cases f 3 <;> cases f 4 <;> simp

/-- The block function of pair k for the set S: the factors (1 − heads) of its cells that lie in S. -/
def Gk (S : Finset ℕ) (k : ℕ) (f : ℕ → Bool) : ℚ :=
  (if 2 * k ∈ S then 1 - (if f 1 && f 0 && f 2 then 1 else 0) else 1) *
    (if 2 * k + 1 ∈ S then 1 - (if f 3 && f 0 && f 4 then 1 else 0) else 1)

/-- The expectation of the block function: 1, ε = 1 − ρ1²ρ2 (one cell of the pair in S) or
ε̃² = 1 − 2ρ1²ρ2 + ρ1³ρ2² (both). -/
def Ek (ρ1 ρ2 : ℚ) (S : Finset ℕ) (k : ℕ) : ℚ :=
  if 2 * k ∈ S then (if 2 * k + 1 ∈ S then 1 - 2 * (ρ1 ^ 2 * ρ2) + ρ1 ^ 3 * ρ2 ^ 2 else 1 - ρ1 ^ 2 * ρ2)
  else (if 2 * k + 1 ∈ S then 1 - ρ1 ^ 2 * ρ2 else 1)

/-- The heads indicators of the two cells of a pair, from the pair's five coins. -/
def hYv (v : ℕ) : ℚ := if v.testBit 1 && v.testBit 0 && v.testBit 2 then 1 else 0
def hXv (v : ℕ) : ℚ := if v.testBit 3 && v.testBit 0 && v.testBit 4 then 1 else 0

/-- Linearity over one pair: E[α + β·h_Y + γ·h_X + δ·h_Y h_X] = α + (β + γ)·ρ1²ρ2 + δ·ρ1³ρ2². -/
theorem block_lin (ρ1 ρ2 α β γ δ : ℚ) :
    ∑ v ∈ range (2 ^ 5), (∏ r ∈ range 5, Wb ρ1 ρ2 r (v.testBit r)) *
        (α + β * hYv v + γ * hXv v + δ * (hYv v * hXv v)) =
      α + β * (ρ1 ^ 2 * ρ2) + γ * (ρ1 ^ 2 * ρ2) + δ * (ρ1 ^ 3 * ρ2 ^ 2) := by
  set w : ℕ → ℚ := fun v => ∏ r ∈ range 5, Wb ρ1 ρ2 r (v.testBit r)
  have e1 : ∑ v ∈ range (2 ^ 5), w v = 1 := by
    have := block_prod ρ1 ρ2 ∅; simpa using this
  have eY : ∑ v ∈ range (2 ^ 5), w v * hYv v = ρ1 ^ 2 * ρ2 := by
    have := block_prod ρ1 ρ2 {0, 1, 2}
    rw [← sum_congr rfl (fun v _ => by rw [← hY_eq (fun r => v.testBit r)])] at this
    have h' : ∑ v ∈ range (2 ^ 5), w v * hYv v = ∏ r ∈ range 5, (if r ∈ ({0, 1, 2} : Finset ℕ) then biasR ρ1 ρ2 r else 1) :=
      this
    rw [h']
    first
      | (simp [prod_range_succ, biasR]; done)
      | (simp [prod_range_succ, biasR]; left; ring)
      | (simp [prod_range_succ, biasR]; ring)
      | (simp only [prod_range_succ, prod_range_zero, biasR, Finset.mem_insert, Finset.mem_singleton]; norm_num; ring)
  have eX : ∑ v ∈ range (2 ^ 5), w v * hXv v = ρ1 ^ 2 * ρ2 := by
    have := block_prod ρ1 ρ2 {0, 3, 4}
    rw [← sum_congr rfl (fun v _ => by rw [← hX_eq (fun r => v.testBit r)])] at this
    have h' : ∑ v ∈ range (2 ^ 5), w v * hXv v = ∏ r ∈ range 5, (if r ∈ ({0, 3, 4} : Finset ℕ) then biasR ρ1 ρ2 r else 1) :=
      this
    rw [h']
    first
      | (simp [prod_range_succ, biasR]; done)
      | (simp [prod_range_succ, biasR]; left; ring)
      | (simp [prod_range_succ, biasR]; ring)
      | (simp only [prod_range_succ, prod_range_zero, biasR, Finset.mem_insert, Finset.mem_singleton]; norm_num; ring)
  have eYX : ∑ v ∈ range (2 ^ 5), w v * (hYv v * hXv v) = ρ1 ^ 3 * ρ2 ^ 2 := by
    have := block_prod ρ1 ρ2 {0, 1, 2, 3, 4}
    rw [← sum_congr rfl (fun v _ => by rw [← hYX_eq (fun r => v.testBit r)])] at this
    have h' : ∑ v ∈ range (2 ^ 5), w v * (hYv v * hXv v) = ∏ r ∈ range 5, (if r ∈ ({0, 1, 2, 3, 4} : Finset ℕ) then biasR ρ1 ρ2 r else 1) :=
      this
    rw [h']
    first
      | (simp [prod_range_succ, biasR]; done)
      | (simp [prod_range_succ, biasR]; left; ring)
      | (simp [prod_range_succ, biasR]; ring)
      | (simp only [prod_range_succ, prod_range_zero, biasR, Finset.mem_insert, Finset.mem_singleton]; norm_num; ring)
  have hsplit : ∀ v, w v * (α + β * hYv v + γ * hXv v + δ * (hYv v * hXv v)) =
      α * w v + β * (w v * hYv v) + γ * (w v * hXv v) + δ * (w v * (hYv v * hXv v)) := fun v => by ring
  rw [sum_congr rfl (fun v _ => hsplit v), sum_add_distrib, sum_add_distrib, sum_add_distrib, ← mul_sum,
    ← mul_sum, ← mul_sum, ← mul_sum, e1, eY, eX, eYX, mul_one]

theorem block_E (ρ1 ρ2 : ℚ) (S : Finset ℕ) (k : ℕ) :
    ∑ v ∈ range (2 ^ 5), (∏ r ∈ range 5, Wb ρ1 ρ2 r (v.testBit r)) * Gk S k (fun r => v.testBit r) =
      Ek ρ1 ρ2 S k := by
  have hG : ∀ v, Gk S k (fun r => v.testBit r) =
      (1 : ℚ) + (if 2 * k ∈ S then -1 else 0) * hYv v + (if 2 * k + 1 ∈ S then -1 else 0) * hXv v +
        (if 2 * k ∈ S ∧ 2 * k + 1 ∈ S then 1 else 0) * (hYv v * hXv v) := by
    intro v
    unfold Gk
    rw [show (if v.testBit 1 && v.testBit 0 && v.testBit 2 then (1 : ℚ) else 0) = hYv v from rfl,
      show (if v.testBit 3 && v.testBit 0 && v.testBit 4 then (1 : ℚ) else 0) = hXv v from rfl]
    by_cases ha : 2 * k ∈ S <;> by_cases hc : 2 * k + 1 ∈ S <;> simp [ha, hc] <;> ring
  rw [sum_congr rfl (fun v _ => by rw [hG v]), block_lin]
  unfold Ek
  by_cases ha : 2 * k ∈ S <;> by_cases hc : 2 * k + 1 ∈ S <;> simp [ha, hc] <;> ring

theorem prod_range_two {M : Type*} [CommMonoid M] (f : ℕ → M) : ∀ n : ℕ,
    ∏ j ∈ range (2 * n), f j = ∏ k ∈ range n, (f (2 * k) * f (2 * k + 1))
  | 0 => by simp
  | n + 1 => by
      rw [show 2 * (n + 1) = 2 * n + 1 + 1 by ring, prod_range_succ, prod_range_succ, prod_range_two f n,
        prod_range_succ]
      simp only [mul_assoc]

theorem sum_range_two {M : Type*} [AddCommMonoid M] (f : ℕ → M) : ∀ n : ℕ,
    ∑ j ∈ range (2 * n), f j = ∑ k ∈ range n, (f (2 * k) + f (2 * k + 1))
  | 0 => by simp
  | n + 1 => by
      rw [show 2 * (n + 1) = 2 * n + 1 + 1 by ring, sum_range_succ, sum_range_succ, sum_range_two f n,
        sum_range_succ]
      simp only [add_assoc]

theorem Gk_congr (S : Finset ℕ) (k : ℕ) (f f' : ℕ → Bool) (h : ∀ r < 5, f r = f' r) : Gk S k f = Gk S k f' := by
  unfold Gk
  rw [h 0 (by norm_num), h 1 (by norm_num), h 2 (by norm_num), h 3 (by norm_num), h 4 (by norm_num)]

/-- **(H) for the row, exactly**: if every cell of S has a live cell in its closed neighbourhood, the probability
(over the shared coins) that every cell of S is dead next is at most Π_k E_k(S): 1 for a pair with no cell in S,
1 − ρ1²ρ2 for a pair with one, 1 − 2ρ1²ρ2 + ρ1³ρ2² for a pair with both. -/
theorem rowR_dead_le {N : ℕ} (hN : 0 < N) {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2)
    (h2' : ρ2 ≤ 1) (x : ℕ) (S : Finset ℕ) (hS : S ⊆ range (2 * N)) (hlive : ∀ m ∈ S, nbLiveR N x m) :
    ∑ ω ∈ range (2 ^ (row N).M), (row N).weight (biasR ρ1 ρ2) ω *
      (if ∀ m ∈ S, ((row N).next x ω).testBit m = false then 1 else 0) ≤ ∏ k ∈ range N, Ek ρ1 ρ2 S k := by
  have hb0 : ∀ j, 0 ≤ biasR ρ1 ρ2 j := fun j => by unfold biasR; split <;> assumption
  have hb1 : ∀ j, biasR ρ1 ρ2 j ≤ 1 := fun j => by unfold biasR; split <;> assumption
  -- pointwise: the indicator is at most Π_{m ∈ S} (1 − heads_m) = Π_k G_k
  have hpt : ∀ ω, (if ∀ m ∈ S, ((row N).next x ω).testBit m = false then (1 : ℚ) else 0) ≤
      ∏ k ∈ range N, Gk S k (fun r => ω.testBit (5 * k + r)) := by
    intro ω
    have hprod : ∏ k ∈ range N, Gk S k (fun r => ω.testBit (5 * k + r)) = ∏ m ∈ S, (1 - headsR ω m) := by
      have e1 : ∏ m ∈ S, (1 - headsR ω m) = ∏ m ∈ range (2 * N), (if m ∈ S then 1 - headsR ω m else 1) := by
        rw [prod_ite_mem, inter_eq_right.mpr hS]
      rw [e1, prod_range_two]
      refine prod_congr rfl fun k _ => ?_
      unfold Gk headsR
      simp only [show 2 * k % 2 = 0 by omega, show 2 * k / 2 = k by omega, show (2 * k + 1) % 2 = 1 by omega,
        show (2 * k + 1) / 2 = k by omega, ite_true, one_ne_zero, ite_false, add_zero]
    rw [hprod]
    split_ifs with hd
    · refine (prod_eq_one fun m hm => ?_).symm.le
      have hmN : m < 2 * N := mem_range.mp (hS hm)
      have : headsR ω m = 0 := by
        rcases headsR_mem ω m with h | h
        · exact h
        · have := rowR_open hN x ω hmN (hlive m hm) h
          rw [hd m hm] at this; contradiction
      rw [this, sub_zero]
    · exact prod_nonneg fun m _ => by rcases headsR_mem ω m with h | h <;> rw [h] <;> norm_num
  calc ∑ ω ∈ range (2 ^ (row N).M), (row N).weight (biasR ρ1 ρ2) ω *
        (if ∀ m ∈ S, ((row N).next x ω).testBit m = false then 1 else 0)
      ≤ ∑ ω ∈ range (2 ^ (5 * N)), (∏ j ∈ range (5 * N), Wb ρ1 ρ2 j (ω.testBit j)) *
          ∏ k ∈ range N, Gk S k (fun r => ω.testBit (5 * k + r)) := by
        rw [row_M]
        refine sum_le_sum fun ω _ => ?_
        have hw : (row N).weight (biasR ρ1 ρ2) ω = ∏ j ∈ range (5 * N), Wb ρ1 ρ2 j (ω.testBit j) := by
          simp only [Skin.weight, row_M, Wb]
        rw [hw]
        exact mul_le_mul_of_nonneg_left (hpt ω) (prod_nonneg fun j _ => by
          unfold Wb; split <;> linarith [hb0 j, hb1 j])
    _ = ∏ k ∈ range N, Ek ρ1 ρ2 S k := by
        rw [blocks (Wb ρ1 ρ2) (Gk S) (Gk_congr S) N]
        refine prod_congr rfl fun k _ => ?_
        rw [← block_E ρ1 ρ2 S k]
        refine sum_congr rfl fun v _ => ?_
        congr 1
        exact prod_congr rfl fun r hr => by rw [Wb_block ρ1 ρ2 k r (mem_range.mp hr)]

/-- The paper's ε̃: the square root of the probability that both cells of a pair lack a head. -/
noncomputable def epsT (ρ1 ρ2 : ℚ) : ℝ := Real.sqrt (((1 - 2 * (ρ1 ^ 2 * ρ2) + ρ1 ^ 3 * ρ2 ^ 2 : ℚ)) : ℝ)

/-- **Identity (0) of the paper, as used**: Π_k E_k(S) ≤ ε̃^|S|. -/
theorem prod_Ek_le {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1) (N : ℕ)
    (S : Finset ℕ) (hS : S ⊆ range (2 * N)) :
    ((∏ k ∈ range N, Ek ρ1 ρ2 S k : ℚ) : ℝ) ≤ epsT ρ1 ρ2 ^ S.card := by
  set e : ℝ := epsT ρ1 ρ2
  have hq0 : 0 ≤ ρ1 ^ 2 * ρ2 := by positivity
  have hq1 : ρ1 ^ 2 * ρ2 ≤ 1 := by
    calc ρ1 ^ 2 * ρ2 ≤ 1 ^ 2 * 1 := by gcongr
      _ = 1 := by norm_num
  have hx : (0 : ℚ) ≤ 1 - 2 * (ρ1 ^ 2 * ρ2) + ρ1 ^ 3 * ρ2 ^ 2 := by
    have : ρ1 ^ 4 * ρ2 ^ 2 ≤ ρ1 ^ 3 * ρ2 ^ 2 := by
      have : ρ1 ^ 4 ≤ ρ1 ^ 3 := pow_le_pow_of_le_one h1 h1' (by norm_num)
      exact mul_le_mul_of_nonneg_right this (by positivity)
    nlinarith
  have he0 : 0 ≤ e := Real.sqrt_nonneg _
  have he2 : e ^ 2 = ((1 - 2 * (ρ1 ^ 2 * ρ2) + ρ1 ^ 3 * ρ2 ^ 2 : ℚ) : ℝ) := Real.sq_sqrt (by exact_mod_cast hx)
  have hεe : ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ) ≤ e := by
    rw [show e = Real.sqrt _ from rfl, Real.le_sqrt (by exact_mod_cast (by linarith : (0 : ℚ) ≤ 1 - ρ1 ^ 2 * ρ2))
      (by exact_mod_cast hx)]
    have : (1 - ρ1 ^ 2 * ρ2) ^ 2 ≤ 1 - 2 * (ρ1 ^ 2 * ρ2) + ρ1 ^ 3 * ρ2 ^ 2 := by
      have : ρ1 ^ 4 * ρ2 ^ 2 ≤ ρ1 ^ 3 * ρ2 ^ 2 := by
        have : ρ1 ^ 4 ≤ ρ1 ^ 3 := pow_le_pow_of_le_one h1 h1' (by norm_num)
        exact mul_le_mul_of_nonneg_right this (by positivity)
      nlinarith
    exact_mod_cast this
  have hcard : S.card = ∑ k ∈ range N, ((if 2 * k ∈ S then 1 else 0) + (if 2 * k + 1 ∈ S then 1 else 0)) := by
    rw [← sum_range_two (fun m => if m ∈ S then 1 else 0) N, ← card_filter, filter_mem_eq_inter,
      inter_eq_right.mpr hS]
  rw [hcard, ← prod_pow_eq_pow_sum]
  push_cast
  refine prod_le_prod₀ (fun k _ => ?_) (fun k _ => ?_)
  · have : 0 ≤ Ek ρ1 ρ2 S k := by unfold Ek; split_ifs <;> linarith [hx, hq1]
    exact_mod_cast this
  · unfold Ek
    by_cases ha : 2 * k ∈ S <;> by_cases hc : 2 * k + 1 ∈ S <;> simp only [ha, hc, ite_true, ite_false]
    · rw [show (1 : ℕ) + 1 = 2 by rfl, he2]
    · simpa using hεe
    · simpa using hεe
    · simp

end Row
end RowLife
end Gump
