/-
**The next closed set: deaf states.** On hull skins the firewall chain still has λ = 1 (`SkinCorner.lean`,
`SkinHullFrozen.lean`): a state can be coin-proof without a dead band. The killing set that removes every such
obstruction must contain every state from which the skin's whole future is the same for every coin sequence.

  `Deaf x`            along the all-tails orbit x, tails x, tails² x, … every coin pattern gives the all-tails step;
  `deaf_closed`       deaf states stay deaf whatever the coins show (a closed set);
  `deaf_of_fixed`     a state that every coin pattern fixes is deaf (the vertex cube, the rings);
  `Layered.deaf_of_band`  a state with a dead band is deaf (the firewall set is inside);
  `deafKill`, `deafKill_closed`  "the face is dead, or the skin is deaf": a closed killing set containing the
                      firewall chain's (`fw_le_deaf`).
  `vcube_deaf`, `ring_deaf`, `hull54_deaf`, `hull75_deaf`  the vertex cube (every odd R ≥ 7), the predecessor's
                      ring (every odd R ≥ 5, d ≥ 4) and the two frozen instances are deaf: the chain killed at
                      `deafKill` has none of them as a living state.
Whether the chain killed at `deafKill` has λ < 1 on hull skins is open; it is the next object to certify.
-/
import GumpMath.SkinCorner
import GumpMath.SkinHullFrozen

set_option linter.unusedSectionVars false

namespace Gump
namespace Skin

variable (K : Skin)

/-- The all-tails step. -/
def tails (x : ℕ) : ℕ := K.next x 0

/-- **Deaf**: along the all-tails orbit of x every coin pattern gives the all-tails step, so the skin's whole
future from x is the same for every coin sequence. -/
def Deaf (x : ℕ) : Prop := ∀ t ω, K.next (K.tails^[t] x) ω = K.tails^[t + 1] x

variable {K}

theorem Deaf.next_eq {x : ℕ} (h : K.Deaf x) (ω : ℕ) : K.next x ω = K.tails x := by
  simpa using h 0 ω

/-- **Deaf states stay deaf**, whatever the coins show. -/
theorem deaf_closed {x : ℕ} (h : K.Deaf x) (ω : ℕ) : K.Deaf (K.next x ω) := by
  rw [h.next_eq ω]
  intro t ω'
  have := h (t + 1) ω'
  rw [Function.iterate_succ_apply] at this
  rw [this, Function.iterate_succ_apply]

/-- **A state that every coin pattern fixes is deaf.** -/
theorem deaf_of_fixed {x : ℕ} (h : ∀ ω, K.next x ω = x) : K.Deaf x := by
  have ht : K.tails x = x := h 0
  have hit : ∀ t, K.tails^[t] x = x := by
    intro t
    induction t with
    | zero => rfl
    | succ t ih => rw [Function.iterate_succ_apply', ih, ht]
  intro t ω
  rw [hit, hit, h]

/-- **A state with a dead band is deaf** (a layered skin whose real cells lie above the coins). -/
theorem Layered.deaf_of_band {δ : Diag} {L : ℤ} (h : K.Layered δ L) (hreal : ∀ i < K.A, L < δ.dot (K.cell i))
    {x : ℕ} (hx : K.bandDead δ L x = true) : K.Deaf x := by
  have hb : ∀ t, K.bandDead δ L (K.tails^[t] x) = true := by
    intro t
    induction t with
    | zero => exact hx
    | succ t ih => rw [Function.iterate_succ_apply']; exact h.band_closed hreal ih 0
  intro t ω
  rw [Function.iterate_succ_apply', h.deaf hreal (hb t) ω]
  rfl

open Classical in
/-- **The next killing set**: the first F real cells (the face) are dead, or the skin is deaf. -/
noncomputable def deafKill (K : Skin) (F : ℕ) (x : ℕ) : Bool := decide (x % 2 ^ F = 0 ∨ K.Deaf x)

/-- **It is closed** whenever a dead face stays dead (`face_closed`, `ofHull_face_closed`, `ofTorus_face_closed`). -/
theorem deafKill_closed {F : ℕ} (hface : ∀ x ω, x % 2 ^ F = 0 → K.next x ω % 2 ^ F = 0) :
    K.ClosedBy (K.deafKill F) := by
  intro x _ ω hx
  simp only [deafKill, decide_eq_true_eq] at hx ⊢
  rcases hx with hx | hx
  · exact Or.inl (hface x ω hx)
  · exact Or.inr (deaf_closed hx ω)

/-- **It contains the firewall chain's killing set**: "face dead or band dead" implies "face dead or deaf". -/
theorem fw_le_deaf {δ : Diag} {L : ℤ} (h : K.Layered δ L) (hreal : ∀ i < K.A, L < δ.dot (K.cell i)) (F : ℕ)
    {x : ℕ} (hx : K.fwKill F δ L x = true) : K.deafKill F x = true := by
  simp only [fwKill, Bool.or_eq_true, beq_iff_eq] at hx
  simp only [deafKill, decide_eq_true_eq]
  rcases hx with hx | hx
  · exact Or.inl hx
  · exact Or.inr (h.deaf_of_band hreal hx)

/-- **The vertex cube is deaf** (`vcube_fixed`): the next killing set removes it. -/
theorem vcube_deaf (R : ℕ) (hR : R % 2 = 1) (h7 : 7 ≤ R) : (ofHull R 4).Deaf (vcubeState R) :=
  deaf_of_fixed (vcube_fixed R hR h7)

/-- **The predecessor's ring is deaf** (`ofHull_ring_fixed`, every odd R ≥ 5, d ≥ 4): `deafKill` removes it too. -/
theorem ring_deaf (R d : ℕ) (hR : R % 2 = 1) (h5 : 5 ≤ R) (h4 : 4 ≤ d) : (ofHull R d).Deaf (ringState R d) :=
  deaf_of_fixed (ofHull_ring_fixed R d hR h5 h4).1

/-- The coin-proof states of `SkinHullFrozen.lean` are deaf. -/
theorem hull54_deaf : (ofHull 5 4).Deaf Hull54Frozen.x :=
  deaf_of_fixed fun ω => Hull54Frozen.data.frozen_spec Hull54Frozen.tab Hull54Frozen.frozen ω

theorem hull75_deaf : (ofHull 7 5).Deaf Hull75Frozen.x :=
  deaf_of_fixed fun ω => Hull75Frozen.data.frozen_spec Hull75Frozen.tab Hull75Frozen.frozen ω

end Skin
end Gump
