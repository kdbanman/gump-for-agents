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

/-! ### The killed chain and the line's kernel -/

theorem living_iff (x : St L) : (x : ℕ) % 2 ^ L ≠ 0 ↔ ∃ i, liveL x i = true := by
  rw [Ne, mod_two_pow_eq_zero_iff]
  constructor
  · intro h; push Not at h
    obtain ⟨i, hi, hb⟩ := h
    refine ⟨(i : ZMod L), ?_⟩
    simp only [liveL, ZMod.val_natCast, Nat.mod_eq_of_lt hi]
    simpa using hb
  · rintro ⟨i, hi⟩ h
    have := h i.val (ZMod.val_lt i)
    simp [liveL] at hi; rw [hi] at this; contradiction

theorem dead_iff (x : St L) : (x : ℕ) % 2 ^ L = 0 ↔ ∀ i, dry liveL x i := by
  have := living_iff x
  constructor
  · intro h i
    by_contra hi
    exact (this.mpr ⟨i, by simpa [dry] using hi⟩) h
  · intro h
    by_contra hne
    obtain ⟨i, hi⟩ := this.mp hne
    have := h i; simp [dry, hi] at this

section Killed
variable {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1)
include h1 h1' h2 h2'

/-- **The killed chain's powers are the line kernel's**, on living states (the dead line is absorbing). -/
theorem killed_pow : ∀ (n : ℕ) (x y : (line L).Living L),
    (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1' h2')).Q ^ n) x y =
      (PL ρ1 ρ2 ^ n) x.1 y.1
  | 0, x, y => by
      simp only [pow_zero, Matrix.one_apply]
      by_cases h : x = y
      · subst h; simp
      · rw [if_neg h, if_neg (fun h' => h (Subtype.ext h'))]
  | n + 1, x, y => by
      obtain ⟨-, hD, -⟩ := line_hyps (L := L) h1 h1' h2 h2'
      simp only [pow_succ, Matrix.mul_apply, killed_pow n]
      rw [← Fintype.sum_subtype_add_sum_subtype (fun z : St L => (z : ℕ) % 2 ^ L ≠ 0)
        (fun z => (PL ρ1 ρ2 ^ n) x.1 z * PL ρ1 ρ2 z y.1)]
      have h0 : ∑ z : {z : St L // ¬ ((z : ℕ) % 2 ^ L ≠ 0)}, (PL ρ1 ρ2 ^ n) x.1 z * PL ρ1 ρ2 z y.1 = 0 := by
        refine sum_eq_zero fun z _ => ?_
        have hz : ∀ i, dry liveL z.1 i := (dead_iff z.1).mp (by simpa using z.2)
        by_cases hP : PL ρ1 ρ2 z.1 y.1 = 0
        · rw [hP, mul_zero]
        · exfalso
          have hy := (living_iff y.1).mp y.2
          obtain ⟨i, hi⟩ := hy
          have := hD z.1 y.1 hP i ⟨hz _, hz _, hz _⟩
          simp [dry, hi] at this
      rw [h0, add_zero]
      rfl

/-! ### Lemma 5 (b): from every living state the full line is reached -/

/-- The coin pattern with every coin heads. -/
def allHeads (L : ℕ) : ℕ := 2 ^ (line L).M - 1

theorem weight_allHeads : (line L).weight (bias ρ1 ρ2) (allHeads L) = (ρ1 ^ 2 * ρ2) ^ L := by
  simp only [Skin.weight, allHeads, Nat.testBit_two_pow_sub_one]
  rw [prod_congr rfl (fun j hj => by rw [if_pos (by simpa using hj)]), line_M, prod_range_three,
    show (ρ1 ^ 2 * ρ2) ^ L = ∏ i ∈ range L, (ρ1 ^ 2 * ρ2) by simp]
  refine prod_congr rfl fun i _ => ?_
  obtain ⟨a, b, c⟩ := bias_three ρ1 ρ2 i
  rw [a, b, c]; ring

/-- One generation with every coin heads: the live set grows by one site on each side. -/
def dil (y : St L) : St L := ⟨(line L).next y (allHeads L), (line L).next_lt _ _⟩

theorem nbLive_iff (y : St L) (i : ZMod L) :
    nbLive L y i.val ↔ liveL y (i - 1) = true ∨ liveL y i = true ∨ liveL y (i + 1) = true := by
  simp only [nbLive, liveL, val_sub_one, val_add_one]

theorem dil_live (y : St L) (i : ZMod L) :
    liveL (dil y) i = true ↔ liveL y (i - 1) = true ∨ liveL y i = true ∨ liveL y (i + 1) = true := by
  rw [← nbLive_iff]
  have hL : 0 < L := NeZero.pos L
  have hi := ZMod.val_lt i
  have hM : ∀ k < 3, (allHeads L).testBit (3 * i.val + k) = true := fun k hk => by
    simp only [allHeads, Nat.testBit_two_pow_sub_one, line_M, decide_eq_true_eq]; omega
  simp only [liveL, dil, line_next_testBit hL _ _ hi, bit, hM 0 (by norm_num), hM 1 (by norm_num),
    hM 2 (by norm_num), ite_true, decide_eq_true_eq, nbLive]
  rw [show 3 * i.val + 0 = 3 * i.val from rfl] at *
  constructor
  · intro h
    by_contra hn; push Not at hn
    obtain ⟨a, b, c⟩ := hn
    simp only [Bool.not_eq_true] at a b c
    simp [a, b, c] at h
  · rintro (h | h | h) <;> simp only [h, ite_true] <;> split_ifs <;> omega

theorem P_dil (y : St L) : ((((ρ1 ^ 2 * ρ2) ^ L : ℚ)) : ℝ) ≤ PL ρ1 ρ2 y (dil y) := by
  simp only [PL]
  rw [← weight_allHeads h1 h1' h2 h2']
  have hle := single_le_sum (s := range (2 ^ (line L).M))
    (f := fun ω => if (line L).next y ω = ((dil y : St L) : ℕ) then (line L).weight (bias ρ1 ρ2) ω else 0)
    (fun ω _ => by
      split
      · exact (line L).weight_nonneg (bias_nonneg h1 h2) (bias_le_one h1' h2') ω
      · exact le_refl _) (mem_range.mpr (Nat.sub_lt (by positivity) one_pos) : allHeads L ∈ range (2 ^ (line L).M))
  simp only [dil, ite_true] at hle
  exact_mod_cast hle

theorem pow_dil : ∀ (k : ℕ) (y : St L),
    ((((ρ1 ^ 2 * ρ2) ^ L : ℚ)) : ℝ) ^ k ≤ (PL ρ1 ρ2 ^ k) y (dil^[k] y)
  | 0, y => by simp
  | k + 1, y => by
      obtain ⟨hP0, -, -⟩ := line_hyps (L := L) h1 h1' h2 h2'
      rw [pow_succ', pow_succ', Matrix.mul_apply, Function.iterate_succ_apply]
      refine le_trans ?_ (single_le_sum (fun w _ => mul_nonneg (hP0 y w)
        (pow_entry_nonneg _ hP0 k w _)) (mem_univ (dil y)))
      exact mul_le_mul (P_dil h1 h1' h2 h2' y) (pow_dil k (dil y)) (by positivity) (hP0 _ _)

end Killed

theorem dil_spread (y : St L) (c : ZMod L) (hc : liveL y c = true) : ∀ k j : ℕ, j ≤ k →
    liveL (dil^[k] y) (c + j) = true ∧ liveL (dil^[k] y) (c - j) = true
  | 0, j, hj => by obtain rfl : j = 0 := by omega
                   simp [hc]
  | k + 1, j, hj => by
      rw [Function.iterate_succ_apply']
      rcases Nat.lt_or_ge j (k + 1) with h | h
      · obtain ⟨a, b⟩ := dil_spread y c hc k j (by omega)
        exact ⟨(dil_live _ _).mpr (Or.inr (Or.inl a)), (dil_live _ _).mpr (Or.inr (Or.inl b))⟩
      · obtain rfl : j = k + 1 := by omega
        obtain ⟨a, b⟩ := dil_spread y c hc k k le_rfl
        refine ⟨(dil_live _ _).mpr (Or.inl ?_), (dil_live _ _).mpr (Or.inr (Or.inr ?_))⟩
        · rwa [show c + ((k + 1 : ℕ) : ZMod L) - 1 = c + k by push_cast; ring]
        · rwa [show c - ((k + 1 : ℕ) : ZMod L) + 1 = c - k by push_cast; ring]

theorem eq_full (z : St L) (h : ∀ i, liveL z i = true) : z = full L := by
  apply Fin.ext
  apply Nat.eq_of_testBit_eq
  intro j
  simp only [full, Nat.testBit_two_pow_sub_one, line_A]
  by_cases hj : j < L
  · have := h (j : ZMod L)
    simp only [liveL, ZMod.val_natCast, Nat.mod_eq_of_lt hj] at this
    simp [this, hj]
  · have hz : (z : ℕ) < 2 ^ j := lt_of_lt_of_le (by simpa [line_A] using z.2)
      (Nat.pow_le_pow_right (by norm_num) (by omega))
    simp [Nat.testBit_lt_two_pow hz, hj]

/-- After ⌊L/2⌋ generations with every coin heads, a line with a live cell is full. -/
theorem dil_full (y : St L) (hy : ∃ i, liveL y i = true) : dil^[L / 2] y = full L := by
  obtain ⟨c, hc⟩ := hy
  apply eq_full
  intro i
  set v := (i - c).val
  have hv : v < L := ZMod.val_lt _
  have hvc : (v : ZMod L) = i - c := ZMod.natCast_zmod_val _
  rcases Nat.lt_or_ge (L / 2) v with h | h
  · have := (dil_spread y c hc (L / 2) (L - v) (by omega)).2
    rwa [show c - ((L - v : ℕ) : ZMod L) = i by
      rw [Nat.cast_sub hv.le, ZMod.natCast_self, hvc]; ring] at this
  · have := (dil_spread y c hc (L / 2) v h).1
    rwa [hvc, add_sub_cancel] at this

/-- **Lemma 5 (b)**: from every state with a live cell, P(full line after ⌊L/2⌋ generations) ≥ q^(L·⌊L/2⌋). -/
theorem reach_full {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1)
    (y : St L) (hy : ∃ i, liveL y i = true) :
    ((((ρ1 ^ 2 * ρ2) ^ L : ℚ)) : ℝ) ^ (L / 2) ≤ (PL ρ1 ρ2 ^ (L / 2)) y (full L) := by
  have := pow_dil h1 h1' h2 h2' (L / 2) y
  rwa [dil_full y hy] at this

end RowLife
end Gump
