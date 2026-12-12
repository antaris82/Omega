import Lean
import Rootless_Global.G746BoundedEnergyTailTightLPO
import Rootless_Global.G747UnrestrictedRealGradientIntegration
import Rootless_Global.G748LocatedEnergyRange

open Lean Elab Command
set_option maxHeartbeats 0
namespace PhaseIIRev28Audit

def expected : List Name := [
  `Rootless_Global.G746BoundedEnergyTailTightLPO,
  `Rootless_Global.G747UnrestrictedRealGradientIntegration,
  `Rootless_Global.G748LocatedEnergyRange
]

def allowed : List Name := [``propext, ``Quot.sound]

def usedConstants (ci : ConstantInfo) : Array Name :=
  ci.type.getUsedConstants ++ (match ci.value? (allowOpaque := true) with
    | some v => v.getUsedConstants
    | none => #[])

elab "#phaseIIRev28Audit" : command => do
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
  logInfo m!"PHASE II REV28 FAIL-CLOSED PASS: {seen.length} modules, {inspected} constants"
end PhaseIIRev28Audit

#phaseIIRev28Audit

#print axioms LocalStar.Rootless.r27FirstHit_tailTight_decides
#print axioms LocalStar.Rootless.r27FirstHit_ofQ_cost
#print axioms LocalStar.Rootless.r27FirstHit_bounded
#print axioms LocalStar.Rootless.r27LPO_of_rationalTailTight
#print axioms LocalStar.Rootless.r27LPO_of_realTailTight
#print axioms LocalStar.Rootless.r27LPO_of_pinnedTailTight
#print axioms LocalStar.Rootless.r27RationalTailTight_iff_LPO
#print axioms LocalStar.Rootless.r27RealTailTight_iff_LPO_of_lifting
#print axioms LocalStar.Rootless.r28GradientIntegral_gauge
#print axioms LocalStar.Rootless.r28GradientIntegral_edge
#print axioms LocalStar.Rootless.r28GradientIntegral_energyOn
#print axioms LocalStar.Rootless.r28GradientIntegral_sampleSet
#print axioms LocalStar.Rootless.r28GradientIntegral_bounded_iff
#print axioms LocalStar.Rootless.r28PinnedIntegral_edge
#print axioms LocalStar.Rootless.r28Gradient_squareBound
#print axioms LocalStar.Rootless.r28PinnedIntegral_inverse
#print axioms LocalStar.Rootless.r28PinnedGradient_existsUnique
#print axioms LocalStar.Rootless.r28RealTail_iff_squareCauchy
#print axioms LocalStar.Rootless.r28PinnedTail_iff_squareCauchy
#print axioms LocalStar.Rootless.r28PinnedTail_iff_realTail
#print axioms LocalStar.Rootless.r28SquareCauchy_implies_lpo
#print axioms LocalStar.Rootless.r28SquareCauchy_iff_lpo_of_lifting
#print axioms LocalStar.Rootless.r28AllHaarRepresentable_iff_edgeContracts
#print axioms LocalStar.Rootless.r28AllHaarRepresentable_anchor_independent
#print axioms LocalStar.Rootless.r28AllHaarRepresentable_implies_lpo
#print axioms LocalStar.Rootless.r28AllHaarRepresentable_iff_lpo_of_choice
#print axioms LocalStar.Rootless.r28RangeGap_of_near
#print axioms LocalStar.Rootless.r28Near_of_rangeGap
#print axioms LocalStar.Rootless.r28RangeGap_iff_near_of_bounded
#print axioms LocalStar.Rootless.r28RangeGap_of_lpo_names
#print axioms LocalStar.Rootless.r28TailTight_iff_energyRangeGap
#print axioms LocalStar.Rootless.r28SquareCauchy_iff_rangeGap
