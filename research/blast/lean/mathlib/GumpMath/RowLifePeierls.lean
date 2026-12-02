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

end Peierls
end RowLife
end Gump
