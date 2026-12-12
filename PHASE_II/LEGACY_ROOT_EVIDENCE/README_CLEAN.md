# Clean working project — current-state instructions

The native directory layout is ready for direct use. The toolchain in `lean-toolchain` is authoritative. Do not rebuild historical releases in order to validate a current delivery.

1. Run `python3 -B CLEAN_VERIFY.py` from the project root without Python optimisation. It checks the current file manifest, module inventory and source hashes, import closure, current source anchors and premise references, knowledge hash binding, research endpoints, latest host baseline and latest graph append. The standard checkpoint/append chain, frozen Phase-II source manifest and consolidation checks protect current retained provenance. Deep cold archive replay and historical builds are not part of this command.
2. Run `python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/knowledge.py validate` when checking the deterministic projection; regenerate with `build` after intentional registry changes. Source and generated data must agree.
3. For the actual Lean host run, use the [host workflow](tools/host/README.md) with the latest supplied baseline and a fresh external output directory. Preserve the compatible `.lake` cache. The normal workflow is an incremental integration followed by a separate isolated candidate check. A full release check is reserved for a deliberate release or changes that cannot safely be handled incrementally.
4. Return the new baseline, exact scoped graph and premise exports, axiom logs, candidate status and any necessary minimal source patch. Do not claim a new global export without one.

A static check, exact rational test, isolated kernel check and integrated host build have different meanings. A resource limit is not a PASS. See [validation policy](VALIDATION_POLICY.md), [current research findings](PHASE_III/Phase3_0123/RESEARCH_FINDINGS.md) and [Genesis guide](GENESIS_GUIDE.md).

The full original [historical clean README](PHASE_III/Phase3_0078/HISTORICAL_CLEAN_README_DE.md) is preserved as an archival document, not a current instruction. It contains revision-specific instructions that are not the current workflow. Existing machine keys and old report paths remain unchanged when needed by tools; their language is not a requirement for new files.

Current policy: new or revised human-readable documentation, handoffs and diagnostic labels are English. Immutable historical evidence and established machine keys remain byte-preserved.

Archive maintenance: see [ARCHIVE_MAINTENANCE.md](ARCHIVE_MAINTENANCE.md). Current incoming host evidence is staged in `NEXT_HOST_INPUT_3.0123/`; it has not yet been registered into the cumulative graph.
