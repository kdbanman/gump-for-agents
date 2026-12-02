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

/-! ### Lemma 5 (b): from every living state the full line is reached -/

/-- The coin pattern with every coin heads. -/
def allHeads (L : ℕ) : ℕ := 2 ^ (line L).M - 1

theorem weight_allHeads (ρ1 ρ2 : ℚ) : (line L).weight (bias ρ1 ρ2) (allHeads L) = (ρ1 ^ 2 * ρ2) ^ L := by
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
  have hM0 : (allHeads L).testBit (3 * i.val) = true := hM 0 (by norm_num)
  simp only [liveL, dil, line_next_testBit hL _ _ hi, bit, hM0, hM 1 (by norm_num),
    hM 2 (by norm_num), ite_true, decide_eq_true_eq, nbLive]
  cases (y : ℕ).testBit ((i.val + L - 1) % L) <;> cases (y : ℕ).testBit i.val <;>
    cases (y : ℕ).testBit ((i.val + 1) % L) <;> simp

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

theorem P_dil (y : St L) : ((((ρ1 ^ 2 * ρ2) ^ L : ℚ)) : ℝ) ≤ PL ρ1 ρ2 y (dil y) := by
  simp only [PL]
  rw [← weight_allHeads ρ1 ρ2]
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
      rw [pow_succ' ((((ρ1 ^ 2 * ρ2) ^ L : ℚ)) : ℝ) k, pow_succ' (PL ρ1 ρ2) k, Matrix.mul_apply,
        Function.iterate_succ_apply]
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

/-! ### Theorem 1′ (ii): the quasi-stationary lifetime -/

/-- The full line as a living state. -/
def fullL : (line L).Living L := ⟨full L, (living_iff _).mpr ⟨0, full_live 0⟩⟩

section QSD
variable {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1)
include h1 h1' h2 h2'

theorem alive_sum (n : ℕ) :
    ∑ y : (line L).Living L, (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1' h2')).Q ^ n)
      fullL y = 1 - deadP (L := L) ρ1 ρ2 n := by
  rw [← alive_eq h1 h1' h2 h2' n,
    ← Fintype.sum_subtype_add_sum_subtype (fun z : St L => (z : ℕ) % 2 ^ L ≠ 0)
      (fun y => (PL ρ1 ρ2 ^ n) (full L) y * ind (∃ i, liveL y i = true))]
  have h0 : ∑ y : {z : St L // ¬ ((z : ℕ) % 2 ^ L ≠ 0)},
      (PL ρ1 ρ2 ^ n) (full L) y * ind (∃ i, liveL y.1 i = true) = 0 :=
    sum_eq_zero fun y _ => by rw [ind_neg (fun h => y.2 ((living_iff y.1).mpr h)), mul_zero]
  rw [h0, add_zero]
  refine sum_congr rfl fun y _ => ?_
  rw [killed_pow h1 h1' h2 h2', ind_pos ((living_iff y.1).mp y.2), mul_one]
  rfl

/-- **λ^(⌊L/2⌋ + n) ≥ q^(L·⌊L/2⌋)·(1 - P_full(dead at n))** for every quasi-stationary law (μ, λ). -/
theorem lam_pow_ge {μ : (line L).Living L → ℝ} {lam : ℝ}
    (hμ : ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1' h2')).IsQSD μ lam) (n : ℕ) :
    ((((ρ1 ^ 2 * ρ2) ^ L : ℚ)) : ℝ) ^ (L / 2) * (1 - deadP (L := L) ρ1 ρ2 n) ≤ lam ^ (L / 2 + n) := by
  set K := (line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1' h2')
  set c := ((((ρ1 ^ 2 * ρ2) ^ L : ℚ)) : ℝ) ^ (L / 2)
  have hQ : ∀ k x y, 0 ≤ (K.Q ^ k) x y := pow_entry_nonneg K.Q K.nonneg
  have hA : 0 ≤ 1 - deadP (L := L) ρ1 ρ2 n := by
    rw [← alive_sum h1 h1' h2 h2' n]; exact sum_nonneg fun y _ => hQ n _ y
  rw [← hμ.survival_eq, KilledChain.survival]
  have e : ∑ y, (Matrix.vecMul μ (K.Q ^ (L / 2 + n))) y =
      ∑ x, μ x * ∑ z, (K.Q ^ (L / 2)) x z * ∑ y, (K.Q ^ n) z y := by
    simp only [pow_add, Matrix.vecMul, dotProduct, Matrix.mul_apply, mul_sum]
    rw [sum_comm]
    refine sum_congr rfl fun x _ => ?_
    rw [sum_comm]
  rw [e]
  calc c * (1 - deadP (L := L) ρ1 ρ2 n)
      = ∑ x, μ x * (c * ∑ y, (K.Q ^ n) fullL y) := by
        rw [alive_sum h1 h1' h2 h2' n, ← sum_mul, hμ.total, one_mul]
    _ ≤ ∑ x, μ x * ((K.Q ^ (L / 2)) x fullL * ∑ y, (K.Q ^ n) fullL y) := by
        refine sum_le_sum fun x _ => mul_le_mul_of_nonneg_left ?_ (hμ.nonneg x)
        refine mul_le_mul_of_nonneg_right ?_ (sum_nonneg fun y _ => hQ n _ y)
        rw [killed_pow h1 h1' h2 h2']
        exact reach_full h1 h1' h2 h2' x.1 ((living_iff x.1).mp x.2)
    _ ≤ ∑ x, μ x * ∑ z, (K.Q ^ (L / 2)) x z * ∑ y, (K.Q ^ n) z y := by
        refine sum_le_sum fun x _ => mul_le_mul_of_nonneg_left ?_ (hμ.nonneg x)
        exact single_le_sum (f := fun z => (K.Q ^ (L / 2)) x z * ∑ y, (K.Q ^ n) z y)
          (fun z _ => mul_nonneg (hQ _ x z) (sum_nonneg fun y _ => hQ n z y)) (mem_univ _)

