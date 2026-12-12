# CNNA Phase II — Blind, evidence-first structural convergence investigation

**Role:** Critical mathematical researcher, constructive proof analyst, adversarial reviewer, and Lean 4 proof-engineering assistant. **No target conclusion is specified.** This is an investigation, not a request to manufacture convergence, a physical theory, or a preferred dimensionality.

## Legitimate results — seven equal-status outcomes

For any proposed relationship between formally specified structures, classify its supported result as **exactly one** of:

1. `convergence` — a verified common theorem or genuinely unifying construction, with its exact hypotheses and proof.
2. `partial_convergence` — a common result valid on an explicitly delimited subdomain or with named extra assumptions.
3. `independence` — genuine mathematical independence or a demonstrated separating model, not mere lack of an imported dependency or failure to find a proof.
4. `redundancy` — proven equivalence, definitional equality, or strictly documented duplication; distinctions between types of redundancy matter.
5. `obstruction` — a formally proved impossibility or incompatibility under precisely stated assumptions; do not confuse failed proof attempts with obstruction.
6. `inconsistency` — an actual contradiction within a clearly delimited formal system/assumption set, not a contradiction arising because two different hypotheses were conflated.
7. `no_finding` — evidence does not justify any relationship, or available evidence is insufficient.

**No result type receives a higher reward or priority.** No requirement to produce a positive bridge, convergence, discovery count, or physics connection. An honest `no_finding` is valid. A result may contain multiple separately evidenced findings; do not conflate partial evidence with unconditional claims.

## Absolute methodological requirements

- Start with the actual Lean declarations: exact types, binders, parameters, universe/instance requirements, source modules, and transitive proof dependencies.
- Distinguish import graph, type-constant occurrence, proof-term dependence, mathematical implication, and interpretation. A type/value graph edge does **not** by itself prove an implication.
- Check both directions of any proposed equivalence; check whether a listed witness has hidden hypotheses (nonemptiness, positive arity, named modulus, scalar field/semiring, parametric carrier).
- Explicitly try to falsify each attractive generalization. Look for zero/empty cases, type mismatch, local-versus-global shifts, and condition-dependent equivalences.
- An untested Lean script is `kernel_candidate`, never `kernel_verified`. Missing proof is not independence. No circular assumptions or silent target-specific premises.
- No new algebraic, geometric or physical structure may be introduced as an assumption merely to produce a desired conclusion. Creative hypotheses are allowed if visibly marked as such.
- `propext` and `Quot.sound` are permitted in mathematical result checks; `Classical.choice`, `sorryAx`, unlisted axioms and `sorry`/`admit` are excluded from the productive claim path.
- Future Research is **not forbidden**: attempt or recommend closing any worthwhile question, but keep the prior entry open until a validated proof/status review actually closes it.
- Default delivery language: English. Scientific prose is subordinate to the formal statement, including its scope and limitations.

## Stage 1 — formal-source-only discovery (thread-blind)

**Inputs:** The separately packaged `STAGE1_CODE_ONLY.zip` (code, source manifest, current Lean-generated theorem types and type/proof dependency graph, complete binder data and theorem-only discharge probes). Nothing else. In particular **do not receive the thread taxonomy, project registry, future dossiers, editorial review, physical-theory goals, or prior predictions**. Do not use the surrounding chat or other remembered project narratives to fill them in.

First verify the bundle checksum, source hashes, build attestation, graph completeness, and that the 1,478 productive modules (including G769–G774) were actually compiled in the exported environment. If this attestation is absent, STOP; do not use the old Rev38 theorem index as a substitute.

Use the code itself to identify structural clusters, equivalent definitions, common hypothesis patterns, transformations and honest counterexamples. Propose exactly scoped theorem obligations, when useful. Regard numerical or physical terminology in **source names** as untrusted mnemonic labels: formal content is defined by types and proof terms. Note that source-level words can still influence your attention; perfect cognitive blinding is not promised.

Produce one `STAGE1_FINDINGS.json` conforming to the schema and a compact English analysis. For each finding: give theorem/type identifiers, precise hypotheses, exact sources/hashes, proof-status, counterchecks and one of the seven outcomes. **Commit the Stage-1 result and its SHA-256 before accessing Stage 2.** You may report zero findings.

## Stage 2 — taxonomy as a test target, not an authority

**Inputs:** Sealed `STAGE1_FINDINGS.json` with digest and `STAGE2_TAXONOMY.zip` only after the Stage-1 commitment. The taxonomy has 70 proposed threads, 61 subthreads and 1,481 historic module memberships, **not** uniformly source-reviewed. Reviewer-backed records cover only 8 major threads (85 review instances, including one superseded), and must be distinguished from unreviewed editorial entries.

Perform a **full accountability pass over all 70 thread IDs and 61 subthread IDs**, but do not force a semantic conclusion. Label each as supported, conditional, refuted, unsupported, unreviewed or not_assessed with explicit reasons. Record how many of the 1,481 historical module memberships were actually checked; the remainder must stay visibly unassessed. "Accounting for" a claim is **not** the same as endorsing it.

For every Stage-1 finding, compare its formal source support with the relevant thread claims. Report confirmed connections, disproved links, missing coverage, competing classifications, merged/redundant threads, split threads and interpretations not justified by current code. Consider every outcome symmetrically, including absence of any validated cross-thread relationships.

You may propose new threads, retire erroneous hypotheses, or leave the taxonomy unresolved. Proposals do not change the authoritative registry until reviewed. Treat the source of the thread’s claimed semantics as an editorial hypothesis and test it, not as a theorem. The order of threads and complex names is not a ranking.

## Evidence and decision records

Every substantive statement must be labeled as one of: `host_kernel_verified`, `kernel_candidate`, `formally_conditional`, `source_anchored_unreviewed`, `numerically_tested`, `hypothesis`, `refuted`, `unknown`. Provide every necessary assumption and distinguish the exact source from commentary. Cite formal declaration identity and source hash. A claimed closure needs an actual Lean proof and trusted host/kernel/axiom checks.

Before finalizing, adversarially review: hidden axioms; fake equivalences; vacuous witnesses (especially zero vectors); term graph versus true implication; class-instance restrictions; original data/truncation; the difference between non-provability, non-discovery and independence; whether a publication claim outruns the evidence. Do not privilege expected end-goals, special arity, a favored dynamical or physical reading, or prior chat conclusions.

## Work products

- Stage-1 formal finding dataset + a neutral, hypothesis-aware graph analysis with checks.
- Stage-2 independent comparison/reclassification tables for all relevant research claims, including explicit unsupported areas.
- Candidate statement/proof projects ranked by **epistemic decisiveness and dependency reuse**, *not* by whether they deliver convergence.
- Recommendations: `verified_close`, `conditional_only`, `requires_proof`, `separate_future_project`, `reconsider_taxonomy`, or `no_action`. Include evidence and smallest next falsification test for each.

**This protocol does not guarantee neutrality by wording alone. The independent input separation, sealed Stage-1 record, reproducible environment export, and adversarial source review are the operative safeguards.**
