/- ref-rowlife: Lean evaluates the definitions of RowLifeDef / RowLifeKagome (lists, red, next tables). -/
import GumpMath.RowLifeKagome
open Gump Gump.Skin Gump.RowLife Gump.RowLife.Row
def showPt (p : Pt) : String := s!"{p.x},{p.y},{p.z}"
def showL (l : List Pt) : String := String.intercalate ";" (l.map showPt)
def fullTab (K : Skin) : String := String.intercalate "|" ((List.range (2 ^ K.A)).map fun x => String.intercalate " " ((List.range (2 ^ K.M)).map fun w => toString (K.next x w)))
-- the 12 neighbours of each real cell, as seen through red (to compare with the oracle's offsets)
def nbrTab (K : Skin) : String := String.intercalate "|" ((List.range K.A).map fun i => showL ((nbrs (K.cell i)).map K.red))
#eval IO.println s!"LINE 1 REAL {showL (line 1).real} COIN {showL (line 1).coin} NBR {nbrTab (line 1)}"
#eval IO.println s!"LINE 2 REAL {showL (line 2).real} COIN {showL (line 2).coin} NBR {nbrTab (line 2)}"
#eval IO.println s!"LINE 3 REAL {showL (line 3).real} COIN {showL (line 3).coin} NBR {nbrTab (line 3)}"
#eval IO.println s!"LINE 4 REAL {showL (line 4).real} COIN {showL (line 4).coin} NBR {nbrTab (line 4)}"
#eval IO.println s!"LINE 5 REAL {showL (line 5).real} COIN {showL (line 5).coin} NBR {nbrTab (line 5)}"
#eval IO.println s!"LINE 6 REAL {showL (line 6).real} COIN {showL (line 6).coin} NBR {nbrTab (line 6)}"
#eval IO.println s!"ROW 1 REAL {showL (row 1).real} COIN {showL (row 1).coin} NBR {nbrTab (row 1)}"
#eval IO.println s!"ROW 2 REAL {showL (row 2).real} COIN {showL (row 2).coin} NBR {nbrTab (row 2)}"
#eval IO.println s!"ROW 3 REAL {showL (row 3).real} COIN {showL (row 3).coin} NBR {nbrTab (row 3)}"
#eval IO.println s!"ROW 4 REAL {showL (row 4).real} COIN {showL (row 4).coin} NBR {nbrTab (row 4)}"
#eval IO.println s!"BIAS {(List.range 15).map (bias 1 2)} BIASR {(List.range 15).map (biasR 1 2)}"
#eval IO.println s!"FULL line 1 {fullTab (line 1)}"
#eval IO.println s!"FULL line 2 {fullTab (line 2)}"
#eval IO.println s!"FULL line 3 {fullTab (line 3)}"
#eval IO.println s!"FULL row 1 {fullTab (row 1)}"
#eval IO.println s!"FULL row 2 {fullTab (row 2)}"
