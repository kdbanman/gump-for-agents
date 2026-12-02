/-
The skin chain killed at an arbitrary closed set of states; the firewall as a killing set; states that no coin
can move.

`Skin.killed ρ F` (`SkinChain.lean`) kills at "the first F real cells are dead". Here the killing set is any set of
states given by a Boolean test `kl`:
  `killedBy ρ kl`        the skin chain on the states with `kl x = false`, a `KilledChain`;
  `ClosedBy kl`          no coin pattern takes a state of the killing set out of it;
  `closed_absorbing`     then P(x, y) = 0 from every killed x to every living y: the killing set is absorbing, so
                         the killing time is the first entrance into a set the chain never leaves;
  `killedBy_death`       the death probability is the probability of entering the killing set in one step.

The firewall (T3) for a layered skin (coins at δ·p ≤ L):
  `bandDead δ L x`       every real cell with δ·p ≤ L + 6 is dead (for real cells above the coins, this is "the
                         three real layers L < δ·p ≤ L + 6 just above the coins are dead");
  `Layered.band_closed`  that set is closed, whatever the coins and the cells above show;
  `Layered.deaf`         from it the chain is deterministic: every coin pattern gives the step of the all-tails one;
  `fwKill F δ L`         "the first F real cells are dead, or the band is dead";
  `Layered.fw_closed`    it is closed when the first F real cells are those above some level C ≥ L.

States that no coin can move:
  `fixed_survival`, `fixed_lambda_one`   a living state x with P(x, x) = 1 survives for ever, and every dominant
                         quasi-stationary law of the chain has λ = 1 exactly;
  `Data.frozenOK`, `Data.frozen_spec`    a kernel-checkable test that a state is sent to itself by every coin
                         pattern: each real cell, with every number of heads among its coin neighbours from 0 to
                         all of them, keeps its state.
-/
import GumpMath.SkinGeom

set_option linter.unusedSectionVars false

namespace Gump
namespace Skin
open Finset Matrix Gump.Chain

variable (K : Skin)

/-! ### A killing set given by a test -/

/-- The living states for the killing set `{x | kl x = true}`. -/
abbrev LivingBy (kl : ℕ → Bool) := {x : Fin (2 ^ K.A) // kl x = false}

/-- **The skin chain killed on entering the set `{x | kl x = true}`.** Q(x, y) = P(x, y) on the living states. -/
def killedBy (ρ : ℕ → ℚ) (kl : ℕ → Bool) (h0 : ∀ j, 0 ≤ ρ j) (h1 : ∀ j, ρ j ≤ 1) :
    KilledChain (K.LivingBy kl) where
  Q := fun x y => ((K.P ρ x.1 y.1 : ℚ) : ℝ)
  nonneg := fun x y => by exact_mod_cast K.P_nonneg h0 h1 x.1 y.1
  sub := fun x => by
    have h := sum_subtype_le (fun y : Fin (2 ^ K.A) => kl y = false)
      (fun y => ((K.P ρ x.1 y : ℚ) : ℝ)) (fun y => by exact_mod_cast K.P_nonneg h0 h1 x.1 y)
    have h2 : ∑ y, ((K.P ρ x.1 y : ℚ) : ℝ) = 1 := by exact_mod_cast K.P_row_sum ρ x.1
    rw [h2] at h
    exact h

/-- A killing set is *closed* when no coin pattern takes a state of it out of it. -/
def ClosedBy (kl : ℕ → Bool) : Prop := ∀ x < 2 ^ K.A, ∀ ω, kl x = true → kl (K.next x ω) = true

/-- **A closed killing set is absorbing**: from a killed state the chain enters a living state with probability
0, for every bias. -/
theorem closed_absorbing {kl : ℕ → Bool} (hc : K.ClosedBy kl) (ρ : ℕ → ℚ) (x y : Fin (2 ^ K.A))
    (hx : kl x = true) (hy : kl y = false) : K.P ρ x y = 0 := by
  rw [P]
  refine sum_eq_zero fun ω _ => ?_
  split_ifs with h
  · have := hc x x.2 ω hx
    rw [h, hy] at this
    contradiction
  · rfl

/-- The death probability of `killedBy` is the probability of entering the killing set in one generation. -/
theorem killedBy_death (ρ : ℕ → ℚ) (kl : ℕ → Bool) (h0 : ∀ j, 0 ≤ ρ j) (h1 : ∀ j, ρ j ≤ 1)
    (x : K.LivingBy kl) :
    (K.killedBy ρ kl h0 h1).death x =
      ∑ y ∈ univ.filter (fun y : Fin (2 ^ K.A) => kl y = true), ((K.P ρ x.1 y : ℚ) : ℝ) := by
  have h2 : ∑ y, ((K.P ρ x.1 y : ℚ) : ℝ) = 1 := by exact_mod_cast K.P_row_sum ρ x.1
  have h3 := Finset.sum_filter_add_sum_filter_not univ (fun y : Fin (2 ^ K.A) => kl y = true)
    (fun y => ((K.P ρ x.1 y : ℚ) : ℝ))
  have h4 : ∑ y : K.LivingBy kl, ((K.P ρ x.1 y.1 : ℚ) : ℝ) =
      ∑ y ∈ univ.filter (fun y : Fin (2 ^ K.A) => ¬ kl y = true), ((K.P ρ x.1 y : ℚ) : ℝ) := by
    rw [← Finset.sum_subtype (univ.filter fun y : Fin (2 ^ K.A) => ¬ kl y = true) (by simp)
      (fun y => ((K.P ρ x.1 y : ℚ) : ℝ))]
  simp only [KilledChain.death, killedBy]
  rw [h4]
  linarith

/-! ### A state that no coin can move -/

/-- **A living state that every coin pattern sends to itself survives for ever**: P_x(T > t) = 1 for every t. -/
theorem fixed_survival {σ : Type*} [Fintype σ] [DecidableEq σ] (C : KilledChain σ) (u : σ) (huu : C.Q u u = 1)
    (t : ℕ) : C.survFrom t u = 1 := by
  have hrow : ∀ y, y ≠ u → C.Q u y = 0 := by
    intro y hy
    have hs := C.sub u
    have hsplit := Finset.add_sum_erase Finset.univ (fun y => C.Q u y) (Finset.mem_univ u)
    have hz : ∑ y ∈ Finset.univ.erase u, C.Q u y = 0 := by
      have hnn : 0 ≤ ∑ y ∈ Finset.univ.erase u, C.Q u y := Finset.sum_nonneg fun y _ => C.nonneg u y
      simp only [huu] at hsplit; linarith
    exact (Finset.sum_eq_zero_iff_of_nonneg fun y _ => C.nonneg u y).mp hz y
      (Finset.mem_erase.mpr ⟨hy, Finset.mem_univ y⟩)
  have hQ : ∀ f : σ → ℝ, (C.Q.mulVec f) u = f u := by
    intro f
    simp only [Matrix.mulVec, dotProduct]
    rw [Finset.sum_eq_single u (fun y _ hy => by rw [hrow y hy, zero_mul])
      (fun h => absurd (Finset.mem_univ u) h), huu, one_mul]
  unfold KilledChain.survFrom
  induction t with
  | zero => simp
  | succ t ih => rw [pow_succ', ← Matrix.mulVec_mulVec, hQ]; exact ih

/-- **λ = 1**: if some living state is sent to itself with probability 1, every dominant quasi-stationary law
has eigenvalue exactly 1. -/
theorem fixed_lambda_one {σ : Type*} [Fintype σ] [DecidableEq σ] (C : KilledChain σ) (u : σ) (huu : C.Q u u = 1)
    {μ : σ → ℝ} {lam : ℝ} (hd : C.IsDominantQSD μ lam) : lam = 1 := by
  have h1 := hd.diag u
  rw [huu] at h1
  have h2 := hd.qsd.lam_eq
  have h3 : 0 ≤ C.hazard μ := Finset.sum_nonneg fun x _ => mul_nonneg (hd.qsd.nonneg x) (KilledChain.death_nonneg _ x)
  linarith

/-- In `killedBy`, a living state that every coin pattern sends to itself has Q(x, x) = 1. -/
theorem killedBy_fixed (ρ : ℕ → ℚ) (kl : ℕ → Bool) (h0 : ∀ j, 0 ≤ ρ j) (h1 : ∀ j, ρ j ≤ 1)
    (u : K.LivingBy kl) (hu : ∀ ω, K.next u.1 ω = u.1) : (K.killedBy ρ kl h0 h1).Q u u = 1 := by
  show ((K.P ρ u.1 u.1 : ℚ) : ℝ) = 1
  rw [K.P_eq_one (fun ω => by rw [hu ω])]
  norm_num

/-! ### The firewall as a killing set -/

/-- **The band is dead**: every real cell at or below the level L + 6 is dead in x. In a layered skin whose real
cells lie above the coins (δ·p > L), these are the real cells of the three lattice layers L < δ·p ≤ L + 6 just
above the coins. -/
def bandDead (δ : Diag) (L : ℤ) (x : ℕ) : Bool :=
  (List.range K.A).all fun i => !x.testBit i || decide (L + 6 < δ.dot (K.cell i))

theorem bandDead_iff (δ : Diag) (L : ℤ) (x : ℕ) :
    K.bandDead δ L x = true ↔ ∀ i < K.A, x.testBit i = true → L + 6 < δ.dot (K.cell i) := by
  simp only [bandDead, List.all_eq_true, List.mem_range, Bool.or_eq_true, Bool.not_eq_true',
    decide_eq_true_eq]
  constructor
  · intro h i hi hb
    rcases h i hi with h | h
    · rw [hb] at h; contradiction
    · exact h
  · intro h i hi
    cases hb : x.testBit i with
    | false => exact Or.inl rfl
    | true => exact Or.inr (h i hi hb)

/-- The killing set of the firewall chain: the first F real cells (the face) are dead, or the band is dead. -/
def fwKill (F : ℕ) (δ : Diag) (L : ℤ) (x : ℕ) : Bool := x % 2 ^ F == 0 || K.bandDead δ L x

variable {K}

/-- In a layered skin whose real cells lie above the coins, the configuration of a state with a dead band is
dead on the band L < δ·p ≤ L + 6, whatever the coins show. -/
theorem Layered.deadOn_band {δ : Diag} {L : ℤ} (h : K.Layered δ L) {x : ℕ}
    (hx : ∀ i < K.A, x.testBit i = true → L + 6 < δ.dot (K.cell i)) (ω : ℕ) :
    DeadOn (K.cfg x ω) (band δ L) := by
  intro p hp
  have hp' : L < δ.dot p ∧ δ.dot p ≤ L + 6 := by simpa [band] using hp
  rw [← Bool.not_eq_true]
  intro hq
  simp only [cfg, Bool.or_eq_true] at hq
  rcases hq with hq | hq
  · obtain ⟨i, hi, hc, hb⟩ := (on_iff _ _ _).mp hq
    have := hx i hi hb
    rw [show K.cell i = K.red p from hc, h.red_dot] at this
    omega
  · obtain ⟨j, hj, hc, -⟩ := (on_iff _ _ _).mp hq
    have := h.coin_le j hj
    rw [show K.coinCell j = K.red p from hc, h.red_dot] at this
    omega

/-- **A dead band stays dead** (T3 for the skin), whatever the coins show and whatever the cells above the band
do. -/
theorem Layered.band_closed {δ : Diag} {L : ℤ} (h : K.Layered δ L)
    (hreal : ∀ i < K.A, L < δ.dot (K.cell i)) {x : ℕ} (hx : K.bandDead δ L x = true) (ω : ℕ) :
    K.bandDead δ L (K.next x ω) = true := by
  rw [bandDead_iff] at hx ⊢
  intro i hi hb
  by_contra hle
  push Not at hle
  rw [K.next_testBit x ω hi] at hb
  have hin : band δ L (K.cell i) = true := by
    have := hreal i hi
    simp [band]; omega
  rw [(band_sealed δ L).step_dead (h.deadOn_band hx ω) _ hin] at hb
  contradiction

/-- **Behind a dead band the skin is deaf to the coins**: every coin pattern gives the step of the all-tails
pattern (`next_of_firewall`). -/
theorem Layered.deaf {δ : Diag} {L : ℤ} (h : K.Layered δ L)
    (hreal : ∀ i < K.A, L < δ.dot (K.cell i)) {x : ℕ} (hx : K.bandDead δ L x = true) (ω : ℕ) :
    K.next x ω = K.next x 0 :=
  h.next_of_firewall hreal ((K.bandDead_iff δ L x).mp hx) ω

/-- **The firewall killing set is closed**: "the face is dead, or the band is dead", in a layered skin whose
first F real cells are exactly those above a level C ≥ L. -/
theorem Layered.fw_closed {δ : Diag} {L : ℤ} (h : K.Layered δ L)
    (hreal : ∀ i < K.A, L < δ.dot (K.cell i)) {C : ℤ} (hC : L ≤ C) {F : ℕ}
    (hlow : ∀ i < K.A, F ≤ i → δ.dot (K.cell i) ≤ C) (hhigh : ∀ i < K.A, i < F → C < δ.dot (K.cell i)) :
    K.ClosedBy (K.fwKill F δ L) := by
  intro x _ ω hx
  simp only [fwKill, Bool.or_eq_true, beq_iff_eq] at hx ⊢
  rcases hx with hx | hx
  · exact Or.inl (h.face_closed hC hlow hhigh hx ω)
  · exact Or.inr (h.band_closed hreal hx ω)

/-! ### States that no coin can move, by the kernel -/

namespace Data
variable (c : Data)

/-- Real cell i keeps its state x_i whatever the number k of heads among its coin neighbours (0 ≤ k ≤ their
number), by the tables. -/
def keepsAll (x i : ℕ) : Bool :=
  (List.range ((c.N.getD i ([], [])).2.length + 1)).all fun k =>
    (c.C.getD i false &&
      (Nat.mod (Nat.shiftRight 3968 (Nat.add (Nat.mul 2 (Nat.add (cnt x (c.N.getD i ([], [])).1) k))
        (Nat.mod (Nat.shiftRight x i) 2))) 2 == 1)) == x.testBit i

/-- Every real cell keeps its state whatever its coin neighbours show. -/
def frozenOK (A x : ℕ) : Bool := decide (x < 2 ^ A) && (List.range A).all fun i => c.keepsAll x i

/-- **A state that passes `frozenOK` is sent to itself by every coin pattern.** -/
theorem frozen_spec {K : Skin} (h : c.tabOK K = true) {x : ℕ} (hf : c.frozenOK K.A x = true) (ω : ℕ) :
    K.next x ω = x := by
  simp only [frozenOK, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true, List.mem_range] at hf
  obtain ⟨hx, hall⟩ := hf
  rw [c.next_eq h, Data.next]
  conv_rhs => rw [← bits_testBit hx]
  refine bits_congr _ fun i hi => ?_
  have hk := hall i hi
  simp only [keepsAll, List.all_eq_true, List.mem_range, beq_iff_eq] at hk
  have hle : cnt ω (c.N.getD i ([], [])).2 < (c.N.getD i ([], [])).2.length + 1 := by
    rw [cnt_eq]; exact Nat.lt_succ_of_le List.countP_le_length
  rw [← hk _ hle]
  rfl

end Data

end Skin
end Gump
