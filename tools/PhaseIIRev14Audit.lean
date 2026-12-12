import Lean
import Rootless_Global.G733GreenPrimitiveDifference
import Rootless_Global.G734GreenOverlapAndDtNInverse

open Lean Elab Command
set_option maxHeartbeats 0
namespace PhaseIIRev14Audit

def expected : List Name := [
  `Rootless_Global.G733GreenPrimitiveDifference,
  `Rootless_Global.G734GreenOverlapAndDtNInverse
]

def allowed : List Name := [``propext, ``Quot.sound]

def usedConstants (ci : ConstantInfo) : Array Name :=
  ci.type.getUsedConstants ++ (match ci.value? (allowOpaque := true) with
    | some v => v.getUsedConstants
    | none => #[])

elab "#phaseIIRev14Audit" : command => do
  let env ← getEnv
  let mods := env.header.moduleNames
  let mut seen : List Name := []
  let mut inspected : Nat := 0
  for (n, ci) in env.constants.toList do
    let some idx := env.getModuleIdxFor? n | continue
    let some m := mods[idx.toNat]? | continue
    unless expected.contains m do continue
    if !seen.contains m then seen := m :: seen
    inspected := inspected + 1
    let axs ← liftCoreM (collectAxioms n)
    let bad := axs.filter (fun a => !allowed.contains a)
    unless bad.isEmpty do throwError m!"{n}: forbidden axioms {bad}"
    match ci with
    | .axiomInfo _ => throwError m!"{n}: axiom declaration"
    | .opaqueInfo _ => throwError m!"{n}: opaque declaration"
    | _ => pure ()
    if ci.isUnsafe then throwError m!"{n}: unsafe declaration"
    if (Compiler.implementedByAttr.getParam? env n).isSome then
      throwError m!"{n}: implemented_by"
    let cls := (usedConstants ci).filter (fun c => c.components.contains `Classical)
    unless cls.isEmpty do throwError m!"{n}: direct Classical references {cls}"
  unless expected.all (fun m => seen.contains m) do
    throwError m!"missing candidate modules: {expected.filter (fun m => !seen.contains m)}"
  logInfo m!"PHASE II REV14 FAIL-CLOSED PASS: {seen.length} modules, {inspected} constants"
end PhaseIIRev14Audit

#phaseIIRev14Audit

#print axioms LocalStar.Rootless.r189Green_edge_drop
#print axioms LocalStar.Rootless.r189Green_source_parent_sub_child
#print axioms LocalStar.Rootless.r189Green_source_child_sub_parent
#print axioms LocalStar.Rootless.r189Green_parent_anchor_cut
#print axioms LocalStar.Rootless.r189GreenEdgeProbe_drop
#print axioms LocalStar.Rootless.r189GreenEdgeProbe_truncation_drop
#print axioms LocalStar.Rootless.r189GreenEdgeProbe_reads_count
#print axioms LocalStar.Rootless.r189GreenFourPoint_primitive_edges
#print axioms LocalStar.Rootless.r189Green_edge_drop_zero_iff
#print axioms LocalStar.Rootless.r189GreenHullPotential_drop
#print axioms LocalStar.Rootless.r189GreenHullPotential_signed_count
#print axioms LocalStar.Rootless.r189GreenHullPotential_support
#print axioms LocalStar.Rootless.r189GreenUnitColumn_free_on
#print axioms LocalStar.Rootless.r189GreenHullPotential_free_on
#print axioms LocalStar.Rootless.r189GreenHull_single_freeResponse
#print axioms LocalStar.Rootless.r189GreenHull_all_response_support
#print axioms LocalStar.Rootless.r190Green_anchor_zero
#print axioms LocalStar.Rootless.r190Green_common_edge_count
#print axioms LocalStar.Rootless.r190CommonAnchorEdges_symmetric
#print axioms LocalStar.Rootless.r190CommonAnchorEdges_diagonal
#print axioms LocalStar.Rootless.r190DtN_matrix_action
#print axioms LocalStar.Rootless.r190DtN_green_column_action
#print axioms LocalStar.Rootless.r190DtN_green_column_unique
#print axioms LocalStar.Rootless.r190DtN_inverse_columns
#print axioms LocalStar.Rootless.r190DtN_inverse_recovers_distance
