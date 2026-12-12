import Lean
import Phase3_0186.GenesisDRPBankNoDrain
import Phase3_0186.GenesisDRPCorrelatedFeed
import Phase3_0186.GenesisDRPFivePulse
import Phase3_0186.GenesisDRPNightSupport
import Phase3_0186.GenesisDRPOrthogonalSource
import Phase3_0186.GenesisDRPPrimitiveRecurrence
import Phase3_0186.GenesisDRPProtectedBurst
import Phase3_0186.GenesisDRPFixedLag
import Phase3_0186.GenesisDRPPrimitiveSide
import Phase3_0186.GenesisDRPReserveTrace
import Phase3_0186.GenesisDRPFixedWindow
import Phase3_0186.GenesisDRPHomometric
import Phase3_0186.GenesisDRPTraceInversion
import Phase3_0186.GenesisDRPAccessCondition
import Phase3_0186.GenesisDRPStationaryContrast
import Phase3_0186.GenesisDRPFixedReference

open Lean Elab Command in

run_cmd do
  let guardModules : List Lean.Name := [`Phase3_0186.GenesisDRPBankNoDrain, `Phase3_0186.GenesisDRPCorrelatedFeed, `Phase3_0186.GenesisDRPFivePulse, `Phase3_0186.GenesisDRPNightSupport, `Phase3_0186.GenesisDRPOrthogonalSource, `Phase3_0186.GenesisDRPPrimitiveRecurrence, `Phase3_0186.GenesisDRPProtectedBurst, `Phase3_0186.GenesisDRPFixedLag, `Phase3_0186.GenesisDRPPrimitiveSide, `Phase3_0186.GenesisDRPReserveTrace, `Phase3_0186.GenesisDRPFixedWindow, `Phase3_0186.GenesisDRPHomometric, `Phase3_0186.GenesisDRPTraceInversion, `Phase3_0186.GenesisDRPAccessCondition, `Phase3_0186.GenesisDRPStationaryContrast, `Phase3_0186.GenesisDRPFixedReference]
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
  let targetNames : List Lean.Name := [`LocalStar.Rootless.ff_drp_trace_inverse_split, `LocalStar.Rootless.ff_drp_trace_first_difference, `LocalStar.Rootless.ff_drp_trace_first_identifies_terminal, `LocalStar.Rootless.ff_drp_access_train_dark, `LocalStar.Rootless.ff_drp_access_state_projection, `LocalStar.Rootless.ff_drp_access_inverse_projection, `LocalStar.Rootless.ff_drp_access_projected_pair_identifies_terminal, `LocalStar.Rootless.ff_drp_access_inverse_region_squared_distance, `LocalStar.Rootless.ff_drp_access_carry_append, `LocalStar.Rootless.ff_drp_access_inverse_prefix, `LocalStar.Rootless.ff_drp_access_projected_prefix, `LocalStar.Rootless.ff_drp_access_condition_at_prefix, `LocalStar.Rootless.ff_drp_access_early_to_late, `LocalStar.Rootless.ff_drp_access_energy_attenuation, `LocalStar.Rootless.ff_drp_access_binary_ternary_attenuation, `LocalStar.Rootless.ff_drp_access_global_distance_invariant, `LocalStar.Rootless.ff_drp_access_terminal_global_distance, `LocalStar.Rootless.ff_drp_access_fraction_of_global_distance, `LocalStar.Rootless.ff_drp_access_prefix_tap_identifies_terminal, `LocalStar.Rootless.ff_drp_bank_project_add, `LocalStar.Rootless.ff_drp_bank_project_selfAdjoint, `LocalStar.Rootless.ff_drp_bank_project_stored, `LocalStar.Rootless.ff_drp_bank_rounds_pair, `LocalStar.Rootless.ff_drp_bank_rounds_add, `LocalStar.Rootless.ff_drp_bank_retained_no_drain, `LocalStar.Rootless.ff_drp_bank_old_step, `LocalStar.Rootless.ff_drp_bank_old_rounds, `LocalStar.Rootless.ff_drp_bank_old_project, `LocalStar.Rootless.ff_drp_bank_old_no_drain, `LocalStar.Rootless.ff_drp_bank_older_coordinate_exact, `LocalStar.Rootless.ff_drp_bank_can_charge, `LocalStar.Rootless.ff_drp_bank_project_idem, `LocalStar.Rootless.ff_drp_bank_project_energy, `LocalStar.Rootless.ff_drp_bank_old_energy_never_decreases, `LocalStar.Rootless.ff_drp_bank_exterior_fresh_only, `LocalStar.Rootless.ff_drp_profile_step, `LocalStar.Rootless.ff_drp_profile_same_occupancy, `LocalStar.Rootless.ff_drp_profile_run, `LocalStar.Rootless.ff_drp_profile_seed_exact, `LocalStar.Rootless.ff_drp_profile_prepared_from_source, `LocalStar.Rootless.ff_drp_profile_port_readout, `LocalStar.Rootless.ff_drp_profile_cut_run, `LocalStar.Rootless.ff_drp_profile_transient_step, `LocalStar.Rootless.ff_drp_profile_transient_run, `LocalStar.Rootless.ff_drp_profile_from_empty_memory, `LocalStar.Rootless.ff_drp_profile_pure_inlet, `LocalStar.Rootless.ff_drp_profile_bank_equal_energy, `LocalStar.Rootless.ff_drp_profile_unfed_readout, `LocalStar.Rootless.ff_drp_profile_hidden_energy_ratio, `LocalStar.Rootless.ff_drp_profile_unfed_energy_ratio, `LocalStar.Rootless.ff_drp_train_pair, `LocalStar.Rootless.ff_drp_five_neutral_prefix, `LocalStar.Rootless.ff_drp_five_opposite_phase, `LocalStar.Rootless.ff_drp_train_pure_load, `LocalStar.Rootless.ff_drp_five_history, `LocalStar.Rootless.ff_drp_five_read, `LocalStar.Rootless.ff_drp_five_quiet_contrast, `LocalStar.Rootless.ff_drp_state_mouth_aperture, `LocalStar.Rootless.ff_drp_five_aperture, `LocalStar.Rootless.ff_drp_five_binary_orthogonal, `LocalStar.Rootless.ff_drp_five_binary_read, `LocalStar.Rootless.ff_drp_five_binary_apertures, `LocalStar.Rootless.ff_drp_five_packet_keeps_signed_amplitude, `LocalStar.Rootless.ff_drp_train_dark_at_outcut, `LocalStar.Rootless.ff_drp_five_binary_followup, `LocalStar.Rootless.ff_drp_lag_two_global_invariant, `LocalStar.Rootless.ff_drp_lag_two_train, `LocalStar.Rootless.ff_drp_bank_pair, `LocalStar.Rootless.ff_drp_lag_two_bank, `LocalStar.Rootless.ff_drp_fixed_tail_lag_on_state, `LocalStar.Rootless.ff_drp_lag_two_five_exact, `LocalStar.Rootless.ff_drp_fixed_tail_score_exact, `LocalStar.Rootless.ff_drp_lag_autonomous_coast, `LocalStar.Rootless.ff_drp_fixed_tail_lag_increment, `LocalStar.Rootless.ff_drp_lag_fixed_after_two_balance, `LocalStar.Rootless.ff_drp_lag_defect_coast_factor, `LocalStar.Rootless.ff_drp_reference_orbit_unit, `LocalStar.Rootless.ff_drp_reference_orbit_orthogonal, `LocalStar.Rootless.ff_drp_reference_difference_split, `LocalStar.Rootless.ff_drp_reference_sum, `LocalStar.Rootless.ff_drp_reference_sum_energy, `LocalStar.Rootless.ff_drp_reference_fixed_same_dynamics, `LocalStar.Rootless.ff_drp_reference_triplet_initial, `LocalStar.Rootless.ff_drp_reference_matched_contrast, `LocalStar.Rootless.ff_drp_reference_actual_sum, `LocalStar.Rootless.ff_drp_window_deep_bank_dark, `LocalStar.Rootless.ff_drp_window_coast_split, `LocalStar.Rootless.ff_drp_window_mature, `LocalStar.Rootless.ff_drp_window_mature_after, `LocalStar.Rootless.ff_drp_window_mature_energy, `LocalStar.Rootless.ff_drp_window_forgets_prior_bank, `LocalStar.Rootless.ff_drp_window_generated_histories, `LocalStar.Rootless.ff_drp_window_generated_forgetting, `LocalStar.Rootless.ff_drp_window_generated_moving_record, `LocalStar.Rootless.ff_drp_window_binary_mark_nonzero, `LocalStar.Rootless.ff_drp_window_source_same_energy, `LocalStar.Rootless.ff_drp_window_binary_no_late_predictor, `LocalStar.Rootless.ff_drp_lag_all_bank, `LocalStar.Rootless.ff_drp_lag_all_invariant, `LocalStar.Rootless.ff_drp_lag_all_train, `LocalStar.Rootless.ff_drp_homometric_source_all_lags, `LocalStar.Rootless.ff_drp_homometric_load, `LocalStar.Rootless.ff_drp_homometric_mouth, `LocalStar.Rootless.ff_drp_homometric_read, `LocalStar.Rootless.ff_drp_homometric_cancel, `LocalStar.Rootless.ff_drp_homometric_read_difference, `LocalStar.Rootless.ff_drp_homometric_quiet_bright, `LocalStar.Rootless.ff_drp_homometric_no_lag_predictor, `LocalStar.Rootless.ff_drp_homometric_binary_contrast_nonzero, `LocalStar.Rootless.ff_drp_homometric_binary_no_lag_predictor, `LocalStar.Rootless.ff_drp_night_repeat_reverse, `LocalStar.Rootless.ff_drp_ortho_source_gram, `LocalStar.Rootless.ff_drp_ortho_source_pair, `LocalStar.Rootless.ff_drp_ortho_source_dark, `LocalStar.Rootless.ff_drp_ortho_source_load, `LocalStar.Rootless.ff_drp_ortho_source_aperture, `LocalStar.Rootless.ff_drp_ortho_source_same_old_energy, `LocalStar.Rootless.ff_drp_ortho_source_read, `LocalStar.Rootless.ff_drp_ortho_source_binary_read, `LocalStar.Rootless.ff_drp_ortho_source_reserve, `LocalStar.Rootless.ff_drp_ortho_source_equal_reserve, `LocalStar.Rootless.ff_drp_ortho_source_balance, `LocalStar.Rootless.ff_drp_word_reflection_tests, `LocalStar.Rootless.ff_drp_primitive_square_tests, `LocalStar.Rootless.ff_drp_primitive_even_tests, `LocalStar.Rootless.ff_drp_primitive_even_dark, `LocalStar.Rootless.ff_drp_primitive_defect_tests, `LocalStar.Rootless.ff_drp_side_transport_dark, `LocalStar.Rootless.ff_drp_side_word_tests, `LocalStar.Rootless.ff_drp_register_word_tests, `LocalStar.Rootless.ff_drp_balanced_mixed_square_tests, `LocalStar.Rootless.ff_drp_burst_stereo_split, `LocalStar.Rootless.ff_drp_burst_terminal_zero, `LocalStar.Rootless.ff_drp_burst_capture, `LocalStar.Rootless.ff_drp_burst_two_packet_fixed_energy, `LocalStar.Rootless.ff_drp_burst_capture_fixed_energy, `LocalStar.Rootless.ff_drp_burst_alignment_dark, `LocalStar.Rootless.ff_drp_reserve_reverse_step, `LocalStar.Rootless.ff_drp_reserve_reverse_trace, `LocalStar.Rootless.ff_drp_reserve_reverse_bound, `LocalStar.Rootless.ff_drp_reserve_terminal_output, `LocalStar.Rootless.ff_drp_reserve_observed_bound, `LocalStar.Rootless.ff_drp_reserve_empty_needs_record, `LocalStar.Rootless.ff_drp_reserve_discharge_exact, `LocalStar.Rootless.ff_drp_reserve_discharge_budget, `LocalStar.Rootless.ff_drp_reserve_port_balance, `LocalStar.Rootless.ff_drp_reserve_trace_balance, `LocalStar.Rootless.ff_drp_reserve_discharge_min_incident, `LocalStar.Rootless.ff_drp_reserve_discharge_native_pulses, `LocalStar.Rootless.ff_drp_reserve_discharge_pulse_energy, `LocalStar.Rootless.ff_drp_symmetric_read_add_right, `LocalStar.Rootless.ff_drp_symmetric_read_scale_right, `LocalStar.Rootless.ffDRPSymmetricCut, `LocalStar.Rootless.ff_drp_stationary_difference_is_boundary, `LocalStar.Rootless.ff_drp_stationary_sum_boundary, `LocalStar.Rootless.ff_drp_stationary_sum_mono, `LocalStar.Rootless.ff_drp_stationary_margin_budget, `LocalStar.Rootless.ff_drp_stationary_triplet_boundary, `LocalStar.Rootless.ff_drp_stationary_binary_has_mark, `LocalStar.Rootless.ff_drp_stationary_no_uniform_margin, `LocalStar.Rootless.ff_drp_stationary_adjacent_orthonormal, `LocalStar.Rootless.ff_drp_reserve_reverse_emit, `LocalStar.Rootless.ff_drp_trace_inverse_length, `LocalStar.Rootless.ff_drp_trace_inverse_right, `LocalStar.Rootless.ff_drp_trace_inverse_left, `LocalStar.Rootless.ff_drp_trace_bank_reverse, `LocalStar.Rootless.ff_drp_trace_inverse_on_response, `LocalStar.Rootless.ff_drp_trace_inverse_visible, `LocalStar.Rootless.ff_drp_trace_inverse_affine, `LocalStar.Rootless.ff_drp_trace_inverse_cost, `LocalStar.Rootless.ff_drp_trace_inverse_zero_terminal_min, `LocalStar.Rootless.ff_drp_trace_inverse_same_cost_opposite_terminal, `LocalStar.Rootless.ff_drp_trace_run_energy, `LocalStar.Rootless.ff_drp_trace_terminal_energy, `LocalStar.Rootless.ff_drp_trace_inverse_initial_energy, `LocalStar.Rootless.ff_drp_trace_reconstruction_error, `LocalStar.Rootless.ff_drp_trace_carry_terminal, `LocalStar.Rootless.ff_drp_trace_inverse_with_common_mouth, `LocalStar.Rootless.ff_drp_trace_phase_contrast_after_history, `LocalStar.Rootless.ff_drp_trace_common_mouth_total_energy, `LocalStar.Rootless.ff_drp_trace_visible_min_global, `LocalStar.Rootless.ff_drp_trace_dark_exact_capacity, `LocalStar.Rootless.ff_drp_trace_no_local_prediction_with_energy, `LocalStar.Rootless.ff_drp_trace_binary_ternary_no_local_prediction]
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
