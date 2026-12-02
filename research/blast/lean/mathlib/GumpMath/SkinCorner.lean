/-
**The vertex cube: at depth four the firewall chain of EVERY hull face has λ = 1.**

Under the hull face x + y + z = R of any odd radius R ≥ 5, with d = 4 real layers: the six faces of the cube centred
at (0, 0, R − 1) (`vcube R`; gump's smallest still life, at the hull's vertex (0, 0, R): three cells in the face,
three in layer 1) are sent to themselves by every coin pattern (`vcube_fixed`). The state is alive in the face and
in the band (the real layers 1 to 3 just above the coins), so it is a living state of the firewall chain (killed
when the face is dead or the band is dead, `fwKill`), and every dominant quasi-stationary law of that chain has
λ = 1 (`ofHull4_fw_lambda_one`).

Why: near the vertex the hull cuts the coin layers. The cube's cells see no coin (they are three or more layers
above the coins); a real cell near the cube that sees coins also sees few enough of them: the one cell of layer 3
under the cube's layer-1 cells has one live neighbour and only two coins, 1 + 2 < 4.

Proof. In the frame of the vertex, u ↦ u + (0, 0, R − 1) (an even translation, so a lattice symmetry), the hull
near the vertex does not depend on R: for u.z ≥ 1 − R, |u + (0,0,R−1)|₁ ≤ R iff |u.x| + |u.y| + u.z ≤ 1, and the
layer index is (1 − (u.x + u.y + u.z))/2 (`frame_oct`, `coin_frame`, `real_frame`). The kernel checks, for every
cell u of the box |u.x|, |u.y|, |u.z| ≤ 3 that is a real cell in that frame, that its state under the cube is the
same for every number of coin heads up to its number of coins (`local_check`); a real cell farther from the cube
has no live neighbour and at most three coins. R ≥ 7 keeps every neighbour of the box inside the frame's range;
R = 5 is `hull54_fw_lambda_one` (`SkinHullFrozen.lean`, the same cube, by the kernel on the whole skin).
-/
import GumpMath.SkinHullFrozen

set_option maxRecDepth 100000

namespace Gump
namespace Skin
open Gump.Dice Gump.Chain

/-- The six faces of the cube centred at the origin. -/
def cube0 : List Pt := [⟨1, 0, 0⟩, ⟨-1, 0, 0⟩, ⟨0, 1, 0⟩, ⟨0, -1, 0⟩, ⟨0, 0, 1⟩, ⟨0, 0, -1⟩]

theorem cube0_still : step (lcfg cube0) = lcfg cube0 := cube_still

/-- The translation to the hull's vertex (0, 0, R): by (0, 0, R − 1). -/
def vtx (R : ℕ) : Pt := ⟨0, 0, (R : ℤ) - 1⟩

theorem idSym_act (v p : Pt) : idSym.act v p = p + v := by
  apply Pt.ext' <;> simp [idSym, Sym.act, Sym.apply, Perm3.apply, sg]

/-- **The cube at the vertex of the hull**: the six faces of the cube centred at (0, 0, R − 1). -/
def vcube (R : ℕ) : Config := fun p => lcfg cube0 (p + ⟨0, 0, 1 - (R : ℤ)⟩)

theorem vcube_shift (R : ℕ) (q : Pt) : vcube R (q + vtx R) = lcfg cube0 q := by
  unfold vcube
  congr 1
  apply Pt.ext' <;> simp [vtx] <;> ring

theorem vcube_iff (R : ℕ) (p : Pt) : vcube R p = true ↔
    p = ⟨1, 0, (R : ℤ) - 1⟩ ∨ p = ⟨-1, 0, (R : ℤ) - 1⟩ ∨ p = ⟨0, 1, (R : ℤ) - 1⟩ ∨ p = ⟨0, -1, (R : ℤ) - 1⟩ ∨
      p = ⟨0, 0, R⟩ ∨ p = ⟨0, 0, (R : ℤ) - 2⟩ := by
  obtain ⟨x, y, z⟩ := p
  rw [vcube, lcfg_iff]
  simp only [cube0, List.mem_cons, List.not_mem_nil, or_false, Pt.mk_add, Pt.mk.injEq]
  constructor
  · rintro (h | h | h | h | h | h) <;> omega
  · rintro (h | h | h | h | h | h) <;> omega

