/-
**The skin at d = 1 and the dice surrogate: equal one-cell marginals, different joint law** (brief item 4).

The dice surrogate of the dice arm (`Face.P`, `DiceDef.lean`) lets every face cell see private coins: the cells
are independent given the state. The skin with one real layer (`Skin.P`, `SkinDef.lean`) is gump's rule over the
coin cells themselves, each coin seen by every face cell next to it.

  `marg`      the one-cell marginal of a skin: the probability that real cell i is alive one generation after x;
  `Pd`        the product of the one-cell marginals (every cell alive independently with its marginal);
  `Pd_marg`   **for every skin, `Pd` has the skin's one-cell marginals** (and its rows sum to 1, `Pd_rows`);
  `hull1_dice` for the hull face of radius 1 (three face cells, three coin cells, each coin seen by two face cells)
              at the bias 21/50 of every certificate: `Pd` IS the dice surrogate `Face.P (hull 1)` with
              ρ₁ = ρ₂ = 21/50, entry for entry (by the kernel), so the skin and the dice surrogate have the same
              one-cell marginals;
  `hull1_ne`  and their joint laws differ: from the full face the probability that the face is empty one
              generation later is 24389/125000 = (29/50)³ ≈ 0.1951 in the skin (all three coins tails) and
              594823321/15625000000 ≈ 0.0381 in the dice surrogate.
-/
import GumpMath.SkinKill
import GumpMath.DiceDef

set_option linter.unusedSectionVars false

namespace Gump
namespace Skin
open Finset Matrix

variable (K : Skin) (ρ : ℕ → ℚ)

/-- **The one-cell marginal**: the probability that real cell i is alive one generation after x. -/
def marg (x : Fin (2 ^ K.A)) (i : ℕ) : ℚ := ∑ y : Fin (2 ^ K.A), if (y : ℕ).testBit i then K.P ρ x y else 0

/-- **The product of the one-cell marginals**: every real cell alive next independently, with its marginal. -/
def Pd (x y : Fin (2 ^ K.A)) : ℚ :=
  ∏ i ∈ range K.A, if (y : ℕ).testBit i then K.marg ρ x i else 1 - K.marg ρ x i

theorem sum_fin_pow (n : ℕ) (f : ℕ → ℚ) : ∑ y : Fin (2 ^ n), f y = ∑ y ∈ range (2 ^ n), f y :=
  Fin.sum_univ_eq_sum_range f (2 ^ n)

/-- **The product kernel has the skin's one-cell marginals**, for every skin and every bias. -/
theorem Pd_marg (x : Fin (2 ^ K.A)) {i : ℕ} (hi : i < K.A) :
    ∑ y : Fin (2 ^ K.A), (if (y : ℕ).testBit i then K.Pd ρ x y else 0) = K.marg ρ x i := by
  set m := K.marg ρ x
  let g : ℕ → Bool → ℚ := fun j b => if j = i then (if b then m i else 0) else (if b then m j else 1 - m j)
  have h1 : ∀ y : ℕ, (if y.testBit i then ∏ j ∈ range K.A, (if y.testBit j then m j else 1 - m j) else 0) =
      ∏ j ∈ range K.A, g j (y.testBit j) := by
    intro y
    cases hb : y.testBit i with
    | true =>
      simp only [ite_true]
      refine prod_congr rfl fun j _ => ?_
      by_cases hj : j = i
      · subst hj; simp [g, hb]
      · simp [g, hj]
    | false =>
      simp only [Bool.false_eq_true, ite_false]
      symm
      exact prod_eq_zero (mem_range.mpr hi) (by simp [g, hb])
  have h2 := sum_prod_bits g K.A
  have h3 : ∏ j ∈ range K.A, (g j false + g j true) = m i := by
    rw [prod_eq_single_of_mem i (mem_range.mpr hi)]
    · simp [g]
    · intro j _ hj
      simp [g, hj]
  calc ∑ y : Fin (2 ^ K.A), (if (y : ℕ).testBit i then K.Pd ρ x y else 0)
      = ∑ y ∈ range (2 ^ K.A), (if y.testBit i then ∏ j ∈ range K.A,
          (if y.testBit j then m j else 1 - m j) else 0) :=
        sum_fin_pow K.A (fun y => if y.testBit i then ∏ j ∈ range K.A,
          (if y.testBit j then m j else 1 - m j) else 0)
    _ = ∑ y ∈ range (2 ^ K.A), ∏ j ∈ range K.A, g j (y.testBit j) := sum_congr rfl fun y _ => h1 y
    _ = m i := by rw [h2, h3]

