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
        rw [hlast, pow_add, pow_add, pow_add, show ε ^ 3 * (ε ^ cnt live y (a + ↑ℓ + ((3 : ℕ) : ZMod L)) (L - i - 7) *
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

end Peierls
end RowLife
end Gump
