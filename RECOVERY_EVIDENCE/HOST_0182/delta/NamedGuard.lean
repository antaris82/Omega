import Lean
import Phase3_0182.GenesisCofinalComplements
import Phase3_0182.GenesisPrimitiveHistoryCapacity
import Phase3_0182.GenesisR249DarkReflection
import Phase3_0182.GenesisPrimitiveEndpointCapacity

open Lean Elab Command in

run_cmd do
  let guardModules : List Lean.Name := [`Phase3_0182.GenesisCofinalComplements, `Phase3_0182.GenesisPrimitiveHistoryCapacity, `Phase3_0182.GenesisR249DarkReflection, `Phase3_0182.GenesisPrimitiveEndpointCapacity]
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
  let targetNames : List Lean.Name := [`LocalStar.Rootless.ffCofinalCut, `LocalStar.Rootless.ffCofinalData, `LocalStar.Rootless.ff_cofinal_cut_decreasing, `LocalStar.Rootless.ff_cofinal_visible_modulus, `LocalStar.Rootless.ff_cofinal_no_common_blind, `LocalStar.Rootless.ff_cofinal_data_injective, `LocalStar.Rootless.ffCofinalBankMode, `LocalStar.Rootless.ff_cofinal_bank_unit, `LocalStar.Rootless.ff_cofinal_bank_fixed_here, `LocalStar.Rootless.ff_cofinal_bank_killed_next, `LocalStar.Rootless.ff_cofinal_bank_prefix_blind, `LocalStar.Rootless.ff_cofinal_bank_tail_full, `LocalStar.Rootless.ff_cofinal_bank_exact_profile, `LocalStar.Rootless.ff_cofinal_bank_orthogonal, `LocalStar.Rootless.ff_cofinal_no_uniform_finite_prefix, `LocalStar.Rootless.ffEndpointCutSum, `LocalStar.Rootless.ffEndpointDisjoint, `LocalStar.Rootless.ff_endpoint_sum_reflection, `LocalStar.Rootless.ff_endpoint_disjoint_formula, `LocalStar.Rootless.ff_endpoint_disjoint_region, `LocalStar.Rootless.ff_endpoint_word_difference, `LocalStar.Rootless.ff_endpoint_all_words_identify, `LocalStar.Rootless.ffPrimitiveHistory, `LocalStar.Rootless.ffPrimitiveProbeData, `LocalStar.Rootless.ff_primitive_history_one_probe_budget, `LocalStar.Rootless.ff_primitive_history_scalar_factor, `LocalStar.Rootless.ff_primitive_disjoint_reflect_read, `LocalStar.Rootless.ff_primitive_disjoint_earlier, `LocalStar.Rootless.ff_primitive_base_increment, `LocalStar.Rootless.ff_primitive_actual_marks, `LocalStar.Rootless.ffPrimitiveAlternating, `LocalStar.Rootless.ff_primitive_disjoint_alternating, `LocalStar.Rootless.ff_primitive_disjoint_innovation, `LocalStar.Rootless.ff_primitive_one_cross_line, `LocalStar.Rootless.ff_primitive_residual_gram, `LocalStar.Rootless.ff_primitive_profile_gram, `LocalStar.Rootless.ff_primitive_profile_disjoint_pair, `LocalStar.Rootless.ff_primitive_alternating_project, `LocalStar.Rootless.ff_primitive_disjoint_cross_signal, `LocalStar.Rootless.ff_primitive_binary_ternary_profile_energy, `LocalStar.Rootless.ffR249Dark, `LocalStar.Rootless.ff_r249_dark_selfAdjoint, `LocalStar.Rootless.ff_r249_dark_idem, `LocalStar.Rootless.ff_r249_dark_partner_zero, `LocalStar.Rootless.ffR249DarkReflection, `LocalStar.Rootless.ff_r249_dark_reflection_selfAdjoint, `LocalStar.Rootless.ff_r249_dark_reflection_commutes, `LocalStar.Rootless.ff_r249_dark_reflection_involution, `LocalStar.Rootless.ff_r249_dark_reflection_pair]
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
