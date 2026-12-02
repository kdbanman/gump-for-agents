/-
The face chain of a skin at the coin bias used for every certified number: every coin cell a fresh coin of
bias 21/50 each generation (gump's own mean density at depths 3 to 5 under the 63-cell hull face is measured
at 0.4149 to 0.4166: `research/blast/BRIEF-2026-12-02.md`, item 1), killed when the face is empty.
-/
import GumpMath.SkinChain
import GumpMath.DiceReal

namespace Gump
namespace Skin
open Gump.Chain

/-- Every coin of bias 21/50. -/
def bias : ℕ → ℚ := fun _ => 21 / 50

theorem bias_nonneg (j : ℕ) : 0 ≤ bias j := by norm_num [bias]
theorem bias_le_one (j : ℕ) : bias j ≤ 1 := by norm_num [bias]
theorem bias_pos (j : ℕ) : 0 < bias j := by norm_num [bias]
theorem bias_lt_one (j : ℕ) : bias j < 1 := by norm_num [bias]

/-- **The face chain of a skin**: the skin chain with every coin of bias 21/50, killed when the first F real
cells (the face, when F is its number of cells) are all dead. Its Q(x, y) is `K.P bias x y` on the states with a
live cell among the first F. -/
def faceChain (K : Skin) (F : ℕ) : KilledChain (K.Living F) := K.killed bias F bias_nonneg bias_le_one

theorem faceChain_Q (K : Skin) (F : ℕ) (x y : K.Living F) :
    (K.faceChain F).Q x y = ((K.P bias x.1 y.1 : ℚ) : ℝ) := rfl

theorem killed_congr (K : Skin) (F : ℕ) {ρ ρ' : ℕ → ℚ} (e : ρ = ρ') (h0 : ∀ j, 0 ≤ ρ j) (h1 : ∀ j, ρ j ≤ 1)
    (h0' : ∀ j, 0 ≤ ρ' j) (h1' : ∀ j, ρ' j ≤ 1) : K.killed ρ F h0 h1 = K.killed ρ' F h0' h1' := by
  subst e; rfl

theorem faceChain_eq {K : Skin} (c : Data) (F : ℕ) (h : c.tabOK K = true) (hρ : c.ρ = bias) :
    c.chain F K h = K.faceChain F :=
  killed_congr K F hρ _ _ _ _

/-- **Survival from every state, from a kernel-checked vector.** With the tables checked and a vector
smin ≤ Vs ≤ smax, smin > 0, with Q Vs ≤ (Ls/Ms) Vs: P_x(T > t) ≤ (smax/smin) (Ls/Ms)^t from every living state. -/
theorem Data.surv {K : Skin} (c : Data) (F : ℕ) (Vs : Dice.Tree) (Ls Ms smin smax : ℕ) (h : c.tabOK K = true)
    (hs : Dice.Data.allRows (c.rowUp F K.A K.M Ls Ms Vs) (2 ^ K.A) = true)
    (hG : Dice.Data.allRows (Data.vecGe F K.A Vs smin) (2 ^ K.A) = true)
    (hL : Dice.Data.allRows (Data.vecLe F K.A Vs smax) (2 ^ K.A) = true)
    (hMs : 0 < Ms) (hmin : 0 < smin) (t : ℕ) (x : K.Living F) :
    (c.chain F K h).survFrom t x ≤ (smax : ℝ) / smin * ((Ls : ℝ) / Ms) ^ t := by
  have hminR : (0 : ℝ) < smin := by exact_mod_cast hmin
  refine le_trans (surv_le _ (Data.v F Vs K) _ smin (by positivity) hminR (Data.vecGe_sound F Vs smin hG)
    (c.up_sound F Vs h Ls Ms hMs hs) t x) ?_
  have := Data.vecLe_sound F Vs smax hL x
  gcongr

end Skin
end Gump
