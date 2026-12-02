/-
The Peierls bound for oriented site percolation on a cylinder with a general row law (`research/blast/b2free/PROOF.md`,
"Remark (generality)" after Corollary 3, and the comparison process of Corollary 7's proof).

N sites on a ring. Each generation an *open set* O ⊆ ℤ/N is drawn afresh from a row law w (any probability law on
the subsets; independent between generations), and ξ' = {J ∈ O : ξ meets {J − 1, J, J + 1}}. Hypothesis (I), row by
row: for every set S of sites, P(O misses S) ≤ ε^|S|.

  `osp_hyps`     the chain satisfies (D) and (H) of `RowLifePeierls.lean` with ε;
  `osp_peierls`  **if ε ≤ 1/5, then from ξ₀ = ℤ/N, for every t, P(ξ_t ≠ ∅, ξ_{t+1} = ∅) ≤ (2ε)^N·(1 + N/4)** — for
                 every row law with (I), independent sites or not.
Corollary 7 itself (any process dominating this chain, and (I) from independence within residue classes mod 3) is
not formalised: the domination needs a coupling on path space.
-/
import GumpMath.RowLifeSharp

set_option linter.unusedSectionVars false

namespace Gump
namespace RowLife
namespace OSP
open Finset Peierls

variable {N : ℕ} [NeZero N]

/-- One generation: the open sites with a live site in their closed neighbourhood. -/
def stepO (ξ O : ZMod N → Bool) : ZMod N → Bool := fun J => O J && (ξ (J - 1) || ξ J || ξ (J + 1))

/-- The kernel of the chain for the row law w. -/
noncomputable def Pw (w : (ZMod N → Bool) → ℝ) : Matrix (ZMod N → Bool) (ZMod N → Bool) ℝ :=
  fun ξ ξ' => ∑ O, w O * ind (ξ' = stepO ξ O)

def liveO (ξ : ZMod N → Bool) (J : ZMod N) : Bool := ξ J

theorem sum_ind_eq (w : (ZMod N → Bool) → ℝ) (g : (ZMod N → Bool) → ℝ) (ξ : ZMod N → Bool) :
    ∑ ξ', Pw w ξ ξ' * g ξ' = ∑ O, w O * g (stepO ξ O) := by
  classical
  simp only [Pw, sum_mul]
  rw [sum_comm]
  refine sum_congr rfl fun O _ => ?_
  rw [sum_eq_single (stepO ξ O)]
  · rw [ind_pos rfl]; ring
  · intro b _ hb; rw [ind_neg hb]; ring
  · intro h; exact absurd (mem_univ _) h

/-- **(D) and (H) for the percolation chain.** -/
theorem osp_hyps {w : (ZMod N → Bool) → ℝ} {ε : ℝ} (hw0 : ∀ O, 0 ≤ w O)
    (hI : ∀ S : Finset (ZMod N), ∑ O, w O * ind (∀ J ∈ S, O J = false) ≤ ε ^ S.card) :
    (∀ x y, 0 ≤ Pw w x y) ∧
    (∀ y x, Pw w y x ≠ 0 → ∀ i, inE liveO y i → dry liveO x i) ∧
    (∀ y (S : Finset (ZMod N)), (∀ i ∈ S, ¬ inE liveO y i) →
      ∑ x, Pw w y x * ind (∀ i ∈ S, dry liveO x i) ≤ ε ^ S.card) := by
  refine ⟨fun x y => sum_nonneg fun O _ => mul_nonneg (hw0 O) (ind_nonneg _), ?_, ?_⟩
  · intro y x hP i hi
    obtain ⟨O, -, hO⟩ := exists_ne_zero_of_sum_ne_zero hP
    have hx : x = stepO y O := by
      by_contra h; rw [ind_neg h, mul_zero] at hO; exact hO rfl
    obtain ⟨a, b, c⟩ := hi
    simp only [dry, liveO] at a b c ⊢
    rw [hx]; simp [stepO, a, b, c]
  · intro y S hS
    rw [sum_ind_eq]
    refine le_trans (le_of_eq (sum_congr rfl fun O _ => ?_)) (hI S)
    congr 1
    congr 1
    apply propext
    refine forall₂_congr fun J hJ => ?_
    have hl := hS J hJ
    simp only [inE, dry, liveO, not_and_or, Bool.not_eq_false] at hl
    simp only [dry, liveO, stepO, Bool.and_eq_false_iff, Bool.or_eq_false_iff]
    constructor
    · rintro (h | ⟨⟨h1, h2⟩, h3⟩)
      · exact h
      · exfalso; rcases hl with h | h | h <;> simp_all
    · intro h; exact Or.inl h

