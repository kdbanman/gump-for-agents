/-
ref-rowlife: axiom sweep over every constant of the 18 `GumpMath/RowLife*.lean` modules, and over the modules of
their import closure that are not Mathlib (`SkinDef`, `SkinChain`, `Chain*`, `Dice*`, `Gump.*`).
For each constant: its kind, and the axioms `Lean.collectAxioms` finds. Reports declared axioms, opaques,
unsafe/partial definitions, `implemented_by`/`extern`, and any constant whose axioms go beyond propext,
Classical.choice, Quot.sound. Writes the RowLife constant names to rowlife_names.txt.

  cd research/blast/lean/mathlib && lake env lean /home/user/gump-for-agents/research/blast/ref-rowlife/RowAxiomSweep.lean
-/
import Lean
import GumpMath.RowLifeSharp
import GumpMath.RowLifeKagomeQSD
import GumpMath.RowLifeCert
import GumpMath.RowLifeCor
import GumpMath.RowLifeUnique
import GumpMath.RowLifeKagomeUnique
import GumpMath.RowLifePeriodic
import GumpMath.RowLifeET
import GumpMath.RowLifeOSP

open Lean Elab Command

def rowSweep (pfx : String) (out : Option String) : CommandElabM Unit := do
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
    unless m.toString.startsWith pfx do continue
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
  logInfo m!"prefix {pfx}: modules {perMod.toList}"
  logInfo m!"{nThm} theorems, {nDef} definitions, {nOther} other constants; axiom sets seen: {seen.toList}"
  for b in bad do logInfo m!"{b}"
  if let some f := out then
    IO.FS.writeFile f (String.intercalate "\n" (names.qsort (· < ·)).toList ++ "\n")
  logInfo m!"{bad.size} findings (declared axioms, opaques, unsafe, implemented_by, extern, nonstandard axioms)"

#eval rowSweep "GumpMath.RowLife" (some "/home/user/gump-for-agents/research/blast/ref-rowlife/rowlife_names.txt")
#eval rowSweep "GumpMath.Skin" none
#eval rowSweep "GumpMath.Chain" none
#eval rowSweep "GumpMath.Dice" none
#eval rowSweep "Gump." none
