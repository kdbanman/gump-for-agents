/-
The geometry of the skins under a wrapped face and under a hull face (`GumpMath/SkinFaces.lean`), for every
size and every depth d ≥ 1, and what follows from it by T2's and T3's counts.

  `ofTorus_layered`, `ofHull_layered`   the coins lie in the two layers under the real ones;
  `coin_nbrs_le_three`                  hence every real cell has at most three neighbours that are coin cells
                                        (the layer histogram, `Gump.below_le_three`);
  `ofTorus_empty`, `ofHull_empty`       the empty state is absorbing: P(∅, ∅) = 1;
  `ofTorus_face_closed`, `ofHull_face_closed`   a face that is empty stays empty, whatever the coins show;
  `mem_octCells`                        the hull's cell list is exactly the cells with |x| + |y| + |z| ≤ R.

**Death is not certain from depth four on** (`ofHull_ring_fixed`, `ofHull_ring_forever`, `ofHull_lambda_one`).
The six cells (R-5,1,4), (R-5,2,3), (R-4,0,4), (R-4,2,2), (R-3,0,3), (R-3,1,2) of the face x + y + z = R are a
hexagon ring, a still life of gump in the whole lattice (`ring_still`, by the kernel at R = 5 and translation).
In the skin of d ≥ 4 real layers under the hull face of any odd radius R ≥ 5, the state "the ring, everything
else dead" has three dead real layers between it and the coins: a firewall. So P(ring, ring) = 1 for every
bias of the coins: the face never dies from it, the chain killed at the face's death has survival 1 from that
state at every time, and its dominant quasi-stationary law has λ = 1 exactly.
-/
import GumpMath.SkinFaces
import GumpMath.SkinRate
import Gump.Certify
import Gump.Equivariance

namespace Gump
namespace Skin
open Gump.Dice Gump.Chain

/-! ### The general facts of `SkinDef.lean` and `SkinChain.lean` under names of their own -/

/-- **The rows of the skin's transition matrix sum to 1**, for every skin and all biases. -/
theorem skin_rows_sum_one (K : Skin) (ρ : ℕ → ℚ) (x : Fin (2 ^ K.A)) : ∑ y, K.P ρ x y = 1 :=
  K.P_row_sum ρ x

/-- The entries of the skin's transition matrix are non-negative when every bias is in [0, 1]. -/
theorem skin_kernel_nonneg (K : Skin) {ρ : ℕ → ℚ} (h0 : ∀ j, 0 ≤ ρ j) (h1 : ∀ j, ρ j ≤ 1) (x y : Fin (2 ^ K.A)) :
    0 ≤ K.P ρ x y :=
  K.P_nonneg h0 h1 x y

/-- **The killed chain dies exactly when the face does**: its death probability from x is the probability
that the first F real cells are all dead one generation later. -/
theorem skin_face_death (K : Skin) (ρ : ℕ → ℚ) (F : ℕ) (h0 : ∀ j, 0 ≤ ρ j) (h1 : ∀ j, ρ j ≤ 1) (x : K.Living F) :
    (K.killed ρ F h0 h1).death x =
      ∑ y ∈ Finset.univ.filter (fun y : Fin (2 ^ K.A) => (y : ℕ) % 2 ^ F = 0), ((K.P ρ x.1 y : ℚ) : ℝ) :=
  K.killed_death ρ F h0 h1 x

/-! ### Lists -/

theorem cell_mem (K : Skin) {i : ℕ} (hi : i < K.A) : K.cell i ∈ K.real := by
  unfold cell
  rw [List.getD_eq_getElem?_getD, List.getElem?_eq_getElem hi]
  exact List.getElem_mem hi

theorem coinCell_mem (K : Skin) {j : ℕ} (hj : j < K.M) : K.coinCell j ∈ K.coin := by
  unfold coinCell
  rw [List.getD_eq_getElem?_getD, List.getElem?_eq_getElem hj]
  exact List.getElem_mem hj

theorem getD_mem_left {l l' : List Pt} {i : ℕ} (h : i < l.length) : (l ++ l').getD i ⟨0, 0, 0⟩ ∈ l := by
  rw [List.getD_eq_getElem?_getD, List.getElem?_append_left h, List.getElem?_eq_getElem h]
  exact List.getElem_mem h

