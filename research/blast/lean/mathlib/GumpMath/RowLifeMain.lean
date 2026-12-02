/-
**Exponential lifetime of gump's rule on the line face, machine-checked** (Theorem 1 of
`research/blast/b2free/PROOF.md`, the lower bound on survival from the full line, and the upper bound on ln τ).

The chain is the skin `line L` of `RowLifeDef.lean`: real cells p_0 … p_{L-1}, coins the 3L cells beneath, the
configuration of the whole lattice periodic under (0, 2L, -2L), every other point dead, one generation = `Gump.step`.
Its kernel P is `Skin.P` with coin biases ρ1 (one layer in) and ρ2 (two layers in).

  `line_hyps`        the two hypotheses of `RowLifePeierls.lean`, (D) and (H) with ε = 1 - ρ1²ρ2, hold for it;
  `line_death_le`    from the full line, for every t, P(alive at t, dead at t + 1) ≤ ε·L·W_{t+1}(L - 1);
  `line_peierls`     **if ρ1²ρ2 ≥ 4/5 (0 < ε ≤ 1/5), then for every L ≥ 2 and every t,
                     P(alive at t, dead at t + 1) ≤ (5/2)·L·(2ε)^L** from the full line;
  `lifetime_le`      (in `RowLifeUpper.lean`) ln τ ≤ L·ln(1/β) for every quasi-stationary law.
-/
import GumpMath.RowLifeUpper
import GumpMath.RowLifePeierls

set_option linter.unusedSectionVars false

namespace Gump
namespace RowLife
open Finset Skin Peierls

variable {L : ℕ} [NeZero L]

/-- The state space of the line, its reading on the ring ℤ/L, its kernel over ℝ, and the full line. -/
abbrev St (L : ℕ) := Fin (2 ^ (line L).A)

def liveL (x : St L) (i : ZMod L) : Bool := (x : ℕ).testBit i.val

noncomputable def PL (ρ1 ρ2 : ℚ) : Matrix (St L) (St L) ℝ := fun x y => (((line L).P (bias ρ1 ρ2) x y : ℚ) : ℝ)

def full (L : ℕ) : St L := ⟨2 ^ (line L).A - 1, Nat.sub_lt (by positivity) one_pos⟩

theorem full_live (i : ZMod L) : liveL (full L) i = true := by
  simp only [liveL, full, Nat.testBit_two_pow_sub_one, line_A, decide_eq_true_eq]
  exact ZMod.val_lt i

theorem val_sub_one (i : ZMod L) : (i - 1).val = (i.val + L - 1) % L := by
  have hL := NeZero.one_le (n := L)
  rw [show i - 1 = i + ((L - 1 : ℕ) : ZMod L) by rw [Nat.cast_sub hL, ZMod.natCast_self]; ring,
    ZMod.val_add, ZMod.val_natCast, Nat.mod_eq_of_lt (Nat.sub_lt (NeZero.pos L) one_pos)]
  congr 1; omega

theorem val_add_one (i : ZMod L) : (i + 1).val = (i.val + 1) % L := by
  rw [show i + 1 = i + ((1 : ℕ) : ZMod L) by simp, ZMod.val_add, ZMod.val_natCast, Nat.add_mod_mod]

theorem nbLive_of (x : St L) (i : ZMod L) (h : ¬ inE liveL x i) : nbLive L x i.val := by
  simp only [inE, dry, liveL, not_and_or, Bool.not_eq_false] at h
  rw [val_sub_one] at h; rw [val_add_one] at h
  unfold nbLive; tauto

theorem ind_cast (p : Prop) [Decidable p] : ind p = (((if p then 1 else 0 : ℚ)) : ℝ) := by
  unfold ind; split_ifs <;> simp

