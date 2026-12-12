import Lean
import Phase3_0180.GenesisPrimitivePhaseProbeFixed
import Phase3_0180.GenesisRegionPreservingPhase
import Phase3_0180.GenesisResponseComplementAtlas
import Phase3_0180.GenesisAtlasReturnSpectrum

open Lean Elab Command in

run_cmd do
  let guardModules : List Lean.Name := [`Phase3_0180.GenesisPrimitivePhaseProbeFixed, `Phase3_0180.GenesisRegionPreservingPhase, `Phase3_0180.GenesisResponseComplementAtlas, `Phase3_0180.GenesisAtlasReturnSpectrum]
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
  let targetNames : List Lean.Name := [`LocalStar.Rootless.ff_atlas_ternary_full_polynomial, `LocalStar.Rootless.ff_atlas_ternary_middle_rank_one, `LocalStar.Rootless.ff_atlas_returning_equal_visible, `LocalStar.Rootless.ff_atlas_returning_equal_visible_iff, `LocalStar.Rootless.ff_atlas_two_step_visible_energy, `LocalStar.Rootless.ffPrimitivePhasePartner, `LocalStar.Rootless.ff_primitive_phase_shadow, `LocalStar.Rootless.ff_primitive_phase_amplitude, `LocalStar.Rootless.ffPrimitivePhaseScore, `LocalStar.Rootless.ff_primitive_phase_exact_scores, `LocalStar.Rootless.ff_primitive_phase_threshold, `LocalStar.Rootless.ff_primitive_phase_delayed_separation, `LocalStar.Rootless.ff_primitive_phase_same_finite_window, `LocalStar.Rootless.ff_primitive_phase_zero_letters_blind, `LocalStar.Rootless.ffReturningPhaseWord, `LocalStar.Rootless.ff_returning_phase_is_five, `LocalStar.Rootless.ff_returning_phase_rebase, `LocalStar.Rootless.ff_returning_phase_self_adjoint, `LocalStar.Rootless.ff_returning_phase_range, `LocalStar.Rootless.ff_returning_phase_commutes, `LocalStar.Rootless.ff_returning_modes_on_outlet, `LocalStar.Rootless.ff_returning_phase_root_row, `LocalStar.Rootless.ff_returning_phase_amplitude, `LocalStar.Rootless.ff_returning_phase_exact_read, `LocalStar.Rootless.ff_returning_phase_final_state_in_region, `LocalStar.Rootless.ff_returning_phase_is_primitive_word, `LocalStar.Rootless.ff_returning_phase_word_length, `LocalStar.Rootless.ff_returning_phase_strict_read, `LocalStar.Rootless.ff_returning_phase_finite_prefix_read, `LocalStar.Rootless.ff_returning_phase_partner_distinct, `LocalStar.Rootless.ff_returning_phase_first_letter_crosses, `LocalStar.Rootless.ff_returning_phase_involutive, `LocalStar.Rootless.ff_returning_phase_two_more, `LocalStar.Rootless.ff_chart_complement_dark, `LocalStar.Rootless.ffChartSplit, `LocalStar.Rootless.ffChartJoin, `LocalStar.Rootless.ff_chart_join_split, `LocalStar.Rootless.ff_chart_split_join, `LocalStar.Rootless.ffChartChange, `LocalStar.Rootless.ff_chart_change_identity, `LocalStar.Rootless.ff_chart_change_comp, `LocalStar.Rootless.ff_chart_split_energy, `LocalStar.Rootless.ff_chart_change_energy, `LocalStar.Rootless.ff_chart_change_inside, `LocalStar.Rootless.ff_chart_nested_old_outside_dark, `LocalStar.Rootless.ff_chart_disjoint_complements_decode, `LocalStar.Rootless.ff_chart_sibling_complements_decode, `LocalStar.Rootless.ff_chart_disjoint_complements_identify, `LocalStar.Rootless.ff_chart_disjoint_complement_energy, `LocalStar.Rootless.ff_chart_rebase, `LocalStar.Rootless.ff_chart_complement_difference, `LocalStar.Rootless.ff_chart_disjoint_complements_stable, `LocalStar.Rootless.ff_chart_single_complement_blind, `LocalStar.Rootless.ff_chart_visible_only_roundtrip]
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
