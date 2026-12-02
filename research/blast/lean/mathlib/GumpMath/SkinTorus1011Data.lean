/-
Certificate data for `ofTorus 1 0 1 1` (the skin of 1 real layer under the wrapped face (1,0),(0,1); coins of bias 21/50; killed when the
3 cells of the face are dead), written by `python3 research/blast/lean/skin_cert.py torus 1 0 1 1` (do not edit by hand).
Checked in the kernel by `GumpMath/SkinTorus1011.lean`; nothing here is trusted.
-/
import GumpMath.SkinChain

set_option maxRecDepth 100000

namespace Gump.Skin.Torus1011Data
open Gump.Dice

/-- is real cell i a cell of the lattice -/
def C : List Bool := [true, true, true]

/-- the real and coin indices matched by each real cell's own representative -/
def S : List (List ℕ × List ℕ) := [([0], []), ([1], []), ([2], [])]

/-- the real and coin indices matched by the representatives of each real cell's twelve neighbours -/
def T : List (List (List ℕ × List ℕ)) := [[([], []), ([0], []), ([0], []), ([], [3]), ([], []), ([1], []), ([1], []), ([], [1]), ([], []), ([2], []), ([2], []), ([], [2])], [([], []), ([1], []), ([1], []), ([], [4]), ([], []), ([0], []), ([0], []), ([], [0]), ([], []), ([2], []), ([2], []), ([], [2])], [([], []), ([2], []), ([2], []), ([], [5]), ([], []), ([0], []), ([0], []), ([], [0]), ([], []), ([1], []), ([1], []), ([], [1])]]

/-- the tables, with coins of bias 21/50 -/
def data : Gump.Skin.Data := ⟨21, 50, C, S, T⟩

/-- the upper vector (positive on every state with a live face cell) -/
def Vup : Tree := (.node (.node (.node (.leaf 0) (.leaf 1603410873510120047849086450243006666239524458487637707290281241757675)) (.node (.leaf 1603410873510120047849081904568329156307755392989048173375161297288915) (.leaf 1249147368921663593050390339505423548913199550957198379445213884169926))) (.node (.node (.leaf 1603410873510120047849081904568329156307755392989048173375161297288915) (.leaf 1249147368921663593050390339505423548913199550957198379445213884169926)) (.node (.leaf 1249147368921663593050390339505423548913199550957198379445213884169926) (.leaf 1839621614462))))

/-- the lower vector -/
def Vlo : Tree := (.node (.node (.node (.leaf 0) (.leaf 1603410873510120047849086450243006666239524458487637707290281241757675)) (.node (.leaf 1603410873510120047849081904568329156307755392989048173375161297288915) (.leaf 1249147368921663593050390339505423548913199550957198379445213884169926))) (.node (.node (.leaf 1603410873510120047849081904568329156307755392989048173375161297288915) (.leaf 1249147368921663593050390339505423548913199550957198379445213884169926)) (.node (.leaf 1249147368921663593050390339505423548913199550957198379445213884169926) (.leaf 0))))

def Lup : ℕ := 5976835774988624413
def Mup : ℕ := 10000000000000000000
def Llo : ℕ := 5976835774988624412
def Mlo : ℕ := 10000000000000000000
def vmin : ℕ := 1839621614462

/-- the vector of the survival bound -/
def Vs : Tree := (.node (.node (.node (.leaf 0) (.leaf 79418614122383)) (.node (.leaf 79418614122383) (.leaf 62895419549636))) (.node (.node (.leaf 79418614122383) (.leaf 62895419549636)) (.node (.leaf 62895419549636) (.leaf 1773405851252))))

def Ls : ℕ := 62
def Ms : ℕ := 100
def smin : ℕ := 1773405851252
def smax : ℕ := 79418614122383
def wmax : ℕ := 1603410873510120047849086450243006666239524458487637707290281241757675
def wx : ℕ := 1603410873510120047849086450243006666239524458487637707290281241757675

end Gump.Skin.Torus1011Data
