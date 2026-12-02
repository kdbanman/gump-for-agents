/-
**The dice arm's surrogate, with its two coin densities, is the product of the skin's one-cell marginals.**

  `sum_heads2`   the heads among two disjoint sets of coins of two biases are independent binomials;
  `Data.marg_two` with coins below index B of bias r₁ and the rest of bias r₂ (for a skin of one real layer, the
                 coin list is the layer one down and then the layer two down), a real cell with distinct coins has
                 the dice surrogate's cell law `aliveProb r₁ r₂ m₁ m₂ k s`;
  `pd_eq_faceP2` under a kernel test on the tables (`dcheck2`), the product of the skin's one-cell marginals with
                 those two biases IS `Face.P r₁ r₂`, entry for entry;
  `hull3_pd_dice2`, `torus113_pd_dice2`, `torus103_pd_dice2` at the dice arm's own densities ρ₁ = 11/25 (one layer
                 down) and ρ₂ = 21/50 (two layers down), on its 9-cell faces: so the surrogate whose lifetime the dice
                 arm certified (`hull3_tau`: ln τ ∈ (2.4837157463, 2.4837157464)) is exactly the product of the
                 one-cell marginals of gump's skin of one real layer on those coins.
-/
import GumpMath.SkinDiceAll

set_option maxRecDepth 100000

namespace Gump
namespace Skin
open Finset

/-- The weight of a pattern of M coins, coin j of bias ρ j. -/
def wR (ρ : ℕ → ℚ) (M ω : ℕ) : ℚ := ∏ j ∈ range M, if ω.testBit j then ρ j else 1 - ρ j

