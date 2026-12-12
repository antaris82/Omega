import Lean
import Phase3_0189.GenesisDRPExclusiveRecord
import Phase3_0189.GenesisDRPRateIdentifiability
import Phase3_0189.GenesisDRPRateRigidity
import Phase3_0189.GenesisDRPStationaryLabelComparison
import Phase3_0189.GenesisFoilSelection

open Lean Elab Command in

run_cmd do
  let guardModules : List Lean.Name := [`Phase3_0189.GenesisDRPExclusiveRecord, `Phase3_0189.GenesisDRPRateIdentifiability, `Phase3_0189.GenesisDRPRateRigidity, `Phase3_0189.GenesisDRPStationaryLabelComparison, `Phase3_0189.GenesisFoilSelection]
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
  let targetNames : List Lean.Name := [`LocalStar.Rootless.ff_drp_actual_source_no_quadratic_recoding, `LocalStar.Rootless.ff_drp_actual_source_same_probe_moments, `LocalStar.Rootless.ff_drp_axis_ensemble_one, `LocalStar.Rootless.ff_drp_axis_quad_sum, `LocalStar.Rootless.ff_drp_binary_label_must_flip, `LocalStar.Rootless.ff_drp_binary_ternary_gain, `LocalStar.Rootless.ff_drp_binary_ternary_gain_nonzero, `LocalStar.Rootless.ff_drp_calibrated_balanced_common_rule, `LocalStar.Rootless.ff_drp_calibrated_both_permanent, `LocalStar.Rootless.ff_drp_calibrated_no_equivariant_selection, `LocalStar.Rootless.ff_drp_calibrated_source_energy, `LocalStar.Rootless.ff_drp_calibration_leak_bounds_cross, `LocalStar.Rootless.ff_drp_coherent_ensemble_two, `LocalStar.Rootless.ff_drp_coherent_quad_sum, `LocalStar.Rootless.ff_drp_ensemble_same_quadratics, `LocalStar.Rootless.ff_drp_linear_records_both, `LocalStar.Rootless.ff_drp_native_equal_mean_weight, `LocalStar.Rootless.ff_drp_no_quadratic_deterministic_recoding, `LocalStar.Rootless.ff_drp_phase_cycles_distinct_successions, `LocalStar.Rootless.ff_drp_phase_cycles_equal_counts, `LocalStar.Rootless.ff_drp_positive_one_dark_rigid, `LocalStar.Rootless.ff_drp_positive_rate_iff_discriminant, `LocalStar.Rootless.ff_drp_quadratic_dark_cross_zero, `LocalStar.Rootless.ff_drp_quadratic_rate_candidate, `LocalStar.Rootless.ff_drp_rate_equals_native_record_weight, `LocalStar.Rootless.ff_drp_same_source_energy_two_records, `LocalStar.Rootless.ff_drp_two_calibrated_rates_unique, `LocalStar.Rootless.ff_drp_weighted_rate_equals_native_record_weight, `LocalStar.Rootless.ff_foil_interface_two_errors, `LocalStar.Rootless.ff_foil_separated_interval, `LocalStar.Rootless.ff_foil_tilt_approx_bound, `LocalStar.Rootless.ff_foil_tilt_exact_dark, `LocalStar.Rootless.ff_foil_tilt_identity, `LocalStar.Rootless.ff_foil_tilt_lower]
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
