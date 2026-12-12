import Lean
import Phase3_0177.GenesisOutletBlock
import Phase3_0177.GenesisOutletInformationRank
import Phase3_0177.GenesisOutletReturnFree
import Phase3_0177.GenesisPhaseRouting

open Lean Elab Command in

run_cmd do
  let guardModules : List Lean.Name := [`Phase3_0177.GenesisOutletBlock, `Phase3_0177.GenesisOutletInformationRank, `Phase3_0177.GenesisOutletReturnFree, `Phase3_0177.GenesisPhaseRouting]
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
  let targetNames : List Lean.Name := [`LocalStar.Rootless.ffBlockExplicitGeometry, `LocalStar.Rootless.ffBlockExteriorGeometry, `LocalStar.Rootless.ffRouteSite, `LocalStar.Rootless.ff_block_explicit_energy_split, `LocalStar.Rootless.ff_block_explicit_pair, `LocalStar.Rootless.ff_block_exterior_disjoint, `LocalStar.Rootless.ff_block_exterior_isometric, `LocalStar.Rootless.ff_block_exterior_root, `LocalStar.Rootless.ff_block_hidden_reciprocal, `LocalStar.Rootless.ff_block_inlet_norm, `LocalStar.Rootless.ff_block_slide_add, `LocalStar.Rootless.ff_block_slide_mouth, `LocalStar.Rootless.ff_block_slide_output, `LocalStar.Rootless.ff_block_slide_pair, `LocalStar.Rootless.ff_block_slide_scale, `LocalStar.Rootless.ff_outlet_all_return_kernels_zero, `LocalStar.Rootless.ff_outlet_coupled_eta, `LocalStar.Rootless.ff_outlet_coupled_hidden, `LocalStar.Rootless.ff_outlet_coupled_interior, `LocalStar.Rootless.ff_outlet_coupled_pair, `LocalStar.Rootless.ff_outlet_coupled_shift, `LocalStar.Rootless.ff_outlet_emission_history, `LocalStar.Rootless.ff_outlet_eta_all_depths, `LocalStar.Rootless.ff_outlet_eta_energy_all_depths, `LocalStar.Rootless.ff_outlet_eta_energy_split, `LocalStar.Rootless.ff_outlet_first_emission, `LocalStar.Rootless.ff_outlet_initial_hidden_still_responds, `LocalStar.Rootless.ff_outlet_input_reduced, `LocalStar.Rootless.ff_outlet_reduced_eta, `LocalStar.Rootless.ff_outlet_reduced_selfAdjoint, `LocalStar.Rootless.ff_outlet_region_iterates_exactly, `LocalStar.Rootless.ff_outlet_same_input_all_emissions, `LocalStar.Rootless.ff_outlet_same_input_no_distinct_records, `LocalStar.Rootless.ff_route_decode_minus, `LocalStar.Rootless.ff_route_decode_pair, `LocalStar.Rootless.ff_route_decode_plus, `LocalStar.Rootless.ff_route_minus_record, `LocalStar.Rootless.ff_route_plus_record, `LocalStar.Rootless.ff_route_two_packet_transfer]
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
