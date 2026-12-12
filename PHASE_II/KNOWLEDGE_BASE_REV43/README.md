# Composable research knowledge layer

[ORIENT-GENESIS](../../GENESIS_GUIDE.md) explains the common construction principles and existing mathematical threads. This directory is a deterministic projection of actual source and evidence, not a replacement for the Lean environment or an independent proof theory.

The [review protocol](../../AI_ENTRYPOINT.md) and [navigation index](../../AI_INDEX.json) route AI and human reviewers to these existing query tools and generated evidence; they do not duplicate or change the knowledge projection.

## Source of truth

Lean declarations, elaborated types and kernel axioms determine formal results. The registry records scope, premises, editorial thread membership and evidence. The current graph distinguishes actual type and proof/value dependencies from source-only references. Historical theorem snapshots and superseded records remain historical. Default search and assembly use active reviews; `INPUTS/SUPERSESSIONS.tsv` links exact review IDs, rejecting invalid, cyclic or cross-theorem substitutions. Do not infer mathematical equivalence from import or textual resemblance.

## Reading the exported research structure

[Premise index guide](../../docs/PREMISE_INDEX.md), [open points](../../docs/OPEN_POINTS.md), [detailed generated premise inventory](../../docs/OPEN_PREMISES.md), and [thread map guide](../../docs/THREAD_MAP.md) explain the scope and deterministic inspection of the same registry. They do not replace the exact sources or active reviewed records.

## Commands

```bash
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/knowledge.py validate
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/knowledge.py search 'Zorn'
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/knowledge.py assemble T39 T40 > /tmp/t39_t40_research.json
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/knowledge.py assemble K-ZORN --output /tmp/zorn_research.json
```

`build` regenerates the projection after changes to registry or source evidence; `validate` compares the current deterministic result. `GENERATED/VALIDATION_REPORT.json` binds the current inputs and projection. Rev44 reviewer rows, original scope, assumptions and countercases are retained; the original regression script remains available but routine validation need not replay old releases. R50 and later consolidated findings, conditional closure and open obligations remain distinct. The historical Rev38 `satzindex` was not a complete kernel graph. The HOST_0200 registry is now export-backed for 33,283 actual theorems plus four retained non-theorem anchors. The [current thread-map guide](../../docs/THREAD_MAP.md) links the reconstructed candidate navigation over the same graph. The original registry membership and selected-route view remain historical editorial references; older graph prefixes remain historical. The [current status record](../../CURRENT_RELEASE_EVIDENCE/STATUS.json) is authoritative for build/export scope; semantic classification and premise discharge are separate open work.

## Publication and Astra

Evidence bundles can assemble exact theorem types, assumptions, reviews, source anchors, relations and open questions. They do not automatically certify novelty, canonicity or semantic fidelity. Narrative drafts in `../MATHEMATICAL_NARRATIVES_REV44/` have their own scope contract. All current documentation and new reports use English; historical records and machine keys may remain in their original language. Astra Stage 1 receives code/environment only, not the guide or taxonomy. The strict narrative publication gate remains NOT_READY. The checkpoint release is READY_WITH_DECLARED_LIMITATIONS; mathematical completion remains OPEN. Both are explicitly separated in the generated validation report and the current registry status. Materialise the working registry from its ZIP before running these tools. No physical interpretation follows automatically from formal dependency relations.

The current-state validation policy is described in [VALIDATION_POLICY.md](../../VALIDATION_POLICY.md).
