/-
**Three real layers against four on the hull faces of radius 5 and 7**, completing `ofHull_firewall_iff` (R ≥ 9,
`SkinDepth.lean`) to every odd R ≥ 5 (`ofHull_firewall_iff5`).

`ofHull_no_firewall_of`: the argument of `ofHull_no_firewall`, from two witnesses given as hypotheses (W1: with
the face alive, every other real cell dead and every coin heads, some cell of the bottom real layer is born; W2,
for d = 3: with the face and layer 2 alive, layer 1 dead and every coin heads, some cell of layer 1 is born).
For R = 5 and 7 the witnesses are checked by the kernel on the definition (`Gump.step` on `cfg`), at the cells
found by a script: W1 at (−1, 0, R − 1) for d = 2 and (−2, 1, R − 3) for d = 3, W2 at (−1, 0, R − 1).
(At R = 3 the statement is false: with d = 3, "layers 1 and 2 dead" is closed, the coin layers being cut by the
hull; at R = 1 with d = 2 there is no coin under the layer.)
-/
import GumpMath.SkinDepth

set_option maxRecDepth 100000

namespace Gump
namespace Skin

/-- `ofHull_no_firewall` from its two witnesses. -/
theorem ofHull_no_firewall_of {R d : ℕ} (hd2 : 2 ≤ d) (hd3 : d ≤ 3)
    (w1 : ∃ i < (ofHull R d).A, d111.dot ((ofHull R d).cell i) = (R : ℤ) - 2 * ((d - 1 : ℕ) : ℤ) ∧
      ((ofHull R d).next (layerState (ofHull R d) (fun s => decide (s - R = 0))) (allHeads (ofHull R d))).testBit i
        = true)
    (w2 : d = 3 → ∃ i < (ofHull R d).A, d111.dot ((ofHull R d).cell i) = (R : ℤ) - 2 ∧
      ((ofHull R d).next (layerState (ofHull R d) (fun s => decide (s - R = 0 ∨ s - R = -4)))
        (allHeads (ofHull R d))).testBit i = true)
    (S : ℤ → Prop) (hS : ∀ s, S s → ∃ j : ℕ, 1 ≤ j ∧ j < d ∧ s = (R : ℤ) - 2 * (j : ℤ)) (hne : ∃ s, S s) :
    ∃ x < 2 ^ (ofHull R d).A, (ofHull R d).LayersDead S x ∧ ∃ ω,
      ¬ (ofHull R d).LayersDead S ((ofHull R d).next x ω) := by
  have hS1 : ¬ S R := fun h => by obtain ⟨j, hj, -, e⟩ := hS R h; omega
  by_cases hb : S ((R : ℤ) - 2 * ((d - 1 : ℕ) : ℤ))
  · refine ⟨layerState (ofHull R d) (fun s => decide (s - R = 0)), bits_lt _ _, ?_, allHeads (ofHull R d), ?_⟩
    · intro i hi hbit
      rw [layerState_testBit _ _ hi] at hbit
      simp only [decide_eq_true_eq] at hbit
      rw [show d111.dot ((ofHull R d).cell i) = R by omega]; exact hS1
    · obtain ⟨i, hi, hdot, hn⟩ := w1
      intro hdead
      exact hdead i hi hn (by rw [hdot]; exact hb)
  · obtain ⟨s, hs⟩ := hne
    obtain ⟨j, hj1, hjd, rfl⟩ := hS s hs
    have hd3' : d = 3 := by
      by_contra h
      have : d = 2 := by omega
      subst this
      have : j = 1 := by omega
      subst this
      exact hb (by norm_num at hs ⊢; exact hs)
    have hj : j = 1 := by
      by_contra h
      have : j = 2 := by omega
      subst this hd3'; exact hb (by norm_num at hs ⊢; exact hs)
    subst hj
    refine ⟨layerState (ofHull R d) (fun s => decide (s - R = 0 ∨ s - R = -4)), bits_lt _ _, ?_,
      allHeads (ofHull R d), ?_⟩
    · intro i hi hbit
      rw [layerState_testBit _ _ hi] at hbit
      simp only [decide_eq_true_eq] at hbit
      rcases hbit with e | e
      · rw [show d111.dot ((ofHull R d).cell i) = R by omega]; exact hS1
      · subst hd3'
        rw [show d111.dot ((ofHull R 3).cell i) = (R : ℤ) - 2 * ((3 - 1 : ℕ) : ℤ) by push_cast; omega]; exact hb
    · obtain ⟨i, hi, hdot, hn⟩ := w2 hd3'
      intro hdead
      exact hdead i hi hn (by rw [hdot]; norm_num at hs ⊢; exact hs)

theorem hull52_w1 : ∃ i < (ofHull 5 2).A, d111.dot ((ofHull 5 2).cell i) = (5 : ℕ) - 2 * ((2 - 1 : ℕ) : ℤ) ∧
    ((ofHull 5 2).next (layerState (ofHull 5 2) (fun s => decide (s - (5 : ℕ) = 0))) (allHeads (ofHull 5 2))).testBit 18
      = true ∧ True := by
  refine ⟨18, by decide +kernel, by decide +kernel, by decide +kernel, trivial⟩

end Skin
end Gump
