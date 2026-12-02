/- ref-skin: print the tables of `ofHull 5 4` (Lean's own definitions) for RefVertexCube.lean. -/
import GumpMath.SkinChain
import GumpMath.SkinFaces
open Gump Gump.Skin
def showPt (p : Pt) : String := s!"⟨{p.x}, {p.y}, {p.z}⟩"
def KK : Skin := ofHull 5 4
#eval IO.println s!"REAL [{String.intercalate ", " (KK.real.map showPt)}]"
#eval IO.println s!"COIN [{String.intercalate ", " (KK.coin.map showPt)}]"
#eval IO.println s!"N {(List.range KK.A).map fun i => let L := (nbrs (KK.cell i)).map (fun q => KK.mt (KK.red q)); (L.flatMap (·.1), L.flatMap (·.2))}"
#eval IO.println s!"C {(List.range KK.A).map fun i => (KK.cell i).isCell}"
