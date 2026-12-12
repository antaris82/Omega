import Lean
import Phase3_0188.GenesisDRPRegionalReadBoundary
import Phase3_0188.GenesisDRPSiblingBoxes
import Phase3_0188.GenesisDRPSiblingRecord

open Lean Elab Command in

run_cmd do
  let guardModules : List Lean.Name := [`Phase3_0188.GenesisDRPRegionalReadBoundary, `Phase3_0188.GenesisDRPSiblingBoxes, `Phase3_0188.GenesisDRPSiblingRecord]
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
  let targetNames : List Lean.Name := [`LocalStar.Rootless.ff_drp_box_even_prediction_budget, `LocalStar.Rootless.ff_drp_box_signed_coordinate, `LocalStar.Rootless.ff_drp_box_signed_prediction, `LocalStar.Rootless.ff_drp_noncross_word_read, `LocalStar.Rootless.ff_drp_sibling_balanced_dark_bright, `LocalStar.Rootless.ff_drp_sibling_cuts_disjoint, `LocalStar.Rootless.ff_drp_sibling_first_bin_later_dark, `LocalStar.Rootless.ff_drp_sibling_fixed_record, `LocalStar.Rootless.ff_drp_sibling_fixed_record_energy, `LocalStar.Rootless.ff_drp_sibling_home_amplitude_closed, `LocalStar.Rootless.ff_drp_sibling_home_energy, `LocalStar.Rootless.ff_drp_sibling_initial_cuts, `LocalStar.Rootless.ff_drp_sibling_initial_even, `LocalStar.Rootless.ff_drp_sibling_match_nonzero, `LocalStar.Rootless.ff_drp_sibling_no_later_write, `LocalStar.Rootless.ff_drp_sibling_no_local_outcome_factor, `LocalStar.Rootless.ff_drp_sibling_noncross_blind, `LocalStar.Rootless.ff_drp_sibling_persistent_dark_bright, `LocalStar.Rootless.ff_drp_sibling_precursor_amplitude, `LocalStar.Rootless.ff_drp_sibling_precursor_unit, `LocalStar.Rootless.ff_drp_sibling_proper_prefix_blind, `LocalStar.Rootless.ff_drp_sibling_record_never_returns, `LocalStar.Rootless.ff_drp_sibling_record_orbit, `LocalStar.Rootless.ff_drp_sibling_record_round_energy, `LocalStar.Rootless.ff_drp_sibling_record_round_reversible, `LocalStar.Rootless.ff_drp_sibling_record_wanders, `LocalStar.Rootless.ff_drp_sibling_reverse_blind, `LocalStar.Rootless.ff_drp_sibling_reverse_home_amplitude, `LocalStar.Rootless.ff_drp_sibling_same_state_order_changes_result, `LocalStar.Rootless.ff_drp_sibling_source_record_dark, `LocalStar.Rootless.ff_drp_sibling_three_home_amplitude, `LocalStar.Rootless.ff_drp_sibling_two_cut_amplitude, `LocalStar.Rootless.ff_drp_sibling_word_counts, `LocalStar.Rootless.ff_drp_sibling_word_reversible, `LocalStar.Rootless.ff_drp_two_value_error_budget, `LocalStar.Rootless.ff_drp_two_value_error_sum, `LocalStar.Rootless.ff_drp_two_value_midpoint]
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
