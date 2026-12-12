import Lean
import Phase3_0190.GenesisFoilAngleCayley
import Phase3_0190.GenesisFoilResidualRace
import Phase3_0190.GenesisFoilSelectionNoGo
import Phase3_0190.GenesisFoilSpectralSelection

open Lean Elab Command in

run_cmd do
  let guardModules : List Lean.Name := [`Phase3_0190.GenesisFoilAngleCayley, `Phase3_0190.GenesisFoilResidualRace, `Phase3_0190.GenesisFoilSelectionNoGo, `Phase3_0190.GenesisFoilSpectralSelection]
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
  let targetNames : List Lean.Name := [`LocalStar.Rootless.ff_foil_affine_antipodal_dark, `LocalStar.Rootless.ff_foil_affine_native_dark, `LocalStar.Rootless.ff_foil_angle_add, `LocalStar.Rootless.ff_foil_angle_cayley_coefficients, `LocalStar.Rootless.ff_foil_angle_cayley_den, `LocalStar.Rootless.ff_foil_angle_scale, `LocalStar.Rootless.ff_foil_angle_two_mode_orbit, `LocalStar.Rootless.ff_foil_angle_wave_step, `LocalStar.Rootless.ff_foil_arbitrarily_fine_label_flip, `LocalStar.Rootless.ff_foil_certified_branch_existence_iff_lpo, `LocalStar.Rootless.ff_foil_certified_selection_requires_lpo, `LocalStar.Rootless.ff_foil_completion_no_new_values, `LocalStar.Rootless.ff_foil_distinct_labels_unit_gap, `LocalStar.Rootless.ff_foil_dyadic_in_unit, `LocalStar.Rootless.ff_foil_dyadic_step, `LocalStar.Rootless.ff_foil_fibre_no_selection, `LocalStar.Rootless.ff_foil_fixed_symmetry_no_label, `LocalStar.Rootless.ff_foil_fixed_symmetry_orbit, `LocalStar.Rootless.ff_foil_no_equicontinuous_sharp_limit, `LocalStar.Rootless.ff_foil_no_uniformly_stable_calibrated_label, `LocalStar.Rootless.ff_foil_nonzero_scaled_vector, `LocalStar.Rootless.ff_foil_normalized_limit_one_apart, `LocalStar.Rootless.ff_foil_normalized_weight_complement, `LocalStar.Rootless.ff_foil_r249_damping_range, `LocalStar.Rootless.ff_foil_r249_modes, `LocalStar.Rootless.ff_foil_r249_spectral_orbit, `LocalStar.Rootless.ff_foil_race_cell_energy, `LocalStar.Rootless.ff_foil_race_cells_orthogonal, `LocalStar.Rootless.ff_foil_race_cells_read, `LocalStar.Rootless.ff_foil_race_cells_total_energy, `LocalStar.Rootless.ff_foil_race_cross_identity, `LocalStar.Rootless.ff_foil_residual_calibrated_mix_both, `LocalStar.Rootless.ff_foil_residual_calibrated_sum_both, `LocalStar.Rootless.ff_foil_residual_dark_offset, `LocalStar.Rootless.ff_foil_total_normalized_limit_requires_lpo]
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
