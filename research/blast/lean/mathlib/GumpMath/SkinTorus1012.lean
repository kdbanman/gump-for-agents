/-
The rate at which the face of `ofTorus 1 0 1 2` dies: the skin of 2 real layers under the wrapped face (1,0),(0,1),
gump's own rule (`Gump.step`) on the real cells, every coin cell a fresh coin of bias 21/50 each generation,
killed when the 3 cells of the face are all dead. Written by `python3 research/blast/lean/skin_cert.py torus 1 0 1 2`
with its certificate `GumpMath/SkinTorus1012Data.lean`; every check is run by the kernel (`decide +kernel`).
  `torus1012_rate`: a dominant quasi-stationary law exists; every dominant law has
  0.5452064232196401457 ≤ λ ≤ 0.5452064232196401458 and 0.7879116403 < ln τ < 0.7879116404 (τ = E_μ T);
  every quasi-stationary law has λ ≤ 0.5452064232196401458; and from every state with a live face cell
  P_x(T > t) ≤ 59 · 0.57 ^ t: the face dies with probability 1.
-/
import GumpMath.SkinTorus1012Data
import GumpMath.SkinFaces
import GumpMath.SkinRate

set_option maxRecDepth 100000

namespace Gump.Skin
namespace Torus1012Data
open Gump.Dice Gump.Chain

theorem hA : (ofTorus 1 0 1 2).A = 6 := by decide +kernel
theorem hM : (ofTorus 1 0 1 2).M = 6 := by decide +kernel

theorem tab : data.tabOK (ofTorus 1 0 1 2) = true := by decide +kernel

theorem up_0 : Data.rowsFrom (data.rowUp 3 6 6 Lup Mup (Data.pk 256 Vup)) 0 64 = true := by
  decide +kernel

theorem up : ∀ x < 2 ^ 6, (data.rowUp 3 6 6 Lup Mup (Data.pk 256 Vup)) x = true :=
  Data.rows_step (by norm_num) (Data.rows_zero _) up_0

theorem lo_0 : Data.rowsFrom (data.rowLo 3 6 6 Llo Mlo (Data.pk 256 Vlo)) 0 64 = true := by
  decide +kernel

theorem lo : ∀ x < 2 ^ 6, (data.rowLo 3 6 6 Llo Mlo (Data.pk 256 Vlo)) x = true :=
  Data.rows_step (by norm_num) (Data.rows_zero _) lo_0

theorem sv_0 : Data.rowsFrom (data.rowUp 3 6 6 Ls Ms (Data.pk 256 Vs)) 0 64 = true := by
  decide +kernel

theorem sv : ∀ x < 2 ^ 6, (data.rowUp 3 6 6 Ls Ms (Data.pk 256 Vs)) x = true :=
  Data.rows_step (by norm_num) (Data.rows_zero _) sv_0

theorem vu_0 : Data.rowsFrom (Data.vecGe 3 (Data.pk 256 Vup) vmin) 0 64 = true := by
  decide +kernel

theorem vu : ∀ x < 2 ^ 6, (Data.vecGe 3 (Data.pk 256 Vup) vmin) x = true :=
  Data.rows_step (by norm_num) (Data.rows_zero _) vu_0

theorem vl_0 : Data.rowsFrom (Data.vecLe 3 (Data.pk 256 Vlo) wmax) 0 64 = true := by
  decide +kernel

theorem vl : ∀ x < 2 ^ 6, (Data.vecLe 3 (Data.pk 256 Vlo) wmax) x = true :=
  Data.rows_step (by norm_num) (Data.rows_zero _) vl_0

theorem svG_0 : Data.rowsFrom (Data.vecGe 3 (Data.pk 256 Vs) smin) 0 64 = true := by
  decide +kernel

theorem svG : ∀ x < 2 ^ 6, (Data.vecGe 3 (Data.pk 256 Vs) smin) x = true :=
  Data.rows_step (by norm_num) (Data.rows_zero _) svG_0

theorem svL_0 : Data.rowsFrom (Data.vecLe 3 (Data.pk 256 Vs) smax) 0 64 = true := by
  decide +kernel

theorem svL : ∀ x < 2 ^ 6, (Data.vecLe 3 (Data.pk 256 Vs) smax) x = true :=
  Data.rows_step (by norm_num) (Data.rows_zero _) svL_0

theorem vx : Data.pk 256 Vlo 17 = wx := by decide +kernel

theorem hρ : data.ρ = bias := by
  funext j; norm_num [Data.ρ, data, bias]

/-- a state with a live face cell: the one that maximises the lower vector -/
def x0 : (ofTorus 1 0 1 2).Living 3 :=
  ⟨⟨17, by rw [hA]; norm_num⟩, by show (17 : ℕ) % 2 ^ 3 ≠ 0; norm_num⟩

instance : Nonempty ((ofTorus 1 0 1 2).Living 3) := ⟨x0⟩

end Torus1012Data
open Torus1012Data Gump.Chain Gump.Dice

