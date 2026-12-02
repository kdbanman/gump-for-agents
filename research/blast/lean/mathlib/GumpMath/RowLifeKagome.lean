/-
The kagome row R_L of `research/blast/b2free/PROOF.md` (Theorem 2) as a skin, over gump's real **shared** cells
beneath, and its kernel in closed form against `Gump.step`.

The row of L = 2N cells r_m = (m, 1 − m, 0) of the layer x + y + z = 1: two orientations alternating (normal y for m
even, x for m odd), consecutive cells nearest neighbours (perpendicular faces sharing an edge). Closed by the single
period (2N, −2N, 0) (`redR`: the representative with 0 ≤ x < 2N). The cells beneath: for the pair (r_{2k}, r_{2k+1})
(two faces of one cube) five cells, coin 5k + r:
  r = 0: (2k, −2k, −1), one layer in, beneath **both** r_{2k} and r_{2k+1} (shared);
  r = 1: (2k − 1, −2k, 0) one layer in, and r = 2: (2k − 2, 1 − 2k, −2) two layers in, beneath r_{2k} only;
  r = 3: (2k, −2k − 1, 0) one layer in, and r = 4: (2k + 1, −2k − 2, −2) two layers in, beneath r_{2k+1} only.
Every other point is dead. (The paper's row (1 + m, −m, 0) is this one shifted by one cell; there the pairs
(p_{m−1}, p_m), m even, share a coin, here the pairs (r_{2k}, r_{2k+1}).)

  `row_step_Y`, `row_step_X`  **Lemma 1 for the row, against `Gump.step`**: r_m is alive next iff
                              x[m−1] + x[m] + x[m+1] + b_m ≥ 4, b_m the number of heads among its three coins
                              (5k + 1, 5k, 5k + 2 for m = 2k; 5k + 3, 5k, 5k + 4 for m = 2k + 1);
  `coinR_inj`                 the 5N coins are distinct cells.
-/
import GumpMath.RowLifeDef

set_option linter.unusedSectionVars false

namespace Gump
namespace RowLife
namespace Row
open Finset Skin

/-- Reduction modulo the row's period (2N, −2N, 0): the representative with 0 ≤ x < 2N. -/
def redR (N : ℕ) (p : Pt) : Pt := ⟨p.x % (2 * (N : ℤ)), p.x + p.y - p.x % (2 * (N : ℤ)), p.z⟩

/-- The row cell r_m = (m, 1 − m, 0). -/
def rc (m : ℤ) : Pt := ⟨m, 1 - m, 0⟩

/-- The five cells beneath the pair (r_{2k}, r_{2k+1}). -/
def raw (k : ℤ) : ℕ → Pt
  | 0 => ⟨2 * k, -2 * k, -1⟩
  | 1 => ⟨2 * k - 1, -2 * k, 0⟩
  | 2 => ⟨2 * k - 2, 1 - 2 * k, -2⟩
  | 3 => ⟨2 * k, -2 * k - 1, 0⟩
  | _ => ⟨2 * k + 1, -2 * k - 2, -2⟩

/-- Coin j is cell j % 5 beneath the pair j / 5, reduced. -/
def coinR (N j : ℕ) : Pt := redR N (raw (j / 5 : ℕ) (j % 5))

/-- **The row of 2N cells as a skin.** -/
def row (N : ℕ) : Skin where
  real := (List.range (2 * N)).map fun m : ℕ => rc (m : ℤ)
  coin := (List.range (5 * N)).map (coinR N)
  red := redR N

/-- The coin biases: ρ2 for the two coins two layers in (r = 2, 4), ρ1 for the three one layer in. -/
def biasR (ρ1 ρ2 : ℚ) (j : ℕ) : ℚ := if j % 5 = 2 ∨ j % 5 = 4 then ρ2 else ρ1

theorem pt_ext {a b c d e f : ℤ} (h1 : a = d) (h2 : b = e) (h3 : c = f) :
    (⟨a, b, c⟩ : Pt) = ⟨d, e, f⟩ := by subst h1 h2 h3; rfl

@[simp] theorem redR_z (N : ℕ) (p : Pt) : (redR N p).z = p.z := rfl

@[simp] theorem lay_redR (N : ℕ) (p : Pt) : lay (redR N p) = lay p := by
  simp only [lay, redR]; ring

theorem redR_x_parity (N : ℕ) (p : Pt) : (redR N p).x % 2 = p.x % 2 :=
  Int.emod_emod_of_dvd p.x (dvd_mul_right 2 _)

