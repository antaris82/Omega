import Lean
import Phase3_0195.GenesisFoilProductBoundary
import Phase3_0195.GenesisFoilProjectiveBoundary

open Lean Elab Command in

run_cmd do
  let guardModules : List Lean.Name := [`Phase3_0195.GenesisFoilProductBoundary, `Phase3_0195.GenesisFoilProjectiveBoundary]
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
  let targetNames : List Lean.Name := [`LocalStar.Rootless.ff_foil_copy_pair_obstruction, `LocalStar.Rootless.ff_foil_cross_product_calibrated_contrast, `LocalStar.Rootless.ff_foil_cross_product_read_contrast, `LocalStar.Rootless.ff_foil_cross_product_source_add, `LocalStar.Rootless.ff_foil_cross_product_source_scale, `LocalStar.Rootless.ff_foil_linear_read_quadratic, `LocalStar.Rootless.ff_foil_pair_quadratic_read, `LocalStar.Rootless.ff_foil_product_partition, `LocalStar.Rootless.ff_foil_projective_margin_no_go, `LocalStar.Rootless.ff_foil_quadratic_pair_bounds, `LocalStar.Rootless.ff_foil_quadratic_sign_sum, `LocalStar.Rootless.ff_foil_response_expr_calibrated_quadratic]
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
