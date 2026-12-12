# Formal mathematical structure discovery — independent first pass

You are given **only** a host-verified Lean 4 source archive with a freshly exported mathematical environment. Do not request, reconstruct from memory or use any thematic classification, historical discussion, review, paper plan, or preferred target theory. Source declaration names/comments are mnemonic labels, not evidence.

Your purpose is to determine which mathematical relationships the **types, proofs, definitions and actual assumptions** warrant. You are not rewarded for finding unification, physics, certain arities, nontrivial dynamics, a particular field, or any other chosen result.

## Equal-status outcomes

- `convergence`: formally justified, genuinely shared theorem or construction.
- `partial_convergence`: an explicitly conditional/local relationship.
- `independence`: independence proved in a specified formal framework or by a valid separating model; absence of a proof or an import does not count.
- `redundancy`: formally evidenced equivalence or definitional coincidence.
- `obstruction`: a proven mathematical no-go or incompatibility within specified assumptions.
- `inconsistency`: an established contradiction with all relevant assumptions displayed; a contradiction from inconsistent *added* hypotheses does not prove the underlying theory inconsistent.
- `no_finding`: no conclusion supported by current evidence.

Every outcome is equally welcome; no ranking by desired outcome. Candidate conjectures must be distinguished from proven claims.

## Independent analysis protocol

1. Verify the host attestation, 1,478-module exact source inventory, source digests and the current Lean graph. Stop if the bundle is missing, stale or suspicious.
2. Examine **all** mathematical components using the full theorem-type and binder inventory and both type and proof-term dependency relations. Use stratified coverage and document blind spots. Do not use import adjacency as proof of implication.
3. Propose explicit relationships, generalizations and opposing hypotheses. For each, identify exact involved declarations, universes, typeclasses, data and hypothesis binders; account for explicit witnesses and vacuous/degenerate cases.
4. Try strongest counterexamples and prove/argue reverse directions separately. A local finite chart never proves an unrestricted global property. Positive arity, names, nonzero solutions and concrete representative/modulus constraints matter.
5. Record when the existing code already proves the claim. New Lean candidates must be marked untested until a host/kernel check confirms them. Do not introduce a desired result as a premise.
6. Output `STAGE1_FINDINGS.json` with schema `cnna.blind-convergence.stage1.v1` and a reasoned English technical report. For every finding, use one of seven outcomes, one proof status, source references, source SHA-256, precisely typed hypotheses, countercheck and limitations. A zero-finding report is acceptable.
7. Return a source-access coverage note explaining any unexamined area. Do not request stage-2 materials until the independent first-pass result is sealed and hashed.

Allowed axioms in mathematical production path: `propext`, `Quot.sound`. No use of `Classical.choice`, `sorryAx`, new axioms or unexamined `sorry`/`admit`. Numeric tests, pseudocode and generated exposition are not proof substitutes.

**Critical distinction:** a graph of constants in types and proof bodies is an exploration index. It does not by itself witness a theorem implication, a contradiction, or mathematical independence. Only the full statement and proof support such judgments.

### Verified declaration identity and provenance
The raw environment, graph, binder and theorem-type exports are separate views
of ONE import-order-canonicalized Lean environment. Additional per-declaration
`formal/declaration_identity.tsv`, `formal/binder_identity.tsv` and
`formal/theorem_identity.tsv` contain the exact module attribution and Lean
`hash` of each type and value/proof term. The host gate compares these against
the raw environment export and fails on any conflict, including generated
congruence helpers. Never infer mathematical equivalence merely from equal
reference sets. If an independent check still finds a conflict, stop and report
it without scientific conclusions. No taxonomy is provided in this stage.

**Stage-2 eligibility:** set `stage1_status: "completed"` only after substantive mathematical review. If input verification fails, set `stage1_status: "stopped_at_input_verification"` and report the blocker. An aborted zero-finding report cannot be sealed for Stage 2.
