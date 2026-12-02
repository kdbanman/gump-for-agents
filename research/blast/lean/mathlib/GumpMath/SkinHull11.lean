/-
The rate at which the face of `ofHull 1 1` dies: the skin of 1 real layer under the face of the hull of radius 1,
gump's own rule (`Gump.step`) on the real cells, every coin cell a fresh coin of bias 21/50 each generation,
killed when the 3 cells of the face are all dead. Written by `python3 research/blast/lean/skin_cert.py hull 1 1`
with its certificate `GumpMath/SkinHull11Data.lean`; every check is run by the kernel (`decide +kernel`).
  `hull11_rate`: a dominant quasi-stationary law exists; every dominant law has
  0.4507005050804512386 ≤ λ ≤ 0.4507005050804512387 and 0.5991114581 < ln τ < 0.5991114582 (τ = E_μ T);
  every quasi-stationary law has λ ≤ 0.4507005050804512387; and from every state with a live face cell
  P_x(T > t) ≤ 36 · 0.48 ^ t: the face dies with probability 1.
-/
import GumpMath.SkinHull11Data
import GumpMath.SkinFaces
import GumpMath.SkinRate

set_option maxRecDepth 100000

namespace Gump.Skin
namespace Hull11Data
open Gump.Dice Gump.Chain

theorem hA : (ofHull 1 1).A = 3 := by decide +kernel
theorem hM : (ofHull 1 1).M = 3 := by decide +kernel

theorem tab : data.tabOK (ofHull 1 1) = true := by decide +kernel

theorem up : Dice.Data.allRows (data.rowUp 3 3 3 Lup Mup Vup) (2 ^ 3) = true := by
  decide +kernel

theorem lo : Dice.Data.allRows (data.rowLo 3 3 3 Llo Mlo Vlo) (2 ^ 3) = true := by
  decide +kernel

theorem vu : Dice.Data.allRows (Data.vecGe 3 3 Vup vmin) (2 ^ 3) = true := by decide +kernel
theorem sv : Dice.Data.allRows (data.rowUp 3 3 3 Ls Ms Vs) (2 ^ 3) = true := by
  decide +kernel

theorem svG : Dice.Data.allRows (Data.vecGe 3 3 Vs smin) (2 ^ 3) = true := by decide +kernel
theorem svL : Dice.Data.allRows (Data.vecLe 3 3 Vs smax) (2 ^ 3) = true := by decide +kernel
theorem vl : Dice.Data.allRows (Data.vecLe 3 3 Vlo wmax) (2 ^ 3) = true := by decide +kernel
theorem vx : Vlo.get 3 7 = wx := by decide +kernel

theorem hρ : data.ρ = bias := by
  funext j; norm_num [Data.ρ, data, bias]

/-- a state with a live face cell: the one that maximises the lower vector -/
def x0 : (ofHull 1 1).Living 3 :=
  ⟨⟨7, by rw [hA]; norm_num⟩, by show (7 : ℕ) % 2 ^ 3 ≠ 0; norm_num⟩

instance : Nonempty ((ofHull 1 1).Living 3) := ⟨x0⟩

end Hull11Data
open Hull11Data Gump.Chain Gump.Dice