theorem getD_mem_right {l l' : List Pt} {i : ℕ} (h1 : l.length ≤ i) (h2 : i < (l ++ l').length) :
    (l ++ l').getD i ⟨0, 0, 0⟩ ∈ l' := by
  have h3 : i - l.length < l'.length := by rw [List.length_append] at h2; omega
  rw [List.getD_eq_getElem?_getD, List.getElem?_append_right h1, List.getElem?_eq_getElem h3]
  exact List.getElem_mem h3

/-- A point of the first block of the real cells is real cell i for some i below the block's length. -/
theorem exists_index_left {l l' : List Pt} {p : Pt} (h : p ∈ l) :
    ∃ i < l.length, (l ++ l').getD i ⟨0, 0, 0⟩ = p := by
  obtain ⟨i, hi, rfl⟩ := List.mem_iff_getElem.mp h
  refine ⟨i, hi, ?_⟩
  rw [List.getD_eq_getElem?_getD, List.getElem?_append_left hi, List.getElem?_eq_getElem hi]
  rfl

theorem layered_of_mem {K : Skin} {δ : Diag} {L : ℤ} (hred : ∀ p, δ.dot (K.red p) = δ.dot p)
    (hcoin : ∀ c ∈ K.coin, δ.dot c ≤ L) : K.Layered δ L :=
  ⟨hred, fun _ hj => hcoin _ (K.coinCell_mem hj)⟩

/-- **Every real cell above the coins has at most three neighbours that are coin cells** (T1: two neighbours
one layer down, one two layers down). -/
theorem Layered.coin_nbrs_le_three {K : Skin} {δ : Diag} {L : ℤ} (h : K.Layered δ L) {p : Pt}
    (hp : L < δ.dot p) : (nbrs p).countP (fun q => K.isCoin (K.red q)) ≤ 3 := by
  unfold nbrs
  rw [List.countP_map]
  refine le_trans ?_ (below_le_three p.axis δ)
  apply List.countP_mono_left
  intro o _ ho
  simp only [Function.comp, isCoin, List.any_eq_true, List.mem_range, beq_iff_eq] at ho
  obtain ⟨j, hj, hc⟩ := ho
  have := h.coin_le j hj
  rw [hc, h.red_dot, Diag.dot_add] at this
  simp only [decide_eq_true_eq]
  omega

/-! ### Layers along (1,1,1) -/

theorem d111_dot (p : Pt) : d111.dot p = p.x + p.y + p.z := by simp [Diag.dot, sg, d111]

theorem down_dot (j : ℤ) (p : Pt) : d111.dot (down j p) = d111.dot p - 2 * j := by
  simp only [d111_dot, down]; ring

theorem abCell_dot (o : ℕ) (a b : ℤ) : d111.dot (abCell o a b) = 1 := by
  rw [d111_dot]
  unfold abCell
  split <;> simp <;> ring

theorem gridCells_dot {H D : ℕ} {p : Pt} (h : p ∈ gridCells H D) : d111.dot p = 1 := by
  simp only [gridCells, List.mem_flatMap, List.mem_map, List.mem_range] at h
  obtain ⟨a, -, b, -, o, -, rfl⟩ := h
  exact abCell_dot _ _ _

theorem wLayer_dot {H D j : ℕ} {p : Pt} (h : p ∈ wLayer H D j) : d111.dot p = 1 - 2 * (j : ℤ) := by
  simp only [wLayer, List.mem_map] at h
  obtain ⟨q, hq, rfl⟩ := h
  rw [down_dot, gridCells_dot hq]

theorem hLayer_dot {R j : ℕ} {p : Pt} (h : p ∈ hLayer R j) : d111.dot p = (R : ℤ) - 2 * (j : ℤ) := by
  simp only [hLayer, List.mem_filter, decide_eq_true_eq] at h
  rw [d111_dot]; exact h.2

theorem deeper_dot {f : ℕ → List Pt} {s : ℤ} (hf : ∀ j p, p ∈ f j → d111.dot p = s - 2 * (j : ℤ)) {d : ℕ}
    {p : Pt} (h : p ∈ (List.range (d - 1)).flatMap fun j => f (j + 1)) :
    d111.dot p ≤ s - 2 ∧ s - 2 * ((d : ℤ) - 1) ≤ d111.dot p := by
  simp only [List.mem_flatMap, List.mem_range] at h
  obtain ⟨j, hj, hp⟩ := h
  have := hf (j + 1) p hp
  push_cast at this
  omega

/-! ### The skin under a wrapped face -/

theorem ofTorus_red_dot (H K D d : ℕ) (p : Pt) : d111.dot ((ofTorus H K D d).red p) = d111.dot p := by
  simp only [ofTorus]
  split
  · rename_i hc
    have hs := (isCell_iff_sum p).mp hc
    have h1 : d111.dot ((torus H K D).red (down (-(depth p)) p)) = 1 := abCell_dot _ _ _
    rw [down_dot, h1, d111_dot]
    simp only [depth]
    omega
  · rfl

/-- The skin under a wrapped face is layered at the level of its upper coin layer. -/
theorem ofTorus_layered (H K D d : ℕ) : (ofTorus H K D d).Layered d111 (1 - 2 * (d : ℤ)) := by
  refine layered_of_mem (ofTorus_red_dot H K D d) fun c hc => ?_
  simp only [ofTorus, List.mem_append] at hc
  rcases hc with hc | hc
  · rw [wLayer_dot hc]
  · rw [wLayer_dot hc]; push_cast; omega

theorem ofTorus_face {H K D d i : ℕ} (hi : i < wFace H D) : d111.dot ((ofTorus H K D d).cell i) = 1 := by
  have := wLayer_dot (getD_mem_left (l' := (List.range (d - 1)).flatMap fun j => wLayer H D (j + 1)) hi)
  simpa [cell, ofTorus] using this

theorem ofTorus_deep {H K D d i : ℕ} (hi : i < (ofTorus H K D d).A) (hF : wFace H D ≤ i) :
    d111.dot ((ofTorus H K D d).cell i) ≤ -1 ∧ 3 - 2 * (d : ℤ) ≤ d111.dot ((ofTorus H K D d).cell i) := by
  have h := deeper_dot (f := wLayer H D) (s := 1) (fun j p hp => wLayer_dot hp) (getD_mem_right hF hi)
  change d111.dot ((ofTorus H K D d).cell i) ≤ 1 - 2 ∧
    1 - 2 * ((d : ℤ) - 1) ≤ d111.dot ((ofTorus H K D d).cell i) at h
  constructor <;> omega

theorem ofTorus_real {H K D d i : ℕ} (hd : 1 ≤ d) (hi : i < (ofTorus H K D d).A) :
    1 - 2 * (d : ℤ) < d111.dot ((ofTorus H K D d).cell i) := by
  by_cases hF : i < wFace H D
  · rw [ofTorus_face hF]; omega
  · have := (ofTorus_deep hi (by omega)).2; omega

/-- **The empty state is absorbing** in the skin of d ≥ 1 layers under every wrapped face. -/
theorem ofTorus_empty (H K D d : ℕ) (hd : 1 ≤ d) (ρ : ℕ → ℚ) :
    (∀ ω, (ofTorus H K D d).next 0 ω = 0) ∧
    (ofTorus H K D d).P ρ ⟨0, Nat.pos_of_ne_zero (by positivity)⟩ ⟨0, Nat.pos_of_ne_zero (by positivity)⟩ = 1 :=
  ⟨(ofTorus_layered H K D d).next_empty fun _ hi => ofTorus_real hd hi,
   (ofTorus_layered H K D d).empty_absorbing (fun _ hi => ofTorus_real hd hi) ρ⟩

/-- **A dead wrapped face stays dead**, for every size and depth d ≥ 1, whatever the coins show. -/
theorem ofTorus_face_closed (H K D d : ℕ) (hd : 1 ≤ d) {x : ℕ} (hx : x % 2 ^ wFace H D = 0) (ω : ℕ) :
    (ofTorus H K D d).next x ω % 2 ^ wFace H D = 0 :=
  (ofTorus_layered H K D d).face_closed (C := -1) (by omega)
    (fun _ hi hF => (ofTorus_deep hi hF).1) (fun _ _ hF => by rw [ofTorus_face hF]; norm_num) hx ω

/-- Every real cell of the skin under a wrapped face has at most three coin neighbours, and is not a coin. -/
theorem ofTorus_three (H K D d : ℕ) (hd : 1 ≤ d) {i : ℕ} (hi : i < (ofTorus H K D d).A) :
    (nbrs ((ofTorus H K D d).cell i)).countP
      (fun q => (ofTorus H K D d).isCoin ((ofTorus H K D d).red q)) ≤ 3 :=
  (ofTorus_layered H K D d).coin_nbrs_le_three (ofTorus_real hd hi)

/-! ### The skin under a hull face -/

/-- The hull's list is exactly the cells with |x| + |y| + |z| ≤ R. -/
theorem mem_octCells (R : ℕ) (p : Pt) :
    p ∈ octCells R ↔ p.isCell = true ∧ p.x.natAbs + p.y.natAbs + p.z.natAbs ≤ R := by
  obtain ⟨x, y, z⟩ := p
  simp only [octCells, List.mem_filter, List.mem_flatMap, List.mem_map, List.mem_range, Bool.and_eq_true,
    decide_eq_true_eq]
  constructor
  · rintro ⟨-, h⟩; exact h
  · intro h
    have hb := h.2
    refine ⟨⟨(x + R).toNat, by omega, (y + R).toNat, by omega, (z + R).toNat, by omega, ?_⟩, h⟩
    simp only [Pt.mk.injEq]
    refine ⟨by omega, by omega, by omega⟩

theorem mem_hLayer (R j : ℕ) (p : Pt) :
    p ∈ hLayer R j ↔ (p.isCell = true ∧ p.x.natAbs + p.y.natAbs + p.z.natAbs ≤ R) ∧
      p.x + p.y + p.z = (R : ℤ) - 2 * (j : ℤ) := by
  simp only [hLayer, List.mem_filter, mem_octCells, decide_eq_true_eq]

/-- The skin under a hull face is layered at the level of its upper coin layer. -/
theorem ofHull_layered (R d : ℕ) : (ofHull R d).Layered d111 ((R : ℤ) - 2 * (d : ℤ)) := by
  refine layered_of_mem (fun p => rfl) fun c hc => ?_
  simp only [ofHull, List.mem_append] at hc
  rcases hc with hc | hc
  · rw [hLayer_dot hc]
  · rw [hLayer_dot hc]; push_cast; omega

theorem ofHull_face {R d i : ℕ} (hi : i < hFace R) : d111.dot ((ofHull R d).cell i) = R := by
  have := hLayer_dot (getD_mem_left (l' := (List.range (d - 1)).flatMap fun j => hLayer R (j + 1)) hi)
  simpa [cell, ofHull] using this

theorem ofHull_deep {R d i : ℕ} (hi : i < (ofHull R d).A) (hF : hFace R ≤ i) :
    d111.dot ((ofHull R d).cell i) ≤ (R : ℤ) - 2 ∧
      (R : ℤ) - 2 * ((d : ℤ) - 1) ≤ d111.dot ((ofHull R d).cell i) :=
  deeper_dot (f := hLayer R) (s := R) (fun _ _ hp => hLayer_dot hp) (getD_mem_right hF hi)

theorem ofHull_real {R d i : ℕ} (hd : 1 ≤ d) (hi : i < (ofHull R d).A) :
    (R : ℤ) - 2 * (d : ℤ) < d111.dot ((ofHull R d).cell i) := by
  by_cases hF : i < hFace R
  · rw [ofHull_face hF]; omega
  · have := (ofHull_deep hi (by omega)).2; omega

/-- **The empty state is absorbing** in the skin of d ≥ 1 layers under every hull face. -/
theorem ofHull_empty (R d : ℕ) (hd : 1 ≤ d) (ρ : ℕ → ℚ) :
    (∀ ω, (ofHull R d).next 0 ω = 0) ∧
    (ofHull R d).P ρ ⟨0, Nat.pos_of_ne_zero (by positivity)⟩ ⟨0, Nat.pos_of_ne_zero (by positivity)⟩ = 1 :=
  ⟨(ofHull_layered R d).next_empty fun _ hi => ofHull_real hd hi,
   (ofHull_layered R d).empty_absorbing (fun _ hi => ofHull_real hd hi) ρ⟩

/-- **A dead hull face stays dead**, for every radius and depth d ≥ 1, whatever the coins show. -/
theorem ofHull_face_closed (R d : ℕ) (hd : 1 ≤ d) {x : ℕ} (hx : x % 2 ^ hFace R = 0) (ω : ℕ) :
    (ofHull R d).next x ω % 2 ^ hFace R = 0 :=
  (ofHull_layered R d).face_closed (C := (R : ℤ) - 2) (by omega)
    (fun _ hi hF => (ofHull_deep hi hF).1) (fun _ _ hF => by rw [ofHull_face hF]; omega) hx ω

/-- Every real cell of the skin under a hull face has at most three coin neighbours. -/
theorem ofHull_three (R d : ℕ) (hd : 1 ≤ d) {i : ℕ} (hi : i < (ofHull R d).A) :
    (nbrs ((ofHull R d).cell i)).countP (fun q => (ofHull R d).isCoin ((ofHull R d).red q)) ≤ 3 :=
  (ofHull_layered R d).coin_nbrs_le_three (ofHull_real hd hi)

/-! ### A still life in the face that no coin can reach -/

/-- A hexagon ring in the layer x + y + z = 5. -/
def ring5 : List Pt := [⟨0, 1, 4⟩, ⟨0, 2, 3⟩, ⟨1, 0, 4⟩, ⟨1, 2, 2⟩, ⟨2, 0, 3⟩, ⟨2, 1, 2⟩]

theorem ring5_still : step (lcfg ring5) = lcfg ring5 :=
  (isOsc_spec ring5 1 (by decide +kernel)).2.1

/-- The identity of the lattice's point group. -/
def idSym : Sym := ⟨.id, true, true, true⟩

/-- The ring moved to the face x + y + z = R: the cells (R-5,1,4), (R-5,2,3), (R-4,0,4), (R-4,2,2),
(R-3,0,3), (R-3,1,2), as a configuration of the whole lattice. -/
def ringCfg (R : ℕ) : Config := fun p => lcfg ring5 (idSym.act ⟨5 - (R : ℤ), 0, 0⟩ p)

theorem ringCfg_iff (R : ℕ) (p : Pt) : ringCfg R p = true ↔
    p = ⟨(R : ℤ) - 5, 1, 4⟩ ∨ p = ⟨(R : ℤ) - 5, 2, 3⟩ ∨ p = ⟨(R : ℤ) - 4, 0, 4⟩ ∨
    p = ⟨(R : ℤ) - 4, 2, 2⟩ ∨ p = ⟨(R : ℤ) - 3, 0, 3⟩ ∨ p = ⟨(R : ℤ) - 3, 1, 2⟩ := by
  obtain ⟨x, y, z⟩ := p
  have e : idSym.act ⟨5 - (R : ℤ), 0, 0⟩ ⟨x, y, z⟩ = ⟨x + (5 - (R : ℤ)), y, z⟩ := by
    apply Pt.ext' <;> simp [idSym, Sym.act, Sym.apply, Perm3.apply, sg]
  rw [ringCfg, e, lcfg_iff]
  simp only [ring5, List.mem_cons, List.not_mem_nil, or_false, Pt.mk.injEq]
  constructor
  · rintro (h | h | h | h | h | h) <;> omega
  · rintro (h | h | h | h | h | h) <;> omega

/-- **The hexagon ring is a still life of gump** at every odd R (translation of `ring5_still`). -/
theorem ring_still (R : ℕ) (hR : R % 2 = 1) : step (ringCfg R) = ringCfg R := by
  have hv : (⟨5 - (R : ℤ), 0, 0⟩ : Pt).even := ⟨by show (5 - (R : ℤ)) % 2 = 0; omega, rfl, rfl⟩
  have := step_act idSym hv (lcfg ring5)
  rw [ring5_still] at this
  exact this

/-- The state of the skin in which exactly the ring's cells are alive. -/
def ringMask (R d : ℕ) : ℕ := bits (fun i => ringCfg R ((ofHull R d).cell i)) (ofHull R d).A

/-- **The ring state**: the six cells of the hexagon ring in the face alive, every other real cell dead. -/
def ringState (R d : ℕ) : Fin (2 ^ (ofHull R d).A) := ⟨ringMask R d, bits_lt _ _⟩

theorem ringState_testBit (R d : ℕ) {i : ℕ} (hi : i < (ofHull R d).A) :
    (ringState R d : ℕ).testBit i = ringCfg R ((ofHull R d).cell i) := by
  show (ringMask R d).testBit i = _
  rw [ringMask, testBit_bits]; simp [hi]

theorem ring_in_face (R : ℕ) (hR : R % 2 = 1) (h5 : 5 ≤ R) {p : Pt} (hp : ringCfg R p = true) :
    p ∈ hLayer R 0 := by
  rw [mem_hLayer]
  rcases (ringCfg_iff R p).mp hp with rfl | rfl | rfl | rfl | rfl | rfl <;>
    refine ⟨⟨(isCell_iff_sum _).mpr (by simp only []; omega), by simp only []; omega⟩, by simp only []; omega⟩

/-- With every coin tails, the configuration of the ring state is the ring. -/
theorem ring_cfg (R d : ℕ) (hR : R % 2 = 1) (h5 : 5 ≤ R) :
    (ofHull R d).cfg (ringState R d) 0 = ringCfg R := by
  funext p
  apply Bool.eq_iff_iff.mpr
  simp only [cfg, on_zero, Bool.or_false]
  rw [on_iff]
  constructor
  · rintro ⟨i, hi, hc, hb⟩
    rw [show (ofHull R d).red p = p from rfl] at hc
    rw [ringState_testBit R d hi, show (ofHull R d).cell i = p from hc] at hb
    exact hb
  · intro hp
    obtain ⟨i, hi, hc⟩ := exists_index_left
      (l' := (List.range (d - 1)).flatMap fun j => hLayer R (j + 1)) (ring_in_face R hR h5 hp)
    have hiA : i < (ofHull R d).A := by
      show i < (hLayer R 0 ++ _).length
      rw [List.length_append]; omega
    refine ⟨i, hiA, hc, ?_⟩
    rw [ringState_testBit R d hiA, show (ofHull R d).cell i = p from hc]
    exact hp

/-- **No coin can reach the ring.** In the skin of d ≥ 4 real layers under the hull face of odd radius R ≥ 5,
every coin pattern sends the ring state to itself: P(ring, ring) = 1 for every bias of the coins. -/
theorem ofHull_ring_fixed (R d : ℕ) (hR : R % 2 = 1) (h5 : 5 ≤ R) (h4 : 4 ≤ d) :
    (∀ ω, (ofHull R d).next (ringState R d) ω = ringState R d) ∧
    ∀ ρ : ℕ → ℚ, (ofHull R d).P ρ (ringState R d) (ringState R d) = 1 := by
  have hreal : ∀ i < (ofHull R d).A, (R : ℤ) - 2 * (d : ℤ) < d111.dot ((ofHull R d).cell i) :=
    fun _ hi => ofHull_real (by omega) hi
  have hx : ∀ i < (ofHull R d).A, (ringState R d : ℕ).testBit i = true →
      (R : ℤ) - 2 * (d : ℤ) + 6 < d111.dot ((ofHull R d).cell i) := by
    intro i hi hb
    rw [ringState_testBit R d hi] at hb
    rw [hLayer_dot (ring_in_face R hR h5 hb)]
    push_cast; omega
  have hfix : (ofHull R d).next (ringState R d) 0 = ringState R d := by
    show bits _ _ = ringMask R d
    simp only [ring_cfg R d hR h5, ring_still R hR]
    rfl
  exact ⟨fun ω => by rw [(ofHull_layered R d).next_of_firewall hreal hx ω, hfix],
    fun ρ => (ofHull_layered R d).still_of_firewall hreal _ hx hfix ρ⟩

/-- The ring state has a live face cell: it is a living state of the chain killed at the face's death. -/
theorem ringState_living (R d : ℕ) (hR : R % 2 = 1) (h5 : 5 ≤ R) :
    (ringState R d : ℕ) % 2 ^ hFace R ≠ 0 := by
  intro h0
  rw [mod_two_pow_eq_zero_iff] at h0
  have hp : ringCfg R ⟨(R : ℤ) - 5, 1, 4⟩ = true := (ringCfg_iff R _).mpr (Or.inl rfl)
  obtain ⟨i, hi, hc⟩ := exists_index_left
    (l' := (List.range (d - 1)).flatMap fun j => hLayer R (j + 1)) (ring_in_face R hR h5 hp)
  have hiA : i < (ofHull R d).A := by
    show i < (hLayer R 0 ++ _).length
    rw [List.length_append]; omega
  have := h0 i hi
  rw [ringState_testBit R d hiA, show (ofHull R d).cell i = _ from hc, hp] at this
  contradiction

/-- The ring state as a living state. -/
def ringLiving (R d : ℕ) (hR : R % 2 = 1) (h5 : 5 ≤ R) : (ofHull R d).Living (hFace R) :=
  ⟨ringState R d, ringState_living R d hR h5⟩

/-- **From the ring the face never dies**: in the face chain of the skin of d ≥ 4 layers under the hull face
of odd radius R ≥ 5, P_ring(T > t) = 1 for every t. -/
theorem ofHull_ring_forever (R d : ℕ) (hR : R % 2 = 1) (h5 : 5 ≤ R) (h4 : 4 ≤ d) (t : ℕ) :
    ((ofHull R d).faceChain (hFace R)).survFrom t (ringLiving R d hR h5) = 1 := by
  set C := (ofHull R d).faceChain (hFace R)
  set u := ringLiving R d hR h5
  have huu : C.Q u u = 1 := by
    show (((ofHull R d).P bias (ringState R d) (ringState R d) : ℚ) : ℝ) = 1
    rw [(ofHull_ring_fixed R d hR h5 h4).2 bias]; norm_num
  have hrow : ∀ y, y ≠ u → C.Q u y = 0 := by
    intro y hy
    have hs := C.sub u
    have hsplit := Finset.add_sum_erase Finset.univ (fun y => C.Q u y) (Finset.mem_univ u)
    have hnn : 0 ≤ ∑ y ∈ Finset.univ.erase u, C.Q u y := Finset.sum_nonneg fun y _ => C.nonneg u y
    have hz : ∑ y ∈ Finset.univ.erase u, C.Q u y = 0 := by
      simp only [huu] at hsplit; linarith
    exact (Finset.sum_eq_zero_iff_of_nonneg fun y _ => C.nonneg u y).mp hz y
      (Finset.mem_erase.mpr ⟨hy, Finset.mem_univ y⟩)
  have hQ : ∀ f : (ofHull R d).Living (hFace R) → ℝ, (C.Q.mulVec f) u = f u := by
    intro f
    simp only [Matrix.mulVec, dotProduct]
    rw [Finset.sum_eq_single u (fun y _ hy => by rw [hrow y hy, zero_mul]) (fun h => absurd (Finset.mem_univ u) h),
      huu, one_mul]
  unfold KilledChain.survFrom
  induction t with
  | zero => simp
  | succ t ih => rw [pow_succ', ← Matrix.mulVec_mulVec, hQ]; exact ih

/-- **λ = 1**: every dominant quasi-stationary law of that face chain has eigenvalue exactly 1 (its mean
lifetime is not finite). -/
theorem ofHull_lambda_one (R d : ℕ) (hR : R % 2 = 1) (h5 : 5 ≤ R) (h4 : 4 ≤ d) {μ : (ofHull R d).Living (hFace R) → ℝ}
    {lam : ℝ} (hd : ((ofHull R d).faceChain (hFace R)).IsDominantQSD μ lam) : lam = 1 := by
  have h1 := hd.diag (ringLiving R d hR h5)
  have huu : ((ofHull R d).faceChain (hFace R)).Q (ringLiving R d hR h5) (ringLiving R d hR h5) = 1 := by
    show (((ofHull R d).P bias (ringState R d) (ringState R d) : ℚ) : ℝ) = 1
    rw [(ofHull_ring_fixed R d hR h5 h4).2 bias]; norm_num
  rw [huu] at h1
  have h2 := hd.qsd.lam_eq
  have h3 : 0 ≤ ((ofHull R d).faceChain (hFace R)).hazard μ :=
    Finset.sum_nonneg fun x _ => mul_nonneg (hd.qsd.nonneg x) (KilledChain.death_nonneg _ x)
  linarith

end Skin
end Gump
