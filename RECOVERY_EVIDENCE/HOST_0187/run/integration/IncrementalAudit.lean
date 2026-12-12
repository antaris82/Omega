import Lean
import Phase3_0186.GenesisDRPAccessCondition
import Phase3_0186.GenesisDRPBankNoDrain
import Phase3_0186.GenesisDRPCorrelatedFeed
import Phase3_0186.GenesisDRPFivePulse
import Phase3_0186.GenesisDRPFixedLag
import Phase3_0186.GenesisDRPFixedReference
import Phase3_0186.GenesisDRPFixedWindow
import Phase3_0186.GenesisDRPHomometric
import Phase3_0186.GenesisDRPNightSupport
import Phase3_0186.GenesisDRPOrthogonalSource
import Phase3_0186.GenesisDRPPrimitiveRecurrence
import Phase3_0186.GenesisDRPPrimitiveSide
import Phase3_0186.GenesisDRPProtectedBurst
import Phase3_0186.GenesisDRPReserveTrace
import Phase3_0186.GenesisDRPStationaryContrast
import Phase3_0186.GenesisDRPTraceInversion

open Lean Elab Command
namespace Phase3MilestoneAudit

def expectedModules : List Name := [
  `Phase3_0186.GenesisDRPAccessCondition,
  `Phase3_0186.GenesisDRPBankNoDrain,
  `Phase3_0186.GenesisDRPCorrelatedFeed,
  `Phase3_0186.GenesisDRPFivePulse,
  `Phase3_0186.GenesisDRPFixedLag,
  `Phase3_0186.GenesisDRPFixedReference,
  `Phase3_0186.GenesisDRPFixedWindow,
  `Phase3_0186.GenesisDRPHomometric,
  `Phase3_0186.GenesisDRPNightSupport,
  `Phase3_0186.GenesisDRPOrthogonalSource,
  `Phase3_0186.GenesisDRPPrimitiveRecurrence,
  `Phase3_0186.GenesisDRPPrimitiveSide,
  `Phase3_0186.GenesisDRPProtectedBurst,
  `Phase3_0186.GenesisDRPReserveTrace,
  `Phase3_0186.GenesisDRPStationaryContrast,
  `Phase3_0186.GenesisDRPTraceInversion
]

def allowedAxioms : List Name := [``propext, ``Quot.sound]

def usedConstants (ci : ConstantInfo) : Array Name :=
  ci.type.getUsedConstants ++ (match ci.value? (allowOpaque := true) with
    | some v => v.getUsedConstants
    | none => #[])

def runFailClosed : CommandElabM Unit := do
  let env ← getEnv
  let modules := env.header.moduleNames.filter (fun m => expectedModules.contains m)
  let missing := expectedModules.filter (fun m => !modules.contains m)
  let unexpected := modules.filter (fun m => !expectedModules.contains m)
  let mut failures : Array MessageData := #[]
  if !missing.isEmpty then
    failures := failures.push m!"missing expected research modules: {missing}"
  if !unexpected.isEmpty then
    failures := failures.push m!"unexpected research modules not in manifest: {unexpected}"
  let mut inspected : Nat := 0
  let mut seen : List Name := []
  let mut axiomFree : Nat := 0
  let mut usesPropext : Nat := 0
  let mut usesQuotSound : Nat := 0
  for (n, ci) in env.constants.toList do
    let some idx := env.getModuleIdxFor? n | continue
    let some m := env.header.moduleNames[idx.toNat]? | continue
    if !(expectedModules.contains m) then continue
    inspected := inspected + 1
    if !seen.contains m then seen := m :: seen
    let axs ← liftCoreM (collectAxioms n)
    let bad := axs.filter (fun a => !allowedAxioms.contains a)
    if !bad.isEmpty then
      failures := failures.push m!"{n} (module {m}): forbidden axioms {bad}"
    if axs.isEmpty then axiomFree := axiomFree + 1
    if axs.contains ``propext then usesPropext := usesPropext + 1
    if axs.contains ``Quot.sound then usesQuotSound := usesQuotSound + 1
    if m.toString.startsWith "Phase3_" then
      match ci with
      | .axiomInfo _ => failures := failures.push m!"{n} (module {m}): axiom declaration"
      | .opaqueInfo _ => failures := failures.push m!"{n} (module {m}): opaque declaration"
      | _ => pure ()
      if ci.isUnsafe then
        failures := failures.push m!"{n} (module {m}): unsafe declaration"
      if (Compiler.implementedByAttr.getParam? env n).isSome then
        failures := failures.push m!"{n} (module {m}): @[implemented_by]"
      let cls := (usedConstants ci).filter (fun c => c.components.contains `Classical)
      if !cls.isEmpty then
        failures := failures.push m!"{n} (module {m}): direct Classical references {cls}"
  let empty := expectedModules.filter (fun m => !seen.contains m)
  if !empty.isEmpty then
    failures := failures.push m!"no constants for expected modules: {empty}"
  if inspected == 0 then
    failures := failures.push m!"no Research declarations inspected"
  if !failures.isEmpty then
    throwError (m!"INCREMENTAL FAIL-CLOSED: {failures.size} violation(s) across {modules.size} modules and {inspected} constants\n" ++
      MessageData.joinSep failures.toList "\n")
  logInfo m!"INCREMENTAL FAIL-CLOSED PASS: {modules.size} modules, {inspected} constants; \
    axiom-free {axiomFree}, propext {usesPropext}, Quot.sound {usesQuotSound}; \
    no other axioms; strict declaration-kind checks for Phase III"

elab "#phase3_milestone_audit" : command => runFailClosed

end Phase3MilestoneAudit

set_option maxHeartbeats 0 in
#phase3_milestone_audit
