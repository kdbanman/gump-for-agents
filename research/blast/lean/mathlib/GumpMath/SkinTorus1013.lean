/-
The rate at which the face of `ofTorus 1 0 1 3` dies: the skin of 3 real layers under the wrapped face (1,0),(0,1),
gump's own rule (`Gump.step`) on the real cells, every coin cell a fresh coin of bias 21/50 each generation,
killed when the 3 cells of the face are all dead. Written by `python3 research/blast/lean/skin_cert.py torus 1 0 1 3`
with its certificate `GumpMath/SkinTorus1013Data.lean`; every check is run by the kernel (`decide +kernel`).
  `torus1013_rate`: a dominant quasi-stationary law exists; every dominant law has
  0.5962191688977803352 ≤ λ ≤ 0.5962191688977803353 and 0.9068830454 < ln τ < 0.9068830455 (τ = E_μ T);
  every quasi-stationary law has λ ≤ 0.5962191688977803353; and from every state with a live face cell
  P_x(T > t) ≤ 668239375264537604364269692106529110348071073342904289084 · 0.5962191688977803353 ^ t: the face dies with probability 1.
-/
import GumpMath.SkinTorus1013Data
import GumpMath.SkinFaces
import GumpMath.SkinRate

set_option maxRecDepth 100000

namespace Gump.Skin
namespace Torus1013Data
open Gump.Dice Gump.Chain

theorem hA : (ofTorus 1 0 1 3).A = 9 := by decide +kernel
theorem hM : (ofTorus 1 0 1 3).M = 6 := by decide +kernel

theorem tab : data.tabOK (ofTorus 1 0 1 3) = true := by decide +kernel

theorem up : Dice.Data.allRows (data.rowUp 3 9 6 Lup Mup Vup) (2 ^ 9) = true := by
  decide +kernel

theorem lo : Dice.Data.allRows (data.rowLo 3 9 6 Llo Mlo Vlo) (2 ^ 9) = true := by
  decide +kernel

theorem vu : Dice.Data.allRows (Data.vecGe 3 9 Vup vmin) (2 ^ 9) = true := by decide +kernel
theorem vuL : Dice.Data.allRows (Data.vecLe 3 9 Vup vmaxU) (2 ^ 9) = true := by decide +kernel
theorem vl : Dice.Data.allRows (Data.vecLe 3 9 Vlo wmax) (2 ^ 9) = true := by decide +kernel
theorem vx : Vlo.get 9 65 = wx := by decide +kernel

theorem hρ : data.ρ = bias := by
  funext j; norm_num [Data.ρ, data, bias]

/-- a state with a live face cell: the one that maximises the lower vector -/
def x0 : (ofTorus 1 0 1 3).Living 3 :=
  ⟨⟨65, by rw [hA]; norm_num⟩, by show (65 : ℕ) % 2 ^ 3 ≠ 0; norm_num⟩

instance : Nonempty ((ofTorus 1 0 1 3).Living 3) := ⟨x0⟩

end Torus1013Data
open Torus1013Data Gump.Chain Gump.Dice

