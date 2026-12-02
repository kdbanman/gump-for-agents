/- ref-rowlife: the hypotheses of the headline theorems are satisfiable at the stated thresholds (non-vacuity), with
rational densities: q = 4/5 exactly (9/10, 80/81), q = 793/1000 exactly (9/10, 793/810), the row at 193/200. -/
import GumpMath.RowLifeSharp
import GumpMath.RowLifeKagomeQSD
import GumpMath.RowLifeCert
open Gump Gump.RowLife

example : True := by
  have := @lntau_paper 3 _ (9 / 10) (80 / 81) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num)
  have := @lntau_paper 12 _ (9 / 10) (80 / 81) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num)
  have := @lntau_wide 1 _ (9 / 10) (793 / 810) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num)
  trivial

theorem epsT_965 : Row.epsT (193 / 200) (193 / 200) ≤ 1 / 5 := by
  have h : ((1 - 2 * ((193 / 200 : ℚ) ^ 2 * (193 / 200)) + (193 / 200) ^ 3 * (193 / 200) ^ 2 : ℚ) : ℝ) ≤
      (1 / 5) ^ 2 := by norm_num
  calc Row.epsT (193 / 200) (193 / 200) ≤ Real.sqrt ((1 / 5) ^ 2) := Real.sqrt_le_sqrt h
    _ = 1 / 5 := Real.sqrt_sq (by norm_num)

example : True := by
  have := @Row.lntau_row 2 _ (193 / 200) (193 / 200) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    epsT_965 (by norm_num) le_rfl
  trivial

#print axioms epsT_965
