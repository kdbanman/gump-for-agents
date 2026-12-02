/-
**`Deaf` is decidable on a finite skin**: a state x < 2^A is deaf iff the first 2^A + 1 steps of its all-tails orbit
are coin-proof for every coin pattern below 2^M (`deaf_iff_upTo`; the orbit repeats within 2^A + 1 steps, and the
next state depends only on the coin bits below M, `next_mod`). So "face dead or deaf" has a kernel-checkable test
(`deafKillB`, equal to `deafKill` on the states, `deafKillB_eq`), as a certificate for the chain killed there
would need.
-/
import GumpMath.SkinDeaf

namespace Gump
namespace Skin
open Finset

variable {K : Skin}

theorem on_mod (l : List Pt) (ω : ℕ) (q : Pt) : on l (ω % 2 ^ l.length) q = on l ω q := by
  apply Bool.eq_iff_iff.mpr
  rw [on_iff, on_iff]
  constructor
  · rintro ⟨i, hi, hq, hb⟩
    refine ⟨i, hi, hq, ?_⟩
    rw [Nat.testBit_mod_two_pow] at hb
    simpa [hi] using hb
  · rintro ⟨i, hi, hq, hb⟩
    refine ⟨i, hi, hq, ?_⟩
    rw [Nat.testBit_mod_two_pow]
    simp [hi, hb]

/-- The next state depends on the coin pattern only through its bits below M. -/
theorem next_mod (x ω : ℕ) : K.next x (ω % 2 ^ K.M) = K.next x ω := by
  have : K.cfg x (ω % 2 ^ K.M) = K.cfg x ω := by
    funext p
    simp only [cfg, M]
    rw [on_mod]
  unfold next
  rw [this]

theorem tails_lt (x : ℕ) : K.tails x < 2 ^ K.A := K.next_lt x 0

/-- **A kernel-checkable test**: along the first n steps of the all-tails orbit, every coin pattern below 2^M gives
the all-tails step. -/
def deafUpTo (K : Skin) : ℕ → ℕ → Bool
  | 0, _ => true
  | n + 1, x => (List.range (2 ^ K.M)).all (fun ω => K.next x ω == K.tails x) && deafUpTo K n (K.tails x)

theorem deafUpTo_spec : ∀ (n x : ℕ), deafUpTo K n x = true ↔
    ∀ t < n, ∀ ω < 2 ^ K.M, K.next (K.tails^[t] x) ω = K.tails^[t + 1] x
  | 0, x => by simp [deafUpTo]
  | n + 1, x => by
      rw [deafUpTo, Bool.and_eq_true, deafUpTo_spec n (K.tails x)]
      simp only [List.all_eq_true, List.mem_range, beq_iff_eq]
      constructor
      · rintro ⟨h0, h1⟩ t ht ω hω
        rcases t with _ | t
        · simpa using h0 ω hω
        · have := h1 t (by omega) ω hω
          rwa [← Function.iterate_succ_apply, ← Function.iterate_succ_apply] at this
      · intro h
        refine ⟨fun ω hω => by simpa using h 0 (by omega) ω hω, fun t ht ω hω => ?_⟩
        have := h (t + 1) (by omega) ω hω
        rwa [Function.iterate_succ_apply, Function.iterate_succ_apply] at this

/-- **Deaf is decidable on a finite skin**: for a state x < 2^A, `Deaf x` iff the first 2^A + 1 steps pass. -/
theorem deaf_iff_upTo {x : ℕ} (hx : x < 2 ^ K.A) : K.Deaf x ↔ deafUpTo K (2 ^ K.A + 1) x = true := by
  rw [deafUpTo_spec]
  constructor
  · intro h t _ ω _
    exact h t ω
  · intro h
    -- the orbit stays below 2^A, so it repeats within its first 2^A + 1 points
    have hlt : ∀ t, K.tails^[t] x < 2 ^ K.A := by
      intro t
      cases t with
      | zero => exact hx
      | succ t => rw [Function.iterate_succ_apply']; exact tails_lt _
    obtain ⟨i, hi, j, hj, hij, heq⟩ := Finset.exists_ne_map_eq_of_card_lt_of_maps_to
      (s := range (2 ^ K.A + 1)) (t := range (2 ^ K.A)) (f := fun t => K.tails^[t] x)
      (by simp) (fun t _ => by simpa using hlt t)
    simp only [mem_range] at hi hj
    have main : ∀ i j, i < j → j < 2 ^ K.A + 1 → K.tails^[i] x = K.tails^[j] x → K.Deaf x := by
      intro i j hlt' hj heq
      set p := j - i with hp
      have hper : ∀ k, K.tails^[i + k + p] x = K.tails^[i + k] x := by
        intro k
        induction k with
        | zero =>
          simp only [Nat.add_zero]
          rw [show i + p = j by omega]
          exact heq.symm
        | succ k ih =>
          rw [show i + (k + 1) + p = (i + k + p) + 1 by omega, show i + (k + 1) = (i + k) + 1 by omega,
            Function.iterate_succ_apply', Function.iterate_succ_apply', ih]
      have hred : ∀ t, ∃ t' < j, K.tails^[t] x = K.tails^[t'] x ∧ K.tails^[t + 1] x = K.tails^[t' + 1] x := by
        intro t
        induction t using Nat.strong_induction_on with
        | _ t ih =>
          by_cases ht : t < j
          · exact ⟨t, ht, rfl, rfl⟩
          · obtain ⟨t', ht', e1, e2⟩ := ih (t - p) (by omega)
            refine ⟨t', ht', ?_, ?_⟩
            · rw [← e1]
              have := hper (t - p - i)
              rw [show i + (t - p - i) + p = t by omega, show i + (t - p - i) = t - p by omega] at this
              exact this
            · rw [← e2]
              have := hper (t - p - i + 1)
              rw [show i + (t - p - i + 1) + p = t + 1 by omega, show i + (t - p - i + 1) = t - p + 1 by omega] at this
              exact this
      intro t ω
      obtain ⟨t', ht', e1, e2⟩ := hred t
      rw [e1, e2, ← next_mod]
      exact h t' (by omega) (ω % 2 ^ K.M) (Nat.mod_lt _ (by positivity))
    rcases Nat.lt_or_gt_of_ne hij with h' | h'
    · exact main i j h' hj heq
    · exact main j i h' hi heq.symm

/-- The kernel-checkable test of the next killing set: the face is dead, or the skin is deaf. -/
def deafKillB (K : Skin) (F : ℕ) (x : ℕ) : Bool := x % 2 ^ F == 0 || deafUpTo K (2 ^ K.A + 1) x

theorem deafKillB_eq (F : ℕ) {x : ℕ} (hx : x < 2 ^ K.A) : K.deafKillB F x = K.deafKill F x := by
  apply Bool.eq_iff_iff.mpr
  simp only [deafKillB, deafKill, Bool.or_eq_true, beq_iff_eq, decide_eq_true_eq, deaf_iff_upTo hx]

end Skin
end Gump
