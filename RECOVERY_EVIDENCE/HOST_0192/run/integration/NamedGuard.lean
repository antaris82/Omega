import Lean
import Phase3_0191.GenesisFoilAffineSegment
import Phase3_0191.GenesisFoilCellMixing
import Phase3_0191.GenesisFoilRaceBudget
import Phase3_0191.GenesisFoilRotationMoments

open Lean Elab Command in

run_cmd do
  let guardModules : List Lean.Name := [`Phase3_0191.GenesisFoilAffineSegment, `Phase3_0191.GenesisFoilCellMixing, `Phase3_0191.GenesisFoilRaceBudget, `Phase3_0191.GenesisFoilRotationMoments]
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
  let targetNames : List Lean.Name := [`LocalStar.Rootless.ff_foil_affine_line_two_zeros, `LocalStar.Rootless.ff_foil_affine_three_point_no_cover, `LocalStar.Rootless.ff_foil_cell_mix_normal_pair, `LocalStar.Rootless.ff_foil_cell_reflect_cross, `LocalStar.Rootless.ff_foil_cell_reflect_pair, `LocalStar.Rootless.ff_foil_cell_reflect_right_read, `LocalStar.Rootless.ff_foil_cell_reflect_spectator, `LocalStar.Rootless.ff_foil_joint_affine_segment, `LocalStar.Rootless.ff_foil_race_no_double_before_total, `LocalStar.Rootless.ff_foil_race_not_both_below_at_total, `LocalStar.Rootless.ff_foil_residual_segment_both, `LocalStar.Rootless.ff_foil_rotation_actual_energy_isometry, `LocalStar.Rootless.ff_foil_rotation_actual_orbit, `LocalStar.Rootless.ff_foil_rotation_harmonic_coboundary, `LocalStar.Rootless.ff_foil_rotation_harmonic_prefix, `LocalStar.Rootless.ff_foil_rotation_native_energies, `LocalStar.Rootless.ff_foil_rotation_native_step]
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