/-- The rows of the product kernel sum to 1. -/
theorem Pd_rows (x : Fin (2 ^ K.A)) : ∑ y, K.Pd ρ x y = 1 := by
  have := sum_prod_bits (fun j b => if b then K.marg ρ x j else 1 - K.marg ρ x j) K.A
  simp only [Bool.false_eq_true, ite_false, ite_true, sub_add_cancel, prod_const_one] at this
  rw [← this, ← sum_fin_pow]
  rfl

/-! ### The hull face of radius 1 -/

/-- The bias of every certificate. -/
def ρ42 : ℕ → ℚ := fun _ => 21 / 50

theorem hA11 : (ofHull 1 1).A = 3 := by decide +kernel
theorem hA1 : (Dice.hull 1).A = 3 := by decide +kernel

/-- **For the hull face of radius 1, at d = 1, the product of the skin's one-cell marginals is the dice
surrogate** of the dice arm on the same face, with both coin densities 21/50, entry for entry (by the kernel;
the cells are listed in the same order). -/
theorem hull1_dice : ∀ x y : Fin 8,
    (ofHull 1 1).Pd ρ42 ⟨x.1, by rw [hA11]; exact x.2⟩ ⟨y.1, by rw [hA11]; exact y.2⟩ =
      (Dice.hull 1).P (21 / 50) (21 / 50) ⟨x.1, by rw [hA1]; exact x.2⟩ ⟨y.1, by rw [hA1]; exact y.2⟩ := by
  decide +kernel

/-- **The joint laws differ**: from the full face (state 7), the probability that the face is empty one
generation later is (29/50)³ in the skin and 594823321/15625000000 in the dice surrogate. -/
theorem hull1_ne : (ofHull 1 1).P ρ42 ⟨7, by rw [hA11]; norm_num⟩ ⟨0, by rw [hA11]; norm_num⟩ = 24389 / 125000 ∧
    (Dice.hull 1).P (21 / 50) (21 / 50) ⟨7, by rw [hA1]; norm_num⟩ ⟨0, by rw [hA1]; norm_num⟩ =
      594823321 / 15625000000 := by
  decide +kernel

theorem hAt : (ofTorus 1 0 1 1).A = 3 := by decide +kernel
theorem hAt1 : (Dice.torus 1 0 1).A = 3 := by decide +kernel

/-- **The same on the thinnest wrapped face** (1,0),(0,1) at d = 1 (three face cells, each its own in-layer
neighbour twice and each of the others twice; three distinct coins per cell): `Pd` is the dice arm's
`Face.P (torus 1 0 1)` with ρ₁ = ρ₂ = 21/50, entry for entry (by the kernel). -/
theorem torus1_dice : ∀ x y : Fin 8,
    (ofTorus 1 0 1 1).Pd ρ42 ⟨x.1, by rw [hAt]; exact x.2⟩ ⟨y.1, by rw [hAt]; exact y.2⟩ =
      (Dice.torus 1 0 1).P (21 / 50) (21 / 50) ⟨x.1, by rw [hAt1]; exact x.2⟩ ⟨y.1, by rw [hAt1]; exact y.2⟩ := by
  decide +kernel

/-- **The joint laws differ there too**: from the state with one live cell (state 1), the probability that the
face is empty one generation later is 2198936629/15625000000 ≈ 0.1407 in the skin and
9125184567461/122070312500000 ≈ 0.0748 in the dice surrogate. -/
theorem torus1_ne :
    (ofTorus 1 0 1 1).P ρ42 ⟨1, by rw [hAt]; norm_num⟩ ⟨0, by rw [hAt]; norm_num⟩ = 2198936629 / 15625000000 ∧
    (Dice.torus 1 0 1).P (21 / 50) (21 / 50) ⟨1, by rw [hAt1]; norm_num⟩ ⟨0, by rw [hAt1]; norm_num⟩ =
      9125184567461 / 122070312500000 := by
  decide +kernel

end Skin
end Gump
