/-
The root of the Peierls bound with the paper's constant (`research/blast/b2free/PROOF.md`, Lemma 3 at the root and
Proposition 2 with Corollary 3: δ₁ ≤ (2ε)^L (1 + L/4)).

`RowLifePeierls.root_le` cuts the ring at any site outside `inE y`, which costs a factor of order L. Here the ring is
read from the start a of a run of `inE y` (a parent interior, as in the paper): its parent is a maximal gap of y,
the three sites after the run and the three sites before a are outside `inE y` (own sites), and what lies between
is a segment with both neighbours outside `inE y` (`pal`). So
  P(all dead next) ≤ ε^L + Σ_a Σ_{ℓ ≤ L - 3} [parent (a, ℓ) is a maximal gap] · ε^6 · (shape sum of the L − ℓ − 6
                     sites between), or ε^(L − ℓ) when fewer than six sites are left   (`root2_le`)
and with the certificate (z, f): P(T = t + 1) ≤ ε^L + L·z^(−L)·(f/z²)·max(u³, u⁶(1 + f))   (`death2_le`,
`death2_gf`). At (1/(2ε), 5) this is at most (2ε)^L·(2^(−L) + L/10) ≤ (2ε)^L (1 + L/4).
-/
import GumpMath.RowLifePeierls

set_option linter.unusedSectionVars false

namespace Gump
namespace RowLife
namespace Peierls
open Finset

variable {L : ℕ} [NeZero L]

/-- The terms of the ring read from a parent interior of i + 1 sites starting at a: the parent, three own sites,
the shapes of the L − i − 7 sites between, three own sites (or, when fewer than six sites are left after the
parent, all of them own). -/
def rootTerms (ε : ℝ) (a : ZMod L) (i : ℕ) : List (Term L) :=
  if 6 ≤ L - i - 1 then
    (shapesF ε (L - i - 7) (a + ((i + 4 : ℕ) : ZMod L)) (L - i - 7)).map (fun t => (ε ^ 6 * t.1, (a, i + 1) :: t.2))
  else [(ε ^ (L - i - 1), [(a, i + 1)])]

section Ring
variable {σ : Type*} (live : σ → ZMod L → Bool)

theorem own_after (y : σ) (p : ZMod L) (hr : ¬ inE live y p) (hlive : ¬ dry live y (p + 1)) :
    ∀ k : ℕ, k < 3 → ¬ inE live y (p + (k : ZMod L)) := by
  intro k hk
  interval_cases k
  · simpa using hr
  · intro h; exact hlive (by simpa using h.2.1)
  · intro h; apply hlive
    have := h.1
    rwa [show p + ((2 : ℕ) : ZMod L) - 1 = p + 1 by push_cast; ring] at this

theorem own_before (y : σ) (a : ZMod L) (ha : inE live y a) (hl : ¬ inE live y (a - 1)) :
    ∀ k : ℕ, k < 3 → ¬ inE live y (a - 1 - (k : ZMod L)) := by
  have hd2 : ¬ dry live y (a - 1 - 1) := fun h => hl ⟨h, ha.1, by simpa using ha.2.1⟩
  intro k hk
  interval_cases k
  · simpa using hl
  · intro h; exact hd2 (by simpa using h.2.1)
  · intro h; apply hd2
    have := h.2.2
    rwa [show a - 1 - ((2 : ℕ) : ZMod L) + 1 = a - 1 - 1 by push_cast; ring] at this

theorem cnt_all_out (y : σ) (p : ZMod L) (n : ℕ) (h : ∀ k < n, ¬ inE live y (p + k)) : cnt live y p n = n := by
  classical
  unfold cnt
  rw [sum_congr rfl (g := fun _ => 1) (fun k hk => by simp [h k (mem_range.mp hk)])]
  simp

