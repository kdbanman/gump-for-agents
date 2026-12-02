/-
More faces for `pd_eq_faceP2` (`SkinMarg2.lean`): the dice arm's 18-cell and 30-cell hull faces (R = 5, 7) and its
12-cell torus (2,0),(0,2), at its densities ρ₁ = 11/25, ρ₂ = 21/50: the dice surrogate is the product of the
one-cell marginals of the one-layer skin under the same cells (tables from `skin_cert.lean_tables`; every check
by the kernel).
-/
import GumpMath.SkinMarg2

set_option maxRecDepth 100000

namespace Gump
namespace Skin

namespace hull5D

def data : Data := ⟨21, 50, [true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true], [([6, 1], [0, 3]), ([10, 6, 2, 0], [19, 0, 4]), ([9, 7, 1, 3], [18, 1, 5]), ([12, 7, 4, 2], [21, 1, 6]), ([11, 8, 3, 5], [20, 2, 7]), ([8, 4], [2, 8]), ([7, 1, 9, 0], [30, 3, 4]), ([8, 6, 10, 3, 11, 2], [31, 5, 6]), ([7, 12, 5, 4], [32, 7, 8]), ([2, 6, 13, 10], [24, 9, 11]), ([16, 1, 7, 13, 11, 9], [27, 9, 12]), ([15, 4, 7, 14, 10, 12], [26, 10, 13]), ([3, 8, 14, 11], [29, 10, 14]), ([14, 10, 15, 9], [37, 11, 12]), ([13, 16, 12, 11], [38, 13, 14]), ([11, 13, 17, 16], [33, 15, 16]), ([10, 14, 17, 15], [36, 15, 17]), ([16, 15], [16, 17])]⟩

theorem tab : data.tabOK (ofHull 5 1) = true := by decide +kernel
theorem hA : (ofHull 5 1).A = (Dice.hull 5).A := by decide +kernel
theorem cells : (ofHull 5 1).real = (Dice.hull 5).cells := by decide +kernel
theorem ok2 : dcheck2 data (ofHull 5 1).A 18 (Dice.hull 5) = true := by decide +kernel

end hull5D

/-- **The dice arm's surrogate on `Dice.hull 5` at ρ₁ = 11/25, ρ₂ = 21/50 is the product of the one-cell marginals of
the skin `ofHull 5 1`** (coins of bias 11/25 one layer down, 21/50 two layers down). -/
theorem hull5_pd_dice2 (x y : Fin (2 ^ (ofHull 5 1).A)) :
    (ofHull 5 1).Pd (ρB 18 Dice.ρ1 Dice.ρ2) x y =
      (Dice.hull 5).P Dice.ρ1 Dice.ρ2 ⟨x, hull5D.hA ▸ x.2⟩ ⟨y, hull5D.hA ▸ y.2⟩ :=
  pd_eq_faceP2 hull5D.data hull5D.tab (Dice.hull 5) hull5D.hA 18 Dice.ρ1 Dice.ρ2 hull5D.ok2 x y

namespace torus202D

def data : Data := ⟨21, 50, [true, true, true, true, true, true, true, true, true, true, true, true], [([9, 9, 7, 1, 5, 2], [21, 7, 5]), ([4, 4, 6, 0, 11, 2], [16, 0, 5]), ([8, 8, 3, 0, 10, 1], [20, 0, 7]), ([6, 6, 10, 4, 2, 5], [18, 10, 2]), ([1, 1, 9, 3, 8, 5], [13, 3, 2]), ([11, 11, 0, 3, 7, 4], [23, 3, 10]), ([3, 3, 1, 7, 11, 8], [15, 1, 11]), ([10, 10, 0, 6, 5, 8], [22, 6, 11]), ([2, 2, 9, 6, 4, 7], [14, 6, 1]), ([0, 0, 4, 10, 8, 11], [12, 4, 8]), ([7, 7, 3, 9, 2, 11], [19, 9, 8]), ([5, 5, 6, 9, 1, 10], [17, 9, 4])]⟩

theorem tab : data.tabOK (ofTorus 2 0 2 1) = true := by decide +kernel
theorem hA : (ofTorus 2 0 2 1).A = (Dice.torus 2 0 2).A := by decide +kernel
theorem cells : (ofTorus 2 0 2 1).real = (Dice.torus 2 0 2).cells := by decide +kernel
theorem ok2 : dcheck2 data (ofTorus 2 0 2 1).A 12 (Dice.torus 2 0 2) = true := by decide +kernel

