/-
**The one-cell law of a skin is binomial** (brief item 4, the general half of "equal one-cell marginals").

  `sum_heads`   for coins of one bias r, the number of heads among any set S of the coins has the binomial law:
                Σ_ω weight(ω) g(#heads of ω in S) = Σ_h C(|S|, h) r^h (1 − r)^(|S| − h) g(h);
  `marg_binom`  hence, for a skin whose tables are checked (`tabOK`), with every coin of bias n/D: a real cell
                whose coin neighbours are distinct coins (m of them) has the one-cell law of a dice cell with m
                private coins: the probability that it is alive one generation after x is
                Σ_h C(m, h) r^h (1 − r)^(m − h) [B45/S345 with k + h live neighbours], k its live real neighbours.
  `aliveProb_eq` the dice surrogate's cell law with both depths at bias r is that binomial sum (Pascal's rule,
                by induction on the coins two layers down);
  `marg_dice`   so the skin's one-cell marginals ARE the dice surrogate's cell laws, for every skin with checked
                tables whose cells see distinct coins.
-/
import GumpMath.SkinDice
import GumpMath.SkinChain

set_option linter.unusedSectionVars false

namespace Gump
namespace Skin
open Finset

/-- The weight of a pattern of M coins of one bias r. -/
def wM (r : ℚ) (M ω : ℕ) : ℚ := ∏ j ∈ range M, if ω.testBit j then r else 1 - r

theorem bin_succ_zero (r : ℚ) (n : ℕ) : Dice.bin (n + 1) r 0 = (1 - r) * Dice.bin n r 0 := by
  simp [Dice.bin]; ring

theorem bin_succ_succ (r : ℚ) (n h : ℕ) :
    Dice.bin (n + 1) r (h + 1) = (1 - r) * Dice.bin n r (h + 1) + r * Dice.bin n r h := by
  unfold Dice.bin
  rw [Nat.choose_succ_succ, Nat.cast_add]
  rcases Nat.lt_or_ge h n with hh | hh
  · have e1 : n + 1 - (h + 1) = n - h := by omega
    have e2 : n - h = (n - (h + 1)) + 1 := by omega
    rw [e1, e2, pow_succ, pow_succ]
    ring
  · have hc : n.choose (h + 1) = 0 := Nat.choose_eq_zero_of_lt (by omega)
    rw [hc]
    have e1 : n + 1 - (h + 1) = n - h := by omega
    rw [e1, pow_succ]
    simp
    ring

theorem bin_over (r : ℚ) (n : ℕ) : Dice.bin n r (n + 1) = 0 := by
  simp [Dice.bin, Nat.choose_eq_zero_of_lt (Nat.lt_succ_self n)]

/-- The number of heads of the pattern ω among the coins of S. -/
def heads (S : Finset ℕ) (ω : ℕ) : ℕ := ∑ j ∈ S, if ω.testBit j then 1 else 0

