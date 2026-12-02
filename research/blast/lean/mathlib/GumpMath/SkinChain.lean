/-
The skin chain (`GumpMath/SkinDef.lean`) as a killed chain, and kernel-checkable certificates for its rate.

`Skin.killed ρ F`: the killed chain (`Gump.Chain.KilledChain`, `ChainTilt.lean`) on the states with a live cell
among the first F real cells; the chain is killed when those cells are all dead. With F = the number of cells
of the face (the top layer) the killing time T is the generation at which the face is first empty, and by
`Layered.face_closed` the face is then empty for ever; with F = `K.A` it is killed at the empty skin.
`exists_dominant` is `exists_qsd` for it: every skin has a dominant quasi-stationary law.

Certificates, for coins of one rational bias n/D. `Data` holds tables: for each real cell, the indices of the
real cells and of the coin cells that are its neighbours. `Data.tabOK` compares them with the definition
(decided by the kernel) and checks that no representative is two cells at once; `next_eq` then says that the
table stepper `Data.next` (counts by shifts, the rule by `rule_code`) is `Skin.next`, i.e. `Gump.step` on
`cfg x ω`. `Data.rowUp`, `rowLo` evaluate (Q v)(x) = Σ_ω weight(ω) v(next x ω)
in exact integer arithmetic for a vector v on the states (in the certificates: packed into one natural number,
`Data.pk`), and compare with λ v(x).
  `qsd_le`        Q v ≤ λ v with v > 0 on the living states: every quasi-stationary law has eigenvalue ≤ λ;
  `surv_le`       and P_x(T > t) ≤ (v(x)/v_min) λ^t from every living state x, for every t;
  `dominant_ge`   Q w ≥ μ w with w ≥ 0, w(x₀) > 0: the dominant law has eigenvalue ≥ μ;
  `log_lifetime`  for a quasi-stationary law with λ < 1, ln τ = -ln(1 - λ) (τ = E_μ T = Σ_t P_μ(T > t)).
-/
import GumpMath.SkinDef
import GumpMath.ChainRate
import GumpMath.DiceCert

set_option linter.unusedSectionVars false

namespace Gump
namespace Skin
open Finset Matrix Gump.Chain Gump.Dice

variable (K : Skin)

/-! ### The killed chain -/