/-- **The rate at which the face of `ofTorus 1 0 1 2` dies.** -/
theorem torus1012_rate :
    (∃ μ lam, ((ofTorus 1 0 1 2).faceChain 3).IsDominantQSD μ lam) ∧
    (∀ μ lam, ((ofTorus 1 0 1 2).faceChain 3).IsDominantQSD μ lam →
      (0.5452064232196401457 : ℝ) ≤ lam ∧ lam ≤ 0.5452064232196401458 ∧
      0.7879116403 < Real.log (((ofTorus 1 0 1 2).faceChain 3).lifetime μ) ∧
      Real.log (((ofTorus 1 0 1 2).faceChain 3).lifetime μ) < 0.7879116404) ∧
    (∀ μ lam, ((ofTorus 1 0 1 2).faceChain 3).IsQSD μ lam → lam ≤ 0.5452064232196401458) ∧
    (∀ t x, ((ofTorus 1 0 1 2).faceChain 3).survFrom t x ≤ 59 * (0.57 : ℝ) ^ t) := by
  have key := data.rate (K := ofTorus 1 0 1 2) 3 (Data.pk 256 Vup) (Data.pk 256 Vlo) Lup Mup Llo Mlo vmin wmax tab
    (by rw [hA, hM]; exact up) (by rw [hA, hM]; exact lo) (by rw [hA]; exact vu) (by rw [hA]; exact vl)
    (by norm_num [Mup]) (by norm_num [Mlo]) (by norm_num [vmin]) x0
    (by show 0 < Data.pk 256 Vlo 17; rw [vx]; norm_num [wx])
  have ks := data.surv (K := ofTorus 1 0 1 2) 3 (Data.pk 256 Vs) Ls Ms smin smax tab (by rw [hA, hM]; exact sv)
    (by rw [hA]; exact svG) (by rw [hA]; exact svL) (by norm_num [Ms]) (by norm_num [smin])
  rw [faceChain_eq data 3 tab hρ] at key ks
  obtain ⟨kq, -, kd⟩ := key
  have eL : ((Llo : ℕ) : ℝ) / (Mlo : ℕ) = 0.5452064232196401457 := by norm_num [Llo, Mlo]
  have eU : ((Lup : ℕ) : ℝ) / (Mup : ℕ) = 0.5452064232196401458 := by norm_num [Lup, Mup]
  rw [eU] at kq kd
  rw [eL] at kd
  refine ⟨KilledChain.exists_qsd _, fun μ lam hd => ?_, kq, fun t x => ?_⟩
  · obtain ⟨l1, l2⟩ := kd μ lam hd
    rw [log_lifetime hd.qsd (by linarith)]
    refine ⟨l1, l2, ?_, ?_⟩
    · refine lt_neg_log (1 - lam) _ 2 (by linarith) (by norm_num) (by norm_num) (by norm_num) 15
        (by norm_num) ?_
      have hs : 0 ≤ expSum (0.7879116403 / 2) 15 + expErr (0.7879116403 / 2) 15 := by
        simp only [expSum, expErr, Finset.sum_range_succ, Finset.sum_range_zero, Nat.factorial]; norm_num
      calc (1 - lam) * (expSum (0.7879116403 / 2) 15 + expErr (0.7879116403 / 2) 15) ^ 2
          ≤ (1 - 0.5452064232196401457) * (expSum (0.7879116403 / 2) 15 + expErr (0.7879116403 / 2) 15) ^ 2 := by
            gcongr
        _ < 1 := by
            simp only [expSum, expErr, Finset.sum_range_succ, Finset.sum_range_zero, Nat.factorial]; norm_num
    · have hs : 0 ≤ expSum (0.7879116404 / 2) 15 - expErr (0.7879116404 / 2) 15 := by
        simp only [expSum, expErr, Finset.sum_range_succ, Finset.sum_range_zero, Nat.factorial]; norm_num
      refine neg_log_lt (1 - lam) _ 2 (by linarith) (by norm_num) (by norm_num) (by norm_num) 15
        (by norm_num) hs ?_
      calc (1 : ℝ) < (1 - 0.5452064232196401458) * (expSum (0.7879116404 / 2) 15 - expErr (0.7879116404 / 2) 15) ^ 2 := by
            simp only [expSum, expErr, Finset.sum_range_succ, Finset.sum_range_zero, Nat.factorial]; norm_num
        _ ≤ (1 - lam) * (expSum (0.7879116404 / 2) 15 - expErr (0.7879116404 / 2) 15) ^ 2 := by
            gcongr
  · refine le_trans (ks t x) ?_
    have h1 : ((smax : ℕ) : ℝ) / (smin : ℕ) ≤ 59 := by norm_num [smax, smin]
    have h2 : ((Ls : ℕ) : ℝ) / (Ms : ℕ) = 0.57 := by norm_num [Ls, Ms]
    rw [h2]
    gcongr

end Gump.Skin
