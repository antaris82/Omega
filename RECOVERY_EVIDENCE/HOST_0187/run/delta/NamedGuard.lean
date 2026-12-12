import Lean
import Phase3_0187.GenesisDRPPortInverse
import Phase3_0187.GenesisDRPStepLemmas
import Phase3_0187.GenesisDRPSourceCalibration
import Phase3_0187.GenesisDRPBeforeRead

open Lean Elab Command in

run_cmd do
  let guardModules : List Lean.Name := [`Phase3_0187.GenesisDRPPortInverse, `Phase3_0187.GenesisDRPStepLemmas, `Phase3_0187.GenesisDRPSourceCalibration, `Phase3_0187.GenesisDRPBeforeRead]
  let localMode : Bool := false
  let env ← getEnv
  let allowed : List Name := [``propext, ``Quot.sound]
  let mut bad : Array String := #[]
  let mut n : Nat := 0
  let mut seen : List Name := []
  for (c, ci) in env.constants.toList do
    let isLocal := (env.getModuleIdxFor? c).isNone
    let m : Lean.Name := match env.getModuleIdxFor? c with
      | some idx => (env.header.moduleNames[idx.toNat]?).getD Lean.Name.anonymous
      | none => `_local
    if isLocal then
      if !localMode || c.isInternal then continue
    else if !(guardModules.contains m) then continue
    n := n + 1
    if !seen.contains m then seen := m :: seen
    if ci.type.hasSorry then bad := bad.push s!"{c}: sorry in type"
    match ci.value? (allowOpaque := true) with
    | some v => if v.hasSorry then bad := bad.push s!"{c}: sorry in value"
    | none => pure ()
    match ci with
    | .axiomInfo _ => bad := bad.push s!"{c}: axiom declaration"
    | .opaqueInfo _ => bad := bad.push s!"{c}: opaque declaration"
    | _ => pure ()
    if ci.isUnsafe then bad := bad.push s!"{c}: unsafe"
    if (Compiler.implementedByAttr.getParam? env c).isSome then bad := bad.push s!"{c}: implemented_by"
    let axs ← liftCoreM (collectAxioms c)
    for a in axs do
      if !allowed.contains a then bad := bad.push s!"{c}: forbidden axiom {a}"
  for m in guardModules do
    if !seen.contains m then bad := bad.push s!"module without constants: {m}"
  if localMode && !seen.contains `_local then bad := bad.push "no local constants"
  let targetNames : List Lean.Name := [`LocalStar.Rootless.ff_drp_before_read_bank, `LocalStar.Rootless.ff_drp_before_read_front, `LocalStar.Rootless.ff_drp_before_read_cross_write, `LocalStar.Rootless.ff_drp_box_read_pair, `LocalStar.Rootless.ff_drp_box_single_even_blind, `LocalStar.Rootless.ff_drp_box_common_gate_reads, `LocalStar.Rootless.ff_drp_box_no_local_factor, `LocalStar.Rootless.ff_drp_box_orthogonal_split, `LocalStar.Rootless.ff_drp_before_read_register_dark, `LocalStar.Rootless.ff_drp_box_full_gate, `LocalStar.Rootless.ff_drp_box_full_gate_energies, `LocalStar.Rootless.ff_drp_port_inverse_backward, `LocalStar.Rootless.ff_drp_port_inverse_forward, `LocalStar.Rootless.ff_drp_source_enters_mouth, `LocalStar.Rootless.ff_drp_calibrated_recurrence, `LocalStar.Rootless.ff_drp_source_calibrated_vectors, `LocalStar.Rootless.ff_drp_source_calibrated_register_energy, `LocalStar.Rootless.ff_drp_source_initial_register_dark, `LocalStar.Rootless.ff_drp_source_effect_complete, `LocalStar.Rootless.ff_drp_source_span, `LocalStar.Rootless.ff_drp_source_basis_orthogonal, `LocalStar.Rootless.ff_drp_run_zero, `LocalStar.Rootless.ff_drp_run_succ, `LocalStar.Rootless.ff_drp_run_cons, `LocalStar.Rootless.ff_drp_repeat_cons, `LocalStar.Rootless.ff_drp_load_power_zero, `LocalStar.Rootless.ff_drp_load_power_succ, `LocalStar.Rootless.ff_drp_load_mouth_zero, `LocalStar.Rootless.ff_drp_load_mouth_succ]
  for c in targetNames do
    match env.find? c with
    | none => bad := bad.push s!"{c}: target constant missing"
    | some ci =>
      if ci.type.hasSorry then bad := bad.push s!"{c}: sorry in type (name lookup)"
      match ci.value? (allowOpaque := true) with
      | some v => if v.hasSorry then bad := bad.push s!"{c}: sorry in value (name lookup)"
      | none => pure ()
      let axs ← liftCoreM (collectAxioms c)
      for a in axs do
        if !allowed.contains a then bad := bad.push s!"{c}: forbidden axiom {a} (name lookup)"
  if bad.isEmpty then Lean.logInfo m!"HOST GUARD PASS: {n} enumerated constants, {targetNames.length} named targets"
  else throwError m!"HOST GUARD FAIL ({bad.size}): {bad.toList.take 20}"
