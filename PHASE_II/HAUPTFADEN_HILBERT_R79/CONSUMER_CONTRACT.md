# H-HILBERT — Data contract (R220)

**Historical R220 declaration-level graph:** `CURRENT_KERNEL/graph.tsv`, with provenance `CURRENT_KERNEL/PROVENANCE.json`. The current global graph is [0199R graph](../../CURRENT_RELEASE_EVIDENCE/graph.tsv) and the [current thread map](../../CURRENT_RELEASE_EVIDENCE/FADENKARTE/FADENKARTE.md). This older graph and its prefix are retained for integrity verification. N-nodes contain Lean declaration name, module, kind and import identification. T/V edges originate from the host environment export, not text search or imports.

**Source/import index at the historical R218 stage:** `R218_SOURCE_CURRENT/`. **Proof audit:** actual host profiles under `R218_SOURCE_CURRENT/`, `EVIDENCE/R218_HOSTLOGS.zip` and newer logs referenced there. **P55 backward cone:** computed on demand from `CURRENT_KERNEL/graph.tsv`, not stored as a second large edge copy.

The validator checks graph integrity, the complete P55 cone, actual V edges through G464/G449, source modules and current host profiles. No extra R72/R78 snapshot is included. A declaration-level graph replaces historical export files but not a full release audit.

Original command (native layout): `python3 -B PHASE_II/HAUPTFADEN_HILBERT_R79/verify_hilbert_mainthread.py`.

The current-state workflow checks the current graph, main-thread targets and latest host baseline. The R218-specific historical validation command above is optional, not part of routine CLEAN_VERIFY. See [validation policy](../../VALIDATION_POLICY.md).
