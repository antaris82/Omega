import Lean
import Rootless_Global.G749PinnedGradientGaugeEquivalence
import Rootless_Global.G750PerPrecisionRealRange

open Lean Elab Command
set_option maxHeartbeats 0
namespace PhaseIIRev29Audit

def expected : List Name := [
  `Rootless_Global.G749PinnedGradientGaugeEquivalence,
  `Rootless_Global.G750PerPrecisionRealRange
]

def allowed : List Name := [``propext, ``Quot.sound]

def usedConstants (ci : ConstantInfo) : Array Name :=
  ci.type.getUsedConstants ++ (match ci.value? (allowOpaque := true) with
    | some v => v.getUsedConstants
    | none => #[])

elab "#phaseIIRev29Audit" : command => do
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
  logInfo m!"PHASE II REV29 FAIL-CLOSED PASS: {seen.length} modules, {inspected} constants"
end PhaseIIRev29Audit

#phaseIIRev29Audit

#print axioms LocalStar.Rootless.r29IntegralOf_gradient
#print axioms LocalStar.Rootless.r29GradientOf_integral
#print axioms LocalStar.Rootless.r29GradientOf_bijective
#print axioms LocalStar.Rootless.r29GradientOf_rebase
#print axioms LocalStar.Rootless.r29IntegralOf_rebase
#print axioms LocalStar.Rootless.r29IntegralOf_energyOn
#print axioms LocalStar.Rootless.r29HaarRepresentable_gradient
#print axioms LocalStar.Rootless.r29HaarRepresentable_rebase
#print axioms LocalStar.Rootless.r29PerPrecisionApprox_of_names
#print axioms LocalStar.Rootless.r29PerPrecisionApprox_of_lifting
#print axioms LocalStar.Rootless.r29Near_of_lpo_perPrecision
#print axioms LocalStar.Rootless.r29RangeGap_of_lpo_perPrecision
#print axioms LocalStar.Rootless.r29TailTight_of_lpo_energyProfile
#print axioms LocalStar.Rootless.r29SquareCauchy_of_lpo_profiles
#print axioms LocalStar.Rootless.r29RangeGap_of_lpo_tests