/-- **The rate at which the face of `ofTorus 1 0 1 3` dies.** -/
theorem torus1013_rate :
    (∃ μ lam, ((ofTorus 1 0 1 3).faceChain 3).IsDominantQSD μ lam) ∧
    (∀ μ lam, ((ofTorus 1 0 1 3).faceChain 3).IsDominantQSD μ lam →
      (0.5962191688977803352 : ℝ) ≤ lam ∧ lam ≤ 0.5962191688977803353 ∧
      0.9068830454 < Real.log (((ofTorus 1 0 1 3).faceChain 3).lifetime μ) ∧
      Real.log (((ofTorus 1 0 1 3).faceChain 3).lifetime μ) < 0.9068830455) ∧
    (∀ μ lam, ((ofTorus 1 0 1 3).faceChain 3).IsQSD μ lam → lam ≤ 0.5962191688977803353) ∧
    (∀ t x, ((ofTorus 1 0 1 3).faceChain 3).survFrom t x ≤ 668239375264537604364269692106529110348071073342904289084 * (0.5962191688977803353 : ℝ) ^ t) := by
  have key := data.rate (K := ofTorus 1 0 1 3) 3 Vup Vlo Lup Mup Llo Mlo vmin wmax tab
    (by rw [hA, hM]; exact up) (by rw [hA, hM]; exact lo) (by rw [hA]; exact vu) (by rw [hA]; exact vl)
    (by norm_num [Mup]) (by norm_num [Mlo]) (by norm_num [vmin]) x0
    (by rw [hA]; show 0 < Vlo.get 9 65; rw [vx]; norm_num [wx])
  rw [faceChain_eq data 3 tab hρ] at key
  obtain ⟨kq, ks, kd⟩ := key
  have eL : ((Llo : ℕ) : ℝ) / (Mlo : ℕ) = 0.5962191688977803352 := by norm_num [Llo, Mlo]
  have eU : ((Lup : ℕ) : ℝ) / (Mup : ℕ) = 0.5962191688977803353 := by norm_num [Lup, Mup]
  rw [eU] at kq ks kd
  rw [eL] at kd
  refine ⟨KilledChain.exists_qsd _, fun μ lam hd => ?_, kq, fun t x => ?_⟩
  · obtain ⟨l1, l2⟩ := kd μ lam hd
    rw [log_lifetime hd.qsd (by linarith)]
    refine ⟨l1, l2, ?_, ?_⟩
    · refine lt_neg_log (1 - lam) _ 2 (by linarith) (by norm_num) (by norm_num) (by norm_num) 15
        (by norm_num) ?_
      have hs : 0 ≤ expSum (0.9068830454 / 2) 15 + expErr (0.9068830454 / 2) 15 := by
        simp only [expSum, expErr, Finset.sum_range_succ, Finset.sum_range_zero, Nat.factorial]; norm_num
      calc (1 - lam) * (expSum (0.9068830454 / 2) 15 + expErr (0.9068830454 / 2) 15) ^ 2
          ≤ (1 - 0.5962191688977803352) * (expSum (0.9068830454 / 2) 15 + expErr (0.9068830454 / 2) 15) ^ 2 := by
            gcongr
        _ < 1 := by
            simp only [expSum, expErr, Finset.sum_range_succ, Finset.sum_range_zero, Nat.factorial]; norm_num
    · have hs : 0 ≤ expSum (0.9068830455 / 2) 15 - expErr (0.9068830455 / 2) 15 := by
        simp only [expSum, expErr, Finset.sum_range_succ, Finset.sum_range_zero, Nat.factorial]; norm_num
      refine neg_log_lt (1 - lam) _ 2 (by linarith) (by norm_num) (by norm_num) (by norm_num) 15
        (by norm_num) hs ?_
      calc (1 : ℝ) < (1 - 0.5962191688977803353) * (expSum (0.9068830455 / 2) 15 - expErr (0.9068830455 / 2) 15) ^ 2 := by
            simp only [expSum, expErr, Finset.sum_range_succ, Finset.sum_range_zero, Nat.factorial]; norm_num
        _ ≤ (1 - lam) * (expSum (0.9068830455 / 2) 15 - expErr (0.9068830455 / 2) 15) ^ 2 := by
            gcongr
  · refine le_trans (ks t x) ?_
    have hv : ((Vup.get (ofTorus 1 0 1 3).A x.1 : ℕ) : ℝ) ≤ (vmaxU : ℕ) := by
      have := Data.vecLe_sound (K := ofTorus 1 0 1 3) 3 Vup vmaxU (by rw [hA]; exact vuL) x
      exact this
    have hmin : (0 : ℝ) < (vmin : ℕ) := by norm_num [vmin]
    have h1 : ((Vup.get (ofTorus 1 0 1 3).A x.1 : ℕ) : ℝ) / (vmin : ℕ) ≤ 668239375264537604364269692106529110348071073342904289084 := by
      rw [div_le_iff₀ hmin]
      refine le_trans hv ?_
      norm_num [vmaxU, vmin]
    gcongr

end Gump.Skin
