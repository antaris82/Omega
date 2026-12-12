import Lean
import Phase3_0184.GenesisDRPBatchCount
import Phase3_0184.GenesisDRPSharpPackets
import Phase3_0184.GenesisDRPProtectedBridge
import Phase3_0184.GenesisDRPStationaryMoments
import Phase3_0184.GenesisDRPProtectedTrain

open Lean Elab Command in

run_cmd do
  let guardModules : List Lean.Name := [`Phase3_0184.GenesisDRPBatchCount, `Phase3_0184.GenesisDRPSharpPackets, `Phase3_0184.GenesisDRPProtectedBridge, `Phase3_0184.GenesisDRPStationaryMoments, `Phase3_0184.GenesisDRPProtectedTrain]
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
  let targetNames : List Lean.Name := [`LocalStar.Rootless.ffDRPBatchCount, `LocalStar.Rootless.ff_drp_batch_count_balance, `LocalStar.Rootless.ff_drp_batch_count_bracket, `LocalStar.Rootless.ff_drp_original_step_fixes_register_sector, `LocalStar.Rootless.ff_drp_original_step_fixes_register_mode, `LocalStar.Rootless.ff_drp_exact_register_write, `LocalStar.Rootless.ff_drp_register_advance, `LocalStar.Rootless.ff_drp_fixed_register_reads, `LocalStar.Rootless.ff_drp_write_leaves_older_packets, `LocalStar.Rootless.ff_drp_protected_first_write, `LocalStar.Rootless.ff_drp_protected_retains, `LocalStar.Rootless.ff_drp_protected_round_add, `LocalStar.Rootless.ff_drp_protected_write_with_old_record, `LocalStar.Rootless.ff_drp_protected_fixed_energy, `LocalStar.Rootless.ff_drp_register_advance_preserves_cut, `LocalStar.Rootless.ff_drp_protected_iterate, `LocalStar.Rootless.ff_drp_forever_fixed_energy, `LocalStar.Rootless.ffDRPStoredTrain, `LocalStar.Rootless.ff_drp_protected_train_advance, `LocalStar.Rootless.ff_drp_protected_train_write, `LocalStar.Rootless.ff_drp_register_energy_origin_ambiguous, `LocalStar.Rootless.ff_drp_packet_gram, `LocalStar.Rootless.ff_drp_sharp_idempotent, `LocalStar.Rootless.ff_drp_sharp_annihilates_other, `LocalStar.Rootless.ff_drp_sharp_exact, `LocalStar.Rootless.ff_drp_packet_advances, `LocalStar.Rootless.ff_drp_sharp_transport, `LocalStar.Rootless.ff_drp_packet_passes_actual_cell, `LocalStar.Rootless.ff_drp_packets_disjoint, `LocalStar.Rootless.ff_drp_sharp_self_adjoint, `LocalStar.Rootless.ff_drp_sharp_two_tone, `LocalStar.Rootless.ff_drp_pair_is_actual_bank, `LocalStar.Rootless.ff_drp_sharp_bank_energies, `LocalStar.Rootless.ff_drp_minus_is_swap_defect, `LocalStar.Rootless.ff_drp_sharp_pairing_origin, `LocalStar.Rootless.ff_drp_sharp_actual_covariance, `LocalStar.Rootless.ff_drp_port_polarized_balance, `LocalStar.Rootless.ff_drp_cross_balance, `LocalStar.Rootless.ff_drp_shifted_drive, `LocalStar.Rootless.ff_drp_process_realized, `LocalStar.Rootless.ff_drp_lag_concat, `LocalStar.Rootless.ff_drp_square_concat, `LocalStar.Rootless.ff_drp_joint_packet_records_both]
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
