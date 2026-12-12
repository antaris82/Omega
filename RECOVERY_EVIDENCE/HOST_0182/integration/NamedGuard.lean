import Lean
import Phase3_0181.GenesisAlgebraicDarkProjector
import Phase3_0181.GenesisComplementBudget
import Phase3_0181.GenesisComplementReconstruction

open Lean Elab Command in

run_cmd do
  let guardModules : List Lean.Name := [`Phase3_0181.GenesisAlgebraicDarkProjector, `Phase3_0181.GenesisComplementBudget, `Phase3_0181.GenesisComplementReconstruction]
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
  let targetNames : List Lean.Name := [`LocalStar.Rootless.ffAlgebraicDark, `LocalStar.Rootless.ffAtlasTailCut, `LocalStar.Rootless.ffAtlasTailRead, `LocalStar.Rootless.ffComplementDecodeCross, `LocalStar.Rootless.ffComplementInnovation, `LocalStar.Rootless.ffComplementRead, `LocalStar.Rootless.ff_algebraic_dark_commutes, `LocalStar.Rootless.ff_algebraic_dark_fixed, `LocalStar.Rootless.ff_algebraic_dark_idem, `LocalStar.Rootless.ff_algebraic_dark_identity, `LocalStar.Rootless.ff_algebraic_dark_other_zero, `LocalStar.Rootless.ff_algebraic_dark_selfAdjoint, `LocalStar.Rootless.ff_atlas_generic_visible_factor, `LocalStar.Rootless.ff_atlas_generic_visible_factor_iff, `LocalStar.Rootless.ff_atlas_tail_all_zero, `LocalStar.Rootless.ff_atlas_tail_fixed_energy_gap, `LocalStar.Rootless.ff_atlas_tail_later_full, `LocalStar.Rootless.ff_atlas_tail_prefix_blind, `LocalStar.Rootless.ff_atlas_tail_read_injective, `LocalStar.Rootless.ff_atlas_word_hidden_budget, `LocalStar.Rootless.ff_reconstruct_cross_common_fixed, `LocalStar.Rootless.ff_reconstruct_cross_common_identity, `LocalStar.Rootless.ff_reconstruct_cross_decode, `LocalStar.Rootless.ff_reconstruct_cross_decode_orthogonal, `LocalStar.Rootless.ff_reconstruct_cut_nonzero, `LocalStar.Rootless.ff_reconstruct_disjoint_bound, `LocalStar.Rootless.ff_reconstruct_disjoint_decode, `LocalStar.Rootless.ff_reconstruct_injective_bound, `LocalStar.Rootless.ff_reconstruct_injective_iff, `LocalStar.Rootless.ff_reconstruct_innovation, `LocalStar.Rootless.ff_reconstruct_nested_fixes, `LocalStar.Rootless.ff_reconstruct_old_resonance_criterion, `LocalStar.Rootless.ff_reconstruct_overlap_blind, `LocalStar.Rootless.ff_reconstruct_overlap_shared_cut, `LocalStar.Rootless.ff_reconstruct_pair_kernel, `LocalStar.Rootless.ff_reconstruct_project_opposite_complement, `LocalStar.Rootless.ff_reconstruct_reach_shared_cut, `LocalStar.Rootless.ff_reconstruct_residual_zero_iff]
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
