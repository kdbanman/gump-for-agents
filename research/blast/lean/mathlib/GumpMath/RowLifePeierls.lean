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

theorem evalS_nonneg_of (y : σ) {ts : List (Term L)} (h : ∀ t ∈ ts, 0 ≤ t.1) : 0 ≤ evalS live y ts :=
  List.sum_nonneg fun a ha => by
    simp only [List.mem_map] at ha; obtain ⟨t, ht, rfl⟩ := ha
    exact evalT_nonneg live y (h t ht)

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
  exact this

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
        have := (hrun (ℓ - 1) (by omega)).2.1
        rwa [show p + ((ℓ - 1 : ℕ) : ZMod L) = p - 1 + k by rw [hk, Nat.cast_sub hℓ]; push_cast; ring]
          at this
      · have hk : k = ℓ + 1 := by omega
        have := (hrun (ℓ - 1) (by omega)).2.2
        rwa [show p + ((ℓ - 1 : ℕ) : ZMod L) + 1 = p - 1 + k by rw [hk, Nat.cast_sub hℓ]; push_cast; ring]
          at this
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
        have hex : ∃ ℓ : ℕ, ¬ inE live y (p + (ℓ : ZMod L)) := ⟨n + 1, hr⟩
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
            have hall : ∀ k ∈ range j, (if inE live y (p + ℓ + k) then 0 else 1) = 1 := by
              intro k hk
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
            rw [sum_congr rfl hall]; simp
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
          · apply pal hε y f _ _ (by omega) (by omega)
            · have hj' : j = 3 := by omega
              rw [hj']
              intro h
              apply hlive
              have := h.1
              rwa [show p + ((i + 1 + 3 : ℕ) : ZMod L) - 1 - 1 = p + ℓ + 1 by rw [hiℓ]; push_cast; ring] at this
            · rwa [show p + ((i + 1 + j : ℕ) : ZMod L) + ((n - i - j : ℕ) : ZMod L) = p + ((n + 1 : ℕ) : ZMod L) by
                rw [add_assoc, ← Nat.cast_add]; congr 2; omega]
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
        · exact pal hε y f (p + 1) n (by omega) (by omega) (by simpa using hp)
            (by rwa [show p + 1 + (n : ZMod L) = p + ((n + 1 : ℕ) : ZMod L) by push_cast; ring])
        · refine evalS_nonneg_of live y ?_
          intro t ht
          simp only [List.mem_flatMap, List.mem_map, List.mem_range] at ht
          obtain ⟨i, _, t', ht', rfl⟩ := ht
          exact mul_nonneg (pow_nonneg hε _) (coef_nonneg hε f _ _ t' ht')

/-! ### The bound side: replacing each parent indicator by a weight -/

/-- The bound of a term: its coefficient times W(ℓ + 2) for each parent interior of length ℓ. -/
def bndT (W : ℕ → ℝ) (t : Term L) : ℝ := t.1 * (t.2.map (fun q => W (q.2 + 2))).prod

def bndS (W : ℕ → ℝ) (ts : List (Term L)) : ℝ := (ts.map (bndT W)).sum

/-- **The shape sum as a number**: T(n) for a segment of n sites, by the recursion of `shapesF`. -/
def Tf (ε : ℝ) (W : ℕ → ℝ) : ℕ → ℕ → ℝ
  | _, 0 => 1
  | 0, _ + 1 => 0
  | f + 1, n + 1 => ε * Tf ε W f n +
      ∑ i ∈ range (n + 1), ε ^ min (n - i) 3 * W (i + 1 + 2) * Tf ε W f (n - i - min (n - i) 3)

/-- **The weights**: W_0 = 0, W_{s+1}(m) = T_{W_s}(m). -/
def Wseq (ε : ℝ) : ℕ → ℕ → ℝ
  | 0 => fun _ => 0
  | s + 1 => fun m => Tf ε (Wseq ε s) m m

theorem list_sum_range (g : ℕ → ℝ) : ∀ n, ((List.range n).map g).sum = ∑ i ∈ range n, g i
  | 0 => by simp
  | n + 1 => by rw [List.range_succ, List.map_append, List.sum_append, list_sum_range g n, sum_range_succ]; simp

theorem bndS_append (W : ℕ → ℝ) (a b : List (Term L)) : bndS W (a ++ b) = bndS W a + bndS W b := by
  simp [bndS]

theorem bndS_flatMap (W : ℕ → ℝ) (l : List ℕ) (g : ℕ → List (Term L)) :
    bndS W (l.flatMap g) = (l.map (fun i => bndS W (g i))).sum := by
  induction l with
  | nil => simp [bndS]
  | cons a l ih => rw [List.flatMap_cons, bndS_append, ih]; simp

theorem bndS_shapes (ε : ℝ) (W : ℕ → ℝ) : ∀ f (p : ZMod L) n, bndS W (shapesF ε f p n) = Tf ε W f n
  | _, _, 0 => by simp [shapesF, Tf, bndS, bndT]
  | 0, _, _ + 1 => by simp [shapesF, Tf, bndS]
  | f + 1, p, n + 1 => by
      simp only [shapesF, Tf]
      rw [bndS_append, bndS_flatMap, list_sum_range]
      congr 1
      · rw [← bndS_shapes ε W f (p + 1) n]
        simp only [bndS, List.map_map]
        rw [← List.sum_map_mul_left]
        congr 1; refine List.map_congr_left fun t _ => ?_; simp [bndT, mul_assoc]
      · refine sum_congr rfl fun i _ => ?_
        rw [← bndS_shapes ε W f _ (n - i - min (n - i) 3)]
        simp only [bndS, List.map_map]
        rw [← List.sum_map_mul_left]
        congr 1; refine List.map_congr_left fun t _ => ?_
        simp only [Function.comp_apply, bndT, List.map_cons, List.prod_cons]; ring

theorem Tf_nonneg {ε : ℝ} (hε : 0 ≤ ε) {W : ℕ → ℝ} (hW : ∀ m, 0 ≤ W m) : ∀ f n, 0 ≤ Tf ε W f n
  | _, 0 => by simp [Tf]
  | 0, _ + 1 => by simp [Tf]
  | f + 1, n + 1 => by
      simp only [Tf]
      exact add_nonneg (mul_nonneg hε (Tf_nonneg hε hW f n)) (sum_nonneg fun i _ =>
        mul_nonneg (mul_nonneg (pow_nonneg hε _) (hW _)) (Tf_nonneg hε hW f _))

theorem Wseq_nonneg {ε : ℝ} (hε : 0 ≤ ε) : ∀ s m, 0 ≤ Wseq ε s m
  | 0, _ => le_refl _
  | s + 1, m => Tf_nonneg hε (Wseq_nonneg hε s) m m

/-! ### The parents of a shape -/

/-- The parents of a term of the segment of n < L sites from p start inside the segment, at distinct sites. -/
theorem parents_spec (ε : ℝ) : ∀ f (p : ZMod L) n, n < L → ∀ t ∈ shapesF ε f p n,
    (∀ q ∈ t.2, ∃ k < n, q.1 = p + k) ∧ (t.2.map Prod.fst).Nodup
  | _, _, 0, _, t, ht => by simp [shapesF] at ht; rw [ht]; simp
  | 0, _, _ + 1, _, t, ht => by simp [shapesF] at ht
  | f + 1, p, n + 1, hn, t, ht => by
      simp only [shapesF, List.mem_append, List.mem_map, List.mem_flatMap, List.mem_range] at ht
      rcases ht with ⟨t', ht', rfl⟩ | ⟨i, hi, t', ht', rfl⟩
      · obtain ⟨h1, h2⟩ := parents_spec ε f (p + 1) n (by omega) t' ht'
        refine ⟨fun q hq => ?_, h2⟩
        obtain ⟨k, hk, he⟩ := h1 q hq
        exact ⟨k + 1, by omega, by rw [he]; push_cast; ring⟩
      · obtain ⟨h1, h2⟩ := parents_spec ε f _ _ (by omega) t' ht'
        have hin : ∀ q ∈ t'.2, ∃ k < n + 1, 1 ≤ k ∧ q.1 = p + k := by
          intro q hq
          obtain ⟨k, hk, he⟩ := h1 q hq
          exact ⟨i + 1 + min (n - i) 3 + k, by omega, by omega, by rw [he]; push_cast; ring⟩
        refine ⟨fun q hq => ?_, ?_⟩
        · simp only [List.mem_cons] at hq
          rcases hq with rfl | hq
          · exact ⟨0, by omega, by simp⟩
          · obtain ⟨k, hk, -, he⟩ := hin q hq; exact ⟨k, hk, he⟩
        · simp only [List.map_cons, List.nodup_cons, List.mem_map]
          refine ⟨?_, h2⟩
          rintro ⟨q, hq, he⟩
          obtain ⟨k, hk, hk1, he'⟩ := hin q hq
          rw [he'] at he
          have : ((k : ℕ) : ZMod L) = ((0 : ℕ) : ZMod L) := by
            have := congrArg (· - p) he; simp at this; simpa using this
          rw [ZMod.natCast_eq_natCast_iff', Nat.mod_eq_of_lt (by omega : k < L), Nat.zero_mod] at this
          omega

/-! ### Two maximal gaps that share a site are the same arc -/

theorem maxgap_overlap {y : σ} {a a' : ZMod L} {m m' : ℕ} (h : maxgap live y a m) (h' : maxgap live y a' m')
    {k k' : ℕ} (hk : k < m) (hk' : k' < m') (he : a + k = a' + k') : a = a' ∧ m = m' := by
  obtain ⟨_, _, hd, hl, hr⟩ := h
  obtain ⟨_, _, hd', hl', hr'⟩ := h'
  have hkk : k = k' := by
    rcases Nat.lt_trichotomy k k' with hlt | heq | hgt
    · exfalso; apply hl
      have := hd' (k' - k - 1) (by omega)
      rwa [show a' + ((k' - k - 1 : ℕ) : ZMod L) = a - 1 by
        rw [Nat.cast_sub (by omega), Nat.cast_sub (by omega)]; linear_combination -he] at this
    · exact heq
    · exfalso; apply hl'
      have := hd (k - k' - 1) (by omega)
      rwa [show a + ((k - k' - 1 : ℕ) : ZMod L) = a' - 1 by
        rw [Nat.cast_sub (by omega), Nat.cast_sub (by omega)]; linear_combination he] at this
  subst hkk
  have haa : a = a' := by linear_combination he
  subst haa
  refine ⟨rfl, ?_⟩
  rcases Nat.lt_trichotomy m m' with hlt | heq | hgt
  · exact absurd (hd' m hlt) hr
  · exact heq
  · exact absurd (hd m' hgt) hr'

/-- Two arcs share no site. -/
def disj (γ γ' : ZMod L × ℕ) : Prop := ∀ k : ℕ, k < γ.2 → ∀ k' : ℕ, k' < γ'.2 → γ.1 + (k : ZMod L) ≠ γ'.1 + (k' : ZMod L)

/-! ### Products of shape sums -/

/-- The terms of a product of shape sums: one term from each, coefficients multiplied, parents concatenated. -/
def prodTerms : List (List (Term L)) → List (Term L)
  | [] => [(1, [])]
  | ts :: rest => ts.flatMap (fun t => (prodTerms rest).map (fun u => (t.1 * u.1, t.2 ++ u.2)))

theorem evalS_flatMap (y : σ) (l : List (Term L)) (g : Term L → List (Term L)) :
    evalS live y (l.flatMap g) = (l.map (fun t => evalS live y (g t))).sum := by
  induction l with
  | nil => simp [evalS]
  | cons a l ih => rw [List.flatMap_cons, evalS_append, ih]; simp

theorem bndS_flatMapT (W : ℕ → ℝ) (l : List (Term L)) (g : Term L → List (Term L)) :
    bndS W (l.flatMap g) = (l.map (fun t => bndS W (g t))).sum := by
  induction l with
  | nil => simp [bndS]
  | cons a l ih => rw [List.flatMap_cons, bndS_append, ih]; simp

theorem evalS_prodTerms (y : σ) : ∀ Ls : List (List (Term L)),
    evalS live y (prodTerms Ls) = (Ls.map (evalS live y)).prod
  | [] => by simp [prodTerms, evalS, evalT]
  | ts :: rest => by
      rw [prodTerms, evalS_flatMap, List.map_cons, List.prod_cons, ← evalS_prodTerms y rest, evalS,
        ← List.sum_map_mul_right]
      congr 1; refine List.map_congr_left fun t _ => ?_
      simp only [evalS, List.map_map]
      rw [← List.sum_map_mul_left]
      congr 1; refine List.map_congr_left fun u _ => ?_
      simp only [Function.comp_apply, evalT, List.map_append, List.prod_append]; ring

theorem bndS_prodTerms (W : ℕ → ℝ) : ∀ Ls : List (List (Term L)),
    bndS W (prodTerms Ls) = (Ls.map (bndS W)).prod
  | [] => by simp [prodTerms, bndS, bndT]
  | ts :: rest => by
      rw [prodTerms, bndS_flatMapT, List.map_cons, List.prod_cons, ← bndS_prodTerms W rest, bndS,
        ← List.sum_map_mul_right]
      congr 1; refine List.map_congr_left fun t _ => ?_
      simp only [bndS, List.map_map]
      rw [← List.sum_map_mul_left]
      congr 1; refine List.map_congr_left fun u _ => ?_
      simp only [Function.comp_apply, bndT, List.map_append, List.prod_append]; ring

theorem prodTerms_coef {ε : ℝ} (hε : 0 ≤ ε) : ∀ Γ : List (ZMod L × ℕ),
    ∀ t ∈ prodTerms (Γ.map (fun γ => shapesF ε γ.2 γ.1 γ.2)), 0 ≤ t.1
  | [], t, ht => by simp [prodTerms] at ht; rw [ht]; norm_num
  | γ :: Γ, t, ht => by
      simp only [List.map_cons, prodTerms, List.mem_flatMap, List.mem_map] at ht
      obtain ⟨a, ha, u, hu, rfl⟩ := ht
      exact mul_nonneg (coef_nonneg hε _ _ _ a ha) (prodTerms_coef hε Γ u hu)

/-- The parents of a term of a product over pairwise disjoint arcs of length < L start at distinct sites, each
inside one of the arcs. -/
theorem prodTerms_parents (ε : ℝ) : ∀ Γ : List (ZMod L × ℕ), (∀ γ ∈ Γ, γ.2 < L) →
    Γ.Pairwise disj →
    ∀ t ∈ prodTerms (Γ.map (fun γ => shapesF ε γ.2 γ.1 γ.2)),
      (∀ q ∈ t.2, ∃ γ ∈ Γ, ∃ k : ℕ, k < γ.2 ∧ q.1 = γ.1 + (k : ZMod L)) ∧ (t.2.map Prod.fst).Nodup
  | [], _, _, t, ht => by simp [prodTerms] at ht; rw [ht]; simp
  | γ :: Γ, hL, hP, t, ht => by
      simp only [List.map_cons, prodTerms, List.mem_flatMap, List.mem_map] at ht
      obtain ⟨a, ha, u, hu, rfl⟩ := ht
      obtain ⟨ha1, ha2⟩ := parents_spec ε γ.2 γ.1 γ.2 (hL γ List.mem_cons_self) a ha
      have hP' := List.pairwise_cons.mp hP
      obtain ⟨hu1, hu2⟩ := prodTerms_parents ε Γ (fun γ' h => hL γ' (List.mem_cons_of_mem _ h)) hP'.2 u hu
      refine ⟨fun q hq => ?_, ?_⟩
      · simp only [List.mem_append] at hq
        rcases hq with hq | hq
        · obtain ⟨k, hk, he⟩ := ha1 q hq; exact ⟨γ, List.mem_cons_self, k, hk, he⟩
        · obtain ⟨γ', hγ', k, hk, he⟩ := hu1 q hq
          exact ⟨γ', List.mem_cons_of_mem _ hγ', k, hk, he⟩
      · simp only [List.map_append]
        refine List.nodup_append.mpr ⟨ha2, hu2, ?_⟩
        intro q₁ hq₁ q₂ hq₂ he
        simp only [List.mem_map] at hq₁ hq₂
        obtain ⟨q, hq, rfl⟩ := hq₁
        obtain ⟨q', hq', rfl⟩ := hq₂
        obtain ⟨k, hk, hke⟩ := ha1 q hq
        obtain ⟨γ', hγ', k', hk', hke'⟩ := hu1 q' hq'
        exact hP'.1 γ' hγ' k hk k' hk' (by rw [← hke, ← hke', he])

end Ring

/-! ### The chain: one generation, then induction over time -/

theorem ind_and (p q : Prop) : ind p * ind q = ind (p ∧ q) := by
  unfold ind; by_cases hp : p <;> by_cases hq : q <;> simp [hp, hq]

theorem prod_ind {α : Type*} (p : α → Prop) : ∀ Γ : List α,
    (Γ.map (fun γ => ind (p γ))).prod = ind (∀ γ ∈ Γ, p γ)
  | [] => by simp [ind_pos]
  | γ :: Γ => by
      rw [List.map_cons, List.prod_cons, prod_ind p Γ, ind_and]
      congr 1; simp

section Chain
variable {σ : Type*} [Fintype σ] [DecidableEq σ] (live : σ → ZMod L → Bool)

/-- The sites of the arc γ that are outside `inE y`. -/
noncomputable def Sγ (y : σ) (γ : ZMod L × ℕ) : Finset (ZMod L) := by
  classical
  exact ((range γ.2).filter (fun k : ℕ => ¬ inE live y (γ.1 + (k : ZMod L)))).image
    (fun k : ℕ => γ.1 + (k : ZMod L))

noncomputable def SΓ (y : σ) : List (ZMod L × ℕ) → Finset (ZMod L)
  | [] => ∅
  | γ :: Γ => by classical exact Sγ live y γ ∪ SΓ y Γ

theorem mem_SΓ {y : σ} {i : ZMod L} : ∀ {Γ : List (ZMod L × ℕ)}, i ∈ SΓ live y Γ →
    ∃ γ ∈ Γ, ∃ k : ℕ, k < γ.2 ∧ i = γ.1 + (k : ZMod L) ∧ ¬ inE live y i
  | [], h => by simp [SΓ] at h
  | γ :: Γ, h => by
      classical
      simp only [SΓ, Finset.mem_union] at h
      rcases h with h | h
      · simp only [Sγ, Finset.mem_image, Finset.mem_filter, Finset.mem_range] at h
        obtain ⟨k, ⟨hk, hE⟩, rfl⟩ := h
        exact ⟨γ, List.mem_cons_self, k, hk, rfl, hE⟩
      · obtain ⟨γ', h', k, hk, he, hE⟩ := mem_SΓ h
        exact ⟨γ', List.mem_cons_of_mem _ h', k, hk, he, hE⟩

theorem card_Sγ (y : σ) (γ : ZMod L × ℕ) (hγ : γ.2 < L) : (Sγ live y γ).card = cnt live y γ.1 γ.2 := by
  classical
  unfold Sγ cnt
  rw [card_image_of_injOn, card_filter]
  · refine sum_congr rfl fun k _ => by split_ifs <;> simp_all
  · intro k hk k' hk' he
    simp only [coe_filter, Set.mem_setOf_eq, mem_range] at hk hk'
    have : ((k : ℕ) : ZMod L) = ((k' : ℕ) : ZMod L) := by simpa using he
    rw [ZMod.natCast_eq_natCast_iff', Nat.mod_eq_of_lt (by omega), Nat.mod_eq_of_lt (by omega)] at this
    exact this

theorem card_SΓ (y : σ) : ∀ Γ : List (ZMod L × ℕ), (∀ γ ∈ Γ, γ.2 < L) → Γ.Pairwise disj →
    (SΓ live y Γ).card = (Γ.map (fun γ => cnt live y γ.1 γ.2)).sum
  | [], _, _ => by simp [SΓ]
  | γ :: Γ, hL, hP => by
      classical
      have hP' := List.pairwise_cons.mp hP
      simp only [SΓ, List.map_cons, List.sum_cons]
      rw [card_union_of_disjoint, card_Sγ live y γ (hL γ List.mem_cons_self),
        card_SΓ y Γ (fun γ' h => hL γ' (List.mem_cons_of_mem _ h)) hP'.2]
      rw [Finset.disjoint_left]
      intro i hi hi'
      simp only [Sγ, Finset.mem_image, Finset.mem_filter, Finset.mem_range] at hi
      obtain ⟨k, ⟨hk, -⟩, rfl⟩ := hi
      obtain ⟨γ', hγ', k', hk', he, -⟩ := mem_SΓ live hi'
      exact hP'.1 γ' hγ' k hk k' hk' he

variable (P : Matrix σ σ ℝ)

/-- **One generation from a fixed state y.** For pairwise disjoint arcs of length < L: the probability that all
of them are maximal gaps next is at most the product of their shape sums in y. -/
theorem one_step {ε : ℝ} (hε : 0 ≤ ε) (hε1 : ε ≤ 1) (hP0 : ∀ x y, 0 ≤ P x y)
    (hD : ∀ y x, P y x ≠ 0 → ∀ i, inE live y i → dry live x i)
    (hH : ∀ y (S : Finset (ZMod L)), (∀ i ∈ S, ¬ inE live y i) →
      ∑ x, P y x * ind (∀ i ∈ S, dry live x i) ≤ ε ^ S.card)
    (y : σ) (Γ : List (ZMod L × ℕ)) (hlen : ∀ γ ∈ Γ, γ.2 < L) (hdisj : Γ.Pairwise disj) :
    ∑ x, P y x * (Γ.map (fun γ => ind (maxgap live x γ.1 γ.2))).prod ≤
      (Γ.map (fun γ => evalS live y (shapesF ε γ.2 γ.1 γ.2))).prod := by
  have hR : 0 ≤ (Γ.map (fun γ => evalS live y (shapesF ε γ.2 γ.1 γ.2))).prod :=
    List.prod_nonneg fun a ha => by
      simp only [List.mem_map] at ha; obtain ⟨γ, _, rfl⟩ := ha; exact evalS_nonneg live hε y _ _ _
  by_cases hposs : ∃ x, P y x ≠ 0 ∧ ∀ γ ∈ Γ, maxgap live x γ.1 γ.2
  · obtain ⟨x₁, hx₁, hall⟩ := hposs
    have hbd : ∀ γ ∈ Γ, ¬ inE live y (γ.1 - 1) ∧ ¬ inE live y (γ.1 + γ.2) := fun γ hγ =>
      ⟨fun h => (hall γ hγ).2.2.2.1 (hD y x₁ hx₁ _ h), fun h => (hall γ hγ).2.2.2.2 (hD y x₁ hx₁ _ h)⟩
    set S := SΓ live y Γ
    have h1 : ∑ x, P y x * (Γ.map (fun γ => ind (maxgap live x γ.1 γ.2))).prod ≤
        ∑ x, P y x * ind (∀ i ∈ S, dry live x i) := by
      refine sum_le_sum fun x _ => mul_le_mul_of_nonneg_left ?_ (hP0 y x)
      rw [prod_ind]
      by_cases hm : ∀ γ ∈ Γ, maxgap live x γ.1 γ.2
      · rw [ind_pos hm, ind_pos]
        intro i hi
        obtain ⟨γ, hγ, k, hk, rfl, -⟩ := mem_SΓ live hi
        exact (hm γ hγ).2.2.1 k hk
      · rw [ind_neg hm]; exact ind_nonneg _
    have h2 := hH y S (fun i hi => by obtain ⟨_, _, _, _, _, h⟩ := mem_SΓ live hi; exact h)
    rw [card_SΓ live y Γ hlen hdisj] at h2
    refine h1.trans (h2.trans ?_)
    clear h1 h2 hall hx₁ hR
    induction Γ with
    | nil => simp
    | cons γ Γ ih =>
      have hP' := List.pairwise_cons.mp hdisj
      simp only [List.map_cons, List.sum_cons, List.prod_cons, pow_add]
      refine mul_le_mul (pal live hε y γ.2 γ.1 γ.2 le_rfl (hlen γ List.mem_cons_self)
          (hbd γ List.mem_cons_self).1 (hbd γ List.mem_cons_self).2)
        (ih (fun γ' h => hlen γ' (List.mem_cons_of_mem _ h)) hP'.2
          (fun γ' h => hbd γ' (List.mem_cons_of_mem _ h)))
        (pow_nonneg hε _) (evalS_nonneg live hε y _ _ _)
  · push Not at hposs
    refine le_trans (le_of_eq (sum_eq_zero fun x _ => ?_)) hR
    by_cases hx : P y x = 0
    · rw [hx, zero_mul]
    · obtain ⟨γ, hγ, hn⟩ := hposs x hx
      rw [prod_ind, ind_neg (fun h => hn (h γ hγ)), mul_zero]

/-- The induction hypothesis: under π, a list of distinct arcs are all maximal gaps with probability at most the
product of their weights. -/
def Bound (π : σ → ℝ) (W : ℕ → ℝ) : Prop :=
  ∀ Γ : List (ZMod L × ℕ), Γ.Nodup →
    ∑ y, π y * (Γ.map (fun γ => ind (maxgap live y γ.1 γ.2))).prod ≤ (Γ.map (fun γ => W γ.2)).prod

theorem sum_list_comm (π : σ → ℝ) (g : σ → Term L → ℝ) : ∀ ts : List (Term L),
    ∑ y, π y * (ts.map (g y)).sum = (ts.map (fun t => ∑ y, π y * g y t)).sum
  | [] => by simp
  | t :: ts => by
      simp only [List.map_cons, List.sum_cons, mul_add, sum_add_distrib]
      rw [sum_list_comm π g ts]

/-- Applying the induction hypothesis term by term. -/
theorem expect_le {π : σ → ℝ} {W : ℕ → ℝ} (hπ : Bound live π W) (ts : List (Term L))
    (hc : ∀ t ∈ ts, 0 ≤ t.1) (hpar : ∀ t ∈ ts, (t.2.map Prod.fst).Nodup) :
    ∑ y, π y * evalS live y ts ≤ bndS W ts := by
  unfold evalS
  rw [sum_list_comm, bndS]
  refine List.sum_le_sum fun t ht => ?_
  simp only [evalT, bndT]
  have hnd : (t.2.map (fun q => (q.1 - 1, q.2 + 2))).Nodup := by
    refine List.Nodup.map (fun q q' he => ?_) (List.Nodup.of_map _ (hpar t ht))
    simp only [Prod.mk.injEq, sub_left_inj, Nat.add_right_cancel_iff] at he
    exact Prod.ext he.1 he.2
  have := hπ _ hnd
  simp only [List.map_map, Function.comp_def] at this
  calc ∑ y, π y * (t.1 * (t.2.map (fun q => ind (maxgap live y (q.1 - 1) (q.2 + 2)))).prod)
      = t.1 * ∑ y, π y * (t.2.map (fun q => ind (maxgap live y (q.1 - 1) (q.2 + 2)))).prod := by
        rw [mul_sum]; refine sum_congr rfl fun y _ => by ring
    _ ≤ t.1 * (t.2.map (fun q => W (q.2 + 2))).prod := mul_le_mul_of_nonneg_left this (hc t ht)

theorem pow_entry_nonneg (hP0 : ∀ x y, 0 ≤ P x y) : ∀ s x y, 0 ≤ (P ^ s) x y
  | 0, x, y => by rw [pow_zero, Matrix.one_apply]; split <;> norm_num
  | s + 1, x, y => by
      rw [pow_succ, Matrix.mul_apply]
      exact sum_nonneg fun z _ => mul_nonneg (pow_entry_nonneg hP0 s x z) (hP0 z y)

/-- **The Peierls bound for families of gaps, at every time** (the paper's Lemma 2, Lemma 3 below the root and the
weights W_d, as an induction over time): from a state x₀ with every site alive, for every s and every list Γ of
distinct arcs, P(every arc of Γ is a maximal gap at time s) ≤ Π_{γ ∈ Γ} W_s(|γ|). -/
theorem bound_all {ε : ℝ} (hε : 0 ≤ ε) (hε1 : ε ≤ 1) (hP0 : ∀ x y, 0 ≤ P x y)
    (hD : ∀ y x, P y x ≠ 0 → ∀ i, inE live y i → dry live x i)
    (hH : ∀ y (S : Finset (ZMod L)), (∀ i ∈ S, ¬ inE live y i) →
      ∑ x, P y x * ind (∀ i ∈ S, dry live x i) ≤ ε ^ S.card)
    (x₀ : σ) (hx₀ : ∀ i, live x₀ i = true) : ∀ s, Bound live (fun y => (P ^ s) x₀ y) (Wseq ε s)
  | 0 => by
      intro Γ _
      simp only [pow_zero, Matrix.one_apply]
      rw [sum_eq_single x₀ (fun y _ hy => by simp [Ne.symm hy]) (by simp), if_pos rfl, one_mul]
      cases Γ with
      | nil => simp
      | cons γ Γ =>
        rw [List.map_cons, List.prod_cons, ind_neg]
        · simp [Wseq]
        · intro h
          have := h.2.2.1 0 h.1
          simp [dry, hx₀] at this
  | s + 1 => by
      intro Γ hnd
      have ih := bound_all hε hε1 hP0 hD hH x₀ hx₀ s
      have hR : 0 ≤ (Γ.map (fun γ => Wseq ε (s + 1) γ.2)).prod :=
        List.prod_nonneg fun a ha => by
          simp only [List.mem_map] at ha; obtain ⟨γ, _, rfl⟩ := ha; exact Wseq_nonneg hε _ _
      have hexp : ∑ x, (P ^ (s + 1)) x₀ x * (Γ.map (fun γ => ind (maxgap live x γ.1 γ.2))).prod =
          ∑ y, (P ^ s) x₀ y * ∑ x, P y x * (Γ.map (fun γ => ind (maxgap live x γ.1 γ.2))).prod := by
        simp only [pow_succ, Matrix.mul_apply, sum_mul, mul_sum]
        rw [sum_comm]
        refine sum_congr rfl fun y _ => sum_congr rfl fun x _ => by ring
      show ∑ x, (P ^ (s + 1)) x₀ x * (Γ.map (fun γ => ind (maxgap live x γ.1 γ.2))).prod ≤ _
      by_cases hgood : (∀ γ ∈ Γ, γ.2 < L) ∧ Γ.Pairwise disj
      · rw [hexp]
        calc ∑ y, (P ^ s) x₀ y * ∑ x, P y x * (Γ.map (fun γ => ind (maxgap live x γ.1 γ.2))).prod
            ≤ ∑ y, (P ^ s) x₀ y * evalS live y (prodTerms (Γ.map (fun γ => shapesF ε γ.2 γ.1 γ.2))) := by
              refine sum_le_sum fun y _ => mul_le_mul_of_nonneg_left ?_ (pow_entry_nonneg P hP0 s x₀ y)
              rw [evalS_prodTerms, List.map_map]
              exact one_step live P hε hε1 hP0 hD hH y Γ hgood.1 hgood.2
          _ ≤ bndS (Wseq ε s) (prodTerms (Γ.map (fun γ => shapesF ε γ.2 γ.1 γ.2))) :=
              expect_le live ih _ (prodTerms_coef hε Γ)
                (fun t ht => (prodTerms_parents ε Γ hgood.1 hgood.2 t ht).2)
          _ = (Γ.map (fun γ => Wseq ε (s + 1) γ.2)).prod := by
              rw [bndS_prodTerms, List.map_map]
              congr 1; refine List.map_congr_left fun γ _ => ?_
              simp only [Function.comp_apply, bndS_shapes, Wseq]
      · refine le_trans (le_of_eq (sum_eq_zero fun x _ => ?_)) hR
        rw [prod_ind, ind_neg, mul_zero]
        intro hall
        apply hgood
        refine ⟨fun γ hγ => (hall γ hγ).2.1, ?_⟩
        refine List.Pairwise.imp_of_mem ?_ (List.nodup_iff_pairwise_ne.mp hnd)
        intro γ γ' hγ hγ' hne k hk k' hk' he
        obtain ⟨h1, h2⟩ := maxgap_overlap live (hall γ hγ) (hall γ' hγ') hk hk' he
        exact hne (Prod.ext h1 h2)

end Chain

/-! ### The root: the step at which every site dies -/

theorem sum_zmod_shift {M : Type*} [AddCommMonoid M] (g : ZMod L → M) (b : ZMod L) : ∑ i, g i = ∑ k ∈ range L, g (b + k) := by
  symm
  refine Finset.sum_nbij' (fun k => b + (k : ZMod L)) (fun i => (i - b).val) (by simp) (fun i _ => by
      simpa using ZMod.val_lt (i - b)) (fun k hk => ?_) (fun i _ => by simp) (fun k _ => rfl)
  simp only [add_sub_cancel_left, ZMod.val_natCast]
  exact Nat.mod_eq_of_lt (mem_range.mp hk)

section Root
variable {σ : Type*} [Fintype σ] [DecidableEq σ] (live : σ → ZMod L → Bool) (P : Matrix σ σ ℝ)

/-- **The root.** From a state y with a live site, the probability that every site is dead next is at most
ε · Σ_b (the shape sum of the L - 1 sites after b): cut the ring at a site outside `inE y`. -/
theorem root_le {ε : ℝ} (hε : 0 ≤ ε) (hP0 : ∀ x y, 0 ≤ P x y)
    (hH : ∀ y (S : Finset (ZMod L)), (∀ i ∈ S, ¬ inE live y i) →
      ∑ x, P y x * ind (∀ i ∈ S, dry live x i) ≤ ε ^ S.card)
    (y : σ) (hy : ∃ i, live y i = true) :
    ∑ x, P y x * ind (∀ i, dry live x i) ≤
      ε * ∑ b : ZMod L, evalS live y (shapesF ε (L - 1) (b + 1) (L - 1)) := by
  classical
  obtain ⟨b, hb⟩ := hy
  have hbE : ¬ inE live y b := fun h => by have := h.2.1; simp [dry, hb] at this
  set S := univ.filter (fun i => ¬ inE live y i)
  have h1 : ∑ x, P y x * ind (∀ i, dry live x i) ≤ ∑ x, P y x * ind (∀ i ∈ S, dry live x i) := by
    refine sum_le_sum fun x _ => mul_le_mul_of_nonneg_left ?_ (hP0 y x)
    by_cases h : ∀ i, dry live x i
    · rw [ind_pos h, ind_pos (fun i _ => h i)]
    · rw [ind_neg h]; exact ind_nonneg _
  have h2 := hH y S (fun i hi => (mem_filter.mp hi).2)
  have hcard : S.card = 1 + cnt live y (b + 1) (L - 1) := by
    have hr : range L = range (1 + (L - 1)) := by congr 1; have := NeZero.one_le (n := L); omega
    rw [card_filter, sum_zmod_shift _ b, hr, sum_range_add]
    congr 1
    · simp [hbE]
    · unfold cnt
      refine sum_congr rfl fun k _ => ?_
      rw [show b + ((1 + k : ℕ) : ZMod L) = b + 1 + (k : ZMod L) by push_cast; ring]
      split_ifs <;> simp_all
  rw [hcard, pow_add, pow_one] at h2
  refine h1.trans (h2.trans (mul_le_mul_of_nonneg_left ?_ hε))
  refine le_trans ?_ (single_le_sum (fun b' _ => evalS_nonneg live hε y _ _ _) (mem_univ b))
  refine pal live hε y (L - 1) (b + 1) (L - 1) le_rfl (Nat.sub_lt (NeZero.pos L) one_pos) (by simpa using hbE) ?_
  rw [Nat.cast_sub NeZero.one_le, ZMod.natCast_self]; simpa using hbE

/-- **The Peierls bound at every generation** (Proposition 2 of the paper, with the root cut at a site outside
`inE`): from x₀ with every site alive, P(alive at t, dead at t + 1) ≤ ε · L · W_{t+1}(L - 1). -/
theorem death_le {ε : ℝ} (hε : 0 ≤ ε) (hε1 : ε ≤ 1) (hP0 : ∀ x y, 0 ≤ P x y)
    (hD : ∀ y x, P y x ≠ 0 → ∀ i, inE live y i → dry live x i)
    (hH : ∀ y (S : Finset (ZMod L)), (∀ i ∈ S, ¬ inE live y i) →
      ∑ x, P y x * ind (∀ i ∈ S, dry live x i) ≤ ε ^ S.card)
    (x₀ : σ) (hx₀ : ∀ i, live x₀ i = true) (t : ℕ) :
    ∑ y, (P ^ t) x₀ y * (ind (∃ i, live y i = true) * ∑ x, P y x * ind (∀ i, dry live x i)) ≤
      ε * L * Wseq ε (t + 1) (L - 1) := by
  have ih := bound_all live P hε hε1 hP0 hD hH x₀ hx₀ t
  calc ∑ y, (P ^ t) x₀ y * (ind (∃ i, live y i = true) * ∑ x, P y x * ind (∀ i, dry live x i))
      ≤ ∑ y, (P ^ t) x₀ y * (ε * ∑ b : ZMod L, evalS live y (shapesF ε (L - 1) (b + 1) (L - 1))) := by
        refine sum_le_sum fun y _ => mul_le_mul_of_nonneg_left ?_ (pow_entry_nonneg P hP0 t x₀ y)
        by_cases hy : ∃ i, live y i = true
        · rw [ind_pos hy, one_mul]; exact root_le live P hε hP0 hH y hy
        · rw [ind_neg hy, zero_mul]
          exact mul_nonneg hε (sum_nonneg fun b _ => evalS_nonneg live hε y _ _ _)
    _ = ε * ∑ b : ZMod L, ∑ y, (P ^ t) x₀ y * evalS live y (shapesF ε (L - 1) (b + 1) (L - 1)) := by
        simp only [mul_sum]
        rw [sum_comm]
        exact sum_congr rfl fun b _ => sum_congr rfl fun y _ => by ring
    _ ≤ ε * ∑ b : ZMod L, Tf ε (Wseq ε t) (L - 1) (L - 1) := by
        refine mul_le_mul_of_nonneg_left (sum_le_sum fun b _ => ?_) hε
        rw [← bndS_shapes ε (Wseq ε t) (L - 1) (b + 1) (L - 1)]
        exact expect_le live ih _ (coef_nonneg hε _ _ _)
          (fun t ht => (parents_spec ε (L - 1) (b + 1) (L - 1) (Nat.sub_lt (NeZero.pos L) one_pos) t ht).2)
    _ = ε * L * Wseq ε (t + 1) (L - 1) := by
        rw [sum_const, card_univ, ZMod.card, nsmul_eq_mul, Wseq]; ring

end Root

/-! ### The weights: a certificate bounds their generating function (Lemma 4 of the paper) -/

theorem Tf_fuel (ε : ℝ) (W : ℕ → ℝ) : ∀ f f' n, n ≤ f → n ≤ f' → Tf ε W f n = Tf ε W f' n
  | _, _, 0, _, _ => by simp [Tf]
  | 0, _, _ + 1, h, _ => by omega
  | _, 0, _ + 1, _, h => by omega
  | f + 1, f' + 1, n + 1, h, h' => by
      simp only [Tf]
      rw [Tf_fuel ε W f f' n (by omega) (by omega)]
      congr 1
      refine sum_congr rfl fun i hi => ?_
      rw [Tf_fuel ε W f f' _ (by omega) (by omega)]

/-- The recursion of T(n) = Tf W n n, with the fuel removed. -/
theorem T_succ (ε : ℝ) (W : ℕ → ℝ) (n : ℕ) :
    Tf ε W (n + 1) (n + 1) = ε * Tf ε W n n + ∑ i ∈ range (n + 1),
      ε ^ min (n - i) 3 * W (i + 1 + 2) * Tf ε W (n - i - min (n - i) 3) (n - i - min (n - i) 3) := by
  simp only [Tf]
  congr 1
  refine sum_congr rfl fun i _ => ?_
  rw [Tf_fuel ε W n _ _ (by omega) le_rfl]

/-- **Lemma 4 (certificate).** If u = εz < 1, Q = f/z², 1 - u - Q u³ > 0 and
(1 + Q(1 + u + u²))/(1 - u - Q u³) ≤ 1 + f, then Σ_{1 ≤ m ≤ N} W_s(m) z^m ≤ f for every s and N. -/
theorem Wseq_gf {ε z f : ℝ} (hε : 0 ≤ ε) (hz : 0 < z) (hf : 0 ≤ f)
    (hden : 0 < 1 - ε * z - f / z ^ 2 * (ε * z) ^ 3)
    (hcert : 1 + f / z ^ 2 * (1 + ε * z + (ε * z) ^ 2) ≤ (1 + f) * (1 - ε * z - f / z ^ 2 * (ε * z) ^ 3)) :
    ∀ s N, ∑ m ∈ range N, Wseq ε s (m + 1) * z ^ (m + 1) ≤ f
  | 0, N => by simp [Wseq, hf]
  | s + 1, N => by
      set W := Wseq ε s
      have hW : ∀ m, 0 ≤ W m := Wseq_nonneg hε s
      have hG := Wseq_gf hε hz hf hden hcert s
      set u := ε * z
      set Q := f / z ^ 2
      have hu : 0 ≤ u := mul_nonneg hε hz.le
      have hQ : 0 ≤ Q := div_nonneg hf (by positivity)
      set T : ℕ → ℝ := fun n => Tf ε W n n
      have hT : ∀ n, 0 ≤ T n := fun n => Tf_nonneg hε hW n n
      have hT0 : T 0 = 1 := by simp [T, Tf]
      set a : ℕ → ℝ := fun i => W (i + 1 + 2) * z ^ (i + 1)
      set b : ℕ → ℝ := fun r => u ^ min r 3 * (z ^ (r - min r 3) * T (r - min r 3))
      have ha : ∀ i, 0 ≤ a i := fun i => mul_nonneg (hW _) (by positivity)
      have hb : ∀ r, 0 ≤ b r := fun r => mul_nonneg (pow_nonneg hu _) (mul_nonneg (by positivity) (hT _))
      -- the recursion, multiplied by z^(n+1)
      have hrec : ∀ n, T (n + 1) * z ^ (n + 1) =
          u * (T n * z ^ n) + ∑ i ∈ range (n + 1), a i * b (n - i) := by
        intro n
        simp only [T, T_succ, add_mul, sum_mul]
        congr 1
        · simp only [u]; ring
        · refine sum_congr rfl fun i hi => ?_
          have hi' : i ≤ n := Nat.lt_succ_iff.mp (mem_range.mp hi)
          simp only [a, b, u]
          have e : n + 1 = (i + 1) + min (n - i) 3 + (n - i - min (n - i) 3) := by omega
          rw [e, pow_add, pow_add, mul_pow]
          ring
      set Pn : ℕ → ℝ := fun N => ∑ n ∈ range N, T n * z ^ n
      have hPmono : ∀ N, Pn N ≤ Pn (N + 1) := fun N => by
        simp only [Pn, sum_range_succ]; exact le_add_of_nonneg_right (mul_nonneg (hT _) (by positivity))
      have hA : ∀ N, ∑ i ∈ range N, a i ≤ Q := by
        intro N
        have := hG (N + 2)
        rw [show N + 2 = 2 + N by ring, sum_range_add] at this
        have h2 : 0 ≤ ∑ m ∈ range 2, W (m + 1) * z ^ (m + 1) :=
          sum_nonneg fun m _ => mul_nonneg (hW _) (by positivity)
        have h3 : ∑ i ∈ range N, a i = (∑ k ∈ range N, W (2 + k + 1) * z ^ (2 + k + 1)) / z ^ 2 := by
          rw [sum_div]; refine sum_congr rfl fun k _ => ?_
          simp only [a]; field_simp; ring_nf
        rw [h3]; simp only [Q]
        exact div_le_div_of_nonneg_right (by linarith) (by positivity)
      have hB : ∀ N, ∑ r ∈ range N, b r ≤ 1 + u + u ^ 2 + u ^ 3 * Pn N := by
        intro N
        have hle : ∑ r ∈ range N, b r ≤ ∑ r ∈ range (3 + N), b r :=
          sum_le_sum_of_subset_of_nonneg (range_subset_range.mpr (by omega)) (fun r _ _ => hb r)
        refine hle.trans (le_of_eq ?_)
        rw [sum_range_add]
        simp only [Pn, mul_sum]
        congr 1
        · simp [sum_range_succ, b, hT0]
        · refine sum_congr rfl fun k _ => ?_
          simp only [b, show min (3 + k) 3 = 3 by omega, show 3 + k - 3 = k by omega]; ring
      have hstep : ∀ N, Pn (N + 1) ≤ 1 + u * Pn N + Q * (1 + u + u ^ 2 + u ^ 3 * Pn N) := by
        intro N
        simp only [Pn]
        rw [sum_range_succ', hT0, pow_zero, mul_one]
        simp only [hrec, sum_add_distrib, ← mul_sum]
        have hC : ∑ n ∈ range N, ∑ i ∈ range (n + 1), a i * b (n - i) ≤
            (∑ i ∈ range N, a i) * (∑ r ∈ range N, b r) := by
          have hflip := sum_range_diag_flip N (fun i j => a i * b j)
          simp only at hflip
          rw [hflip, sum_mul]
          refine sum_le_sum fun i hi => ?_
          rw [← mul_sum]
          exact mul_le_mul_of_nonneg_left
            (sum_le_sum_of_subset_of_nonneg (range_subset_range.mpr (by omega)) (fun r _ _ => hb r)) (ha i)
        have hAB := mul_le_mul (hA N) (hB N) (sum_nonneg fun r _ => hb r) hQ
        simp only [Pn] at hAB
        linarith
      have hPN : ∀ N, Pn (N + 1) ≤ 1 + f := by
        intro N
        have h1 := hstep N
        have h2 := hPmono N
        have hP0 : 0 ≤ Pn N := sum_nonneg fun n _ => mul_nonneg (hT _) (by positivity)
        have h3 : Pn (N + 1) * (1 - u - Q * u ^ 3) ≤ 1 + Q * (1 + u + u ^ 2) := by
          nlinarith [mul_le_mul_of_nonneg_left h2 (add_nonneg hu (mul_nonneg hQ (pow_nonneg hu 3)))]
        have h4 : Pn (N + 1) * (1 - u - Q * u ^ 3) ≤ (1 + f) * (1 - u - Q * u ^ 3) := h3.trans hcert
        exact le_of_mul_le_mul_right h4 hden
      have := hPN N
      simp only [Pn] at this
      rw [sum_range_succ', hT0, pow_zero, mul_one] at this
      show ∑ m ∈ range N, Tf ε W (m + 1) (m + 1) * z ^ (m + 1) ≤ f
      linarith

/-- **The weight of the fatal gap**: W_s(m) ≤ f z^{-m} for 1 ≤ m. -/
theorem Wseq_le {ε z f : ℝ} (hε : 0 ≤ ε) (hz : 0 < z) (hf : 0 ≤ f)
    (hden : 0 < 1 - ε * z - f / z ^ 2 * (ε * z) ^ 3)
    (hcert : 1 + f / z ^ 2 * (1 + ε * z + (ε * z) ^ 2) ≤ (1 + f) * (1 - ε * z - f / z ^ 2 * (ε * z) ^ 3))
    (s m : ℕ) : Wseq ε s (m + 1) * z ^ (m + 1) ≤ f := by
  have := Wseq_gf hε hz hf hden hcert s (m + 1)
  refine le_trans ?_ this
  exact single_le_sum (f := fun k => Wseq ε s (k + 1) * z ^ (k + 1))
    (fun k _ => mul_nonneg (Wseq_nonneg hε s _) (by positivity)) (mem_range.mpr (Nat.lt_succ_self m))

end Peierls
end RowLife
end Gump