/-- **Two disjoint sets of coins of two biases**: their numbers of heads are independent binomials. -/
theorem sum_heads2 (ρ : ℕ → ℚ) (r1 r2 : ℚ) : ∀ (M : ℕ) (S1 S2 : Finset ℕ), S1 ⊆ range M → S2 ⊆ range M →
    Disjoint S1 S2 → (∀ j ∈ S1, ρ j = r1) → (∀ j ∈ S2, ρ j = r2) → ∀ g : ℕ → ℕ → ℚ,
    ∑ ω ∈ range (2 ^ M), wR ρ M ω * g (heads S1 ω) (heads S2 ω) =
      ∑ a ∈ range (S1.card + 1), Dice.bin S1.card r1 a * ∑ b ∈ range (S2.card + 1), Dice.bin S2.card r2 b * g a b
  | 0, S1, S2, h1, h2, _, _, _, g => by
      have e1 : S1 = ∅ := Finset.subset_empty.mp (by simpa using h1)
      have e2 : S2 = ∅ := Finset.subset_empty.mp (by simpa using h2)
      subst e1 e2
      simp [wR, Dice.bin, heads]
  | M + 1, S1, S2, h1, h2, hd, hr1, hr2, g => by
      have hlow : ∀ y < 2 ^ M, ∀ j < M, (2 ^ M + y).testBit j = y.testBit j := fun y _ j hj =>
        Nat.testBit_two_pow_add_gt hj y
      have htop0 : ∀ y < 2 ^ M, y.testBit M = false := fun y hy => Nat.testBit_lt_two_pow hy
      have htop1 : ∀ y < 2 ^ M, (2 ^ M + y).testBit M = true := fun y hy => by
        rw [Nat.testBit_two_pow_add_eq, htop0 y hy]; rfl
      have hw0 : ∀ y < 2 ^ M, wR ρ (M + 1) y = wR ρ M y * (1 - ρ M) := fun y hy => by
        rw [wR, prod_range_succ, htop0 y hy]; rfl
      have hw1 : ∀ y < 2 ^ M, wR ρ (M + 1) (2 ^ M + y) = wR ρ M y * ρ M := fun y hy => by
        rw [wR, prod_range_succ, htop1 y hy, wR]
        simp only [ite_true]
        congr 1
        exact prod_congr rfl fun j hj => by rw [hlow y hy j (mem_range.mp hj)]
      have hsub : ∀ S : Finset ℕ, S ⊆ range (M + 1) → S.erase M ⊆ range M := fun S hS j hj => by
        have hj' := mem_erase.mp hj
        have := mem_range.mp (hS hj'.2)
        exact mem_range.mpr (by omega)
      have hc0 : ∀ S : Finset ℕ, ∀ y < 2 ^ M, heads S y = heads (S.erase M) y := by
        intro S y hy
        unfold heads
        by_cases hM : M ∈ S
        · rw [← add_sum_erase S _ hM, htop0 y hy]; simp
        · rw [erase_eq_of_notMem hM]
      have hc1 : ∀ S : Finset ℕ, S ⊆ range (M + 1) → ∀ y < 2 ^ M,
          heads S (2 ^ M + y) = heads (S.erase M) y + (if M ∈ S then 1 else 0) := by
        intro S hS y hy
        unfold heads
        have hlowS : ∀ j ∈ S.erase M, (2 ^ M + y).testBit j = y.testBit j := fun j hj =>
          hlow y hy j (mem_range.mp (hsub S hS hj))
        by_cases hM : M ∈ S
        · rw [← add_sum_erase S _ hM, htop1 y hy, if_pos hM, add_comm]
          simp only [ite_true]
          congr 1
          exact sum_congr rfl fun j hj => by rw [hlowS j hj]
        · rw [if_neg hM, add_zero]
          have e : S.erase M = S := erase_eq_of_notMem hM
          rw [e]
          refine sum_congr rfl fun j hj => ?_
          rw [hlowS j (by rw [e]; exact hj)]
      have s0 : ∑ y ∈ range (2 ^ M), wR ρ (M + 1) y * g (heads S1 y) (heads S2 y) =
          ∑ y ∈ range (2 ^ M), wR ρ M y * (1 - ρ M) * g (heads (S1.erase M) y) (heads (S2.erase M) y) :=
        sum_congr rfl fun y hy => by
          rw [hw0 y (mem_range.mp hy), hc0 S1 y (mem_range.mp hy), hc0 S2 y (mem_range.mp hy)]
      have s1 : ∑ y ∈ range (2 ^ M), wR ρ (M + 1) (2 ^ M + y) * g (heads S1 (2 ^ M + y)) (heads S2 (2 ^ M + y)) =
          ∑ y ∈ range (2 ^ M), wR ρ M y * ρ M * g (heads (S1.erase M) y + (if M ∈ S1 then 1 else 0))
            (heads (S2.erase M) y + (if M ∈ S2 then 1 else 0)) :=
        sum_congr rfl fun y hy => by
          rw [hw1 y (mem_range.mp hy), hc1 S1 h1 y (mem_range.mp hy), hc1 S2 h2 y (mem_range.mp hy)]
      rw [pow_succ, mul_two, sum_range_add, s0, s1]
      have hd' : Disjoint (S1.erase M) (S2.erase M) :=
        Finset.disjoint_of_subset_left (erase_subset _ _) (Finset.disjoint_of_subset_right (erase_subset _ _) hd)
      have hr1' : ∀ j ∈ S1.erase M, ρ j = r1 := fun j hj => hr1 j (mem_of_mem_erase hj)
      have hr2' : ∀ j ∈ S2.erase M, ρ j = r2 := fun j hj => hr2 j (mem_of_mem_erase hj)
      have IH := sum_heads2 ρ r1 r2 M (S1.erase M) (S2.erase M) (hsub S1 h1) (hsub S2 h2) hd' hr1' hr2'
      by_cases hM1 : M ∈ S1
      · have hM2 : M ∉ S2 := fun h => Finset.disjoint_left.mp hd hM1 h
        have e2 : S2.erase M = S2 := erase_eq_of_notMem hM2
        have hcard : S1.card = (S1.erase M).card + 1 := (card_erase_add_one hM1).symm
        simp only [if_pos hM1, if_neg hM2, add_zero, hr1 M hM1]
        have i1 := IH g
        have i2 := IH (fun a b => g (a + 1) b)
        have e3 : ∑ y ∈ range (2 ^ M), wR ρ M y * (1 - r1) * g (heads (S1.erase M) y) (heads (S2.erase M) y) +
              ∑ y ∈ range (2 ^ M), wR ρ M y * r1 * g (heads (S1.erase M) y + 1) (heads (S2.erase M) y) =
            (1 - r1) * ∑ y ∈ range (2 ^ M), wR ρ M y * g (heads (S1.erase M) y) (heads (S2.erase M) y) +
              r1 * ∑ y ∈ range (2 ^ M), wR ρ M y * g (heads (S1.erase M) y + 1) (heads (S2.erase M) y) := by
          rw [mul_sum, mul_sum]
          congr 1 <;> exact sum_congr rfl fun y _ => by ring
        rw [e3, i1, i2, hcard, binsum_succ r1, e2]
      · by_cases hM2 : M ∈ S2
        · have e1 : S1.erase M = S1 := erase_eq_of_notMem hM1
          have hcard : S2.card = (S2.erase M).card + 1 := (card_erase_add_one hM2).symm
          simp only [if_pos hM2, if_neg hM1, add_zero, hr2 M hM2]
          have i1 := IH g
          have i2 := IH (fun a b => g a (b + 1))
          have e3 : ∑ y ∈ range (2 ^ M), wR ρ M y * (1 - r2) * g (heads (S1.erase M) y) (heads (S2.erase M) y) +
                ∑ y ∈ range (2 ^ M), wR ρ M y * r2 * g (heads (S1.erase M) y) (heads (S2.erase M) y + 1) =
              (1 - r2) * ∑ y ∈ range (2 ^ M), wR ρ M y * g (heads (S1.erase M) y) (heads (S2.erase M) y) +
                r2 * ∑ y ∈ range (2 ^ M), wR ρ M y * g (heads (S1.erase M) y) (heads (S2.erase M) y + 1) := by
            rw [mul_sum, mul_sum]
            congr 1 <;> exact sum_congr rfl fun y _ => by ring
          rw [e3, i1, i2, hcard, e1]
          have inner : ∀ a, Dice.bin S1.card r1 a *
              ∑ b ∈ range ((S2.erase M).card + 1 + 1), Dice.bin ((S2.erase M).card + 1) r2 b * g a b =
              (1 - r2) * (Dice.bin S1.card r1 a * ∑ b ∈ range ((S2.erase M).card + 1),
                Dice.bin (S2.erase M).card r2 b * g a b) +
              r2 * (Dice.bin S1.card r1 a * ∑ b ∈ range ((S2.erase M).card + 1),
                Dice.bin (S2.erase M).card r2 b * g a (b + 1)) := by
            intro a; rw [binsum_succ r2]; ring
          rw [sum_congr rfl (fun a _ => inner a), sum_add_distrib, ← mul_sum, ← mul_sum]
        · have e1 : S1.erase M = S1 := erase_eq_of_notMem hM1
          have e2 : S2.erase M = S2 := erase_eq_of_notMem hM2
          simp only [if_neg hM1, if_neg hM2, add_zero]
          rw [← sum_add_distrib]
          have := IH g
          rw [e1, e2] at this
          rw [← this, e1, e2]
          exact sum_congr rfl fun y _ => by ring


/-- **The one-cell law with two coin biases**: with the tables checked, coins below index B of bias r₁ and the
others of bias r₂ (for a skin of one real layer: the coins one layer down, then those two layers down), a real cell
whose coin neighbours are distinct coins is alive one generation after x with probability
`aliveProb r₁ r₂ m₁ m₂ k s`, m₁ and m₂ its coin neighbours below and above index B: the dice surrogate's cell law. -/
theorem Data.marg_two {K : Skin} (c : Data) (h : c.tabOK K = true) (ρ : ℕ → ℚ) (r1 r2 : ℚ) (B : ℕ)
    (hρ1 : ∀ j < B, ρ j = r1) (hρ2 : ∀ j, B ≤ j → ρ j = r2) (x : Fin (2 ^ K.A)) {i : ℕ} (hi : i < K.A)
    (hcell : c.C.getD i false = true) (hnd : (c.N.getD i ([], [])).2.Nodup) :
    K.marg ρ x i = Dice.aliveProb r1 r2 ((c.N.getD i ([], [])).2.filter (fun j => decide (j < B))).length
      ((c.N.getD i ([], [])).2.filter (fun j => decide (B ≤ j))).length
      (cnt x (c.N.getD i ([], [])).1) ((x : ℕ).testBit i) := by
  set N2 := (c.N.getD i ([], [])).2 with hN2
  set k := cnt x (c.N.getD i ([], [])).1
  have e1 : K.marg ρ x i = ∑ y, K.P ρ x y * (fun y : ℕ => if y.testBit i then (1 : ℚ) else 0) y := by
    unfold marg
    refine Finset.sum_congr rfl fun y _ => ?_
    split <;> simp_all
  have e2 := K.P_mul ρ x (fun y : ℕ => if y.testBit i then (1 : ℚ) else 0)
  rw [e1, e2]
  have hbit : ∀ ω, (K.next x ω).testBit i = rule ((x : ℕ).testBit i) (k + cnt ω N2) := by
    intro ω
    obtain ⟨hc1, hc2, hc3⟩ := c.count_eq h x ω hi
    rw [K.next_testBit x ω hi, step, hc1, hc2, hc3, hcell, Bool.true_and]
  set S1 := N2.toFinset.filter (fun j => j < B)
  set S2 := N2.toFinset.filter (fun j => ¬ j < B)
  have hcnt : ∀ ω, cnt ω N2 = heads S1 ω + heads S2 ω := by
    intro ω
    rw [cnt_eq, List.countP_eq_length_filter, ← List.toFinset_card_of_nodup (hnd.filter _),
      List.toFinset_filter, Finset.card_filter, heads, heads, sum_filter_add_sum_filter_not]
  have hsub : N2.toFinset ⊆ range K.M := fun j hj =>
    mem_range.mpr (c.coins_lt h hi j (List.mem_toFinset.mp hj))
  have hS1 : S1 ⊆ range K.M := fun j hj => hsub (mem_filter.mp hj).1
  have hS2 : S2 ⊆ range K.M := fun j hj => hsub (mem_filter.mp hj).1
  have hdis : Disjoint S1 S2 := Finset.disjoint_left.mpr fun j h1 h2 => (mem_filter.mp h2).2 (mem_filter.mp h1).2
  have hr1 : ∀ j ∈ S1, ρ j = r1 := fun j hj => hρ1 j (mem_filter.mp hj).2
  have hr2 : ∀ j ∈ S2, ρ j = r2 := fun j hj => hρ2 j (by have := (mem_filter.mp hj).2; omega)
  have hc1 : S1.card = (N2.filter (fun j => decide (j < B))).length := by
    rw [← List.toFinset_card_of_nodup (hnd.filter _), List.toFinset_filter]
    congr 1
  have hc2 : S2.card = (N2.filter (fun j => decide (B ≤ j))).length := by
    rw [← List.toFinset_card_of_nodup (hnd.filter _), List.toFinset_filter]
    congr 1
    ext j
    simp [S2]
  have := sum_heads2 ρ r1 r2 K.M S1 S2 hS1 hS2 hdis hr1 hr2
    (fun a b => if rule ((x : ℕ).testBit i) (k + (a + b)) then (1 : ℚ) else 0)
  have hsum : ∑ ω ∈ range (2 ^ K.M), K.weight ρ ω * (fun y : ℕ => if y.testBit i then (1 : ℚ) else 0) (K.next x ω) =
      ∑ ω ∈ range (2 ^ K.M), wR ρ K.M ω *
        (fun a b => if rule ((x : ℕ).testBit i) (k + (a + b)) then (1 : ℚ) else 0) (heads S1 ω) (heads S2 ω) := by
    refine Finset.sum_congr rfl fun ω _ => ?_
    simp only [hbit, hcnt]
    rfl
  rw [hsum, this, hc1, hc2, Dice.aliveProb]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [mul_sum]
  refine Finset.sum_congr rfl fun b _ => ?_
  rw [show k + a + b = k + (a + b) by omega]
  split <;> ring

/-- Per cell, two depths: distinct coins, m₁ of them below index B and m₂ from B on as in the face; real
neighbours a permutation of the face's in-layer neighbours. -/
def dcheck2 (c : Data) (A B : ℕ) (F : Dice.Face) : Bool :=
  (List.range A).all fun i => c.C.getD i false && decide (c.N.getD i ([], [])).2.Nodup &&
    decide (((c.N.getD i ([], [])).2.filter (fun j => decide (j < B))).length = F.m1 i) &&
    decide (((c.N.getD i ([], [])).2.filter (fun j => decide (B ≤ j))).length = F.m2 i) &&
    decide ((c.N.getD i ([], [])).1.Perm (F.nb i))

/-- Coin j of bias r₁ below index B, r₂ from B on. -/
def ρB (B : ℕ) (r1 r2 : ℚ) : ℕ → ℚ := fun j => if j < B then r1 else r2

/-- **The product of the skin's one-cell marginals with two coin densities is the dice surrogate**, under
`dcheck2`. -/
theorem pd_eq_faceP2 {K : Skin} (c : Data) (h : c.tabOK K = true) (F : Dice.Face) (hA : K.A = F.A) (B : ℕ)
    (r1 r2 : ℚ) (hc : dcheck2 c K.A B F = true) (x y : Fin (2 ^ K.A)) :
    K.Pd (ρB B r1 r2) x y = F.P r1 r2 ⟨x, hA ▸ x.2⟩ ⟨y, hA ▸ y.2⟩ := by
  simp only [dcheck2, List.all_eq_true, List.mem_range, Bool.and_eq_true, decide_eq_true_eq] at hc
  unfold Pd Dice.Face.P
  rw [show range F.A = range K.A by rw [hA]]
  refine prod_congr rfl fun i hi => ?_
  have hi' := mem_range.mp hi
  obtain ⟨⟨⟨⟨hC, hnd⟩, hm1⟩, hm2⟩, hp⟩ := hc i hi'
  have e : K.marg (ρB B r1 r2) x i = F.a r1 r2 x i := by
    rw [c.marg_two h (ρB B r1 r2) r1 r2 B (fun j hj => by simp [ρB, hj])
      (fun j hj => by simp [ρB, Nat.not_lt.mpr hj]) x hi' hC hnd, hm1, hm2, Dice.Face.a, Dice.Face.k, cnt_eq,
      hp.countP_eq]
  simp only [e]

theorem hull3D.ok2 : dcheck2 hull3D.data (ofHull 3 1).A 9 (Dice.hull 3) = true := by decide +kernel

/-- **The dice arm's surrogate on `Dice.hull 3`, at its own densities ρ₁ = 11/25 and ρ₂ = 21/50, is the product of the
one-cell marginals of the skin `ofHull 3 1` with coins of bias 11/25 one layer down and 21/50 two layers down.** -/
theorem hull3_pd_dice2 (x y : Fin (2 ^ (ofHull 3 1).A)) :
    (ofHull 3 1).Pd (ρB 9 Dice.ρ1 Dice.ρ2) x y =
      (Dice.hull 3).P Dice.ρ1 Dice.ρ2 ⟨x, hull3D.hA ▸ x.2⟩ ⟨y, hull3D.hA ▸ y.2⟩ :=
  pd_eq_faceP2 hull3D.data hull3D.tab (Dice.hull 3) hull3D.hA 9 Dice.ρ1 Dice.ρ2 hull3D.ok2 x y

theorem torus113D.ok2 : dcheck2 torus113D.data (ofTorus 1 1 3 1).A 9 (Dice.torus 1 1 3) = true := by decide +kernel

/-- **The dice arm's surrogate on `Dice.torus 1 1 3`, at its own densities ρ₁ = 11/25 and ρ₂ = 21/50, is the product of the
one-cell marginals of the skin `ofTorus 1 1 3 1` with coins of bias 11/25 one layer down and 21/50 two layers down.** -/
theorem torus113_pd_dice2 (x y : Fin (2 ^ (ofTorus 1 1 3 1).A)) :
    (ofTorus 1 1 3 1).Pd (ρB 9 Dice.ρ1 Dice.ρ2) x y =
      (Dice.torus 1 1 3).P Dice.ρ1 Dice.ρ2 ⟨x, torus113D.hA ▸ x.2⟩ ⟨y, torus113D.hA ▸ y.2⟩ :=
  pd_eq_faceP2 torus113D.data torus113D.tab (Dice.torus 1 1 3) torus113D.hA 9 Dice.ρ1 Dice.ρ2 torus113D.ok2 x y

theorem torus103D.ok2 : dcheck2 torus103D.data (ofTorus 1 0 3 1).A 9 (Dice.torus 1 0 3) = true := by decide +kernel

/-- **The dice arm's surrogate on `Dice.torus 1 0 3`, at its own densities ρ₁ = 11/25 and ρ₂ = 21/50, is the product of the
one-cell marginals of the skin `ofTorus 1 0 3 1` with coins of bias 11/25 one layer down and 21/50 two layers down.** -/
theorem torus103_pd_dice2 (x y : Fin (2 ^ (ofTorus 1 0 3 1).A)) :
    (ofTorus 1 0 3 1).Pd (ρB 9 Dice.ρ1 Dice.ρ2) x y =
      (Dice.torus 1 0 3).P Dice.ρ1 Dice.ρ2 ⟨x, torus103D.hA ▸ x.2⟩ ⟨y, torus103D.hA ▸ y.2⟩ :=
  pd_eq_faceP2 torus103D.data torus103D.tab (Dice.torus 1 0 3) torus103D.hA 9 Dice.ρ1 Dice.ρ2 torus103D.ok2 x y

end Skin
end Gump
