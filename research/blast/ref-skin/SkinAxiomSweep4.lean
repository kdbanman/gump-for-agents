/-
ref-skin: final axiom sweep over every constant of all 31 `GumpMath/Skin*.lean` modules (successor's included).
For each constant: its kind, and the axioms `Lean.collectAxioms` finds. Reports declared axioms, opaques,
unsafe/partial definitions, `implemented_by`/`extern`, and any constant whose axioms go beyond propext,
Classical.choice, Quot.sound. Also resolves every name of `AxiomsSkin.lean` / `statements_skin.json`.

  cd research/blast/lean/mathlib && lake env lean /home/user/gump-for-agents/research/blast/ref-skin/SkinAxiomSweep4.lean
-/
import Lean
import GumpMath.SkinChain
import GumpMath.SkinCorner
import GumpMath.SkinDeaf
import GumpMath.SkinDeafB
import GumpMath.SkinDef
import GumpMath.SkinDepth
import GumpMath.SkinDepthSmall
import GumpMath.SkinDice
import GumpMath.SkinDiceAll
import GumpMath.SkinFaces
import GumpMath.SkinGeom
import GumpMath.SkinHull11
import GumpMath.SkinHull11Data
import GumpMath.SkinHullFrozen
import GumpMath.SkinKill
import GumpMath.SkinKillCert
import GumpMath.SkinMarg
import GumpMath.SkinMarg2
import GumpMath.SkinMarg2More
import GumpMath.SkinRate
import GumpMath.SkinTorus1011
import GumpMath.SkinTorus1011Data
import GumpMath.SkinTorus1012
import GumpMath.SkinTorus1012Data
import GumpMath.SkinTorus1013
import GumpMath.SkinTorus1013Data
import GumpMath.SkinTorus1014Fw
import GumpMath.SkinTorus1014FwData
import GumpMath.SkinTorus1014FwUnique
import GumpMath.SkinUnique
import GumpMath.SkinUniqueSmall

open Lean Elab Command

def skinSweep : CommandElabM Unit := do
  let env ← getEnv
  let mods := env.header.moduleNames
  let std : List Name := [``propext, ``Classical.choice, ``Quot.sound]
  let mut nThm : Nat := 0
  let mut nDef : Nat := 0
  let mut nOther : Nat := 0
  let mut bad : Array String := #[]
  let mut seen : Std.HashMap String Nat := {}
  let mut perMod : Std.HashMap String Nat := {}
  let mut names : Array String := #[]
  for (n, ci) in env.constants.map₁.toList do
    let some idx := env.getModuleIdxFor? n | continue
    let m := mods[idx.toNat]!
    unless m.toString.startsWith "GumpMath.Skin" do continue
    names := names.push s!"{n}"
    perMod := perMod.insert m.toString (perMod.getD m.toString (0 : Nat) + 1)
    match ci with
    | .thmInfo _ => nThm := nThm + 1
    | .defnInfo d =>
        nDef := nDef + 1
        if d.safety != .safe then bad := bad.push s!"UNSAFE/PARTIAL DEF: {n} in {m}"
    | .axiomInfo _ => bad := bad.push s!"AXIOM DECLARED: {n} in {m}"
    | .opaqueInfo _ => bad := bad.push s!"OPAQUE: {n} in {m}"
    | _ => nOther := nOther + 1
    if (Compiler.getImplementedBy? env n).isSome then bad := bad.push s!"IMPLEMENTED_BY: {n}"
    if isExtern env n then bad := bad.push s!"EXTERN: {n}"
    let axs ← liftCoreM <| Lean.collectAxioms n
    let key := toString (axs.qsort Name.lt |>.toList)
    seen := seen.insert key (seen.getD key (0 : Nat) + 1)
    for a in axs do
      unless std.contains a do
        bad := bad.push s!"{n} ({m}) depends on {a}"
  logInfo m!"Skin modules: {perMod.toList}"
  logInfo m!"{nThm} theorems, {nDef} definitions, {nOther} other constants; axiom sets seen: {seen.toList}"
  for b in bad do logInfo m!"{b}"
  IO.FS.writeFile "/home/user/gump-for-agents/research/blast/ref-skin/skin_names4.txt" (String.intercalate "\n" (names.qsort (· < ·)).toList ++ "\n")
  logInfo m!"{bad.size} findings (declared axioms, opaques, unsafe, implemented_by, extern, nonstandard axioms)"

#eval skinSweep