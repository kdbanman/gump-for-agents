import GumpMath.SkinChain
import GumpMath.SkinFaces
import GumpMath.SkinRate
/-
Certificate data for `ofTorus 1 0 1 1` (the skin of 1 real layer under the wrapped face (1,0),(0,1); coins of bias 21/50; killed when the
3 cells of the face are dead), written by `python3 research/blast/lean/skin_cert.py torus 1 0 1 1` (do not edit by hand).
Checked in the kernel by `GumpMath/SkinTorus1011.lean`; nothing here is trusted.
-/

set_option maxRecDepth 100000

namespace Gump.Skin.Torus1011Data
open Gump.Dice

/-- is real cell i a cell of the lattice -/
def C : List Bool := [true, true, true]

/-- the real cells and the coin cells that are neighbours of each real cell (with multiplicity) -/
def N : List (List ℕ × List ℕ) := [([0, 0, 1, 1, 2, 2], [3, 1, 2]), ([1, 1, 0, 0, 2, 2], [4, 0, 2]), ([2, 2, 0, 0, 1, 1], [5, 0, 1])]

/-- the tables, with coins of bias 21/50 -/
def data : Gump.Skin.Data := ⟨21, 50, C, N⟩

/-- the upper vector (positive on every state with a live face cell), 256 bits per state -/
def Vup : ℕ := 0x1ac51fe2b7e0000002e555d0c1c261452cca368707cd104a5b9440707680a4974b492c1bec60000002e555d0c1c261452cca368707cd104a5b9440707680a4974b492c1bec60000003b794bec41144571443d9b02115b0a327e3c5f76112fe16bf858e03ed30000002e555d0c1c261452cca368707cd104a5b9440707680a4974b492c1bec60000003b794bec41144571443d9b02115b0a327e3c5f76112fe16bf858e03ed30000003b794bec41144571443e66d7da9da81d394306760a4b576e981eb447eb0000000000000000000000000000000000000000000000000000000000000000

/-- the lower vector -/
def Vlo : ℕ := 0x2e555d0c1c261452cca368707cd104a5b9440707680a4974b492c1bec60000002e555d0c1c261452cca368707cd104a5b9440707680a4974b492c1bec60000003b794bec41144571443d9b02115b0a327e3c5f76112fe16bf858e03ed30000002ecbfa234563e67258ecb8d8032f44b19ef55904eba3fd63f3d1aa15290000003b794bec41144571443d9b02115b0a327e3c5f76112fe16bf858e03ed30000003b794bec41144571443e66d7da9da81d394306760a4b576e981eb447eb0000000000000000000000000000000000000000000000000000000000000000

def Lup : ℕ := 5976835774988624413
def Mup : ℕ := 10000000000000000000
def Llo : ℕ := 5976835774988624412
def Mlo : ℕ := 10000000000000000000
def vmin : ℕ := 1839621614462

/-- the vector of the survival bound -/
def Vs : ℕ := 0x19ce739ce7400000000000000000000000000000000000000000000000000003933fb23e7c400000000000000000000000000000000000000000000000000003933fb23e7c40000000000000000000000000000000000000000000000000000483b1648878f00000000000000000000000000000000000000000000000000003933fb23e7c40000000000000000000000000000000000000000000000000000483b1648878f0000000000000000000000000000000000000000000000000000483b1648878f0000000000000000000000000000000000000000000000000000000000000000

def Ls : ℕ := 62
def Ms : ℕ := 100
def smin : ℕ := 1773405851252
def smax : ℕ := 79418614122383
def wmax : ℕ := 1603410873510120047849086450243006666239524458487637707290281241757675
def wx : ℕ := 1603410873510120047849086450243006666239524458487637707290281241757675

end Gump.Skin.Torus1011Data
/-
The rate at which the face of `ofTorus 1 0 1 1` dies: the skin of 1 real layer under the wrapped face (1,0),(0,1),
gump's own rule (`Gump.step`) on the real cells, every coin cell a fresh coin of bias 21/50 each generation,
killed when the 3 cells of the face are all dead. Written by `python3 research/blast/lean/skin_cert.py torus 1 0 1 1`
with its certificate `GumpMath/SkinTorus1011Data.lean`; every check is run by the kernel (`decide +kernel`).
  `torus1011_rate`: a dominant quasi-stationary law exists; every dominant law has
  0.5976835774988624412 ≤ λ ≤ 0.5976835774988624413 and 0.9105163793 < ln τ < 0.9105163794 (τ = E_μ T);
  every quasi-stationary law has λ ≤ 0.5976835774988624413; and from every state with a live face cell
  P_x(T > t) ≤ 45 · 0.62 ^ t: the face dies with probability 1.
