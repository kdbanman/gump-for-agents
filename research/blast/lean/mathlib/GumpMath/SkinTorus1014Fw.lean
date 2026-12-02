/-
The rate of the FIREWALL chain of `ofTorus 1 0 1 4`: the skin of 4 real layers under the wrapped face (1,0),(0,1),
gump's own rule (`Gump.step`) on the real cells, every coin cell a fresh coin of bias 21/50 each generation,
killed when the face is dead OR the three real layers just above the coins are all dead (`Skin.fwKill`, a closed
set: `ofTorus_fw_closed`; behind a dead band the skin no longer hears the coins). Written by `python3 research/blast/lean/skin_fwcert.py 1 0 1 4` with its
certificate `GumpMath/SkinTorus1014FwData.lean`; every check is run by the kernel (`decide +kernel`), one pass over the
coin patterns per chunk of 64 states for both vectors (`Data.rowK`).
  `torus1014Fw_rate`: a dominant quasi-stationary law exists; every dominant law has
  0.9287984539159817 ≤ λ ≤ 0.9287984539170896 and 2.6422407461 < ln τ < 2.6422407462 (τ = E_μ T, T the first entrance into the killing set);
  every quasi-stationary law has λ ≤ 0.9287984539170896; and from every living state P_x(T > t) ≤ 151574119278605159028246 · λ_up ^ t.
-/
import GumpMath.SkinTorus1014FwData
import GumpMath.SkinKillCert
import GumpMath.SkinFaces

set_option maxRecDepth 100000

namespace Gump.Skin
namespace Torus1014FwData
open Gump.Dice Gump.Chain

theorem hA : (ofTorus 1 0 1 4).A = 12 := by decide +kernel
theorem hM : (ofTorus 1 0 1 4).M = 6 := by decide +kernel

theorem tab : data.tabOK (ofTorus 1 0 1 4) = true := by decide +kernel

/-- The real cells above the band are exactly the first 3: d111·cell i > -1 iff i < 3. -/
theorem band_cells : ∀ i < 12, decide ((1 - 2 * (4 : ℤ)) + 6 < d111.dot ((ofTorus 1 0 1 4).cell i)) = decide (i < 3) := by
  decide +kernel

/-- The killing set of the firewall chain, by its cheap test. -/
theorem kl_eq : (ofTorus 1 0 1 4).fwKill 3 d111 (1 - 2 * 4) = (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) := by
  funext x
  unfold fwKill
  congr 1
  have h1 := (ofTorus 1 0 1 4).bandDead_iff d111 (1 - 2 * 4) x
  have h2 := low_bits_iff x 3 12 (by norm_num)
  rw [hA] at h1
  have h3 : (∀ i < 12, x.testBit i = true → (1 - 2 * (4 : ℤ)) + 6 < d111.dot ((ofTorus 1 0 1 4).cell i)) ↔
      (∀ i < 12, x.testBit i = true → i < 3) := by
    constructor
    · intro h i hi hb
      have := band_cells i hi
      have h' := h i hi hb
      simp only [decide_eq_decide] at this
      exact this.mp h'
    · intro h i hi hb
      have := band_cells i hi
      simp only [decide_eq_decide] at this
      exact this.mpr (h i hi hb)
  push_cast at h1
  rw [Bool.eq_iff_iff, h1, h3, h2, decide_eq_true_iff]

theorem rows_0 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 0 64 = true := by
  decide +kernel

theorem rows_1 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 64 64 = true := by
  decide +kernel

theorem rows_2 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 128 64 = true := by
  decide +kernel

theorem rows_3 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 192 64 = true := by
  decide +kernel

theorem rows_4 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 256 64 = true := by
  decide +kernel

theorem rows_5 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 320 64 = true := by
  decide +kernel

theorem rows_6 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 384 64 = true := by
  decide +kernel

theorem rows_7 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 448 64 = true := by
  decide +kernel

theorem rows_8 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 512 64 = true := by
  decide +kernel

theorem rows_9 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 576 64 = true := by
  decide +kernel

theorem rows_10 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 640 64 = true := by
  decide +kernel

theorem rows_11 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 704 64 = true := by
  decide +kernel

theorem rows_12 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 768 64 = true := by
  decide +kernel

theorem rows_13 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 832 64 = true := by
  decide +kernel

theorem rows_14 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 896 64 = true := by
  decide +kernel

theorem rows_15 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 960 64 = true := by
  decide +kernel

theorem rows_16 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 1024 64 = true := by
  decide +kernel

theorem rows_17 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 1088 64 = true := by
  decide +kernel

theorem rows_18 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 1152 64 = true := by
  decide +kernel

theorem rows_19 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 1216 64 = true := by
  decide +kernel

theorem rows_20 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 1280 64 = true := by
  decide +kernel

theorem rows_21 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 1344 64 = true := by
  decide +kernel

theorem rows_22 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 1408 64 = true := by
  decide +kernel

theorem rows_23 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 1472 64 = true := by
  decide +kernel

theorem rows_24 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 1536 64 = true := by
  decide +kernel

theorem rows_25 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 1600 64 = true := by
  decide +kernel

