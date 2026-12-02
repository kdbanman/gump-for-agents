/-
The mean lifetime from the full line (Theorem 1 of `research/blast/b2free/PROOF.md`: "from the full line … E T ≥
(2ε)^{−L}/(8(1 + L/4))", Theorem 1′ (i)).

  `surv_full_eq`    P_full(T > t) (the killed chain's survival from the point mass at the full line) = 1 − P_full(dead
                    at t);
  `surv_full_le`    P_full(T > t) ≤ (1 − β^L)^t (every living state dies next with probability ≥ β^L), so E_full T
                    is a convergent sum;
  `ET_full_ge`      **E_full T ≥ (2ε)^{−L}/(8(1 + L/4))** for every L ≥ 3, 0 ≤ ρ1, ρ2 < 1, ρ1²ρ2 ≥ 4/5.
-/
import GumpMath.RowLifeSharp

set_option linter.unusedSectionVars false

namespace Gump
namespace RowLife
open Finset Skin Peierls Gump.Chain

variable {L : ℕ} [NeZero L]

section
variable {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1)
include h1 h1' h2 h2'

/-- The survival from the full line is 1 − P(dead at t). -/
theorem surv_full_eq (t : ℕ) :
    ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1' h2')).survival (Pi.single fullL 1) t =
      1 - deadP (L := L) ρ1 ρ2 t := by
  rw [← alive_sum h1 h1' h2 h2' t, KilledChain.survival, Matrix.single_one_vecMul]
  rfl

/-- P_full(T > t) ≤ (1 − β^L)^t. -/
theorem surv_full_le (t : ℕ) :
    ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1' h2')).survival (Pi.single fullL 1) t ≤
      (1 - ((((1 - ρ1) ^ 2 * (1 - ρ2)) ^ L : ℚ) : ℝ)) ^ t := by
  set K := (line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1' h2')
  set b : ℝ := ((((1 - ρ1) ^ 2 * (1 - ρ2)) ^ L : ℚ) : ℝ)
  have hdeath : ∀ x, b ≤ K.death x := by
    intro x
    rw [killed_death]
    have h0mem : (⟨0, by positivity⟩ : Fin (2 ^ (line L).A)) ∈
        univ.filter (fun y : Fin (2 ^ (line L).A) => (y : ℕ) % 2 ^ L = 0) := by simp
    refine le_trans ?_ (single_le_sum (fun y _ => by
      exact_mod_cast (line L).P_nonneg (bias_nonneg h1 h2) (bias_le_one h1' h2') x.1 y) h0mem)
    simp only [b]; exact_mod_cast P_empty_ge (NeZero.pos L) h1 h1' h2 h2' x.1
  have hQ : ∀ k x y, 0 ≤ (K.Q ^ k) x y := pow_entry_nonneg K.Q K.nonneg
  induction t with
  | zero => simp [KilledChain.survival, Matrix.single_one_vecMul]
  | succ t ih =>
    have e : K.survival (Pi.single fullL 1) (t + 1) =
        ∑ x, (K.Q ^ t) fullL x * (1 - K.death x) := by
      simp only [KilledChain.survival, Matrix.single_one_vecMul, Matrix.row, pow_succ, Matrix.mul_apply,
        KilledChain.death, sub_sub_cancel]
      rw [sum_comm]; simp only [← mul_sum]
    have e2 : K.survival (Pi.single fullL 1) t = ∑ x, (K.Q ^ t) fullL x := by
      simp only [KilledChain.survival, Matrix.single_one_vecMul, Matrix.row]
    rw [e, pow_succ]
    calc ∑ x, (K.Q ^ t) fullL x * (1 - K.death x) ≤ ∑ x, (K.Q ^ t) fullL x * (1 - b) :=
          sum_le_sum fun x _ => mul_le_mul_of_nonneg_left (by linarith [hdeath x]) (hQ t _ x)
      _ = K.survival (Pi.single fullL 1) t * (1 - b) := by rw [e2, sum_mul]
      _ ≤ (1 - b) ^ t * (1 - b) := by
          refine mul_le_mul_of_nonneg_right ih ?_
          have := hdeath fullL
          have := K.death_nonneg fullL
          have : K.death fullL ≤ 1 := by
            simp only [KilledChain.death]; linarith [sum_nonneg fun y (_ : y ∈ univ) => K.nonneg fullL y]
          linarith

end

