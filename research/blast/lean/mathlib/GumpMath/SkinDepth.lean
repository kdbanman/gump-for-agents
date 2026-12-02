/-
**Three real layers against four: the firewall as a theorem about depth**, for every wrapped face and every hull
face (`ofTorus`, `ofHull`, `SkinFaces.lean`).

A *set of real layers strictly below the face* is closed if, once all its cells are dead, they stay dead whatever
the coins show and whatever the face (and every other cell) does.

* **d ≥ 4** (`ofTorus_firewall`, `ofHull_firewall`): the three real layers d − 3, d − 2, d − 1 just above the coins
  lie strictly below the face; once they are dead they stay dead whatever the coins and the face do, and from
  then on every coin pattern gives the same next state: the face evolves by a rule that reads no coin. The
  killing set "face dead or band dead" is closed (`ofTorus_fw_closed`, `ofHull_fw_closed`, every d ≥ 1).
* **d = 2, 3** (`ofTorus_no_firewall`, `ofHull_no_firewall`): NO nonempty set of real layers strictly below the
  face is closed. If the set holds the bottom real layer, the state "the face alive, every other real cell dead"
  with every coin heads gives a birth in the bottom layer (at d = 3 a bottom cell sees one live face cell two
  layers up and three heads: 4; at d = 2 it sees two face cells and three heads: 5); otherwise (d = 3, layer 1
  only) "face and layer 2 alive, layer 1 dead" with every coin heads gives a birth in layer 1 (2 + 2 + 1 = 5).
* `ofTorus_firewall_iff`, `ofHull_firewall_iff`: **a closed nonempty set of real layers strictly below the face
  exists iff d ≥ 4** (wrapped faces: every H, D ≥ 1, every K; hull faces: every odd R ≥ 9).

The counts are T1's layer histogram (`countP_offsets_dot`: 1, 2, 6, 2, 1 neighbours at Δs = −4, …, +4) applied to
states in which a cell's state depends only on its layer (`layerState`): on a wrapped face every layer is a whole
period of the slab (`ofTorus_cfg_layer`, through `Dice.red_mem`); on a hull face the witness cell is taken far
enough from the hull's other faces that its neighbours all have non-negative coordinates (`ofHull_cfg_layer`).
-/
import GumpMath.SkinKill
import GumpMath.DiceTorusReg

set_option linter.unusedSectionVars false

namespace Gump
namespace Skin
open Gump.Dice

/-! ### Counting by layers (T1) -/

/-- 1 if b, 0 otherwise. -/
def bv (b : Bool) : ℕ := if b then 1 else 0

/-- **T1 as a count**: a test on the layer offset Δs = d111·o of the twelve neighbour offsets counts its values
at −4, −2, 0, 2, 4 with multiplicities 1, 2, 6, 2, 1, for every orientation. -/
theorem countP_offsets_dot (a : Axis) (f : ℤ → Bool) :
    (offsets a).countP (fun o => f (d111.dot o)) =
      bv (f (-4)) + 2 * bv (f (-2)) + 6 * bv (f 0) + 2 * bv (f 2) + bv (f 4) := by
  cases a <;>
  · simp only [offsets, d111, Diag.dot, sg, ite_true, List.countP_cons, List.countP_nil]
    norm_num
    cases f (-4) <;> cases f (-2) <;> cases f 0 <;> cases f 2 <;> cases f 4 <;> simp [bv]

/-- **The live-neighbour count of a configuration that depends only on the layer** around p. -/
theorem count_layers (c : Config) (p : Pt) (h : ℤ → Bool) (hc : ∀ q ∈ nbrs p, c q = h (d111.dot q)) :
    count c p = bv (h (d111.dot p + -4)) + 2 * bv (h (d111.dot p + -2)) + 6 * bv (h (d111.dot p + 0)) +
      2 * bv (h (d111.dot p + 2)) + bv (h (d111.dot p + 4)) := by
  have e : count c p = (offsets p.axis).countP (fun o => (fun v => h (d111.dot p + v)) (d111.dot o)) := by
    unfold count nbrs
    rw [List.countP_map]
    apply List.countP_congr
    intro o ho
    simp only [Function.comp]
    rw [hc _ (List.mem_map.mpr ⟨o, ho, rfl⟩), Diag.dot_add]
  rw [e]
  exact countP_offsets_dot p.axis (fun v => h (d111.dot p + v))

theorem cell_dot_odd {q : Pt} (hq : q.isCell = true) : d111.dot q % 2 = 1 := by
  have := (isCell_iff_sum q).mp hq
  rw [d111_dot]
  omega

/-! ### States that depend only on the layer -/

theorem getD_eq_get {l : List Pt} {i : ℕ} (hi : i < l.length) : l.getD i ⟨0, 0, 0⟩ = l[i] := by
  rw [List.getD_eq_getElem?_getD, List.getElem?_eq_getElem hi]; rfl

theorem on_bits (l : List Pt) (φ : Pt → Bool) (q : Pt) :
    on l (bits (fun i => φ (l.getD i ⟨0, 0, 0⟩)) l.length) q = (decide (q ∈ l) && φ q) := by
  apply Bool.eq_iff_iff.mpr
  rw [on_iff]
  simp only [Bool.and_eq_true, decide_eq_true_eq]
  constructor
  · rintro ⟨i, hi, hq, hb⟩
    rw [testBit_bits] at hb
    simp only [hi, decide_true, Bool.true_and] at hb
    rw [hq] at hb
    refine ⟨?_, hb⟩
    rw [← hq, getD_eq_get hi]
    exact List.getElem_mem hi
  · rintro ⟨hm, hφ⟩
    obtain ⟨i, hi, rfl⟩ := List.mem_iff_getElem.mp hm
    refine ⟨i, hi, getD_eq_get hi, ?_⟩
    rw [testBit_bits]
    simp [hi, getD_eq_get hi, hφ]