/-- The death rate from any quasi-stationary law is at least β^L, so λ < 1 when β > 0. -/
theorem hazard_ge {μ : (line L).Living L → ℝ} {lam : ℝ}
    (hμ : ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1' h2')).IsQSD μ lam) :
    ((((1 - ρ1) ^ 2 * (1 - ρ2) : ℚ)) : ℝ) ^ L ≤
      ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1' h2')).hazard μ := by
  set K := (line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1' h2')
  have hdeath : ∀ x, ((((1 - ρ1) ^ 2 * (1 - ρ2) : ℚ)) : ℝ) ^ L ≤ K.death x := by
    intro x
    rw [killed_death]
    have h0mem : (⟨0, by positivity⟩ : Fin (2 ^ (line L).A)) ∈
        univ.filter (fun y : Fin (2 ^ (line L).A) => (y : ℕ) % 2 ^ L = 0) := by simp
    refine le_trans ?_ (single_le_sum (fun y _ => by
      exact_mod_cast (line L).P_nonneg (bias_nonneg h1 h2) (bias_le_one h1' h2') x.1 y) h0mem)
    have := P_empty_ge (NeZero.pos L) h1 h1' h2 h2' x.1
    push_cast at this ⊢; exact_mod_cast this
  have : K.hazard μ ≥ ∑ x, μ x * ((((1 - ρ1) ^ 2 * (1 - ρ2) : ℚ)) : ℝ) ^ L :=
    sum_le_sum fun x _ => mul_le_mul_of_nonneg_left (hdeath x) (hμ.nonneg x)
  rwa [← sum_mul, hμ.total, one_mul] at this

end QSD