/-- **The root, read from a parent.** From a state with a live site, P(every site dead next) ≤
ε^L + Σ_a Σ_{i < L - 3} (value in y of the terms of the ring read from a parent interior of i + 1 sites at a). -/
theorem root2_le {ε : ℝ} (hε : 0 ≤ ε) (P : σ → σ → ℝ) (hP0 : ∀ x y, 0 ≤ P x y) [Fintype σ]
    (hH : ∀ y (S : Finset (ZMod L)), (∀ i ∈ S, ¬ inE live y i) →
      ∑ x, P y x * ind (∀ i ∈ S, dry live x i) ≤ ε ^ S.card)
    (y : σ) (hy : ∃ i, live y i = true) :
    ∑ x, P y x * ind (∀ i, dry live x i) ≤
      ε ^ L + ∑ a : ZMod L, ∑ i ∈ range (L - 3), evalS live y (rootTerms ε a i) := by
  classical
  obtain ⟨c, hc⟩ := hy
  have hcE : ¬ inE live y c := fun h => by have := h.2.1; simp [dry, hc] at this
  set S := univ.filter (fun i => ¬ inE live y i)
  have h1 : ∑ x, P y x * ind (∀ i, dry live x i) ≤ ∑ x, P y x * ind (∀ i ∈ S, dry live x i) := by
    refine sum_le_sum fun x _ => mul_le_mul_of_nonneg_left ?_ (hP0 y x)
    by_cases h : ∀ i, dry live x i
    · rw [ind_pos h, ind_pos (fun i _ => h i)]
    · rw [ind_neg h]; exact ind_nonneg _
  have h2 := hH y S (fun i hi => (mem_filter.mp hi).2)
  have hsum0 : 0 ≤ ∑ a : ZMod L, ∑ i ∈ range (L - 3), evalS live y (rootTerms ε a i) :=
    sum_nonneg fun a _ => sum_nonneg fun i _ => evalS_nonneg_of live y (fun t ht => by
      unfold rootTerms at ht
      split_ifs at ht
      · simp only [List.mem_map] at ht
        obtain ⟨t', ht', rfl⟩ := ht
        exact mul_nonneg (pow_nonneg hε _) (coef_nonneg hε _ _ _ t' ht')
      · simp only [List.mem_singleton] at ht; rw [ht]; exact pow_nonneg hε _)
  refine h1.trans (h2.trans ?_)
  by_cases hE : ∃ a₀, inE live y a₀
  · obtain ⟨a₀, ha₀⟩ := hE
    -- the start a of the run of `inE` through a₀
    have hex : ∃ k : ℕ, ¬ inE live y (a₀ - k) :=
      ⟨(a₀ - c).val, by rw [ZMod.natCast_zmod_val, sub_sub_cancel]; exact hcE⟩
    set k₀ := Nat.find hex
    have hk₀ : ¬ inE live y (a₀ - k₀) := Nat.find_spec hex
    have hk1 : 1 ≤ k₀ := by
      by_contra h; have h0 : k₀ = 0 := by omega
      rw [h0] at hk₀; simp at hk₀; exact hk₀ ha₀
    set a := a₀ - ((k₀ - 1 : ℕ) : ZMod L)
    have ha : inE live y a := by
      have := Nat.find_min hex (show k₀ - 1 < k₀ by omega); push Not at this; exact this
    have hl : ¬ inE live y (a - 1) := by
      rwa [show a - 1 = a₀ - k₀ by simp only [a]; rw [Nat.cast_sub hk1]; push_cast; ring]
    have hexr : ∃ ℓ : ℕ, ¬ inE live y (a + ℓ) :=
      ⟨L - 1, by rwa [show a + ((L - 1 : ℕ) : ZMod L) = a - 1 by
        rw [Nat.cast_sub NeZero.one_le, ZMod.natCast_self]; ring]⟩
    set ℓ := Nat.find hexr
    have hℓr : ¬ inE live y (a + ℓ) := Nat.find_spec hexr
    have hℓrun : ∀ k < ℓ, inE live y (a + k) := fun k hk => by
      have := Nat.find_min hexr hk; push Not at this; exact this
    have hℓ1 : 1 ≤ ℓ := by
      by_contra h0; have h0' : ℓ = 0 := by omega
      rw [h0'] at hℓr; simp at hℓr; exact hℓr ha
    obtain ⟨hgap, hlive⟩ := run_maxgap live y a ℓ hℓ1 hℓrun hl hℓr
    have hℓL : ℓ + 2 < L := hgap.2.1
    set i := ℓ - 1
    have hiℓ : ℓ = i + 1 := by omega
    have hcard : S.card = cnt live y (a + ℓ) (L - ℓ) := by
      have hr : range L = range (ℓ + (L - ℓ)) := by congr 1; omega
      rw [card_filter, sum_zmod_shift _ a, hr, sum_range_add]
      have h0 : ∑ k ∈ range ℓ, (if ¬ inE live y (a + k) then 1 else 0) = 0 :=
        sum_eq_zero fun k hk => by simp [hℓrun k (mem_range.mp hk)]
      rw [h0, zero_add]
      unfold cnt
      refine sum_congr rfl fun k _ => ?_
      rw [show a + ((ℓ + k : ℕ) : ZMod L) = a + ℓ + k by push_cast; ring]
      split_ifs <;> simp_all
    have hafter := own_after live y (a + ℓ) hℓr hlive
    have hbefore := own_before live y a ha hl
    have hmi : L - i - 1 = L - ℓ := by omega
    have hterm : ε ^ cnt live y (a + ℓ) (L - ℓ) ≤ evalS live y (rootTerms ε a i) := by
      unfold rootTerms
      rw [hmi]
      split_ifs with h6
      · rw [evalS_map_parent, show (a, i + 1).1 - 1 = a - 1 from rfl,
          show (a, i + 1).2 + 2 = ℓ + 2 by simp [hiℓ], ind_pos hgap, mul_one]
        have e : L - ℓ = 3 + ((L - i - 7) + 3) := by omega
        rw [e, cnt_add, cnt_add, cnt_all_out live y _ 3 hafter]
        have hlast : cnt live y (a + ↑ℓ + ((3 : ℕ) : ZMod L) + ((L - i - 7 : ℕ) : ZMod L)) 3 = 3 := by
          refine cnt_all_out live y _ 3 fun k hk => ?_
          have := hbefore (2 - k) (by omega)
          rwa [show a - 1 - ((2 - k : ℕ) : ZMod L) =
              a + ↑ℓ + ((3 : ℕ) : ZMod L) + ((L - i - 7 : ℕ) : ZMod L) + (k : ZMod L) by
            rw [Nat.cast_sub (by omega : k ≤ 2)]
            have : ((L : ℕ) : ZMod L) = 0 := ZMod.natCast_self L
            rw [show ((L - i - 7 : ℕ) : ZMod L) = (L : ZMod L) - (i + 7 : ℕ) by
              rw [← Nat.cast_sub (by omega)]; congr 1 <;> omega]
            rw [this, hiℓ]; push_cast; ring] at this
        rw [hlast, pow_add, pow_add, show ε ^ 3 * (ε ^ cnt live y (a + ↑ℓ + ((3 : ℕ) : ZMod L)) (L - i - 7) *
          ε ^ 3) = ε ^ 6 * ε ^ cnt live y (a + ↑ℓ + ((3 : ℕ) : ZMod L)) (L - i - 7) by ring]
        refine mul_le_mul_of_nonneg_left ?_ (pow_nonneg hε _)
        rw [show a + ((i + 4 : ℕ) : ZMod L) = a + ↑ℓ + ((3 : ℕ) : ZMod L) by rw [hiℓ]; push_cast; ring]
        refine pal live hε y _ _ _ le_rfl (by omega) ?_ ?_
        · have := hafter 2 (by norm_num)
          rwa [show a + ↑ℓ + ((3 : ℕ) : ZMod L) - 1 = a + ↑ℓ + ((2 : ℕ) : ZMod L) by push_cast; ring]
        · have := hbefore 2 (by norm_num)
          rwa [show a - 1 - ((2 : ℕ) : ZMod L) = a + ↑ℓ + ((3 : ℕ) : ZMod L) + ((L - i - 7 : ℕ) : ZMod L) by
            rw [show ((L - i - 7 : ℕ) : ZMod L) = (L : ZMod L) - (i + 7 : ℕ) by
              rw [← Nat.cast_sub (by omega)]; congr 1 <;> omega]
            rw [ZMod.natCast_self, hiℓ]; push_cast; ring] at this
      · simp only [evalS, evalT, List.map_cons, List.map_nil, List.prod_cons, List.prod_nil, List.sum_cons,
          List.sum_nil, add_zero]
        rw [show (a, i + 1).1 - 1 = a - 1 from rfl, show (a, i + 1).2 + 2 = ℓ + 2 by simp [hiℓ], ind_pos hgap,
          mul_one, mul_one, cnt_all_out live y _ _ fun k hk => ?_]
        rcases Nat.lt_or_ge k 3 with hk3 | hk3
        · exact hafter k hk3
        · have := hbefore (L - ℓ - 1 - k) (by omega)
          rwa [show a - 1 - ((L - ℓ - 1 - k : ℕ) : ZMod L) = a + ↑ℓ + ↑k by
            rw [show ((L - ℓ - 1 - k : ℕ) : ZMod L) = (L : ZMod L) - (ℓ + 1 + k : ℕ) by
              rw [← Nat.cast_sub (by omega)]; congr 1 <;> omega]
            rw [ZMod.natCast_self]; push_cast; ring] at this
    rw [hcard]
    refine le_add_of_nonneg_of_le (pow_nonneg hε _) (hterm.trans ?_)
    refine le_trans ?_ (single_le_sum (f := fun a' => ∑ i' ∈ range (L - 3), evalS live y (rootTerms ε a' i'))
      (fun a' _ => sum_nonneg fun i' _ => evalS_nonneg_of live y (fun t ht => by
        unfold rootTerms at ht
        split_ifs at ht
        · simp only [List.mem_map] at ht
          obtain ⟨t', ht', rfl⟩ := ht
          exact mul_nonneg (pow_nonneg hε _) (coef_nonneg hε _ _ _ t' ht')
        · simp only [List.mem_singleton] at ht; rw [ht]; exact pow_nonneg hε _)) (mem_univ a))
    refine single_le_sum (f := fun i' => evalS live y (rootTerms ε a i'))
      (fun i' _ => evalS_nonneg_of live y (fun t ht => by
        unfold rootTerms at ht
        split_ifs at ht
        · simp only [List.mem_map] at ht
          obtain ⟨t', ht', rfl⟩ := ht
          exact mul_nonneg (pow_nonneg hε _) (coef_nonneg hε _ _ _ t' ht')
        · simp only [List.mem_singleton] at ht; rw [ht]; exact pow_nonneg hε _)) (mem_range.mpr (by omega))
  · push Not at hE
    have : S = univ := by ext i; simp [S, hE i]
    rw [this, card_univ, ZMod.card]
    exact le_add_of_le_of_nonneg le_rfl hsum0