/-- **The vertex cube is a still life** (translation of `cube_still`). -/
theorem vcube_still (R : ℕ) (hR : R % 2 = 1) : step (vcube R) = vcube R := by
  have hv : (⟨0, 0, 1 - (R : ℤ)⟩ : Pt).even := ⟨rfl, rfl, by show (1 - (R : ℤ)) % 2 = 0; omega⟩
  have := step_act idSym hv (lcfg cube0)
  rw [cube0_still] at this
  have e : (fun q => lcfg cube0 (idSym.act ⟨0, 0, 1 - (R : ℤ)⟩ q)) = vcube R := by
    funext q; rw [idSym_act]; rfl
  rw [e] at this
  exact this

/-- The vertex cube as a state of the skin `ofHull R 4`. -/
def vcubeState (R : ℕ) : ℕ := bits (fun i => vcube R ((ofHull R 4).cell i)) (ofHull R 4).A

/-! ### The frame of the vertex -/

theorem isCoin_iff (K : Skin) (q : Pt) : K.isCoin q = true ↔ q ∈ K.coin := by
  simp only [isCoin, List.any_eq_true, List.mem_range, beq_iff_eq]
  constructor
  · rintro ⟨j, hj, e⟩
    rw [← e]; exact K.coinCell_mem hj
  · intro hm
    obtain ⟨j, hj, e⟩ := List.mem_iff_getElem.mp hm
    exact ⟨j, hj, by rw [coinCell, getD_eq_get hj, e]⟩

theorem mem_real4 {R : ℕ} {q : Pt} : q ∈ (ofHull R 4).real ↔ ∃ j : ℕ, j < 4 ∧ q ∈ hLayer R j := by
  constructor
  · intro hm
    simp only [ofHull, List.mem_append, List.mem_flatMap, List.mem_range] at hm
    rcases hm with hm | ⟨j, hj, hm⟩
    · exact ⟨0, by norm_num, hm⟩
    · exact ⟨j + 1, by omega, hm⟩
  · rintro ⟨j, hj, hm⟩
    exact hLayer_mem_real hj hm

theorem mem_coin4 {R : ℕ} {q : Pt} : q ∈ (ofHull R 4).coin ↔ q ∈ hLayer R 4 ∨ q ∈ hLayer R 5 := by
  simp [ofHull]

/-- In the vertex frame the hull does not depend on R. -/
theorem frame_oct (R : ℕ) (u : Pt) (hz : 1 - (R : ℤ) ≤ u.z) :
    ((u + vtx R).x.natAbs + (u + vtx R).y.natAbs + (u + vtx R).z.natAbs ≤ R) ↔
      ((u.x.natAbs : ℤ) + u.y.natAbs + u.z ≤ 1) := by
  simp only [vtx, Pt.add_x, Pt.add_y, Pt.add_z, add_zero]
  omega

theorem frame_cell (R : ℕ) (hR : R % 2 = 1) (u : Pt) : (u + vtx R).isCell = u.isCell := by
  apply Bool.eq_iff_iff.mpr
  rw [isCell_iff_sum, isCell_iff_sum]
  simp only [vtx, Pt.add_x, Pt.add_y, Pt.add_z, add_zero]
  omega

/-- The coins of `ofHull R 4` in the vertex frame: |u.x| + |u.y| + u.z ≤ 1 and the level u.x + u.y + u.z is
−7 or −9 (layers 4 and 5). -/
def mcoin (u : Pt) : Bool :=
  u.isCell && decide ((u.x.natAbs : ℤ) + u.y.natAbs + u.z ≤ 1) &&
    decide (u.x + u.y + u.z = -7 ∨ u.x + u.y + u.z = -9)

/-- The real cells of `ofHull R 4` in the vertex frame: levels 1, −1, −3, −5 (layers 0 to 3). -/
def mreal (u : Pt) : Bool :=
  u.isCell && decide ((u.x.natAbs : ℤ) + u.y.natAbs + u.z ≤ 1) &&
    decide (u.x + u.y + u.z = 1 ∨ u.x + u.y + u.z = -1 ∨ u.x + u.y + u.z = -3 ∨ u.x + u.y + u.z = -5)