theorem on_all (l : List Pt) (q : Pt) : on l (2 ^ l.length - 1) q = decide (q ∈ l) := by
  apply Bool.eq_iff_iff.mpr
  rw [on_iff]
  simp only [Nat.testBit_two_pow_sub_one, decide_eq_true_eq]
  constructor
  · rintro ⟨i, hi, hq, -⟩
    rw [← hq, getD_eq_get hi]
    exact List.getElem_mem hi
  · intro hm
    obtain ⟨i, hi, rfl⟩ := List.mem_iff_getElem.mp hm
    exact ⟨i, hi, getD_eq_get hi, hi⟩

/-- The state in which a real cell is alive iff its layer d111·p passes the test hR. -/
def layerState (K : Skin) (hR : ℤ → Bool) : ℕ := bits (fun i => hR (d111.dot (K.cell i))) K.A

/-- Every coin heads. -/
def allHeads (K : Skin) : ℕ := 2 ^ K.M - 1

theorem layerState_testBit (K : Skin) (hR : ℤ → Bool) {i : ℕ} (hi : i < K.A) :
    (layerState K hR).testBit i = hR (d111.dot (K.cell i)) := by
  rw [layerState, testBit_bits]; simp [hi]

theorem cfg_layer (K : Skin) (hR : ℤ → Bool) (q : Pt) :
    K.cfg (layerState K hR) (allHeads K) q =
      ((decide (K.red q ∈ K.real) && hR (d111.dot (K.red q))) || decide (K.red q ∈ K.coin)) := by
  have h1 : on K.real (layerState K hR) (K.red q) = (decide (K.red q ∈ K.real) && hR (d111.dot (K.red q))) :=
    on_bits K.real (fun p => hR (d111.dot p)) (K.red q)
  have h2 : on K.coin (allHeads K) (K.red q) = decide (K.red q ∈ K.coin) := on_all K.coin (K.red q)
  show (on K.real (layerState K hR) (K.red q) || on K.coin (allHeads K) (K.red q)) = _
  rw [h1, h2]

/-- The cells of a skin whose live cells, in x, avoid the layers S (a set of levels d111·p). -/
def LayersDead (K : Skin) (S : ℤ → Prop) (x : ℕ) : Prop :=
  ∀ i < K.A, x.testBit i = true → ¬ S (d111.dot (K.cell i))

/-- **The set of states with the layers S dead is closed**: no coin pattern takes it out of itself. -/
def LayersClosed (K : Skin) (S : ℤ → Prop) : Prop :=
  ∀ x < 2 ^ K.A, K.LayersDead S x → ∀ ω, K.LayersDead S (K.next x ω)

/-! ### The skin under a wrapped face -/

section Torus
variable {H K D d : ℕ}

theorem wLayer_mem_real {j : ℕ} (hj : j < d) {p : Pt} (hp : p ∈ wLayer H D j) : p ∈ (ofTorus H K D d).real := by
  simp only [ofTorus, List.mem_append, List.mem_flatMap, List.mem_range]
  rcases j with _ | j
  · exact Or.inl hp
  · exact Or.inr ⟨j, by omega, hp⟩

theorem ofTorus_real_dot (hd : 1 ≤ d) {p : Pt} (hp : p ∈ (ofTorus H K D d).real) :
    ∃ j : ℕ, j < d ∧ d111.dot p = 1 - 2 * (j : ℤ) := by
  simp only [ofTorus, List.mem_append, List.mem_flatMap, List.mem_range] at hp
  rcases hp with hp | ⟨j, hj, hp⟩
  · exact ⟨0, by omega, by rw [wLayer_dot hp]⟩
  · exact ⟨j + 1, by omega, by rw [wLayer_dot hp]⟩

theorem ofTorus_coin_dot {p : Pt} (hp : p ∈ (ofTorus H K D d).coin) :
    d111.dot p = 1 - 2 * (d : ℤ) ∨ d111.dot p = -1 - 2 * (d : ℤ) := by
  simp only [ofTorus, List.mem_append] at hp
  rcases hp with hp | hp
  · left; rw [wLayer_dot hp]
  · right; rw [wLayer_dot hp]; push_cast; ring

theorem ofTorus_red_mem (hH : 0 < H) (hD : 0 < D) {q : Pt} (hq : q.isCell = true) {j : ℕ}
    (hj : d111.dot q = 1 - 2 * (j : ℤ)) : (ofTorus H K D d).red q ∈ wLayer H D j := by
  have hdep : depth q = j := by
    simp only [depth]; rw [d111_dot] at hj; omega
  simp only [ofTorus, hq, ite_true, hdep, wLayer, List.mem_map]
  exact ⟨_, red_mem H K D hH hD _, rfl⟩

/-- The configuration of a layer state under all coins heads on a wrapped face, as a function of the level. -/
def torusG (d : ℕ) (hR : ℤ → Bool) (s : ℤ) : Bool :=
  (decide (3 - 2 * (d : ℤ) ≤ s ∧ s ≤ 1) && hR s) || decide (s = 1 - 2 * (d : ℤ) ∨ s = -1 - 2 * (d : ℤ))

