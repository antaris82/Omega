import Lean
import Phase3_0197.G768NonvacuityCandidates
import Phase3_0197.GenesisDRPAffineResponse
import Phase3_0197.GenesisFoilLogicalBoundary
import Phase3_0197.HaarLimitNamedSup
import Phase3_0197.R221_Bruecken_Lean_Kandidaten
import Phase3_0197.R55PB01DepthNoDigits
import Phase3_0197.R55PB04CylinderEntourages
import Phase3_0197.R55PB11DistanceToResponse
import Phase3_0197.R71C_OneEdgeReuse

open Lean Elab Command in

run_cmd do
  let guardModules : List Lean.Name := [`Phase3_0197.G768NonvacuityCandidates, `Phase3_0197.GenesisDRPAffineResponse, `Phase3_0197.GenesisFoilLogicalBoundary, `Phase3_0197.HaarLimitNamedSup, `Phase3_0197.R221_Bruecken_Lean_Kandidaten, `Phase3_0197.R55PB01DepthNoDigits, `Phase3_0197.R55PB04CylinderEntourages, `Phase3_0197.R55PB11DistanceToResponse, `Phase3_0197.R71C_OneEdgeReuse]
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
  let targetNames : List Lean.Name := [`LocalStar.TransverseAlternating.r39AlternatingZero_app, `LocalStar.Rootless.r39TrackedHaarZero_nonempty, `LocalStar.Rootless.r39TrackedHaarZero_pinned, `LocalStar.Rootless.ff_affine_response_probe_expand, `LocalStar.Rootless.ff_affine_response_antipodes, `LocalStar.Rootless.ff_affine_response_four_gain_zero, `LocalStar.Rootless.ff_affine_response_product_gain_zero, `LocalStar.Rootless.ff_affine_native_bank_head, `LocalStar.Rootless.ff_affine_native_bank_head_no_go, `LocalStar.Rootless.ff_foil_logical_zero_apart_dense, `LocalStar.Rootless.ff_foil_logical_dne_zero_apart_iff_lpo, `LocalStar.Rootless.ff_foil_logical_zero_decision_iff_wlpo, `LocalStar.Rootless.ff_foil_logical_exclusive_dense_iff, `LocalStar.Rootless.ff_foil_logical_exclusive_of_decided, `LocalStar.Rootless.ff_foil_logical_preserved_both_no_exclusive, `LocalStar.Rootless.ff_foil_logical_first_hit_dense, `LocalStar.Rootless.ff_foil_logical_dne_cut_iff_lpo, `LocalStar.Rootless.ff_foil_logical_opposite_certificates, `LocalStar.Rootless.ff_foil_logical_normalized_both, `LocalStar.Rootless.ff_foil_logical_calibrated_no_dense_exclusive, `LocalStar.Rootless.r70_truncationData_iff_namedSup, `LocalStar.Rootless.r70_haarComplete_of_scalar_uniqueChoice_namedSup, `LocalStar.Rootless.r70_haarComplete_requires_namedSup, `LocalStar.Rootless.r221_signed_negPair_involutive, `LocalStar.Rootless.r221_signed_split_minus_graph, `LocalStar.Rootless.r221_signed_split_conjugates_complex, `LocalStar.Rootless.r221_signed_complex_plus_to_minus, `LocalStar.Rootless.r221_P55_complex_square, `LocalStar.Rootless.r221_P55_split_square, `LocalStar.Rootless.r221_P55_coordinates_injective, `LocalStar.Rootless.r221_P55_J_not_sector_commutant, `LocalStar.Rootless.r221_P55_J_generator_energy, `LocalStar.ArithBoundary.no_digit_sensitive_head_factorization, `LocalStar.ArithBoundary.cylinderAgree_step, `LocalStar.ArithBoundary.cylinderAgree_separates, `LocalStar.ArithBoundary.cylinderAgree_refl, `LocalStar.ArithBoundary.cylinderAgree_symm, `LocalStar.ArithBoundary.cylinderAgree_trans, `LocalStar.ArithBoundary.distance_equivariance_implies_effective_DtN, `LocalStar.Rootless.r71G282Unit_edgeDrop, `LocalStar.Rootless.r71G282Unit_eq_r67C_U0]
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
