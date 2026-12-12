import Lean
import Rootless_Global.G762NamedLocalEnergy

open Lean Elab Command
set_option maxHeartbeats 0
namespace PhaseIIRev35Audit

def expected : List Name := [
  `Rootless_Global.G760SigmaOneComprehension,
  `Rootless_Global.G761SigmaOneArithHierarchy,
  `Rootless_Global.G762NamedLocalEnergy
]

def allowed : List Name := [``propext, ``Quot.sound]

def usedConstants (ci : ConstantInfo) : Array Name :=
  ci.type.getUsedConstants ++ (match ci.value? (allowOpaque := true) with
    | some v => v.getUsedConstants
    | none => #[])

elab "#phaseIIRev35Audit" : command => do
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
  logInfo m!"PHASE II REV35 FAIL-CLOSED PASS: {seen.length} modules, {inspected} constants"
end PhaseIIRev35Audit

#phaseIIRev35Audit



#print axioms LocalStar.Rootless.r35LPO_of_sigmaOneComprehension
#print axioms LocalStar.Rootless.r35SigmaOneComprehension_of_lpo_uniqueBinary
#print axioms LocalStar.Rootless.r35markovReal_not_neg
#print axioms LocalStar.Rootless.r35markovReal_pos_iff
#print axioms LocalStar.Rootless.r35SigmaOneComprehension_of_positiveTrace
#print axioms LocalStar.Rootless.r35pos_iff_posGap
#print axioms LocalStar.Rootless.r35PositiveTrace_of_sigmaOne_lifting
#print axioms LocalStar.Rootless.r35PositiveTrace_iff_sigmaOne_lifting
#print axioms LocalStar.Rootless.r35ComparisonChoice_iff_sigmaOne_lifting
#print axioms LocalStar.Rootless.r35RealTailTight_of_sigmaOne_lifting
#print axioms LocalStar.Rootless.r35SigmaOne_exists_decided
#print axioms LocalStar.Rootless.r35SigmaOne_forall_decided
#print axioms LocalStar.Rootless.r35PiOne_comprehension
#print axioms LocalStar.Rootless.r35SigmaTwo_comprehension
#print axioms LocalStar.Rootless.r35PiTwo_comprehension
#print axioms LocalStar.Rootless.r35SigmaTwo_decided
#print axioms LocalStar.Rootless.r35PiTwo_decided
#print axioms LocalStar.Rootless.r35SigmaTwo_witnessChoice
#print axioms LocalStar.Rootless.r35PiTwo_witnessChoice
#print axioms LocalStar.Rootless.r35NamedPositiveTrace_of_sigmaOne
#print axioms LocalStar.Rootless.r35NamedComparisonTrace_of_sigmaOne
#print axioms LocalStar.Rootless.r35TailTight_of_namedEnergies_sigmaOne
#print axioms LocalStar.Rootless.r35TailTight_of_perPrecision_sigmaOne
#print axioms LocalStar.Rootless.r35TailTight_of_edgeNames_sigmaOne
