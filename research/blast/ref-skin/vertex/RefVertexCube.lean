/-
ref-skin: the closed cube S6a at the vertex (5, 0, 0) of the hull of radius 5 is fixed by EVERY coin pattern in the
skin `ofHull 5 4` (four real layers), although the layer under the face is alive in it: three of its faces lie in the
face x + y + z = 5, three in the layer x + y + z = 3. So the face chain has an absorbing living state that is not of
the firewall kind (`Layered.next_of_firewall` needs depths 1-3 dead), and a chain killed at "the face is dead or the
three real layers above the coins are dead" (notes/skin.md, section 8, step 1) keeps P(x, x) = 1 at it.

Proof: the tables of `ofHull 5 4` (printed by Lean's #eval, VertexGen.lean) are checked against the definition by the
kernel (`Data.tabOK`), so `Skin.next = Data.next` (`Data.next_eq`); `Data.alive x ω i` reads ω only through
`cnt ω (coin indices of cell i)`, which is at most the number of those indices; the rule is checked for every value.

  cd research/blast/lean/mathlib && lake env lean /home/user/gump-for-agents/research/blast/ref-skin/vertex/RefVertexCube.lean
-/
import GumpMath.SkinGeom

set_option maxRecDepth 100000

namespace Gump.Skin.RefVertex
open Gump.Skin

def realL : List Pt := [⟨0, 0, 5⟩, ⟨0, 1, 4⟩, ⟨0, 2, 3⟩, ⟨0, 3, 2⟩, ⟨0, 4, 1⟩, ⟨0, 5, 0⟩, ⟨1, 0, 4⟩, ⟨1, 2, 2⟩, ⟨1, 4, 0⟩, ⟨2, 0, 3⟩, ⟨2, 1, 2⟩, ⟨2, 2, 1⟩, ⟨2, 3, 0⟩, ⟨3, 0, 2⟩, ⟨3, 2, 0⟩, ⟨4, 0, 1⟩, ⟨4, 1, 0⟩, ⟨5, 0, 0⟩, ⟨-1, 0, 4⟩, ⟨-1, 2, 2⟩, ⟨-1, 4, 0⟩, ⟨0, -1, 4⟩, ⟨0, 0, 3⟩, ⟨0, 1, 2⟩, ⟨0, 2, 1⟩, ⟨0, 3, 0⟩, ⟨0, 4, -1⟩, ⟨1, 0, 2⟩, ⟨1, 2, 0⟩, ⟨2, -1, 2⟩, ⟨2, 0, 1⟩, ⟨2, 1, 0⟩, ⟨2, 2, -1⟩, ⟨3, 0, 0⟩, ⟨4, -1, 0⟩, ⟨4, 0, -1⟩, ⟨-2, 0, 3⟩, ⟨-2, 1, 2⟩, ⟨-2, 2, 1⟩, ⟨-2, 3, 0⟩, ⟨-1, 0, 2⟩, ⟨-1, 2, 0⟩, ⟨0, -2, 3⟩, ⟨0, -1, 2⟩, ⟨0, 0, 1⟩, ⟨0, 1, 0⟩, ⟨0, 2, -1⟩, ⟨0, 3, -2⟩, ⟨1, -2, 2⟩, ⟨1, 0, 0⟩, ⟨1, 2, -2⟩, ⟨2, -2, 1⟩, ⟨2, -1, 0⟩, ⟨2, 0, -1⟩, ⟨2, 1, -2⟩, ⟨3, -2, 0⟩, ⟨3, 0, -2⟩, ⟨-3, 0, 2⟩, ⟨-3, 2, 0⟩, ⟨-2, -1, 2⟩, ⟨-2, 0, 1⟩, ⟨-2, 1, 0⟩, ⟨-2, 2, -1⟩, ⟨-1, -2, 2⟩, ⟨-1, 0, 0⟩, ⟨-1, 2, -2⟩, ⟨0, -3, 2⟩, ⟨0, -2, 1⟩, ⟨0, -1, 0⟩, ⟨0, 0, -1⟩, ⟨0, 1, -2⟩, ⟨0, 2, -3⟩, ⟨1, -2, 0⟩, ⟨1, 0, -2⟩, ⟨2, -3, 0⟩, ⟨2, -2, -1⟩, ⟨2, -1, -2⟩, ⟨2, 0, -3⟩]
def coinL : List Pt := [⟨-4, 0, 1⟩, ⟨-4, 1, 0⟩, ⟨-3, 0, 0⟩, ⟨-2, -2, 1⟩, ⟨-2, -1, 0⟩, ⟨-2, 0, -1⟩, ⟨-2, 1, -2⟩, ⟨-1, -2, 0⟩, ⟨-1, 0, -2⟩, ⟨0, -4, 1⟩, ⟨0, -3, 0⟩, ⟨0, -2, -1⟩, ⟨0, -1, -2⟩, ⟨0, 0, -3⟩, ⟨0, 1, -4⟩, ⟨1, -4, 0⟩, ⟨1, -2, -2⟩, ⟨1, 0, -4⟩, ⟨-5, 0, 0⟩, ⟨-4, -1, 0⟩, ⟨-4, 0, -1⟩, ⟨-3, -2, 0⟩, ⟨-3, 0, -2⟩, ⟨-2, -3, 0⟩, ⟨-2, -2, -1⟩, ⟨-2, -1, -2⟩, ⟨-2, 0, -3⟩, ⟨-1, -4, 0⟩, ⟨-1, -2, -2⟩, ⟨-1, 0, -4⟩, ⟨0, -5, 0⟩, ⟨0, -4, -1⟩, ⟨0, -3, -2⟩, ⟨0, -2, -3⟩, ⟨0, -1, -4⟩, ⟨0, 0, -5⟩]

/-- `ofHull 5 4` with its lists written out. -/
def Kl : Skin := ⟨realL, coinL, id⟩

theorem hK : ofHull 5 4 = Kl := by
  simp only [ofHull, Kl, Skin.mk.injEq, and_true]
  exact ⟨by decide +kernel, by decide +kernel⟩

def N : List (List ℕ × List ℕ) := [([6, 18, 1, 21], []), ([10, 37, 6, 18, 2, 0, 22], []), ([9, 36, 7, 19, 1, 3, 23], []), ([12, 39, 7, 19, 4, 2, 24], []), ([11, 38, 8, 20, 3, 5, 25], []), ([8, 20, 4, 26], []), ([7, 48, 1, 21, 9, 0, 22], []), ([8, 6, 49, 10, 3, 23, 11, 2, 24], []), ([7, 50, 12, 5, 25, 4, 26], []), ([2, 42, 6, 13, 27, 10, 29], []), ([16, 1, 45, 7, 13, 27, 11, 9, 30], []), ([15, 4, 44, 7, 14, 28, 10, 12, 31], []), ([3, 47, 8, 14, 28, 11, 32], []), ([14, 55, 10, 29, 15, 9, 30], []), ([13, 56, 16, 12, 31, 11, 32], []), ([11, 51, 13, 17, 33, 16, 34], []), ([10, 54, 14, 17, 33, 15, 35], []), ([16, 34, 15, 35], []), ([19, 63, 1, 21, 0, 22, 36], []), ([20, 18, 64, 3, 23, 37, 2, 24, 38], []), ([19, 65, 5, 25, 39, 4, 26], []), ([29, 59, 6, 18, 0, 22, 42], []), ([6, 18, 27, 40, 1, 21, 23, 43], []), ([31, 61, 7, 19, 27, 40, 2, 24, 22, 44], []), ([30, 60, 7, 19, 28, 41, 3, 23, 25, 45], []), ([8, 20, 28, 41, 4, 26, 24, 46], []), ([32, 62, 8, 20, 5, 25, 47], []), ([28, 72, 10, 29, 23, 43, 9, 30, 22, 44], []), ([27, 73, 12, 31, 25, 45, 11, 32, 24, 46], []), ([34, 21, 68, 13, 27, 48, 9, 30, 51], []), ([24, 67, 13, 27, 33, 49, 10, 29, 31, 52], []), ([23, 70, 14, 28, 33, 49, 11, 32, 30, 53], []), ([35, 26, 69, 14, 28, 50, 12, 31, 54], []), ([16, 34, 31, 52, 15, 35, 30, 53], []), ([29, 76, 17, 33, 55, 15, 35], []), ([32, 75, 17, 33, 56, 16, 34], []), ([2, 42, 18, 40, 57, 37, 59], []), ([1, 45, 19, 40, 57, 38, 36, 60], [1]), ([4, 44, 19, 41, 58, 37, 39, 61], [0]), ([3, 47, 20, 41, 58, 38, 62], []), ([41, 23, 43, 37, 59, 22, 44, 36, 60], [7]), ([40, 25, 45, 39, 61, 24, 46, 38, 62], [8]), ([9, 36, 48, 63, 21, 43, 66], []), ([52, 27, 40, 48, 63, 22, 44, 42, 67], [4]), ([11, 51, 38, 27, 40, 49, 64, 23, 43, 45, 68], [3]), ([10, 54, 37, 28, 41, 49, 64, 24, 46, 44, 69], [6]), ([53, 28, 41, 50, 65, 25, 45, 47, 70], [5]), ([12, 39, 50, 65, 26, 46, 71], []), ([6, 49, 29, 43, 66, 51, 42, 67], [15]), ([7, 50, 48, 31, 52, 45, 68, 30, 53, 44, 69], [16]), ([8, 49, 54, 47, 70, 32, 46, 71], [17]), ([15, 44, 48, 55, 72, 29, 52, 74], [9]), ([43, 33, 49, 55, 72, 30, 53, 51, 75], [12]), ([46, 33, 49, 56, 73, 31, 52, 54, 76], [11]), ([16, 45, 50, 56, 73, 32, 53, 77], [14]), ([13, 56, 34, 52, 74, 51, 75], []), ([14, 55, 54, 76, 35, 53, 77], []), ([58, 37, 59, 36, 60], [21, 0]), ([57, 39, 61, 38, 62], [22, 1]), ([21, 68, 40, 57, 63, 36, 60], [19, 3]), ([24, 67, 40, 57, 64, 37, 59, 61], [2, 4]), ([23, 70, 41, 58, 64, 38, 62, 60], [2, 5]), ([26, 69, 41, 58, 65, 39, 61], [20, 6]), ([18, 64, 43, 66, 59, 42, 67], [27, 3]), ([19, 65, 63, 45, 68, 61, 44, 69, 60], [28, 4, 5]), ([20, 64, 47, 70, 46, 71, 62], [29, 6]), ([74, 48, 63, 42, 67], [23, 9]), ([30, 60, 48, 63, 72, 43, 66, 68], [7, 10]), ([29, 76, 59, 49, 64, 72, 44, 69, 67], [25, 7, 11]), ([32, 75, 62, 49, 64, 73, 45, 68, 70], [24, 8, 12]), ([31, 61, 50, 65, 73, 46, 71, 69], [8, 13]), ([77, 50, 65, 47, 70], [26, 14]), ([27, 73, 52, 74, 68, 51, 75, 67], [10, 11]), ([28, 72, 54, 76, 70, 53, 77, 69], [12, 13]), ([66, 55, 72, 51, 75], [32, 15]), ([35, 69, 55, 72, 52, 74, 76], [31, 16]), ([34, 68, 56, 73, 53, 77, 75], [34, 16]), ([71, 56, 73, 54, 76], [33, 17])]
def C : List Bool := [true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true]
def dat : Data := ⟨21, 50, C, N⟩

theorem tab : dat.tabOK Kl = true := by decide +kernel

theorem hA : Kl.A = 78 := by decide +kernel

/-- The vertex cube: (5,0,0), (3,0,0), (4,±1,0), (4,0,±1) alive, every other real cell dead. -/
def xv : ℕ := 60129771520

theorem cnt_le (z : ℕ) : ∀ l : List ℕ, cnt z l ≤ l.length
  | [] => by simp [cnt]
  | j :: l => by
      rw [cnt_cons, List.length_cons]
      have := cnt_le z l
      have : (z >>> j) % 2 < 2 := Nat.mod_lt _ (by norm_num)
      omega

/-- Every real cell keeps its state for every number of heads among its own coins. -/
theorem local_ok : ∀ i < 78, ∀ k < (N.getD i ([], [])).2.length + 1,
    (C.getD i false && ((3968 >>> (2 * (cnt xv (N.getD i ([], [])).1 + k) + (xv >>> i) % 2)) % 2 == 1)) =
      xv.testBit i := by decide +kernel

theorem fixed_Kl (ω : ℕ) : Kl.next xv ω = xv := by
  rw [dat.next_eq tab]
  unfold Data.next
  rw [hA]
  calc bits (dat.alive xv ω) 78 = bits (fun i => xv.testBit i) 78 :=
        bits_congr 78 fun i hi => by
          rw [Data.alive_eq]
          exact local_ok i hi _ (Nat.lt_succ_of_le (cnt_le ω _))
    _ = xv := bits_testBit (by decide +kernel)

/-- **The vertex cube is fixed by every coin pattern in `ofHull 5 4`.** -/
theorem vertex_fixed (ω : ℕ) : (ofHull 5 4).next xv ω = xv := by
  rw [hK]; exact fixed_Kl ω

theorem xv_lt : xv < 2 ^ (ofHull 5 4).A := by rw [hK, hA]; decide +kernel

/-- P(x, x) = 1 for every bias. -/
theorem vertex_P (ρ : ℕ → ℚ) : (ofHull 5 4).P ρ ⟨xv, xv_lt⟩ ⟨xv, xv_lt⟩ = 1 :=
  (ofHull 5 4).P_eq_one fun ω => vertex_fixed ω

/-- It is a living state of the face chain (a face cell is alive) ... -/
theorem xv_face : xv % 2 ^ hFace 5 ≠ 0 := by decide +kernel

/-- ... and the layer under the face is NOT dead in it (real cells 18 … 35 are the layer
x + y + z = 3): the firewall event "depths 1 to 3 all dead" has not happened. -/
theorem xv_layer1 : (xv >>> 18) % 2 ^ 18 ≠ 0 := by decide +kernel
theorem hFace5 : hFace 5 = 18 := by decide +kernel
theorem layer1_cells : ∀ i < 36, 18 ≤ i → Gump.Dice.d111.dot ((ofHull 5 4).cell i) = 3 := by
  rw [hK]; decide +kernel

/-- Hence (as in `ofHull_lambda_one`) every dominant quasi-stationary law of the face chain has λ = 1 by this state
alone, and any chain that kills only at "face dead" or "depths 1-3 dead" keeps it alive for ever. -/
theorem vertex_lambda_one {μ : (ofHull 5 4).Living (hFace 5) → ℝ} {lam : ℝ}
    (hd : ((ofHull 5 4).faceChain (hFace 5)).IsDominantQSD μ lam) : lam = 1 := by
  have h1 := hd.diag ⟨⟨xv, xv_lt⟩, xv_face⟩
  have huu : ((ofHull 5 4).faceChain (hFace 5)).Q ⟨⟨xv, xv_lt⟩, xv_face⟩ ⟨⟨xv, xv_lt⟩, xv_face⟩ = 1 := by
    show (((ofHull 5 4).P bias ⟨xv, xv_lt⟩ ⟨xv, xv_lt⟩ : ℚ) : ℝ) = 1
    rw [vertex_P bias]; norm_num
  rw [huu] at h1
  have h2 := hd.qsd.lam_eq
  have h3 : 0 ≤ ((ofHull 5 4).faceChain (hFace 5)).hazard μ :=
    Finset.sum_nonneg fun x _ => mul_nonneg (hd.qsd.nonneg x) (Gump.Chain.KilledChain.death_nonneg _ x)
  linarith

end Gump.Skin.RefVertex

#print axioms Gump.Skin.RefVertex.vertex_fixed
#print axioms Gump.Skin.RefVertex.xv_layer1
#print axioms Gump.Skin.RefVertex.vertex_lambda_one
