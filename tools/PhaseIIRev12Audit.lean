import Lean
import TreeNumbers.TriplePathDepthDistinct
import LocalStar.BarycentricTrackedFlowData
import LocalStar.BarycentricChoiceRetract
import LocalStar.ZornAssociativeObstruction
import Rootless_Global.G732PrimitiveCutMultiplicity

open Lean Elab Command
set_option maxHeartbeats 0
namespace PhaseIIRev12Audit

def expected : List Name := [
  `TreeNumbers.TriplePathDepthDistinct,
  `LocalStar.BarycentricTrackedFlowData,
  `LocalStar.BarycentricChoiceRetract,
  `LocalStar.ZornAssociativeObstruction,
  `Rootless_Global.G732PrimitiveCutMultiplicity
]

def allowed : List Name := [``propext, ``Quot.sound]

def usedConstants (ci : ConstantInfo) : Array Name :=
  ci.type.getUsedConstants ++ (match ci.value? (allowOpaque := true) with
    | some v => v.getUsedConstants
    | none => #[])

elab "#phaseIIRev12Audit" : command => do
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
  logInfo m!"PHASE II REV12 FAIL-CLOSED PASS: {seen.length} modules, {inspected} constants"
end PhaseIIRev12Audit

#phaseIIRev12Audit

#print axioms adv_ne23_of_gt
#print axioms LocalStar.SComplex.advSec_spec
#print axioms LocalStar.SComplex.adv_trackedFlowData
#print axioms LocalStar.SComplex.adv_toPoint_surjective
#print axioms LocalStar.SComplex.advRho_iota
#print axioms LocalStar.SComplex.adv_choiceNN_of_baryChoice
#print axioms LocalStar.SComplex.adv_baryChoice_iff_choiceNN
#print axioms LocalStar.Zorn.adv_assoc_sq
#print axioms LocalStar.Zorn.adv_no_additive_multiplicative
#print axioms LocalStar.Rootless.adv_trunc_drop
#print axioms LocalStar.Rootless.adv_cutProjection_commute_noNodup
