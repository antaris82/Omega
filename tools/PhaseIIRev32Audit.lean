import Lean
import Rootless_Global.G754DecidedChoiceExactStrength


open Lean Elab Command
set_option maxHeartbeats 0
namespace PhaseIIRev32Audit

def expected : List Name := [
  `Rootless_Global.G754DecidedChoiceExactStrength
]

def allowed : List Name := [``propext, ``Quot.sound]

def usedConstants (ci : ConstantInfo) : Array Name :=
  ci.type.getUsedConstants ++ (match ci.value? (allowOpaque := true) with
    | some v => v.getUsedConstants
    | none => #[])

elab "#phaseIIRev32Audit" : command => do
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
  logInfo m!"PHASE II REV32 FAIL-CLOSED PASS: {seen.length} modules, {inspected} constants"
end PhaseIIRev32Audit

#phaseIIRev32Audit

#print axioms LocalStar.Rootless.r32DecidedChoice_of_uniqueBinary
#print axioms LocalStar.Rootless.r32UniqueBinaryChoice_of_decidedChoice
#print axioms LocalStar.Rootless.r32DecidedChoice_iff_uniqueBinary
#print axioms LocalStar.Rootless.r32Pi1Choice_of_lpo_uniqueBinary
#print axioms LocalStar.Rootless.r32DecidedChoice_of_pi1Choice
#print axioms LocalStar.Rootless.r32Pi1Choice_iff_uniqueBinary_of_lpo
