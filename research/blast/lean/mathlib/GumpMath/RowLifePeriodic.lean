/-
The realisations of `RowLifeDef.lean` and `RowLifeKagome.lean` are configurations of the whole lattice that repeat
under the ring's single period: the line's under (0, 2L, −2L), the row's under (2N, −2N, 0). So `Skin.next` is one
generation of `Gump.step` on a periodic configuration of the infinite lattice (the one-period quotient; not the
oracle's array torus, ref-b2 F1).

  `line_cfg_periodic`  (line L).cfg x ω (p + (0, 2L, −2L)) = (line L).cfg x ω p for every point p;
  `row_cfg_periodic`   (row N).cfg x ω (p + (2N, −2N, 0)) = (row N).cfg x ω p for every point p.
-/
import GumpMath.RowLifeKagome

set_option linter.unusedSectionVars false

namespace Gump
namespace RowLife
open Skin

theorem red_period (L : ℕ) (p : Pt) : red L (p + ⟨0, 2 * L, -(2 * L)⟩) = red L p := by
  simp only [red, Pt.add_x, Pt.add_y, Pt.add_z, add_zero, Pt.mk.injEq, true_and]
  have h : (p.y + 2 * (L : ℤ)) % (2 * (L : ℤ)) = p.y % (2 * (L : ℤ)) := by
    simpa using Int.add_mul_emod_self_right p.y 1 (2 * (L : ℤ))
  rw [h]
  constructor <;> ring

/-- **The line's configuration repeats under (0, 2L, −2L).** -/
theorem line_cfg_periodic (L x ω : ℕ) (p : Pt) :
    (line L).cfg x ω (p + ⟨0, 2 * L, -(2 * L)⟩) = (line L).cfg x ω p := by
  simp only [Skin.cfg, line, red_period]

theorem redR_period (N : ℕ) (p : Pt) : Row.redR N (p + ⟨2 * N, -(2 * N), 0⟩) = Row.redR N p := by
  simp only [Row.redR, Pt.add_x, Pt.add_y, Pt.add_z, add_zero, Pt.mk.injEq]
  have h : (p.x + 2 * (N : ℤ)) % (2 * (N : ℤ)) = p.x % (2 * (N : ℤ)) := by
    simpa using Int.add_mul_emod_self_right p.x 1 (2 * (N : ℤ))
  rw [h]
  refine ⟨rfl, by ring, trivial⟩

/-- **The row's configuration repeats under (2N, −2N, 0).** -/
theorem row_cfg_periodic (N x ω : ℕ) (p : Pt) :
    (Row.row N).cfg x ω (p + ⟨2 * N, -(2 * N), 0⟩) = (Row.row N).cfg x ω p := by
  simp only [Skin.cfg, Row.row, redR_period]

end RowLife
end Gump