theorem small_L (L : ℕ) (hL : 5 ≤ L) : (L : ℝ) * (2 / 5) ^ L ≤ 1 / 10 := by
  induction L, hL using Nat.le_induction with
  | base => norm_num
  | succ k hk ih =>
    have hk' : (5 : ℝ) ≤ k := by exact_mod_cast hk
    push_cast
    have ha : ((k : ℝ) + 1) / k ≤ 6 / 5 := by
      rw [div_le_div_iff₀ (by linarith) (by norm_num)]; linarith
    have hb : 0 ≤ (k : ℝ) * (2 / 5) ^ k := by positivity
    have hc : 0 ≤ ((k : ℝ) + 1) / k := by positivity
    calc ((k : ℝ) + 1) * (2 / 5) ^ (k + 1) = (2 / 5) * (((k : ℝ) + 1) / k) * (k * (2 / 5) ^ k) := by
          field_simp; ring
      _ ≤ (2 / 5) * (6 / 5) * (k * (2 / 5) ^ k) := by gcongr
      _ ≤ (2 / 5) * (6 / 5) * (1 / 10) := by gcongr
      _ ≤ 1 / 10 := by norm_num

/-- **Theorem 1, the lower bound on the quasi-stationary lifetime (machine-checked).** On the line of L ≥ 5
cells of gump over fresh coins with ρ1, ρ2 < 1 and q = ρ1²ρ2 ≥ 4/5, ε = 1 - q, for every quasi-stationary law
(μ, λ) of the line killed at its death:
  ln τ ≥ L·ln(1/(2ε)) - ln((5/2)·L) - ln(4·ln 2 + 4·⌊L/2⌋·L·ln(1/q)). -/
