import Lean
import TreeAnalysis.RayDecisionPrinciples
import Rootless_Global.G740LabelledHullRealization
import Rootless_Global.G741LabelledDtNReconstruction
import Rootless_Global.G742RayCutDecisionBridge

open Lean Elab Command
set_option maxHeartbeats 0
namespace PhaseIIRev19Audit

def expected : List Name := [
  `TreeAnalysis.RayDecisionPrinciples,
  `Rootless_Global.G740LabelledHullRealization,
  `Rootless_Global.G741LabelledDtNReconstruction,
  `Rootless_Global.G742RayCutDecisionBridge
]

def allowed : List Name := [``propext, ``Quot.sound]

def usedConstants (ci : ConstantInfo) : Array Name :=
  ci.type.getUsedConstants ++ (match ci.value? (allowOpaque := true) with
    | some v => v.getUsedConstants
    | none => #[])

elab "#phaseIIRev19Audit" : command => do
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
  logInfo m!"PHASE II REV19 FAIL-CLOSED PASS: {seen.length} modules, {inspected} constants"
end PhaseIIRev19Audit

#phaseIIRev19Audit


#print axioms RayDecision.ray_ne_diff_iff_markov
#print axioms RayDecision.ray_eq_or_ne_iff_wlpo
#print axioms RayDecision.ray_eq_or_diff_iff_lpo
#print axioms LocalStar.Rootless.r196LabelValue_spec
#print axioms LocalStar.Rootless.r196LabelValue_eq_iff
#print axioms LocalStar.Rootless.r196LabelEval_injective
#print axioms LocalStar.Rootless.r196LabelEval_image
#print axioms LocalStar.Rootless.r196LabelCodeDistance_actual
#print axioms LocalStar.Rootless.r196LabelMark_eval
#print axioms LocalStar.Rootless.r196LabelRealizations_distance
#print axioms LocalStar.Rootless.r196LabelRealizations_adjacent
#print axioms LocalStar.Rootless.r196LabelRealizations_unique_match
#print axioms LocalStar.Rootless.r196LabelEval_unique
#print axioms LocalStar.Rootless.r196LabelRealizations_unique_isometry
#print axioms LocalStar.Rootless.r197TransportTrace_eval
#print axioms LocalStar.Rootless.r197LabelDtN_symm
#print axioms LocalStar.Rootless.r197LabelGreen_action
#print axioms LocalStar.Rootless.r197DtN_agreement_green
#print axioms LocalStar.Rootless.r197DtN_agreement_common_counts
#print axioms LocalStar.Rootless.r197LabelDtN_row_sum
#print axioms LocalStar.Rootless.r197Green_agreement_DtN
#print axioms LocalStar.Rootless.r197DtN_agreement_iff_terminal_distances
#print axioms LocalStar.Rootless.r197DtN_common_labelled_hull
#print axioms LocalStar.Rootless.r198RayPair_delayedCutModulus
#print axioms LocalStar.Rootless.r198RayDecision_allDelayedCutModuli
#print axioms LocalStar.Rootless.r198Ray_ne_diff_iff_scalar_inverse
#print axioms LocalStar.Rootless.r198Ray_eq_or_diff_iff_scalar_apart