/-- **Binomial law of the heads among a set of coins.** -/
theorem sum_heads (r : ℚ) : ∀ (M : ℕ) (S : Finset ℕ), S ⊆ range M → ∀ g : ℕ → ℚ,
    ∑ ω ∈ range (2 ^ M), wM r M ω * g (heads S ω) = ∑ h ∈ range (S.card + 1), Dice.bin S.card r h * g h
  | 0, S, hS, g => by
      have : S = ∅ := Finset.subset_empty.mp (by simpa using hS)
      subst this
      simp [wM, Dice.bin, heads]
  | M + 1, S, hS, g => by
      have hS'sub : S.erase M ⊆ range M := by
        intro j hj
        have hj' := mem_erase.mp hj
        have := mem_range.mp (hS hj'.2)
        exact mem_range.mpr (by omega)
      have hlow : ∀ y < 2 ^ M, ∀ j < M, (2 ^ M + y).testBit j = y.testBit j := fun y _ j hj =>
        Nat.testBit_two_pow_add_gt hj y
      have htop0 : ∀ y < 2 ^ M, y.testBit M = false := fun y hy => Nat.testBit_lt_two_pow hy
      have htop1 : ∀ y < 2 ^ M, (2 ^ M + y).testBit M = true := fun y hy => by
        rw [Nat.testBit_two_pow_add_eq, htop0 y hy]; rfl
      have hw0 : ∀ y < 2 ^ M, wM r (M + 1) y = wM r M y * (1 - r) := fun y hy => by
        rw [wM, prod_range_succ, htop0 y hy]; rfl
      have hw1 : ∀ y < 2 ^ M, wM r (M + 1) (2 ^ M + y) = wM r M y * r := fun y hy => by
        rw [wM, prod_range_succ, htop1 y hy, wM]
        simp only [ite_true]
        congr 1
        exact prod_congr rfl fun j hj => by rw [hlow y hy j (mem_range.mp hj)]
      have hlowS : ∀ y < 2 ^ M, ∀ j ∈ S.erase M, (2 ^ M + y).testBit j = y.testBit j := fun y hy j hj =>
        hlow y hy j (mem_range.mp (hS'sub hj))
      have hc0 : ∀ y < 2 ^ M, heads S y = heads (S.erase M) y := by
        intro y hy
        unfold heads
        by_cases hM : M ∈ S
        · rw [← add_sum_erase S _ hM, htop0 y hy]; simp
        · rw [erase_eq_of_notMem hM]
      have hc1 : ∀ y < 2 ^ M, heads S (2 ^ M + y) = heads (S.erase M) y + (if M ∈ S then 1 else 0) := by
        intro y hy
        unfold heads
        by_cases hM : M ∈ S
        · rw [← add_sum_erase S _ hM, htop1 y hy, if_pos hM, add_comm]
          simp only [ite_true]
          congr 1
          exact sum_congr rfl fun j hj => by rw [hlowS y hy j hj]
        · rw [if_neg hM, add_zero]
          have e : S.erase M = S := erase_eq_of_notMem hM
          rw [e]
          refine sum_congr rfl fun j hj => ?_
          rw [hlowS y hy j (by rw [e]; exact hj)]
      have s0 : ∑ y ∈ range (2 ^ M), wM r (M + 1) y * g (heads S y) =
          ∑ y ∈ range (2 ^ M), wM r M y * (1 - r) * g (heads (S.erase M) y) :=
        sum_congr rfl fun y hy => by rw [hw0 y (mem_range.mp hy), hc0 y (mem_range.mp hy)]
      have s1 : ∑ y ∈ range (2 ^ M), wM r (M + 1) (2 ^ M + y) * g (heads S (2 ^ M + y)) =
          ∑ y ∈ range (2 ^ M), wM r M y * r * g (heads (S.erase M) y + (if M ∈ S then 1 else 0)) :=
        sum_congr rfl fun y hy => by rw [hw1 y (mem_range.mp hy), hc1 y (mem_range.mp hy)]
      rw [pow_succ, mul_two, sum_range_add, s0, s1]
      by_cases hM : M ∈ S
      · have hcard : S.card = (S.erase M).card + 1 := (card_erase_add_one hM).symm
        simp only [if_pos hM]
        have i1 := sum_heads r M (S.erase M) hS'sub g
        have i2 := sum_heads r M (S.erase M) hS'sub (fun h => g (h + 1))
        have e3 : ∑ y ∈ range (2 ^ M), wM r M y * (1 - r) * g (heads (S.erase M) y) +
              ∑ y ∈ range (2 ^ M), wM r M y * r * g (heads (S.erase M) y + 1) =
            (1 - r) * ∑ y ∈ range (2 ^ M), wM r M y * g (heads (S.erase M) y) +
              r * ∑ y ∈ range (2 ^ M), wM r M y * (fun h => g (h + 1)) (heads (S.erase M) y) := by
          rw [mul_sum, mul_sum]
          congr 1 <;> exact sum_congr rfl fun y _ => by ring
        rw [e3, i1, i2, hcard]
        set n := (S.erase M).card
        rw [sum_range_succ' (fun h => Dice.bin (n + 1) r h * g h) (n + 1)]
        simp only [bin_succ_succ, bin_succ_zero, add_mul, sum_add_distrib]
        rw [sum_range_succ (fun h => (1 - r) * Dice.bin n r (h + 1) * g (h + 1)) n, bin_over,
          sum_range_succ' (fun h => Dice.bin n r h * g h) n, mul_add, mul_sum, mul_sum]
        simp only [mul_zero, zero_mul, add_zero, mul_assoc]
        ring
      · have e : S.erase M = S := erase_eq_of_notMem hM
        simp only [if_neg hM, add_zero]
        rw [e, ← sum_heads r M S (by rw [← e]; exact hS'sub) g, ← sum_add_distrib]
        exact sum_congr rfl fun y _ => by ring

/-- The coin indices in the tables are coin indices. -/
theorem Data.coins_lt {K : Skin} (c : Data) (h : c.tabOK K = true) {i : ℕ} (hi : i < K.A) :
    ∀ j ∈ (c.N.getD i ([], [])).2, j < K.M := by
  obtain ⟨-, -, hall⟩ := c.tabOK_spec h
  obtain ⟨-, -, -, hN⟩ := hall i hi
  intro j hj
  rw [hN] at hj
  simp only [List.mem_flatMap, List.mem_map, mt] at hj
  obtain ⟨e, ⟨q, -, rfl⟩, hj⟩ := hj
  simp only [List.mem_filter, List.mem_range] at hj
  exact hj.1

/-- The live-neighbour count of a real cell by the tables (the step inside `next_eq`). -/
theorem Data.count_eq {K : Skin} (c : Data) (h : c.tabOK K = true) (x ω : ℕ) {i : ℕ} (hi : i < K.A) :
    count (K.cfg x ω) (K.cell i) = cnt x (c.N.getD i ([], [])).1 + cnt ω (c.N.getD i ([], [])).2 ∧
      K.cfg x ω (K.cell i) = x.testBit i ∧ (K.cell i).isCell = c.C.getD i false := by
  obtain ⟨-, -, h⟩ := c.tabOK_spec h
  obtain ⟨hC, hS, hL, hN⟩ := h i hi
  refine ⟨?_, ?_, hC.symm⟩
  · rw [hN, cnt_eq, cnt_eq, ← countP_ev x ω _ hL, count, List.countP_map]
    exact List.countP_congr fun q _ => by simp [Function.comp, K.cfg_eq_ev x ω q]
  · rw [K.cfg_eq_ev, hS]; simp [ev]

/-- **The one-cell law of a skin cell is binomial**: with the tables checked and every coin of bias n/D = r, a real
cell i whose coin neighbours (`(N i).2`) are distinct coins, m of them, with k live real neighbours in x, is alive
one generation later with probability Σ_h C(m, h) r^h (1 − r)^(m − h) [B45/S345 at k + h]: the law of a cell with
m private coins of bias r, as in the dice surrogate. -/
theorem Data.marg_binom {K : Skin} (c : Data) (h : c.tabOK K = true) (x : Fin (2 ^ K.A)) {i : ℕ} (hi : i < K.A)
    (hcell : c.C.getD i false = true) (hnd : (c.N.getD i ([], [])).2.Nodup) :
    K.marg c.ρ x i = ∑ hh ∈ range ((c.N.getD i ([], [])).2.length + 1),
      Dice.bin (c.N.getD i ([], [])).2.length ((c.n : ℚ) / c.D) hh *
        (if rule ((x : ℕ).testBit i) (cnt x (c.N.getD i ([], [])).1 + hh) then 1 else 0) := by
  set N2 := (c.N.getD i ([], [])).2 with hN2
  set k := cnt x (c.N.getD i ([], [])).1
  set r : ℚ := (c.n : ℚ) / c.D
  set g : ℕ → ℚ := fun hh => if rule ((x : ℕ).testBit i) (k + hh) then 1 else 0
  have e1 : K.marg c.ρ x i = ∑ y, K.P c.ρ x y * (fun y : ℕ => if y.testBit i then (1 : ℚ) else 0) y := by
    unfold marg
    refine Finset.sum_congr rfl fun y _ => ?_
    split <;> simp_all
  have e2 := K.P_mul c.ρ x (fun y : ℕ => if y.testBit i then (1 : ℚ) else 0)
  rw [e1, e2]
  have hbit : ∀ ω, (K.next x ω).testBit i = rule ((x : ℕ).testBit i) (k + cnt ω N2) := by
    intro ω
    obtain ⟨hc1, hc2, hc3⟩ := c.count_eq h x ω hi
    rw [K.next_testBit x ω hi, step, hc1, hc2, hc3, hcell, Bool.true_and]
  have hcnt : ∀ ω, cnt ω N2 = heads N2.toFinset ω := by
    intro ω
    rw [cnt_eq, heads, List.countP_eq_length_filter, ← List.toFinset_card_of_nodup (hnd.filter _),
      List.toFinset_filter, Finset.card_filter]
  have hsub : N2.toFinset ⊆ range K.M := fun j hj =>
    mem_range.mpr (c.coins_lt h hi j (List.mem_toFinset.mp hj))
  have hcard : N2.toFinset.card = N2.length := List.toFinset_card_of_nodup hnd
  have := sum_heads r K.M N2.toFinset hsub g
  rw [hcard] at this
  rw [← this]
  refine Finset.sum_congr rfl fun ω _ => ?_
  simp only [hbit, hcnt, g]
  rfl

/-- Pascal's rule for the binomial weights inside a sum. -/
theorem binsum_succ (r : ℚ) (n : ℕ) (f : ℕ → ℚ) :
    ∑ h ∈ range (n + 1 + 1), Dice.bin (n + 1) r h * f h =
      (1 - r) * ∑ h ∈ range (n + 1), Dice.bin n r h * f h + r * ∑ h ∈ range (n + 1), Dice.bin n r h * f (h + 1) := by
  rw [sum_range_succ' (fun h => Dice.bin (n + 1) r h * f h) (n + 1)]
  simp only [bin_succ_succ, bin_succ_zero, add_mul, sum_add_distrib]
  rw [sum_range_succ (fun h => (1 - r) * Dice.bin n r (h + 1) * f (h + 1)) n, bin_over,
    sum_range_succ' (fun h => Dice.bin n r h * f h) n, mul_add, mul_sum, mul_sum]
  simp only [mul_zero, zero_mul, add_zero, mul_assoc]
  ring

/-- The dice cell law with two coin depths of one bias is the binomial law of all its coins. -/
theorem aliveProb_eq (r : ℚ) (m1 : ℕ) (s : Bool) : ∀ (m2 k : ℕ),
    Dice.aliveProb r r m1 m2 k s =
      ∑ h ∈ range (m1 + m2 + 1), Dice.bin (m1 + m2) r h * (if rule s (k + h) then 1 else 0)
  | 0, k => by
      unfold Dice.aliveProb
      simp only [Nat.add_zero, zero_add, range_one, sum_singleton]
      refine sum_congr rfl fun j _ => ?_
      simp [Dice.bin]
  | m2 + 1, k => by
      have ih0 := aliveProb_eq r m1 s m2 k
      have ih1 := aliveProb_eq r m1 s m2 (k + 1)
      have e : Dice.aliveProb r r m1 (m2 + 1) k s =
          (1 - r) * Dice.aliveProb r r m1 m2 k s + r * Dice.aliveProb r r m1 m2 (k + 1) s := by
        unfold Dice.aliveProb
        have inner : ∀ j, (∑ l ∈ range (m2 + 1 + 1), if rule s (k + j + l) then Dice.bin m1 r j * Dice.bin (m2 + 1) r l else 0) =
            (1 - r) * (∑ l ∈ range (m2 + 1), if rule s (k + j + l) then Dice.bin m1 r j * Dice.bin m2 r l else 0) +
            r * (∑ l ∈ range (m2 + 1), if rule s (k + 1 + j + l) then Dice.bin m1 r j * Dice.bin m2 r l else 0) := by
          intro j
          have hb := binsum_succ r m2 (fun l => Dice.bin m1 r j * (if rule s (k + j + l) then 1 else 0))
          have c1 : ∀ n l, (if rule s (k + j + l) then Dice.bin m1 r j * Dice.bin n r l else 0) =
              Dice.bin n r l * (Dice.bin m1 r j * (if rule s (k + j + l) then 1 else 0)) := by
            intro n l; split <;> ring
          have c2 : ∀ l, (if rule s (k + 1 + j + l) then Dice.bin m1 r j * Dice.bin m2 r l else 0) =
              Dice.bin m2 r l * (Dice.bin m1 r j * (if rule s (k + j + (l + 1)) then 1 else 0)) := by
            intro l
            rw [show k + 1 + j + l = k + j + (l + 1) by omega]
            split <;> ring
          simp only [c1, c2]
          exact hb
        simp only [inner, sum_add_distrib, ← mul_sum]
      rw [e, ih0, ih1, show m1 + (m2 + 1) = m1 + m2 + 1 by omega, binsum_succ]
      congr 2
      refine sum_congr rfl fun h _ => ?_
      rw [show k + 1 + h = k + (h + 1) by omega]

/-- **Equal one-cell marginals with the dice surrogate, for every skin**: with the tables checked and every coin
of bias r = n/D, a real cell whose coin neighbours are m₁ + m₂ distinct coins (for any split into the two depths)
is alive one generation after x with exactly the dice surrogate's cell probability `aliveProb r r m₁ m₂ k s`
(k its live real neighbours, s its state): the skin's one-cell marginals are the dice surrogate's. -/
theorem Data.marg_dice {K : Skin} (c : Data) (h : c.tabOK K = true) (x : Fin (2 ^ K.A)) {i : ℕ} (hi : i < K.A)
    (hcell : c.C.getD i false = true) (hnd : (c.N.getD i ([], [])).2.Nodup) (m1 m2 : ℕ)
    (hm : (c.N.getD i ([], [])).2.length = m1 + m2) :
    K.marg c.ρ x i = Dice.aliveProb ((c.n : ℚ) / c.D) ((c.n : ℚ) / c.D) m1 m2
      (cnt x (c.N.getD i ([], [])).1) ((x : ℕ).testBit i) := by
  rw [c.marg_binom h x hi hcell hnd, aliveProb_eq, hm]

end Skin
end Gump
