import Lean
import Rootless_Global.G752DecidableWitnessSelection
import Rootless_Global.G753RestrictedComparisonsAndEnergyModuli


open Lean Elab Command
set_option maxHeartbeats 0
namespace PhaseIIRev31Audit

def expected : List Name := [
  `Rootless_Global.G752DecidableWitnessSelection,
  `Rootless_Global.G753RestrictedComparisonsAndEnergyModuli
]

def allowed : List Name := [``propext, ``Quot.sound]

def usedConstants (ci : ConstantInfo) : Array Name :=
  ci.type.getUsedConstants ++ (match ci.value? (allowOpaque := true) with
    | some v => v.getUsedConstants
    | none => #[])

elab "#phaseIIRev31Audit" : command => do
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
  logInfo m!"PHASE II REV31 FAIL-CLOSED PASS: {seen.length} modules, {inspected} constants"
end PhaseIIRev31Audit

#phaseIIRev31Audit

#print axioms LocalStar.Rootless.r31PairDecode_index
#print axioms LocalStar.Rootless.r31DecidedCountableChoice
#print axioms LocalStar.Rootless.r31ExistsOrNone_of_lpo_uniqueBinary
#print axioms LocalStar.Rootless.r31ForallOrNot_of_lpo_uniqueBinary
#print axioms LocalStar.Rootless.r31Pi1CountableChoice
#print axioms LocalStar.Rootless.r31RealLe_decided_of_lpo
#print axioms LocalStar.Rootless.r31RCauchy_modulus_of_lpo_uniqueBinary
#print axioms LocalStar.Rootless.r31ModulusFreeComplete_of_lpo_uniqueBinary
#print axioms LocalStar.Rootless.r31ModulusSelection_of_lpo_uniqueBinary
#print axioms LocalStar.Rootless.r31ComparisonChoice_of_lpo_uniqueBinary
#print axioms LocalStar.Rootless.r31LocatedChoice_of_comparisonChoice
#print axioms LocalStar.Rootless.r31SequenceLifting_of_comparisonChoice
#print axioms LocalStar.Rootless.r31NearRange_modulus_of_lpo_uniqueBinary
#print axioms LocalStar.Rootless.r31TailCutModulus_of_lpo_uniqueBinary
#print axioms LocalStar.Rootless.r31HaarRepresentable_of_lpo_uniqueBinary
#print axioms LocalStar.Rootless.r31EnergySupData_of_lpo_uniqueBinary
#print axioms LocalStar.Rootless.r31BMC_of_lpo_uniqueBinary
#print axioms LocalStar.Rootless.r31BMC_iff_lpo_of_uniqueBinary
