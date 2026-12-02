/-
The Peierls bound of `research/blast/b2free/PROOF.md` (§2, §3), restated as an induction over time and proved for
an abstract ring process.

Setting. L sites, `ZMod L`; a finite set σ of states, each with a reading `live y i`; a kernel P on σ with P ≥ 0.
Two hypotheses, the paper's (D) and (O) in the form the union bound uses:
  (D) `hD`: if P y x ≠ 0 and the closed neighbourhood {i-1, i, i+1} of i is dry in y (`inE y i`), i is dry in x;
  (H) `hH`: for every set S of sites none of which is in `inE y`, the probability that x is dry on all of S is at
      most ε^|S|.
(`RowLifeMain.lean` proves both for the line face of gump, from `Gump.step`.)

The paper's genealogy is replaced by an induction over time on *families of maximal gaps*:
  g_s(Γ) = P_{x₀}(every arc of Γ is a maximal gap at time s) ≤ Π_{γ ∈ Γ} W_s(|γ|)
for every list Γ of pairwise distinct arcs, where W_0 = 0 and W_{s+1}(m) is the weighted number of ways to write an
arc of m sites as own sites (weight ε each) and interiors of parents (weight W_s(ℓ + 2) each, separated by at least
three own sites): `shapesF`, `Tf`, `Wseq`. The step from s to s + 1 is a statement about one generation from a fixed
state y (`one_step`): the own sites of the arcs of Γ are outside `inE y`, so (H) bounds their probability, and the
interiors are maximal gaps of y (the scanning lemma `pal`). The root (all sites dry) is handled by cutting the ring
at one site outside `inE y` (`root_le`): P(T = t + 1) ≤ ε·L·W_{t+1}(L - 1).
-/
import Mathlib

set_option linter.unusedSectionVars false

namespace Gump
namespace RowLife
namespace Peierls
open Finset

/-- The indicator of a proposition, as a real number. -/
noncomputable def ind (p : Prop) : ℝ := by classical exact if p then 1 else 0

theorem ind_nonneg (p : Prop) : 0 ≤ ind p := by unfold ind; split <;> norm_num

theorem ind_le_one (p : Prop) : ind p ≤ 1 := by unfold ind; split <;> norm_num

theorem ind_pos {p : Prop} (h : p) : ind p = 1 := by unfold ind; simp [h]

theorem ind_neg {p : Prop} (h : ¬ p) : ind p = 0 := by unfold ind; simp [h]

variable {L : ℕ} [NeZero L]

section Ring
variable {σ : Type*} (live : σ → ZMod L → Bool)

/-- Site i is dry (dead) in y. -/
def dry (y : σ) (i : ZMod L) : Prop := live y i = false

/-- The closed neighbourhood of i is dry in y: i lies in the erosion E(G) of the dry set (the paper's (D) makes it
dry next, whatever the coins). -/
def inE (y : σ) (i : ZMod L) : Prop := dry live y (i - 1) ∧ dry live y i ∧ dry live y (i + 1)

/-- **The arc of m sites from a is a maximal gap of y**: 1 ≤ m < L, the m sites are dry, the two sites next to the
arc are not. -/
def maxgap (y : σ) (a : ZMod L) (m : ℕ) : Prop :=
  1 ≤ m ∧ m < L ∧ (∀ k < m, dry live y (a + k)) ∧ ¬ dry live y (a - 1) ∧ ¬ dry live y (a + m)

/-! ### Shapes: own sites and parent interiors along an arc -/

/-- A term: a coefficient and a list of parent interiors (start q, length ℓ); the parent itself is the arc of
ℓ + 2 sites from q - 1. -/
abbrev Term (L : ℕ) := ℝ × List (ZMod L × ℕ)

/-- **The shapes of the segment of n sites from p**, with fuel: either p is an own site (factor ε) and the rest
follows, or a parent interior of i + 1 sites starts at p, then min(r, 3) own sites (r the number of sites left),
then the rest. -/
def shapesF (ε : ℝ) : ℕ → ZMod L → ℕ → List (Term L)
  | _, _, 0 => [(1, [])]
  | 0, _, _ + 1 => []
  | f + 1, p, n + 1 =>
      (shapesF ε f (p + 1) n).map (fun t => (ε * t.1, t.2)) ++
      (List.range (n + 1)).flatMap (fun i =>
        (shapesF ε f (p + ((i + 1 + min (n - i) 3 : ℕ) : ZMod L)) (n - i - min (n - i) 3)).map
          (fun t => (ε ^ min (n - i) 3 * t.1, (p, i + 1) :: t.2)))

