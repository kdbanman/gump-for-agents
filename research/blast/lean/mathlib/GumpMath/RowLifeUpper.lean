/-
The line face (`RowLifeDef.lean`): the probability bound that the Peierls argument uses, and the upper bound on the
lifetime (Theorem 1 (iii) of `research/blast/b2free/PROOF.md`).

  `dead_set_le`   **(H)**: from any state x and any set S of cells each of which has a live cell in its closed
                  neighbourhood, the probability that every cell of S is dead next is at most ε^|S|,
                  ε = 1 - ρ1²ρ2 (a cell of S is alive next when its three coins show heads, by (O), and the coins
                  of different cells are independent, `weight_heads`);
  `P_empty_ge`    from every state the probability that the whole line is dead next is at least β^L,
                  β = (1 - ρ1)²(1 - ρ2) (all coins tails);
  `lifetime_le`   **Theorem 1 (iii)**: for every quasi-stationary law (μ, λ) of the line killed at its death,
                  τ = E_μ T ≤ β^{-L} and ln τ ≤ L·ln(1/β).
-/
import GumpMath.RowLifeDef

set_option linter.unusedSectionVars false

namespace Gump
namespace RowLife
open Finset Skin Gump.Chain

theorem bias_nonneg {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h2 : 0 ≤ ρ2) (j : ℕ) : 0 ≤ bias ρ1 ρ2 j := by
  unfold bias; split <;> assumption

theorem bias_le_one {ρ1 ρ2 : ℚ} (h1 : ρ1 ≤ 1) (h2 : ρ2 ≤ 1) (j : ℕ) : bias ρ1 ρ2 j ≤ 1 := by
  unfold bias; split <;> assumption

theorem heads3_mem (ω i : ℕ) : heads3 ω i = 0 ∨ heads3 ω i = 1 := by
  unfold heads3; split <;> simp

/-- E[Π_{i ∈ S} (1 - heads_i)] = (1 - ρ1²ρ2)^|S|: the cells of S all have a coin showing tails. -/
theorem weight_not_heads (L : ℕ) (ρ1 ρ2 : ℚ) (S : Finset ℕ) (hS : S ⊆ range L) :
    ∑ ω ∈ range (2 ^ (line L).M), (line L).weight (bias ρ1 ρ2) ω * ∏ i ∈ S, (1 - heads3 ω i) =
      (1 - ρ1 ^ 2 * ρ2) ^ S.card := by
  have hexp : ∀ ω, ∏ i ∈ S, (1 - heads3 ω i) =
      ∑ t ∈ S.powerset, (-1 : ℚ) ^ (S \ t).card * ∏ i ∈ S \ t, heads3 ω i := by
    intro ω
    rw [show ∏ i ∈ S, (1 - heads3 ω i) = ∏ i ∈ S, ((fun _ => (1 : ℚ)) i + (fun i => -heads3 ω i) i) by
      refine prod_congr rfl fun i _ => ?_; ring, prod_add]
    refine sum_congr rfl fun t _ => ?_
    rw [prod_const_one, one_mul, show ∏ i ∈ S \ t, -heads3 ω i = ∏ i ∈ S \ t, ((-1) * heads3 ω i) by
      simp, prod_mul_distrib, prod_const]
  simp only [hexp, mul_sum]
  rw [sum_comm]
  have hq : ∀ t ∈ S.powerset, ∑ ω ∈ range (2 ^ (line L).M),
      (line L).weight (bias ρ1 ρ2) ω * ((-1 : ℚ) ^ (S \ t).card * ∏ i ∈ S \ t, heads3 ω i) =
      ∏ i ∈ S \ t, (-(ρ1 ^ 2 * ρ2)) := by
    intro t _
    have := weight_heads L ρ1 ρ2 (S \ t) (sdiff_subset.trans hS)
    rw [show ∏ i ∈ S \ t, (-(ρ1 ^ 2 * ρ2)) = (-1) ^ (S \ t).card * (ρ1 ^ 2 * ρ2) ^ (S \ t).card by
      rw [show ∏ i ∈ S \ t, (-(ρ1 ^ 2 * ρ2)) = ∏ i ∈ S \ t, ((-1) * (ρ1 ^ 2 * ρ2)) by simp,
        prod_mul_distrib, prod_const, prod_const], ← this, mul_sum]
    refine sum_congr rfl fun ω _ => by ring
  rw [sum_congr rfl hq]
  rw [show (1 - ρ1 ^ 2 * ρ2) ^ S.card = ∏ i ∈ S, ((fun _ => (1 : ℚ)) i + (fun _ => -(ρ1 ^ 2 * ρ2)) i) by
    rw [prod_const]; ring, prod_add]
  simp

