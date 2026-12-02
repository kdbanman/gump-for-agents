#!/usr/bin/env python3
"""ref-skin: write RefVertexCube.lean from VertexGen.out (Lean's own #eval of `ofHull 5 4`'s lists and tables;
the kernel re-checks the tables against the definition through `Data.tabOK`).

  cd research/blast/lean/mathlib && lake env lean .../ref-skin/vertex/VertexGen.lean > .../ref-skin/vertex/VertexGen.out
  python3 research/blast/ref-skin/vertex/gen_vertex.py
  cd research/blast/lean/mathlib && lake env lean .../ref-skin/vertex/RefVertexCube.lean
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
out = {}
for line in open(os.path.join(HERE, "VertexGen.out")):
    k, v = line.rstrip("\n").split(" ", 1)
    out[k] = v
real = [tuple(int(t) for t in m.groups()) for m in re.finditer(r"⟨(-?\d+), (-?\d+), (-?\d+)⟩", out["REAL"])]
cube = {(5, 0, 0), (3, 0, 0), (4, 1, 0), (4, -1, 0), (4, 0, 1), (4, 0, -1)}
assert cube <= set(real)
xv = sum(1 << i for i, p in enumerate(real) if p in cube)
A = len(real)
face = sum(1 for p in real if sum(p) == 5)
layer1 = [i for i, p in enumerate(real) if sum(p) == 3]
assert layer1 == list(range(face, face + len(layer1)))

src = f"""/-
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

def realL : List Pt := {out["REAL"]}
def coinL : List Pt := {out["COIN"]}

/-- `ofHull 5 4` with its lists written out. -/
def Kl : Skin := ⟨realL, coinL, id⟩

theorem hK : ofHull 5 4 = Kl := by
  simp only [ofHull, Kl, Skin.mk.injEq, and_true]
  exact ⟨by decide +kernel, by decide +kernel⟩

def N : List (List ℕ × List ℕ) := {out["N"]}
def C : List Bool := {out["C"]}
def dat : Data := ⟨21, 50, C, N⟩

theorem tab : dat.tabOK Kl = true := by decide +kernel

theorem hA : Kl.A = {A} := by decide +kernel

/-- The vertex cube: (5,0,0), (3,0,0), (4,±1,0), (4,0,±1) alive, every other real cell dead. -/
def xv : ℕ := {xv}

theorem cnt_le (z : ℕ) : ∀ l : List ℕ, cnt z l ≤ l.length
  | [] => by simp [cnt]
  | j :: l => by
      rw [cnt_cons, List.length_cons]
      have := cnt_le z l
      have : (z >>> j) % 2 < 2 := Nat.mod_lt _ (by norm_num)
      omega

/-- Every real cell keeps its state for every number of heads among its own coins. -/
theorem local_ok : ∀ i < {A}, ∀ k < (N.getD i ([], [])).2.length + 1,
    (C.getD i false && ((3968 >>> (2 * (cnt xv (N.getD i ([], [])).1 + k) + (xv >>> i) % 2)) % 2 == 1)) =
      xv.testBit i := by decide +kernel

theorem fixed_Kl (ω : ℕ) : Kl.next xv ω = xv := by
  rw [dat.next_eq tab]
  unfold Data.next
  rw [hA]
  calc bits (dat.alive xv ω) {A} = bits (fun i => xv.testBit i) {A} :=
        bits_congr {A} fun i hi => by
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

/-- ... and the layer under the face is NOT dead in it (real cells {face} … {face + len(layer1) - 1} are the layer
x + y + z = 3): the firewall event "depths 1 to 3 all dead" has not happened. -/
theorem xv_layer1 : (xv >>> {face}) % 2 ^ {len(layer1)} ≠ 0 := by decide +kernel
theorem hFace5 : hFace 5 = {face} := by decide +kernel
theorem layer1_cells : ∀ i < {face + len(layer1)}, {face} ≤ i → Gump.Dice.d111.dot ((ofHull 5 4).cell i) = 3 := by
  rw [hK]; decide +kernel

/-- Hence (as in `ofHull_lambda_one`) every dominant quasi-stationary law of the face chain has λ = 1 by this state
alone, and any chain that kills only at "face dead" or "depths 1-3 dead" keeps it alive for ever. -/
theorem vertex_lambda_one {{μ : (ofHull 5 4).Living (hFace 5) → ℝ}} {{lam : ℝ}}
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
"""
open(os.path.join(HERE, "RefVertexCube.lean"), "w").write(src)
print("xv =", xv, "A =", A, "face =", face, "layer 1 =", len(layer1))