/-- The value of a term in the state y: its coefficient if all its parents are maximal gaps of y, else 0. -/
noncomputable def evalT (y : σ) (t : Term L) : ℝ :=
  t.1 * (t.2.map (fun q => ind (maxgap live y (q.1 - 1) (q.2 + 2)))).prod

noncomputable def evalS (y : σ) (ts : List (Term L)) : ℝ := (ts.map (evalT live y)).sum

/-- The number of sites of the segment of n sites from p that are not in `inE y`. -/
noncomputable def cnt (y : σ) (p : ZMod L) (n : ℕ) : ℕ := by
  classical exact ∑ k ∈ range n, if inE live y (p + k) then 0 else 1

theorem coef_nonneg {ε : ℝ} (hε : 0 ≤ ε) : ∀ f (p : ZMod L) n, ∀ t ∈ shapesF ε f p n, 0 ≤ t.1
  | _, _, 0, t, ht => by simp [shapesF] at ht; rw [ht]; norm_num
  | 0, _, _ + 1, t, ht => by simp [shapesF] at ht
  | f + 1, p, n + 1, t, ht => by
      simp only [shapesF, List.mem_append, List.mem_map, List.mem_flatMap, List.mem_range] at ht
      rcases ht with ⟨t', ht', rfl⟩ | ⟨i, _, t', ht', rfl⟩
      · exact mul_nonneg hε (coef_nonneg hε f _ n t' ht')
      · exact mul_nonneg (pow_nonneg hε _) (coef_nonneg hε f _ _ t' ht')

theorem evalT_nonneg (y : σ) {t : Term L} (ht : 0 ≤ t.1) : 0 ≤ evalT live y t :=
  mul_nonneg ht (List.prod_nonneg fun a ha => by
    simp only [List.mem_map] at ha; obtain ⟨q, _, rfl⟩ := ha; exact ind_nonneg _)

theorem evalS_nonneg {ε : ℝ} (hε : 0 ≤ ε) (y : σ) (f : ℕ) (p : ZMod L) (n : ℕ) :
    0 ≤ evalS live y (shapesF ε f p n) :=
  List.sum_nonneg fun a ha => by
    simp only [List.mem_map] at ha; obtain ⟨t, ht, rfl⟩ := ha
    exact evalT_nonneg live y (coef_nonneg hε f p n t ht)

theorem evalS_append (y : σ) (a b : List (Term L)) :
    evalS live y (a ++ b) = evalS live y a + evalS live y b := by
  simp [evalS]

theorem evalS_map_eps (y : σ) (ε : ℝ) (ts : List (Term L)) :
    evalS live y (ts.map (fun t => (ε * t.1, t.2))) = ε * evalS live y ts := by
  simp only [evalS, List.map_map]
  rw [← List.sum_map_mul_left]
  congr 1
  refine List.map_congr_left fun t _ => ?_
  simp [evalT, mul_assoc]

theorem evalS_map_parent (y : σ) (c : ℝ) (q : ZMod L × ℕ) (ts : List (Term L)) :
    evalS live y (ts.map (fun t => (c * t.1, q :: t.2))) =
      c * ind (maxgap live y (q.1 - 1) (q.2 + 2)) * evalS live y ts := by
  simp only [evalS, List.map_map]
  rw [← List.sum_map_mul_left]
  congr 1
  refine List.map_congr_left fun t _ => ?_
  simp only [Function.comp_apply, evalT, List.map_cons, List.prod_cons]
  ring

