/-
The line face of `research/blast/b2free/PROOF.md` (§0, §1) as a skin of `SkinDef.lean`, and its kernel in closed
form, proved against `Gump.step` for every ring length L ≥ 1.

The object. The cells p_j = (1, 2j, -2j) of gump's lattice (normal axis x, layer x + y + z = 1), j ∈ ℤ, closed into
a ring of L cells by the period (0, 2L, -2L): the configuration of the whole lattice repeats under that translation,
and a point is read through its representative `red L p` (the one with 0 ≤ y < 2L). The real cells are
p_0, …, p_{L-1}; the coin cells are the 3L cells beneath them (two one layer in, one two layers in), reduced;
every other point (the other cells of the layer, everything above, everything deeper) is dead. This is a free
`Skin` with that `red`: `line L`. Coin 3j + k is the k-th cell beneath p_j (k = 0, 1 one layer in; k = 2 two
layers in), so the bias of coin m is ρ1 for m % 3 ≠ 2 and ρ2 for m % 3 = 2 (`bias`).

Proved here, for every L ≥ 1 (the paper takes L ≥ 3):
  `line_step`        **Lemma 1 against `Gump.step`**: one generation of gump on `cfg x ω`, read at p_i, is
                     "alive iff x[i-1] + x[i] + x[i+1] + b_i ≥ 4", b_i the number of heads among coins 3i, 3i+1,
                     3i+2, indices of x modulo L (no crowding: n ≤ 5);
  `line_next_testBit` the same for the skin's `next`;
  `next_zero`        all coins tails kill every cell (s ≤ 3);
  `dry_stays`        (D): a cell whose closed neighbourhood is dead is dead next, whatever the coins;
  `open_lives`       (O): a cell whose three coins are heads and whose closed neighbourhood has a live cell is
                     alive next.
-/
import GumpMath.SkinChain

set_option linter.unusedSectionVars false

namespace Gump
namespace RowLife
open Finset Skin

/-! ### The skin -/

/-- **Reduction modulo the ring's period (0, 2L, -2L)**: the representative with 0 ≤ y < 2L. -/
def red (L : ℕ) (p : Pt) : Pt := ⟨p.x, p.y % (2 * (L : ℤ)), p.y + p.z - p.y % (2 * (L : ℤ))⟩

/-- The cell p_j = (1, 2j, -2j) of the line. -/
def lcell (j : ℤ) : Pt := ⟨1, 2 * j, -2 * j⟩

/-- The three cells beneath p_j: (0, 2j-1, -2j) and (0, 2j, -2j-1) one layer in, (1, 2j-2, -2j-2) two layers in. -/
def under (j : ℤ) : ℕ → Pt
  | 0 => ⟨0, 2 * j - 1, -2 * j⟩
  | 1 => ⟨0, 2 * j, -2 * j - 1⟩
  | _ => ⟨1, 2 * j - 2, -2 * j - 2⟩

/-- Coin m is the (m % 3)-th cell beneath p_{m / 3}, reduced. -/
def coinPt (L m : ℕ) : Pt := red L (under (m / 3 : ℕ) (m % 3))

/-- **The line of L cells as a skin**: real cells p_0, …, p_{L-1}; coins the 3L cells beneath; read modulo the
period (0, 2L, -2L). -/
def line (L : ℕ) : Skin where
  real := (List.range L).map fun j : ℕ => lcell (j : ℤ)
  coin := (List.range (3 * L)).map (coinPt L)
  red := red L

/-- The coin biases: ρ1 for the two coins one layer in, ρ2 for the coin two layers in. -/
def bias (ρ1 ρ2 : ℚ) (m : ℕ) : ℚ := if m % 3 = 2 then ρ2 else ρ1

/-- 1 if bit i of z is set, else 0. -/
def bit (z i : ℕ) : ℕ := if z.testBit i then 1 else 0

theorem bit_le_one (z i : ℕ) : bit z i ≤ 1 := by unfold bit; split <;> omega

