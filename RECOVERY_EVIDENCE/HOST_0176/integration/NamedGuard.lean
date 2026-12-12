import Lean
import Phase3_0175.GenesisExteriorOutlet
import Phase3_0175.GenesisPolarKernel

open Lean Elab Command in

run_cmd do
  let guardModules : List Lean.Name := [`Phase3_0175.GenesisExteriorOutlet, `Phase3_0175.GenesisPolarKernel]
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
  let targetNames : List Lean.Name := [`LocalStar.Rootless.ff_history_adjacent_transport, `LocalStar.Rootless.ff_history_raw_column_coord, `LocalStar.Rootless.ff_history_raw_column_out, `LocalStar.Rootless.ff_history_raw_diagonal, `LocalStar.Rootless.ff_history_raw_first, `LocalStar.Rootless.ff_history_raw_second, `LocalStar.Rootless.ff_outlet_four_square_certificate, `LocalStar.Rootless.ff_outlet_hidden_norm, `LocalStar.Rootless.ff_outlet_matched_reflection, `LocalStar.Rootless.ff_outlet_matched_swap, `LocalStar.Rootless.ff_outlet_packet_norm, `LocalStar.Rootless.ff_outlet_rank_add, `LocalStar.Rootless.ff_outlet_rank_adjoint, `LocalStar.Rootless.ff_outlet_rank_flip, `LocalStar.Rootless.ff_outlet_rank_involutive, `LocalStar.Rootless.ff_outlet_rank_pair, `LocalStar.Rootless.ff_outlet_rank_pass, `LocalStar.Rootless.ff_outlet_rank_scale, `LocalStar.Rootless.ff_outlet_step_eta]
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