theorem evalS_le_flatMap (y : σ) {ε : ℝ} (hε : 0 ≤ ε) (g : ℕ → List (Term L)) (n i : ℕ) (hi : i < n)
    (hg : ∀ j, ∀ t ∈ g j, 0 ≤ t.1) :
    evalS live y (g i) ≤ evalS live y ((List.range n).flatMap g) := by
  simp only [evalS, List.flatMap, List.map_flatten, List.sum_flatten, List.map_map]
  have hmem : (List.map (evalT live y) (g i)).sum ∈ (List.range n).map
      ((fun l => (l.map (evalT live y)).sum) ∘ g) := by
    simp only [List.mem_map, List.mem_range, Function.comp_apply]; exact ⟨i, hi, rfl⟩
  have := List.single_le_sum (fun x hx => by
    simp only [List.mem_map, List.mem_range, Function.comp_apply] at hx
    obtain ⟨j, _, rfl⟩ := hx
    exact List.sum_nonneg fun a ha => by
      simp only [List.mem_map] at ha; obtain ⟨t, ht, rfl⟩ := ha; exact evalT_nonneg live y (hg j t ht)) _ hmem
  convert this using 2

/-! ### The scanning lemma -/

theorem cnt_zero (y : σ) (p : ZMod L) : cnt live y p 0 = 0 := by simp [cnt]

theorem cnt_add (y : σ) (p : ZMod L) (a b : ℕ) :
    cnt live y p (a + b) = cnt live y p a + cnt live y (p + a) b := by
  classical
  unfold cnt
  rw [sum_range_add]
  congr 1
  refine sum_congr rfl fun k _ => ?_
  rw [show p + ((a + k : ℕ) : ZMod L) = p + (a : ZMod L) + (k : ZMod L) by push_cast; ring]

theorem cnt_le (y : σ) (p : ZMod L) (n : ℕ) : cnt live y p n ≤ n := by
  classical
  unfold cnt
  calc (∑ k ∈ range n, if inE live y (p + k) then 0 else 1) ≤ ∑ k ∈ range n, 1 :=
        sum_le_sum fun k _ => by split <;> omega
    _ = n := by simp

theorem cnt_one_out (y : σ) (p : ZMod L) (h : ¬ inE live y p) : cnt live y p 1 = 1 := by
  classical
  simp [cnt, h]

theorem cnt_one_in (y : σ) (p : ZMod L) (h : inE live y p) : cnt live y p 1 = 0 := by
  classical
  simp [cnt, h]

/-- A run of `inE` sites of length ℓ from p, with p - 1 and p + ℓ outside `inE`: then the ℓ + 2 sites from p - 1
form a maximal gap. -/
theorem run_maxgap (y : σ) (p : ZMod L) (ℓ : ℕ) (hℓ : 1 ≤ ℓ) (hrun : ∀ k < ℓ, inE live y (p + k))
    (hl : ¬ inE live y (p - 1)) (hr : ¬ inE live y (p + ℓ)) :
    maxgap live y (p - 1) (ℓ + 2) ∧ ¬ dry live y (p + ℓ + 1) := by
  have hdry : ∀ k < ℓ + 2, dry live y (p - 1 + k) := by
    intro k hk
    rcases Nat.lt_or_ge k ℓ with h | h
    · have := (hrun k h).1
      rwa [show p + (k : ZMod L) - 1 = p - 1 + k by ring] at this
    · rcases Nat.lt_or_ge k (ℓ + 1) with h' | h'
      · have hk : k = ℓ := by omega
        have := (hrun (ℓ - 1) (by omega)).2.2
        rwa [show p + ((ℓ - 1 : ℕ) : ZMod L) + 1 = p - 1 + k by rw [hk, Nat.cast_sub hℓ]; push_cast; ring]
          at this
      · have hk : k = ℓ + 1 := by omega
        have := (hrun (ℓ - 1) (by omega)).2.2
        have h2 : dry live y (p + ℓ) := by
          rwa [show p + ((ℓ - 1 : ℕ) : ZMod L) + 1 = p + ℓ by rw [Nat.cast_sub hℓ]; push_cast; ring] at this
        rw [hk]; push_cast
        by_contra hd
        exact hr ⟨by
          have := (hrun (ℓ - 1) (by omega)).2.1
          rwa [show p + ((ℓ - 1 : ℕ) : ZMod L) = p + ℓ - 1 by rw [Nat.cast_sub hℓ]; push_cast; ring] at this,
          h2, by rwa [show p - 1 + ((ℓ : ZMod L) + 1) = p + ℓ + 1 by ring] at hd⟩
  have hright : ¬ dry live y (p + ℓ + 1) := by
    intro hd
    have h1 := hdry ℓ (by omega)
    have h2 := hdry (ℓ + 1) (by omega)
    exact hr ⟨by rwa [show p - 1 + (ℓ : ZMod L) = p + ℓ - 1 by ring] at h1,
      by rwa [show p - 1 + ((ℓ + 1 : ℕ) : ZMod L) = p + ℓ by push_cast; ring] at h2, hd⟩
  have hleft : ¬ dry live y (p - 1 - 1) := by
    intro hd
    have h1 := hdry 0 (by omega)
    have h2 := hdry 1 (by omega)
    exact hl ⟨hd, by simpa using h1, by
      rwa [show p - 1 + ((1 : ℕ) : ZMod L) = p - 1 + 1 by push_cast; ring] at h2⟩
  refine ⟨⟨by omega, ?_, hdry, hleft, by
    rwa [show p - 1 + ((ℓ + 2 : ℕ) : ZMod L) = p + ℓ + 1 by push_cast; ring]⟩, hright⟩
  by_contra hL
  push Not at hL
  apply hleft
  have := hdry (L - 1) (by omega)
  rwa [show p - 1 + ((L - 1 : ℕ) : ZMod L) = p - 1 - 1 by
    rw [Nat.cast_sub (NeZero.one_le), ZMod.natCast_self]; ring] at this

