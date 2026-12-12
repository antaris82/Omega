# FP-LOG-01 — Constructive logical-strength and choice-separation research

**Status:** protected separate research project; not a newly proved independence claim. This dossier consolidates the existing detailed FR-LOG-001 through FR-LOG-004 and FR-META-005. The project is currently deferred.

## Exact formal objects (source authority)

- `TreeR.LPO`: all Boolean streams are either eventually witnessed `true` or everywhere `false`, as formulated in `TreeAnalysis.ApartnessStrength`.
- `TreeR.ChoiceNN`: for pointwise inhabited `P : TreeN → TreeN → Prop`, select an entire `f : TreeN → TreeN`, in `TreeAnalysis.CompletenessScope`.
- `TreeR.SequenceLifting K`: simultaneous Cauchy representatives of a sequence of real quotient classes.
- `r29UniqueBinaryChoice`, `r35SigmaOneComprehension`, `r31ComparisonChoice K` and `r34PositiveTraceChoice K`: source definitions in G751/G760 and predecessors. The registry and exact Lean types are authoritative; glosses below are not substitutes for those types.

## Kernel-supported dependencies

- G746: universal *rational* Ω TailTightness is equivalent to LPO, without asserting universal real TailTightness.
- G754: decided countable choice is equivalent to `r29UniqueBinaryChoice`; additional LPO is required for some Pi1 reversals.
- G760: `ComparisonChoice K ↔ SigmaOneComprehension ∧ SequenceLifting K`; the same conjunctive characterization holds for positive trace choice.
- G761: arithmetical Boolean syntactic comprehension extends to finite quantifier formula trees; it does not encode arbitrary propositions automatically.
- G765: representability principles close particular implications **under** SigmaOne comprehension and do not independently construct such presentations.

## Actual unsolved tasks

1. Determine whether LPO entails SigmaOne comprehension under the project's precise Lean typing and quotient restrictions.
2. Determine whether LPO entails `SequenceLifting K` for general `K` and for the actual `QStar` completion, distinguishing those quantifiers.
3. Examine `SigmaOneComprehension ⇒ UniqueBinaryChoice`; a derivation would collapse an apparent dependency, not prove independence.
4. If direct constructive proof fails, design a sound separation model meeting all assumptions actually present in the project's Lean setting.

## Strongest counterchecks and boundaries

- G746 rational equivalence is not a converse real lifting theorem.
- Finite or pointwise witness search is not general countable Prop-valued choice.
- Standard HA/Heyting arithmetic independence results cannot be transferred to Lean's dependent type theory without a sound semantic interpretation; literature is a **lead**, not a project proof.
- The existence of a conjunctive equivalence does **not** establish independence of its parts.

## Why deferred as an independent project

A complete answer would require general proof theory, models of dependent type theory, or a new constructive representative-selection mechanism, far beyond the repair of individual Ω theorems. A local named instance remains admissible independent research outside this protected universal question.

## Resume triggers and completion criterion

Reopen only on a concrete new project-native theorem or countermodel candidate, a proven inconsistency in an archived equivalence, or an explicit user decision to dedicate separate resources. Completion requires kernel-checked derivation in the intended theory or a formalized sound separating model; numerical tests or prose do not suffice.

**Astra:** `audit_todo`, `report_existing_proof` or `report_inconsistency` only; do not attempt any new proof or model for these universal questions.

## Rev46 clarification: D / V separation

**D — Global derivation:** The original deferred problem and any witness-proven sufficient antecedent remain out of Astra's independent proof scope. The existing 20 implication/equivalence theorems are indexed in the single active `ASTRA_PREMISE_SCOPE.json`, subject to their exact parameter conditions.

**V — Local occurrence discharge:** Removing this principle from a *particular named theorem* using explicit weaker assumptions, names, or certificates is allowed as a new candidate. This never licenses an unconditional proof of a deferred principle. Local proposals require semantic review; the action manifest alone cannot certify the conclusion.
