/-
**Theorem 2 of `research/blast/b2free/PROOF.md`, the survival bound, machine-checked**: the kagome row of L = 2N
cells over gump's real **shared** cells beneath (`RowLifeKagome.lean`), coins fresh every generation.

  `row_hyps`       (D) and (H) with ε̃ = (1 − 2ρ1²ρ2 + ρ1³ρ2²)^{1/2} for the row's kernel read on ℤ/2N;
  `row_peierls2`   **if ε̃ ≤ 1/5 then from the full row, for every L = 2N ≥ 2 and every generation t,
                   P(alive at t, all dead at t + 1) ≤ (2ε̃)^L·(1 + L/4)**.
-/
import GumpMath.RowLifeKagomeH
import GumpMath.RowLifeSharp

set_option linter.unusedSectionVars false

namespace Gump
namespace RowLife
namespace Row
open Finset Skin Peierls

variable {N : ℕ} [NeZero N]

instance instNeZeroTwo : NeZero (2 * N) := ⟨by have := NeZero.ne N; omega⟩

/-- The states of the row, their reading on ℤ/2N, the kernel over ℝ, the full row. -/
abbrev StR (N : ℕ) := Fin (2 ^ (row N).A)

def liveR (x : StR N) (i : ZMod (2 * N)) : Bool := (x : ℕ).testBit i.val

noncomputable def PR (ρ1 ρ2 : ℚ) : Matrix (StR N) (StR N) ℝ :=
  fun x y => (((row N).P (biasR ρ1 ρ2) x y : ℚ) : ℝ)

def fullR (N : ℕ) : StR N := ⟨2 ^ (row N).A - 1, Nat.sub_lt (by positivity) one_pos⟩

theorem fullR_live (i : ZMod (2 * N)) : liveR (fullR N) i = true := by
  simp only [liveR, fullR, Nat.testBit_two_pow_sub_one, row_A, decide_eq_true_eq]
  exact ZMod.val_lt i

theorem nbLiveR_of (x : StR N) (i : ZMod (2 * N)) (h : ¬ inE liveR x i) : nbLiveR N x i.val := by
  simp only [inE, dry, liveR, not_and_or, Bool.not_eq_false] at h
  rw [val_sub_one] at h; rw [val_add_one] at h
  unfold nbLiveR; tauto