theorem coin_frame (R : ℕ) (hR : R % 2 = 1) (u : Pt) (hz : 1 - (R : ℤ) ≤ u.z) :
    (ofHull R 4).isCoin (u + vtx R) = mcoin u := by
  apply Bool.eq_iff_iff.mpr
  rw [isCoin_iff, mem_coin4, mem_hLayer, mem_hLayer, frame_cell R hR, frame_oct R u hz]
  simp only [mcoin, Bool.and_eq_true, decide_eq_true_eq, vtx, Pt.add_x, Pt.add_y, Pt.add_z, add_zero]
  constructor
  · rintro (⟨⟨h1, h2⟩, h3⟩ | ⟨⟨h1, h2⟩, h3⟩) <;> exact ⟨⟨h1, h2⟩, by push_cast at h3; omega⟩
  · rintro ⟨⟨h1, h2⟩, h3 | h3⟩
    · exact Or.inl ⟨⟨h1, h2⟩, by push_cast; omega⟩
    · exact Or.inr ⟨⟨h1, h2⟩, by push_cast; omega⟩

theorem real_frame (R : ℕ) (hR : R % 2 = 1) (u : Pt) (hz : 1 - (R : ℤ) ≤ u.z) :
    u + vtx R ∈ (ofHull R 4).real ↔ mreal u = true := by
  rw [mem_real4]
  simp only [mem_hLayer, frame_cell R hR, frame_oct R u hz]
  simp only [mreal, Bool.and_eq_true, decide_eq_true_eq, vtx, Pt.add_x, Pt.add_y, Pt.add_z, add_zero]
  constructor
  · rintro ⟨j, hj, ⟨h1, h2⟩, h3⟩
    refine ⟨⟨h1, h2⟩, ?_⟩
    interval_cases j <;> push_cast at h3 <;> omega
  · rintro ⟨⟨h1, h2⟩, h3⟩
    rcases h3 with h3 | h3 | h3 | h3
    · exact ⟨0, by norm_num, ⟨h1, h2⟩, by push_cast; omega⟩
    · exact ⟨1, by norm_num, ⟨h1, h2⟩, by push_cast; omega⟩
    · exact ⟨2, by norm_num, ⟨h1, h2⟩, by push_cast; omega⟩
    · exact ⟨3, by norm_num, ⟨h1, h2⟩, by push_cast; omega⟩

/-! ### The local check -/

/-- A real cell u of the vertex frame keeps its state under the cube for every number of coin heads up to its
number of coins. -/
def localOK (u : Pt) : Bool :=
  !mreal u || (List.range ((nbrs u).countP mcoin + 1)).all fun h =>
    rule (lcfg cube0 u) (count (lcfg cube0) u + h) == rule (lcfg cube0 u) (count (lcfg cube0) u)

/-- **By the kernel**, on the box |u.x|, |u.y|, |u.z| ≤ 3 around the cube. -/
theorem local_check : ((List.range 7).all fun a => (List.range 7).all fun b => (List.range 7).all fun c =>
    localOK ⟨(a : ℤ) - 3, (b : ℤ) - 3, (c : ℤ) - 3⟩) = true := by
  decide +kernel

theorem offsets_le_two (a : Axis) : ∀ o ∈ offsets a, o.x.natAbs ≤ 2 ∧ o.y.natAbs ≤ 2 ∧ o.z.natAbs ≤ 2 := by
  cases a <;> decide

theorem countP_or {l : List Pt} {f g : Pt → Bool} (h : ∀ q ∈ l, ¬ (f q = true ∧ g q = true)) :
    l.countP (fun q => f q || g q) = l.countP f + l.countP g := by
  induction l with
  | nil => simp
  | cons a l ih =>
      rw [List.countP_cons, List.countP_cons, List.countP_cons, ih (fun q hq => h q (List.mem_cons_of_mem _ hq))]
      have ha := h a List.mem_cons_self
      cases hf : f a <;> cases hg : g a <;> simp_all <;> omega

/-! ### Every coin pattern fixes the vertex cube -/

theorem vcube_real (R : ℕ) (hR : R % 2 = 1) (h3 : 3 ≤ R) {q : Pt} (hq : vcube R q = true) :
    q ∈ (ofHull R 4).real := by
  rw [mem_real4]
  rcases (vcube_iff R q).mp hq with rfl | rfl | rfl | rfl | rfl | rfl
  · exact ⟨0, by norm_num, by rw [mem_hLayer, isCell_iff_sum]; simp only; omega⟩
  · exact ⟨0, by norm_num, by rw [mem_hLayer, isCell_iff_sum]; simp only; omega⟩
  · exact ⟨0, by norm_num, by rw [mem_hLayer, isCell_iff_sum]; simp only; omega⟩
  · exact ⟨0, by norm_num, by rw [mem_hLayer, isCell_iff_sum]; simp only; omega⟩
  · exact ⟨0, by norm_num, by rw [mem_hLayer, isCell_iff_sum]; simp only; omega⟩
  · exact ⟨1, by norm_num, by rw [mem_hLayer, isCell_iff_sum]; simp only; omega⟩

