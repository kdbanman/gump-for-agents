/-
research/blast/four: the exact layer facts behind "why four layers", against `Gump.step`.

Core Lean only (no Mathlib); imports the blast's core package (`research/blast/lean/Gump`).
Check:  cd research/blast/lean && lake env lean ../four/Four.lean      (prints only the axioms of the four
        theorems named at the end: Lean's standard ones; an error or a `sorry` warning would be printed too)

Depth under a face with outward diagonal `d`: a cell `q` is `k` layers deeper than `p` iff
`d.dot q = d.dot p - 2 k`.

* `far a d`           the one neighbour offset two layers down (T1: there is exactly one);
* `far_unique`        it is the only offset with `d.dot o = -4`;
* `far_shares_none`   a cell and that neighbour have no common neighbour (the link closes no triangle);
* `two_down`          two neighbour steps go eight units down only by `far` twice;
* `two_steps_tip`     the state of a cell after two generations depends on the cells four or more layers
                      below it only through ONE cell, `p + far + far`;
* `far_late_invisible` what the far cell holds now does not reach, in one generation, any other neighbour of
                      the cell: the rest of the reader's count is no function of the far cell one generation ago.
-/
import Gump.Basic
import Gump.Layers

namespace Gump.Four
open Gump

/-- The offset of the one neighbour two layers down (`d.dot o = -4`): coplanar, touching at a corner. -/
def far (a : Axis) (d : Diag) : Pt :=
  match a with
  | .X => ⟨0, sg d.sy (-2), sg d.sz (-2)⟩
  | .Y => ⟨sg d.sx (-2), 0, sg d.sz (-2)⟩
  | .Z => ⟨sg d.sx (-2), sg d.sy (-2), 0⟩

theorem far_mem (a : Axis) (d : Diag) : far a d ∈ offsets a := by
  obtain ⟨sx, sy, sz⟩ := d
  cases a <;> cases sx <;> cases sy <;> cases sz <;> decide

theorem far_dot (a : Axis) (d : Diag) : d.dot (far a d) = -4 := by
  obtain ⟨sx, sy, sz⟩ := d
  cases a <;> cases sx <;> cases sy <;> cases sz <;> decide

/-- Exactly one neighbour lies two layers down. -/
theorem far_unique (a : Axis) (d : Diag) : ∀ o ∈ offsets a, d.dot o = -4 → o = far a d := by
  obtain ⟨sx, sy, sz⟩ := d
  cases a <;> cases sx <;> cases sy <;> cases sz <;> decide

/-- The neighbour two layers down keeps the orientation of the cell. -/
theorem far_even (a : Axis) (d : Diag) :
    (far a d).x % 2 = 0 ∧ (far a d).y % 2 = 0 ∧ (far a d).z % 2 = 0 := by
  obtain ⟨sx, sy, sz⟩ := d
  cases a <;> cases sx <;> cases sy <;> cases sz <;> decide

theorem axis_add_even (p o : Pt) (hx : o.x % 2 = 0) (hy : o.y % 2 = 0) :
    (p + o).axis = p.axis := by
  have ex : (p.x + o.x) % 2 = p.x % 2 := by omega
  have ey : (p.y + o.y) % 2 = p.y % 2 := by omega
  simp only [Pt.axis, Pt.add_x, Pt.add_y, ex, ey]

theorem axis_add_far (p : Pt) (d : Diag) : (p + far p.axis d).axis = p.axis :=
  axis_add_even p _ (far_even p.axis d).1 (far_even p.axis d).2.1

/-- **The far link closes no triangle.** No neighbour of a cell is a neighbour of its neighbour two layers
down: `p + o₁ ≠ (p + far) + o₂` for all neighbour offsets `o₁`, `o₂` (the two cells have the same
orientation, `axis_add_far`). -/
theorem far_shares_none (a : Axis) (d : Diag) :
    ∀ o1 ∈ offsets a, ∀ o2 ∈ offsets a, o1 ≠ far a d + o2 := by
  obtain ⟨sx, sy, sz⟩ := d
  cases a <;> cases sx <;> cases sy <;> cases sz <;> decide

/-- Two neighbour steps reach four layers down only by `far` twice. -/
theorem two_down (a a' : Axis) (d : Diag) :
    ∀ o1 ∈ offsets a, ∀ o2 ∈ offsets a', d.dot o1 + d.dot o2 ≤ -8 → o1 = far a d ∧ o2 = far a' d := by
  obtain ⟨sx, sy, sz⟩ := d
  cases a <;> cases a' <;> cases sx <;> cases sy <;> cases sz <;> decide

theorem countP_ext {α : Type} (l : List α) (f g : α → Bool) (h : ∀ x ∈ l, f x = g x) :
    l.countP f = l.countP g := by
  induction l with
  | nil => rfl
  | cons x xs ih =>
    have hx : f x = g x := h x (by simp)
    have ht : ∀ y ∈ xs, f y = g y := fun y hy => h y (by simp [hy])
    simp [List.countP_cons, hx, ih ht]

/-- One generation at a cell reads the cell and its twelve neighbours, nothing else. -/
theorem step_congr {c c' : Config} {p : Pt} (h0 : c p = c' p) (h : ∀ q ∈ nbrs p, c q = c' q) :
    step c p = step c' p := by
  have hc : count c p = count c' p := countP_ext _ _ _ h
  simp only [step, h0, hc]

/-- Two generations at a cell read the cell, its neighbours and their neighbours. -/
theorem two_step_congr {c c' : Config} {p : Pt}
    (h : ∀ q, (q = p ∨ q ∈ nbrs p ∨ ∃ r, r ∈ nbrs p ∧ q ∈ nbrs r) → c q = c' q) :
    step (step c) p = step (step c') p := by
  apply step_congr
  · exact step_congr (h p (Or.inl rfl)) (fun q hq => h q (Or.inr (Or.inl hq)))
  · intro r hr
    exact step_congr (h r (Or.inr (Or.inl hr))) (fun q hq => h q (Or.inr (Or.inr ⟨r, hr, hq⟩)))

/-- **The tip of the two-generation cone is one cell.** If two configurations agree on every cell less
than four layers below `p` (`d.dot q > d.dot p - 8`) and on the single cell `p + far + far`, then `p` has
the same state in both after two generations: everything else at depth four or more is invisible to `p`
for two generations, whatever it holds. (For a face cell `p`: layers 0–3 and one cell of layer 4.) -/
theorem two_steps_tip (d : Diag) (c c' : Config) (p : Pt)
    (h : ∀ q, d.dot p - 8 < d.dot q → c q = c' q)
    (htip : c (p + far p.axis d + far p.axis d) = c' (p + far p.axis d + far p.axis d)) :
    step (step c) p = step (step c') p := by
  apply two_step_congr
  intro q hq
  rcases hq with rfl | hq | ⟨r, hr, hq⟩
  · exact h _ (by omega)
  · obtain ⟨o, ho, rfl⟩ := List.mem_map.1 hq
    have h4 := dot_offset_ge_neg_four p.axis d o ho
    exact h _ (by rw [Diag.dot_add]; omega)
  · obtain ⟨o1, ho1, rfl⟩ := List.mem_map.1 hr
    obtain ⟨o2, ho2, rfl⟩ := List.mem_map.1 hq
    have h1 := dot_offset_ge_neg_four p.axis d o1 ho1
    have h2 := dot_offset_ge_neg_four (p + o1).axis d o2 ho2
    by_cases hd : d.dot o1 + d.dot o2 ≤ -8
    · obtain ⟨e1, e2⟩ := two_down p.axis (p + o1).axis d o1 ho1 o2 ho2 hd
      subst e1
      rw [axis_add_far] at e2
      subst e2
      exact htip
    · exact h _ (by rw [Diag.dot_add, Diag.dot_add]; omega)

theorem Pt.ext' (u v : Pt) (hx : u.x = v.x) (hy : u.y = v.y) (hz : u.z = v.z) : u = v := by
  cases u; cases v; simp_all

/-- No two neighbour steps lead from a cell to its neighbour two layers down (whatever the orientation of
the cell in between): the far link is the only walk of length ≤ 2 between the two cells. -/
theorem far_not_two_steps (a a' : Axis) (d : Diag) :
    ∀ o1 ∈ offsets a, ∀ o2 ∈ offsets a', o1 + o2 ≠ far a d := by
  obtain ⟨sx, sy, sz⟩ := d
  cases a <;> cases a' <;> cases sx <;> cases sy <;> cases sz <;> decide

/-- **A far cell one generation late is invisible to the rest of the reader's neighbourhood.** If two
configurations differ at most at the far cell `q = p + far` of `p`, then one generation later every other
neighbour of `p` has the same state in both: the eleven cells that `p` counts besides `q` are no function
of what `q` held a generation earlier. (For an edge-sharing neighbour this is false: two of the eleven
read it.) -/
theorem far_late_invisible (d : Diag) (c c' : Config) (p : Pt)
    (h : ∀ r, r ≠ p + far p.axis d → c r = c' r) :
    ∀ s ∈ nbrs p, s ≠ p + far p.axis d → step c s = step c' s := by
  intro s hs hne
  obtain ⟨o1, ho1, rfl⟩ := List.mem_map.1 hs
  apply step_congr (h _ hne)
  intro r hr
  obtain ⟨o2, ho2, rfl⟩ := List.mem_map.1 hr
  apply h
  intro heq
  have hx := congrArg Pt.x heq
  have hy := congrArg Pt.y heq
  have hz := congrArg Pt.z heq
  simp only [Pt.add_x, Pt.add_y, Pt.add_z] at hx hy hz
  exact far_not_two_steps p.axis (p + o1).axis d o1 ho1 o2 ho2
    (Pt.ext' _ _ (by simp only [Pt.add_x]; omega) (by simp only [Pt.add_y]; omega) (by simp only [Pt.add_z]; omega))

/-- In words of the coin chains: a cell at depth `k` reads no cell deeper than `k + 2`, and exactly one
at depth `k + 2`. So with coins from depth 4 on, the cells the face reads (depths 0, 1, 2) read coins
only at depth 2, one coin each, through a link that closes no triangle; with coins from depth 5 on they
read none. -/
theorem reads_at_most_two_down (a : Axis) (d : Diag) : ∀ o ∈ offsets a, -4 ≤ d.dot o :=
  dot_offset_ge_neg_four a d

end Gump.Four

#print axioms Gump.Four.two_steps_tip
#print axioms Gump.Four.far_shares_none
#print axioms Gump.Four.far_unique
#print axioms Gump.Four.far_late_invisible
