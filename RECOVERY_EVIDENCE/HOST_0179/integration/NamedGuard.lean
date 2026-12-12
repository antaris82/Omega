import Lean
import Phase3_0178.GenesisCellObservability
import Phase3_0178.GenesisMixedRecord
import Phase3_0178.GenesisOutletHistoryRank
import Phase3_0178.GenesisRecordAperture

open Lean Elab Command in

run_cmd do
  let guardModules : List Lean.Name := [`Phase3_0178.GenesisCellObservability, `Phase3_0178.GenesisMixedRecord, `Phase3_0178.GenesisOutletHistoryRank, `Phase3_0178.GenesisRecordAperture]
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
  let targetNames : List Lean.Name := [`LocalStar.Rootless.ffFourArmRecordSite, `LocalStar.Rootless.ff_cell_complement_word, `LocalStar.Rootless.ff_cell_cross_intertwine, `LocalStar.Rootless.ff_cell_dark_full_orbit, `LocalStar.Rootless.ff_cell_dark_no_fresh_emission, `LocalStar.Rootless.ff_cell_dark_projected_orbit, `LocalStar.Rootless.ff_cell_dark_two_cycle, `LocalStar.Rootless.ff_cell_nested_complement_idem, `LocalStar.Rootless.ff_four_arm_emission_independent, `LocalStar.Rootless.ff_four_arm_permanent_energy_labels, `LocalStar.Rootless.ff_lateral_age_read_exact, `LocalStar.Rootless.ff_lateral_two_age_data, `LocalStar.Rootless.ff_outlet_core_eta_eigen, `LocalStar.Rootless.ff_outlet_core_selfAdjoint, `LocalStar.Rootless.ff_outlet_entire_exterior_history_same, `LocalStar.Rootless.ff_outlet_fresh_history_rank_one, `LocalStar.Rootless.ff_outlet_history_core_iteration, `LocalStar.Rootless.ff_outlet_input_eigenfunctional, `LocalStar.Rootless.ff_outlet_reduced_history_amplitude, `LocalStar.Rootless.ff_paired_fixed_readout_values, `LocalStar.Rootless.ff_paired_output_ranges_invariant, `LocalStar.Rootless.ff_record_age_mode, `LocalStar.Rootless.ff_record_aperture_after_exit, `LocalStar.Rootless.ff_record_aperture_before_exit, `LocalStar.Rootless.ff_record_aperture_cuts_nested, `LocalStar.Rootless.ff_record_aperture_energy_after, `LocalStar.Rootless.ff_record_aperture_energy_before, `LocalStar.Rootless.ff_record_aperture_idempotent, `LocalStar.Rootless.ff_record_aperture_selfAdjoint, `LocalStar.Rootless.ff_record_binary_ternary_angle, `LocalStar.Rootless.ff_record_foreign_angle_mode, `LocalStar.Rootless.ff_record_foreign_shadow_transport_fixed, `LocalStar.Rootless.ff_record_foreign_tail_fixed, `LocalStar.Rootless.ff_record_foreign_transverse_dark, `LocalStar.Rootless.ff_record_foreign_transverse_energy, `LocalStar.Rootless.ff_record_mixed_all_age_exterior, `LocalStar.Rootless.ff_record_mixed_all_age_exterior_energy, `LocalStar.Rootless.ff_record_mixed_first_regional_energy, `LocalStar.Rootless.ff_record_mixed_global_energy, `LocalStar.Rootless.ff_record_mixed_mouth_decomposition, `LocalStar.Rootless.ff_record_mixed_passes_tail, `LocalStar.Rootless.ff_record_mixed_regional_balance, `LocalStar.Rootless.ff_record_mixed_shadow_decomposition, `LocalStar.Rootless.ff_record_mixed_tail_whole_orbit, `LocalStar.Rootless.ff_record_single_mode_dark_elsewhere, `LocalStar.Rootless.ff_record_tail_before_age_dark, `LocalStar.Rootless.ff_record_tail_contains_age, `LocalStar.Rootless.ff_record_tail_fixed_state_small, `LocalStar.Rootless.ff_record_tail_moving_state_full, `LocalStar.Rootless.ff_record_two_cell_window_late_echo]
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