theorem vcube_dot (R : ℕ) {q : Pt} (hq : vcube R q = true) : d111.dot q = R ∨ d111.dot q = (R : ℤ) - 2 := by
  rw [d111_dot]
  rcases (vcube_iff R q).mp hq with rfl | rfl | rfl | rfl | rfl | rfl <;> simp <;> omega

theorem coin_dot {R : ℕ} {q : Pt} (hq : q ∈ (ofHull R 4).coin) :
    d111.dot q = (R : ℤ) - 8 ∨ d111.dot q = (R : ℤ) - 10 := by
  rcases mem_coin4.mp hq with h | h
  · left; rw [hLayer_dot h]; push_cast; ring
  · right; rw [hLayer_dot h]; push_cast; ring

/-- Every real cell keeps its state under the vertex cube for every number of coin heads it can see. -/
theorem vcube_keeps (R : ℕ) (hR : R % 2 = 1) (h7 : 7 ≤ R) {p : Pt} (hp : p ∈ (ofHull R 4).real) :
    ∀ h ≤ (nbrs p).countP (ofHull R 4).isCoin,
      rule (vcube R p) (count (vcube R) p + h) = rule (vcube R p) (count (vcube R) p) := by
  intro h hh
  have hpc : p.isCell = true := by
    obtain ⟨j, -, hm⟩ := mem_real4.mp hp
    exact ((mem_hLayer R j p).mp hm).1.1
  by_cases hfar : vcube R p = false ∧ count (vcube R) p = 0
  · obtain ⟨h1, h2⟩ := hfar
    have h3 : (nbrs p).countP (ofHull R 4).isCoin ≤ 3 := (ofHull_layered R 4).coin_nbrs_le_three (by
      obtain ⟨j, hj, hm⟩ := mem_real4.mp hp
      rw [hLayer_dot hm]; omega)
    rw [h1, h2]
    have : h ≤ 3 := le_trans hh h3
    interval_cases h <;> rfl
  · -- p is the cube or next to it: its frame point lies in the box
    set u : Pt := p + ⟨0, 0, 1 - (R : ℤ)⟩ with hu
    have hpu : p = u + vtx R := by apply Pt.ext' <;> simp [hu, vtx] <;> ring
    have hbox : u.x.natAbs ≤ 3 ∧ u.y.natAbs ≤ 3 ∧ u.z.natAbs ≤ 3 := by
      by_cases hv : vcube R p = true
      · rcases (vcube_iff R p).mp hv with rfl | rfl | rfl | rfl | rfl | rfl <;> simp [hu] <;> omega
      · have hc : 0 < count (vcube R) p := by
          rcases Nat.eq_zero_or_pos (count (vcube R) p) with h0 | h0
          · exact absurd ⟨by simpa using hv, h0⟩ hfar
          · exact h0
        obtain ⟨q, hq, hvq⟩ := List.countP_pos_iff.mp hc
        have hqc : q.isCell = true := by
          rcases (vcube_iff R q).mp hvq with rfl | rfl | rfl | rfl | rfl | rfl <;>
            rw [isCell_iff_sum] <;> simp <;> omega
        have hpq : p ∈ nbrs q := (nbrs_symm hpc hqc).mp hq
        obtain ⟨o, ho, e⟩ := List.mem_map.mp hpq
        have hob := offsets_le_two _ o ho
        rcases (vcube_iff R q).mp hvq with rfl | rfl | rfl | rfl | rfl | rfl <;>
          (rw [← e] at hu; simp [hu]; omega)
    have hz : 1 - (R : ℤ) ≤ u.z := by omega
    have huc : u.isCell = true := by rw [← frame_cell R hR u, ← hpu]; exact hpc
    have hreal : mreal u = true := (real_frame R hR u hz).mp (hpu ▸ hp)
    have hloc : localOK u = true := by
      have hlc := local_check
      simp only [List.all_eq_true, List.mem_range] at hlc
      have := hlc (u.x + 3).toNat (by omega) (u.y + 3).toNat (by omega) (u.z + 3).toNat (by omega)
      have e : (⟨((u.x + 3).toNat : ℤ) - 3, ((u.y + 3).toNat : ℤ) - 3, ((u.z + 3).toNat : ℤ) - 3⟩ : Pt) = u := by
        apply Pt.ext' <;> simp <;> omega
      rwa [e] at this
    have hv : vcube R p = lcfg cube0 u := by rw [hpu, vcube_shift]
    have hcnt : count (vcube R) p = count (lcfg cube0) u := by
      have hev : (vtx R).even := ⟨rfl, rfl, by show ((R : ℤ) - 1) % 2 = 0; omega⟩
      have := count_act idSym hev (vcube R) huc
      rw [idSym_act, ← hpu] at this
      rw [this]
      unfold count
      exact List.countP_congr fun q _ => by simp only [idSym_act, vcube_shift]
    have hcoins : (nbrs p).countP (ofHull R 4).isCoin = (nbrs u).countP mcoin := by
      have hev : (vtx R).even := ⟨rfl, rfl, by show ((R : ℤ) - 1) % 2 = 0; omega⟩
      have := count_act idSym hev (ofHull R 4).isCoin huc
      rw [idSym_act, ← hpu] at this
      unfold count at this
      rw [this]
      apply List.countP_congr
      intro q hq
      simp only [idSym_act]
      obtain ⟨o, ho, rfl⟩ := List.mem_map.mp hq
      have hob := offsets_le_two _ o ho
      rw [coin_frame R hR _ (by simp; omega)]
    simp only [localOK, hreal, Bool.not_true, Bool.false_or, List.all_eq_true, List.mem_range, beq_iff_eq]
      at hloc
    rw [hv, hcnt]
    exact hloc h (by rw [← hcoins]; omega)

