import Lean
import Rootless_Global.G757EnergyTailLogicalDecision


open Lean Elab Command
set_option maxHeartbeats 0
namespace PhaseIIRev33Audit

def expected : List Name := [
  `Rootless_Global.G755FiniteArithHierarchy,
  `Rootless_Global.G756FiniteArithChoiceStrength,
  `Rootless_Global.G757EnergyTailLogicalDecision
]

def allowed : List Name := [``propext, ``Quot.sound]

def usedConstants (ci : ConstantInfo) : Array Name :=
  ci.type.getUsedConstants ++ (match ci.value? (allowOpaque := true) with
    | some v => v.getUsedConstants
    | none => #[])

elab "#phaseIIRev33Audit" : command => do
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
  logInfo m!"PHASE II REV33 FAIL-CLOSED PASS: {seen.length} modules, {inspected} constants"
end PhaseIIRev33Audit

#phaseIIRev33Audit

#print axioms LocalStar.Rootless.r33Sigma1_decided
#print axioms LocalStar.Rootless.r33Sigma2_decided
#print axioms LocalStar.Rootless.r33Pi2_decided
#print axioms LocalStar.Rootless.r33Sigma3_decided
#print axioms LocalStar.Rootless.r33Pi3_decided
#print axioms LocalStar.Rootless.r33Sigma2_choice
#print axioms LocalStar.Rootless.r33Pi2_choice
#print axioms LocalStar.Rootless.r33Sigma3_choice
#print axioms LocalStar.Rootless.r33Pi3_choice
#print axioms LocalStar.Rootless.r33Sigma2_markov
#print axioms LocalStar.Rootless.r33Pi2Choice_of_lpo_uniqueBinary
#print axioms LocalStar.Rootless.r33Sigma2Choice_of_lpo_uniqueBinary
#print axioms LocalStar.Rootless.r33DecidedChoice_of_pi2Choice
#print axioms LocalStar.Rootless.r33DecidedChoice_of_sigma2Choice
#print axioms LocalStar.Rootless.r33Pi2Choice_iff_uniqueBinary_of_lpo
#print axioms LocalStar.Rootless.r33Sigma2Choice_iff_uniqueBinary_of_lpo
#print axioms LocalStar.Rootless.r33Sigma2_characteristic
#print axioms LocalStar.Rootless.r33Pi2_characteristic
#print axioms LocalStar.Rootless.r33Sigma3_characteristic
#print axioms LocalStar.Rootless.r33Pi3_characteristic
#print axioms LocalStar.Rootless.r33NearRange_decided
#print axioms LocalStar.Rootless.r33TailTight_decided
#print axioms LocalStar.Rootless.r33TailTight_stable
#print axioms LocalStar.Rootless.r33NotForall_witness
#print axioms LocalStar.Rootless.r33NotNearRange_counterprecision
#print axioms LocalStar.Rootless.r33NotTailTight_counterprecision