/-- **(D) and (H) for the row over shared coins**, with ε̃. -/
theorem row_hyps {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1) :
    (∀ x y, 0 ≤ PR (N := N) ρ1 ρ2 x y) ∧
    (∀ y x, PR (N := N) ρ1 ρ2 y x ≠ 0 → ∀ i, inE liveR y i → dry liveR x i) ∧
    (∀ y (S : Finset (ZMod (2 * N))), (∀ i ∈ S, ¬ inE liveR y i) →
      ∑ x, PR ρ1 ρ2 y x * ind (∀ i ∈ S, dry liveR x i) ≤ epsT ρ1 ρ2 ^ S.card) := by
  have hN : 0 < N := NeZero.pos N
  have hb0 : ∀ j, 0 ≤ biasR ρ1 ρ2 j := fun j => by unfold biasR; split <;> assumption
  have hb1 : ∀ j, biasR ρ1 ρ2 j ≤ 1 := fun j => by unfold biasR; split <;> assumption
  refine ⟨fun x y => by simp only [PR]; exact_mod_cast (row N).P_nonneg hb0 hb1 x y, ?_, ?_⟩
  · intro y x hP i hi
    have hP' : (row N).P (biasR ρ1 ρ2) y x ≠ 0 := fun h => hP (by simp [PR, h])
    obtain ⟨ω, hω⟩ := (row N).exists_of_P_ne_zero hP'
    have hnb : ¬ nbLiveR N y i.val := by
      obtain ⟨ha, hb, hc⟩ := hi
      simp only [dry, liveR] at ha hb hc
      rw [val_sub_one] at ha; rw [val_add_one] at hc
      unfold nbLiveR; simp [ha, hb, hc]
    have := rowR_dry hN y ω (ZMod.val_lt i) hnb
    simp only [dry, liveR, ← hω]; exact this
  · intro y S hS
    classical
    set S' := S.image ZMod.val
    have hS' : S' ⊆ range (2 * N) := fun k hk => by
      obtain ⟨i, _, rfl⟩ := mem_image.mp hk; exact mem_range.mpr (ZMod.val_lt i)
    have hcard : S'.card = S.card := card_image_of_injective _ (ZMod.val_injective (2 * N))
    have hlive : ∀ k ∈ S', nbLiveR N y k := fun k hk => by
      obtain ⟨i, hi, rfl⟩ := mem_image.mp hk; exact nbLiveR_of y i (hS i hi)
    have key := rowR_dead_le hN h1 h1' h2 h2' y S' hS' hlive
    have hPm := P_mul (row N) (biasR ρ1 ρ2) y (fun z => if ∀ i ∈ S', z.testBit i = false then 1 else 0)
    rw [← hPm] at key
    have hg : ∀ x : StR N, ind (∀ i ∈ S, dry liveR x i) =
        (((if ∀ i ∈ S', (x : ℕ).testBit i = false then 1 else 0 : ℚ)) : ℝ) := by
      intro x
      rw [ind_cast]
      congr 2
      simp only [S', mem_image, forall_exists_index, and_imp, forall_apply_eq_imp_iff₂, dry, liveR]
    simp only [hg, PR]
    have key' : ((∑ x : StR N, (row N).P (biasR ρ1 ρ2) y x *
        (if ∀ i ∈ S', (x : ℕ).testBit i = false then 1 else 0 : ℚ) : ℚ) : ℝ) ≤
        ((∏ k ∈ range N, Ek ρ1 ρ2 S' k : ℚ) : ℝ) := by exact_mod_cast key
    push_cast at key'
    refine key'.trans ?_
    have := prod_Ek_le h1 h1' h2 h2' N S' hS'
    rw [hcard] at this
    push_cast at this
    exact this

/-- **Theorem 2 of the paper, the survival bound, machine-checked.** On the kagome row of L = 2N cells of gump
over its real shared cells beneath as fresh coins, with ε̃ = (1 − 2ρ1²ρ2 + ρ1³ρ2²)^{1/2} ≤ 1/5 and ρ1²ρ2 < 1:
from the full row, for every generation t, P(alive at t, all dead at t + 1) ≤ (2ε̃)^L·(1 + L/4). -/
theorem row_peierls2 {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1)
    (hq1 : ρ1 ^ 2 * ρ2 < 1) (hε : epsT ρ1 ρ2 ≤ 1 / 5) (t : ℕ) :
    ∑ y, (PR (N := N) ρ1 ρ2 ^ t) (fullR N) y *
        (ind (∃ i, liveR y i = true) * ∑ x, PR ρ1 ρ2 y x * ind (∀ i, dry liveR x i)) ≤
      (2 * epsT ρ1 ρ2) ^ (2 * N) * (1 + ((2 * N : ℕ) : ℝ) / 4) := by
  obtain ⟨hP0, hD, hH⟩ := row_hyps (N := N) h1 h1' h2 h2'
  set ε : ℝ := epsT ρ1 ρ2
  have hε0 : 0 < ε := by
    have hx : (0 : ℚ) < 1 - 2 * (ρ1 ^ 2 * ρ2) + ρ1 ^ 3 * ρ2 ^ 2 := by
      have : ρ1 ^ 4 * ρ2 ^ 2 ≤ ρ1 ^ 3 * ρ2 ^ 2 := by
        have : ρ1 ^ 4 ≤ ρ1 ^ 3 := pow_le_pow_of_le_one h1 h1' (by norm_num)
        exact mul_le_mul_of_nonneg_right this (by positivity)
      have : 0 < (1 - ρ1 ^ 2 * ρ2) ^ 2 := by have : 0 < 1 - ρ1 ^ 2 * ρ2 := by linarith
                                              positivity
      nlinarith
    exact Real.sqrt_pos.mpr (by exact_mod_cast hx)
  obtain ⟨hden, hcert⟩ := cert_fifth hε0 hε
  have hz : 0 < 1 / (2 * ε) := by positivity
  have hu : ε * (1 / (2 * ε)) = 1 / 2 := by field_simp
  have hdeath := death2_le liveR (PR ρ1 ρ2) hε0.le (by linarith) hP0 hD hH (fullR N) fullR_live t
  have hgf := death2_gf (L := 2 * N) hε0.le hz (by norm_num) (by rw [hu]; norm_num) hden hcert t
  rw [hu] at hgf
  have hM : max ((1 / 2 : ℝ) ^ 3) ((1 / 2) ^ 6 * (1 + 5)) = 1 / 8 := by norm_num
  have hQ : (5 : ℝ) / (1 / (2 * ε)) ^ 2 = 20 * ε ^ 2 := by field_simp; ring
  rw [hM, hQ] at hgf
  set S := ∑ i ∈ range (2 * N - 3), Wseq ε t (i + 1 + 2) * rootW ε (Wseq ε t) (2 * N) i
  have hzL : (1 / (2 * ε)) ^ (2 * N) * (2 * ε) ^ (2 * N) = 1 := by rw [← mul_pow]; field_simp; simp
  have hS : S ≤ 20 * ε ^ 2 * (1 / 8) * (2 * ε) ^ (2 * N) := by
    have := mul_le_mul_of_nonneg_right hgf (by positivity : (0 : ℝ) ≤ (2 * ε) ^ (2 * N))
    rwa [mul_assoc, hzL, mul_one] at this
  refine hdeath.trans ?_
  have hεL : ε ^ (2 * N) ≤ (2 * ε) ^ (2 * N) := pow_le_pow_left₀ hε0.le (by linarith) _
  have hε2 : 20 * ε ^ 2 * (1 / 8) ≤ 1 / 4 := by nlinarith
  have hL0 : (0 : ℝ) ≤ ((2 * N : ℕ) : ℝ) := Nat.cast_nonneg _
  calc ε ^ (2 * N) + ((2 * N : ℕ) : ℝ) * S
      ≤ (2 * ε) ^ (2 * N) + ((2 * N : ℕ) : ℝ) * (20 * ε ^ 2 * (1 / 8) * (2 * ε) ^ (2 * N)) :=
        add_le_add hεL (mul_le_mul_of_nonneg_left hS hL0)
    _ ≤ (2 * ε) ^ (2 * N) + ((2 * N : ℕ) : ℝ) * (1 / 4 * (2 * ε) ^ (2 * N)) := by gcongr
    _ = (2 * ε) ^ (2 * N) * (1 + ((2 * N : ℕ) : ℝ) / 4) := by ring

end Row
end RowLife
end Gump
