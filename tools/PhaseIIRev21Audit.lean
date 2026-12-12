import Lean
import LocalStar.SymmetryThreeLetterSeparation
import LocalStar.UnaryFractionImage
import LocalStar.PrefixCompactnessCriterion
import TreeAnalysis.RayFiniteStageCriterion

open Lean Elab Command
set_option maxHeartbeats 0
namespace PhaseIIRev21Audit

def expected : List Name := [
  `LocalStar.SymmetryThreeLetterSeparation,
  `LocalStar.UnaryFractionImage,
  `LocalStar.PrefixCompactnessCriterion,
  `TreeAnalysis.RayFiniteStageCriterion
]

def allowed : List Name := [``propext, ``Quot.sound]

def usedConstants (ci : ConstantInfo) : Array Name :=
  ci.type.getUsedConstants ++ (match ci.value? (allowOpaque := true) with
    | some v => v.getUsedConstants
    | none => #[])

elab "#phaseIIRev21Audit" : command => do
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
  logInfo m!"PHASE II REV21 FAIL-CLOSED PASS: {seen.length} modules, {inspected} constants"
end PhaseIIRev21Audit

#phaseIIRev21Audit


#print axioms LocalStar.SymSep.swap01_involutive
#print axioms LocalStar.SymSep.swap01_injective
#print axioms LocalStar.SymSep.swap01_fixed_only_two
#print axioms LocalStar.SymSep.swap01_trivial_on_rationals
#print axioms LocalStar.SymSep.swap01_encode_posTwo_invariant
#print axioms LocalStar.SymSep.swap01_encode_posZero_not_invariant
#print axioms LocalStar.SymSep.swap01_no_equivariant_section
#print axioms LocalStar.NumRep.r202Numer_add_denom
#print axioms LocalStar.NumRep.r202Unary_numer_ne_neg_denom
#print axioms LocalStar.NumRep.r202Unary_fraction_image
#print axioms LocalStar.NumRep.r202Frac_eqv_preserves_unary_image
#print axioms RayUniform.r203Compact_finite_alphabet
#print axioms RayUniform.r203Compact_iff_finite_fan
#print axioms RayUniform.r203Fan_bounded
#print axioms RayUniform.r203Omega_not_fan
#print axioms RayOmega.r204FiniteStage_iff_bounded
#print axioms RayOmega.r204Zero_bounded
#print axioms RayOmega.r204Identity_unbounded
#print axioms RayOmega.r204ZeroTail_bounded
#print axioms RayOmega.r204IdentityTail_unbounded
#print axioms RayOmega.r204Cyl_mixed
#print axioms RayOmega.r204LevelPerm_not_invariant
#print axioms RayOmega.r204LevelPerm_preserves_iff
