/-
Theorem 2 of `research/blast/b2free/PROOF.md`, both bounds on ln τ, for the kagome row over gump's real shared coins
(`RowLifeKagomeMain.lean`), machine-checked: the line's argument (`RowLifeQSD.lean`, `RowLifeSharp.lean`) carried over.

  `dead_leR`       from the full row, P(dead at generation n) ≤ n·(2ε̃)^L(1 + L/4), L = 2N;
  `reach_fullR`    Lemma 5 (b) for the row: P(full row after N generations) ≥ (ρ1³ρ2²)^(N·N) ≥ q^(L·N);
  `lam_pow_geR`, `hazard_geR`, `lntau_of_deadR`: Theorem 1′ (i)–(iii) for the row;
  `lntau_row`      **Theorem 2**: if ε̃ ≤ 1/5 and ρ1, ρ2 < 1, for every even L = 2N ≥ 4 and every quasi-stationary
                   law of the row killed at its death,
                   L·ln(1/(2ε̃)) − ln(1 + L/4) − ln(4 ln 2 + 2L²·ln(1/q)) ≤ ln τ ≤ L·ln(1/β); a dominant law exists.
-/
import GumpMath.RowLifeKagomeMain

set_option linter.unusedSectionVars false

namespace Gump
namespace RowLife
namespace Row
open Finset Skin Peierls Gump.Chain

variable {N : ℕ} [NeZero N]

theorem biasR_nonneg {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h2 : 0 ≤ ρ2) (j : ℕ) : 0 ≤ biasR ρ1 ρ2 j := by
  unfold biasR; split <;> assumption

theorem biasR_le_one {ρ1 ρ2 : ℚ} (h1 : ρ1 ≤ 1) (h2 : ρ2 ≤ 1) (j : ℕ) : biasR ρ1 ρ2 j ≤ 1 := by
  unfold biasR; split <;> assumption

theorem ind_alive_addR (y : StR N) : ind (∃ i, liveR y i = true) + ind (∀ i, dry liveR y i) = 1 := by
  by_cases h : ∀ i, dry liveR y i
  · rw [ind_neg, ind_pos h, zero_add]
    rintro ⟨i, hi⟩; have := h i; simp [dry, hi] at this
  · rw [ind_pos, ind_neg h, add_zero]
    push Not at h; obtain ⟨i, hi⟩ := h; exact ⟨i, by simpa [dry] using hi⟩

section Accounting
variable {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1)
include h1 h1' h2 h2'

theorem PR_rowR (y : StR N) : ∑ x, PR ρ1 ρ2 y x = 1 := by
  simp only [PR]; exact_mod_cast (row N).P_row_sum (biasR ρ1 ρ2) y

theorem PR_pow_rowR : ∀ (n : ℕ) (y : StR N), ∑ x, (PR ρ1 ρ2 ^ n) y x = 1
  | 0, y => by simp [Matrix.one_apply]
  | n + 1, y => by
      simp only [pow_succ, Matrix.mul_apply]
      rw [sum_comm]
      simp only [← sum_mul, ← mul_sum, PR_rowR h1 h1' h2 h2', mul_one]
      exact PR_pow_rowR n y

/-- A dead line stays dead: from a state with every cell dead, the next state is dead with probability 1. -/
theorem dead_staysR (y : StR N) (hy : ∀ i, dry liveR y i) :
    ∑ x, PR ρ1 ρ2 y x * ind (∀ i, dry liveR x i) = 1 := by
  obtain ⟨-, hD, -⟩ := row_hyps (N := N) h1 h1' h2 h2'
  rw [← PR_rowR h1 h1' h2 h2' y]
  refine sum_congr rfl fun x _ => ?_
  by_cases hP : PR ρ1 ρ2 y x = 0
  · rw [hP, zero_mul]
  · rw [ind_pos (fun i => hD y x hP i ⟨hy _, hy _, hy _⟩), mul_one]

/-- The probability that the line is dead at generation n, from the full line. -/
noncomputable def deadPR (ρ1 ρ2 : ℚ) (n : ℕ) : ℝ := ∑ y, (PR (N := N) ρ1 ρ2 ^ n) (fullR N) y * ind (∀ i, dry liveR y i)

/-- The probability that the line is alive at generation n and dead at n + 1. -/
noncomputable def incPR (ρ1 ρ2 : ℚ) (n : ℕ) : ℝ :=
  ∑ y, (PR (N := N) ρ1 ρ2 ^ n) (fullR N) y *
    (ind (∃ i, liveR y i = true) * ∑ x, PR ρ1 ρ2 y x * ind (∀ i, dry liveR x i))

theorem deadP_succR (n : ℕ) : deadPR (N := N) ρ1 ρ2 (n + 1) = deadPR (N := N) ρ1 ρ2 n + incPR (N := N) ρ1 ρ2 n := by
  have hexp : deadPR (N := N) ρ1 ρ2 (n + 1) =
      ∑ y, (PR ρ1 ρ2 ^ n) (fullR N) y * ∑ x, PR ρ1 ρ2 y x * ind (∀ i, dry liveR x i) := by
    simp only [deadPR, pow_succ, Matrix.mul_apply, sum_mul, mul_sum]
    rw [sum_comm]
    exact sum_congr rfl fun y _ => sum_congr rfl fun x _ => by ring
  rw [hexp, deadPR, incPR, ← sum_add_distrib]
  refine sum_congr rfl fun y _ => ?_
  by_cases hd : ∀ i, dry liveR y i
  · rw [dead_staysR h1 h1' h2 h2' y hd, ind_pos hd, ind_neg]
    · ring
    · rintro ⟨i, hi⟩; have := hd i; simp [dry, hi] at this
  · rw [ind_neg hd, ind_pos]
    · ring
    · push Not at hd; obtain ⟨i, hi⟩ := hd; exact ⟨i, by simpa [dry] using hi⟩

