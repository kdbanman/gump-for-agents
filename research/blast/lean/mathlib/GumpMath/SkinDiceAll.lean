/-
**The dice surrogate is the product of the skin's one-cell marginals, on the dice arm's 9-cell faces.**

`pd_eq_faceP`: for a skin with checked tables (coins of one bias r = n/D) and a dice face with as many cells, if
for every cell i the skin's real neighbours are a permutation of the face's in-layer neighbours (`Face.nb`), its
coin neighbours are distinct coins and as many as the face's m₁ + m₂ (`dcheck`, decided by the kernel), then the
product of the skin's one-cell marginals (`Pd`) IS the dice surrogate `Face.P` at ρ₁ = ρ₂ = r, entry for entry
(from `Data.marg_dice`). Instances, by the kernel: the hull triangle of radius 3 and the tori (1,1),(0,3),
(1,0),(0,3) (the dice arm's 9-cell faces), with the skin of one real layer under the same cells in the same order.
Written by hand from the tables of `skin_cert.lean_tables`.
-/
import GumpMath.SkinMarg

set_option maxRecDepth 100000

namespace Gump
namespace Skin
open Finset

/-- Per cell: a cell of the lattice; distinct coin neighbours, as many as the face's coins; real neighbours a
permutation of the face's in-layer neighbours. -/
def dcheck (c : Data) (A : ℕ) (F : Dice.Face) : Bool :=
  (List.range A).all fun i => c.C.getD i false && decide (c.N.getD i ([], [])).2.Nodup &&
    decide ((c.N.getD i ([], [])).2.length = F.m1 i + F.m2 i) &&
    decide ((c.N.getD i ([], [])).1.Perm (F.nb i))

/-- **The product of the skin's one-cell marginals is the dice surrogate**, under `dcheck`. -/
theorem pd_eq_faceP {K : Skin} (c : Data) (h : c.tabOK K = true) (F : Dice.Face) (hA : K.A = F.A)
    (hc : dcheck c K.A F = true) (x y : Fin (2 ^ K.A)) :
    K.Pd c.ρ x y = F.P ((c.n : ℚ) / c.D) ((c.n : ℚ) / c.D) ⟨x, hA ▸ x.2⟩ ⟨y, hA ▸ y.2⟩ := by
  simp only [dcheck, List.all_eq_true, List.mem_range, Bool.and_eq_true, decide_eq_true_eq] at hc
  unfold Pd Dice.Face.P
  rw [show range F.A = range K.A by rw [hA]]
  refine prod_congr rfl fun i hi => ?_
  have hi' := mem_range.mp hi
  obtain ⟨⟨⟨hC, hnd⟩, hm⟩, hp⟩ := hc i hi'
  have e : K.marg c.ρ x i = F.a ((c.n : ℚ) / c.D) ((c.n : ℚ) / c.D) x i := by
    rw [c.marg_dice h x hi' hC hnd (F.m1 i) (F.m2 i) hm, Dice.Face.a, Dice.Face.k, cnt_eq, hp.countP_eq]
  simp only [e]


namespace hull3D

def data : Data := ⟨21, 50, [true, true, true, true, true, true, true, true, true], [([4, 1], [0, 2]), ([7, 4, 2, 0], [10, 0, 3]), ([6, 5, 1, 3], [9, 1, 4]), ([5, 2], [1, 5]), ([5, 1, 6, 0], [16, 2, 3]), ([4, 7, 3, 2], [17, 4, 5]), ([2, 4, 8, 7], [12, 6, 7]), ([1, 5, 8, 6], [15, 6, 8]), ([7, 6], [7, 8])]⟩

theorem tab : data.tabOK (ofHull 3 1) = true := by decide +kernel
theorem hA : (ofHull 3 1).A = (Dice.hull 3).A := by decide +kernel
theorem cells : (ofHull 3 1).real = (Dice.hull 3).cells := by decide +kernel
theorem ok : dcheck data (ofHull 3 1).A (Dice.hull 3) = true := by decide +kernel

end hull3D

/-- **On the 9-cell face `Dice.hull 3` of the dice arm, the dice surrogate at ρ₁ = ρ₂ = 21/50 is the product of the
one-cell marginals of the skin `ofHull 3 1`** (one real layer, same cells in the same order): entry for entry. -/
theorem hull3_pd_dice (x y : Fin (2 ^ (ofHull 3 1).A)) :
    (ofHull 3 1).Pd ρ42 x y = (Dice.hull 3).P (21 / 50) (21 / 50) ⟨x, hull3D.hA ▸ x.2⟩ ⟨y, hull3D.hA ▸ y.2⟩ := by
  have := pd_eq_faceP hull3D.data hull3D.tab (Dice.hull 3) hull3D.hA hull3D.ok x y
  rw [show hull3D.data.ρ = ρ42 by funext j; norm_num [Data.ρ, hull3D.data, ρ42]] at this
  rw [this]
  norm_num [hull3D.data]

namespace torus113D

def data : Data := ⟨21, 50, [true, true, true, true, true, true, true, true, true], [([6, 3, 7, 1, 5, 2], [9, 7, 5]), ([4, 7, 3, 0, 8, 2], [13, 0, 5]), ([8, 5, 6, 0, 4, 1], [17, 0, 7]), ([0, 6, 1, 4, 8, 5], [12, 1, 8]), ([7, 1, 6, 3, 2, 5], [16, 3, 8]), ([2, 8, 0, 3, 7, 4], [11, 3, 1]), ([3, 0, 4, 7, 2, 8], [15, 4, 2]), ([1, 4, 0, 6, 5, 8], [10, 6, 2]), ([5, 2, 3, 6, 1, 7], [14, 6, 4])]⟩

theorem tab : data.tabOK (ofTorus 1 1 3 1) = true := by decide +kernel
theorem hA : (ofTorus 1 1 3 1).A = (Dice.torus 1 1 3).A := by decide +kernel
theorem cells : (ofTorus 1 1 3 1).real = (Dice.torus 1 1 3).cells := by decide +kernel
theorem ok : dcheck data (ofTorus 1 1 3 1).A (Dice.torus 1 1 3) = true := by decide +kernel

end torus113D

/-- **On the 9-cell face `Dice.torus 1 1 3` of the dice arm, the dice surrogate at ρ₁ = ρ₂ = 21/50 is the product of the
one-cell marginals of the skin `ofTorus 1 1 3 1`** (one real layer, same cells in the same order): entry for entry. -/
theorem torus113_pd_dice (x y : Fin (2 ^ (ofTorus 1 1 3 1).A)) :
    (ofTorus 1 1 3 1).Pd ρ42 x y = (Dice.torus 1 1 3).P (21 / 50) (21 / 50) ⟨x, torus113D.hA ▸ x.2⟩ ⟨y, torus113D.hA ▸ y.2⟩ := by
  have := pd_eq_faceP torus113D.data torus113D.tab (Dice.torus 1 1 3) torus113D.hA torus113D.ok x y
  rw [show torus113D.data.ρ = ρ42 by funext j; norm_num [Data.ρ, torus113D.data, ρ42]] at this
  rw [this]
  norm_num [torus113D.data]

namespace torus103D

def data : Data := ⟨21, 50, [true, true, true, true, true, true, true, true, true], [([3, 6, 1, 1, 5, 2], [12, 1, 5]), ([4, 7, 0, 0, 5, 2], [13, 0, 5]), ([2, 2, 6, 0, 7, 1], [11, 0, 1]), ([6, 0, 4, 4, 8, 5], [15, 4, 8]), ([7, 1, 3, 3, 8, 5], [16, 3, 8]), ([5, 5, 0, 3, 1, 4], [14, 3, 4]), ([0, 3, 7, 7, 2, 8], [9, 7, 2]), ([1, 4, 6, 6, 2, 8], [10, 6, 2]), ([8, 8, 3, 6, 4, 7], [17, 6, 7])]⟩

theorem tab : data.tabOK (ofTorus 1 0 3 1) = true := by decide +kernel
theorem hA : (ofTorus 1 0 3 1).A = (Dice.torus 1 0 3).A := by decide +kernel
theorem cells : (ofTorus 1 0 3 1).real = (Dice.torus 1 0 3).cells := by decide +kernel
theorem ok : dcheck data (ofTorus 1 0 3 1).A (Dice.torus 1 0 3) = true := by decide +kernel

end torus103D

/-- **On the 9-cell face `Dice.torus 1 0 3` of the dice arm, the dice surrogate at ρ₁ = ρ₂ = 21/50 is the product of the
one-cell marginals of the skin `ofTorus 1 0 3 1`** (one real layer, same cells in the same order): entry for entry. -/
theorem torus103_pd_dice (x y : Fin (2 ^ (ofTorus 1 0 3 1).A)) :
    (ofTorus 1 0 3 1).Pd ρ42 x y = (Dice.torus 1 0 3).P (21 / 50) (21 / 50) ⟨x, torus103D.hA ▸ x.2⟩ ⟨y, torus103D.hA ▸ y.2⟩ := by
  have := pd_eq_faceP torus103D.data torus103D.tab (Dice.torus 1 0 3) torus103D.hA torus103D.ok x y
  rw [show torus103D.data.ρ = ρ42 by funext j; norm_num [Data.ρ, torus103D.data, ρ42]] at this
  rw [this]
  norm_num [torus103D.data]

end Skin
end Gump
