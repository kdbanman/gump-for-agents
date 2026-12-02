/-
The skin chain: finitely many *real* cells evolving by gump's own rule (`Gump.step`, `Gump/Basic.lean`), over
finitely many *coin* cells that are fresh independent coins every generation; every other point is dead.
(`research/blast/REPORT.md`, "The last-day blast (2026-11-24)": d real layers under a face over fresh coins is,
to the precision anyone has measured, how a face of gump dies.)

Nothing is transcribed. A skin is two lists of points and a map `red` (the identity on a free skin; the
representative modulo the period lattice on a wrapped one). For a state x of the real cells and a coin pattern
ω (bit masks), `cfg x ω` is the configuration of the whole lattice in which a point is alive iff its
representative is a real cell whose bit is set in x or a coin cell whose bit is set in ω; `next x ω` is one
generation of `Gump.step` on that configuration, read at the real cells; and the kernel is
    P(x, y) = Σ_ω weight(ω) · [next x ω = y],   weight(ω) = Π_j (ρ_j if coin j shows heads in ω, else 1 - ρ_j).

Proved here, for every skin:
  `weight_cylinder`     the coin patterns carry the product law: every cylinder has the product of its coins'
                        probabilities (so the coins are independent, coin j heads with probability ρ_j);
  `P_row_sum`           the rows of P sum to 1; `P_nonneg`;
  `empty_of_three`      the empty state is absorbing when no real cell is a coin cell and every real cell has
                        at most three neighbours that are coin cells (a birth needs four);
  `dead_above`          for a skin whose coins lie at or below a level L along a body diagonal: a state with no
                        live real cell above a level C ≥ L has none above C one generation later, whatever the
                        coins show (T2's count, through `Gump.above_sealed`); hence `empty_absorbing`
                        (P(∅, ∅) = 1) and `face_closed` (a face that is empty stays empty);
  `next_of_firewall`    a state whose live cells all lie more than three layers above the coins evolves as if
                        the coins were all tails (T3's count, through `Gump.band_sealed`); hence
                        `still_of_firewall`: a still life above a firewall is fixed with probability 1.
-/
import Mathlib
import Gump.Sealed

namespace Gump
open Finset Matrix

/-- A skin: the real cells, the coin cells, and the representative of a point. -/
structure Skin where
  /-- the real cells; real cell i is `real[i]` -/
  real : List Pt
  /-- the coin cells; coin j is `coin[j]` -/
  coin : List Pt
  /-- the representative of a point: the identity on a free skin, reduction modulo the period lattice on a
  wrapped one -/
  red : Pt → Pt

namespace Skin
variable (K : Skin)

/-- The number of real cells. -/
def A : ℕ := K.real.length

/-- The number of coin cells. -/
def M : ℕ := K.coin.length

/-- The point of real cell i. -/
def cell (i : ℕ) : Pt := K.real.getD i ⟨0, 0, 0⟩

/-- The point of coin j. -/
def coinCell (j : ℕ) : Pt := K.coin.getD j ⟨0, 0, 0⟩

/-- Is q a point of the list whose bit is set in the mask m? -/
def on (l : List Pt) (m : ℕ) (q : Pt) : Bool :=
  (List.range l.length).any fun i => l.getD i ⟨0, 0, 0⟩ == q && m.testBit i

/-- **The configuration of gump for a state x of the real cells and a coin pattern ω**: a point is alive iff
its representative is a real cell whose bit is set in x, or a coin cell whose bit is set in ω. -/
def cfg (x ω : ℕ) : Config := fun p => on K.real x (K.red p) || on K.coin ω (K.red p)

/-- The bit mask of a predicate on the indices below n. -/
def bits (b : ℕ → Bool) : ℕ → ℕ
  | 0 => 0
  | n + 1 => bits b n + (if b n then 2 ^ n else 0)

/-- **The next state of the real cells**: one generation of `Gump.step` on `cfg x ω`, read at the real
cells. -/
def next (x ω : ℕ) : ℕ := bits (fun i => step (K.cfg x ω) (K.cell i)) K.A

/-- The probability of the coin pattern ω when the coins are independent and coin j shows heads with
probability ρ j. -/
def weight (ρ : ℕ → ℚ) (ω : ℕ) : ℚ := ∏ j ∈ range K.M, if ω.testBit j then ρ j else 1 - ρ j

/-- **The transition matrix of the skin chain**: P(x, y) is the probability that the real cells are in state
y one generation after x, the coins being independent with biases ρ. -/
def P (ρ : ℕ → ℚ) : Matrix (Fin (2 ^ K.A)) (Fin (2 ^ K.A)) ℚ :=
  fun x y => ∑ ω ∈ range (2 ^ K.M), if K.next x ω = y then K.weight ρ ω else 0

/-! ### Bit masks -/

theorem bits_lt (b : ℕ → Bool) : ∀ n, bits b n < 2 ^ n
  | 0 => by simp [bits]
  | n + 1 => by
      have := bits_lt b n
      rw [bits, pow_succ]
      split <;> omega

theorem testBit_bits (b : ℕ → Bool) : ∀ n j, (bits b n).testBit j = (decide (j < n) && b j)
  | 0, j => by simp [bits]
  | n + 1, j => by
      have ih := testBit_bits b n
      have hlt := bits_lt b n
      rw [bits]
      rcases Nat.lt_trichotomy j n with hj | rfl | hj
      · have e : (bits b n + if b n = true then 2 ^ n else 0).testBit j = (bits b n).testBit j := by
          split
          · rw [Nat.add_comm]; exact Nat.testBit_two_pow_add_gt hj _
          · rfl
        rw [e, ih]
        simp [hj, Nat.lt_succ_of_lt hj]
      · cases hb : b j with
        | false => simp [ih]
        | true =>
          simp only [ite_true]
          rw [Nat.add_comm, Nat.testBit_two_pow_add_eq, ih]
          simp
      · have h1 : (bits b n + if b n = true then 2 ^ n else 0) < 2 ^ j := by
          have h2 : 2 ^ (n + 1) ≤ 2 ^ j := Nat.pow_le_pow_right (by norm_num) hj
          rw [pow_succ] at h2
          split <;> omega
        rw [Nat.testBit_lt_two_pow h1]
        have : ¬ j < n + 1 := by omega
        simp [this]

theorem bits_congr {b b' : ℕ → Bool} : ∀ n, (∀ i < n, b i = b' i) → bits b n = bits b' n
  | 0, _ => rfl
  | n + 1, h => by
      rw [bits, bits, bits_congr n (fun i hi => h i (Nat.lt_succ_of_lt hi)), h n (Nat.lt_succ_self n)]

theorem bits_testBit {x n : ℕ} (hx : x < 2 ^ n) : bits (fun i => x.testBit i) n = x := by
  apply Nat.eq_of_testBit_eq
  intro j
  rw [testBit_bits]
  by_cases hj : j < n
  · simp [hj]
  · have : x < 2 ^ j := lt_of_lt_of_le hx (Nat.pow_le_pow_right (by norm_num) (by omega))
    simp [hj, Nat.testBit_lt_two_pow this]

theorem bits_eq_zero {b : ℕ → Bool} {n : ℕ} (h : ∀ i < n, b i = false) : bits b n = 0 := by
  apply Nat.eq_of_testBit_eq
  intro j
  rw [testBit_bits, Nat.zero_testBit]
  by_cases hj : j < n
  · simp [h j hj]
  · simp [hj]

theorem next_lt (x ω : ℕ) : K.next x ω < 2 ^ K.A := bits_lt _ _

theorem next_testBit (x ω : ℕ) {i : ℕ} (hi : i < K.A) :
    (K.next x ω).testBit i = step (K.cfg x ω) (K.cell i) := by
  rw [next, testBit_bits]; simp [hi]

theorem mod_two_pow_eq_zero_iff (x F : ℕ) : x % 2 ^ F = 0 ↔ ∀ i < F, x.testBit i = false := by
  constructor
  · intro h i hi
    have := Nat.testBit_mod_two_pow x F i
    rw [h, Nat.zero_testBit] at this
    simpa [hi] using this.symm
  · intro h
    apply Nat.eq_of_testBit_eq
    intro i
    rw [Nat.testBit_mod_two_pow, Nat.zero_testBit]
    by_cases hi : i < F
    · simp [h i hi]
    · simp [hi]

/-! ### The coins are independent -/

/-- The sum over all bit masks of a product over the bits is the product of the sums. -/
theorem sum_prod_bits (g : ℕ → Bool → ℚ) : ∀ n : ℕ,
    ∑ ω ∈ range (2 ^ n), ∏ j ∈ range n, g j (ω.testBit j) = ∏ j ∈ range n, (g j false + g j true)
  | 0 => by simp
  | n + 1 => by
      rw [pow_succ, mul_two, sum_range_add, prod_range_succ, ← sum_prod_bits g n, mul_add, sum_mul, sum_mul,
        ← sum_add_distrib, ← sum_add_distrib]
      refine sum_congr rfl fun y hy => ?_
      have hy' : y < 2 ^ n := mem_range.mp hy
      have hb : y.testBit n = false := Nat.testBit_lt_two_pow hy'
      have hb2 : (2 ^ n + y).testBit n = true := by
        rw [Nat.testBit_two_pow_add_eq, hb]; rfl
      have hlow : ∀ i < n, (2 ^ n + y).testBit i = y.testBit i := fun i hi =>
        Nat.testBit_two_pow_add_gt hi y
      have hprod : ∏ j ∈ range n, g j ((2 ^ n + y).testBit j) = ∏ j ∈ range n, g j (y.testBit j) :=
        prod_congr rfl (fun i hi => by rw [hlow i (mem_range.mp hi)])
      rw [prod_range_succ, prod_range_succ, hb, hb2, hprod]

/-- The weights of the coin patterns sum to 1. -/
theorem weight_sum (ρ : ℕ → ℚ) : ∑ ω ∈ range (2 ^ K.M), K.weight ρ ω = 1 := by
  have := sum_prod_bits (fun j b => if b then ρ j else 1 - ρ j) K.M
  simp only [Bool.false_eq_true, ite_false, ite_true, sub_add_cancel, prod_const_one] at this
  exact this

/-- The probability of one coin's face. -/
def bern (r : ℚ) (b : Bool) : ℚ := if b then r else 1 - r

/-- **The coins are independent with biases ρ.** Fix the faces of any of the coins (`c j = some b`: coin j
shows b; `none`: coin j is free). The total weight of the coin patterns that agree is the product of the
fixed coins' probabilities. -/
theorem weight_cylinder (ρ : ℕ → ℚ) (c : ℕ → Option Bool) :
    ∑ ω ∈ range (2 ^ K.M), (if ∀ j ∈ range K.M, ∀ b, c j = some b → ω.testBit j = b then K.weight ρ ω else 0) =
      ∏ j ∈ range K.M, (match c j with | none => 1 | some b => bern (ρ j) b) := by
  have h := sum_prod_bits
    (fun j b => if (∀ b', c j = some b' → b = b') then bern (ρ j) b else 0) K.M
  rw [show (∏ j ∈ range K.M, (match c j with | none => 1 | some b => bern (ρ j) b)) =
      ∏ j ∈ range K.M, ((if (∀ b', c j = some b' → false = b') then bern (ρ j) false else 0) +
        (if (∀ b', c j = some b' → true = b') then bern (ρ j) true else 0)) from ?_, ← h]
  · refine sum_congr rfl fun ω _ => ?_
    rw [prod_ite_zero]
    rfl
  · refine prod_congr rfl fun j _ => ?_
    cases hc : c j with
    | none => simp [bern]
    | some b => cases b <;> simp [bern]

/-- P(x, y) is the total weight of the coin patterns that send x to y. -/
theorem P_eq_filter (ρ : ℕ → ℚ) (x y : Fin (2 ^ K.A)) :
    K.P ρ x y = ∑ ω ∈ (range (2 ^ K.M)).filter (fun ω => K.next x ω = y), K.weight ρ ω := by
  rw [P, sum_filter]

theorem weight_nonneg {ρ : ℕ → ℚ} (h0 : ∀ j, 0 ≤ ρ j) (h1 : ∀ j, ρ j ≤ 1) (ω : ℕ) : 0 ≤ K.weight ρ ω :=
  prod_nonneg fun j _ => by split <;> linarith [h0 j, h1 j]

theorem weight_pos {ρ : ℕ → ℚ} (h0 : ∀ j, 0 < ρ j) (h1 : ∀ j, ρ j < 1) (ω : ℕ) : 0 < K.weight ρ ω :=
  prod_pos fun j _ => by split <;> linarith [h0 j, h1 j]

theorem P_nonneg {ρ : ℕ → ℚ} (h0 : ∀ j, 0 ≤ ρ j) (h1 : ∀ j, ρ j ≤ 1) (x y : Fin (2 ^ K.A)) :
    0 ≤ K.P ρ x y :=
  sum_nonneg fun ω _ => by split <;> [exact K.weight_nonneg h0 h1 ω; exact le_refl _]

/-- **The rows of P sum to 1.** -/
theorem P_row_sum (ρ : ℕ → ℚ) (x : Fin (2 ^ K.A)) : ∑ y, K.P ρ x y = 1 := by
  simp only [P]
  rw [sum_comm, ← K.weight_sum ρ]
  refine sum_congr rfl fun ω _ => ?_
  rw [sum_eq_single (⟨K.next x ω, K.next_lt x ω⟩ : Fin (2 ^ K.A))]
  · simp
  · intro y _ hy
    split_ifs with h
    · exact absurd (Fin.ext h.symm) hy
    · rfl
  · intro h; exact absurd (mem_univ _) h

/-- If every coin pattern sends x to y, then P(x, y) = 1. -/
theorem P_eq_one {ρ : ℕ → ℚ} {x y : Fin (2 ^ K.A)} (h : ∀ ω, K.next x ω = y) : K.P ρ x y = 1 := by
  rw [P, ← K.weight_sum ρ]
  exact sum_congr rfl fun ω _ => by simp [h ω]

/-- A transition of positive probability is made by some coin pattern. -/
theorem exists_of_P_ne_zero {ρ : ℕ → ℚ} {x y : Fin (2 ^ K.A)} (h : K.P ρ x y ≠ 0) :
    ∃ ω, K.next x ω = y := by
  by_contra hc
  push Not at hc
  exact h (sum_eq_zero fun ω _ => by simp [hc ω])

/-- A coin pattern gives its transition positive probability, when every bias is strictly inside (0, 1). -/
theorem P_pos_of_next {ρ : ℕ → ℚ} (h0 : ∀ j, 0 < ρ j) (h1 : ∀ j, ρ j < 1) {x y : Fin (2 ^ K.A)} {ω : ℕ}
    (hω : ω < 2 ^ K.M) (h : K.next x ω = y) : 0 < K.P ρ x y := by
  refine lt_of_lt_of_le (K.weight_pos h0 h1 ω) ?_
  have : K.weight ρ ω = if K.next x ω = (y : ℕ) then K.weight ρ ω else 0 := by simp [h]
  rw [this]
  exact single_le_sum (f := fun ω => if K.next x ω = (y : ℕ) then K.weight ρ ω else 0)
    (fun ω _ => by split <;> [exact (K.weight_pos h0 h1 ω).le; exact le_refl _]) (mem_range.mpr hω)

/-! ### The empty state is absorbing; a dead face stays dead -/

theorem on_iff (l : List Pt) (m : ℕ) (q : Pt) :
    on l m q = true ↔ ∃ i < l.length, l.getD i ⟨0, 0, 0⟩ = q ∧ m.testBit i = true := by
  simp [on, List.any_eq_true]

theorem on_zero (l : List Pt) (q : Pt) : on l 0 q = false := by
  rw [← Bool.not_eq_true, on_iff]
  rintro ⟨i, -, -, h⟩
  simp at h

/-- Is q a coin cell? -/
def isCoin (q : Pt) : Bool := (List.range K.M).any fun j => K.coinCell j == q

theorem isCoin_of_on {ω : ℕ} {q : Pt} (h : on K.coin ω q = true) : K.isCoin q = true := by
  obtain ⟨j, hj, hq, -⟩ := (on_iff _ _ _).mp h
  simp only [isCoin, List.any_eq_true, List.mem_range, beq_iff_eq]
  exact ⟨j, hj, hq⟩

/-- **The empty state is absorbing whenever no real cell is a coin cell and every real cell has at most three
neighbours that are coin cells** (a birth needs four live neighbours): every coin pattern sends ∅ to ∅. -/
theorem empty_of_three
    (h : ∀ i < K.A, K.isCoin (K.red (K.cell i)) = false ∧
      (nbrs (K.cell i)).countP (fun q => K.isCoin (K.red q)) ≤ 3) (ω : ℕ) : K.next 0 ω = 0 := by
  refine bits_eq_zero fun i hi => ?_
  obtain ⟨h1, h2⟩ := h i hi
  have hc : ∀ q, K.cfg 0 ω q = true → K.isCoin (K.red q) = true := by
    intro q hq
    simp only [cfg, on_zero, Bool.false_or] at hq
    exact K.isCoin_of_on hq
  apply step_dead_of_count_le_three
  · cases hq : K.cfg 0 ω (K.cell i) with
    | false => rfl
    | true => rw [hc _ hq] at h1; contradiction
  · refine le_trans ?_ h2
    unfold count
    exact List.countP_mono_left fun q _ hq => hc q hq

/-- A skin is *layered* at level L along the body diagonal δ: representatives stay in their layer, and the
coin cells lie at δ·c ≤ L. -/
structure Layered (δ : Diag) (L : ℤ) : Prop where
  red_dot : ∀ p, δ.dot (K.red p) = δ.dot p
  coin_le : ∀ j < K.M, δ.dot (K.coinCell j) ≤ L

variable {K}

/-- In a layered skin, the configuration is dead above every level C ≥ L above which the state is dead. -/
theorem Layered.deadOn {δ : Diag} {L : ℤ} (h : K.Layered δ L) {C : ℤ} (hC : L ≤ C) {x : ℕ}
    (hx : ∀ i < K.A, x.testBit i = true → δ.dot (K.cell i) ≤ C) (ω : ℕ) :
    DeadOn (K.cfg x ω) (above δ C) := by
  intro p hp
  have hp' : C < δ.dot p := by simpa [above] using hp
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

/-- **A state dead above a level stays dead above it** (T2 for the skin): in a layered skin, if no real cell
above the level C ≥ L is alive in x, none is alive one generation later, whatever the coins show. -/
theorem Layered.dead_above {δ : Diag} {L : ℤ} (h : K.Layered δ L) {C : ℤ} (hC : L ≤ C) {x : ℕ}
    (hx : ∀ i < K.A, x.testBit i = true → δ.dot (K.cell i) ≤ C) (ω : ℕ) :
    ∀ i < K.A, (K.next x ω).testBit i = true → δ.dot (K.cell i) ≤ C := by
  intro i hi hb
  by_contra hlt
  rw [K.next_testBit x ω hi] at hb
  have := (above_sealed δ C).step_dead (h.deadOn hC hx ω) (K.cell i) (by simp [above]; omega)
  rw [this] at hb
  contradiction

/-- **The empty state is absorbing** in every layered skin whose real cells lie above the coins: every coin
pattern sends ∅ to ∅. -/
theorem Layered.next_empty {δ : Diag} {L : ℤ} (h : K.Layered δ L)
    (hreal : ∀ i < K.A, L < δ.dot (K.cell i)) (ω : ℕ) : K.next 0 ω = 0 := by
  apply Nat.eq_of_testBit_eq
  intro i
  rw [Nat.zero_testBit]
  by_cases hi : i < K.A
  · rw [← Bool.not_eq_true]
    intro hb
    have := h.dead_above (le_refl L) (x := 0) (fun i _ hb => by simp at hb) ω i hi hb
    have := hreal i hi
    omega
  · rw [next, testBit_bits]; simp [hi]

/-- P(∅, ∅) = 1 in every layered skin whose real cells lie above the coins. -/
theorem Layered.empty_absorbing {δ : Diag} {L : ℤ} (h : K.Layered δ L)
    (hreal : ∀ i < K.A, L < δ.dot (K.cell i)) (ρ : ℕ → ℚ) :
    K.P ρ ⟨0, Nat.pos_of_ne_zero (by positivity)⟩ ⟨0, Nat.pos_of_ne_zero (by positivity)⟩ = 1 :=
  K.P_eq_one fun ω => h.next_empty hreal ω

/-- **A dead face stays dead.** In a layered skin whose first F real cells are exactly those above the level
C ≥ L (the face, or the top layers): if they are all dead in x (x % 2^F = 0), they are all dead one generation
later, whatever the coins show. -/
theorem Layered.face_closed {δ : Diag} {L : ℤ} (h : K.Layered δ L) {C : ℤ} (hC : L ≤ C) {F : ℕ}
    (hlow : ∀ i < K.A, F ≤ i → δ.dot (K.cell i) ≤ C) (hhigh : ∀ i < K.A, i < F → C < δ.dot (K.cell i))
    {x : ℕ} (hx : x % 2 ^ F = 0) (ω : ℕ) : K.next x ω % 2 ^ F = 0 := by
  rw [mod_two_pow_eq_zero_iff] at hx ⊢
  intro i hi
  by_cases hiA : i < K.A
  · rw [← Bool.not_eq_true]
    intro hb
    have := h.dead_above hC (x := x) (fun k hk hb => by
      by_cases hkF : k < F
      · rw [hx k hkF] at hb; contradiction
      · exact hlow k hk (by omega)) ω i hiA hb
    have := hhigh i hiA hi
    omega
  · rw [next, testBit_bits]; simp [hiA]

/-! ### A firewall: live cells more than three layers above the coins never feel them -/

/-- **A state whose live cells all lie more than three layers above the coins evolves as if every coin showed
tails** (T3 for the skin: the three layers L < s ≤ L + 6 are dead and stay dead). -/
theorem Layered.next_of_firewall {δ : Diag} {L : ℤ} (h : K.Layered δ L)
    (hreal : ∀ i < K.A, L < δ.dot (K.cell i)) {x : ℕ}
    (hx : ∀ i < K.A, x.testBit i = true → L + 6 < δ.dot (K.cell i)) (ω : ℕ) :
    K.next x ω = K.next x 0 := by
  have hcoin : ∀ (ω : ℕ) (q : Pt), L < δ.dot q → on K.coin ω (K.red q) = false := by
    intro ω q hq
    rw [← Bool.not_eq_true]
    intro hon
    obtain ⟨j, hj, hc, -⟩ := (on_iff _ _ _).mp hon
    have := h.coin_le j hj
    rw [show K.coinCell j = K.red q from hc, h.red_dot] at this
    omega
  have hband : ∀ ω : ℕ, DeadOn (K.cfg x ω) (band δ L) := by
    intro ω p hp
    have hp' : L < δ.dot p ∧ δ.dot p ≤ L + 6 := by simpa [band] using hp
    simp only [cfg, hcoin ω p hp'.1, Bool.or_false]
    rw [← Bool.not_eq_true]
    intro hon
    obtain ⟨i, hi, hc, hb⟩ := (on_iff _ _ _).mp hon
    have := hx i hi hb
    rw [show K.cell i = K.red p from hc, h.red_dot] at this
    omega
  refine bits_congr _ fun i hi => ?_
  by_cases hi4 : L + 4 < δ.dot (K.cell i)
  · -- neither the cell nor any neighbour is a coin cell
    have hsame : ∀ q, L < δ.dot q → K.cfg x ω q = K.cfg x 0 q := by
      intro q hq
      simp only [cfg, hcoin ω q hq, hcoin 0 q hq]
    simp only [step, count]
    rw [hsame _ (by omega)]
    congr 2
    apply List.countP_congr
    intro q hq
    simp only [nbrs, List.mem_map] at hq
    obtain ⟨o, ho, rfl⟩ := hq
    have := dot_offset_ge_neg_four (K.cell i).axis δ o ho
    rw [hsame _ (by rw [Diag.dot_add]; omega)]
  · -- the cell lies in the three dead layers
    have hin : band δ L (K.cell i) = true := by
      have := hreal i hi
      simp [band]; omega
    rw [(band_sealed δ L).step_dead (hband ω) _ hin, (band_sealed δ L).step_dead (hband 0) _ hin]

/-- **A still life above a firewall is fixed with probability 1.** In a layered skin whose real cells lie above
the coins, a state x that is fixed when every coin shows tails and whose live cells all lie more than three
layers above the coins has P(x, x) = 1: no coin can reach it. -/
theorem Layered.still_of_firewall {δ : Diag} {L : ℤ} (h : K.Layered δ L)
    (hreal : ∀ i < K.A, L < δ.dot (K.cell i)) (x : Fin (2 ^ K.A))
    (hx : ∀ i < K.A, (x : ℕ).testBit i = true → L + 6 < δ.dot (K.cell i))
    (hfix : K.next x 0 = x) (ρ : ℕ → ℚ) : K.P ρ x x = 1 :=
  K.P_eq_one fun ω => by rw [h.next_of_firewall hreal hx ω, hfix]

end Skin
end Gump