theorem redR_rc (N : ℕ) (hN : 0 < N) (j : ℤ) : redR N (rc j) = rc (j % (2 * N : ℕ)) := by
  unfold redR rc
  apply pt_ext <;> push_cast <;> ring

theorem rc_inj {i j : ℤ} (h : rc i = rc j) : i = j := by
  simp only [rc, Pt.mk.injEq] at h; omega

theorem raw_z_lay (k : ℤ) (r : ℕ) :
    ((raw k r).z = -1 ∧ lay (raw k r) = -1) ∨ ((raw k r).z = 0 ∧ lay (raw k r) = -1) ∨
      ((raw k r).z = -2 ∧ lay (raw k r) = -3) := by
  rcases r with _ | _ | _ | _ | r <;> simp [raw, lay] <;> ring_nf <;> simp

theorem coin_z_lay (N j : ℕ) :
    ((coinR N j).z = -1 ∧ lay (coinR N j) = -1) ∨ ((coinR N j).z = 0 ∧ lay (coinR N j) = -1) ∨
      ((coinR N j).z = -2 ∧ lay (coinR N j) = -3) := by
  unfold coinR; rw [redR_z, lay_redR]; exact raw_z_lay _ _

/-- The 5N coins are distinct cells. -/
theorem coinR_inj (N : ℕ) (hN : 0 < N) {j j' : ℕ} (hj : j < 5 * N) (hj' : j' < 5 * N)
    (h : coinR N j = coinR N j') : j = j' := by
  have hL' : (0 : ℤ) < 2 * N := by positivity
  have hk : j / 5 < N := by omega
  have hk' : j' / 5 < N := by omega
  have hr : j % 5 < 5 := Nat.mod_lt _ (by norm_num)
  have hr' : j' % 5 < 5 := Nat.mod_lt _ (by norm_num)
  have hd : j = 5 * (j / 5) + j % 5 := (Nat.div_add_mod j 5).symm
  have hd' : j' = 5 * (j' / 5) + j' % 5 := (Nat.div_add_mod j' 5).symm
  unfold coinR at h
  have hz := congrArg Pt.z h
  have hl := congrArg lay h
  have hx := congrArg Pt.x h
  have hp := congrArg (· % 2) hx
  simp only [redR_z, lay_redR] at hz hl
  simp only [redR_x_parity] at hp
  simp only [redR] at hx
  set k := j / 5
  set k' := j' / 5
  interval_cases hrr : j % 5 <;> interval_cases hrr' : j' % 5 <;>
    simp only [raw, lay] at hx hz hl hp <;>
    first
    | omega
    | (have := emod_inj hL' hx (by rw [abs_lt]; constructor <;> omega); omega)

section Cfg
variable {N : ℕ} (hN : 0 < N) (x ω : ℕ)
include hN

/-- A point whose (z, layer) is neither a row cell's nor a coin's is dead. -/
theorem cfgR_dead {q : Pt} (hr : ¬ (q.z = 0 ∧ lay q = 1)) (hc0 : ¬ (q.z = -1 ∧ lay q = -1))
    (hc1 : ¬ (q.z = 0 ∧ lay q = -1)) (hc2 : ¬ (q.z = -2 ∧ lay q = -3)) : (row N).cfg x ω q = false := by
  simp only [Skin.cfg, row, Bool.or_eq_false_iff]
  constructor
  · refine on_map_false fun i _ he => hr ?_
    rw [← redR_z N q, ← lay_redR N q, ← he]
    simp [rc, lay]
  · refine on_map_false fun i _ he => ?_
    have := coin_z_lay N i
    rw [he, redR_z, lay_redR] at this
    tauto

theorem cfgR_row (j : ℤ) : (row N).cfg x ω (rc j) = x.testBit (j % (2 * N : ℕ)).toNat := by
  have hL : (0 : ℤ) < (2 * N : ℕ) := by push_cast; positivity
  have hj0 : 0 ≤ j % (2 * N : ℕ) := Int.emod_nonneg _ hL.ne'
  have hj1 : j % (2 * N : ℕ) < (2 * N : ℕ) := Int.emod_lt_of_pos _ hL
  simp only [Skin.cfg, row]
  rw [redR_rc N hN, on_map_eq (k := (j % (2 * N : ℕ)).toNat) (by omega)
    (by simp only [rc]; congr 1 <;> omega) (fun i _ h => by have := rc_inj h; omega)]
  have : on ((List.range (5 * N)).map (coinR N)) ω (rc (j % (2 * N : ℕ))) = false := by
    refine on_map_false fun i _ he => ?_
    have := coin_z_lay N i
    rw [he] at this
    simp [rc, lay] at this
  rw [this, Bool.or_false]

theorem cfgR_raw (k : ℕ) (hk : k < N) (r : ℕ) (hr : r < 5) :
    (row N).cfg x ω (raw k r) = ω.testBit (5 * k + r) := by
  have hm : (5 * k + r) / 5 = k := by omega
  have hm' : (5 * k + r) % 5 = r := by omega
  have hpt : coinR N (5 * k + r) = redR N (raw k r) := by simp only [coinR, hm, hm']
  simp only [Skin.cfg, row]
  rw [on_map_eq (f := coinR N) (n := 5 * N) (k := 5 * k + r) (by omega) hpt
    (fun m hm5 h => coinR_inj N hN hm5 (by omega) (h.trans hpt.symm))]
  have : on ((List.range (2 * N)).map fun m : ℕ => rc (m : ℤ)) x (redR N (raw k r)) = false := by
    refine on_map_false fun j _ he => ?_
    have h1 := congrArg Pt.z he
    have h2 := congrArg lay he
    simp only [redR_z, lay_redR] at h1 h2
    have h1' : (raw k r).z = 0 := by rw [← h1]; rfl
    have h2' : lay (raw k r) = 1 := by rw [← h2]; simp [rc, lay]
    rcases raw_z_lay k r with ⟨a, b⟩ | ⟨a, b⟩ | ⟨a, b⟩ <;> omega
  rw [this, Bool.false_or]

end Cfg

theorem rc_axis_even (k : ℤ) : (rc (2 * k)).axis = .Y := by
  simp [rc, Pt.axis, Int.sub_emod, Int.mul_emod_right]

theorem rc_axis_odd (k : ℤ) : (rc (2 * k + 1)).axis = .X := by
  simp [rc, Pt.axis, Int.add_emod, Int.mul_emod_right]

theorem rc_isCell (m : ℤ) : (rc m).isCell = true := by
  simp only [rc, Pt.isCell]
  rcases Int.emod_two_eq_zero_or_one m with h | h
  · have : (1 - m) % 2 = 1 := by omega
    simp [h, this]
  · have : (1 - m) % 2 = 0 := by omega
    simp [h, this]

theorem toNat_modR (n N : ℕ) : (((n : ℤ)) % ((2 * N : ℕ) : ℤ)).toNat = n % (2 * N) := by
  rw [← Int.natCast_mod]; exact Int.toNat_natCast _

/-- **Lemma 1 for the row, the y-oriented cell r_{2k}**: alive next iff
x[2k − 1] + x[2k] + x[2k + 1] + (ω[5k + 1] + ω[5k] + ω[5k + 2]) ≥ 4. -/
theorem row_step_Y {N : ℕ} (hN : 0 < N) (x ω : ℕ) {k : ℕ} (hk : k < N) :
    step ((row N).cfg x ω) (rc (2 * k : ℕ)) =
      decide (4 ≤ bit x ((2 * k + 2 * N - 1) % (2 * N)) + bit x (2 * k) + bit x ((2 * k + 1) % (2 * N)) +
        (bit ω (5 * k + 1) + bit ω (5 * k) + bit ω (5 * k + 2))) := by
  have hax : (rc (2 * k : ℕ)).axis = .Y := by rw [show ((2 * k : ℕ) : ℤ) = 2 * (k : ℤ) by push_cast; ring]; exact rc_axis_even _
  have hnb : nbrs (rc (2 * k : ℕ)) = (offsets .Y).map (rc (2 * k : ℕ) + ·) := by rw [nbrs, hax]
  have dead : ∀ q : Pt, ¬ (q.z = 0 ∧ lay q = 1) → ¬ (q.z = -1 ∧ lay q = -1) → ¬ (q.z = 0 ∧ lay q = -1) →
      ¬ (q.z = -2 ∧ lay q = -3) → (row N).cfg x ω q = false := fun q a b c d => cfgR_dead hN x ω a b c d
  have e1 : (row N).cfg x ω (rc (2 * k : ℕ) + ⟨2, 0, 2⟩) = false :=
    dead _ (by simp [rc]) (by simp [rc]) (by simp [rc]) (by simp [rc])
  have e2 : (row N).cfg x ω (rc (2 * k : ℕ) + ⟨2, 0, -2⟩) = false :=
    dead _ (by simp [rc]) (by simp [rc]) (by simp [rc]) (by simp [rc, lay] <;> omega)
  have e3 : (row N).cfg x ω (rc (2 * k : ℕ) + ⟨-2, 0, 2⟩) = false :=
    dead _ (by simp [rc]) (by simp [rc]) (by simp [rc]) (by simp [rc])
  have e4 : (row N).cfg x ω (rc (2 * k : ℕ) + ⟨-2, 0, -2⟩) = ω.testBit (5 * k + 2) := by
    rw [show rc (2 * k : ℕ) + ⟨-2, 0, -2⟩ = raw k 2 by
      simp only [rc, raw, pt_add_mk]; push_cast; exact pt_ext (by ring) (by ring) (by ring)]
    exact cfgR_raw hN x ω k hk 2 (by norm_num)
  have e5 : (row N).cfg x ω (rc (2 * k : ℕ) + ⟨1, 1, 0⟩) = false :=
    dead _ (by simp [rc, lay] <;> omega) (by simp [rc]) (by simp [rc, lay] <;> omega) (by simp [rc])
  have e6 : (row N).cfg x ω (rc (2 * k : ℕ) + ⟨-1, 1, 0⟩) = x.testBit ((2 * k + 2 * N - 1) % (2 * N)) := by
    rw [show rc (2 * k : ℕ) + ⟨-1, 1, 0⟩ = rc ((2 * k + 2 * N - 1 : ℕ) + (-1) * ((2 * N : ℕ) : ℤ)) by
      simp only [rc, pt_add_mk]; push_cast
      exact pt_ext (by rw [Nat.cast_sub (by omega)]; push_cast; ring)
        (by rw [Nat.cast_sub (by omega)]; push_cast; ring) (by ring)]
    rw [cfgR_row hN, Int.add_mul_emod_self_right, toNat_modR]
  have e7 : (row N).cfg x ω (rc (2 * k : ℕ) + ⟨1, -1, 0⟩) = x.testBit ((2 * k + 1) % (2 * N)) := by
    rw [show rc (2 * k : ℕ) + ⟨1, -1, 0⟩ = rc ((2 * k + 1 : ℕ)) by
      simp only [rc, pt_add_mk]; push_cast; exact pt_ext (by ring) (by ring) (by ring)]
    rw [cfgR_row hN, toNat_modR]
  have e8 : (row N).cfg x ω (rc (2 * k : ℕ) + ⟨-1, -1, 0⟩) = ω.testBit (5 * k + 1) := by
    rw [show rc (2 * k : ℕ) + ⟨-1, -1, 0⟩ = raw k 1 by
      simp only [rc, raw, pt_add_mk]; push_cast; exact pt_ext (by ring) (by ring) (by ring)]
    exact cfgR_raw hN x ω k hk 1 (by norm_num)
  have e9 : (row N).cfg x ω (rc (2 * k : ℕ) + ⟨0, 1, 1⟩) = false :=
    dead _ (by simp [rc]) (by simp [rc]) (by simp [rc]) (by simp [rc])
  have e10 : (row N).cfg x ω (rc (2 * k : ℕ) + ⟨0, 1, -1⟩) = false :=
    dead _ (by simp [rc]) (by simp [rc, lay] <;> omega) (by simp [rc]) (by simp [rc])
  have e11 : (row N).cfg x ω (rc (2 * k : ℕ) + ⟨0, -1, 1⟩) = false :=
    dead _ (by simp [rc]) (by simp [rc]) (by simp [rc]) (by simp [rc])
  have e12 : (row N).cfg x ω (rc (2 * k : ℕ) + ⟨0, -1, -1⟩) = ω.testBit (5 * k) := by
    rw [show rc (2 * k : ℕ) + ⟨0, -1, -1⟩ = raw k 0 by
      simp only [rc, raw, pt_add_mk]; push_cast; exact pt_ext (by ring) (by ring) (by ring)]
    have := cfgR_raw hN x ω k hk 0 (by norm_num)
    simpa using this
  have e0 : (row N).cfg x ω (rc (2 * k : ℕ)) = x.testBit (2 * k) := by
    rw [cfgR_row hN, toNat_modR, Nat.mod_eq_of_lt (by omega)]
  have hcount : count ((row N).cfg x ω) (rc (2 * k : ℕ)) = bit x ((2 * k + 2 * N - 1) % (2 * N)) +
      bit x ((2 * k + 1) % (2 * N)) + (bit ω (5 * k + 1) + bit ω (5 * k) + bit ω (5 * k + 2)) := by
    simp only [count, hnb, List.countP_map, offsets]
    simp only [List.countP_cons, List.countP_nil, Function.comp_apply, e1, e2, e3, e4, e5, e6, e7, e8, e9,
      e10, e11, e12, bit]
    clear dead e1 e2 e3 e4 e5 e6 e7 e8 e9 e10 e11 e12 e0 hnb hax
    generalize x.testBit ((2 * k + 2 * N - 1) % (2 * N)) = a1
    generalize x.testBit ((2 * k + 1) % (2 * N)) = a2
    generalize ω.testBit (5 * k + 1) = a3
    generalize ω.testBit (5 * k) = a4
    generalize ω.testBit (5 * k + 2) = a5
    cases a1 <;> cases a2 <;> cases a3 <;> cases a4 <;> cases a5 <;> simp
  simp only [step, rc_isCell, Bool.true_and, e0, hcount]
  rw [rule_le_five]
  · simp only [bit]; congr 1; apply propext; constructor <;> intro h <;> omega
  · have := bit_le_one x ((2 * k + 2 * N - 1) % (2 * N)); have := bit_le_one x ((2 * k + 1) % (2 * N))
    have := bit_le_one ω (5 * k); have := bit_le_one ω (5 * k + 1); have := bit_le_one ω (5 * k + 2)
    omega

/-- **Lemma 1 for the row, the x-oriented cell r_{2k+1}**: alive next iff
x[2k] + x[2k + 1] + x[2k + 2] + (ω[5k + 3] + ω[5k] + ω[5k + 4]) ≥ 4. -/
theorem row_step_X {N : ℕ} (hN : 0 < N) (x ω : ℕ) {k : ℕ} (hk : k < N) :
    step ((row N).cfg x ω) (rc (2 * k + 1 : ℕ)) =
      decide (4 ≤ bit x (2 * k) + bit x (2 * k + 1) + bit x ((2 * k + 2) % (2 * N)) +
        (bit ω (5 * k + 3) + bit ω (5 * k) + bit ω (5 * k + 4))) := by
  have hax : (rc (2 * k + 1 : ℕ)).axis = .X := by
    rw [show ((2 * k + 1 : ℕ) : ℤ) = 2 * (k : ℤ) + 1 by push_cast; ring]; exact rc_axis_odd _
  have hnb : nbrs (rc (2 * k + 1 : ℕ)) = (offsets .X).map (rc (2 * k + 1 : ℕ) + ·) := by rw [nbrs, hax]
  have dead : ∀ q : Pt, ¬ (q.z = 0 ∧ lay q = 1) → ¬ (q.z = -1 ∧ lay q = -1) → ¬ (q.z = 0 ∧ lay q = -1) →
      ¬ (q.z = -2 ∧ lay q = -3) → (row N).cfg x ω q = false := fun q a b c d => cfgR_dead hN x ω a b c d
  have e1 : (row N).cfg x ω (rc (2 * k + 1 : ℕ) + ⟨0, 2, 2⟩) = false :=
    dead _ (by simp [rc]) (by simp [rc]) (by simp [rc]) (by simp [rc])
  have e2 : (row N).cfg x ω (rc (2 * k + 1 : ℕ) + ⟨0, 2, -2⟩) = false :=
    dead _ (by simp [rc]) (by simp [rc]) (by simp [rc]) (by simp [rc, lay] <;> omega)
  have e3 : (row N).cfg x ω (rc (2 * k + 1 : ℕ) + ⟨0, -2, 2⟩) = false :=
    dead _ (by simp [rc]) (by simp [rc]) (by simp [rc]) (by simp [rc])
  have e4 : (row N).cfg x ω (rc (2 * k + 1 : ℕ) + ⟨0, -2, -2⟩) = ω.testBit (5 * k + 4) := by
    rw [show rc (2 * k + 1 : ℕ) + ⟨0, -2, -2⟩ = raw k 4 by
      simp only [rc, raw, pt_add_mk]; push_cast; exact pt_ext (by ring) (by ring) (by ring)]
    exact cfgR_raw hN x ω k hk 4 (by norm_num)
  have e5 : (row N).cfg x ω (rc (2 * k + 1 : ℕ) + ⟨1, 1, 0⟩) = false :=
    dead _ (by simp [rc, lay] <;> omega) (by simp [rc]) (by simp [rc, lay] <;> omega) (by simp [rc])
  have e6 : (row N).cfg x ω (rc (2 * k + 1 : ℕ) + ⟨1, -1, 0⟩) = x.testBit ((2 * k + 2) % (2 * N)) := by
    rw [show rc (2 * k + 1 : ℕ) + ⟨1, -1, 0⟩ = rc ((2 * k + 2 : ℕ)) by
      simp only [rc, pt_add_mk]; push_cast; exact pt_ext (by ring) (by ring) (by ring)]
    rw [cfgR_row hN, toNat_modR]
  have e7 : (row N).cfg x ω (rc (2 * k + 1 : ℕ) + ⟨-1, 1, 0⟩) = x.testBit (2 * k) := by
    rw [show rc (2 * k + 1 : ℕ) + ⟨-1, 1, 0⟩ = rc ((2 * k : ℕ)) by
      simp only [rc, pt_add_mk]; push_cast; exact pt_ext (by ring) (by ring) (by ring)]
    rw [cfgR_row hN, toNat_modR, Nat.mod_eq_of_lt (by omega)]
  have e8 : (row N).cfg x ω (rc (2 * k + 1 : ℕ) + ⟨-1, -1, 0⟩) = ω.testBit (5 * k + 3) := by
    rw [show rc (2 * k + 1 : ℕ) + ⟨-1, -1, 0⟩ = raw k 3 by
      simp only [rc, raw, pt_add_mk]; push_cast; exact pt_ext (by ring) (by ring) (by ring)]
    exact cfgR_raw hN x ω k hk 3 (by norm_num)
  have e9 : (row N).cfg x ω (rc (2 * k + 1 : ℕ) + ⟨1, 0, 1⟩) = false :=
    dead _ (by simp [rc]) (by simp [rc]) (by simp [rc]) (by simp [rc])
  have e10 : (row N).cfg x ω (rc (2 * k + 1 : ℕ) + ⟨1, 0, -1⟩) = false :=
    dead _ (by simp [rc]) (by simp [rc, lay] <;> omega) (by simp [rc]) (by simp [rc])
  have e11 : (row N).cfg x ω (rc (2 * k + 1 : ℕ) + ⟨-1, 0, 1⟩) = false :=
    dead _ (by simp [rc]) (by simp [rc]) (by simp [rc]) (by simp [rc])
  have e12 : (row N).cfg x ω (rc (2 * k + 1 : ℕ) + ⟨-1, 0, -1⟩) = ω.testBit (5 * k) := by
    rw [show rc (2 * k + 1 : ℕ) + ⟨-1, 0, -1⟩ = raw k 0 by
      simp only [rc, raw, pt_add_mk]; push_cast; exact pt_ext (by ring) (by ring) (by ring)]
    have := cfgR_raw hN x ω k hk 0 (by norm_num)
    simpa using this
  have e0 : (row N).cfg x ω (rc (2 * k + 1 : ℕ)) = x.testBit (2 * k + 1) := by
    rw [cfgR_row hN, toNat_modR, Nat.mod_eq_of_lt (by omega)]
  have hcount : count ((row N).cfg x ω) (rc (2 * k + 1 : ℕ)) = bit x (2 * k) +
      bit x ((2 * k + 2) % (2 * N)) + (bit ω (5 * k + 3) + bit ω (5 * k) + bit ω (5 * k + 4)) := by
    simp only [count, hnb, List.countP_map, offsets]
    simp only [List.countP_cons, List.countP_nil, Function.comp_apply, e1, e2, e3, e4, e5, e6, e7, e8, e9,
      e10, e11, e12, bit]
    clear dead e1 e2 e3 e4 e5 e6 e7 e8 e9 e10 e11 e12 e0 hnb hax
    generalize x.testBit (2 * k) = a1
    generalize x.testBit ((2 * k + 2) % (2 * N)) = a2
    generalize ω.testBit (5 * k + 3) = a3
    generalize ω.testBit (5 * k) = a4
    generalize ω.testBit (5 * k + 4) = a5
    cases a1 <;> cases a2 <;> cases a3 <;> cases a4 <;> cases a5 <;> simp
  simp only [step, rc_isCell, Bool.true_and, e0, hcount]
  rw [rule_le_five]
  · simp only [bit]; congr 1; apply propext; constructor <;> intro h <;> omega
  · have := bit_le_one x (2 * k); have := bit_le_one x ((2 * k + 2) % (2 * N))
    have := bit_le_one ω (5 * k); have := bit_le_one ω (5 * k + 3); have := bit_le_one ω (5 * k + 4)
    omega

end Row
end RowLife
end Gump