/-- **The rate at which the face of `ofHull 1 1` dies.** -/
theorem hull11_rate :
    (∃ μ lam, ((ofHull 1 1).faceChain 3).IsDominantQSD μ lam) ∧
    (∀ μ lam, ((ofHull 1 1).faceChain 3).IsDominantQSD μ lam →
      (0.4507005050804512386 : ℝ) ≤ lam ∧ lam ≤ 0.4507005050804512387 ∧
      0.5991114581 < Real.log (((ofHull 1 1).faceChain 3).lifetime μ) ∧
      Real.log (((ofHull 1 1).faceChain 3).lifetime μ) < 0.5991114582) ∧
    (∀ μ lam, ((ofHull 1 1).faceChain 3).IsQSD μ lam → lam ≤ 0.4507005050804512387) ∧
    (∀ t x, ((ofHull 1 1).faceChain 3).survFrom t x ≤ 36 * (0.48 : ℝ) ^ t) := by
  have key := data.rate (K := ofHull 1 1) 3 Vup Vlo Lup Mup Llo Mlo vmin wmax tab
    (by rw [hA, hM]; exact up) (by rw [hA, hM]; exact lo) (by rw [hA]; exact vu) (by rw [hA]; exact vl)
    (by norm_num [Mup]) (by norm_num [Mlo]) (by norm_num [vmin]) x0
    (by show 0 < Vlo.get (ofHull 1 1).A 7; rw [hA, vx]; norm_num [wx])
  have ks := data.surv (K := ofHull 1 1) 3 Vs Ls Ms smin smax tab (by rw [hA, hM]; exact sv)
    (by rw [hA]; exact svG) (by rw [hA]; exact svL) (by norm_num [Ms]) (by norm_num [smin])
  rw [faceChain_eq data 3 tab hρ] at key ks
  obtain ⟨kq, -, kd⟩ := key
  have eL : ((Llo : ℕ) : ℝ) / (Mlo : ℕ) = 0.4507005050804512386 := by norm_num [Llo, Mlo]
  have eU : ((Lup : ℕ) : ℝ) / (Mup : ℕ) = 0.4507005050804512387 := by norm_num [Lup, Mup]
  rw [eU] at kq kd
  rw [eL] at kd
  refine ⟨KilledChain.exists_qsd _, fun μ lam hd => ?_, kq, fun t x => ?_⟩
  · obtain ⟨l1, l2⟩ := kd μ lam hd
    rw [log_lifetime hd.qsd (by linarith)]
    refine ⟨l1, l2, ?_, ?_⟩
    · refine lt_neg_log (1 - lam) _ 2 (by linarith) (by norm_num) (by norm_num) (by norm_num) 15
        (by norm_num) ?_
      have hs : 0 ≤ expSum (0.5991114581 / 2) 15 + expErr (0.5991114581 / 2) 15 := by
        simp only [expSum, expErr, Finset.sum_range_succ, Finset.sum_range_zero, Nat.factorial]; norm_num
      calc (1 - lam) * (expSum (0.5991114581 / 2) 15 + expErr (0.5991114581 / 2) 15) ^ 2
          ≤ (1 - 0.4507005050804512386) * (expSum (0.5991114581 / 2) 15 + expErr (0.5991114581 / 2) 15) ^ 2 := by
            gcongr
        _ < 1 := by
            simp only [expSum, expErr, Finset.sum_range_succ, Finset.sum_range_zero, Nat.factorial]; norm_num
    · have hs : 0 ≤ expSum (0.5991114582 / 2) 15 - expErr (0.5991114582 / 2) 15 := by
        simp only [expSum, expErr, Finset.sum_range_succ, Finset.sum_range_zero, Nat.factorial]; norm_num
      refine neg_log_lt (1 - lam) _ 2 (by linarith) (by norm_num) (by norm_num) (by norm_num) 15
        (by norm_num) hs ?_
      calc (1 : ℝ) < (1 - 0.4507005050804512387) * (expSum (0.5991114582 / 2) 15 - expErr (0.5991114582 / 2) 15) ^ 2 := by
            simp only [expSum, expErr, Finset.sum_range_succ, Finset.sum_range_zero, Nat.factorial]; norm_num
        _ ≤ (1 - lam) * (expSum (0.5991114582 / 2) 15 - expErr (0.5991114582 / 2) 15) ^ 2 := by
            gcongr
  · refine le_trans (ks t x) ?_
    have h1 : ((smax : ℕ) : ℝ) / (smin : ℕ) ≤ 36 := by norm_num [smax, smin]
    have h2 : ((Ls : ℕ) : ℝ) / (Ms : ℕ) = 0.48 := by norm_num [Ls, Ms]
    rw [h2]
    gcongr

end Gump.Skin