/-- On a wrapped face, a state that depends only on the layer, with every coin heads, is a configuration that
depends only on the layer: at a cell of level s it is alive iff s is a real level (3 − 2d ≤ s ≤ 1) passing hR,
or a coin level (1 − 2d or −1 − 2d). -/
theorem ofTorus_cfg_layer (hH : 0 < H) (hD : 0 < D) (hd : 1 ≤ d) (hR : ℤ → Bool) {q : Pt}
    (hq : q.isCell = true) :
    (ofTorus H K D d).cfg (layerState (ofTorus H K D d) hR) (allHeads (ofTorus H K D d)) q =
      torusG d hR (d111.dot q) := by
  rw [cfg_layer, ofTorus_red_dot, torusG]
  have hodd := cell_dot_odd hq
  have hreal : (ofTorus H K D d).red q ∈ (ofTorus H K D d).real ↔
      (3 - 2 * (d : ℤ) ≤ d111.dot q ∧ d111.dot q ≤ 1) := by
    constructor
    · intro hm
      obtain ⟨j, hj, e⟩ := ofTorus_real_dot hd hm
      rw [ofTorus_red_dot] at e
      omega
    · rintro ⟨h1, h2⟩
      obtain ⟨j, hj⟩ : ∃ j : ℕ, d111.dot q = 1 - 2 * (j : ℤ) := ⟨((1 - d111.dot q) / 2).toNat, by omega⟩
      exact wLayer_mem_real (by omega) (ofTorus_red_mem hH hD hq hj)
  have hcoin : (ofTorus H K D d).red q ∈ (ofTorus H K D d).coin ↔
      (d111.dot q = 1 - 2 * (d : ℤ) ∨ d111.dot q = -1 - 2 * (d : ℤ)) := by
    constructor
    · intro hm
      have := ofTorus_coin_dot hm
      rwa [ofTorus_red_dot] at this
    · rintro (h | h)
      · have := ofTorus_red_mem (K := K) (d := d) hH hD hq h
        simp only [ofTorus, List.mem_append]; exact Or.inl this
      · have := ofTorus_red_mem (K := K) (d := d) (j := d + 1) hH hD hq (by push_cast; linarith)
        simp only [ofTorus, List.mem_append]; exact Or.inr this
  rw [Bool.eq_iff_iff]
  simp only [Bool.or_eq_true, Bool.and_eq_true, decide_eq_true_eq, hreal, hcoin]

/-- A real cell of the wrapped skin at depth j < d, and its index. -/
theorem ofTorus_cell_at (hH : 0 < H) (hD : 0 < D) {j : ℕ} (hj : j < d) :
    ∃ i < (ofTorus H K D d).A, (ofTorus H K D d).cell i = down j (abCell 0 0 0) := by
  have hm : down j (abCell 0 0 0) ∈ (ofTorus H K D d).real := by
    apply wLayer_mem_real hj
    simp only [wLayer, List.mem_map]
    refine ⟨abCell 0 0 0, ?_, rfl⟩
    simp only [gridCells, List.mem_flatMap, List.mem_map, List.mem_range]
    exact ⟨0, hH, 0, hD, 0, by norm_num, rfl⟩
  obtain ⟨i, hi, e⟩ := List.mem_iff_getElem.mp hm
  exact ⟨i, hi, by rw [cell, getD_eq_get hi, e]⟩

theorem down_abCell (j : ℕ) : down j (abCell 0 0 0) = ⟨1 - 2 * (j : ℤ), 0, 0⟩ := by
  simp [down, abCell]

/-- The next state, at a real cell, of a layer state with every coin heads, by T1's count. -/
theorem ofTorus_next_layer (hH : 0 < H) (hD : 0 < D) (hd : 1 ≤ d) (hR : ℤ → Bool) {j : ℕ} (hj : j < d) :
    ∃ i < (ofTorus H K D d).A, d111.dot ((ofTorus H K D d).cell i) = 1 - 2 * (j : ℤ) ∧
      ((ofTorus H K D d).next (layerState (ofTorus H K D d) hR) (allHeads (ofTorus H K D d))).testBit i =
        rule (hR (1 - 2 * (j : ℤ)))
          (bv (torusG d hR (1 - 2 * (j : ℤ) + -4)) + 2 * bv (torusG d hR (1 - 2 * (j : ℤ) + -2)) +
            6 * bv (torusG d hR (1 - 2 * (j : ℤ) + 0)) + 2 * bv (torusG d hR (1 - 2 * (j : ℤ) + 2)) +
            bv (torusG d hR (1 - 2 * (j : ℤ) + 4))) := by
  obtain ⟨i, hi, hc⟩ := ofTorus_cell_at (K := K) hH hD hj
  have hp : d111.dot ((ofTorus H K D d).cell i) = 1 - 2 * (j : ℤ) := by
    rw [hc, down_abCell, d111_dot]; ring
  refine ⟨i, hi, hp, ?_⟩
  have hcell : ((ofTorus H K D d).cell i).isCell = true := by
    rw [hc, down_abCell]; rw [isCell_iff_sum]; simp <;> omega
  rw [next_testBit _ _ _ hi]
  simp only [step, hcell, Bool.true_and]
  have hself := ofTorus_cfg_layer (K := K) hH hD hd hR hcell
  have hcnt := count_layers ((ofTorus H K D d).cfg (layerState (ofTorus H K D d) hR) (allHeads (ofTorus H K D d)))
    ((ofTorus H K D d).cell i) (torusG d hR)
    (fun q hq => ofTorus_cfg_layer (K := K) hH hD hd hR (nbrs_isCell _ hcell q hq))
  have h1 : 3 - 2 * (d : ℤ) ≤ 1 - 2 * (j : ℤ) ∧ 1 - 2 * (j : ℤ) ≤ 1 := by omega
  have h2 : ¬ (1 - 2 * (j : ℤ) = 1 - 2 * (d : ℤ) ∨ 1 - 2 * (j : ℤ) = -1 - 2 * (d : ℤ)) := by omega
  have e1 : torusG d hR (1 - 2 * (j : ℤ)) = hR (1 - 2 * (j : ℤ)) := by
    unfold torusG
    rw [decide_eq_true h1, decide_eq_false h2, Bool.true_and, Bool.or_false]
  rw [hcnt, hself, hp, e1]

