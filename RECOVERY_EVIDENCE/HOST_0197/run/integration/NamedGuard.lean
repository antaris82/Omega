import Lean
import Phase3_0196.GenesisDRPExclusiveDistance
import Phase3_0196.GenesisDRPFourSourceSharp
import Phase3_0196.GenesisDRPPolynomialBudget
import Phase3_0196.GenesisDRPProductVisible
import Phase3_0196.GenesisDRPWordBank
import Phase3_0196.GenesisDRPWordDistance

open Lean Elab Command in

run_cmd do
  let guardModules : List Lean.Name := [`Phase3_0196.GenesisDRPExclusiveDistance, `Phase3_0196.GenesisDRPFourSourceSharp, `Phase3_0196.GenesisDRPPolynomialBudget, `Phase3_0196.GenesisDRPProductVisible, `Phase3_0196.GenesisDRPWordBank, `Phase3_0196.GenesisDRPWordDistance]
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
  let targetNames : List Lean.Name := [`LocalStar.Rootless.ff_drp_actual_exclusive_shell_lr, `LocalStar.Rootless.ff_drp_exclusive_distance_attained, `LocalStar.Rootless.ff_drp_exclusive_distance_defect, `LocalStar.Rootless.ff_drp_exclusive_distance_lower, `LocalStar.Rootless.ff_drp_four_source_actual_sharp, `LocalStar.Rootless.ff_drp_four_source_equality_iff_dark, `LocalStar.Rootless.ff_drp_four_source_excess_identity, `LocalStar.Rootless.ff_drp_four_source_excess_lower, `LocalStar.Rootless.ff_drp_four_source_not_all_strict, `LocalStar.Rootless.ff_drp_four_source_pair_energies, `LocalStar.Rootless.ff_drp_four_source_read_native, `LocalStar.Rootless.ff_drp_product_absolute_pair_cap, `LocalStar.Rootless.ff_drp_product_benchmark_source, `LocalStar.Rootless.ff_drp_product_calibrated_source_overlap, `LocalStar.Rootless.ff_drp_product_native_cut_bound, `LocalStar.Rootless.ff_drp_product_one_cut_pair, `LocalStar.Rootless.ff_drp_product_register_disjoint, `LocalStar.Rootless.ff_drp_product_three_channel_pair_bound, `LocalStar.Rootless.ff_drp_product_two_cuts_energy, `LocalStar.Rootless.ff_drp_product_two_cuts_pair, `LocalStar.Rootless.ff_drp_product_weighted_difference, `LocalStar.Rootless.ff_drp_record_rounds_scale_from_adjoint, `LocalStar.Rootless.ff_rp_add_scaled_energy, `LocalStar.Rootless.ff_rp_affine_even_curvature_zero, `LocalStar.Rootless.ff_rp_bilinear_cell_budget, `LocalStar.Rootless.ff_rp_bilinear_cell_exact_read, `LocalStar.Rootless.ff_rp_bilinear_cell_inverse, `LocalStar.Rootless.ff_rp_bilinear_cell_pair_changed, `LocalStar.Rootless.ff_rp_bilinear_cell_ready, `LocalStar.Rootless.ff_rp_bilinear_cell_unit_budget, `LocalStar.Rootless.ff_rp_cell_pair, `LocalStar.Rootless.ff_rp_cell_pair_split, `LocalStar.Rootless.ff_rp_five_probe_rigidity, `LocalStar.Rootless.ff_rp_gate_marked_four_probes, `LocalStar.Rootless.ff_rp_gate_state_budget, `LocalStar.Rootless.ff_rp_gate_state_inverse, `LocalStar.Rootless.ff_rp_gate_state_pair_test, `LocalStar.Rootless.ff_rp_gate_state_right_inverse, `LocalStar.Rootless.ff_rp_ray_even_curvature, `LocalStar.Rootless.ff_rp_ray_even_expansion, `LocalStar.Rootless.ff_rp_ray_even_reads, `LocalStar.Rootless.ff_rp_ray_even_zero, `LocalStar.Rootless.ff_rp_same_even_at_signed_pair, `LocalStar.Rootless.ff_wb_bank_cut_full_output, `LocalStar.Rootless.ff_wb_cell_pair_other_bank_zero, `LocalStar.Rootless.ff_wb_controls_unaffected, `LocalStar.Rootless.ff_wb_count_read_is_signed, `LocalStar.Rootless.ff_wb_earlier_mode_zero, `LocalStar.Rootless.ff_wb_energy, `LocalStar.Rootless.ff_wb_head_read, `LocalStar.Rootless.ff_wb_joint_energy, `LocalStar.Rootless.ff_wb_layer_budget, `LocalStar.Rootless.ff_wb_local, `LocalStar.Rootless.ff_wb_mask_pair_zero, `LocalStar.Rootless.ff_wb_mask_read_fixed, `LocalStar.Rootless.ff_wb_mask_read_ignores_earlier, `LocalStar.Rootless.ff_wb_mask_sum, `LocalStar.Rootless.ff_wb_native_mask_total, `LocalStar.Rootless.ff_wb_native_product_energy, `LocalStar.Rootless.ff_wb_other_arm_zero, `LocalStar.Rootless.ff_wb_pair, `LocalStar.Rootless.ff_wb_ready_control, `LocalStar.Rootless.ff_wb_ready_control_budget, `LocalStar.Rootless.ff_wb_stage_budget, `LocalStar.Rootless.ff_wb_stage_left_inverse, `LocalStar.Rootless.ff_wb_two_layer_both_nonzero, `LocalStar.Rootless.ff_wb_two_layer_read, `LocalStar.Rootless.ff_wb_two_layer_words, `LocalStar.Rootless.ff_wd_attenuation_geometric, `LocalStar.Rootless.ff_wd_difference_energy, `LocalStar.Rootless.ff_wd_gain_factor, `LocalStar.Rootless.ff_wd_layers_pair, `LocalStar.Rootless.ff_wd_native_pair, `LocalStar.Rootless.ff_wd_native_word_attenuation, `LocalStar.Rootless.ff_wd_ready_distance, `LocalStar.Rootless.ff_wd_ready_input_pair, `LocalStar.Rootless.ff_wd_stage_pair, `LocalStar.Rootless.ff_wd_three_source_bound, `LocalStar.Rootless.ff_wd_three_source_gain, `LocalStar.Rootless.ff_wd_three_source_not_unit, `LocalStar.Rootless.ff_wd_unit_cut_gain]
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
