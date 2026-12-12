import Lean
import LocalStar.ZornNormalizationIsomorphism

open Lean Elab Command
set_option maxHeartbeats 0
namespace PhaseIIRev23Audit

def expected : List Name := [
  `LocalStar.ZornNormalizationIsomorphism
]

def allowed : List Name := [``propext, ``Quot.sound]

def usedConstants (ci : ConstantInfo) : Array Name :=
  ci.type.getUsedConstants ++ (match ci.value? (allowOpaque := true) with
    | some v => v.getUsedConstants
    | none => #[])

elab "#phaseIIRev23Audit" : command => do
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
  logInfo m!"PHASE II REV23 FAIL-CLOSED PASS: {seen.length} modules, {inspected} constants"
end PhaseIIRev23Audit

#phaseIIRev23Audit


#print axioms LocalStar.Zorn.c_diag
#print axioms LocalStar.Zorn.c_diagNorm
#print axioms LocalStar.Zorn.addG_smulG_zero
#print axioms LocalStar.Zorn.diagG_transport
#print axioms LocalStar.Zorn.diagG_norm
#print axioms LocalStar.Zorn.toZ8_diagZ
#print axioms LocalStar.Zorn.diagZ_transport
#print axioms LocalStar.Zorn.diagZ_norm
#print axioms LocalStar.Zorn.diagZ_one
#print axioms LocalStar.Zorn.diagZ_add
#print axioms LocalStar.Zorn.diagZ_inverse
#print axioms LocalStar.Zorn.zmulSZ_iso_standard
#print axioms LocalStar.Zorn.zmulSZ_normIso_standard_iff
#print axioms LocalStar.Zorn.zmulSZ_iso_pair
#print axioms LocalStar.Zorn.diagZ_smul