/-- **d ≥ 4 on every wrapped face: the firewall.** The three real layers just above the coins lie strictly below
the face; once they are dead they stay dead whatever the coins show and whatever the face does, and every coin
pattern then gives the same next state (the face evolves by a rule that reads no coin). -/
theorem ofTorus_firewall (hd : 4 ≤ d) :
    (∀ i < wFace H D, 1 - 2 * (d : ℤ) + 6 < d111.dot ((ofTorus H K D d).cell i)) ∧
    ∀ x, (ofTorus H K D d).bandDead d111 (1 - 2 * d) x = true → ∀ ω,
      (ofTorus H K D d).bandDead d111 (1 - 2 * d) ((ofTorus H K D d).next x ω) = true ∧
      (ofTorus H K D d).next x ω = (ofTorus H K D d).next x 0 := by
  refine ⟨fun i hi => by rw [ofTorus_face hi]; omega, fun x hx ω => ⟨?_, ?_⟩⟩
  · exact (ofTorus_layered H K D d).band_closed (fun _ hi => ofTorus_real (by omega) hi) hx ω
  · exact (ofTorus_layered H K D d).deaf (fun _ hi => ofTorus_real (by omega) hi) hx ω

/-- **The firewall chain's killing set is closed** on every wrapped face, every d ≥ 1: "the face is dead, or the
three real layers above the coins are dead". -/
theorem ofTorus_fw_closed (hd : 1 ≤ d) :
    (ofTorus H K D d).ClosedBy ((ofTorus H K D d).fwKill (wFace H D) d111 (1 - 2 * d)) :=
  (ofTorus_layered H K D d).fw_closed (fun _ hi => ofTorus_real hd hi) (C := -1) (by omega)
    (fun _ hi hF => (ofTorus_deep hi hF).1) (fun _ _ hF => by rw [ofTorus_face hF]; norm_num)

/-- **d = 2, 3 on every wrapped face: no firewall.** For every nonempty set S of real layers strictly below the
face (levels 1 − 2j, 1 ≤ j ≤ d − 1), some state with every layer of S dead is taken by some coin pattern to a
state with a live cell in S. -/
theorem ofTorus_no_firewall (hH : 0 < H) (hD : 0 < D) (hd2 : 2 ≤ d) (hd3 : d ≤ 3) (S : ℤ → Prop)
    (hS : ∀ s, S s → ∃ j : ℕ, 1 ≤ j ∧ j < d ∧ s = 1 - 2 * (j : ℤ)) (hne : ∃ s, S s) :
    ∃ x < 2 ^ (ofTorus H K D d).A, (ofTorus H K D d).LayersDead S x ∧ ∃ ω,
      ¬ (ofTorus H K D d).LayersDead S ((ofTorus H K D d).next x ω) := by
  have hS1 : ¬ S 1 := fun h => by obtain ⟨j, hj, -, e⟩ := hS 1 h; omega
  by_cases hb : S (3 - 2 * (d : ℤ))
  · -- the face alive, everything else dead; a birth in the bottom layer
    refine ⟨layerState (ofTorus H K D d) (fun s => decide (s = 1)), bits_lt _ _, ?_, allHeads (ofTorus H K D d), ?_⟩
    · intro i hi hbit
      rw [layerState_testBit _ _ hi] at hbit
      simp only [decide_eq_true_eq] at hbit
      rw [hbit]; exact hS1
    · obtain ⟨i, hi, hdot, hn⟩ := ofTorus_next_layer (K := K) (d := d) hH hD (by omega)
        (fun s => decide (s = 1)) (j := d - 1) (by omega)
      intro hdead
      have e : (1 - 2 * ((d - 1 : ℕ) : ℤ)) = 3 - 2 * (d : ℤ) := by omega
      apply hdead i hi _ (by rw [hdot, e]; exact hb)
      rw [hn]
      interval_cases d <;> decide
  · -- d = 3 and S = {layer 1}: face and layer 2 alive, layer 1 dead; a birth in layer 1
    obtain ⟨s, hs⟩ := hne
    obtain ⟨j, hj1, hjd, rfl⟩ := hS s hs
    have hd3' : d = 3 := by
      by_contra h
      have : d = 2 := by omega
      subst this
      have : j = 1 := by omega
      subst this
      exact hb (by norm_num at hs ⊢; exact hs)
    subst hd3'
    have hj : j = 1 := by
      by_contra h
      have : j = 2 := by omega
      subst this; exact hb (by norm_num at hs ⊢; exact hs)
    subst hj
    refine ⟨layerState (ofTorus H K D 3) (fun s => decide (s = 1 ∨ s = -3)), bits_lt _ _, ?_,
      allHeads (ofTorus H K D 3), ?_⟩
    · intro i hi hbit
      rw [layerState_testBit _ _ hi] at hbit
      simp only [decide_eq_true_eq] at hbit
      rcases hbit with e | e
      · rw [e]; exact hS1
      · rw [e]; norm_num at hb; exact hb
    · obtain ⟨i, hi, hdot, hn⟩ := ofTorus_next_layer (K := K) (d := 3) hH hD (by norm_num)
        (fun s => decide (s = 1 ∨ s = -3)) (j := 1) (by norm_num)
      intro hdead
      apply hdead i hi _ (by rw [hdot]; exact hs)
      rw [hn]
      decide

