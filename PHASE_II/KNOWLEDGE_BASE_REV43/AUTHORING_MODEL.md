# CNNA Knowledge-Base Architecture — Authored Facts and Derived Views

## Author once; derive many times

The current Rev43 code is a **transitional, lossless evidence projection**, not a claim that existing Registry and TSV authoring have already been unified. The long-term source-of-truth model is:

- `formal`: exact Lean declaration, type, source bytes/hash, transitively audited axioms and actual proof DAG; re-export after any productive source change.
- `editorial`: exactly one reviewed, stable-ID research record per claim, mathematical scope or relationship; reviews must be signed or attributed and cite a formal or documentary source.
- `derived`: generated search index, discipline/complex/thread/subthread views, Astra research bundles, and optional paper-supporting appendices. Never edit generated output.
- `authored manuscript`: research motivation, significance, novelty, literature assessment, abstract, introduction and conclusion. Do not generate these from a dependency graph as if they were formal consequences.

No translation is required to ingest older German mathematical notes. New machine-field names are language-neutral/English. Astra must write new reports in English, with qualified Lean witnesses and explicit uncertainty. Later papers are composed **from verified records** and then edited in English.

## Proposed stable record identities (future authored-source consolidation)

| Record type | Stable key | Required references |
| --- | --- | --- |
| Discipline | `D-*` | terminology, scope |
| Complex | `K-*` | one or more disciplines, non-exclusive membership |
| Thread | `Tnn` | complexes with roles per complex; reviewed target set |
| Subthread | `U-*` | typed parent (nested permitted), reviewed targets |
| Definition or theorem | fully qualified Lean name + source snapshot hash | elaborated type, binder roles, T/V DAG, axiom profile |
| Premise | stable premise ID/head + exact scoped occurrence | classification, proof/discharge, availability of required structure |
| Relationship | stable edge ID | typed ends, scope, **actual witness theorem** or candidate label |
| Future research | `FR-*` | precise question, context, missing proof, restart criterion |
| Publication bundle | stable selection ID | selected thread IDs, completeness status, editorial manuscript metadata |

## Invariants

1. Stable identifiers, no implicit rename-by-string-match. Aliases must be registered and retained in provenance.
2. Local structure inhabitance is not global existence; type parameter is not an independently proved premise.
3. Original theorem types control the statement. No natural-language theorem paraphrase can widen its quantifiers or assumptions.
4. Kernel-checked ≠ unconditionally true in every intended model ≠ scientifically original ≠ paper-ready.
5. A syntactic import or shared constant is not by itself a semantic bridge; research proposals stay candidates.
6. A thread can be in multiple complexes, with different roles; parent/child relations must remain acyclic.
7. Old and new module memberships are reviewed separately; unreviewed historical memberships never become approved merely through copying.
8. A manuscript evidence bundle is only as complete as its explicitly reviewed targets. Missing data must be visible rather than silently filled.
9. Generated projections have deterministic output hashes and must be regenerated on any input change.
10. Historical documentation stays intact until an independently checked replacement exists. Deletion is an explicit, separately audited cleanup decision.

## Astra preflight (not a translation gate)

**No Astra launch yet.** Required gates: all 70 thread target sets reviewed; old and new module memberships dispositioned; scoped noncanonical assumptions and planned Future Research cases explicit; current T/V graph and binder export matching the productive Lake source; English-language **output** contract; full provenance checks. Historical input may remain in German. G769/G770/G771 should be integrated once and the graph exported afterwards.

## What this release does **not** establish

- It does not semantically classify all previously unreviewed module memberships.
- It does not independently verify the external G769/G770/G771 kernel proof logs.
- It does not generate a full paper, a novelty claim, or scientifically justified prose from the old German files.
- It does not eliminate any premises or modify Lean mathematics.