/-- **Every coin pattern sends the vertex cube to itself**, in the skin of four real layers under the hull face of
every odd radius R ≥ 7. -/
theorem vcube_fixed (R : ℕ) (hR : R % 2 = 1) (h7 : 7 ≤ R) (ω : ℕ) :
    (ofHull R 4).next (vcubeState R) ω = vcubeState R := by
  unfold next vcubeState
  refine bits_congr _ fun i hi => ?_
  have hp : (ofHull R 4).cell i ∈ (ofHull R 4).real := (ofHull R 4).cell_mem hi
  set p := (ofHull R 4).cell i with hpdef
  have hcfg : ∀ q, (ofHull R 4).cfg (bits (fun i => vcube R ((ofHull R 4).cell i)) (ofHull R 4).A) ω q =
      (vcube R q || on (ofHull R 4).coin ω q) := by
    intro q
    have e1 : bits (fun i => vcube R ((ofHull R 4).cell i)) (ofHull R 4).A =
        bits (fun i => vcube R ((ofHull R 4).real.getD i ⟨0, 0, 0⟩)) (ofHull R 4).real.length := rfl
    show (on (ofHull R 4).real (bits (fun i => vcube R ((ofHull R 4).cell i)) (ofHull R 4).A)
      ((ofHull R 4).red q) || on (ofHull R 4).coin ω ((ofHull R 4).red q)) = _
    rw [e1, on_bits, show (ofHull R 4).red q = q from rfl]
    cases hv : vcube R q
    · simp
    · simp [vcube_real R hR (by omega) hv]
  have hdisj : ∀ q, ¬ (vcube R q = true ∧ on (ofHull R 4).coin ω q = true) := by
    rintro q ⟨h1, h2⟩
    have hc := (isCoin_iff _ q).mp ((ofHull R 4).isCoin_of_on h2)
    rcases vcube_dot R h1 with e | e <;> rcases coin_dot hc with e' | e' <;> omega
  have hself : (ofHull R 4).cfg (bits (fun i => vcube R ((ofHull R 4).cell i)) (ofHull R 4).A) ω p = vcube R p := by
    rw [hcfg]
    cases hon : on (ofHull R 4).coin ω p
    · simp
    · exfalso
      have hc := (isCoin_iff _ p).mp ((ofHull R 4).isCoin_of_on hon)
      obtain ⟨j, hj, hm⟩ := mem_real4.mp hp
      rcases coin_dot hc with e | e <;> rw [hLayer_dot hm] at e <;> omega
  have hfun : (ofHull R 4).cfg (bits (fun i => vcube R ((ofHull R 4).cell i)) (ofHull R 4).A) ω =
      fun q => vcube R q || on (ofHull R 4).coin ω q := funext hcfg
  have hcount : count ((ofHull R 4).cfg (bits (fun i => vcube R ((ofHull R 4).cell i)) (ofHull R 4).A) ω) p =
      count (vcube R) p + (nbrs p).countP (on (ofHull R 4).coin ω) := by
    rw [hfun]
    unfold count
    exact countP_or (fun q _ => hdisj q)
  have hle : (nbrs p).countP (on (ofHull R 4).coin ω) ≤ (nbrs p).countP (ofHull R 4).isCoin :=
    List.countP_mono_left fun q _ hq => (ofHull R 4).isCoin_of_on hq
  have hstill := congrFun (vcube_still R hR) p
  simp only [step] at hstill ⊢
  rw [hself, hcount, vcube_keeps R hR h7 hp _ hle]
  exact hstill