/-- The levels of the band: the three real layers d − 3, d − 2, d − 1 just above the coins. -/
def bandLevels (top : ℤ) (d : ℕ) : ℤ → Prop := fun s => ∃ j : ℕ, d - 3 ≤ j ∧ j < d ∧ s = top - 2 * (j : ℤ)

/-- **A closed nonempty set of real layers strictly below a wrapped face exists iff d ≥ 4** (every H, D ≥ 1). -/
theorem ofTorus_firewall_iff (hH : 0 < H) (hD : 0 < D) (hd : 1 ≤ d) :
    (∃ S : ℤ → Prop, (∃ s, S s) ∧ (∀ s, S s → ∃ j : ℕ, 1 ≤ j ∧ j < d ∧ s = 1 - 2 * (j : ℤ)) ∧
      (ofTorus H K D d).LayersClosed S) ↔ 4 ≤ d := by
  constructor
  · rintro ⟨S, hne, hS, hcl⟩
    by_contra h4
    by_cases hd1 : d = 1
    · subst hd1
      obtain ⟨s, hs⟩ := hne
      obtain ⟨j, h1, h2, -⟩ := hS s hs
      omega
    · obtain ⟨x, hx, hdead, ω, hω⟩ := ofTorus_no_firewall (K := K) hH hD (by omega) (by omega) S hS hne
      exact hω (hcl x hx hdead ω)
  · intro hd4
    refine ⟨bandLevels 1 d, ⟨1 - 2 * ((d - 1 : ℕ) : ℤ), d - 1, by omega, by omega, rfl⟩,
      fun s ⟨j, h1, h2, e⟩ => ⟨j, by omega, h2, e⟩, ?_⟩
    have key : ∀ x, (ofTorus H K D d).LayersDead (bandLevels 1 d) x ↔
        (ofTorus H K D d).bandDead d111 (1 - 2 * d) x = true := by
      intro x
      rw [bandDead_iff]
      constructor
      · intro h i hi hb
        have hm := (ofTorus H K D d).cell_mem hi
        obtain ⟨j, hj, e⟩ := ofTorus_real_dot hd hm
        by_contra hle
        exact h i hi hb ⟨j, by omega, hj, e⟩
      · intro h i hi hb ⟨j, h1, h2, e⟩
        have := h i hi hb
        rw [e] at this
        push_cast at this
        omega
    intro x _ hx ω
    rw [key] at hx ⊢
    exact (ofTorus_firewall (K := K) hd4).2 x hx ω |>.1

end Torus

/-! ### The skin under a hull face -/

section Hull
variable {R d : ℕ}

theorem hLayer_mem_real {j : ℕ} (hj : j < d) {p : Pt} (hp : p ∈ hLayer R j) : p ∈ (ofHull R d).real := by
  simp only [ofHull, List.mem_append, List.mem_flatMap, List.mem_range]
  rcases j with _ | j
  · exact Or.inl hp
  · exact Or.inr ⟨j, by omega, hp⟩

theorem ofHull_real_dot (hd : 1 ≤ d) {p : Pt} (hp : p ∈ (ofHull R d).real) :
    ∃ j : ℕ, j < d ∧ d111.dot p = (R : ℤ) - 2 * (j : ℤ) := by
  simp only [ofHull, List.mem_append, List.mem_flatMap, List.mem_range] at hp
  rcases hp with hp | ⟨j, hj, hp⟩
  · exact ⟨0, by omega, by rw [hLayer_dot hp]⟩
  · exact ⟨j + 1, by omega, by rw [hLayer_dot hp]⟩

theorem ofHull_coin_dot {p : Pt} (hp : p ∈ (ofHull R d).coin) :
    d111.dot p = (R : ℤ) - 2 * (d : ℤ) ∨ d111.dot p = (R : ℤ) - 2 * (d : ℤ) - 2 := by
  simp only [ofHull, List.mem_append] at hp
  rcases hp with hp | hp
  · left; rw [hLayer_dot hp]
  · right; rw [hLayer_dot hp]; push_cast; ring

/-- A cell with non-negative coordinates at level R − 2j, j ≥ 0, is a cell of the hull's layer j. -/
theorem mem_hLayer_of_nonneg {q : Pt} (hq : q.isCell = true) (hx : 0 ≤ q.x) (hy : 0 ≤ q.y) (hz : 0 ≤ q.z)
    {j : ℕ} (hj : d111.dot q = (R : ℤ) - 2 * (j : ℤ)) : q ∈ hLayer R j := by
  rw [mem_hLayer]
  rw [d111_dot] at hj
  refine ⟨⟨hq, ?_⟩, hj⟩
  omega

