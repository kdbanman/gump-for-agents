/-
The skins under a wrapped face and under a hull face: d real layers of gump over two layers of coins.

`ofTorus H K D d`: the layers x + y + z = 1, -1, …, 3 - 2d of the lattice modulo the in-plane period lattice
(H,K),(0,D) (basis E1 = (2,-2,0), E2 = (2,0,-2); the faces of `Gump.Dice.torus`, `research/blast/rigour/geom.py`)
are real, 3HD cells each; the next two layers are coins. Layer j is layer 0 moved by (-2j, 0, 0). A cell is
read through its representative; a point that is not a cell is its own representative (and is dead).
`ofHull R d`: the cells of the octahedron |x| + |y| + |z| ≤ R in the layers x + y + z = R, R - 2, …, R - 2(d - 1)
are real; those in the layers R - 2d and R - 2d - 2 are coins; everything else is dead (no reduction).
In both, the real cells are listed face first: the first `face` of them are the top layer.
(Both are meant for d ≥ 1; for d = 0 the lists overlap and nothing is claimed.)
-/
import GumpMath.SkinDef
import GumpMath.DiceDef

namespace Gump
namespace Skin
open Gump.Dice

/-- A point moved j layers down the diagonal (1,1,1): (x - 2j, y, z). -/
def down (j : ℤ) (p : Pt) : Pt := ⟨p.x - 2 * j, p.y, p.z⟩

/-- The depth of a point of an odd layer under the layer x + y + z = 1. -/
def depth (p : Pt) : ℤ := (1 - (p.x + p.y + p.z)) / 2

/-- Layer j of the wrapped slab: the 3HD representatives, in `geom.py`'s order. -/
def wLayer (H D : ℕ) (j : ℕ) : List Pt := (gridCells H D).map (down j)

/-- **The skin of d real layers under the wrapped face (H,K),(0,D).** -/
def ofTorus (H K D d : ℕ) : Skin where
  real := wLayer H D 0 ++ (List.range (d - 1)).flatMap fun j => wLayer H D (j + 1)
  coin := wLayer H D d ++ wLayer H D (d + 1)
  red := fun p => if p.isCell then down (depth p) ((torus H K D).red (down (-(depth p)) p)) else p

/-- The cells of the octahedral hull |x| + |y| + |z| ≤ R, in the order x, then y, then z. -/
def octCells (R : ℕ) : List Pt :=
  ((List.range (2 * R + 1)).flatMap fun (a : ℕ) => (List.range (2 * R + 1)).flatMap fun (b : ℕ) =>
    (List.range (2 * R + 1)).map fun (c : ℕ) => (⟨(a : ℤ) - R, (b : ℤ) - R, (c : ℤ) - R⟩ : Pt)).filter
    fun p => p.isCell && decide (p.x.natAbs + p.y.natAbs + p.z.natAbs ≤ R)

/-- The cells of the hull in the layer x + y + z = R - 2j (j layers under the face). -/
def hLayer (R : ℕ) (j : ℕ) : List Pt :=
  (octCells R).filter fun p => decide (p.x + p.y + p.z = (R : ℤ) - 2 * j)

/-- **The skin of d real layers under the face x + y + z = R of the hull of radius R.** -/
def ofHull (R d : ℕ) : Skin where
  real := hLayer R 0 ++ (List.range (d - 1)).flatMap fun j => hLayer R (j + 1)
  coin := hLayer R d ++ hLayer R (d + 1)
  red := id

/-- The number of cells of the wrapped face. -/
def wFace (H D : ℕ) : ℕ := (wLayer H D 0).length

/-- The number of cells of the hull face. -/
def hFace (R : ℕ) : ℕ := (hLayer R 0).length

end Skin
end Gump
