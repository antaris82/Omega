import Lean
import Phase3_0176.GenesisOutletIteration
import Phase3_0176.GenesisPersistentPhaseAccess
import Phase3_0176.GenesisPersistentPhaseReadout
import Phase3_0176.GenesisPhaseStationarity
import Phase3_0176.GenesisResponseRankFrontier

open Lean Elab Command in

run_cmd do
  let guardModules : List Lean.Name := [`Phase3_0176.GenesisOutletIteration, `Phase3_0176.GenesisPersistentPhaseAccess, `Phase3_0176.GenesisPersistentPhaseReadout, `Phase3_0176.GenesisPhaseStationarity, `Phase3_0176.GenesisResponseRankFrontier]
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
  let targetNames : List Lean.Name := [`LocalStar.Rootless.ff_frontier_actual_arity_kernels, `LocalStar.Rootless.ff_frontier_environment_angle, `LocalStar.Rootless.ff_frontier_mode_kernel, `LocalStar.Rootless.ff_frontier_period_six, `LocalStar.Rootless.ff_frontier_permanent_label_already_present, `LocalStar.Rootless.ff_frontier_same_region_no_distinct_permanent_labels, `LocalStar.Rootless.ff_frontier_senary_root_vs_deeper, `LocalStar.Rootless.ff_frontier_transport_hidden_mode, `LocalStar.Rootless.ff_frontier_transport_kernel, `LocalStar.Rootless.ff_frontier_transport_signed_information, `LocalStar.Rootless.ff_frontier_transport_step, `LocalStar.Rootless.ff_outlet_iteration_decompose, `LocalStar.Rootless.ff_outlet_iteration_energy, `LocalStar.Rootless.ff_outlet_iteration_projected, `LocalStar.Rootless.ff_outlet_iteration_tail_fixed, `LocalStar.Rootless.ff_phase_access_finite_blind, `LocalStar.Rootless.ff_phase_access_no_fixed_finite_realization, `LocalStar.Rootless.ff_phase_access_nonzero_translate_dark, `LocalStar.Rootless.ff_phase_access_packet_scalar, `LocalStar.Rootless.ff_phase_access_tail_scalar, `LocalStar.Rootless.ff_phase_access_window_exact_until, `LocalStar.Rootless.ff_phase_access_window_is_finite_effect, `LocalStar.Rootless.ff_phase_access_window_packet_exact, `LocalStar.Rootless.ff_phase_all_output_diagonal_blind, `LocalStar.Rootless.ff_phase_capture_packet, `LocalStar.Rootless.ff_phase_effect_bounded, `LocalStar.Rootless.ff_phase_effect_complete, `LocalStar.Rootless.ff_phase_effect_exact_contrast, `LocalStar.Rootless.ff_phase_effect_formula, `LocalStar.Rootless.ff_phase_effect_initial_dark, `LocalStar.Rootless.ff_phase_effect_invariant_in_full_output, `LocalStar.Rootless.ff_phase_effect_nonnegative, `LocalStar.Rootless.ff_phase_effect_persistent, `LocalStar.Rootless.ff_phase_flat_boundary, `LocalStar.Rootless.ff_phase_flat_defect_energy, `LocalStar.Rootless.ff_phase_flat_energy, `LocalStar.Rootless.ff_phase_full_and_no_return, `LocalStar.Rootless.ff_phase_input_dark, `LocalStar.Rootless.ff_phase_input_energy, `LocalStar.Rootless.ff_phase_lag_after_capture, `LocalStar.Rootless.ff_phase_single_step_soft_packets, `LocalStar.Rootless.ff_stationarity_capture_step, `LocalStar.Rootless.ff_stationarity_cross_age, `LocalStar.Rootless.ff_stationarity_flat_defect_effect, `LocalStar.Rootless.ff_stationarity_flat_effect_balance, `LocalStar.Rootless.ff_stationarity_flat_fixed, `LocalStar.Rootless.ff_stationarity_inlet_pullback, `LocalStar.Rootless.ff_stationarity_no_sharp_cut]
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