/-- **(H)**: if every cell of S has a live cell in its closed neighbourhood in x, the probability (over the
coins) that every cell of S is dead next is at most (1 - ρ1²ρ2)^|S|. -/
theorem dead_set_le {L : ℕ} (hL : 0 < L) {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1)
    (x : ℕ) (S : Finset ℕ) (hS : S ⊆ range L) (hlive : ∀ i ∈ S, nbLive L x i) :
    ∑ ω ∈ range (2 ^ (line L).M), (line L).weight (bias ρ1 ρ2) ω *
      (if ∀ i ∈ S, ((line L).next x ω).testBit i = false then 1 else 0) ≤ (1 - ρ1 ^ 2 * ρ2) ^ S.card := by
  rw [← weight_not_heads L ρ1 ρ2 S hS]
  refine sum_le_sum fun ω _ => mul_le_mul_of_nonneg_left ?_
    ((line L).weight_nonneg (bias_nonneg h1 h2) (bias_le_one h1' h2') ω)
  split_ifs with hd
  · refine (prod_eq_one fun i hi => ?_).symm.le
    have hiL : i < L := mem_range.mp (hS hi)
    have : heads3 ω i = 0 := by
      unfold heads3
      split_ifs with hh
      · simp only [Bool.and_eq_true] at hh
        have := open_lives hL x ω hiL (hlive i hi) hh.1.1 hh.1.2 hh.2
        rw [hd i hi] at this; contradiction
      · rfl
    rw [this, sub_zero]
  · exact prod_nonneg fun i _ => by rcases heads3_mem ω i with h | h <;> rw [h] <;> norm_num

/-- From every state, the whole line dies in one generation with probability at least β^L. -/
theorem P_empty_ge {L : ℕ} (hL : 0 < L) {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1)
    (x : Fin (2 ^ (line L).A)) :
    ((1 - ρ1) ^ 2 * (1 - ρ2)) ^ L ≤ (line L).P (bias ρ1 ρ2) x ⟨0, by positivity⟩ := by
  rw [← weight_zero L ρ1 ρ2, Skin.P]
  have hle := single_le_sum (s := range (2 ^ (line L).M))
    (f := fun ω => if (line L).next x ω = ((⟨0, by positivity⟩ : Fin (2 ^ (line L).A)) : ℕ)
      then (line L).weight (bias ρ1 ρ2) ω else 0)
    (fun ω _ => by
      split
      · exact (line L).weight_nonneg (bias_nonneg h1 h2) (bias_le_one h1' h2') ω
      · exact le_refl _) (mem_range.mpr (by positivity) : 0 ∈ range (2 ^ (line L).M))
  simp only [next_zero hL, ite_true] at hle
  exact hle

/-- **Theorem 1 (iii)**: for every quasi-stationary law (μ, λ) of the line killed at its death (all L cells
dead), τ = E_μ T ≤ β^{-L}, i.e. ln τ ≤ L·ln(1/β), β = (1 - ρ1)²(1 - ρ2) > 0. -/
theorem lifetime_le {L : ℕ} (hL : 0 < L) {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1)
    (hβ : 0 < (1 - ρ1) ^ 2 * (1 - ρ2)) {μ : (line L).Living L → ℝ} {lam : ℝ}
    (hμ : ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1' h2')).IsQSD μ lam) :
    ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1' h2')).lifetime μ ≤
        ((((1 - ρ1) ^ 2 * (1 - ρ2)) ^ L : ℚ) : ℝ)⁻¹ ∧
      Real.log (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1' h2')).lifetime μ) ≤
        L * Real.log (1 / (((1 - ρ1) ^ 2 * (1 - ρ2) : ℚ) : ℝ)) := by
  set K := (line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1' h2')
  set β : ℝ := (((1 - ρ1) ^ 2 * (1 - ρ2) : ℚ) : ℝ)
  have hβ' : 0 < β := by simp only [β]; exact_mod_cast hβ
  have hdeath : ∀ x, β ^ L ≤ K.death x := by
    intro x
    rw [killed_death]
    have h0mem : (⟨0, by positivity⟩ : Fin (2 ^ (line L).A)) ∈
        univ.filter (fun y : Fin (2 ^ (line L).A) => (y : ℕ) % 2 ^ L = 0) := by simp
    refine le_trans ?_ (single_le_sum (fun y _ => by
      exact_mod_cast (line L).P_nonneg (bias_nonneg h1 h2) (bias_le_one h1' h2') x.1 y) h0mem)
    have := P_empty_ge hL h1 h1' h2 h2' x.1
    simp only [β]; push_cast at this ⊢; exact_mod_cast this
  have hhaz : β ^ L ≤ K.hazard μ := by
    have : K.hazard μ ≥ ∑ x, μ x * β ^ L :=
      sum_le_sum fun x _ => mul_le_mul_of_nonneg_left (hdeath x) (hμ.nonneg x)
    rw [← sum_mul, hμ.total, one_mul] at this
    exact this
  have hpos : 0 < K.hazard μ := lt_of_lt_of_le (pow_pos hβ' L) hhaz
  have hlt : K.lifetime μ ≤ (β ^ L)⁻¹ := by
    rw [hμ.lifetime_eq hpos, one_div]
    exact inv_anti₀ (pow_pos hβ' L) hhaz
  refine ⟨by simpa [β] using hlt, ?_⟩
  have hτ : 0 < K.lifetime μ := by rw [hμ.lifetime_eq hpos]; positivity
  calc Real.log (K.lifetime μ) ≤ Real.log ((β ^ L)⁻¹) := Real.log_le_log hτ hlt
    _ = L * Real.log (1 / β) := by rw [Real.log_inv, Real.log_pow, one_div, Real.log_inv]; ring

end RowLife
end Gump
