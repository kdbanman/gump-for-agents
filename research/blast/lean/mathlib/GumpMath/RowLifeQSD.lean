/-
The line face (`RowLifeMain.lean`): from the survival bound to the quasi-stationary lifetime (Theorem 1′ (i), (ii)
of `research/blast/b2free/PROOF.md`).

  `dead_le`        from the full line, P(the line is dead at generation n) ≤ n·δ, δ = (5/2)·L·(2ε)^L
                   (the per-generation bound summed: the dead line stays dead);
  `reach_full`     **Lemma 5 (b)**: from every state with a live cell, the full line is reached in ⌊L/2⌋
                   generations with probability ≥ q^(L·⌊L/2⌋), q = ρ1²ρ2 (all coins heads spreads the live set);
  `killed_pow`     the killed chain's matrix powers are those of the line's kernel on living states;
  `lam_pow_ge`     for every quasi-stationary law (μ, λ): λ^(⌊L/2⌋ + n) ≥ q^(L·⌊L/2⌋)·(1 - n·δ) for every n;
  `lntau_ge`       **Theorem 1, lower bound**: if ρ1²ρ2 ≥ 4/5, ρ1, ρ2 < 1 and L ≥ 5, then for every
                   quasi-stationary law of the line killed at its death,
                   ln τ ≥ L·ln(1/(2ε)) - ln((5/2)·L) - ln(4 ln 2 + 4·⌊L/2⌋·L·ln(1/q)).
-/
import GumpMath.RowLifeMain

set_option linter.unusedSectionVars false

namespace Gump
namespace RowLife
open Finset Skin Peierls Gump.Chain

variable {L : ℕ} [NeZero L]

theorem ind_alive_add (y : St L) : ind (∃ i, liveL y i = true) + ind (∀ i, dry liveL y i) = 1 := by
  by_cases h : ∀ i, dry liveL y i
  · rw [ind_neg, ind_pos h, zero_add]
    rintro ⟨i, hi⟩; have := h i; simp [dry, hi] at this
  · rw [ind_pos, ind_neg h, add_zero]
    push Not at h; obtain ⟨i, hi⟩ := h; exact ⟨i, by simpa [dry] using hi⟩

section Accounting
variable {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1)
include h1 h1' h2 h2'

theorem PL_row (y : St L) : ∑ x, PL ρ1 ρ2 y x = 1 := by
  simp only [PL]; exact_mod_cast (line L).P_row_sum (bias ρ1 ρ2) y

theorem PL_pow_row : ∀ (n : ℕ) (y : St L), ∑ x, (PL ρ1 ρ2 ^ n) y x = 1
  | 0, y => by simp [Matrix.one_apply]
  | n + 1, y => by
      simp only [pow_succ, Matrix.mul_apply]
      rw [sum_comm]
      simp only [← sum_mul, ← mul_sum, PL_row h1 h1' h2 h2', mul_one]
      exact PL_pow_row n y

/-- A dead line stays dead: from a state with every cell dead, the next state is dead with probability 1. -/
theorem dead_stays (y : St L) (hy : ∀ i, dry liveL y i) :
    ∑ x, PL ρ1 ρ2 y x * ind (∀ i, dry liveL x i) = 1 := by
  obtain ⟨-, hD, -⟩ := line_hyps (L := L) h1 h1' h2 h2'
  rw [← PL_row h1 h1' h2 h2' y]
  refine sum_congr rfl fun x _ => ?_
  by_cases hP : PL ρ1 ρ2 y x = 0
  · rw [hP, zero_mul]
  · rw [ind_pos (fun i => hD y x hP i ⟨hy _, hy _, hy _⟩), mul_one]

/-- The probability that the line is dead at generation n, from the full line. -/
noncomputable def deadP (ρ1 ρ2 : ℚ) (n : ℕ) : ℝ := ∑ y, (PL (L := L) ρ1 ρ2 ^ n) (full L) y * ind (∀ i, dry liveL y i)

/-- The probability that the line is alive at generation n and dead at n + 1. -/
noncomputable def incP (ρ1 ρ2 : ℚ) (n : ℕ) : ℝ :=
  ∑ y, (PL (L := L) ρ1 ρ2 ^ n) (full L) y *
    (ind (∃ i, liveL y i = true) * ∑ x, PL ρ1 ρ2 y x * ind (∀ i, dry liveL x i))

theorem deadP_succ (n : ℕ) : deadP (L := L) ρ1 ρ2 (n + 1) = deadP (L := L) ρ1 ρ2 n + incP (L := L) ρ1 ρ2 n := by
  have hexp : deadP (L := L) ρ1 ρ2 (n + 1) =
      ∑ y, (PL ρ1 ρ2 ^ n) (full L) y * ∑ x, PL ρ1 ρ2 y x * ind (∀ i, dry liveL x i) := by
    simp only [deadP, pow_succ, Matrix.mul_apply, sum_mul, mul_sum]
    rw [sum_comm]
    exact sum_congr rfl fun y _ => sum_congr rfl fun x _ => by ring
  rw [hexp, deadP, incP, ← sum_add_distrib]
  refine sum_congr rfl fun y _ => ?_
  by_cases hd : ∀ i, dry liveL y i
  · rw [dead_stays h1 h1' h2 h2' y hd, ind_pos hd, ind_neg]
    · ring
    · rintro ⟨i, hi⟩; have := hd i; simp [dry, hi] at this
  · rw [ind_neg hd, ind_pos]
    · ring
    · push Not at hd; obtain ⟨i, hi⟩ := hd; exact ⟨i, by simpa [dry] using hi⟩

theorem deadP_zero : deadP (L := L) ρ1 ρ2 0 = 0 := by
  simp only [deadP, pow_zero, Matrix.one_apply]
  rw [sum_eq_single (full L) (fun y _ hy => by simp [Ne.symm hy]) (by simp), if_pos rfl, one_mul, ind_neg]
  intro h; have := h 0; simp [dry, full_live] at this

/-- **From the full line, P(dead at generation n) ≤ n·(5/2)·L·(2ε)^L** when ρ1²ρ2 ≥ 4/5. -/
theorem dead_le (hq : 4 / 5 ≤ ρ1 ^ 2 * ρ2) (hq1 : ρ1 ^ 2 * ρ2 < 1) (hL2 : 2 ≤ L) (n : ℕ) :
    deadP (L := L) ρ1 ρ2 n ≤ n * (5 / 2 * L * (2 * ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ)) ^ L) := by
  induction n with
  | zero => rw [deadP_zero h1 h1' h2 h2']; simp
  | succ n ih =>
    rw [deadP_succ h1 h1' h2 h2', Nat.cast_succ, add_mul, one_mul]
    exact add_le_add ih (line_peierls h1 h1' h2 h2' hq hq1 hL2 n)

/-- The probability that the line is alive at generation n is 1 - P(dead at n). -/
theorem alive_eq (n : ℕ) :
    ∑ y, (PL (L := L) ρ1 ρ2 ^ n) (full L) y * ind (∃ i, liveL y i = true) = 1 - deadP (L := L) ρ1 ρ2 n := by
  rw [deadP, ← PL_pow_row h1 h1' h2 h2' n (full L), ← sum_sub_distrib]
  refine sum_congr rfl fun y _ => ?_
  have := ind_alive_add y
  rw [show ind (∃ i, liveL y i = true) = 1 - ind (∀ i, dry liveL y i) by linarith]; ring

end Accounting

end RowLife
end Gump