theorem deadP_zeroR : deadPR (N := N) ρ1 ρ2 0 = 0 := by
  simp only [deadPR, pow_zero, Matrix.one_apply]
  rw [sum_eq_single (fullR N) (fun y _ hy => by simp [Ne.symm hy]) (by simp), if_pos rfl, one_mul, ind_neg]
  intro h; have := h 0; simp [dry, fullR_live] at this

/-- From the full row, P(dead at generation n) ≤ n·(2ε̃)^L·(1 + L/4), L = 2N, when ε̃ ≤ 1/5. -/
theorem dead_leR (hq1 : ρ1 ^ 2 * ρ2 < 1) (hε : epsT ρ1 ρ2 ≤ 1 / 5) (n : ℕ) :
    deadPR (N := N) ρ1 ρ2 n ≤ n * ((2 * epsT ρ1 ρ2) ^ (2 * N) * (1 + ((2 * N : ℕ) : ℝ) / 4)) := by
  induction n with
  | zero => rw [deadP_zeroR h1 h1' h2 h2']; simp
  | succ n ih =>
    rw [deadP_succR h1 h1' h2 h2', Nat.cast_succ, add_mul, one_mul]
    exact add_le_add ih (row_peierls2 h1 h1' h2 h2' hq1 hε n)

/-- The probability that the line is alive at generation n is 1 - P(dead at n). -/
theorem alive_eqR (n : ℕ) :
    ∑ y, (PR (N := N) ρ1 ρ2 ^ n) (fullR N) y * ind (∃ i, liveR y i = true) = 1 - deadPR (N := N) ρ1 ρ2 n := by
  rw [deadPR, ← PR_pow_rowR h1 h1' h2 h2' n (fullR N), ← sum_sub_distrib]
  refine sum_congr rfl fun y _ => ?_
  have := ind_alive_addR y
  rw [show ind (∃ i, liveR y i = true) = 1 - ind (∀ i, dry liveR y i) by linarith]; ring

end Accounting

/-! ### The killed chain and the line's kernel -/

theorem living_iffR (x : StR N) : (x : ℕ) % 2 ^ (2 * N) ≠ 0 ↔ ∃ i, liveR x i = true := by
  rw [Ne, mod_two_pow_eq_zero_iff]
  constructor
  · intro h; push Not at h
    obtain ⟨i, hi, hb⟩ := h
    refine ⟨(i : ZMod (2 * N)), ?_⟩
    simp only [liveR, ZMod.val_natCast, Nat.mod_eq_of_lt hi]
    simpa using hb
  · rintro ⟨i, hi⟩ h
    have := h i.val (ZMod.val_lt i)
    simp [liveR] at hi; rw [hi] at this; contradiction

theorem dead_iffR (x : StR N) : (x : ℕ) % 2 ^ (2 * N) = 0 ↔ ∀ i, dry liveR x i := by
  have := living_iffR x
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
def allHeadsR (N : ℕ) : ℕ := 2 ^ (row N).M - 1

theorem prod_range_five {M : Type*} [CommMonoid M] (f : ℕ → M) : ∀ n : ℕ,
    ∏ j ∈ range (5 * n), f j = ∏ k ∈ range n, (f (5 * k) * f (5 * k + 1) * f (5 * k + 2) * f (5 * k + 3) * f (5 * k + 4))
  | 0 => by simp
  | n + 1 => by
      rw [show 5 * (n + 1) = 5 * n + 1 + 1 + 1 + 1 + 1 by ring, prod_range_succ, prod_range_succ, prod_range_succ,
        prod_range_succ, prod_range_succ, prod_range_five f n, prod_range_succ]
      simp only [mul_assoc]

theorem weight_allHeadsR (ρ1 ρ2 : ℚ) :
    (row N).weight (biasR ρ1 ρ2) (allHeadsR N) = (ρ1 ^ 3 * ρ2 ^ 2) ^ N := by
  simp only [Skin.weight, allHeadsR, Nat.testBit_two_pow_sub_one]
  rw [prod_congr rfl (fun j hj => by rw [if_pos (by simpa using hj)]), row_M, prod_range_five,
    show (ρ1 ^ 3 * ρ2 ^ 2) ^ N = ∏ i ∈ range N, (ρ1 ^ 3 * ρ2 ^ 2) by simp]
  refine prod_congr rfl fun k _ => ?_
  simp only [biasR, show (5 * k) % 5 = 0 by omega, show (5 * k + 1) % 5 = 1 by omega,
    show (5 * k + 2) % 5 = 2 by omega, show (5 * k + 3) % 5 = 3 by omega, show (5 * k + 4) % 5 = 4 by omega]
  norm_num
  ring

/-- One generation with every coin heads: the live set grows by one site on each side. -/
def dilR (y : StR N) : StR N := ⟨(row N).next y (allHeadsR N), (row N).next_lt _ _⟩

theorem nbLive_iffR (y : StR N) (i : ZMod (2 * N)) :
    nbLiveR N y i.val ↔ liveR y (i - 1) = true ∨ liveR y i = true ∨ liveR y (i + 1) = true := by
  simp only [nbLiveR, liveR, val_sub_one, val_add_one]