end Ring

theorem bndS_map_parent (W : ℕ → ℝ) (c : ℝ) (q : ZMod L × ℕ) (ts : List (Term L)) :
    bndS W (ts.map (fun t => (c * t.1, q :: t.2))) = c * W (q.2 + 2) * bndS W ts := by
  simp only [bndS, List.map_map]
  rw [← List.sum_map_mul_left]
  congr 1
  refine List.map_congr_left fun t _ => ?_
  simp only [Function.comp_apply, bndT, List.map_cons, List.prod_cons]
  ring

/-- The value of the ring's terms read from a parent of interior i + 1. -/
noncomputable def rootW (ε : ℝ) (W : ℕ → ℝ) (L i : ℕ) : ℝ :=
  if 6 ≤ L - i - 1 then ε ^ 6 * Tf ε W (L - i - 7) (L - i - 7) else ε ^ (L - i - 1)

theorem bndS_rootTerms (ε : ℝ) (W : ℕ → ℝ) (a : ZMod L) (i : ℕ) :
    bndS W (rootTerms ε a i) = W (i + 1 + 2) * rootW ε W L i := by
  unfold rootTerms rootW
  split_ifs
  · rw [bndS_map_parent, bndS_shapes]; ring
  · simp [bndS, bndT]; ring

theorem rootTerms_coef {ε : ℝ} (hε : 0 ≤ ε) (a : ZMod L) (i : ℕ) : ∀ t ∈ rootTerms ε a i, 0 ≤ t.1 := by
  intro t ht
  unfold rootTerms at ht
  split_ifs at ht
  · simp only [List.mem_map] at ht
    obtain ⟨t', ht', rfl⟩ := ht
    exact mul_nonneg (pow_nonneg hε _) (coef_nonneg hε _ _ _ t' ht')
  · simp only [List.mem_singleton] at ht; rw [ht]; exact pow_nonneg hε _