theorem rows_26 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 1664 64 = true := by
  decide +kernel

theorem rows_27 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 1728 64 = true := by
  decide +kernel

theorem rows_28 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 1792 64 = true := by
  decide +kernel

theorem rows_29 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 1856 64 = true := by
  decide +kernel

theorem rows_30 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 1920 64 = true := by
  decide +kernel

theorem rows_31 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 1984 64 = true := by
  decide +kernel

theorem rows_32 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 2048 64 = true := by
  decide +kernel

theorem rows_33 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 2112 64 = true := by
  decide +kernel

theorem rows_34 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 2176 64 = true := by
  decide +kernel

theorem rows_35 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 2240 64 = true := by
  decide +kernel

theorem rows_36 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 2304 64 = true := by
  decide +kernel

theorem rows_37 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 2368 64 = true := by
  decide +kernel

theorem rows_38 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 2432 64 = true := by
  decide +kernel

theorem rows_39 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 2496 64 = true := by
  decide +kernel

theorem rows_40 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 2560 64 = true := by
  decide +kernel

theorem rows_41 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 2624 64 = true := by
  decide +kernel

theorem rows_42 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 2688 64 = true := by
  decide +kernel

theorem rows_43 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 2752 64 = true := by
  decide +kernel

theorem rows_44 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 2816 64 = true := by
  decide +kernel

theorem rows_45 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 2880 64 = true := by
  decide +kernel

theorem rows_46 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 2944 64 = true := by
  decide +kernel

theorem rows_47 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 3008 64 = true := by
  decide +kernel

theorem rows_48 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 3072 64 = true := by
  decide +kernel

theorem rows_49 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 3136 64 = true := by
  decide +kernel

theorem rows_50 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 3200 64 = true := by
  decide +kernel

theorem rows_51 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 3264 64 = true := by
  decide +kernel

theorem rows_52 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 3328 64 = true := by
  decide +kernel

theorem rows_53 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 3392 64 = true := by
  decide +kernel

theorem rows_54 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 3456 64 = true := by
  decide +kernel

theorem rows_55 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 3520 64 = true := by
  decide +kernel

theorem rows_56 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 3584 64 = true := by
  decide +kernel

theorem rows_57 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 3648 64 = true := by
  decide +kernel

theorem rows_58 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 3712 64 = true := by
  decide +kernel

theorem rows_59 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 3776 64 = true := by
  decide +kernel

theorem rows_60 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 3840 64 = true := by
  decide +kernel

theorem rows_61 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 3904 64 = true := by
  decide +kernel

theorem rows_62 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 3968 64 = true := by
  decide +kernel

theorem rows_63 : Data.rowsFrom (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) 4032 64 = true := by
  decide +kernel

theorem rows : ∀ x < 2 ^ 12, (data.rowK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) 12 6 155 Lup Mten Llo Mten (Data.pk 128 Vup) (Data.pk 128 Vlo)) x = true :=
  Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_step (by norm_num) (Data.rows_zero _) rows_0) rows_1) rows_2) rows_3) rows_4) rows_5) rows_6) rows_7) rows_8) rows_9) rows_10) rows_11) rows_12) rows_13) rows_14) rows_15) rows_16) rows_17) rows_18) rows_19) rows_20) rows_21) rows_22) rows_23) rows_24) rows_25) rows_26) rows_27) rows_28) rows_29) rows_30) rows_31) rows_32) rows_33) rows_34) rows_35) rows_36) rows_37) rows_38) rows_39) rows_40) rows_41) rows_42) rows_43) rows_44) rows_45) rows_46) rows_47) rows_48) rows_49) rows_50) rows_51) rows_52) rows_53) rows_54) rows_55) rows_56) rows_57) rows_58) rows_59) rows_60) rows_61) rows_62) rows_63

theorem ent_0 : Data.rowsFrom (Data.entK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) (Data.pk 128 Vup) (Data.pk 128 Vlo) vmin vmax wmax) 0 4096 = true := by
  decide +kernel

theorem ent : ∀ x < 2 ^ 12, (Data.entK (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) (Data.pk 128 Vup) (Data.pk 128 Vlo) vmin vmax wmax) x = true :=
  Data.rows_step (by norm_num) (Data.rows_zero _) ent_0

theorem vx : Data.pk 128 Vlo 3043 = wx := by decide +kernel

theorem hρ : data.ρ = bias := by
  funext j; norm_num [Data.ρ, data, bias]

/-- a living state: the one that maximises the lower vector -/
def x0 : (ofTorus 1 0 1 4).LivingBy (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) :=
  ⟨⟨3043, by rw [hA]; norm_num⟩, by decide⟩

instance : Nonempty ((ofTorus 1 0 1 4).LivingBy (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3))) := ⟨x0⟩

end Torus1014FwData
open Torus1014FwData Gump.Chain Gump.Dice