/-- **E_full T ≥ (2ε)^{−L}/(8(1 + L/4))** (Theorem 1 of the paper, from the full line), L ≥ 3. -/
theorem ET_full_ge {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 < 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 < 1)
    (hq : 4 / 5 ≤ ρ1 ^ 2 * ρ2) (hL3 : 3 ≤ L) :
    1 / (8 * ((2 * ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ)) ^ L * (1 + L / 4))) ≤
      ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).lifetime
        (Pi.single fullL 1) := by
  set K := (line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)
  have hq1 : ρ1 ^ 2 * ρ2 < 1 := by
    calc ρ1 ^ 2 * ρ2 ≤ ρ1 ^ 2 * 1 := by gcongr
      _ < 1 := by nlinarith
  set ε : ℝ := ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ)
  have hε : 0 < ε := by simp only [ε]; exact_mod_cast (by linarith : (0 : ℚ) < 1 - ρ1 ^ 2 * ρ2)
  have hε5 : ε ≤ 1 / 5 := by
    simp only [ε]; rw [show (1 / 5 : ℝ) = ((1 / 5 : ℚ) : ℝ) by norm_num]
    exact_mod_cast (by linarith : 1 - ρ1 ^ 2 * ρ2 ≤ (1 : ℚ) / 5)
  set δ : ℝ := (2 * ε) ^ L * (1 + L / 4)
  have hδ0 : 0 < δ := by positivity
  have hδ : δ ≤ 1 / 4 := by
    have h2e : (2 * ε) ^ L ≤ (2 / 5) ^ L := pow_le_pow_left₀ (by positivity) (by linarith) L
    calc δ ≤ (2 / 5) ^ L * (1 + L / 4) := mul_le_mul_of_nonneg_right h2e (by positivity)
      _ ≤ 1 / 4 := small_L3 L hL3
  -- summability: survival ≤ (1 − β^L)^t
  set b : ℝ := ((((1 - ρ1) ^ 2 * (1 - ρ2)) ^ L : ℚ) : ℝ)
  have hb0 : 0 < b := by
    have : (0 : ℚ) < ((1 - ρ1) ^ 2 * (1 - ρ2)) ^ L := by
      have : 0 < 1 - ρ1 := by linarith
      have : 0 < 1 - ρ2 := by linarith
      positivity
    simp only [b]; exact_mod_cast this
  have hb1 : b ≤ 1 := by
    have hA : 0 ≤ 1 - ρ1 := by linarith
    have hB : 0 ≤ 1 - ρ2 := by linarith
    have a : (1 - ρ1) ^ 2 ≤ 1 := pow_le_one₀ (by positivity) (by nlinarith)
    have c : 1 - ρ2 ≤ 1 := by linarith
    have hbase : (1 - ρ1) ^ 2 * (1 - ρ2) ≤ 1 := by
      calc (1 - ρ1) ^ 2 * (1 - ρ2) ≤ 1 * 1 := mul_le_mul a c hB (by norm_num)
        _ = 1 := by norm_num
    have : ((1 - ρ1) ^ 2 * (1 - ρ2)) ^ L ≤ (1 : ℚ) := pow_le_one₀ (by positivity) hbase
    simp only [b]; exact_mod_cast this
  have hnn : ∀ t, 0 ≤ K.survival (Pi.single fullL 1) t := fun t => by
    simp only [KilledChain.survival, Matrix.single_one_vecMul, Matrix.row]
    exact sum_nonneg fun y _ => pow_entry_nonneg K.Q K.nonneg t _ y
  have hsum : Summable (fun t => K.survival (Pi.single fullL 1) t) :=
    Summable.of_nonneg_of_le hnn (surv_full_le h1 h1'.le h2 h2'.le)
      (summable_geometric_of_lt_one (by linarith) (by linarith))
  -- the partial sum up to n = ⌊1/(2δ)⌋
  set n := ⌊1 / (2 * δ)⌋₊
  have hn_le : (n : ℝ) ≤ 1 / (2 * δ) := Nat.floor_le (by positivity)
  have hn_ge : 1 / (4 * δ) ≤ (n : ℝ) := by
    have := Nat.sub_one_lt_floor (1 / (2 * δ))
    have h4 : 1 ≤ 1 / (4 * δ) := by rw [le_div_iff₀ (by positivity)]; linarith
    have : 1 / (2 * δ) = 2 * (1 / (4 * δ)) := by field_simp; ring
    linarith
  have hnδ : n * δ ≤ 1 / 2 := by
    calc n * δ ≤ 1 / (2 * δ) * δ := by gcongr
      _ = 1 / 2 := by field_simp
  have hpart : ∑ t ∈ range n, (1 - t * δ) ≤ ∑ t ∈ range n, K.survival (Pi.single fullL 1) t := by
    refine sum_le_sum fun t _ => ?_
    rw [surv_full_eq h1 h1'.le h2 h2'.le t]
    have hd : deadP (L := L) ρ1 ρ2 t ≤ t * δ := dead_le2 (L := L) h1 h1'.le h2 h2'.le hq hq1 t
    linarith
  have hsum_lin : ∑ t ∈ range n, (1 - (t : ℝ) * δ) ≥ n * (1 - n * δ / 2) := by
    have : ∑ t ∈ range n, (t : ℝ) = n * (n - 1) / 2 := by
      have := Finset.sum_range_id_mul_two n
      have h' : ((∑ t ∈ range n, t : ℕ) : ℝ) * 2 = n * (n - 1) := by
        rw [show ((∑ t ∈ range n, t : ℕ) : ℝ) * 2 = (((∑ t ∈ range n, t) * 2 : ℕ) : ℝ) by push_cast; ring, this]
        rcases Nat.eq_zero_or_pos n with h0 | h0
        · simp [h0]
        · push_cast [Nat.cast_sub (show 1 ≤ n by omega)]; ring
      push_cast at h'
      linarith
    rw [sum_sub_distrib, ← sum_mul, this]
    simp only [sum_const, card_range, nsmul_eq_mul, mul_one]
    nlinarith [hδ0]
  have hlife : (n : ℝ) * (1 - n * δ / 2) ≤ K.lifetime (Pi.single fullL 1) :=
    le_trans hsum_lin (le_trans hpart (hsum.sum_le_tsum (range n) (fun t _ => hnn t)))
  calc 1 / (8 * δ) ≤ (n : ℝ) * (1 - n * δ / 2) := by
        have h34 : (3 : ℝ) / 4 ≤ 1 - n * δ / 2 := by linarith
        have hn0 : (0 : ℝ) ≤ n := Nat.cast_nonneg n
        calc 1 / (8 * δ) = (1 / 2) * (1 / (4 * δ)) := by field_simp; ring
          _ ≤ (3 / 4) * n := by nlinarith
          _ ≤ n * (1 - n * δ / 2) := by nlinarith
    _ ≤ K.lifetime (Pi.single fullL 1) := hlife

end RowLife
end Gump
