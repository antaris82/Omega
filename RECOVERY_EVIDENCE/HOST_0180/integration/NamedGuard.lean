import Lean
import Phase3_0179.GenesisObservationFactor
import Phase3_0179.GenesisPrimitivePhaseProbe
import Phase3_0179.GenesisRegionalSeparation

open Lean Elab Command in

run_cmd do
  let guardModules : List Lean.Name := [`Phase3_0179.GenesisObservationFactor, `Phase3_0179.GenesisPrimitivePhaseProbe, `Phase3_0179.GenesisRegionalSeparation]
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
  let targetNames : List Lean.Name := [`LocalStar.Rootless.ffDelayDiagonal, `LocalStar.Rootless.ffDelayPhaseHistory, `LocalStar.Rootless.ffDelayTwoModeScore, `LocalStar.Rootless.ffDelayedPhase, `LocalStar.Rootless.ffRegionalPrimitiveProbe, `LocalStar.Rootless.ffRegionalSeparationSite, `LocalStar.Rootless.ffSeparationWindow, `LocalStar.Rootless.ff_cell_history_eq_iff, `LocalStar.Rootless.ff_cell_history_factor, `LocalStar.Rootless.ff_delay_certified_threshold, `LocalStar.Rootless.ff_delay_common_finite_window, `LocalStar.Rootless.ff_delay_diagonal_blind_after_capture, `LocalStar.Rootless.ff_delay_diagonal_blind_all_rounds, `LocalStar.Rootless.ff_delay_equal_input_energy, `LocalStar.Rootless.ff_delay_finite_window_history_one, `LocalStar.Rootless.ff_delay_first_regional_vector, `LocalStar.Rootless.ff_delay_history_equal, `LocalStar.Rootless.ff_delay_input_dark, `LocalStar.Rootless.ff_delay_input_iter, `LocalStar.Rootless.ff_delay_input_step, `LocalStar.Rootless.ff_delay_joins_original_input, `LocalStar.Rootless.ff_delay_no_diagonal_predictor, `LocalStar.Rootless.ff_delay_no_quarter_accuracy, `LocalStar.Rootless.ff_delay_no_uniform_history_predictor, `LocalStar.Rootless.ff_delay_persistent_phase_scores, `LocalStar.Rootless.ff_delay_prefix_dark, `LocalStar.Rootless.ff_delay_two_mode_exact_separation, `LocalStar.Rootless.ff_delay_two_mode_score, `LocalStar.Rootless.ff_probe_actual_site_pair, `LocalStar.Rootless.ff_probe_adjacent_gram, `LocalStar.Rootless.ff_probe_adjacent_projection, `LocalStar.Rootless.ff_probe_adjacent_reflection_pair, `LocalStar.Rootless.ff_probe_delayed_read, `LocalStar.Rootless.ff_separation_certified_interval, `LocalStar.Rootless.ff_separation_dyadic_rational_brackets, `LocalStar.Rootless.ff_separation_eventual_certificate]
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
