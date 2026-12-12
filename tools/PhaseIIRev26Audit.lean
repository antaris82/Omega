import Lean
import Rootless_Global.G744HaarCompletionRangePrinciples

open Lean Elab Command
set_option maxHeartbeats 0
namespace PhaseIIRev26Audit

def expected : List Name := [
  `Rootless_Global.G744HaarCompletionRangePrinciples
]

def allowed : List Name := [``propext, ``Quot.sound]

def usedConstants (ci : ConstantInfo) : Array Name :=
  ci.type.getUsedConstants ++ (match ci.value? (allowOpaque := true) with
    | some v => v.getUsedConstants
    | none => #[])

elab "#phaseIIRev26Audit" : command => do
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
  logInfo m!"PHASE II REV26 FAIL-CLOSED PASS: {seen.length} modules, {inspected} constants"
end PhaseIIRev26Audit

#phaseIIRev26Audit

#print axioms LocalStar.Rootless.r26EdgeDecode_surj
#print axioms LocalStar.Rootless.r26EdgeDecode_index
#print axioms LocalStar.Rootless.r26EdgeNaming_iff_sequenceLifting
#print axioms LocalStar.Rootless.r26HaarRepresentable_iff_names_sup
#print axioms LocalStar.Rootless.r26HaarRepresentable_iff_names_locatedTail
#print axioms LocalStar.Rootless.r26TailTight_exhaustion
#print axioms LocalStar.Rootless.r26HaarRepresentable_of_choice
#print axioms LocalStar.Rootless.r26HaarRepresentable_iff_tail_of_choice_lifting
#print axioms LocalStar.Rootless.r26HaarRepresentable_unique
#print axioms LocalStar.Rootless.r26TailTight_energy_exists_of_choice_lifting
