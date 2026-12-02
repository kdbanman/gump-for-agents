/-
ref-rowlife: the one-period quotient is a quotient on which `Gump.step` commutes with the translation.
`line_cfg_periodic` / `row_cfg_periodic` say the configuration repeats; with `Gump.step_act` (translation by an even
vector, the identity of O_h) the next configuration repeats too, so `Skin.next` read at p_0 … p_{L−1} determines
gump's next configuration on the whole periodic lattice restricted to the vessel. Also: the period is the
translation by L cells of the line (lcell (j + L) = lcell j + v), so the representatives are a fundamental domain.

  cd research/blast/lean/mathlib && lake env lean /home/user/gump-for-agents/research/blast/ref-rowlife/RefRowPeriodic.lean
-/
import GumpMath.RowLifePeriodic
import Gump.Equivariance

open Gump Gump.RowLife

def idSym : Sym := ⟨.id, true, true, true⟩

theorem idSym_apply (p : Pt) : idSym.apply p = p := by
  cases p; simp [idSym, Sym.apply, Perm3.apply, sg]

theorem line_step_periodic (L x ω : ℕ) (p : Pt) :
    step ((line L).cfg x ω) (p + ⟨0, 2 * L, -(2 * L)⟩) = step ((line L).cfg x ω) p := by
  have hv : Pt.even ⟨0, 2 * (L : ℤ), -(2 * L)⟩ := by simp [Pt.even]
  have h := congrFun (step_act idSym hv ((line L).cfg x ω)) p
  simp only [Sym.act, idSym_apply] at h
  rw [← h]
  congr 1
  funext q
  exact line_cfg_periodic L x ω q

theorem row_step_periodic (N x ω : ℕ) (p : Pt) :
    step ((Row.row N).cfg x ω) (p + ⟨2 * N, -(2 * N), 0⟩) = step ((Row.row N).cfg x ω) p := by
  have hv : Pt.even ⟨2 * (N : ℤ), -(2 * N), 0⟩ := by simp [Pt.even]
  have h := congrFun (step_act idSym hv ((Row.row N).cfg x ω)) p
  simp only [Sym.act, idSym_apply] at h
  rw [← h]
  congr 1
  funext q
  exact row_cfg_periodic N x ω q

theorem lcell_shift (L : ℕ) (j : ℤ) : lcell (j + L) = lcell j + ⟨0, 2 * L, -(2 * L)⟩ := by
  show (⟨1, 2 * (j + L), -2 * (j + L)⟩ : Pt) = ⟨1 + 0, 2 * j + 2 * L, -2 * j + -(2 * L)⟩
  congr 1 <;> ring

theorem rc_shift (N : ℕ) (m : ℤ) : Row.rc (m + 2 * N) = Row.rc m + ⟨2 * N, -(2 * N), 0⟩ := by
  show (⟨m + 2 * N, 1 - (m + 2 * N), 0⟩ : Pt) = ⟨m + 2 * N, 1 - m + -(2 * N), 0 + 0⟩
  congr 1 <;> ring

#print axioms line_step_periodic
#print axioms row_step_periodic