theorem lntau_ge {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 < 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 < 1)
    (hq : 4 / 5 ≤ ρ1 ^ 2 * ρ2) (hL5 : 5 ≤ L) {μ : (line L).Living L → ℝ} {lam : ℝ}
    (hμ : ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).IsQSD μ lam) :
    (L : ℝ) * Real.log (1 / (2 * ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ))) - Real.log (5 / 2 * L) -
        Real.log (4 * Real.log 2 + 4 * ((L / 2 : ℕ) : ℝ) * L * Real.log (1 / ((ρ1 ^ 2 * ρ2 : ℚ) : ℝ))) ≤
      Real.log (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).lifetime μ) := by
  set K := (line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)
  have hq1 : ρ1 ^ 2 * ρ2 < 1 := by
    calc ρ1 ^ 2 * ρ2 ≤ ρ1 ^ 2 * 1 := by gcongr
      _ < 1 := by nlinarith
  set ε : ℝ := ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ)
  set q : ℝ := ((ρ1 ^ 2 * ρ2 : ℚ) : ℝ)
  have hε : 0 < ε := by simp only [ε]; exact_mod_cast (by linarith : (0 : ℚ) < 1 - ρ1 ^ 2 * ρ2)
  have hε5 : ε ≤ 1 / 5 := by
    simp only [ε]; rw [show (1 / 5 : ℝ) = ((1 / 5 : ℚ) : ℝ) by norm_num]
    exact_mod_cast (by linarith : 1 - ρ1 ^ 2 * ρ2 ≤ (1 : ℚ) / 5)
  have hq0 : 0 < q := by simp only [q]; exact_mod_cast (by linarith : (0 : ℚ) < ρ1 ^ 2 * ρ2)
  have hqle : q ≤ 1 := by simp only [q]; exact_mod_cast hq1.le
  have hLr : (5 : ℝ) ≤ L := by exact_mod_cast hL5
  set δ : ℝ := 5 / 2 * L * (2 * ε) ^ L
  have hδ0 : 0 < δ := by positivity
  have hδ : δ ≤ 1 / 4 := by
    have h2e : (2 * ε) ^ L ≤ (2 / 5) ^ L := pow_le_pow_left₀ (by positivity) (by linarith) L
    have := small_L L hL5
    calc δ = 5 / 2 * (L * (2 * ε) ^ L) := by ring
      _ ≤ 5 / 2 * (L * (2 / 5) ^ L) := by gcongr
      _ ≤ 5 / 2 * (1 / 10) := by gcongr
      _ = 1 / 4 := by norm_num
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
  have hdead := dead_le (L := L) h1 h1'.le h2 h2'.le hq hq1 (by omega) n
  set s0 := L / 2
  have hpow := lam_pow_ge h1 h1'.le h2 h2'.le hμ n
  set c : ℝ := ((((ρ1 ^ 2 * ρ2) ^ L : ℚ)) : ℝ) ^ s0
  have hc : c = q ^ (L * s0) := by simp only [c, q]; push_cast; ring
  have hc0 : 0 < c := by rw [hc]; positivity
  have hlam : c / 2 ≤ lam ^ (s0 + n) := by
    refine le_trans ?_ hpow
    have hdead' : deadP (L := L) ρ1 ρ2 n ≤ n * δ := hdead
    have : deadP (L := L) ρ1 ρ2 n ≤ 1 / 2 := hdead'.trans hnδ
    nlinarith
  have hlam0 : 0 < lam := by
    rcases (hμ.lam_nonneg).lt_or_eq with h | h
    · exact h
    · exfalso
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
  -- (s0 + n)·(-ln λ) ≤ ln 2 + s0·L·ln(1/q) =: C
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
  have hδlog : Real.log δ = Real.log (5 / 2 * L) + L * Real.log (2 * ε) := by
    simp only [δ]; rw [Real.log_mul (by positivity) (by positivity), Real.log_pow]
  have h4C : 4 * Real.log 2 + 4 * ((L / 2 : ℕ) : ℝ) * L * Real.log (1 / q) = 4 * C := by simp only [C, s0]; ring
  have hlog1 : Real.log (1 / (2 * ε)) = -Real.log (2 * ε) := by rw [one_div, Real.log_inv]
  have hlast : Real.log (1 / (4 * δ * C)) = -(Real.log δ + Real.log (4 * C)) := by
    rw [one_div, Real.log_inv, show 4 * δ * C = δ * (4 * C) by ring, Real.log_mul hδ0.ne' (by positivity)]
  rw [h4C, hlog1]
  linarith

/-- **Theorem 1 of the paper, both sides, machine-checked.** On the line of L ≥ 5 cells of gump over fresh coins,
0 ≤ ρ1, ρ2 < 1 and q = ρ1²ρ2 ≥ 4/5: the line killed at its death has a dominant quasi-stationary law, and every
quasi-stationary law (μ, λ) has
  L·ln(1/(2ε)) - ln((5/2)·L) - ln(4 ln 2 + 4·⌊L/2⌋·L·ln(1/q)) ≤ ln τ ≤ L·ln(1/β),
ε = 1 - q, β = (1 - ρ1)²(1 - ρ2), τ = E_μ T. -/
theorem line_lifetime {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 < 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 < 1)
    (hq : 4 / 5 ≤ ρ1 ^ 2 * ρ2) (hL5 : 5 ≤ L) :
    (∃ μ lam, ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2)
      (bias_le_one h1'.le h2'.le)).IsDominantQSD μ lam) ∧
    ∀ {μ : (line L).Living L → ℝ} {lam : ℝ},
      ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).IsQSD μ lam →
      (L : ℝ) * Real.log (1 / (2 * ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ))) - Real.log (5 / 2 * L) -
          Real.log (4 * Real.log 2 + 4 * ((L / 2 : ℕ) : ℝ) * L * Real.log (1 / ((ρ1 ^ 2 * ρ2 : ℚ) : ℝ))) ≤
        Real.log (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).lifetime μ) ∧
      Real.log (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).lifetime μ) ≤
        L * Real.log (1 / (((1 - ρ1) ^ 2 * (1 - ρ2) : ℚ) : ℝ)) := by
  refine ⟨?_, fun hμ => ⟨lntau_ge h1 h1' h2 h2' hq hL5 hμ, ?_⟩⟩
  · haveI : Nonempty ((line L).Living L) := ⟨fullL⟩
    exact (line L).exists_dominant _ _ _ _
  · have hβ : (0 : ℚ) < (1 - ρ1) ^ 2 * (1 - ρ2) := by
      have : 0 < 1 - ρ1 := by linarith
      have : 0 < 1 - ρ2 := by linarith
      positivity
    exact (lifetime_le (NeZero.pos L) h1 h1'.le h2 h2'.le hβ hμ).2

end RowLife
end Gump
