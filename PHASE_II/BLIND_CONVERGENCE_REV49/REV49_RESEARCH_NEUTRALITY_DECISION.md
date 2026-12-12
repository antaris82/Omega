# Rev49 — critical response to Claude's four findings

**Release status:** `HOST_OFFEN` because Lean/Lake is not installed in the artifact-building environment. Six exact staged Lean candidates G769–G774 were copied into a productive Library target and indexed, but **this integrated combination has not been kernel-built or audited**. Reuse external host verification only for the earlier, individually tested candidate files. No current graph is claimed until the new host export completes.

## 1. The 70 threads are unreviewed hypotheses

The old taxonomy is retained for comparison, not supplied to the Stage-1 researcher. The 85 review instances are not theorems and only cover T16–T18/T39–T43, whereas the 1,481 historical membership records and 61 subthreads are predominantly unreviewed. Stage-2 evaluation classifies their evidential strength rather than pretending they were already independently confirmed.

**Invariance test:** compare Stage-1 output SHA-256 before enabling Stage-2 input. Stage-1 source package allow-list includes only productive `.lean` files and current formal environment exports — not this document or research registry. It does not remove interpretive names from the Lean source itself; it does remove the stronger direct editorial framing.

## 2. Physically suggestive vocabulary

`K-PHYS`, `D-PHYS`, Born rules, POVM, detector substrates, causal language, growth/dynamics, `b=4` etc are **not** part of Stage-1 editorial input. In Stage 2, they must be tested as hypothesis claims and allowed to be unsupported, contradicted, outside current scope, or unreviewed. Words in Lean declaration names may remain suggestive and are not mathematical evidence. No physics target is required.

## 3. Convergence is not a mandatory outcome

The earlier imperative “Work toward convergence if worthwhile” is superseded. All seven outcomes have equal editorial status: convergence, partial convergence, independence, redundancy, obstruction, inconsistency and no finding. `independence` demands a genuine separation proof/model; `inconsistency` demands a verified contradiction within precisely specified assumptions. Neither is established merely by missing a cross-import or a failed Lean proof.

## 4. Environment freshness

`RESEARCH_REGISTRY.json` theorem index remains a Rev38 historical reference and **cannot serve as the Stage-1 theorem-type export**. Stage 1 starts only if the unified G769–G774 Lake integration has been host-confirmed and the current environment has been re-exported with the source module inventory (theorem types, binders, direct proof/type references, optional proved conditional implications). Direct source hashes and log checks gate the bundle. Typename matching does not establish mathematical implication.

## Release and start gates

- **Full publication/documentation gate:** not waived; independent review still needed for individual paper claims and narrative prose.
- **Exploratory Stage-1 gate:** can pass *without* reviewing all 70 proposed threads, because Stage 1 is genuinely thread-blind. **But** the integrated Lean host build and fresh code exports are mandatory.
- **Stage-2 gate:** requires committed and validated Stage-1 output, then tests *all* taxonomy statements encountered with explicit review-status labels. Editorial validation of the entire taxonomy is not a prerequisite, because the taxonomy is the object under test.
- **Any formal theorem closure:** must be newly kernel-verified with allowed axioms; status changes are not automatic from Astra text.

## Known limitations

The workflow cannot guarantee a researcher is free of all cognitive biases (Lean names still contain suggestive words, and a language model may know the area). This is mitigated by code-only input, a sealed independent first pass, adversarial counterexamples and equal-status outputs. The current parser cannot detect whether a plausible English summary accidentally added a condition; independent review remains mandatory.

## Legacy Rev40 tool constraint

The historical `tools/fadenkarte/rev40/run_offline.sh` hard-codes 1,472 modules and 60 subthreads. It is **not** part of Stage-1 formal export, both because it would now fail against the 1,478-module inventory and because it uses the editorial taxonomy. Host export runs the lower-level uncurated `gen_lean.py` reader and invokes **only** DepGraph, Klass and Discharge with real Lean. The former `Heads` pipeline reads a list of registry-selected premise heads and is also excluded from blind Stage 1. Stage 2 uses the preserved current 61-subthread knowledge projection as a hypothesis dataset instead. No new source-to-thread reassignment is claimed for G769–G774.

## Current theorem-type printing and adequacy

The host-generated `theorem_types.tsv` is **untruncated** pretty-printing of the elaborated Lean `ConstantInfo.type` in the fresh kernel environment; it is *not* an invertible raw-`Expr` serialization. A theorem's exact universe/implicit constraints must still be checked with `#check @...`, the binder export and source when materially decisive. In particular the source-name match alone does not validate an asserted scope. The standalone historical `satzindex` is never substituted for these records.

The historic Rev40 `Klass` printer truncated each binder type after 160 characters. Rev49 removes this **only in the generated host export file** by `uncap_current_binders.py`, leaving all previous project sources untouched. The current stage-1 binder data and theorem types are therefore displayed without that arbitrary length cap. Theorem printer readability does not replace the actual Lean elaborated binder/type checks.

## Stage-2 coverage validator

`validate_stage2_output.py` requires an explicit row for **all 70 thread IDs** and **all 61 subthread IDs**, accepting `not_assessed` as an honest status instead of falsely certifying semantic review. It also requires the 1,481 membership occurrences to be accounted for numerically (`checked` + `not_assessed`), without promoting uninspected rows. No result receives points for convergence. This is an *accounting* completeness check, not a proof of correctness.