-/

set_option maxRecDepth 100000

namespace Gump.Skin
namespace Torus1011Data
open Gump.Dice Gump.Chain

theorem hA : (ofTorus 1 0 1 1).A = 3 := by decide +kernel
theorem hM : (ofTorus 1 0 1 1).M = 6 := by decide +kernel

theorem tab : data.tabOK (ofTorus 1 0 1 1) = true := by decide +kernel

theorem up_0 : Data.rowsFrom (data.rowUp 3 3 6 Lup Mup (Data.pk 256 Vup)) 0 8 = true := by
  decide +kernel

theorem up : ∀ x < 2 ^ 3, (data.rowUp 3 3 6 Lup Mup (Data.pk 256 Vup)) x = true :=
  Data.rows_step (by norm_num) (Data.rows_zero _) up_0

theorem lo_0 : Data.rowsFrom (data.rowLo 3 3 6 Llo Mlo (Data.pk 256 Vlo)) 0 8 = true := by
  decide +kernel

theorem lo : ∀ x < 2 ^ 3, (data.rowLo 3 3 6 Llo Mlo (Data.pk 256 Vlo)) x = true :=
  Data.rows_step (by norm_num) (Data.rows_zero _) lo_0

theorem sv_0 : Data.rowsFrom (data.rowUp 3 3 6 Ls Ms (Data.pk 256 Vs)) 0 8 = true := by
  decide +kernel

theorem sv : ∀ x < 2 ^ 3, (data.rowUp 3 3 6 Ls Ms (Data.pk 256 Vs)) x = true :=
  Data.rows_step (by norm_num) (Data.rows_zero _) sv_0

theorem vu_0 : Data.rowsFrom (Data.vecGe 3 (Data.pk 256 Vup) vmin) 0 8 = true := by
  decide +kernel

theorem vu : ∀ x < 2 ^ 3, (Data.vecGe 3 (Data.pk 256 Vup) vmin) x = true :=
  Data.rows_step (by norm_num) (Data.rows_zero _) vu_0

theorem vl_0 : Data.rowsFrom (Data.vecLe 3 (Data.pk 256 Vlo) wmax) 0 8 = true := by
  decide +kernel

theorem vl : ∀ x < 2 ^ 3, (Data.vecLe 3 (Data.pk 256 Vlo) wmax) x = true :=
  Data.rows_step (by norm_num) (Data.rows_zero _) vl_0

theorem svG_0 : Data.rowsFrom (Data.vecGe 3 (Data.pk 256 Vs) smin) 0 8 = true := by
  decide +kernel

theorem svG : ∀ x < 2 ^ 3, (Data.vecGe 3 (Data.pk 256 Vs) smin) x = true :=
  Data.rows_step (by norm_num) (Data.rows_zero _) svG_0

theorem svL_0 : Data.rowsFrom (Data.vecLe 3 (Data.pk 256 Vs) smax) 0 8 = true := by
  decide +kernel

theorem svL : ∀ x < 2 ^ 3, (Data.vecLe 3 (Data.pk 256 Vs) smax) x = true :=
  Data.rows_step (by norm_num) (Data.rows_zero _) svL_0

theorem vx : Data.pk 256 Vlo 1 = wx := by decide +kernel

theorem hρ : data.ρ = bias := by
  funext j; norm_num [Data.ρ, data, bias]

/-- a state with a live face cell: the one that maximises the lower vector -/
def x0 : (ofTorus 1 0 1 1).Living 3 :=
  ⟨⟨1, by rw [hA]; norm_num⟩, by show (1 : ℕ) % 2 ^ 3 ≠ 0; norm_num⟩

instance : Nonempty ((ofTorus 1 0 1 1).Living 3) := ⟨x0⟩

end Torus1011Data
open Torus1011Data Gump.Chain Gump.Dice