theorem dil_liveR (y : StR N) (i : ZMod (2 * N)) :
    liveR (dilR y) i = true ↔ liveR y (i - 1) = true ∨ liveR y i = true ∨ liveR y (i + 1) = true := by
  rw [← nbLive_iffR]
  have hN : 0 < N := NeZero.pos N
  have hi := ZMod.val_lt i
  have hM : ∀ j < 5 * N, (allHeadsR N).testBit j = true := fun j hj => by
    simp only [allHeadsR, Nat.testBit_two_pow_sub_one, row_M, decide_eq_true_eq]; omega
  have hb : bR (allHeadsR N) i.val = 3 := by
    unfold bR bit
    rw [hM _ (by omega), hM _ (by omega), hM _ (by omega), hM _ (by omega), hM _ (by omega)]
    split <;> simp
  simp only [liveR, dilR, rowR_next hN _ _ hi, hb, decide_eq_true_eq, nbLiveR, bit]
  cases (y : ℕ).testBit ((i.val + 2 * N - 1) % (2 * N)) <;> cases (y : ℕ).testBit i.val <;>
    cases (y : ℕ).testBit ((i.val + 1) % (2 * N)) <;> simp

section Killed
variable {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1)
include h1 h1' h2 h2'

/-- **The killed chain's powers are the line kernel's**, on living states (the dead line is absorbing). -/
theorem killed_powR : ∀ (n : ℕ) (x y : (row N).Living (2 * N)),
    (((row N).killed (biasR ρ1 ρ2) (2 * N) (biasR_nonneg h1 h2) (biasR_le_one h1' h2')).Q ^ n) x y =
      (PR ρ1 ρ2 ^ n) x.1 y.1
  | 0, x, y => by
      simp only [pow_zero, Matrix.one_apply]
      by_cases h : x = y
      · subst h; simp
      · rw [if_neg h, if_neg (fun h' => h (Subtype.ext h'))]
  | n + 1, x, y => by
      obtain ⟨-, hD, -⟩ := row_hyps (N := N) h1 h1' h2 h2'
      simp only [pow_succ, Matrix.mul_apply, killed_powR n]
      rw [← Fintype.sum_subtype_add_sum_subtype (fun z : StR N => (z : ℕ) % 2 ^ (2 * N) ≠ 0)
        (fun z => (PR ρ1 ρ2 ^ n) x.1 z * PR ρ1 ρ2 z y.1)]
      have h0 : ∑ z : {z : StR N // ¬ ((z : ℕ) % 2 ^ (2 * N) ≠ 0)}, (PR ρ1 ρ2 ^ n) x.1 z * PR ρ1 ρ2 z y.1 = 0 := by
        refine sum_eq_zero fun z _ => ?_
        have hz : ∀ i, dry liveR z.1 i := (dead_iffR z.1).mp (by simpa using z.2)
        by_cases hP : PR ρ1 ρ2 z.1 y.1 = 0
        · rw [hP, mul_zero]
        · exfalso
          have hy := (living_iffR y.1).mp y.2
          obtain ⟨i, hi⟩ := hy
          have := hD z.1 y.1 hP i ⟨hz _, hz _, hz _⟩
          simp [dry, hi] at this
      rw [h0, add_zero]
      rfl

theorem P_dilR (y : StR N) : ((((ρ1 ^ 3 * ρ2 ^ 2) ^ N : ℚ)) : ℝ) ≤ PR ρ1 ρ2 y (dilR y) := by
  simp only [PR]
  rw [← weight_allHeadsR ρ1 ρ2]
  have hle := single_le_sum (s := range (2 ^ (row N).M))
    (f := fun ω => if (row N).next y ω = ((dilR y : StR N) : ℕ) then (row N).weight (biasR ρ1 ρ2) ω else 0)
    (fun ω _ => by
      split
      · exact (row N).weight_nonneg (biasR_nonneg h1 h2) (biasR_le_one h1' h2') ω
      · exact le_refl _) (mem_range.mpr (Nat.sub_lt (by positivity) one_pos) : allHeadsR N ∈ range (2 ^ (row N).M))
  simp only [dilR, ite_true] at hle
  exact_mod_cast hle

theorem pow_dilR : ∀ (k : ℕ) (y : StR N),
    ((((ρ1 ^ 3 * ρ2 ^ 2) ^ N : ℚ)) : ℝ) ^ k ≤ (PR ρ1 ρ2 ^ k) y (dilR^[k] y)
  | 0, y => by simp
  | k + 1, y => by
      obtain ⟨hP0, -, -⟩ := row_hyps (N := N) h1 h1' h2 h2'
      rw [pow_succ' ((((ρ1 ^ 3 * ρ2 ^ 2) ^ N : ℚ)) : ℝ) k, pow_succ' (PR ρ1 ρ2) k, Matrix.mul_apply,
        Function.iterate_succ_apply]
      refine le_trans ?_ (single_le_sum (fun w _ => mul_nonneg (hP0 y w)
        (pow_entry_nonneg _ hP0 k w _)) (mem_univ (dilR y)))
      exact mul_le_mul (P_dilR h1 h1' h2 h2' y) (pow_dilR k (dilR y)) (by positivity) (hP0 _ _)

end Killed

theorem dil_spreadR (y : StR N) (c : ZMod (2 * N)) (hc : liveR y c = true) : ∀ k j : ℕ, j ≤ k →
    liveR (dilR^[k] y) (c + j) = true ∧ liveR (dilR^[k] y) (c - j) = true
  | 0, j, hj => by obtain rfl : j = 0 := by omega
                   simp [hc]
  | k + 1, j, hj => by
      rw [Function.iterate_succ_apply']
      rcases Nat.lt_or_ge j (k + 1) with h | h
      · obtain ⟨a, b⟩ := dil_spreadR y c hc k j (by omega)
        exact ⟨(dil_liveR _ _).mpr (Or.inr (Or.inl a)), (dil_liveR _ _).mpr (Or.inr (Or.inl b))⟩
      · obtain rfl : j = k + 1 := by omega
        obtain ⟨a, b⟩ := dil_spreadR y c hc k k le_rfl
        refine ⟨(dil_liveR _ _).mpr (Or.inl ?_), (dil_liveR _ _).mpr (Or.inr (Or.inr ?_))⟩
        · rwa [show c + ((k + 1 : ℕ) : ZMod (2 * N)) - 1 = c + k by push_cast; ring]
        · rwa [show c - ((k + 1 : ℕ) : ZMod (2 * N)) + 1 = c - k by push_cast; ring]

theorem eq_fullR (z : StR N) (h : ∀ i, liveR z i = true) : z = fullR N := by
  apply Fin.ext
  apply Nat.eq_of_testBit_eq
  intro j
  simp only [fullR, Nat.testBit_two_pow_sub_one, row_A]
  by_cases hj : j < 2 * N
  · have := h (j : ZMod (2 * N))
    simp only [liveR, ZMod.val_natCast, Nat.mod_eq_of_lt hj] at this
    simp [this, hj]
  · have hz : (z : ℕ) < 2 ^ j := lt_of_lt_of_le (by simpa [row_A] using z.2)
      (Nat.pow_le_pow_right (by norm_num) (by omega))
    simp [Nat.testBit_lt_two_pow hz, hj]

/-- After ⌊L/2⌋ generations with every coin heads, a line with a live cell is full. -/
theorem dil_fullR (y : StR N) (hy : ∃ i, liveR y i = true) : dilR^[N] y = fullR N := by
  obtain ⟨c, hc⟩ := hy
  apply eq_fullR
  intro i
  set v := (i - c).val
  have hv : v < 2 * N := ZMod.val_lt _
  have hvc : (v : ZMod (2 * N)) = i - c := ZMod.natCast_zmod_val _
  rcases Nat.lt_or_ge N v with h | h
  · have := (dil_spreadR y c hc N (2 * N - v) (by omega)).2
    rwa [show c - ((2 * N - v : ℕ) : ZMod (2 * N)) = i by
      rw [Nat.cast_sub hv.le, ZMod.natCast_self, hvc]; ring] at this
  · have := (dil_spreadR y c hc N v h).1
    rwa [hvc, add_sub_cancel] at this

/-- **Lemma 5 (b)**: from every state with a live cell, P(full line after ⌊L/2⌋ generations) ≥ q^(L·⌊L/2⌋). -/
theorem reach_fullR {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1)
    (y : StR N) (hy : ∃ i, liveR y i = true) :
    ((((ρ1 ^ 3 * ρ2 ^ 2) ^ N : ℚ)) : ℝ) ^ (N) ≤ (PR ρ1 ρ2 ^ (N)) y (fullR N) := by
  have := pow_dilR h1 h1' h2 h2' (N) y
  rwa [dil_fullR y hy] at this

/-! ### Theorem 1′ (ii): the quasi-stationary lifetime -/

/-- The full line as a living state. -/
def fullLR : (row N).Living (2 * N) := ⟨fullR N, (living_iffR _).mpr ⟨0, fullR_live 0⟩⟩

section QSD
variable {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1)
include h1 h1' h2 h2'

theorem alive_sumR (n : ℕ) :
    ∑ y : (row N).Living (2 * N), (((row N).killed (biasR ρ1 ρ2) (2 * N) (biasR_nonneg h1 h2) (biasR_le_one h1' h2')).Q ^ n)
      fullLR y = 1 - deadPR (N := N) ρ1 ρ2 n := by
  rw [← alive_eqR h1 h1' h2 h2' n,
    ← Fintype.sum_subtype_add_sum_subtype (fun z : StR N => (z : ℕ) % 2 ^ (2 * N) ≠ 0)
      (fun y => (PR ρ1 ρ2 ^ n) (fullR N) y * ind (∃ i, liveR y i = true))]
  have h0 : ∑ y : {z : StR N // ¬ ((z : ℕ) % 2 ^ (2 * N) ≠ 0)},
      (PR ρ1 ρ2 ^ n) (fullR N) y * ind (∃ i, liveR y.1 i = true) = 0 :=
    sum_eq_zero fun y _ => by rw [ind_neg (fun h => y.2 ((living_iffR y.1).mpr h)), mul_zero]
  rw [h0, add_zero]
  refine sum_congr rfl fun y _ => ?_
  rw [killed_powR h1 h1' h2 h2', ind_pos ((living_iffR y.1).mp y.2), mul_one]
  rfl

/-- **λ^(⌊L/2⌋ + n) ≥ q^(L·⌊L/2⌋)·(1 - P_full(dead at n))** for every quasi-stationary law (μ, λ). -/
theorem lam_pow_geR {μ : (row N).Living (2 * N) → ℝ} {lam : ℝ}
    (hμ : ((row N).killed (biasR ρ1 ρ2) (2 * N) (biasR_nonneg h1 h2) (biasR_le_one h1' h2')).IsQSD μ lam) (n : ℕ) :
    ((((ρ1 ^ 3 * ρ2 ^ 2) ^ N : ℚ)) : ℝ) ^ (N) * (1 - deadPR (N := N) ρ1 ρ2 n) ≤ lam ^ (N + n) := by
  set K := (row N).killed (biasR ρ1 ρ2) (2 * N) (biasR_nonneg h1 h2) (biasR_le_one h1' h2')
  set c := ((((ρ1 ^ 3 * ρ2 ^ 2) ^ N : ℚ)) : ℝ) ^ (N)
  have hQ : ∀ k x y, 0 ≤ (K.Q ^ k) x y := pow_entry_nonneg K.Q K.nonneg
  have hA : 0 ≤ 1 - deadPR (N := N) ρ1 ρ2 n := by
    rw [← alive_sumR h1 h1' h2 h2' n]; exact sum_nonneg fun y _ => hQ n _ y
  rw [← hμ.survival_eq, KilledChain.survival]
  have e : ∑ y, (Matrix.vecMul μ (K.Q ^ (N + n))) y =
      ∑ x, μ x * ∑ z, (K.Q ^ (N)) x z * ∑ y, (K.Q ^ n) z y := by
    simp only [pow_add, Matrix.vecMul, dotProduct, Matrix.mul_apply, mul_sum]
    rw [sum_comm]
    refine sum_congr rfl fun x _ => ?_
    rw [sum_comm]
  rw [e]
  calc c * (1 - deadPR (N := N) ρ1 ρ2 n)
      = ∑ x, μ x * (c * ∑ y, (K.Q ^ n) fullLR y) := by
        rw [alive_sumR h1 h1' h2 h2' n, ← sum_mul, hμ.total, one_mul]
    _ ≤ ∑ x, μ x * ((K.Q ^ (N)) x fullLR * ∑ y, (K.Q ^ n) fullLR y) := by
        refine sum_le_sum fun x _ => mul_le_mul_of_nonneg_left ?_ (hμ.nonneg x)
        refine mul_le_mul_of_nonneg_right ?_ (sum_nonneg fun y _ => hQ n _ y)
        rw [killed_powR h1 h1' h2 h2']
        exact reach_fullR h1 h1' h2 h2' x.1 ((living_iffR x.1).mp x.2)
    _ ≤ ∑ x, μ x * ∑ z, (K.Q ^ (N)) x z * ∑ y, (K.Q ^ n) z y := by
        refine sum_le_sum fun x _ => mul_le_mul_of_nonneg_left ?_ (hμ.nonneg x)
        exact single_le_sum (f := fun z => (K.Q ^ (N)) x z * ∑ y, (K.Q ^ n) z y)
          (fun z _ => mul_nonneg (hQ _ x z) (sum_nonneg fun y _ => hQ n z y)) (mem_univ _)


end QSD

/-! ### The upper bound: all coins tails -/

theorem next_zeroR (x : ℕ) : (row N).next x 0 = 0 := by
  have hN : 0 < N := NeZero.pos N
  apply Nat.eq_of_testBit_eq
  intro m
  rw [Nat.zero_testBit]
  by_cases hm : m < 2 * N
  · rw [rowR_next hN x 0 hm]
    have : bR 0 m = 0 := by unfold bR bit; simp
    simp only [this, bit, add_zero, decide_eq_false_iff_not, not_le]
    split_ifs <;> omega
  · rw [Skin.next, testBit_bits]; simp [row_A, hm]

theorem weight_zeroR (ρ1 ρ2 : ℚ) :
    (row N).weight (biasR ρ1 ρ2) 0 = ((1 - ρ1) ^ 3 * (1 - ρ2) ^ 2) ^ N := by
  simp only [Skin.weight, row_M, Nat.zero_testBit, Bool.false_eq_true, ite_false]
  rw [prod_range_five, show ((1 - ρ1) ^ 3 * (1 - ρ2) ^ 2) ^ N = ∏ i ∈ range N, ((1 - ρ1) ^ 3 * (1 - ρ2) ^ 2) by simp]
  refine prod_congr rfl fun k _ => ?_
  simp only [biasR, show (5 * k) % 5 = 0 by omega, show (5 * k + 1) % 5 = 1 by omega,
    show (5 * k + 2) % 5 = 2 by omega, show (5 * k + 3) % 5 = 3 by omega, show (5 * k + 4) % 5 = 4 by omega]
  norm_num
  ring

theorem P_empty_geR {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1) (x : StR N) :
    ((1 - ρ1) ^ 3 * (1 - ρ2) ^ 2) ^ N ≤ (row N).P (biasR ρ1 ρ2) x ⟨0, by positivity⟩ := by
  rw [← weight_zeroR ρ1 ρ2, Skin.P]
  have hle := single_le_sum (s := range (2 ^ (row N).M))
    (f := fun ω => if (row N).next x ω = ((⟨0, by positivity⟩ : Fin (2 ^ (row N).A)) : ℕ)
      then (row N).weight (biasR ρ1 ρ2) ω else 0)
    (fun ω _ => by
      split
      · exact (row N).weight_nonneg (biasR_nonneg h1 h2) (biasR_le_one h1' h2') ω
      · exact le_refl _) (mem_range.mpr (by positivity) : 0 ∈ range (2 ^ (row N).M))
  simp only [next_zeroR, ite_true] at hle
  exact hle

theorem hazard_geR {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1)
    {μ : (row N).Living (2 * N) → ℝ} {lam : ℝ}
    (hμ : ((row N).killed (biasR ρ1 ρ2) (2 * N) (biasR_nonneg h1 h2) (biasR_le_one h1' h2')).IsQSD μ lam) :
    ((((1 - ρ1) ^ 3 * (1 - ρ2) ^ 2) ^ N : ℚ) : ℝ) ≤
      ((row N).killed (biasR ρ1 ρ2) (2 * N) (biasR_nonneg h1 h2) (biasR_le_one h1' h2')).hazard μ := by
  set K := (row N).killed (biasR ρ1 ρ2) (2 * N) (biasR_nonneg h1 h2) (biasR_le_one h1' h2')
  have hdeath : ∀ x, ((((1 - ρ1) ^ 3 * (1 - ρ2) ^ 2) ^ N : ℚ) : ℝ) ≤ K.death x := by
    intro x
    rw [killed_death]
    have h0mem : (⟨0, by positivity⟩ : Fin (2 ^ (row N).A)) ∈
        univ.filter (fun y : Fin (2 ^ (row N).A) => (y : ℕ) % 2 ^ (2 * N) = 0) := by simp
    refine le_trans ?_ (single_le_sum (fun y _ => by
      exact_mod_cast (row N).P_nonneg (biasR_nonneg h1 h2) (biasR_le_one h1' h2') x.1 y) h0mem)
    exact_mod_cast P_empty_geR h1 h1' h2 h2' x.1
  have : K.hazard μ ≥ ∑ x, μ x * ((((1 - ρ1) ^ 3 * (1 - ρ2) ^ 2) ^ N : ℚ) : ℝ) :=
    sum_le_sum fun x _ => mul_le_mul_of_nonneg_left (hdeath x) (hμ.nonneg x)
  rwa [← sum_mul, hμ.total, one_mul] at this

theorem lntau_of_deadR {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 < 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 < 1)
    (hq : 0 < ρ1 ^ 3 * ρ2 ^ 2) {δ : ℝ} (hδ0 : 0 < δ) (hδ : δ ≤ 1 / 4)
    (hdead : ∀ n, deadPR (N := N) ρ1 ρ2 n ≤ n * δ) {μ : (row N).Living (2 * N) → ℝ} {lam : ℝ}
    (hμ : ((row N).killed (biasR ρ1 ρ2) (2 * N) (biasR_nonneg h1 h2) (biasR_le_one h1'.le h2'.le)).IsQSD μ lam) :
    -Real.log δ - Real.log (4 * Real.log 2 + 4 * (N : ℝ) * N * Real.log (1 / ((ρ1 ^ 3 * ρ2 ^ 2 : ℚ) : ℝ))) ≤
      Real.log (((row N).killed (biasR ρ1 ρ2) (2 * N) (biasR_nonneg h1 h2) (biasR_le_one h1'.le h2'.le)).lifetime μ) := by
  set K := (row N).killed (biasR ρ1 ρ2) (2 * N) (biasR_nonneg h1 h2) (biasR_le_one h1'.le h2'.le)
  have hq1 : ρ1 ^ 3 * ρ2 ^ 2 < 1 := by
    have a : ρ1 ^ 3 < 1 := pow_lt_one₀ h1 h1' (by norm_num)
    have b : ρ2 ^ 2 ≤ 1 := pow_le_one₀ h2 h2'.le
    calc ρ1 ^ 3 * ρ2 ^ 2 ≤ ρ1 ^ 3 * 1 := mul_le_mul_of_nonneg_left b (by positivity)
      _ < 1 := by linarith
  set q : ℝ := ((ρ1 ^ 3 * ρ2 ^ 2 : ℚ) : ℝ)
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
  set s0 := N
  have hpow := lam_pow_geR h1 h1'.le h2 h2'.le hμ n
  set c : ℝ := ((((ρ1 ^ 3 * ρ2 ^ 2) ^ N : ℚ)) : ℝ) ^ s0
  have hc : c = q ^ (N * s0) := by simp only [c, q]; push_cast; ring
  have hc0 : 0 < c := by rw [hc]; positivity
  have hlam : c / 2 ≤ lam ^ (s0 + n) := by
    refine le_trans ?_ hpow
    have : deadPR (N := N) ρ1 ρ2 n ≤ 1 / 2 := (hdead n).trans hnδ
    nlinarith
  have hlam0 : 0 < lam := by
    rcases (hμ.lam_nonneg).lt_or_eq with h | h
    · exact h
    · exfalso
      have hn1' : 1 ≤ n := by exact_mod_cast hn1
      rw [← h, zero_pow (by omega)] at hlam
      linarith
  have hhaz := hazard_geR h1 h1'.le h2 h2'.le hμ
  have hβ : 0 < ((((1 - ρ1) ^ 3 * (1 - ρ2) ^ 2) ^ N : ℚ) : ℝ) := by
    have : (0 : ℚ) < ((1 - ρ1) ^ 3 * (1 - ρ2) ^ 2) ^ N := by
      have : 0 < 1 - ρ1 := by linarith
      have : 0 < 1 - ρ2 := by linarith
      positivity
    exact_mod_cast this
  have hlam1 : lam < 1 := by have := hμ.lam_eq; linarith
  set C : ℝ := Real.log 2 + s0 * N * Real.log (1 / q)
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
  have h4C : 4 * Real.log 2 + 4 * (N : ℝ) * N * Real.log (1 / q) = 4 * C := by simp only [C, s0]
  have hlast : Real.log (1 / (4 * δ * C)) = -(Real.log δ + Real.log (4 * C)) := by
    rw [one_div, Real.log_inv, show 4 * δ * C = δ * (4 * C) by ring, Real.log_mul hδ0.ne' (by positivity)]
  rw [h4C]
  linarith


/-- **Theorem 2 of the paper, machine-checked.** On the kagome row of L = 2N ≥ 4 cells of gump over its real shared
cells beneath as fresh coins, with 0 ≤ ρ1, ρ2 < 1, q = ρ1²ρ2, ε̃ = (1 − 2q + ρ1³ρ2²)^{1/2} ≤ 1/5 and
β = (1 − ρ1)²(1 − ρ2): the row killed at its death has a dominant quasi-stationary law, and every quasi-stationary law
has L·ln(1/(2ε̃)) − ln(1 + L/4) − ln(4 ln 2 + 2L²·ln(1/q)) ≤ ln τ ≤ L·ln(1/β). -/
theorem lntau_row {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 < 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 < 1)
    (hε : epsT ρ1 ρ2 ≤ 1 / 5) (hq0 : 0 < ρ1 ^ 2 * ρ2) (hN2 : 2 ≤ N) :
    (∃ μ lam, ((row N).killed (biasR ρ1 ρ2) (2 * N) (biasR_nonneg h1 h2)
      (biasR_le_one h1'.le h2'.le)).IsDominantQSD μ lam) ∧
    ∀ {μ : (row N).Living (2 * N) → ℝ} {lam : ℝ},
      ((row N).killed (biasR ρ1 ρ2) (2 * N) (biasR_nonneg h1 h2) (biasR_le_one h1'.le h2'.le)).IsQSD μ lam →
      ((2 * N : ℕ) : ℝ) * Real.log (1 / (2 * epsT ρ1 ρ2)) - Real.log (1 + ((2 * N : ℕ) : ℝ) / 4) -
          Real.log (4 * Real.log 2 + 2 * ((2 * N : ℕ) : ℝ) ^ 2 * Real.log (1 / ((ρ1 ^ 2 * ρ2 : ℚ) : ℝ))) ≤
        Real.log (((row N).killed (biasR ρ1 ρ2) (2 * N) (biasR_nonneg h1 h2)
          (biasR_le_one h1'.le h2'.le)).lifetime μ) ∧
      Real.log (((row N).killed (biasR ρ1 ρ2) (2 * N) (biasR_nonneg h1 h2)
          (biasR_le_one h1'.le h2'.le)).lifetime μ) ≤
        ((2 * N : ℕ) : ℝ) * Real.log (1 / (((1 - ρ1) ^ 2 * (1 - ρ2) : ℚ) : ℝ)) := by
  have hq1 : ρ1 ^ 2 * ρ2 < 1 := by
    calc ρ1 ^ 2 * ρ2 ≤ ρ1 ^ 2 * 1 := by gcongr
      _ < 1 := by nlinarith
  refine ⟨?_, fun {μ lam} hμ => ⟨?_, ?_⟩⟩
  · have : Nonempty ((row N).Living (2 * N)) := ⟨fullLR⟩
    exact (row N).exists_dominant _ _ _ _
  · -- lower bound
    set ε : ℝ := epsT ρ1 ρ2
    have hx : (0 : ℚ) < 1 - 2 * (ρ1 ^ 2 * ρ2) + ρ1 ^ 3 * ρ2 ^ 2 := by
      have : ρ1 ^ 4 * ρ2 ^ 2 ≤ ρ1 ^ 3 * ρ2 ^ 2 := by
        have : ρ1 ^ 4 ≤ ρ1 ^ 3 := pow_le_pow_of_le_one h1 h1'.le (by norm_num)
        exact mul_le_mul_of_nonneg_right this (by positivity)
      have h3 : 0 < (1 - ρ1 ^ 2 * ρ2) ^ 2 := by
        have : 0 < 1 - ρ1 ^ 2 * ρ2 := by linarith
        positivity
      nlinarith
    have hε0 : 0 < ε := Real.sqrt_pos.mpr (by exact_mod_cast hx)
    set δ : ℝ := (2 * ε) ^ (2 * N) * (1 + ((2 * N : ℕ) : ℝ) / 4)
    have hδ0 : 0 < δ := by positivity
    have hδ : δ ≤ 1 / 4 := by
      have h2e : (2 * ε) ^ (2 * N) ≤ (2 / 5) ^ (2 * N) := pow_le_pow_left₀ (by positivity) (by linarith) _
      calc δ ≤ (2 / 5) ^ (2 * N) * (1 + ((2 * N : ℕ) : ℝ) / 4) := mul_le_mul_of_nonneg_right h2e (by positivity)
        _ ≤ 1 / 4 := small_L3 (2 * N) (by omega)
    have hq3 : 0 < ρ1 ^ 3 * ρ2 ^ 2 := by
      have : 0 < ρ1 := by
        rcases h1.lt_or_eq with h | h
        · exact h
        · rw [← h] at hq0; simp at hq0
      have : 0 < ρ2 := by
        rcases h2.lt_or_eq with h | h
        · exact h
        · rw [← h] at hq0; simp at hq0
      positivity
    have hmain := lntau_of_deadR h1 h1' h2 h2' hq3 hδ0 hδ
      (fun n => dead_leR h1 h1'.le h2 h2'.le hq1 hε n) hμ
    set q : ℝ := ((ρ1 ^ 2 * ρ2 : ℚ) : ℝ)
    set q3 : ℝ := ((ρ1 ^ 3 * ρ2 ^ 2 : ℚ) : ℝ)
    have hqpos : 0 < q := by simp only [q]; exact_mod_cast hq0
    have hq3pos : 0 < q3 := by simp only [q3]; exact_mod_cast hq3
    have hqle : q ≤ 1 := by simp only [q]; exact_mod_cast hq1.le
    have hq3q : q ^ 2 ≤ q3 := by
      simp only [q, q3]
      have : (ρ1 ^ 2 * ρ2) ^ 2 ≤ ρ1 ^ 3 * ρ2 ^ 2 := by
        have : ρ1 ^ 4 ≤ ρ1 ^ 3 := pow_le_pow_of_le_one h1 h1'.le (by norm_num)
        nlinarith [sq_nonneg ρ2]
      exact_mod_cast this
    have hlogq : 0 ≤ Real.log (1 / q) := Real.log_nonneg (by rw [le_div_iff₀ hqpos]; linarith)
    have hlog3 : Real.log (1 / q3) ≤ 2 * Real.log (1 / q) := by
      rw [one_div, one_div, Real.log_inv, Real.log_inv]
      have := Real.log_le_log (by positivity) hq3q
      rw [Real.log_pow] at this
      push_cast at this
      linarith
    have hlog3nn : 0 ≤ Real.log (1 / q3) := Real.log_nonneg (by
      rw [le_div_iff₀ hq3pos]
      have : q3 ≤ 1 := by
        simp only [q3]
        have : ρ1 ^ 3 * ρ2 ^ 2 ≤ 1 := by
          calc ρ1 ^ 3 * ρ2 ^ 2 ≤ 1 ^ 3 * 1 ^ 2 := by gcongr
            _ = 1 := by norm_num
        exact_mod_cast this
      linarith)
    have hpos : 0 < 4 * Real.log 2 + 4 * (N : ℝ) * N * Real.log (1 / q3) := by
      have : 0 < Real.log 2 := Real.log_pos (by norm_num)
      positivity
    have hmono : Real.log (4 * Real.log 2 + 4 * (N : ℝ) * N * Real.log (1 / q3)) ≤
        Real.log (4 * Real.log 2 + 2 * ((2 * N : ℕ) : ℝ) ^ 2 * Real.log (1 / q)) := by
      refine Real.log_le_log hpos ?_
      push_cast
      have hN0 : (0 : ℝ) ≤ N := Nat.cast_nonneg N
      nlinarith [mul_le_mul_of_nonneg_left hlog3 (by positivity : (0 : ℝ) ≤ 4 * N * N)]
    have hδlog : Real.log δ = ((2 * N : ℕ) : ℝ) * Real.log (2 * ε) + Real.log (1 + ((2 * N : ℕ) : ℝ) / 4) := by
      simp only [δ]; rw [Real.log_mul (by positivity) (by positivity), Real.log_pow]
    have hlog1 : Real.log (1 / (2 * ε)) = -Real.log (2 * ε) := by rw [one_div, Real.log_inv]
    rw [hlog1]
    linarith
  · -- upper bound
    have hhaz := hazard_geR h1 h1'.le h2 h2'.le hμ
    have hβ1 : (0 : ℚ) < (1 - ρ1) ^ 2 * (1 - ρ2) := by
      have : 0 < 1 - ρ1 := by linarith
      have : 0 < 1 - ρ2 := by linarith
      positivity
    have hβle : ((((1 - ρ1) ^ 2 * (1 - ρ2)) ^ (2 * N) : ℚ) : ℝ) ≤
        ((((1 - ρ1) ^ 3 * (1 - ρ2) ^ 2) ^ N : ℚ) : ℝ) := by
      have : ((1 - ρ1) ^ 2 * (1 - ρ2)) ^ (2 * N) ≤ ((1 - ρ1) ^ 3 * (1 - ρ2) ^ 2) ^ N := by
        rw [pow_mul, show ((1 - ρ1) ^ 2 * (1 - ρ2)) ^ 2 = (1 - ρ1) ^ 4 * (1 - ρ2) ^ 2 by ring]
        have ha : (1 - ρ1) ^ 4 ≤ (1 - ρ1) ^ 3 := pow_le_pow_of_le_one (by linarith) (by linarith) (by norm_num)
        gcongr
      exact_mod_cast this
    set K := (row N).killed (biasR ρ1 ρ2) (2 * N) (biasR_nonneg h1 h2) (biasR_le_one h1'.le h2'.le)
    set β : ℝ := (((1 - ρ1) ^ 2 * (1 - ρ2) : ℚ) : ℝ)
    have hβ : 0 < β := by simp only [β]; exact_mod_cast hβ1
    have hhaz' : β ^ (2 * N) ≤ K.hazard μ := by
      refine le_trans ?_ (hβle.trans hhaz); simp only [β]; push_cast; rfl
    have hpos : 0 < K.hazard μ := lt_of_lt_of_le (pow_pos hβ _) hhaz'
    have hlt : K.lifetime μ ≤ (β ^ (2 * N))⁻¹ := by
      rw [hμ.lifetime_eq hpos, one_div]
      exact inv_anti₀ (pow_pos hβ _) hhaz'
    have hτ : 0 < K.lifetime μ := by rw [hμ.lifetime_eq hpos]; positivity
    calc Real.log (K.lifetime μ) ≤ Real.log ((β ^ (2 * N))⁻¹) := Real.log_le_log hτ hlt
      _ = ((2 * N : ℕ) : ℝ) * Real.log (1 / β) := by
        rw [Real.log_inv, Real.log_pow, one_div, Real.log_inv]; ring

end Row
end RowLife
end Gump
