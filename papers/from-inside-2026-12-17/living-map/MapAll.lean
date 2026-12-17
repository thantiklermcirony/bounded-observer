import InsideKernel
import FromInside

/-! Writes `theorems.tsv`: every fact and definition of the two libraries, with what its statement and its proof use.
Run it in `formal/`: `lake env lean ../living-map/MapAll.lean`. The file lands in the folder where it is run. -/

open Lean Meta Elab Command

def headOf (e : Expr) : MetaM String :=
  forallTelescope e fun xs b => do
    match b.consumeMData.getAppFn with
    | .const n _ => return s!"{n}|{xs.size}"
    | _ => return s!"other|{xs.size}"

run_cmd liftTermElabM do
  let env ← getEnv
  let mine := fun (n : Name) => (`InsideKernel).isPrefixOf n
  let mut out : Array String := #[]
  for i in [0:env.header.moduleNames.size] do
    let m := env.header.moduleNames[i]!
    if mine m || (`FromInside).isPrefixOf m then
      for n in env.header.moduleData[i]!.constNames do
        if mine n && !n.isInternal then
          if let some c := env.find? n then
            let kind := match c with
              | ConstantInfo.thmInfo _ => "theorem" | ConstantInfo.defnInfo _ => "def" | ConstantInfo.inductInfo _ => "type"
              | ConstantInfo.ctorInfo _ => "ctor" | ConstantInfo.recInfo _ => "rec" | _ => "other"
            let inType := (Expr.getUsedConstants c.type).filter mine
            let inProof := match c.value? (allowOpaque := true) with
              | some v => (Expr.getUsedConstants v).filter mine
              | none => #[]
            let h ← if kind == "theorem" then headOf c.type else pure "-|0"
            let all := (inType ++ inProof).toList.eraseDups
            out := out.push (String.intercalate "\t" [toString n, kind, (toString m).replace "FromInside." "", h, String.intercalate "," (all.map toString), String.intercalate "," (inType.toList.eraseDups.map toString)])
  IO.FS.writeFile "theorems.tsv" (String.intercalate "\n" out.toList)
  logInfo m!"{out.size} constants"