import Lean
import Rootless_Global.G759TailCounterprecision

open Lean Elab Command
set_option maxHeartbeats 0
namespace PhaseIIRev34Audit

def expected : List Name := [
  `Rootless_Global.G758PositiveTraceChoice,
  `Rootless_Global.G759TailCounterprecision
]

def allowed : List Name := [``propext, ``Quot.sound]

def usedConstants (ci : ConstantInfo) : Array Name :=
  ci.type.getUsedConstants ++ (match ci.value? (allowOpaque := true) with
    | some v => v.getUsedConstants
    | none => #[])

elab "#phaseIIRev34Audit" : command => do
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
  logInfo m!"PHASE II REV34 FAIL-CLOSED PASS: {seen.length} modules, {inspected} constants"
end PhaseIIRev34Audit

#phaseIIRev34Audit


#print axioms LocalStar.Rootless.r34PositiveTrace_of_comparisonChoice
#print axioms LocalStar.Rootless.r34ComparisonChoice_of_positiveTrace
#print axioms LocalStar.Rootless.r34PositiveTrace_iff_comparisonChoice
#print axioms LocalStar.Rootless.r34ZeroOrApart_of_positiveTrace
#print axioms LocalStar.Rootless.r34LPO_of_positiveTrace
#print axioms LocalStar.Rootless.r34LPO_of_comparisonChoice
#print axioms LocalStar.Rootless.r34ComparisonChoice_iff_LPO_of_uniqueBinary
#print axioms LocalStar.Rootless.r34RealTailTight_of_comparisonChoice
#print axioms LocalStar.Rootless.r34SquareCauchy_of_comparisonChoice
#print axioms LocalStar.Rootless.r34Counterprecision_not_tailTight
#print axioms LocalStar.Rootless.r34Counterprecision_of_not_tailTight
#print axioms LocalStar.Rootless.r34Counterprecision_iff_not_tailTight
#print axioms LocalStar.Rootless.r34TailTight_or_counterprecision
#print axioms LocalStar.Rootless.r34BoundedEnergy_no_counterprecision