/-- The vertex cube is alive in the face and in the band: a living state of the firewall chain. -/
theorem vcube_living (R : ℕ) (hR : R % 2 = 1) (h5 : 5 ≤ R) :
    (ofHull R 4).fwKill (hFace R) d111 ((R : ℤ) - 2 * 4) (vcubeState R) = false := by
  have htop : (⟨0, 0, R⟩ : Pt) ∈ hLayer R 0 := by rw [mem_hLayer, isCell_iff_sum]; simp; omega
  have hlow : (⟨0, 0, (R : ℤ) - 2⟩ : Pt) ∈ (ofHull R 4).real :=
    hLayer_mem_real (j := 1) (by norm_num) (by rw [mem_hLayer, isCell_iff_sum]; simp; omega)
  obtain ⟨i, hi, hci⟩ := exists_index_left
    (l' := (List.range (4 - 1)).flatMap fun j => hLayer R (j + 1)) htop
  obtain ⟨k, hk, hck⟩ := List.mem_iff_getElem.mp hlow
  have hbit : ∀ m < (ofHull R 4).A, (vcubeState R).testBit m = vcube R ((ofHull R 4).cell m) := by
    intro m hm; unfold vcubeState; rw [testBit_bits]; simp [hm]
  have hiA : i < (ofHull R 4).A := by
    show i < (hLayer R 0 ++ _).length
    rw [List.length_append]; omega
  have hface : (vcubeState R) % 2 ^ hFace R ≠ 0 := by
    rw [Ne, mod_two_pow_eq_zero_iff]
    intro h0
    have := h0 i hi
    rw [hbit i hiA, show (ofHull R 4).cell i = ⟨0, 0, R⟩ from hci] at this
    rw [(vcube_iff R _).mpr (by simp)] at this
    contradiction
  have hband : (ofHull R 4).bandDead d111 ((R : ℤ) - 2 * 4) (vcubeState R) = false := by
    rw [← Bool.not_eq_true, bandDead_iff]
    intro h
    have hkA : k < (ofHull R 4).A := hk
    have hc : (ofHull R 4).cell k = ⟨0, 0, (R : ℤ) - 2⟩ := by rw [cell, getD_eq_get hk, hck]
    have := h k hkA (by rw [hbit k hkA, hc]; exact (vcube_iff R _).mpr (by simp))
    rw [hc, d111_dot] at this
    simp at this
    omega
  simp only [fwKill, hband, Bool.or_false, beq_eq_false_iff_ne]
  exact hface

/-- **The firewall chain of every hull face at depth four has λ = 1**: for every odd R ≥ 5, every dominant
quasi-stationary law of `ofHull R 4` killed when the face is dead or the band (layers 1 to 3) is dead, with coins of
bias 21/50, has eigenvalue exactly 1; the vertex cube is a living state that every coin pattern fixes. -/
theorem ofHull4_fw_lambda_one (R : ℕ) (hR : R % 2 = 1) (h5 : 5 ≤ R) :
    ∀ μ lam, ((ofHull R 4).killedBy bias ((ofHull R 4).fwKill (hFace R) d111 ((R : ℤ) - 2 * 4))
      bias_nonneg bias_le_one).IsDominantQSD μ lam → lam = 1 := by
  rcases Nat.lt_or_ge R 7 with h | h7
  · have : R = 5 := by omega
    subst this
    intro μ lam hd
    exact hull54_fw_lambda_one.2.2 μ lam hd
  · intro μ lam hd
    have hfix : ∀ ω, (ofHull R 4).next (vcubeState R) ω = vcubeState R := vcube_fixed R hR h7
    exact fixed_lambda_one _ ⟨⟨vcubeState R, bits_lt _ _⟩, vcube_living R hR h5⟩
      (killedBy_fixed _ _ _ _ _ ⟨⟨vcubeState R, bits_lt _ _⟩, vcube_living R hR h5⟩ hfix) hd

end Skin
end Gump