end torus202D

/-- **The dice arm's surrogate on `Dice.torus 2 0 2` at ρ₁ = 11/25, ρ₂ = 21/50 is the product of the one-cell marginals of
the skin `ofTorus 2 0 2 1`** (coins of bias 11/25 one layer down, 21/50 two layers down). -/
theorem torus202_pd_dice2 (x y : Fin (2 ^ (ofTorus 2 0 2 1).A)) :
    (ofTorus 2 0 2 1).Pd (ρB 12 Dice.ρ1 Dice.ρ2) x y =
      (Dice.torus 2 0 2).P Dice.ρ1 Dice.ρ2 ⟨x, torus202D.hA ▸ x.2⟩ ⟨y, torus202D.hA ▸ y.2⟩ :=
  pd_eq_faceP2 torus202D.data torus202D.tab (Dice.torus 2 0 2) torus202D.hA 12 Dice.ρ1 Dice.ρ2 torus202D.ok2 x y

namespace hull7D

def data : Data := ⟨21, 50, [true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true], [([8, 1], [0, 4]), ([13, 8, 2, 0], [31, 0, 5]), ([12, 9, 1, 3], [30, 1, 6]), ([15, 9, 4, 2], [33, 1, 7]), ([14, 10, 3, 5], [32, 2, 8]), ([17, 10, 6, 4], [35, 2, 9]), ([16, 11, 5, 7], [34, 3, 10]), ([11, 6], [3, 11]), ([9, 1, 12, 0], [47, 4, 5]), ([10, 8, 13, 3, 14, 2], [48, 6, 7]), ([11, 9, 15, 5, 16, 4], [49, 8, 9]), ([10, 17, 7, 6], [50, 10, 11]), ([2, 8, 18, 13], [39, 12, 15]), ([22, 1, 9, 18, 14, 12], [42, 12, 16]), ([21, 4, 9, 19, 13, 15], [41, 13, 17]), ([24, 3, 10, 19, 16, 14], [44, 13, 18]), ([23, 6, 10, 20, 15, 17], [43, 14, 19]), ([5, 11, 20, 16], [46, 14, 20]), ([19, 13, 21, 12], [57, 15, 16]), ([20, 18, 22, 15, 23, 14], [58, 17, 18]), ([19, 24, 17, 16], [59, 19, 20]), ([14, 18, 25, 22], [51, 21, 23]), ([28, 13, 19, 25, 23, 21], [54, 21, 24]), ([27, 16, 19, 26, 22, 24], [53, 22, 25]), ([15, 20, 26, 23], [56, 22, 26]), ([26, 22, 27, 21], [64, 23, 24]), ([25, 28, 24, 23], [65, 25, 26]), ([23, 25, 29, 28], [60, 27, 28]), ([22, 26, 29, 27], [63, 27, 29]), ([28, 27], [28, 29])]⟩

theorem tab : data.tabOK (ofHull 7 1) = true := by decide +kernel
theorem hA : (ofHull 7 1).A = (Dice.hull 7).A := by decide +kernel
theorem cells : (ofHull 7 1).real = (Dice.hull 7).cells := by decide +kernel
theorem ok2 : dcheck2 data (ofHull 7 1).A 30 (Dice.hull 7) = true := by decide +kernel

end hull7D

/-- **The dice arm's surrogate on `Dice.hull 7` at ρ₁ = 11/25, ρ₂ = 21/50 is the product of the one-cell marginals of
the skin `ofHull 7 1`** (coins of bias 11/25 one layer down, 21/50 two layers down). -/
theorem hull7_pd_dice2 (x y : Fin (2 ^ (ofHull 7 1).A)) :
    (ofHull 7 1).Pd (ρB 30 Dice.ρ1 Dice.ρ2) x y =
      (Dice.hull 7).P Dice.ρ1 Dice.ρ2 ⟨x, hull7D.hA ▸ x.2⟩ ⟨y, hull7D.hA ▸ y.2⟩ :=
  pd_eq_faceP2 hull7D.data hull7D.tab (Dice.hull 7) hull7D.hA 30 Dice.ρ1 Dice.ρ2 hull7D.ok2 x y

end Skin
end Gump
