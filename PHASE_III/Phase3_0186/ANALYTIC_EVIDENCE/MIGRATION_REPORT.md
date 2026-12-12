# Dot overnight DRP migration (3.0186)

## Evidence and scope

The complete original Dot delivery is retained in DOT_ORIGINAL, with Lean files stored as inert .upstream.txt. Its 15 source hashes and 183 distinct named axiom endpoints match the accompanying logs, which report isolated Lean 4.35.0 checks on 3.0177 plus overlays. None of those results is promoted to a new kernel result by this migration. All eight supplied Python scripts were replayed successfully; this is independent of Lean elaboration of the port.

## Native port

All fifteen modules are staged in Phase3_0186 with original mathematical names. Standard Nat indices and List.length were replaced by TreeN and LocalStar.countL, using existing intrinsic repeat/count lemmas, PathNaturals laws and primitive word count lemmas. Fixed constants are intrinsic paths, not a coercion from standard numbers. The old natural-number cast wrappers are reduced to existing intrinsic casts; the fixed-lag cast proof uses the same cast laws. Imports are mapped to actual phase modules. A reverse-of-repeat helper is the sole additional 0186 audit endpoint.

BankNoDrain and ProtectedBurst need selected prerequisites of the latest cumulative ProtectedBridge. Eleven public declarations (eight audited upstream theorems and three definitions) are appended to the existing 0184 module; sixteen additional private declarations complete that prerequisite closure. Thirty-three identical pre-existing private helpers are reused rather than copied. The former 0184 source is retained in the input archive; the remaining cumulative bridge results are not silently promoted. ProtectedBridge imports the older 0183 stationary port. The extended 0184 module and dependent 0185 modules must be rebuilt. No new axiom, choice, standard number carrier, mathlib import, placeholder or threshold rule is introduced in the staged sources by the migration. Static scans are not kernel checks.

## Research boundaries

Preserve the original analytic/native distinction: optimal open-port reserve discharge, inverse trace, local access attenuation, finite window indistinguishability, homometric sources, fixed positive readout limitations, calibrated protected bursts, and primitive-word finite tests. Rank and recurrence consequences on compatible Hilbert completions are analytical. These results do not prove exclusive events for arbitrary coherent sources, an intrinsic threshold, or DRP. Source imports are recorded in SOURCE_IMPORTS.tsv; they are not actual kernel T/V edges. Registry and canonical graph stay frozen pending real host exports.

## Validation

No local Lean executable was available. All 184 new-phase endpoints and 11 bridge-support endpoints require host validation. The 129 endpoints of 0185 are also not jointly host-confirmed in the supplied evidence. The historical 0184 host evidence remains authoritative for its original source hashes. A full host integration is required, not just detached checks of the new files. Do not repair a failure by weakening a theorem statement or adding axioms. Record any technical patch and its hashes.