/-! ### Reading the lists -/

theorem on_map (f : ℕ → Pt) (n m : ℕ) (q : Pt) :
    on ((List.range n).map f) m q = true ↔ ∃ i < n, f i = q ∧ m.testBit i = true := by
  rw [on_iff]
  constructor
  · rintro ⟨i, hi, hq, hb⟩
    simp only [List.length_map, List.length_range] at hi
    refine ⟨i, hi, ?_, hb⟩
    rw [← hq]; simp [List.getD_eq_getElem?_getD, hi]
  · rintro ⟨i, hi, hq, hb⟩
    refine ⟨i, by simpa using hi, ?_, hb⟩
    rw [← hq]; simp [List.getD_eq_getElem?_getD, hi]

theorem on_map_eq {f : ℕ → Pt} {n m k : ℕ} {q : Pt} (hk : k < n) (hq : f k = q)
    (hinj : ∀ i < n, f i = q → i = k) : on ((List.range n).map f) m q = m.testBit k := by
  cases hb : m.testBit k with
  | true => exact (on_map f n m q).mpr ⟨k, hk, hq, hb⟩
  | false =>
    rw [← Bool.not_eq_true, on_map]
    rintro ⟨i, hi, hfi, hbi⟩
    rw [hinj i hi hfi, hb] at hbi
    contradiction

theorem on_map_false {f : ℕ → Pt} {n m : ℕ} {q : Pt} (h : ∀ i < n, f i ≠ q) :
    on ((List.range n).map f) m q = false := by
  rw [← Bool.not_eq_true, on_map]
  rintro ⟨i, hi, hfi, -⟩
  exact h i hi hfi

/-! ### The reduction -/

/-- x + y + z of a point (its layer). -/
def lay (p : Pt) : ℤ := p.x + p.y + p.z

@[simp] theorem red_x (L : ℕ) (p : Pt) : (red L p).x = p.x := rfl

@[simp] theorem lay_red (L : ℕ) (p : Pt) : lay (red L p) = lay p := by
  simp only [lay, red]; ring

theorem red_lcell (L : ℕ) (hL : 0 < L) (j : ℤ) : red L (lcell j) = lcell (j % L) := by
  have h2 : (2 : ℤ) * j % (2 * (L : ℤ)) = 2 * (j % L) :=
    Int.mul_emod_mul_of_pos _ _ (by norm_num)
  simp only [red, lcell, h2, Pt.mk.injEq, true_and]
  ring

theorem emod_inj {a b m : ℤ} (hm : 0 < m) (h : a % m = b % m) (hab : |a - b| < m) : a = b := by
  have hd : m ∣ a - b := by
    have : (a - b) % m = 0 := by rw [Int.sub_emod, h, sub_self, Int.zero_emod]
    exact Int.dvd_of_emod_eq_zero this
  have := Int.eq_zero_of_abs_lt_dvd hd hab
  linarith

theorem lcell_inj {i j : ℤ} (h : lcell i = lcell j) : i = j := by
  simp only [lcell, Pt.mk.injEq] at h; omega

theorem coin_x_lay (L m : ℕ) :
    ((coinPt L m).x = 0 ∧ lay (coinPt L m) = -1) ∨ ((coinPt L m).x = 1 ∧ lay (coinPt L m) = -3) := by
  unfold coinPt
  rw [red_x, lay_red]
  have : m % 3 = 0 ∨ m % 3 = 1 ∨ m % 3 = 2 := by omega
  rcases this with h | h | h <;> rw [h] <;> simp [under, lay] <;> ring

theorem two_emod_parity (L : ℕ) (a : ℤ) : a % (2 * (L : ℤ)) % 2 = a % 2 :=
  Int.emod_emod_of_dvd a (dvd_mul_right 2 _)