/-- **Oriented site percolation on the cylinder ℤ/N × ℕ, any row law with (I), ε ≤ 1/5**: from the full row,
P(alive at t, empty at t + 1) ≤ (2ε)^N·(1 + N/4) for every t. -/
theorem osp_peierls {w : (ZMod N → Bool) → ℝ} {ε : ℝ} (hw0 : ∀ O, 0 ≤ w O)
    (hI : ∀ S : Finset (ZMod N), ∑ O, w O * ind (∀ J ∈ S, O J = false) ≤ ε ^ S.card)
    (hε : 0 < ε) (hε5 : ε ≤ 1 / 5) (t : ℕ) :
    ∑ y, (Pw w ^ t) (fun _ => true) y *
        (ind (∃ i, liveO y i = true) * ∑ x, Pw w y x * ind (∀ i, dry liveO x i)) ≤
      (2 * ε) ^ N * (1 + N / 4) := by
  obtain ⟨hP0, hD, hH⟩ := osp_hyps hw0 hI
  obtain ⟨hden, hcert⟩ := cert_fifth hε hε5
  have hz : 0 < 1 / (2 * ε) := by positivity
  have hu : ε * (1 / (2 * ε)) = 1 / 2 := by field_simp
  have hdeath := death2_le liveO (Pw w) hε.le (by linarith) hP0 hD hH (fun _ => true) (fun _ => rfl) t
  have hgf := death2_gf (L := N) hε.le hz (by norm_num) (by rw [hu]; norm_num) hden hcert t
  rw [hu] at hgf
  have hM : max ((1 / 2 : ℝ) ^ 3) ((1 / 2) ^ 6 * (1 + 5)) = 1 / 8 := by norm_num
  have hQ : (5 : ℝ) / (1 / (2 * ε)) ^ 2 = 20 * ε ^ 2 := by field_simp; ring
  rw [hM, hQ] at hgf
  set S := ∑ i ∈ range (N - 3), Wseq ε t (i + 1 + 2) * rootW ε (Wseq ε t) N i
  have hzL : (1 / (2 * ε)) ^ N * (2 * ε) ^ N = 1 := by rw [← mul_pow]; field_simp; simp
  have hS : S ≤ 20 * ε ^ 2 * (1 / 8) * (2 * ε) ^ N := by
    have := mul_le_mul_of_nonneg_right hgf (by positivity : (0 : ℝ) ≤ (2 * ε) ^ N)
    rwa [mul_assoc, hzL, mul_one] at this
  refine hdeath.trans ?_
  have hεL : ε ^ N ≤ (2 * ε) ^ N := pow_le_pow_left₀ hε.le (by linarith) N
  have hε2 : 20 * ε ^ 2 * (1 / 8) ≤ 1 / 4 := by nlinarith
  have hL0 : (0 : ℝ) ≤ N := Nat.cast_nonneg N
  calc ε ^ N + N * S ≤ (2 * ε) ^ N + N * (20 * ε ^ 2 * (1 / 8) * (2 * ε) ^ N) :=
        add_le_add hεL (mul_le_mul_of_nonneg_left hS hL0)
    _ ≤ (2 * ε) ^ N + N * (1 / 4 * (2 * ε) ^ N) := by gcongr
    _ = (2 * ε) ^ N * (1 + N / 4) := by ring

end OSP
end RowLife
end Gump