theorem rootTerms_parents (ε : ℝ) (a : ZMod L) (i : ℕ) (hi : i < L - 3) :
    ∀ t ∈ rootTerms ε a i, (t.2.map Prod.fst).Nodup := by
  intro t ht
  unfold rootTerms at ht
  split_ifs at ht with h6
  · simp only [List.mem_map] at ht
    obtain ⟨t', ht', rfl⟩ := ht
    obtain ⟨h1, h2⟩ := parents_spec ε _ _ _ (by omega) t' ht'
    simp only [List.map_cons, List.nodup_cons, List.mem_map]
    refine ⟨?_, h2⟩
    rintro ⟨q, hq, he⟩
    obtain ⟨k, hk, hke⟩ := h1 q hq
    rw [hke] at he
    have : (((i + 4 + k : ℕ)) : ZMod L) = ((0 : ℕ) : ZMod L) := by
      have := congrArg (· - a) he; push_cast at this ⊢; simpa [add_assoc] using this
    rw [ZMod.natCast_eq_natCast_iff', Nat.mod_eq_of_lt (by omega : i + 4 + k < L), Nat.zero_mod] at this
    omega
  · simp only [List.mem_singleton] at ht; rw [ht]; simp

section Chain
variable {σ : Type*} [Fintype σ] [DecidableEq σ] (live : σ → ZMod L → Bool) (P : Matrix σ σ ℝ)

theorem pow_row_le {ε : ℝ} (hP0 : ∀ x y, 0 ≤ P x y)
    (hH : ∀ y (S : Finset (ZMod L)), (∀ i ∈ S, ¬ inE live y i) →
      ∑ x, P y x * ind (∀ i ∈ S, dry live x i) ≤ ε ^ S.card) : ∀ t x₀, ∑ y, (P ^ t) x₀ y ≤ 1
  | 0, x₀ => by simp [Matrix.one_apply]
  | t + 1, x₀ => by
      have hrow : ∀ y, ∑ x, P y x ≤ 1 := fun y => by
        have := hH y ∅ (by simp); simpa [ind_pos] using this
      simp only [pow_succ, Matrix.mul_apply]
      rw [sum_comm]
      simp only [← mul_sum]
      calc ∑ y, (P ^ t) x₀ y * ∑ x, P y x ≤ ∑ y, (P ^ t) x₀ y * 1 :=
            sum_le_sum fun y _ => mul_le_mul_of_nonneg_left (hrow y) (pow_entry_nonneg P hP0 t x₀ y)
        _ ≤ 1 := by simpa using pow_row_le hP0 hH t x₀

/-- **The Peierls bound at every generation, with the paper's root**: from x₀ with every site alive,
P(alive at t, dead at t + 1) ≤ ε^L + L·Σ_{i < L - 3} W_t(i + 3)·(ε⁶·T_{W_t}(L - i - 7) or ε^(L - i - 1)). -/
theorem death2_le {ε : ℝ} (hε : 0 ≤ ε) (hε1 : ε ≤ 1) (hP0 : ∀ x y, 0 ≤ P x y)
    (hD : ∀ y x, P y x ≠ 0 → ∀ i, inE live y i → dry live x i)
    (hH : ∀ y (S : Finset (ZMod L)), (∀ i ∈ S, ¬ inE live y i) →
      ∑ x, P y x * ind (∀ i ∈ S, dry live x i) ≤ ε ^ S.card)
    (x₀ : σ) (hx₀ : ∀ i, live x₀ i = true) (t : ℕ) :
    ∑ y, (P ^ t) x₀ y * (ind (∃ i, live y i = true) * ∑ x, P y x * ind (∀ i, dry live x i)) ≤
      ε ^ L + L * ∑ i ∈ range (L - 3), Wseq ε t (i + 1 + 2) * rootW ε (Wseq ε t) L i := by
  have ih := bound_all live P hε hε1 hP0 hD hH x₀ hx₀ t
  have hπ := pow_entry_nonneg P hP0 t x₀
  have hroot0 : ∀ y, 0 ≤ ∑ a : ZMod L, ∑ i ∈ range (L - 3), evalS live y (rootTerms ε a i) := fun y =>
    sum_nonneg fun a _ => sum_nonneg fun i _ => evalS_nonneg_of live y (rootTerms_coef hε a i)
  calc ∑ y, (P ^ t) x₀ y * (ind (∃ i, live y i = true) * ∑ x, P y x * ind (∀ i, dry live x i))
      ≤ ∑ y, (P ^ t) x₀ y * (ε ^ L + ∑ a : ZMod L, ∑ i ∈ range (L - 3), evalS live y (rootTerms ε a i)) := by
        refine sum_le_sum fun y _ => mul_le_mul_of_nonneg_left ?_ (hπ y)
        by_cases hy : ∃ i, live y i = true
        · rw [ind_pos hy, one_mul]; exact root2_le live hε P hP0 hH y hy
        · rw [ind_neg hy, zero_mul]; exact add_nonneg (pow_nonneg hε _) (hroot0 y)
    _ = ε ^ L * ∑ y, (P ^ t) x₀ y +
          ∑ a : ZMod L, ∑ i ∈ range (L - 3), ∑ y, (P ^ t) x₀ y * evalS live y (rootTerms ε a i) := by
        simp only [mul_add, sum_add_distrib, mul_sum]
        congr 1
        · exact sum_congr rfl fun y _ => by ring
        · rw [sum_comm]; refine sum_congr rfl fun a _ => ?_
          rw [sum_comm]
    _ ≤ ε ^ L * 1 + ∑ a : ZMod L, ∑ i ∈ range (L - 3), bndS (Wseq ε t) (rootTerms ε a i) := by
        refine add_le_add (mul_le_mul_of_nonneg_left (pow_row_le live P hP0 hH t x₀) (pow_nonneg hε _))
          (sum_le_sum fun a _ => sum_le_sum fun i hi => ?_)
        exact expect_le live ih _ (rootTerms_coef hε a i)
          (rootTerms_parents ε a i (mem_range.mp hi))
    _ = ε ^ L + L * ∑ i ∈ range (L - 3), Wseq ε t (i + 1 + 2) * rootW ε (Wseq ε t) L i := by
        simp only [bndS_rootTerms]
        rw [sum_const, card_univ, ZMod.card, nsmul_eq_mul, mul_one]

end Chain

/-- **The root sum under a certificate** (z, f): (Σ_{i < L-3} W_t(i + 3)·rootW_t(i))·z^L ≤ (f/z²)·max(u³, u⁶(1 + f)),
u = εz ≤ 1. -/
theorem death2_gf {ε z f : ℝ} (hε : 0 ≤ ε) (hz : 0 < z) (hf : 0 ≤ f) (hu1 : ε * z ≤ 1)
    (hden : 0 < 1 - ε * z - f / z ^ 2 * (ε * z) ^ 3)
    (hcert : 1 + f / z ^ 2 * (1 + ε * z + (ε * z) ^ 2) ≤ (1 + f) * (1 - ε * z - f / z ^ 2 * (ε * z) ^ 3))
    (t : ℕ) :
    (∑ i ∈ range (L - 3), Wseq ε t (i + 1 + 2) * rootW ε (Wseq ε t) L i) * z ^ L ≤
      f / z ^ 2 * max ((ε * z) ^ 3) ((ε * z) ^ 6 * (1 + f)) := by
  set M := max ((ε * z) ^ 3) ((ε * z) ^ 6 * (1 + f))
  have hu : 0 ≤ ε * z := mul_nonneg hε hz.le
  have hT : ∀ k, Tf ε (Wseq ε t) k k * z ^ k ≤ 1 + f := by
    intro k
    rcases k with _ | k
    · simp [Tf]; linarith
    · have := Wseq_le hε hz hf hden hcert (t + 1) k
      simp only [Wseq] at this; linarith
  have hrootW : ∀ i ∈ range (L - 3), rootW ε (Wseq ε t) L i * z ^ (L - i - 1) ≤ M := by
    intro i hi
    have hi' := mem_range.mp hi
    unfold rootW
    split_ifs with h6
    · calc ε ^ 6 * Tf ε (Wseq ε t) (L - i - 7) (L - i - 7) * z ^ (L - i - 1)
          = (ε * z) ^ 6 * (Tf ε (Wseq ε t) (L - i - 7) (L - i - 7) * z ^ (L - i - 7)) := by
            rw [show L - i - 1 = 6 + (L - i - 7) by omega, pow_add, mul_pow]; ring
        _ ≤ (ε * z) ^ 6 * (1 + f) := mul_le_mul_of_nonneg_left (hT _) (pow_nonneg hu 6)
        _ ≤ M := le_max_right _ _
    · calc ε ^ (L - i - 1) * z ^ (L - i - 1) = (ε * z) ^ (L - i - 1) := by rw [mul_pow]
        _ ≤ (ε * z) ^ 3 := pow_le_pow_of_le_one hu hu1 (by omega)
        _ ≤ M := le_max_left _ _
  have hM : 0 ≤ M := le_trans (pow_nonneg hu 3) (le_max_left _ _)
  have hA : ∑ i ∈ range (L - 3), Wseq ε t (i + 1 + 2) * z ^ (i + 1) ≤ f / z ^ 2 := by
    have hG := Wseq_gf hε hz hf hden hcert t (L - 3 + 2)
    rw [show L - 3 + 2 = 2 + (L - 3) by ring, sum_range_add] at hG
    have h2 : 0 ≤ ∑ m ∈ range 2, Wseq ε t (m + 1) * z ^ (m + 1) :=
      sum_nonneg fun m _ => mul_nonneg (Wseq_nonneg hε t _) (by positivity)
    have h3 : ∑ i ∈ range (L - 3), Wseq ε t (i + 1 + 2) * z ^ (i + 1) =
        (∑ k ∈ range (L - 3), Wseq ε t (2 + k + 1) * z ^ (2 + k + 1)) / z ^ 2 := by
      rw [sum_div]; refine sum_congr rfl fun k _ => ?_
      rw [show 2 + k + 1 = k + 1 + 2 by ring, pow_add]; field_simp
    rw [h3]
    exact div_le_div_of_nonneg_right (by linarith) (by positivity)
  calc (∑ i ∈ range (L - 3), Wseq ε t (i + 1 + 2) * rootW ε (Wseq ε t) L i) * z ^ L
      = ∑ i ∈ range (L - 3), (Wseq ε t (i + 1 + 2) * z ^ (i + 1)) * (rootW ε (Wseq ε t) L i * z ^ (L - i - 1)) := by
        rw [sum_mul]; refine sum_congr rfl fun i hi => ?_
        have hi' := mem_range.mp hi
        rw [show L = (i + 1) + (L - i - 1) by omega, pow_add]
        rw [show i + 1 + (L - i - 1) - i - 1 = L - i - 1 by omega]; ring
    _ ≤ ∑ i ∈ range (L - 3), (Wseq ε t (i + 1 + 2) * z ^ (i + 1)) * M :=
        sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (hrootW i hi)
          (mul_nonneg (Wseq_nonneg hε t _) (by positivity))
    _ = (∑ i ∈ range (L - 3), Wseq ε t (i + 1 + 2) * z ^ (i + 1)) * M := by rw [sum_mul]
    _ ≤ f / z ^ 2 * M := mul_le_mul_of_nonneg_right hA hM

end Peierls
end RowLife
end Gump