/-- The 3L coins are distinct cells. -/
theorem coinPt_inj (L : ℕ) (hL : 0 < L) {m m' : ℕ} (hm : m < 3 * L) (hm' : m' < 3 * L)
    (h : coinPt L m = coinPt L m') : m = m' := by
  have hL' : (0 : ℤ) < 2 * L := by positivity
  have hj : m / 3 < L := by omega
  have hj' : m' / 3 < L := by omega
  have hk : m % 3 = 0 ∨ m % 3 = 1 ∨ m % 3 = 2 := by omega
  have hk' : m' % 3 = 0 ∨ m' % 3 = 1 ∨ m' % 3 = 2 := by omega
  have hd : m = 3 * (m / 3) + m % 3 := (Nat.div_add_mod m 3).symm
  have hd' : m' = 3 * (m' / 3) + m' % 3 := (Nat.div_add_mod m' 3).symm
  unfold coinPt at h
  have hx := congrArg Pt.x h
  have hy := congrArg Pt.y h
  have hz := congrArg lay h
  simp only [red_x, lay_red] at hx hz
  simp only [red] at hy
  have hp := congrArg (· % 2) hy
  simp only [two_emod_parity] at hp
  set j := m / 3 with hjdef
  set j' := m' / 3 with hj'def
  rcases hk with hk | hk | hk <;> rcases hk' with hk' | hk' | hk' <;>
    simp only [hk, hk', under, lay] at hx hy hz hp
  all_goals first
    | omega
    | (have := emod_inj hL' hy (by rw [abs_lt]; constructor <;> omega); omega)

/-! ### The closed form (Lemma 1 of the paper) -/

theorem toNat_mod (n L : ℕ) : (((n : ℤ)) % (L : ℤ)).toNat = n % L := by
  rw [← Int.natCast_mod]; exact Int.toNat_natCast _

theorem pt_add_mk (a b c d e f : ℤ) : (⟨a, b, c⟩ : Pt) + ⟨d, e, f⟩ = ⟨a + d, b + e, c + f⟩ := rfl

theorem rule_le_five (a : Bool) {n : ℕ} (h : n ≤ 5) :
    rule a n = decide (4 ≤ (if a then 1 else 0) + n) := by
  interval_cases n <;> cases a <;> decide

theorem lcell_isCell (j : ℤ) : (lcell j).isCell = true := by
  simp [lcell, Pt.isCell, Int.mul_emod_right, Int.neg_emod_two]

theorem lcell_axis (j : ℤ) : (lcell j).axis = .X := by
  simp [lcell, Pt.axis]

section Cfg
variable {L : ℕ} (hL : 0 < L) (x ω : ℕ)
include hL

/-- A point whose (x, layer) is neither that of a line cell nor that of a coin is dead in `cfg`. -/
theorem cfg_dead {q : Pt} (hr : ¬ (q.x = 1 ∧ lay q = 1)) (hc0 : ¬ (q.x = 0 ∧ lay q = -1))
    (hc1 : ¬ (q.x = 1 ∧ lay q = -3)) : (line L).cfg x ω q = false := by
  simp only [Skin.cfg, line, Bool.or_eq_false_iff]
  constructor
  · refine on_map_false fun i _ he => hr ?_
    rw [← red_x L q, ← lay_red L q, ← he]
    simp [lcell, lay]
  · refine on_map_false fun i _ he => ?_
    have := coin_x_lay L i
    rw [he, red_x, lay_red] at this
    tauto

/-- A point that reduces to a line cell is read from the state. -/
theorem cfg_line (j : ℤ) : (line L).cfg x ω (lcell j) = x.testBit (j % L).toNat := by
  have hj0 : 0 ≤ j % L := Int.emod_nonneg _ (by positivity)
  have hj1 : j % L < L := Int.emod_lt_of_pos _ (by positivity)
  simp only [Skin.cfg, line]
  rw [red_lcell L hL, on_map_eq (k := (j % L).toNat) (by omega)
    (by simp only [lcell]; congr 2 <;> omega) (fun i _ h => by have := lcell_inj h; omega)]
  have : on ((List.range (3 * L)).map (coinPt L)) ω (lcell (j % ↑L)) = false := by
    refine on_map_false fun i _ he => ?_
    have := coin_x_lay L i
    rw [he] at this
    simp [lcell, lay] at this
  rw [this, Bool.or_false]

/-- A point beneath p_i is read from its coin. -/
theorem cfg_under (i : ℕ) (hi : i < L) (k : ℕ) (hk : k < 3) :
    (line L).cfg x ω (under i k) = ω.testBit (3 * i + k) := by
  have hm : (3 * i + k) / 3 = i := by omega
  have hm' : (3 * i + k) % 3 = k := by omega
  have hpt : coinPt L (3 * i + k) = red L (under i k) := by simp only [coinPt, hm, hm']
  simp only [Skin.cfg, line]
  rw [on_map_eq (k := 3 * i + k) (by omega) hpt
    (fun m hm3 h => coinPt_inj L hL hm3 (by omega) (h.trans hpt.symm))]
  have : on ((List.range L).map fun j : ℕ => lcell (j : ℤ)) x (red L (under i k)) = false := by
    refine on_map_false fun j _ he => ?_
    have h1 := congrArg Pt.x he
    have h2 := congrArg lay he
    simp only [red_x, lay_red] at h1 h2
    have : k = 0 ∨ k = 1 ∨ k = 2 := by omega
    rcases this with rfl | rfl | rfl <;> simp [lcell, under, lay] at h1 h2 <;> omega
  rw [this, Bool.false_or]

end Cfg

/-- **Lemma 1 of the paper, against `Gump.step`.** On the ring of L ≥ 1 cells with coins ω, gump's rule makes p_i
alive iff x[i-1] + x[i] + x[i+1] + b_i ≥ 4, where b_i is the number of heads among the three coins beneath p_i and
the indices of x are taken modulo L. -/
theorem line_step {L : ℕ} (hL : 0 < L) (x ω : ℕ) {i : ℕ} (hi : i < L) :
    step ((line L).cfg x ω) (lcell i) =
      decide (4 ≤ bit x ((i + L - 1) % L) + bit x i + bit x ((i + 1) % L) +
        (bit ω (3 * i) + bit ω (3 * i + 1) + bit ω (3 * i + 2))) := by
  have hnb : nbrs (lcell i) = (offsets .X).map (lcell i + ·) := by rw [nbrs, lcell_axis]
  -- the twelve neighbours
  have e1 : (line L).cfg x ω (lcell i + ⟨0, 2, 2⟩) = false :=
    cfg_dead hL x ω (by simp [lcell, lay] <;> omega) (by simp [lcell]) (by simp [lcell, lay] <;> omega)
  have e2 : (line L).cfg x ω (lcell i + ⟨0, 2, -2⟩) = x.testBit ((i + 1) % L) := by
    have : lcell i + ⟨0, 2, -2⟩ = lcell ((i : ℤ) + 1) := by simp only [lcell, pt_add_mk, Pt.mk.injEq]; refine ⟨by ring, by ring, by ring⟩
    rw [this, cfg_line hL, show ((i : ℤ) + 1) = ((i + 1 : ℕ) : ℤ) by push_cast; ring, toNat_mod]
  have e3 : (line L).cfg x ω (lcell i + ⟨0, -2, 2⟩) = x.testBit ((i + L - 1) % L) := by
    have : lcell i + ⟨0, -2, 2⟩ = lcell ((i : ℤ) - 1) := by simp only [lcell, pt_add_mk, Pt.mk.injEq]; refine ⟨by ring, by ring, by ring⟩
    rw [this, cfg_line hL, show (i : ℤ) - 1 = ((i + L - 1 : ℕ) : ℤ) + (-1) * (L : ℤ) by omega,
      Int.add_mul_emod_self_right, toNat_mod]
  have e4 : (line L).cfg x ω (lcell i + ⟨0, -2, -2⟩) = ω.testBit (3 * i + 2) := by
    have : lcell i + ⟨0, -2, -2⟩ = under i 2 := by simp only [lcell, under, pt_add_mk, Pt.mk.injEq]; refine ⟨by ring, by ring, by ring⟩
    rw [this, cfg_under hL x ω i hi 2 (by norm_num)]
  have e5 : (line L).cfg x ω (lcell i + ⟨1, 1, 0⟩) = false :=
    cfg_dead hL x ω (by simp [lcell]) (by simp [lcell]) (by simp [lcell])
  have e6 : (line L).cfg x ω (lcell i + ⟨1, -1, 0⟩) = false :=
    cfg_dead hL x ω (by simp [lcell]) (by simp [lcell]) (by simp [lcell])
  have e7 : (line L).cfg x ω (lcell i + ⟨-1, 1, 0⟩) = false :=
    cfg_dead hL x ω (by simp [lcell]) (by simp [lcell, lay] <;> omega) (by simp [lcell])
  have e8 : (line L).cfg x ω (lcell i + ⟨-1, -1, 0⟩) = ω.testBit (3 * i) := by
    have : lcell i + ⟨-1, -1, 0⟩ = under i 0 := by simp only [lcell, under, pt_add_mk, Pt.mk.injEq]; refine ⟨by ring, by ring, by ring⟩
    rw [this, cfg_under hL x ω i hi 0 (by norm_num)]; rfl
  have e9 : (line L).cfg x ω (lcell i + ⟨1, 0, 1⟩) = false :=
    cfg_dead hL x ω (by simp [lcell]) (by simp [lcell]) (by simp [lcell])
  have e10 : (line L).cfg x ω (lcell i + ⟨1, 0, -1⟩) = false :=
    cfg_dead hL x ω (by simp [lcell]) (by simp [lcell]) (by simp [lcell])
  have e11 : (line L).cfg x ω (lcell i + ⟨-1, 0, 1⟩) = false :=
    cfg_dead hL x ω (by simp [lcell]) (by simp [lcell, lay] <;> omega) (by simp [lcell])
  have e12 : (line L).cfg x ω (lcell i + ⟨-1, 0, -1⟩) = ω.testBit (3 * i + 1) := by
    have : lcell i + ⟨-1, 0, -1⟩ = under i 1 := by simp only [lcell, under, pt_add_mk, Pt.mk.injEq]; refine ⟨by ring, by ring, by ring⟩
    rw [this, cfg_under hL x ω i hi 1 (by norm_num)]
  have e0 : (line L).cfg x ω (lcell i) = x.testBit i := by
    rw [cfg_line hL, toNat_mod, Nat.mod_eq_of_lt hi]
  have hcount : count ((line L).cfg x ω) (lcell i) = bit x ((i + L - 1) % L) + bit x ((i + 1) % L) +
      (bit ω (3 * i) + bit ω (3 * i + 1) + bit ω (3 * i + 2)) := by
    simp only [count, hnb, List.countP_map, offsets]
    simp only [List.countP_cons, List.countP_nil, Function.comp_apply, e1, e2, e3, e4, e5, e6, e7, e8, e9,
      e10, e11, e12, bit]
    split_ifs <;> simp_all
  simp only [step, lcell_isCell, Bool.true_and, e0, hcount]
  rw [rule_le_five]
  · simp only [bit]; congr 1; split_ifs <;> simp_all <;> omega
  · have := bit_le_one x ((i + L - 1) % L); have := bit_le_one x ((i + 1) % L)
    have := bit_le_one ω (3 * i); have := bit_le_one ω (3 * i + 1); have := bit_le_one ω (3 * i + 2)
    omega

theorem line_A (L : ℕ) : (line L).A = L := by simp [Skin.A, line]

theorem line_M (L : ℕ) : (line L).M = 3 * L := by simp [Skin.M, line]

theorem line_cell (L : ℕ) {i : ℕ} (hi : i < L) : (line L).cell i = lcell i := by
  simp [Skin.cell, line, List.getD_eq_getElem?_getD, hi]

/-- **Lemma 1 for the skin's next state**: bit i of `next x ω` is "x[i-1] + x[i] + x[i+1] + b_i ≥ 4". -/
theorem line_next_testBit {L : ℕ} (hL : 0 < L) (x ω : ℕ) {i : ℕ} (hi : i < L) :
    ((line L).next x ω).testBit i =
      decide (4 ≤ bit x ((i + L - 1) % L) + bit x i + bit x ((i + 1) % L) +
        (bit ω (3 * i) + bit ω (3 * i + 1) + bit ω (3 * i + 2))) := by
  rw [Skin.next_testBit _ x ω (by rw [line_A]; exact hi), line_cell L hi, line_step hL x ω hi]

/-- The closed neighbourhood of i in x has a live cell. -/
def nbLive (L x i : ℕ) : Prop :=
  x.testBit ((i + L - 1) % L) = true ∨ x.testBit i = true ∨ x.testBit ((i + 1) % L) = true

/-- **(D)**: a cell whose closed neighbourhood is dead is dead next, whatever the coins show. -/
theorem dry_stays {L : ℕ} (hL : 0 < L) (x ω : ℕ) {i : ℕ} (hi : i < L) (h : ¬ nbLive L x i) :
    ((line L).next x ω).testBit i = false := by
  rw [line_next_testBit hL x ω hi]
  simp only [nbLive, not_or, Bool.not_eq_true] at h
  have := bit_le_one ω (3 * i); have := bit_le_one ω (3 * i + 1); have := bit_le_one ω (3 * i + 2)
  simp only [bit, h.1, h.2.1, h.2.2]
  simp only [Bool.false_eq_true, ite_false, decide_eq_false_iff_not, not_le]
  unfold bit at *; omega

/-- **(O)**: a cell whose three coins show heads and whose closed neighbourhood has a live cell is alive next. -/
theorem open_lives {L : ℕ} (hL : 0 < L) (x ω : ℕ) {i : ℕ} (hi : i < L) (h : nbLive L x i)
    (h0 : ω.testBit (3 * i) = true) (h1 : ω.testBit (3 * i + 1) = true) (h2 : ω.testBit (3 * i + 2) = true) :
    ((line L).next x ω).testBit i = true := by
  rw [line_next_testBit hL x ω hi]
  simp only [bit, h0, h1, h2, ite_true, decide_eq_true_eq]
  rcases h with h | h | h <;> simp only [h, ite_true] <;> split_ifs <;> omega

/-- With every coin tails, every cell is dead next. -/
theorem next_zero {L : ℕ} (hL : 0 < L) (x : ℕ) : (line L).next x 0 = 0 := by
  apply Nat.eq_of_testBit_eq
  intro i
  rw [Nat.zero_testBit]
  by_cases hi : i < L
  · rw [line_next_testBit hL x 0 hi]
    simp only [bit, Nat.zero_testBit, Bool.false_eq_true, ite_false, add_zero, decide_eq_false_iff_not, not_le]
    split_ifs <;> omega
  · rw [Skin.next, testBit_bits]; simp [line_A, hi]

/-! ### The coins: products over the three coins of each cell -/

theorem prod_range_three {M : Type*} [CommMonoid M] (f : ℕ → M) : ∀ n : ℕ,
    ∏ j ∈ range (3 * n), f j = ∏ i ∈ range n, (f (3 * i) * f (3 * i + 1) * f (3 * i + 2))
  | 0 => by simp
  | n + 1 => by
      rw [show 3 * (n + 1) = 3 * n + 1 + 1 + 1 by ring, prod_range_succ, prod_range_succ, prod_range_succ,
        prod_range_three f n, prod_range_succ]
      ring

theorem bias_three (ρ1 ρ2 : ℚ) (i : ℕ) :
    bias ρ1 ρ2 (3 * i) = ρ1 ∧ bias ρ1 ρ2 (3 * i + 1) = ρ1 ∧ bias ρ1 ρ2 (3 * i + 2) = ρ2 := by
  simp only [bias]; refine ⟨?_, ?_, ?_⟩ <;> split_ifs <;> first | rfl | omega

/-- The probability that every coin shows tails is β^L, β = (1 - ρ1)²(1 - ρ2). -/
theorem weight_zero (L : ℕ) (ρ1 ρ2 : ℚ) :
    (line L).weight (bias ρ1 ρ2) 0 = ((1 - ρ1) ^ 2 * (1 - ρ2)) ^ L := by
  simp only [Skin.weight, line_M, Nat.zero_testBit, Bool.false_eq_true, ite_false]
  rw [prod_range_three, ← prod_const, card_range]
  refine prod_congr rfl fun i _ => ?_
  obtain ⟨a, b, c⟩ := bias_three ρ1 ρ2 i
  rw [a, b, c]; ring

/-- All three coins of cell i show heads (as a 0/1 number). -/
def heads3 (ω i : ℕ) : ℚ := if ω.testBit (3 * i) && ω.testBit (3 * i + 1) && ω.testBit (3 * i + 2) then 1 else 0

/-- **The coins of different cells are independent**: the probability that all three coins of every cell of A
show heads is (ρ1²ρ2)^|A|. -/
theorem weight_heads (L : ℕ) (ρ1 ρ2 : ℚ) (A : Finset ℕ) (hA : A ⊆ range L) :
    ∑ ω ∈ range (2 ^ (line L).M), (line L).weight (bias ρ1 ρ2) ω * ∏ i ∈ A, heads3 ω i =
      (ρ1 ^ 2 * ρ2) ^ A.card := by
  let g : ℕ → Bool → ℚ := fun j b =>
    (if b then bias ρ1 ρ2 j else 1 - bias ρ1 ρ2 j) * (if j / 3 ∈ A then (if b then 1 else 0) else 1)
  have hsplit : ∀ ω, (line L).weight (bias ρ1 ρ2) ω * ∏ i ∈ A, heads3 ω i =
      ∏ j ∈ range (line L).M, g j (ω.testBit j) := by
    intro ω
    simp only [g, Skin.weight, prod_mul_distrib]
    congr 1
    rw [line_M, prod_range_three, ← prod_subset hA (fun i _ hi => ?_)]
    · refine prod_congr rfl fun i hi => ?_
      have h1 : (3 * i) / 3 = i := by omega
      have h2 : (3 * i + 1) / 3 = i := by omega
      have h3 : (3 * i + 2) / 3 = i := by omega
      simp only [h1, h2, h3, hi, ite_true, heads3]
      cases ω.testBit (3 * i) <;> cases ω.testBit (3 * i + 1) <;> cases ω.testBit (3 * i + 2) <;> simp
    · have h1 : (3 * i) / 3 = i := by omega
      have h2 : (3 * i + 1) / 3 = i := by omega
      have h3 : (3 * i + 2) / 3 = i := by omega
      simp [h1, h2, h3, hi]
  simp only [hsplit]
  rw [Skin.sum_prod_bits g, line_M, prod_range_three]
  rw [← prod_subset hA (s₁ := A) (f := fun i => ρ1 ^ 2 * ρ2) (fun i _ hi => ?_), prod_const]
  · rw [← prod_subset hA (fun i _ hi => ?_)]
    · refine prod_congr rfl fun i hi => ?_
      have h1 : (3 * i) / 3 = i := by omega
      have h2 : (3 * i + 1) / 3 = i := by omega
      have h3 : (3 * i + 2) / 3 = i := by omega
      obtain ⟨a, b, c⟩ := bias_three ρ1 ρ2 i
      simp only [g, h1, h2, h3, hi, ite_true, a, b, c]; simp; ring
    · have h1 : (3 * i) / 3 = i := by omega
      have h2 : (3 * i + 1) / 3 = i := by omega
      have h3 : (3 * i + 2) / 3 = i := by omega
      simp [g, h1, h2, h3, hi]
  · sorry

end RowLife
end Gump