/-- The configuration of a layer state under all coins heads near a hull face, as a function of the level
k = s − R relative to the face (0 the face, −2j layer j). -/
def hullG (d : ℕ) (t : ℤ → Bool) (k : ℤ) : Bool :=
  (decide (-2 * ((d : ℤ) - 1) ≤ k ∧ k ≤ 0) && t k) || decide (k = -2 * (d : ℤ) ∨ k = -2 * (d : ℤ) - 2)

/-- On a hull face, a state that depends only on the layer, with every coin heads, at a cell with non-negative
coordinates: alive iff its level is a real level passing t, or a coin level (levels relative to the face). -/
theorem ofHull_cfg_layer (hR : R % 2 = 1) (hd : 1 ≤ d) (t : ℤ → Bool) {q : Pt} (hq : q.isCell = true)
    (hx : 0 ≤ q.x) (hy : 0 ≤ q.y) (hz : 0 ≤ q.z) :
    (ofHull R d).cfg (layerState (ofHull R d) (fun s => t (s - R))) (allHeads (ofHull R d)) q =
      hullG d t (d111.dot q - R) := by
  rw [cfg_layer, show (ofHull R d).red q = q from rfl, hullG]
  have hodd := cell_dot_odd hq
  have hsum : d111.dot q = q.x + q.y + q.z := d111_dot q
  have hreal : q ∈ (ofHull R d).real ↔ ((R : ℤ) - 2 * ((d : ℤ) - 1) ≤ d111.dot q ∧ d111.dot q ≤ R) := by
    constructor
    · intro hm
      obtain ⟨j, hj, e⟩ := ofHull_real_dot hd hm
      omega
    · rintro ⟨h1, h2⟩
      obtain ⟨j, hj⟩ : ∃ j : ℕ, d111.dot q = (R : ℤ) - 2 * (j : ℤ) := ⟨(((R : ℤ) - d111.dot q) / 2).toNat, by omega⟩
      exact hLayer_mem_real (by omega) (mem_hLayer_of_nonneg hq hx hy hz hj)
  have hcoin : q ∈ (ofHull R d).coin ↔
      (d111.dot q = (R : ℤ) - 2 * (d : ℤ) ∨ d111.dot q = (R : ℤ) - 2 * (d : ℤ) - 2) := by
    constructor
    · exact ofHull_coin_dot
    · rintro (h | h)
      · simp only [ofHull, List.mem_append]; exact Or.inl (mem_hLayer_of_nonneg hq hx hy hz h)
      · simp only [ofHull, List.mem_append]
        exact Or.inr (mem_hLayer_of_nonneg hq hx hy hz (j := d + 1) (by push_cast; linarith))
  have e1 : ((R : ℤ) - 2 * ((d : ℤ) - 1) ≤ d111.dot q ∧ d111.dot q ≤ R) ↔
      (-2 * ((d : ℤ) - 1) ≤ d111.dot q - R ∧ d111.dot q - R ≤ 0) := by omega
  have e2 : (d111.dot q = (R : ℤ) - 2 * (d : ℤ) ∨ d111.dot q = (R : ℤ) - 2 * (d : ℤ) - 2) ↔
      (d111.dot q - R = -2 * (d : ℤ) ∨ d111.dot q - R = -2 * (d : ℤ) - 2) := by omega
  rw [Bool.eq_iff_iff]
  simp only [Bool.or_eq_true, Bool.and_eq_true, decide_eq_true_eq, hreal, hcoin, e1, e2]

/-- The witness cell of layer j under the hull face: (R − 4 − 2j, 2, 2); its twelve neighbours have
non-negative coordinates when R ≥ 2j + 5. -/
def hullCell (R j : ℕ) : Pt := ⟨(R : ℤ) - 4 - 2 * (j : ℤ), 2, 2⟩