/-- **The rate of the firewall chain of `ofTorus 1 0 1 4`** (killed when the face is dead or the band of three real
layers above the coins is dead). -/
theorem torus1014Fw_rate :
    (∃ μ lam, ((ofTorus 1 0 1 4).killedBy bias ((ofTorus 1 0 1 4).fwKill 3 d111 (1 - 2 * 4)) bias_nonneg bias_le_one).IsDominantQSD μ lam) ∧
    (∀ μ lam, ((ofTorus 1 0 1 4).killedBy bias ((ofTorus 1 0 1 4).fwKill 3 d111 (1 - 2 * 4)) bias_nonneg bias_le_one).IsDominantQSD μ lam →
      (0.9287984539159817 : ℝ) ≤ lam ∧ lam ≤ 0.9287984539170896 ∧
      2.6422407461 < Real.log (((ofTorus 1 0 1 4).killedBy bias ((ofTorus 1 0 1 4).fwKill 3 d111 (1 - 2 * 4)) bias_nonneg bias_le_one).lifetime μ) ∧
      Real.log (((ofTorus 1 0 1 4).killedBy bias ((ofTorus 1 0 1 4).fwKill 3 d111 (1 - 2 * 4)) bias_nonneg bias_le_one).lifetime μ) < 2.6422407462) ∧
    (∀ μ lam, ((ofTorus 1 0 1 4).killedBy bias ((ofTorus 1 0 1 4).fwKill 3 d111 (1 - 2 * 4)) bias_nonneg bias_le_one).IsQSD μ lam → lam ≤ 0.9287984539170896) ∧
    (∀ t x, ((ofTorus 1 0 1 4).killedBy bias ((ofTorus 1 0 1 4).fwKill 3 d111 (1 - 2 * 4)) bias_nonneg bias_le_one).survFrom t x ≤
      151574119278605159028246 * (0.9287984539170896 : ℝ) ^ t) := by
  rw [kl_eq]
  have key := data.rateK (K := ofTorus 1 0 1 4) (fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3)) tab 155 Lup Mten Llo Mten vmin vmax wmax
    (Data.pk 128 Vup) (Data.pk 128 Vlo) (by rw [hA, hM]; exact rows) (by rw [hA]; exact ent)
    (by rw [hM]; norm_num [data, wmax]) (by norm_num [Mten]) (by norm_num [Mten]) (by norm_num [vmin]) x0
    (by show 0 < Data.pk 128 Vlo 3043; rw [vx]; norm_num [wx])
  rw [Data.chainK_eq _ _ tab hρ] at key
  obtain ⟨kq, ks, kd⟩ := key
  have eL : ((Llo : ℕ) : ℝ) / (Mten : ℕ) = 0.9287984539159817 := by norm_num [Llo, Mten]
  have eU : ((Lup : ℕ) : ℝ) / (Mten : ℕ) = 0.9287984539170896 := by norm_num [Lup, Mten]
  rw [eU] at kq kd ks
  rw [eL] at kd
  refine ⟨KilledChain.exists_qsd _, fun μ lam hd => ?_, kq, fun t x => ?_⟩
  · obtain ⟨l1, l2⟩ := kd μ lam hd
    rw [log_lifetime hd.qsd (by linarith)]
    refine ⟨l1, l2, ?_, ?_⟩
    · refine lt_neg_log (1 - lam) _ 6 (by linarith) (by norm_num) (by norm_num) (by norm_num) 15
        (by norm_num) ?_
      have hs : 0 ≤ expSum (2.6422407461 / 6) 15 + expErr (2.6422407461 / 6) 15 := by
        simp only [expSum, expErr, Finset.sum_range_succ, Finset.sum_range_zero, Nat.factorial]; norm_num
      calc (1 - lam) * (expSum (2.6422407461 / 6) 15 + expErr (2.6422407461 / 6) 15) ^ 6
          ≤ (1 - 0.9287984539159817) * (expSum (2.6422407461 / 6) 15 + expErr (2.6422407461 / 6) 15) ^ 6 := by
            gcongr
        _ < 1 := by
            simp only [expSum, expErr, Finset.sum_range_succ, Finset.sum_range_zero, Nat.factorial]; norm_num
    · have hs : 0 ≤ expSum (2.6422407462 / 6) 15 - expErr (2.6422407462 / 6) 15 := by
        simp only [expSum, expErr, Finset.sum_range_succ, Finset.sum_range_zero, Nat.factorial]; norm_num
      refine neg_log_lt (1 - lam) _ 6 (by linarith) (by norm_num) (by norm_num) (by norm_num) 15
        (by norm_num) hs ?_
      calc (1 : ℝ) < (1 - 0.9287984539170896) * (expSum (2.6422407462 / 6) 15 - expErr (2.6422407462 / 6) 15) ^ 6 := by
            simp only [expSum, expErr, Finset.sum_range_succ, Finset.sum_range_zero, Nat.factorial]; norm_num
        _ ≤ (1 - lam) * (expSum (2.6422407462 / 6) 15 - expErr (2.6422407462 / 6) 15) ^ 6 := by
            gcongr
  · refine le_trans (ks t x) ?_
    have h1 : ((vmax : ℕ) : ℝ) / (vmin : ℕ) ≤ 151574119278605159028246 := by
      rw [div_le_iff₀ (by norm_num [vmin])]; norm_num [vmax, vmin]
    gcongr

end Gump.Skin