/-- The living states: some cell among the first F real cells is alive. -/
abbrev Living (F : ℕ) := {x : Fin (2 ^ K.A) // (x : ℕ) % 2 ^ F ≠ 0}

theorem sum_subtype_le {S : Type*} [Fintype S] (p : S → Prop) [DecidablePred p] (f : S → ℝ)
    (hf : ∀ y, 0 ≤ f y) : ∑ y : {y // p y}, f y ≤ ∑ y, f y := by
  rw [← Finset.sum_subtype (univ.filter p) (by simp) f]
  exact Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _) (fun i _ _ => hf i)

/-- **The skin chain killed when its first F real cells are all dead.** -/
def killed (ρ : ℕ → ℚ) (F : ℕ) (h0 : ∀ j, 0 ≤ ρ j) (h1 : ∀ j, ρ j ≤ 1) : KilledChain (K.Living F) where
  Q := fun x y => ((K.P ρ x.1 y.1 : ℚ) : ℝ)
  nonneg := fun x y => by exact_mod_cast K.P_nonneg h0 h1 x.1 y.1
  sub := fun x => by
    have h := sum_subtype_le (fun y : Fin (2 ^ K.A) => (y : ℕ) % 2 ^ F ≠ 0)
      (fun y => ((K.P ρ x.1 y : ℚ) : ℝ)) (fun y => by exact_mod_cast K.P_nonneg h0 h1 x.1 y)
    have h2 : ∑ y, ((K.P ρ x.1 y : ℚ) : ℝ) = 1 := by exact_mod_cast K.P_row_sum ρ x.1
    rw [h2] at h
    exact h

/-- **Every skin has a dominant quasi-stationary law** (`exists_qsd`), for the killing at its first F cells. -/
theorem exists_dominant (ρ : ℕ → ℚ) (F : ℕ) (h0 : ∀ j, 0 ≤ ρ j) (h1 : ∀ j, ρ j ≤ 1) [Nonempty (K.Living F)] :
    ∃ μ lam, (K.killed ρ F h0 h1).IsDominantQSD μ lam :=
  KilledChain.exists_qsd _

/-- The death probability of the killed chain is the probability that the first F cells are all dead one
generation later. -/
theorem killed_death (ρ : ℕ → ℚ) (F : ℕ) (h0 : ∀ j, 0 ≤ ρ j) (h1 : ∀ j, ρ j ≤ 1) (x : K.Living F) :
    (K.killed ρ F h0 h1).death x =
      ∑ y ∈ univ.filter (fun y : Fin (2 ^ K.A) => (y : ℕ) % 2 ^ F = 0), ((K.P ρ x.1 y : ℚ) : ℝ) := by
  have h2 : ∑ y, ((K.P ρ x.1 y : ℚ) : ℝ) = 1 := by exact_mod_cast K.P_row_sum ρ x.1
  have h3 := Finset.sum_filter_add_sum_filter_not univ (fun y : Fin (2 ^ K.A) => (y : ℕ) % 2 ^ F = 0)
    (fun y => ((K.P ρ x.1 y : ℚ) : ℝ))
  have h4 : ∑ y : K.Living F, ((K.P ρ x.1 y.1 : ℚ) : ℝ) =
      ∑ y ∈ univ.filter (fun y : Fin (2 ^ K.A) => ¬ (y : ℕ) % 2 ^ F = 0), ((K.P ρ x.1 y : ℚ) : ℝ) :=
    (Finset.sum_subtype (univ.filter fun y : Fin (2 ^ K.A) => ¬ (y : ℕ) % 2 ^ F = 0) (by simp)
      (fun y => ((K.P ρ x.1 y : ℚ) : ℝ))).symm
  simp only [KilledChain.death, killed]
  rw [h4]
  linarith

/-- For a quasi-stationary law with λ < 1: ln τ = -ln(1 - λ), τ = E_μ T = Σ_t P_μ(T > t). -/
theorem log_lifetime {σ : Type*} [Fintype σ] [DecidableEq σ] {C : KilledChain σ} {μ : σ → ℝ} {lam : ℝ}
    (h : C.IsQSD μ lam) (hl : lam < 1) : Real.log (C.lifetime μ) = -Real.log (1 - lam) := by
  have e := h.lam_eq
  have hh : 0 < C.hazard μ := by linarith
  rw [h.lifetime_eq hh, show C.hazard μ = 1 - lam by linarith, one_div, Real.log_inv]

/-- P(x, ·) applied to a function of the next state is the mean over the coin patterns. -/
theorem P_mul (ρ : ℕ → ℚ) (x : Fin (2 ^ K.A)) (g : ℕ → ℚ) :
    ∑ y, K.P ρ x y * g y = ∑ ω ∈ range (2 ^ K.M), K.weight ρ ω * g (K.next x ω) := by
  simp only [P, sum_mul]
  rw [sum_comm]
  refine sum_congr rfl fun ω _ => ?_
  rw [sum_eq_single (⟨K.next x ω, K.next_lt x ω⟩ : Fin (2 ^ K.A))]
  · simp
  · intro y _ hy
    split_ifs with h
    · exact absurd (Fin.ext h.symm) hy
    · simp
  · intro h; exact absurd (mem_univ _) h

/-! ### Tables and the table stepper -/

/-- The real indices and the coin indices that a point matches. -/
def mt (q : Pt) : List ℕ × List ℕ :=
  ((List.range K.A).filter fun i => K.cell i == q, (List.range K.M).filter fun j => K.coinCell j == q)

/-- Is some matched real cell alive in x, or some matched coin heads in ω? -/
def ev (x ω : ℕ) (e : List ℕ × List ℕ) : Bool := e.1.any x.testBit || e.2.any ω.testBit

theorem cfg_eq_ev (x ω : ℕ) (p : Pt) : K.cfg x ω p = ev x ω (K.mt (K.red p)) := by
  simp only [cfg, ev, mt, on, List.any_filter, A, M, cell, coinCell]

/-- The number of set bits of z among the listed places (with multiplicity), by arithmetic the kernel does
natively. -/
def cnt (z : ℕ) : List ℕ → ℕ
  | [] => 0
  | j :: l => Nat.add (Nat.mod (Nat.shiftRight z j) 2) (cnt z l)

theorem cnt_cons (z j : ℕ) (l : List ℕ) : cnt z (j :: l) = (z >>> j) % 2 + cnt z l := rfl

theorem shift_mod_two (z j : ℕ) : (z >>> j) % 2 = if z.testBit j then 1 else 0 := by
  rw [Nat.shiftRight_eq_div_pow, Nat.testBit_eq_decide_div_mod_eq]
  have := Nat.mod_two_eq_zero_or_one (z / 2 ^ j)
  by_cases h : z / 2 ^ j % 2 = 1
  · simp [h]
  · simp [h]; omega

theorem cnt_eq (z : ℕ) : ∀ l : List ℕ, cnt z l = l.countP z.testBit
  | [] => rfl
  | j :: l => by
      rw [cnt_cons, cnt_eq z l, List.countP_cons, shift_mod_two]
      omega

/-- When every neighbour matches at most one real or coin cell, the live neighbours are the live matched real
cells plus the matched coins showing heads. -/
theorem countP_ev (x ω : ℕ) : ∀ L : List (List ℕ × List ℕ), (∀ e ∈ L, e.1.length + e.2.length ≤ 1) →
    L.countP (ev x ω) = (L.flatMap (·.1)).countP x.testBit + (L.flatMap (·.2)).countP ω.testBit
  | [], _ => by simp
  | e :: L, h => by
      have ih := countP_ev x ω L (fun e he => h e (List.mem_cons_of_mem _ he))
      have he := h e List.mem_cons_self
      obtain ⟨a, b⟩ := e
      rw [List.countP_cons, ih, List.flatMap_cons, List.flatMap_cons, List.countP_append, List.countP_append]
      match a, b, he with
      | [], [], _ => simp [ev]
      | [i], [], _ =>
        simp only [ev, List.any_cons, List.any_nil, Bool.or_false, List.countP_cons, List.countP_nil]
        omega
      | [], [k], _ =>
        simp only [ev, List.any_cons, List.any_nil, Bool.or_false, Bool.false_or, List.countP_cons,
          List.countP_nil]
        omega
      | _ :: _ :: _, _, he => simp at he; omega
      | _ :: _, _ :: _, he => simp at he; omega
      | [], _ :: _ :: _, he => simp at he

/-- B45/S345 as one shift: bit 2n + s of 3968 = 2^7 + 2^8 + 2^9 + 2^10 + 2^11 says whether a cell in state s
with n live neighbours is alive next. -/
theorem rule_code : ∀ n : Fin 13, ∀ s : Bool,
    ((3968 >>> (2 * (n : ℕ) + (if s then 1 else 0))) % 2 == 1) = rule s n := by decide

/-- Tables for the kernel: coins of bias n/D; `C[i]` whether real cell i is a cell of the lattice; `N[i]` the
real cells and the coin cells that are neighbours of real cell i (indices, with multiplicity). -/
structure Data where
  n : ℕ
  D : ℕ
  C : List Bool
  N : List (List ℕ × List ℕ)

namespace Data
variable (c : Data)

/-- Real cell i alive next, by the tables: n = live real neighbours in x + heads among its coin neighbours in
ω, s = its own bit, B45/S345 by `rule_code`. -/
def alive (x ω i : ℕ) : Bool :=
  c.C.getD i false &&
    (Nat.mod (Nat.shiftRight 3968 (Nat.add (Nat.mul 2 (Nat.add (cnt x (c.N.getD i ([], [])).1)
      (cnt ω (c.N.getD i ([], [])).2))) (Nat.mod (Nat.shiftRight x i) 2))) 2 == 1)

theorem alive_eq (x ω i : ℕ) : c.alive x ω i = (c.C.getD i false &&
    ((3968 >>> (2 * (cnt x (c.N.getD i ([], [])).1 + cnt ω (c.N.getD i ([], [])).2) + (x >>> i) % 2)) % 2 == 1)) :=
  rfl

/-- The next state, by the tables. -/
def next (A x ω : ℕ) : ℕ := bits (c.alive x ω) A

/-- The tables are those of the skin: each real cell's representative is that real cell and no other real or
coin cell; each neighbour's representative is at most one real or coin cell; `N[i]` lists them. -/
def tabOK (K : Skin) : Bool :=
  decide (0 < c.D) && decide (c.n ≤ c.D) &&
  (List.range K.A).all fun i =>
    c.C.getD i false == (K.cell i).isCell && K.mt (K.red (K.cell i)) == ([i], []) &&
    ((nbrs (K.cell i)).map (fun q => K.mt (K.red q))).all (fun e => decide (e.1.length + e.2.length ≤ 1)) &&
    c.N.getD i ([], []) == (((nbrs (K.cell i)).map (fun q => K.mt (K.red q))).flatMap (·.1),
      ((nbrs (K.cell i)).map (fun q => K.mt (K.red q))).flatMap (·.2))

theorem tabOK_spec {K : Skin} (h : c.tabOK K = true) :
    0 < c.D ∧ c.n ≤ c.D ∧ ∀ i < K.A, c.C.getD i false = (K.cell i).isCell ∧
      K.mt (K.red (K.cell i)) = ([i], []) ∧
      (∀ e ∈ (nbrs (K.cell i)).map (fun q => K.mt (K.red q)), e.1.length + e.2.length ≤ 1) ∧
      c.N.getD i ([], []) = (((nbrs (K.cell i)).map (fun q => K.mt (K.red q))).flatMap (·.1),
        ((nbrs (K.cell i)).map (fun q => K.mt (K.red q))).flatMap (·.2)) := by
  simp only [tabOK, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true, List.mem_range,
    beq_iff_eq] at h
  obtain ⟨⟨h1, h2⟩, h3⟩ := h
  exact ⟨h1, h2, fun i hi => ⟨(h3 i hi).1.1.1, (h3 i hi).1.1.2, (h3 i hi).1.2, (h3 i hi).2⟩⟩

/-- **The table stepper is the skin's**: `Gump.step` on the configuration of the real cells and the coins. -/
theorem next_eq {K : Skin} (h : c.tabOK K = true) (x ω : ℕ) : K.next x ω = c.next K.A x ω := by
  obtain ⟨-, -, h⟩ := c.tabOK_spec h
  refine bits_congr _ fun i hi => ?_
  obtain ⟨hC, hS, hL, hN⟩ := h i hi
  have hself : K.cfg x ω (K.cell i) = x.testBit i := by
    rw [K.cfg_eq_ev, hS]; simp [ev]
  have hcount : count (K.cfg x ω) (K.cell i) =
      cnt x (c.N.getD i ([], [])).1 + cnt ω (c.N.getD i ([], [])).2 := by
    rw [hN, cnt_eq, cnt_eq, ← countP_ev x ω _ hL, count, List.countP_map]
    exact List.countP_congr fun q _ => by simp [Function.comp, K.cfg_eq_ev x ω q]
  have hle : count (K.cfg x ω) (K.cell i) ≤ 12 := by
    unfold count
    exact le_trans List.countP_le_length (by rw [nbrs_length])
  simp only [alive_eq, hC, step, hself]
  congr 1
  rw [← hcount, shift_mod_two x i]
  exact (rule_code ⟨count (K.cfg x ω) (K.cell i), by omega⟩ (x.testBit i)).symm

/-- Σ over the patterns of the m low coins of (integer weight) · f(pattern), the higher bits ω and their
weight wt carried along: tails multiply the weight by D - n, heads by n. -/
def sumCoins (f : ℕ → ℕ) : ℕ → ℕ → ℕ → ℕ
  | 0, ω, wt => wt * f ω
  | m + 1, ω, wt => sumCoins f m ω (wt * (c.D - c.n)) + sumCoins f m (ω + 2 ^ m) (wt * c.n)

/-- The integer weight of a pattern of m coins: n per head, D - n per tail. -/
def wnum (m ω : ℕ) : ℕ := ∏ j ∈ range m, if ω.testBit j then c.n else c.D - c.n

theorem sumCoins_eq (f : ℕ → ℕ) : ∀ (m ω wt : ℕ), (∀ j < m, ω.testBit j = false) →
    c.sumCoins f m ω wt = wt * ∑ y ∈ range (2 ^ m), c.wnum m y * f (ω + y)
  | 0, ω, wt, _ => by simp [sumCoins, wnum]
  | m + 1, ω, wt, hω => by
      have h1 := sumCoins_eq f m ω (wt * (c.D - c.n)) (fun j hj => hω j (Nat.lt_succ_of_lt hj))
      have h2 := sumCoins_eq f m (ω + 2 ^ m) (wt * c.n) (fun j hj => by
        rw [Nat.add_comm, Nat.testBit_two_pow_add_gt hj]; exact hω j (Nat.lt_succ_of_lt hj))
      rw [sumCoins, h1, h2, pow_succ, mul_two, sum_range_add, mul_add]
      congr 1
      · rw [mul_assoc, mul_sum]
        congr 1
        refine sum_congr rfl fun y hy => ?_
        have hb : y.testBit m = false := Nat.testBit_lt_two_pow (mem_range.mp hy)
        rw [wnum, wnum, prod_range_succ, hb]
        simp only [Bool.false_eq_true, ite_false]
        ring
      · rw [mul_assoc, mul_sum]
        congr 1
        refine sum_congr rfl fun y hy => ?_
        have hy' : y < 2 ^ m := mem_range.mp hy
        have hb : (2 ^ m + y).testBit m = true := by
          rw [Nat.testBit_two_pow_add_eq, Nat.testBit_lt_two_pow hy']; rfl
        have hprod : ∏ j ∈ range m, (if (2 ^ m + y).testBit j then c.n else c.D - c.n) =
            ∏ j ∈ range m, (if y.testBit j then c.n else c.D - c.n) :=
          prod_congr rfl (fun i hi => by rw [Nat.testBit_two_pow_add_gt (mem_range.mp hi) y])
        rw [wnum, wnum, prod_range_succ, hb, hprod, Nat.add_assoc]
        simp only [ite_true]
        ring

/-- The weight of a coin pattern is its integer weight over D^M. -/
theorem weight_eq (K : Skin) (h0 : 0 < c.D) (hn : c.n ≤ c.D) (ω : ℕ) :
    K.weight (fun _ => (c.n : ℚ) / c.D) ω = (c.wnum K.M ω : ℚ) / (c.D : ℚ) ^ K.M := by
  have hD : (c.D : ℚ) ≠ 0 := by exact_mod_cast h0.ne'
  rw [weight, wnum]
  push_cast
  have hpow : (c.D : ℚ) ^ K.M = ∏ _j ∈ range K.M, (c.D : ℚ) := by simp
  rw [hpow, ← prod_div_distrib]
  refine prod_congr rfl fun j _ => ?_
  split
  · rfl
  · rw [Nat.cast_sub hn]; field_simp

/-- A vector on the states packed into one natural number, B bits per entry: entry y. -/
def pk (B V y : ℕ) : ℕ := Nat.mod (Nat.shiftRight V (Nat.mul B y)) (Nat.pow 2 B)

/-- A vector g on the states, set to zero on the dead ones. -/
def vec (F : ℕ) (g : ℕ → ℕ) (y : ℕ) : ℕ := if y % 2 ^ F = 0 then 0 else g y

/-- D^M · (Q v)(x) as a natural number, by the tables. -/
def rowSum (F A M : ℕ) (g : ℕ → ℕ) (x : ℕ) : ℕ :=
  c.sumCoins (fun ω => vec F g (c.next A x ω)) M 0 1

/-- Upper row check at a living state: Mu · D^M · (Q v)(x) ≤ L · D^M · v(x). -/
def rowUp (F A M L Mu : ℕ) (g : ℕ → ℕ) (x : ℕ) : Bool :=
  x % 2 ^ F == 0 || decide (Mu * c.rowSum F A M g x ≤ L * c.D ^ M * g x)

/-- Lower row check at a living state: L · D^M · v(x) ≤ Mu · D^M · (Q v)(x). -/
def rowLo (F A M L Mu : ℕ) (g : ℕ → ℕ) (x : ℕ) : Bool :=
  x % 2 ^ F == 0 || decide (L * c.D ^ M * g x ≤ Mu * c.rowSum F A M g x)

/-- Every living state's entry is at least vmin. -/
def vecGe (F : ℕ) (g : ℕ → ℕ) (vmin : ℕ) (x : ℕ) : Bool := x % 2 ^ F == 0 || decide (vmin ≤ g x)

/-- Every living state's entry is at most vmax. -/
def vecLe (F : ℕ) (g : ℕ → ℕ) (vmax : ℕ) (x : ℕ) : Bool := x % 2 ^ F == 0 || decide (g x ≤ vmax)

/-- `p x` for the n states from lo on: one chunk of rows, small enough for the kernel's memory. -/
def rowsFrom (p : ℕ → Bool) (lo : ℕ) : ℕ → Bool
  | 0 => true
  | n + 1 => p (lo + n) && rowsFrom p lo n

theorem rowsFrom_spec (p : ℕ → Bool) (lo : ℕ) : ∀ n, rowsFrom p lo n = true → ∀ x, lo ≤ x → x < lo + n → p x = true
  | 0, _, x, h1, h2 => by omega
  | n + 1, h, x, h1, h2 => by
      simp only [rowsFrom, Bool.and_eq_true] at h
      by_cases hx : x = lo + n
      · rw [hx]; exact h.1
      · exact rowsFrom_spec p lo n h.2 x h1 (by omega)

/-- Chunks of rows joined: all states below a, then the n from a on, give all states below b = a + n. -/
theorem rows_step {p : ℕ → Bool} {a n b : ℕ} (hb : a + n = b) (h : ∀ x < a, p x = true)
    (hc : rowsFrom p a n = true) : ∀ x < b, p x = true := by
  intro x hx
  by_cases hxa : x < a
  · exact h x hxa
  · exact rowsFrom_spec p a n hc x (by omega) (by omega)

theorem rows_zero (p : ℕ → Bool) : ∀ x < 0, p x = true := fun x hx => absurd hx (Nat.not_lt_zero x)

end Data

/-! ### Soundness -/

section Sound
variable {K} (c : Data) (F : ℕ) (g : ℕ → ℕ)

/-- The bias of the certificate's coins. -/
def Data.ρ : ℕ → ℚ := fun _ => (c.n : ℚ) / c.D

theorem Data.ρ_nonneg (j : ℕ) : 0 ≤ c.ρ j := by unfold Data.ρ; positivity

theorem Data.ρ_le_one (h : c.tabOK K = true) (j : ℕ) : c.ρ j ≤ 1 := by
  obtain ⟨h0, hn, -⟩ := c.tabOK_spec h
  unfold Data.ρ
  rw [div_le_one (by exact_mod_cast h0)]
  exact_mod_cast hn

/-- The chain of the certificate: the skin with every coin of bias n/D, killed at its first F cells. -/
def Data.chain (K : Skin) (h : c.tabOK K = true) : KilledChain (K.Living F) :=
  K.killed c.ρ F c.ρ_nonneg (c.ρ_le_one h)

/-- The certificate's vector on the living states. -/
def Data.v (K : Skin) : K.Living F → ℝ := fun x => (g x.1 : ℝ)

/-- (Q v)(x) is the table's row sum over D^M. -/
theorem Data.mulVec_eq (h : c.tabOK K = true) (x : K.Living F) :
    ((c.chain F K h).Q *ᵥ Data.v F g K) x = (c.rowSum F K.A K.M g x.1 : ℝ) / (c.D : ℝ) ^ K.M := by
  obtain ⟨h0, hn, -⟩ := c.tabOK_spec h
  have e1 : ((c.chain F K h).Q *ᵥ Data.v F g K) x =
      ∑ y : Fin (2 ^ K.A), ((K.P c.ρ x.1 y : ℚ) : ℝ) * ((Data.vec F g y : ℕ) : ℝ) := by
    simp only [Matrix.mulVec, dotProduct, Data.chain, killed, Data.v]
    rw [← Finset.sum_subtype (univ.filter fun y : Fin (2 ^ K.A) => (y : ℕ) % 2 ^ F ≠ 0) (by simp)
      (fun y => ((K.P c.ρ x.1 y : ℚ) : ℝ) * ((g y : ℕ) : ℝ)), Finset.sum_filter]
    refine sum_congr rfl fun y _ => ?_
    unfold Data.vec
    by_cases hy : (y : ℕ) % 2 ^ F = 0
    · simp [hy]
    · simp [hy]
  have e2 : ∑ y : Fin (2 ^ K.A), K.P c.ρ x.1 y * ((Data.vec F g y : ℕ) : ℚ) =
      (c.rowSum F K.A K.M g x.1 : ℚ) / (c.D : ℚ) ^ K.M := by
    rw [K.P_mul c.ρ x.1 (fun y => ((Data.vec F g y : ℕ) : ℚ)), Data.rowSum,
      c.sumCoins_eq _ K.M 0 1 (fun j _ => Nat.zero_testBit j)]
    push_cast
    rw [one_mul, sum_div]
    refine sum_congr rfl fun ω _ => ?_
    rw [show c.ρ = (fun _ => (c.n : ℚ) / c.D) from rfl, c.weight_eq K h0 hn ω, Nat.zero_add, c.next_eq h]
    ring
  rw [e1]
  have := congrArg (fun q : ℚ => (q : ℝ)) e2
  simp only [Rat.cast_sum, Rat.cast_mul, Rat.cast_div, Rat.cast_pow, Rat.cast_natCast] at this
  exact this

theorem Data.up_sound (h : c.tabOK K = true) (L Mu : ℕ) (hMu : 0 < Mu)
    (hrows : ∀ x < 2 ^ K.A, c.rowUp F K.A K.M L Mu g x = true) (x : K.Living F) :
    ((c.chain F K h).Q *ᵥ Data.v F g K) x ≤ (L : ℝ) / Mu * Data.v F g K x := by
  obtain ⟨h0, -, -⟩ := c.tabOK_spec h
  have hr := hrows x.1 x.1.2
  simp only [Data.rowUp, Bool.or_eq_true, beq_iff_eq, decide_eq_true_eq] at hr
  rcases hr with hr | hr
  · exact absurd hr x.2
  · rw [c.mulVec_eq F g h x, Data.v]
    have hD : (0 : ℝ) < (c.D : ℝ) ^ K.M := by positivity
    have hM : (0 : ℝ) < Mu := by exact_mod_cast hMu
    rw [div_le_iff₀ hD, div_mul_eq_mul_div, div_mul_eq_mul_div, le_div_iff₀ hM]
    have : ((Mu * c.rowSum F K.A K.M g x.1 : ℕ) : ℝ) ≤ ((L * c.D ^ K.M * g x.1 : ℕ) : ℝ) := by
      exact_mod_cast hr
    push_cast at this
    linarith

theorem Data.lo_sound (h : c.tabOK K = true) (L Mu : ℕ) (hMu : 0 < Mu)
    (hrows : ∀ x < 2 ^ K.A, c.rowLo F K.A K.M L Mu g x = true) (x : K.Living F) :
    (L : ℝ) / Mu * Data.v F g K x ≤ ((c.chain F K h).Q *ᵥ Data.v F g K) x := by
  obtain ⟨h0, -, -⟩ := c.tabOK_spec h
  have hr := hrows x.1 x.1.2
  simp only [Data.rowLo, Bool.or_eq_true, beq_iff_eq, decide_eq_true_eq] at hr
  rcases hr with hr | hr
  · exact absurd hr x.2
  · rw [c.mulVec_eq F g h x, Data.v]
    have hD : (0 : ℝ) < (c.D : ℝ) ^ K.M := by positivity
    have hM : (0 : ℝ) < Mu := by exact_mod_cast hMu
    rw [le_div_iff₀ hD, div_mul_eq_mul_div, div_mul_eq_mul_div, div_le_iff₀ hM]
    have : ((L * c.D ^ K.M * g x.1 : ℕ) : ℝ) ≤ ((Mu * c.rowSum F K.A K.M g x.1 : ℕ) : ℝ) := by
      exact_mod_cast hr
    push_cast at this
    linarith

theorem Data.vecGe_sound (vmin : ℕ)
    (hv : ∀ x < 2 ^ K.A, Data.vecGe F g vmin x = true) (x : K.Living F) :
    (vmin : ℝ) ≤ Data.v F g K x := by
  have hr := hv x.1 x.1.2
  simp only [Data.vecGe, Bool.or_eq_true, beq_iff_eq, decide_eq_true_eq] at hr
  rcases hr with hr | hr
  · exact absurd hr x.2
  · unfold Data.v; exact_mod_cast hr

theorem Data.vecLe_sound (vmax : ℕ)
    (hv : ∀ x < 2 ^ K.A, Data.vecLe F g vmax x = true) (x : K.Living F) :
    Data.v F g K x ≤ (vmax : ℝ) := by
  have hr := hv x.1 x.1.2
  simp only [Data.vecLe, Bool.or_eq_true, beq_iff_eq, decide_eq_true_eq] at hr
  rcases hr with hr | hr
  · exact absurd hr x.2
  · unfold Data.v; exact_mod_cast hr

end Sound

/-! ### From row inequalities to the rate -/

section Rate
variable {σ : Type*} [Fintype σ] [DecidableEq σ] (C : KilledChain σ)

/-- **Upper certificate for every quasi-stationary law.** If Q v ≤ λ v with v > 0 everywhere, then every
quasi-stationary law has eigenvalue at most λ. -/
theorem qsd_le (v : σ → ℝ) (lamU : ℝ) (hv : ∀ x, 0 < v x) (h : ∀ x, (C.Q *ᵥ v) x ≤ lamU * v x)
    {μ : σ → ℝ} {lam : ℝ} (hq : C.IsQSD μ lam) : lam ≤ lamU := by
  have hpos : 0 < ∑ x, μ x * v x := by
    obtain ⟨x, hx⟩ := exists_pos_of_isProb hq.isProb
    exact Finset.sum_pos' (fun y _ => mul_nonneg (hq.nonneg y) (hv y).le) ⟨x, mem_univ x, mul_pos hx (hv x)⟩
  have e : lam * ∑ x, μ x * v x = ∑ y, μ y * (C.Q *ᵥ v) y := by
    rw [mul_sum]
    simp only [Matrix.mulVec, dotProduct, mul_sum]
    rw [sum_comm]
    refine sum_congr rfl fun x _ => ?_
    rw [← mul_assoc, ← hq.eigen x, sum_mul]
    exact sum_congr rfl fun y _ => by ring
  have le : ∑ y, μ y * (C.Q *ᵥ v) y ≤ lamU * ∑ x, μ x * v x := by
    rw [mul_sum]
    refine sum_le_sum fun y _ => ?_
    calc μ y * (C.Q *ᵥ v) y ≤ μ y * (lamU * v y) := mul_le_mul_of_nonneg_left (h y) (hq.nonneg y)
      _ = lamU * (μ y * v y) := by ring
  by_contra hc
  push Not at hc
  nlinarith

/-- **Survival from every state.** If Q v ≤ λ v with v ≥ vmin > 0, then P_x(T > t) ≤ (v(x)/vmin) λ^t. -/
theorem surv_le (v : σ → ℝ) (lamU vmin : ℝ) (hlam : 0 ≤ lamU) (hmin : 0 < vmin) (hv : ∀ x, vmin ≤ v x)
    (h : ∀ x, (C.Q *ᵥ v) x ≤ lamU * v x) (t : ℕ) (x : σ) :
    C.survFrom t x ≤ v x / vmin * lamU ^ t := by
  have := Certificate.survival_le C.Q C.nonneg v lamU (1 / vmin) hlam (by positivity) h
    (fun i => by rw [one_div, inv_mul_eq_div, one_le_div hmin]; exact hv i) t x
  unfold KilledChain.survFrom
  calc _ ≤ 1 / vmin * (lamU ^ t * v x) := this
    _ = v x / vmin * lamU ^ t := by ring

theorem le_of_pow_le {a b c D : ℝ} (hb : 0 < b) (hc : 0 < c)
    (h : ∀ t : ℕ, a ^ t * c ≤ D * b ^ t) : a ≤ b := by
  by_contra hlt
  push Not at hlt
  have hr : 1 < a / b := (one_lt_div hb).mpr hlt
  have hD : 0 < D := by
    have := h 0
    simp at this
    linarith
  obtain ⟨t, ht⟩ := exists_nat_gt (D / c / (a / b - 1))
  have h1 : 1 + (t : ℝ) * (a / b - 1) ≤ (a / b) ^ t := by
    have := one_add_mul_le_pow (show (-2 : ℝ) ≤ a / b - 1 by linarith) t
    simpa using this
  have h2 : (a / b) ^ t ≤ D / c := by
    rw [div_pow, div_le_div_iff₀ (pow_pos hb t) hc]
    exact h t
  have h3 : D / c < (t : ℝ) * (a / b - 1) := by
    rwa [div_lt_iff₀ (by linarith)] at ht
  linarith

/-- **Lower certificate for the dominant law.** If Q w ≥ μ₀ w with w ≥ 0 and w(x₀) > 0, the dominant
quasi-stationary law has eigenvalue at least μ₀. -/
theorem dominant_ge (w : σ → ℝ) (mu0 wmax : ℝ) (hmu : 0 ≤ mu0) (hw : ∀ x, 0 ≤ w x) (hmax : ∀ x, w x ≤ wmax)
    (h : ∀ x, mu0 * w x ≤ (C.Q *ᵥ w) x) (x0 : σ) (hx0 : 0 < w x0)
    {μ : σ → ℝ} {lam : ℝ} (hd : C.IsDominantQSD μ lam) : mu0 ≤ lam := by
  have hlam := hd.qsd.lam_nonneg
  refine le_of_forall_pos_le_add fun ε hε => ?_
  obtain ⟨Cc, hC⟩ := hd.decay_up ε hε
  refine le_of_pow_le (by linarith) hx0 (D := wmax * Cc) fun t => ?_
  have h1 := Certificate.survival_ge C.Q C.nonneg w mu0 wmax hmu h hmax t x0
  have hwmax : 0 ≤ wmax := le_trans (hw x0) (hmax x0)
  calc mu0 ^ t * w x0 ≤ wmax * ((C.Q ^ t) *ᵥ fun _ => (1 : ℝ)) x0 := h1
    _ ≤ wmax * (Cc * (lam + ε) ^ t) := mul_le_mul_of_nonneg_left (hC t x0) hwmax
    _ = wmax * Cc * (lam + ε) ^ t := by ring

end Rate

/-! ### The certificate theorem -/

/-- **From a kernel-checked certificate to the rate of a skin.** With the tables checked (`tabOK`), an upper
vector Vu ≥ vmin > 0 with Q Vu ≤ (Lu/Mu) Vu and a lower vector Vl ≤ wmax with Q Vl ≥ (Ll/Ml) Vl, positive at a
living state x₀:
* every quasi-stationary law of the killed chain has λ ≤ Lu/Mu;
* P_x(T > t) ≤ (Vu(x)/vmin) (Lu/Mu)^t from every living state, every t;
* every dominant quasi-stationary law has Ll/Ml ≤ λ ≤ Lu/Mu. -/
theorem Data.rate {K : Skin} (c : Data) (F : ℕ) (Vu Vl : ℕ → ℕ) (Lu Mu Ll Ml vmin wmax : ℕ)
    (h : c.tabOK K = true)
    (hup : ∀ x < 2 ^ K.A, c.rowUp F K.A K.M Lu Mu Vu x = true)
    (hlo : ∀ x < 2 ^ K.A, c.rowLo F K.A K.M Ll Ml Vl x = true)
    (hvu : ∀ x < 2 ^ K.A, Data.vecGe F Vu vmin x = true)
    (hvl : ∀ x < 2 ^ K.A, Data.vecLe F Vl wmax x = true)
    (hMu : 0 < Mu) (hMl : 0 < Ml) (hmin : 0 < vmin) (x0 : K.Living F) (hx0 : 0 < Vl x0.1) :
    (∀ μ lam, (c.chain F K h).IsQSD μ lam → lam ≤ (Lu : ℝ) / Mu) ∧
    (∀ t x, (c.chain F K h).survFrom t x ≤ (Vu x.1 : ℝ) / vmin * ((Lu : ℝ) / Mu) ^ t) ∧
    (∀ μ lam, (c.chain F K h).IsDominantQSD μ lam → (Ll : ℝ) / Ml ≤ lam ∧ lam ≤ (Lu : ℝ) / Mu) := by
  have hminR : (0 : ℝ) < vmin := by exact_mod_cast hmin
  have hvpos : ∀ x : K.Living F, 0 < Data.v F Vu K x := fun x =>
    lt_of_lt_of_le hminR (Data.vecGe_sound F Vu vmin hvu x)
  have hU := c.up_sound F Vu h Lu Mu hMu hup
  have hL := c.lo_sound F Vl h Ll Ml hMl hlo
  have hq : ∀ μ lam, (c.chain F K h).IsQSD μ lam → lam ≤ (Lu : ℝ) / Mu := fun μ lam hq =>
    qsd_le _ (Data.v F Vu K) _ hvpos hU hq
  refine ⟨hq, fun t x => ?_, fun μ lam hd => ⟨?_, hq μ lam hd.qsd⟩⟩
  · exact surv_le _ (Data.v F Vu K) _ vmin (by positivity) hminR (Data.vecGe_sound F Vu vmin hvu) hU t x
  · exact dominant_ge _ (Data.v F Vl K) _ wmax (by positivity) (fun x => by unfold Data.v; positivity)
      (Data.vecLe_sound F Vl wmax hvl) hL x0 (by unfold Data.v; exact_mod_cast hx0) hd

end Skin
end Gump
