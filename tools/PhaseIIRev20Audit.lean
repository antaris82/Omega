import Lean
import LocalStar.PresentedPrefixProfileFibres
import TreeAnalysis.RayEncodingSymmetry
import Rootless_Global.G743ScalarEnergyCompleteness

open Lean Elab Command
set_option maxHeartbeats 0
namespace PhaseIIRev20Audit

def expected : List Name := [
  `LocalStar.PresentedPrefixProfileFibres,
  `TreeAnalysis.RayEncodingSymmetry,
  `Rootless_Global.G743ScalarEnergyCompleteness
]

def allowed : List Name := [``propext, ``Quot.sound]

def usedConstants (ci : ConstantInfo) : Array Name :=
  ci.type.getUsedConstants ++ (match ci.value? (allowOpaque := true) with
    | some v => v.getUsedConstants
    | none => #[])

elab "#phaseIIRev20Audit" : command => do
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
  logInfo m!"PHASE II REV20 FAIL-CLOSED PASS: {seen.length} modules, {inspected} constants"
end PhaseIIRev20Audit

#phaseIIRev20Audit


#print axioms LocalStar.PresentedPrefix.r199NormalForm_profile
#print axioms LocalStar.PresentedPrefix.r199Pad_eval
#print axioms LocalStar.PresentedPrefix.r199Pad_profile
#print axioms LocalStar.PresentedPrefix.r199Nonzero_profile_iff
#print axioms LocalStar.PresentedPrefix.r199Zero_profile_all
#print axioms Ray.r200Encode_eq_of_digits
#print axioms Ray.r200Encode_constant_zero
#print axioms Ray.r200Encode_same_positive
#print axioms Ray.r200Encode_same_iff_positive
#print axioms Ray.r200Encode_rename_iff
#print axioms Ray.r200Encode_common_collision
#print axioms LocalStar.Rootless.r201OneEdge_scalarCauchy
#print axioms LocalStar.Rootless.r201OneEdgeComplete_iff_scalar
#print axioms LocalStar.Rootless.r201FiniteSupportComplete_iff_scalar