/-- **The scanning lemma.** For a segment of n < L sites from p whose two neighbouring sites p - 1 and p + n are
outside `inE y`: ε^(number of sites of the segment outside `inE y`) is at most the value in y of its shapes. -/
theorem pal {ε : ℝ} (hε : 0 ≤ ε) (y : σ) : ∀ f (p : ZMod L) n, n ≤ f → n < L →
    ¬ inE live y (p - 1) → ¬ inE live y (p + n) →
    ε ^ cnt live y p n ≤ evalS live y (shapesF ε f p n)
  | _, p, 0, _, _, _, _ => by simp [cnt_zero, shapesF, evalS, evalT]
  | 0, _, _ + 1, hf, _, _, _ => by omega
  | f + 1, p, n + 1, hf, hn, hl, hr => by
      classical
      by_cases hp : inE live y p
      · -- a parent interior starts at p
        have hex : ∃ ℓ, ¬ inE live y (p + ℓ) := ⟨n + 1, hr⟩
        set ℓ := Nat.find hex with hℓdef
        have hℓr : ¬ inE live y (p + ℓ) := Nat.find_spec hex
        have hℓrun : ∀ k < ℓ, inE live y (p + k) := fun k hk => by
          have := Nat.find_min hex hk; push Not at this; exact this
        have hℓ1 : 1 ≤ ℓ := by
          by_contra h0
          have h0' : ℓ = 0 := by omega
          rw [h0'] at hℓr; simp at hℓr; exact hℓr hp
        have hℓn : ℓ ≤ n + 1 := Nat.find_min' hex hr
        obtain ⟨hgap, hlive⟩ := run_maxgap live y p ℓ hℓ1 hℓrun hl hℓr
        set i := ℓ - 1 with hi
        have hiℓ : ℓ = i + 1 := by omega
        set j := min (n - i) 3 with hj
        -- the count splits as: the run (none), j own sites, the rest
        have hsplit : cnt live y p (n + 1) = j + cnt live y (p + ((i + 1 + j : ℕ) : ZMod L)) (n - i - j) := by
          have e : n + 1 = ℓ + (j + (n - i - j)) := by omega
          rw [e, cnt_add, cnt_add]
          have hrun0 : cnt live y p ℓ = 0 := by
            unfold cnt; exact sum_eq_zero fun k hk => by simp [hℓrun k (mem_range.mp hk)]
          have hown : cnt live y (p + ℓ) j = j := by
            unfold cnt
            rw [show j = ∑ k ∈ range j, (1 : ℕ) by simp]
            refine sum_congr rfl fun k hk => ?_
            have hk3 : k < 3 := by have := mem_range.mp hk; omega
            have : ¬ inE live y (p + ℓ + k) := by
              interval_cases k
              · simpa using hℓr
              · intro h; exact hlive (by simpa using h.2.1)
              · intro h
                apply hlive
                have := h.1
                rwa [show p + ↑ℓ + ((2 : ℕ) : ZMod L) - 1 = p + ℓ + 1 by push_cast; ring] at this
            simp [this]
          rw [hrun0, hown, zero_add, show p + (ℓ : ZMod L) + (j : ZMod L) = p + ((i + 1 + j : ℕ) : ZMod L) by
            rw [hiℓ]; push_cast; ring]
        rw [hsplit, pow_add]
        -- the block of the flatMap for this i
        have hblock : ε ^ j * ε ^ cnt live y (p + ((i + 1 + j : ℕ) : ZMod L)) (n - i - j) ≤
            evalS live y ((shapesF ε f (p + ((i + 1 + min (n - i) 3 : ℕ) : ZMod L)) (n - i - min (n - i) 3)).map
              (fun t => (ε ^ min (n - i) 3 * t.1, (p, i + 1) :: t.2))) := by
          rw [evalS_map_parent, ← hj, show (p, i + 1).1 - 1 = p - 1 from rfl,
            show (p, i + 1).2 + 2 = ℓ + 2 by simp [hiℓ], ind_pos hgap, mul_one]
          refine mul_le_mul_of_nonneg_left ?_ (pow_nonneg hε _)
          by_cases hj3 : n - i - j = 0
          · rw [hj3, cnt_zero, pow_zero]
            simp [shapesF, evalS, evalT]
          · apply pal f _ _ (by omega) (by omega)
            · have hj' : j = 3 := by omega
              rw [hj']
              intro h
              apply hlive
              have := h.2.2
              rwa [show p + ((i + 1 + 3 : ℕ) : ZMod L) - 1 = p + ℓ + 1 + 1 by rw [hiℓ]; push_cast; ring] at this
              <;> exact absurd h.1 (by
                rw [show p + ((i + 1 + 3 : ℕ) : ZMod L) - 1 - 1 = p + ℓ + 1 by rw [hiℓ]; push_cast; ring]
                exact hlive)
            · rwa [show p + ((i + 1 + j : ℕ) : ZMod L) + ((n - i - j : ℕ) : ZMod L) = p + ((n + 1 : ℕ) : ZMod L) by
                rw [← Nat.cast_add, ← add_assoc, ← Nat.cast_add]; congr 2; omega]
        refine hblock.trans ?_
        simp only [shapesF]
        rw [evalS_append]
        refine le_add_of_nonneg_of_le
          (by rw [evalS_map_eps]; exact mul_nonneg hε (evalS_nonneg live hε y f _ n)) ?_
        refine evalS_le_flatMap live y hε _ (n + 1) i (by omega) ?_
        intro i' t ht
        simp only [List.mem_map] at ht
        obtain ⟨t', ht', rfl⟩ := ht
        exact mul_nonneg (pow_nonneg hε _) (coef_nonneg hε f _ _ t' ht')
      · -- p is an own site
        have hsplit : cnt live y p (n + 1) = 1 + cnt live y (p + 1) n := by
          rw [show n + 1 = 1 + n by ring, cnt_add, cnt_one_out live y p hp]; push_cast; rfl
        rw [hsplit, pow_add, pow_one]
        simp only [shapesF]
        rw [evalS_append, evalS_map_eps]
        refine le_add_of_le_of_nonneg (mul_le_mul_of_nonneg_left ?_ hε) ?_
        · exact pal f (p + 1) n (by omega) (by omega) (by simpa using hp)
            (by rwa [show p + 1 + (n : ZMod L) = p + ((n + 1 : ℕ) : ZMod L) by push_cast; ring])
        · simp only [evalS, List.flatMap, List.map_flatten, List.sum_flatten, List.map_map]
          refine List.sum_nonneg fun a ha => ?_
          simp only [List.mem_map, List.mem_range, Function.comp_apply] at ha
          obtain ⟨i, _, rfl⟩ := ha
          refine List.sum_nonneg fun b hb => ?_
          simp only [List.mem_map] at hb
          obtain ⟨t, ht, rfl⟩ := hb
          refine evalT_nonneg live y ?_
          simp only [List.mem_map] at ht
          obtain ⟨t', ht', rfl⟩ := ht
          exact mul_nonneg (pow_nonneg hε _) (coef_nonneg hε f _ _ t' ht')

end Ring

end Peierls
end RowLife
end Gump
