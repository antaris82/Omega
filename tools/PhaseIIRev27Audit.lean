import Lean
import Rootless_Global.G745HaarTailStrength

open Lean Elab Command
set_option maxHeartbeats 0
namespace PhaseIIRev27Audit

def expected : List Name := [
  `Rootless_Global.G745HaarTailStrength
]

def allowed : List Name := [``propext, ``Quot.sound]

def usedConstants (ci : ConstantInfo) : Array Name :=
  ci.type.getUsedConstants ++ (match ci.value? (allowOpaque := true) with
    | some v => v.getUsedConstants
    | none => #[])

elab "#phaseIIRev27Audit" : command => do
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
  logInfo m!"PHASE II REV27 FAIL-CLOSED PASS: {seen.length} modules, {inspected} constants"
end PhaseIIRev27Audit

#phaseIIRev27Audit

#print axioms LocalStar.Rootless.r27RationalNear_of_lpo
#print axioms LocalStar.Rootless.r27NamedRealNear_of_lpo
#print axioms LocalStar.Rootless.r27TailTight_of_lpo_names
#print axioms LocalStar.Rootless.r27TailTight_of_lpo_lifting
#print axioms LocalStar.Rootless.r27TailTight_iff_exhaustion_near
#print axioms LocalStar.Rootless.r27TailTight_iff_exhaustion_cauchy
#print axioms LocalStar.Rootless.r27HaarRepresentable_iff_tail_of_choice
#print axioms LocalStar.Rootless.r27BMC_of_lpo_choice
#print axioms LocalStar.Rootless.r27BMC_iff_lpo_of_choice
#print axioms LocalStar.Rootless.r27RationalTailTight_of_lpo
#print axioms LocalStar.Rootless.r27TailTight_of_bmc
#print axioms LocalStar.Rootless.r27AllHaarRepresentable_of_lpo_choice
#print axioms LocalStar.Rootless.r27TailTight_bounded
#print axioms LocalStar.Rootless.r27RationalModulus_of_lpo_choice
#print axioms LocalStar.Rootless.r27RationalModulus_iff_lpo_of_choice
#print axioms LocalStar.Rootless.r27NestedBoundedResponseModulus_of_lpo_choice
#print axioms LocalStar.Rootless.r27NestedBoundedResponseModulus_iff_lpo_of_choice
