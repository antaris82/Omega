import Lean
import Phase3_0179.GenesisPrimitivePhaseProbe
import Phase3_0180.GenesisPrimitivePhaseProbeFixed
open Lean in
#eval show CoreM Unit from do
  let env <- getEnv
  let a := (env.header.moduleData[(env.getModuleIdx? `Phase3_0179.GenesisPrimitivePhaseProbe).get!.toNat]!).constNames
  let b := (env.header.moduleData[(env.getModuleIdx? `Phase3_0180.GenesisPrimitivePhaseProbeFixed).get!.toNat]!).constNames
  let pubA := a.filter (fun n => !n.isInternal && (`LocalStar.Rootless).isPrefixOf n)
  IO.println s!"{pubA.toList}"
  IO.println s!"{(b.filter (fun n => !n.isInternal)).toList}"
