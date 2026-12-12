import Lean
import Phase3_0183.GenesisDRPCountBridge
import Phase3_0183.GenesisDRPRecordBridge
import Phase3_0183.GenesisDRPSerialCounter
import Phase3_0183.GenesisDRPStationaryPort
import Phase3_0183.GenesisDRPTwoChannel
import Phase3_0183.GenesisRationalQuotientStability

open Lean Elab Command in

run_cmd do
  let guardModules : List Lean.Name := [`Phase3_0183.GenesisDRPCountBridge, `Phase3_0183.GenesisDRPRecordBridge, `Phase3_0183.GenesisDRPSerialCounter, `Phase3_0183.GenesisDRPStationaryPort, `Phase3_0183.GenesisDRPTwoChannel, `Phase3_0183.GenesisRationalQuotientStability]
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
  let targetNames : List Lean.Name := [`LocalStar.Rootless.ffDRPCountInputSum, `LocalStar.Rootless.ffDRPCountTrain, `LocalStar.Rootless.ffDRPRoutedPair, `LocalStar.Rootless.ffDRPSerialCount, `LocalStar.Rootless.ffDRPSerialEventSum, `LocalStar.Rootless.ffDRPSerialInputSum, `LocalStar.Rootless.ffDRPSerialLabel, `LocalStar.Rootless.ffDRPSerialRun, `LocalStar.Rootless.ffDRPSerialStep, `LocalStar.Rootless.ffDRPUnitCount, `LocalStar.Rootless.ffDRPUnitDrain, `LocalStar.Rootless.ff_drp_autonomous_round, `LocalStar.Rootless.ff_drp_bank_advance, `LocalStar.Rootless.ff_drp_bank_channel_sum, `LocalStar.Rootless.ff_drp_bank_energy, `LocalStar.Rootless.ff_drp_bank_fixed, `LocalStar.Rootless.ff_drp_bank_shift, `LocalStar.Rootless.ff_drp_binary_ternary_coeffs, `LocalStar.Rootless.ff_drp_count_train_balance, `LocalStar.Rootless.ff_drp_count_train_bracket, `LocalStar.Rootless.ff_drp_fixed_readout, `LocalStar.Rootless.ff_drp_inlet_transport, `LocalStar.Rootless.ff_drp_port_step, `LocalStar.Rootless.ff_drp_record_packet_energy, `LocalStar.Rootless.ff_drp_route_record_add, `LocalStar.Rootless.ff_drp_route_record_scale, `LocalStar.Rootless.ff_drp_routed_pair_cuts, `LocalStar.Rootless.ff_drp_routed_pair_energies, `LocalStar.Rootless.ff_drp_run_train, `LocalStar.Rootless.ff_drp_run_two_positive_channels, `LocalStar.Rootless.ff_drp_same_local_initial, `LocalStar.Rootless.ff_drp_serial_count_cast, `LocalStar.Rootless.ff_drp_serial_run_balance, `LocalStar.Rootless.ff_drp_serial_run_bound, `LocalStar.Rootless.ff_drp_serial_step_balance, `LocalStar.Rootless.ff_drp_serial_step_bound, `LocalStar.Rootless.ff_drp_terminal_bank_extracted, `LocalStar.Rootless.ff_drp_train_advance, `LocalStar.Rootless.ff_drp_train_at_mouth, `LocalStar.Rootless.ff_drp_two_channel_complete, `LocalStar.Rootless.ff_drp_unit_count_spec, `LocalStar.Rootless.ff_drp_unit_drain_spec, `LocalStar.Rootless.ff_r249_quotient_five_twelfths, `LocalStar.Rootless.ffqSevenTwelfths, `LocalStar.Rootless.ffq_E1_difference, `LocalStar.Rootless.ffq_E1_project, `LocalStar.Rootless.ffq_angle_project, `LocalStar.Rootless.ffq_cancel, `LocalStar.Rootless.ffq_energy_le_of_selfAdjoint_idem, `LocalStar.Rootless.ffq_le_of_nonneg, `LocalStar.Rootless.ffq_nonneg_add, `LocalStar.Rootless.ffq_nonneg_mul, `LocalStar.Rootless.ffq_nonneg_of_le, `LocalStar.Rootless.ffq_one_add_pos, `LocalStar.Rootless.ffq_pair_idem, `LocalStar.Rootless.ffq_quotient_bound_core, `LocalStar.Rootless.ffq_r249_lambda_le_third, `LocalStar.Rootless.ffq_scalar, `LocalStar.Rootless.ffq_seven_twelfths_pos, `LocalStar.Rootless.ffq_third_le_sq]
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