/-- **The rate at which the face of `ofTorus 1 0 1 1` dies.** -/
theorem torus1011_rate :
    (∃ μ lam, ((ofTorus 1 0 1 1).faceChain 3).IsDominantQSD μ lam) ∧
    (∀ μ lam, ((ofTorus 1 0 1 1).faceChain 3).IsDominantQSD μ lam →
      (0.5976835774988624412 : ℝ) ≤ lam ∧ lam ≤ 0.5976835774988624413 ∧
      0.9105163793 < Real.log (((ofTorus 1 0 1 1).faceChain 3).lifetime μ) ∧
      Real.log (((ofTorus 1 0 1 1).faceChain 3).lifetime μ) < 0.9105163794) ∧
    (∀ μ lam, ((ofTorus 1 0 1 1).faceChain 3).IsQSD μ lam → lam ≤ 0.5976835774988624413) ∧
    (∀ t x, ((ofTorus 1 0 1 1).faceChain 3).survFrom t x ≤ 45 * (0.62 : ℝ) ^ t) := by
  have key := data.rate (K := ofTorus 1 0 1 1) 3 (Data.pk 256 Vup) (Data.pk 256 Vlo) Lup Mup Llo Mlo vmin wmax tab
    (by rw [hA, hM]; exact up) (by rw [hA, hM]; exact lo) (by rw [hA]; exact vu) (by rw [hA]; exact vl)
    (by norm_num [Mup]) (by norm_num [Mlo]) (by norm_num [vmin]) x0
    (by show 0 < Data.pk 256 Vlo 1; rw [vx]; norm_num [wx])
  have ks := data.surv (K := ofTorus 1 0 1 1) 3 (Data.pk 256 Vs) Ls Ms smin smax tab (by rw [hA, hM]; exact sv)
    (by rw [hA]; exact svG) (by rw [hA]; exact svL) (by norm_num [Ms]) (by norm_num [smin])
  rw [faceChain_eq data 3 tab hρ] at key ks
  obtain ⟨kq, -, kd⟩ := key
  have eL : ((Llo : ℕ) : ℝ) / (Mlo : ℕ) = 0.5976835774988624412 := by norm_num [Llo, Mlo]
  have eU : ((Lup : ℕ) : ℝ) / (Mup : ℕ) = 0.5976835774988624413 := by norm_num [Lup, Mup]
  rw [eU] at kq kd
  rw [eL] at kd
  refine ⟨KilledChain.exists_qsd _, fun μ lam hd => ?_, kq, fun t x => ?_⟩
  · obtain ⟨l1, l2⟩ := kd μ lam hd
    rw [log_lifetime hd.qsd (by linarith)]
    refine ⟨l1, l2, ?_, ?_⟩
    · refine lt_neg_log (1 - lam) _ 2 (by linarith) (by norm_num) (by norm_num) (by norm_num) 15
        (by norm_num) ?_
      have hs : 0 ≤ expSum (0.9105163793 / 2) 15 + expErr (0.9105163793 / 2) 15 := by
        simp only [expSum, expErr, Finset.sum_range_succ, Finset.sum_range_zero, Nat.factorial]; norm_num
      calc (1 - lam) * (expSum (0.9105163793 / 2) 15 + expErr (0.9105163793 / 2) 15) ^ 2
          ≤ (1 - 0.5976835774988624412) * (expSum (0.9105163793 / 2) 15 + expErr (0.9105163793 / 2) 15) ^ 2 := by
            gcongr
        _ < 1 := by
            simp only [expSum, expErr, Finset.sum_range_succ, Finset.sum_range_zero, Nat.factorial]; norm_num
    · have hs : 0 ≤ expSum (0.9105163794 / 2) 15 - expErr (0.9105163794 / 2) 15 := by
        simp only [expSum, expErr, Finset.sum_range_succ, Finset.sum_range_zero, Nat.factorial]; norm_num
      refine neg_log_lt (1 - lam) _ 2 (by linarith) (by norm_num) (by norm_num) (by norm_num) 15
        (by norm_num) hs ?_
      calc (1 : ℝ) < (1 - 0.5976835774988624413) * (expSum (0.9105163794 / 2) 15 - expErr (0.9105163794 / 2) 15) ^ 2 := by
            simp only [expSum, expErr, Finset.sum_range_succ, Finset.sum_range_zero, Nat.factorial]; norm_num
        _ ≤ (1 - lam) * (expSum (0.9105163794 / 2) 15 - expErr (0.9105163794 / 2) 15) ^ 2 := by
            gcongr
  · refine le_trans (ks t x) ?_
    have h1 : ((smax : ℕ) : ℝ) / (smin : ℕ) ≤ 45 := by norm_num [smax, smin]
    have h2 : ((Ls : ℕ) : ℝ) / (Ms : ℕ) = 0.62 := by norm_num [Ls, Ms]
    rw [h2]
    gcongr

end Gump.Skin
