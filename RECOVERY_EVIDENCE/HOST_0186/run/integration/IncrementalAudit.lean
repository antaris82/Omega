import Lean
import Phase3_0184.GenesisDRPBatchCount
import Phase3_0184.GenesisDRPProtectedBridge
import Phase3_0184.GenesisDRPProtectedTrain
import Phase3_0184.GenesisDRPSharpPackets
import Phase3_0184.GenesisDRPStationaryMoments
import Phase3_0185.GenesisDRPCollectiveDelay
import Phase3_0185.GenesisDRPDarkReserve
import Phase3_0185.GenesisDRPDelayDilation
import Phase3_0185.GenesisDRPIntrinsicLists
import Phase3_0185.GenesisDRPLoadOptimality
import Phase3_0185.GenesisDRPMatchedLoading
import Phase3_0185.GenesisDRPMetastability
import Phase3_0185.GenesisDRPPhasePreparation
import Phase3_0185.GenesisDRPPhaseRelease
import Phase3_0185.GenesisDRPReadyCapacity
import Phase3_0185.GenesisDRPReservoirObstruction
import Phase3_0185.GenesisDRPReservoirPhase

open Lean Elab Command
namespace Phase3MilestoneAudit

def expectedModules : List Name := [
  `Phase3_0184.GenesisDRPBatchCount,
  `Phase3_0184.GenesisDRPProtectedBridge,
  `Phase3_0184.GenesisDRPProtectedTrain,
  `Phase3_0184.GenesisDRPSharpPackets,
  `Phase3_0184.GenesisDRPStationaryMoments,
  `Phase3_0185.GenesisDRPCollectiveDelay,
  `Phase3_0185.GenesisDRPDarkReserve,
  `Phase3_0185.GenesisDRPDelayDilation,
  `Phase3_0185.GenesisDRPIntrinsicLists,
  `Phase3_0185.GenesisDRPLoadOptimality,
  `Phase3_0185.GenesisDRPMatchedLoading,
  `Phase3_0185.GenesisDRPMetastability,
  `Phase3_0185.GenesisDRPPhasePreparation,
  `Phase3_0185.GenesisDRPPhaseRelease,
  `Phase3_0185.GenesisDRPReadyCapacity,
  `Phase3_0185.GenesisDRPReservoirObstruction,
  `Phase3_0185.GenesisDRPReservoirPhase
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
