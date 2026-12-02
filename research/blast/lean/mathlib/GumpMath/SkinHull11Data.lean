/-
Certificate data for `ofHull 1 1` (the skin of 1 real layer under the face of the hull of radius 1; coins of bias 21/50; killed when the
3 cells of the face are dead), written by `python3 research/blast/lean/skin_cert.py hull 1 1` (do not edit by hand).
Checked in the kernel by `GumpMath/SkinHull11.lean`; nothing here is trusted.
-/
import GumpMath.SkinChain

set_option maxRecDepth 100000

namespace Gump.Skin.Hull11Data
open Gump.Dice

/-- is real cell i a cell of the lattice -/
def C : List Bool := [true, true, true]

/-- the real and coin indices matched by each real cell's own representative -/
def S : List (List ℕ × List ℕ) := [([0], []), ([1], []), ([2], [])]

/-- the real and coin indices matched by the representatives of each real cell's twelve neighbours -/
def T : List (List (List ℕ × List ℕ)) := [[([], []), ([], []), ([], []), ([], []), ([], []), ([], []), ([2], []), ([], [0]), ([], []), ([], []), ([1], []), ([], [1])], [([], []), ([], []), ([], []), ([], []), ([], []), ([], []), ([2], []), ([], [0]), ([], []), ([], []), ([0], []), ([], [2])], [([], []), ([], []), ([], []), ([], []), ([], []), ([], []), ([1], []), ([], [1]), ([], []), ([], []), ([0], []), ([], [2])]]

/-- the tables, with coins of bias 21/50 -/
def data : Gump.Skin.Data := ⟨21, 50, C, S, T⟩

/-- the upper vector (positive on every state with a live face cell) -/
def Vup : Tree := (.node (.node (.node (.leaf 0) (.leaf 2439561561130)) (.node (.leaf 2439561561130) (.leaf 240737562584496093658048127655044273523682231386768261404222936250849))) (.node (.node (.leaf 2439561561130) (.leaf 240737562584496093658048127655044273523682231386768261404222936250849)) (.node (.leaf 240737562584496093658048127655044273523682231386768261404222936250849) (.leaf 1464481981544502883998845523410771057988662587254514072914276095080216))))

/-- the lower vector -/
def Vlo : Tree := (.node (.node (.node (.leaf 0) (.leaf 0)) (.node (.leaf 0) (.leaf 240737562584496093658048127655044273523682231386768261404222936250849))) (.node (.node (.leaf 0) (.leaf 240737562584496093658048127655044273523682231386768261404222936250849)) (.node (.leaf 240737562584496093658048127655044273523682231386768261404222936250849) (.leaf 1464481981544502883998845523410771057988662587254514072914276095080216))))

def Lup : ℕ := 4507005050804512387
def Mup : ℕ := 10000000000000000000
def Llo : ℕ := 4507005050804512386
def Mlo : ℕ := 10000000000000000000
def vmin : ℕ := 2439561561130

/-- the vector of the survival bound -/
def Vs : Tree := (.node (.node (.node (.leaf 0) (.leaf 2290649224533)) (.node (.leaf 2290649224533) (.leaf 16135998635506))) (.node (.node (.leaf 2290649224533) (.leaf 16135998635506)) (.node (.leaf 16135998635506) (.leaf 80211167893387))))

def Ls : ℕ := 48
def Ms : ℕ := 100
def smin : ℕ := 2290649224533
def smax : ℕ := 80211167893387
def wmax : ℕ := 1464481981544502883998845523410771057988662587254514072914276095080216
def wx : ℕ := 1464481981544502883998845523410771057988662587254514072914276095080216

end Gump.Skin.Hull11Data