theorem hullCell_nbrs (hR : R % 2 = 1) {j : ℕ} (hj : 2 * j + 5 ≤ R) :
    (hullCell R j).isCell = true ∧ ∀ q ∈ nbrs (hullCell R j), 0 ≤ q.x ∧ 0 ≤ q.y ∧ 0 ≤ q.z := by
  have hax : (hullCell R j).axis = .X := by
    rw [Pt.axis, if_pos]
    simp only [hullCell, bne_iff_ne, ne_eq]
    omega
  refine ⟨?_, ?_⟩
  · rw [isCell_iff_sum]; simp only [hullCell]; omega
  · intro q hq
    simp only [nbrs, hax, offsets, List.map_cons, List.map_nil, List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
      simp only [hullCell, Pt.add_x, Pt.add_y, Pt.add_z] <;> omega

theorem hullCell_mem (hR : R % 2 = 1) {j : ℕ} (hj : 2 * j + 5 ≤ R) (hjd : j < d) :
    ∃ i < (ofHull R d).A, (ofHull R d).cell i = hullCell R j := by
  have hc := (hullCell_nbrs hR hj).1
  have hm : hullCell R j ∈ (ofHull R d).real :=
    hLayer_mem_real hjd (mem_hLayer_of_nonneg hc (by simp [hullCell]; omega) (by simp [hullCell])
      (by simp [hullCell]) (by rw [d111_dot]; simp only [hullCell]; ring))
  obtain ⟨i, hi, e⟩ := List.mem_iff_getElem.mp hm
  exact ⟨i, hi, by rw [cell, getD_eq_get hi, e]⟩

/-- The next state, at the witness cell of layer j, of a layer state with every coin heads, by T1's count. -/
theorem ofHull_next_layer (hR : R % 2 = 1) (hd : 1 ≤ d) (t : ℤ → Bool) {j : ℕ} (hj : 2 * j + 5 ≤ R)
    (hjd : j < d) :
    ∃ i < (ofHull R d).A, d111.dot ((ofHull R d).cell i) = (R : ℤ) - 2 * (j : ℤ) ∧
      ((ofHull R d).next (layerState (ofHull R d) (fun s => t (s - R))) (allHeads (ofHull R d))).testBit i =
        rule (t (-2 * (j : ℤ)))
          (bv (hullG d t (-2 * (j : ℤ) - 4)) + 2 * bv (hullG d t (-2 * (j : ℤ) - 2)) +
            6 * bv (hullG d t (-2 * (j : ℤ))) + 2 * bv (hullG d t (-2 * (j : ℤ) + 2)) +
            bv (hullG d t (-2 * (j : ℤ) + 4))) := by
  obtain ⟨i, hi, hc⟩ := hullCell_mem (d := d) hR hj hjd
  obtain ⟨hcell, hnb⟩ := hullCell_nbrs hR hj
  have hp : d111.dot ((ofHull R d).cell i) = (R : ℤ) - 2 * (j : ℤ) := by
    rw [hc, d111_dot]; simp only [hullCell]; ring
  refine ⟨i, hi, hp, ?_⟩
  rw [next_testBit _ _ _ hi, hc]
  simp only [step, hcell, Bool.true_and]
  have hself := ofHull_cfg_layer hR hd t hcell (by simp [hullCell]; omega) (by simp [hullCell]) (by simp [hullCell])
  have hcnt := count_layers ((ofHull R d).cfg (layerState (ofHull R d) (fun s => t (s - R)))
    (allHeads (ofHull R d))) (hullCell R j) (fun s => hullG d t (s - R))
    (fun q hq => ofHull_cfg_layer hR hd t (nbrs_isCell _ hcell q hq) (hnb q hq).1 (hnb q hq).2.1 (hnb q hq).2.2)
  have hp' : d111.dot (hullCell R j) = (R : ℤ) - 2 * (j : ℤ) := by rw [← hc]; exact hp
  have h1 : -2 * ((d : ℤ) - 1) ≤ -2 * (j : ℤ) ∧ -2 * (j : ℤ) ≤ 0 := by omega
  have h2 : ¬ (-2 * (j : ℤ) = -2 * (d : ℤ) ∨ -2 * (j : ℤ) = -2 * (d : ℤ) - 2) := by omega
  have e1 : hullG d t (-2 * (j : ℤ)) = t (-2 * (j : ℤ)) := by
    unfold hullG
    rw [decide_eq_true h1, decide_eq_false h2, Bool.true_and, Bool.or_false]
  have k1 : (R : ℤ) - 2 * (j : ℤ) + -4 - R = -2 * (j : ℤ) - 4 := by ring
  have k2 : (R : ℤ) - 2 * (j : ℤ) + -2 - R = -2 * (j : ℤ) - 2 := by ring
  have k3 : (R : ℤ) - 2 * (j : ℤ) + 0 - R = -2 * (j : ℤ) := by ring
  have k4 : (R : ℤ) - 2 * (j : ℤ) + 2 - R = -2 * (j : ℤ) + 2 := by ring
  have k5 : (R : ℤ) - 2 * (j : ℤ) + 4 - R = -2 * (j : ℤ) + 4 := by ring
  have k6 : (R : ℤ) - 2 * (j : ℤ) - R = -2 * (j : ℤ) := by ring
  rw [hcnt, hself, hp', k1, k2, k3, k4, k5, k6, e1]

/-- **d ≥ 4 on every hull face: the firewall.** The three real layers just above the coins lie strictly below the
face; once they are dead they stay dead whatever the coins show and whatever the face does, and every coin pattern
then gives the same next state. -/
theorem ofHull_firewall (hd : 4 ≤ d) :
    (∀ i < hFace R, (R : ℤ) - 2 * (d : ℤ) + 6 < d111.dot ((ofHull R d).cell i)) ∧
    ∀ x, (ofHull R d).bandDead d111 ((R : ℤ) - 2 * d) x = true → ∀ ω,
      (ofHull R d).bandDead d111 ((R : ℤ) - 2 * d) ((ofHull R d).next x ω) = true ∧
      (ofHull R d).next x ω = (ofHull R d).next x 0 := by
  refine ⟨fun i hi => by rw [ofHull_face hi]; omega, fun x hx ω => ⟨?_, ?_⟩⟩
  · exact (ofHull_layered R d).band_closed (fun _ hi => ofHull_real (by omega) hi) hx ω
  · exact (ofHull_layered R d).deaf (fun _ hi => ofHull_real (by omega) hi) hx ω

/-- **The firewall chain's killing set is closed** on every hull face, every d ≥ 1. -/
theorem ofHull_fw_closed (hd : 1 ≤ d) :
    (ofHull R d).ClosedBy ((ofHull R d).fwKill (hFace R) d111 ((R : ℤ) - 2 * d)) :=
  (ofHull_layered R d).fw_closed (fun _ hi => ofHull_real hd hi) (C := (R : ℤ) - 2) (by omega)
    (fun _ hi hF => (ofHull_deep hi hF).1) (fun _ _ hF => by rw [ofHull_face hF]; omega)

/-- **d = 2, 3 on every hull face of odd radius R ≥ 9: no firewall.** For every nonempty set S of real layers
strictly below the face (levels R − 2j, 1 ≤ j ≤ d − 1), some state with every layer of S dead is taken by some
coin pattern to a state with a live cell in S. -/
theorem ofHull_no_firewall (hR : R % 2 = 1) (h9 : 9 ≤ R) (hd2 : 2 ≤ d) (hd3 : d ≤ 3) (S : ℤ → Prop)
    (hS : ∀ s, S s → ∃ j : ℕ, 1 ≤ j ∧ j < d ∧ s = (R : ℤ) - 2 * (j : ℤ)) (hne : ∃ s, S s) :
    ∃ x < 2 ^ (ofHull R d).A, (ofHull R d).LayersDead S x ∧ ∃ ω,
      ¬ (ofHull R d).LayersDead S ((ofHull R d).next x ω) := by
  have hS1 : ¬ S R := fun h => by obtain ⟨j, hj, -, e⟩ := hS R h; omega
  by_cases hb : S ((R : ℤ) - 2 * ((d - 1 : ℕ) : ℤ))
  · refine ⟨layerState (ofHull R d) (fun s => (fun k => decide (k = 0)) (s - R)), bits_lt _ _, ?_,
      allHeads (ofHull R d), ?_⟩
    · intro i hi hbit
      rw [layerState_testBit _ _ hi] at hbit
      simp only [decide_eq_true_eq] at hbit
      rw [show d111.dot ((ofHull R d).cell i) = R by omega]; exact hS1
    · obtain ⟨i, hi, hdot, hn⟩ := ofHull_next_layer (d := d) hR (by omega) (fun k => decide (k = 0))
        (j := d - 1) (by omega) (by omega)
      intro hdead
      apply hdead i hi _ (by rw [hdot]; exact hb)
      rw [hn]
      interval_cases d <;> decide
  · obtain ⟨s, hs⟩ := hne
    obtain ⟨j, hj1, hjd, rfl⟩ := hS s hs
    have hd3' : d = 3 := by
      by_contra h
      have : d = 2 := by omega
      subst this
      have : j = 1 := by omega
      subst this
      exact hb (by norm_num at hs ⊢; exact hs)
    subst hd3'
    have hj : j = 1 := by
      by_contra h
      have : j = 2 := by omega
      subst this; exact hb (by norm_num at hs ⊢; exact hs)
    subst hj
    refine ⟨layerState (ofHull R 3) (fun s => (fun k => decide (k = 0 ∨ k = -4)) (s - R)), bits_lt _ _, ?_,
      allHeads (ofHull R 3), ?_⟩
    · intro i hi hbit
      rw [layerState_testBit _ _ hi] at hbit
      simp only [decide_eq_true_eq] at hbit
      rcases hbit with e | e
      · rw [show d111.dot ((ofHull R 3).cell i) = R by omega]; exact hS1
      · rw [show d111.dot ((ofHull R 3).cell i) = (R : ℤ) - 2 * ((3 - 1 : ℕ) : ℤ) by push_cast; omega]; exact hb
    · obtain ⟨i, hi, hdot, hn⟩ := ofHull_next_layer (d := 3) hR (by norm_num)
        (fun k => decide (k = 0 ∨ k = -4)) (j := 1) (by omega) (by norm_num)
      intro hdead
      apply hdead i hi _ (by rw [hdot]; exact hs)
      rw [hn]
      decide

/-- **A closed nonempty set of real layers strictly below a hull face exists iff d ≥ 4** (every odd R ≥ 9). -/
theorem ofHull_firewall_iff (hR : R % 2 = 1) (h9 : 9 ≤ R) (hd : 1 ≤ d) :
    (∃ S : ℤ → Prop, (∃ s, S s) ∧ (∀ s, S s → ∃ j : ℕ, 1 ≤ j ∧ j < d ∧ s = (R : ℤ) - 2 * (j : ℤ)) ∧
      (ofHull R d).LayersClosed S) ↔ 4 ≤ d := by
  constructor
  · rintro ⟨S, hne, hS, hcl⟩
    by_contra h4
    by_cases hd1 : d = 1
    · subst hd1
      obtain ⟨s, hs⟩ := hne
      obtain ⟨j, h1, h2, -⟩ := hS s hs
      omega
    · obtain ⟨x, hx, hdead, ω, hω⟩ := ofHull_no_firewall hR h9 (by omega) (by omega) S hS hne
      exact hω (hcl x hx hdead ω)
  · intro hd4
    refine ⟨bandLevels R d, ⟨(R : ℤ) - 2 * ((d - 1 : ℕ) : ℤ), d - 1, by omega, by omega, rfl⟩,
      fun s ⟨j, h1, h2, e⟩ => ⟨j, by omega, h2, e⟩, ?_⟩
    have key : ∀ x, (ofHull R d).LayersDead (bandLevels R d) x ↔
        (ofHull R d).bandDead d111 ((R : ℤ) - 2 * d) x = true := by
      intro x
      rw [bandDead_iff]
      constructor
      · intro h i hi hb
        have hm := (ofHull R d).cell_mem hi
        obtain ⟨j, hj, e⟩ := ofHull_real_dot hd hm
        by_contra hle
        exact h i hi hb ⟨j, by omega, by omega, e⟩
      · intro h i hi hb ⟨j, h1, h2, e⟩
        have := h i hi hb
        rw [e] at this
        push_cast at this
        omega
    intro x _ hx ω
    rw [key] at hx ⊢
    exact (ofHull_firewall (R := R) hd4).2 x hx ω |>.1

end Hull

end Skin
end Gump
