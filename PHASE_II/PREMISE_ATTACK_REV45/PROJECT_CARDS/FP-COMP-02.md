# FP-COMP-02 — Unrestricted constructive completeness versus tracked data

**Status:** protected separate research project, not an unproved premise promoted to a theorem. Related to the detailed older FR-ANA-006, which remains unchanged.

## Source definitions and known theorems

- `TreeR.UnrestrictedCompleteness`: a global completion claim for real Cauchy sequences from `TreeAnalysis.CompletenessScope`.
- `LocalStar.Energy.FormClosed b := CompComplete (formForm b)` in `LocalStar.FormClosedness`; the requirement is an explicit property of this chosen energy form.
- `TrackedCauchyTower` in `TreeAnalysis.CompletenessScope` supplies every individual Cauchy representative and a common modulus; `tower_limit` constructs its limit without appealing to unrestricted choice.
- `complete_of_exists_lift` in `LocalStar.CompCompleteness` handles a supplied fixed lifting, not a simultaneous global lift.
- G766 reuses Pi1-modulus selection with LPO + UBC in a specified branch; it does not prove unrestricted completeness unconditionally.

## Unresolved mathematical implication

Can the project construct limits for all admissible **untracked** real/energy Cauchy families using only the base type theory and existing number foundation? If not, what is the weakest exact additional selection or representation hypothesis? Do not replace `∀ CauchyFamily, ∃ limit` by a theorem with already given representatives or modulus.

## Critical falsification checks

- Reconstruct a putative proof's representative and modulus operations explicitly. Any use of pointwise existential representatives as a function is an unproved countable selection step unless a source lemma supplies it.
- Test b=0, degenerate energy forms, and form dependence; an `l²` equivalence is a conditional bridge, not a universal theorem.
- Separate sequential strong convergence, weak convergence and potential-level convergence.

## Why independent project

It crosses constructive analysis, quotients, energy-completion semantics and global Ω limits. A universal result requires more than the fixed-stage closure work now scheduled. Individual named traces, explicit towers, and local convergence theorems remain active, not protected.

## Resume / completion criterion

Reopen if a new uniformly constructive representation theorem emerges, if the selected Astra main thread provably requires this exact unrestricted claim, or by explicit user approval. Closure requires the exact unrestricted Lean signature plus kernel audit, or a sound formal separation result. Preserve the distinction between mathematical closure and user choice to defer.

**Astra:** verify the documented status and cite already formalized theorems only; no new unrestricted-completeness research.

## Rev46 clarification: D / V separation

**D — Global derivation:** The original deferred problem and any witness-proven sufficient antecedent remain out of Astra's independent proof scope. The existing 20 implication/equivalence theorems are indexed in the single active `ASTRA_PREMISE_SCOPE.json`, subject to their exact parameter conditions.

**V — Local occurrence discharge:** Removing this principle from a *particular named theorem* using explicit weaker assumptions, names, or certificates is allowed as a new candidate. This never licenses an unconditional proof of a deferred principle. Local proposals require semantic review; the action manifest alone cannot certify the conclusion.