/-- **(D) and (H) for the line of gump**, with ε = 1 - ρ1²ρ2. -/
theorem line_hyps {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1) :
    (∀ x y, 0 ≤ PL (L := L) ρ1 ρ2 x y) ∧
    (∀ y x, PL (L := L) ρ1 ρ2 y x ≠ 0 → ∀ i, inE liveL y i → dry liveL x i) ∧
    (∀ y (S : Finset (ZMod L)), (∀ i ∈ S, ¬ inE liveL y i) →
      ∑ x, PL ρ1 ρ2 y x * ind (∀ i ∈ S, dry liveL x i) ≤ ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ) ^ S.card) := by
  have hL : 0 < L := NeZero.pos L
  refine ⟨fun x y => by
    simp only [PL]; exact_mod_cast (line L).P_nonneg (bias_nonneg h1 h2) (bias_le_one h1' h2') x y, ?_, ?_⟩
  · intro y x hP i hi
    have hP' : (line L).P (bias ρ1 ρ2) y x ≠ 0 := fun h => hP (by simp [PL, h])
    obtain ⟨ω, hω⟩ := (line L).exists_of_P_ne_zero hP'
    have hnb : ¬ nbLive L y i.val := by
      obtain ⟨ha, hb, hc⟩ := hi
      simp only [dry, liveL] at ha hb hc
      rw [val_sub_one] at ha; rw [val_add_one] at hc
      unfold nbLive; simp [ha, hb, hc]
    have := dry_stays hL y ω (ZMod.val_lt i) hnb
    simp only [dry, liveL, ← hω]; exact this
  · intro y S hS
    classical
    set S' := S.image ZMod.val
    have hS' : S' ⊆ range L := fun k hk => by
      obtain ⟨i, _, rfl⟩ := mem_image.mp hk; exact mem_range.mpr (ZMod.val_lt i)
    have hcard : S'.card = S.card := card_image_of_injective _ (ZMod.val_injective L)
    have hlive : ∀ k ∈ S', nbLive L y k := fun k hk => by
      obtain ⟨i, hi, rfl⟩ := mem_image.mp hk; exact nbLive_of y i (hS i hi)
    have key := dead_set_le hL h1 h1' h2 h2' y S' hS' hlive
    have hPm := P_mul (line L) (bias ρ1 ρ2) y (fun z => if ∀ i ∈ S', z.testBit i = false then 1 else 0)
    rw [hcard, ← hPm] at key
    have hg : ∀ x : St L, ind (∀ i ∈ S, dry liveL x i) =
        (((if ∀ i ∈ S', (x : ℕ).testBit i = false then 1 else 0 : ℚ)) : ℝ) := by
      intro x
      rw [ind_cast]
      congr 2
      simp only [S', mem_image, forall_exists_index, and_imp, forall_apply_eq_imp_iff₂, dry, liveL]
    simp only [hg, PL]
    exact_mod_cast key

/-- From the full line, for every t: P(alive at t, dead at t + 1) ≤ ε·L·W_{t+1}(L - 1), ε = 1 - ρ1²ρ2. -/
theorem line_death_le {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1) (t : ℕ) :
    ∑ y, (PL (L := L) ρ1 ρ2 ^ t) (full L) y *
        (ind (∃ i, liveL y i = true) * ∑ x, PL ρ1 ρ2 y x * ind (∀ i, dry liveL x i)) ≤
      ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ) * L * Wseq ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ) (t + 1) (L - 1) := by
  obtain ⟨hP0, hD, hH⟩ := line_hyps (L := L) h1 h1' h2 h2'
  have hq : ρ1 ^ 2 * ρ2 ≤ 1 := by
    calc ρ1 ^ 2 * ρ2 ≤ 1 ^ 2 * 1 := by gcongr
      _ = 1 := by norm_num
  have hq0 : 0 ≤ ρ1 ^ 2 * ρ2 := by positivity
  exact death_le liveL (PL ρ1 ρ2) (by exact_mod_cast (by linarith : (0 : ℚ) ≤ 1 - ρ1 ^ 2 * ρ2))
    (by exact_mod_cast (by linarith : 1 - ρ1 ^ 2 * ρ2 ≤ (1 : ℚ))) hP0 hD hH (full L) full_live t

/-- The certificate (z, f) = (1/(2ε), 5) for 0 < ε ≤ 1/5 (Corollary 3 of the paper). -/
theorem cert_fifth {ε : ℝ} (hε : 0 < ε) (hε5 : ε ≤ 1 / 5) :
    0 < 1 - ε * (1 / (2 * ε)) - 5 / (1 / (2 * ε)) ^ 2 * (ε * (1 / (2 * ε))) ^ 3 ∧
    1 + 5 / (1 / (2 * ε)) ^ 2 * (1 + ε * (1 / (2 * ε)) + (ε * (1 / (2 * ε))) ^ 2) ≤
      (1 + 5) * (1 - ε * (1 / (2 * ε)) - 5 / (1 / (2 * ε)) ^ 2 * (ε * (1 / (2 * ε))) ^ 3) := by
  have hu : ε * (1 / (2 * ε)) = 1 / 2 := by field_simp
  have hQ : 5 / (1 / (2 * ε)) ^ 2 = 20 * ε ^ 2 := by field_simp; ring
  rw [hu, hQ]
  have : ε ^ 2 ≤ 1 / 25 := by nlinarith
  constructor <;> nlinarith

/-- **Theorem 1, the survival bound (machine-checked).** On the line of L ≥ 2 cells of gump over fresh coins with
ρ1²ρ2 ≥ 4/5 (ε = 1 - ρ1²ρ2 > 0), from the full line, for every generation t:
P(alive at t, all dead at t + 1) ≤ (5/2)·L·(2ε)^L. -/
theorem line_peierls {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1)
    (hq : 4 / 5 ≤ ρ1 ^ 2 * ρ2) (hq1 : ρ1 ^ 2 * ρ2 < 1) (hL2 : 2 ≤ L) (t : ℕ) :
    ∑ y, (PL (L := L) ρ1 ρ2 ^ t) (full L) y *
        (ind (∃ i, liveL y i = true) * ∑ x, PL ρ1 ρ2 y x * ind (∀ i, dry liveL x i)) ≤
      5 / 2 * L * (2 * ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ)) ^ L := by
  set ε : ℝ := ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ)
  have hε : 0 < ε := by simp only [ε]; exact_mod_cast (by linarith : (0 : ℚ) < 1 - ρ1 ^ 2 * ρ2)
  have hε5 : ε ≤ 1 / 5 := by
    simp only [ε]; rw [show (1 / 5 : ℝ) = ((1 / 5 : ℚ) : ℝ) by norm_num]
    exact_mod_cast (by linarith : 1 - ρ1 ^ 2 * ρ2 ≤ (1 : ℚ) / 5)
  obtain ⟨hden, hcert⟩ := cert_fifth hε hε5
  have hz : 0 < 1 / (2 * ε) := by positivity
  have hW := Wseq_le hε.le hz (by norm_num) hden hcert (t + 1) (L - 2)
  rw [show L - 2 + 1 = L - 1 by omega] at hW
  refine (line_death_le h1 h1' h2 h2' t).trans ?_
  have hzpow : (1 / (2 * ε)) ^ (L - 1) = ((2 * ε) ^ (L - 1))⁻¹ := by rw [one_div, inv_pow]
  rw [hzpow, ← div_eq_mul_inv, div_le_iff₀ (by positivity)] at hW
  have hLe : (2 * ε) ^ L = 2 * ε * (2 * ε) ^ (L - 1) := by
    rw [← pow_succ']; congr 1; omega
  rw [hLe]
  have hL0 : (0 : ℝ) ≤ L := Nat.cast_nonneg L
  calc ε * L * Wseq ε (t + 1) (L - 1) ≤ ε * L * (5 * (2 * ε) ^ (L - 1)) :=
        mul_le_mul_of_nonneg_left hW (by positivity)
    _ = 5 / 2 * L * (2 * ε * (2 * ε) ^ (L - 1)) := by ring

end RowLife
end Gump
