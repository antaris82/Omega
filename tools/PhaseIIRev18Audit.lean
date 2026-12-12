import Lean
import Rootless_Global.G736GreenPathPrefix
import Rootless_Global.G737GreenHullCodes
import Rootless_Global.G738GreenHullMetric
import Rootless_Global.G739PrimitiveCutClassification
import LocalStar.ResponseGenesisBirthPremiseReduction
import LocalStar.ProvenanceFixedLetters

open Lean Elab Command
set_option maxHeartbeats 0
namespace PhaseIIRev18Audit

def expected : List Name := [
  `Rootless_Global.G736GreenPathPrefix,
  `Rootless_Global.G737GreenHullCodes,
  `Rootless_Global.G738GreenHullMetric,
  `Rootless_Global.G739PrimitiveCutClassification,
  `LocalStar.ResponseGenesisBirthPremiseReduction,
  `LocalStar.ProvenanceFixedLetters
]

def allowed : List Name := [``propext, ``Quot.sound]

def usedConstants (ci : ConstantInfo) : Array Name :=
  ci.type.getUsedConstants ++ (match ci.value? (allowOpaque := true) with
    | some v => v.getUsedConstants
    | none => #[])

elab "#phaseIIRev18Audit" : command => do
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
  logInfo m!"PHASE II REV18 FAIL-CLOSED PASS: {seen.length} modules, {inspected} constants"
end PhaseIIRev18Audit

#phaseIIRev18Audit


#print axioms LocalStar.Rootless.r192PathPrefix_iff_count
#print axioms LocalStar.Rootless.r192PathPrefix_depth_le
#print axioms LocalStar.Rootless.r192PathPrefix_of_depth_le
#print axioms LocalStar.Rootless.r192PathPrefix_antisymm
#print axioms LocalStar.Rootless.r192Median_prefix
#print axioms LocalStar.Rootless.r192Prefix_code_eq
#print axioms LocalStar.Rootless.r193Position_spec
#print axioms LocalStar.Rootless.r193CodeValue_spec
#print axioms LocalStar.Rootless.r193CodeValue_eq_iff
#print axioms LocalStar.Rootless.r193HullRel_equivalence
#print axioms LocalStar.Rootless.r193HullEval_injective
#print axioms LocalStar.Rootless.r193HullEval_image
#print axioms LocalStar.Rootless.r194Min_left
#print axioms LocalStar.Rootless.r194Min_right
#print axioms LocalStar.Rootless.r194Min_greatest
#print axioms LocalStar.Rootless.r194Prefix_common_depth
#print axioms LocalStar.Rootless.r194CodeDistance_actual
#print axioms LocalStar.Rootless.r194CodeDistance_respects
#print axioms LocalStar.Rootless.r194PrimitiveAdjacent_iff_distance_one
#print axioms LocalStar.Rootless.r194CodeAdjacent
#print axioms LocalStar.Rootless.r194HullDistance_actual
#print axioms LocalStar.Rootless.r194HullAdjacent
#print axioms LocalStar.Rootless.r194TerminalMark_eval
#print axioms LocalStar.Rootless.r194Prefix_iff_distance_add
#print axioms LocalStar.Rootless.r194HullEval_unique
#print axioms LocalStar.Rootless.r194Inverse_overlap_unique
#print axioms LocalStar.Rootless.r195CutCount_natCast
#print axioms LocalStar.Rootless.r195Cut_eq_iff_counts
#print axioms LocalStar.Rootless.r195Cut_idempotent_iff_nodup
#print axioms LocalStar.Rootless.r195Cut_cross_zero_iff_disjoint
#print axioms LocalStar.PLie.r194Birth_card
#print axioms LocalStar.PLie.r194Birth_subset
#print axioms LocalStar.PLie.r194Birth_difference
#print axioms LocalStar.PLie.r194Birth_effective_noCard
#print axioms LocalStar.PLie.r194Birth_triplet_minimal
#print axioms LocalStar.Prov.r195Word_fixed_iff
#print axioms LocalStar.Prov.r195Equivariant_section_of_fixed_pair
#print axioms LocalStar.Prov.r195Equivariant_section_iff_fixed_pair
