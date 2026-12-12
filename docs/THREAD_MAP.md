# Current thread map and research navigation

Start with the [interactive thread explorer](THREAD_EXPLORER.html) (English, offline-capable). The [generated reconstruction report](../CURRENT_RELEASE_EVIDENCE/THREAD_RECONSTRUCTION/README.md) contains the complete count tables for ordinary threads, branches, disciplines and main routes. Both views use the same deterministic reconstruction, not separate editorial records of mathematical claims.

For a browser or AI agent, the [navigation index](../AI_INDEX.json) links the actual generated profile JSON, membership and frontier exports and reconstruction policy; the [reading protocol](../AI_ENTRYPOINT.md) explains how to combine them with exact types and premise reviews. No additional membership classification is introduced there.

## What is reconstructed

The mathematical baseline is HOST_0200c. The entire registered native source inventory and the current exported graph are examined, rather than only the endpoints of three selected main routes. The historical 70 ordinary thread IDs remain stable. Their English subjects, source-topic rules and branch structure are specified in the [reconstruction policy](../tools/fadenkarte/THREAD_RECONSTRUCTION_POLICY.json). There are 15 mathematical discipline views plus a separate audit/infrastructure view. Two additional ordinary threads and eight additional branches are proposed. All associations remain editorial candidates; historical associations are retained distinctly even when a current subject rule does not reconfirm them. The original registry and its review records are not overwritten.

A current association uses a matching module basename or at least two matching exported declaration-head names comprising at least one quarter of the extracted source heads. Branches are selected within the ordinary root scope and nested branch memberships are included in their parents. Rules match at token starts (CamelCase, acronym, separator and digit boundaries); the policy lists explicit compound exceptions. The [host review and independent countercheck](../RECOVERY_EVIDENCE/THREAD_REVIEW_0200d/README.md) record the correction. The rules are lexical subject indicators, not a proof of semantic equivalence, a mathematical classification of every theorem, or a full expert review of each module. Multiple memberships are allowed; unassigned modules remain an explicit review queue. Module association includes its exported narrative declarations, including auxiliary constructions. The report distinguishes directly matched and inherited-only links.

The two proposed ordinary extensions are:

- **T71 — Exact-to-continuum dynamics and semiclassical scaling.** The current adjacent-arity orbit and finite angle-comparison construction connect actual native iterates, exact comparisons and their separate classical realization. Examples: `LocalStar.Rootless.ff_foil_sturm_native_nonzero`, `LocalStar.Rootless.ff_foil_adjacent_actual_iterate` and `LocalStar.Rootless.ff_foil_adjacent_actual_read`. See the [mathematical core](MATHEMATICAL_CORE.md) and [continuum ledger](../CONTINUUM_RESEARCH/CNNA_CONTINUUM_FOIL_THREAD_MAP.md). O4 and O6 remain open.
- **T72 — Constructive control, preparation and reachable Response modes.** Explicit words and preparation certificates, delayed arrival and operational realizability are subjects distinct from an assumed physical state-selection law. Examples: `LocalStar.Rootless.p3ps_word_existing`, `LocalStar.Rootless.p3rq_exact_delayed_arrival` and `LocalStar.Rootless.p3wl_operational_bridge`. These are scoped native statements, not physical preparation or universal controllability claims.

T57 (measurement, records and reconstruction) now includes the decision-transfer and finite-prefix obstruction in the actual oscillator readout, including `LocalStar.Rootless.ff_foil_tap_record_decision_equiv` and `LocalStar.Rootless.ff_foil_tap_no_finite_dark_certificate`. A later proof can extend an existing thread rather than requiring a new ID. New candidates may be refined, merged or rejected after mathematical review.

## Exact graph frontiers versus editorial membership

An `N` is an exported declaration, `T` a type reference and `V` a value/proof reference. Direction is user → dependency. The [contracted kernel graph](../CURRENT_RELEASE_EVIDENCE/graph.tsv) can expand auxiliary references; the [full environment](../CURRENT_RELEASE_EVIDENCE/environment.tsv) has a larger scope and direct dependency fields. Neither source imports nor editorial subject associations are kernel edges. Verification and Pending are excluded from the narrative scope; the infrastructure view retains those modules as a distinct source inventory. The graph is induced on the retained narrative nodes: paths via excluded layers are not contracted. The existing test imports through `LocalStars/Core/LocalStar.lean` give 12 excluded bridging nodes; their separation requires a new Lean host build. See the [scope review](../RECOVERY_EVIDENCE/THREAD_REVIEW_0200d/README.md).

For any selected theorem set S, a V maximum has no distinct selected theorem reaching it along V edges in the induced narrative DAG. A T/V maximum uses the union of both edge kinds. Paths may pass outside the member set. A dependency cone is the union of selected targets and all reachable dependencies. All maxima are included in the explorer and TSV; the result table is paginated, never truncated. The generator verifies acyclicity, maximality, coverage by maxima and T/V-frontier containment in the V frontier. These are graph properties, not evidence that a research question is exhausted.

The three **selected main routes** retain the original Hilbert, order/complex/split and continuum target sets. Their exact cones are reproduced. **Expanded main candidates** add theorem nodes from directly matched ordinary subject scopes and recompute maxima; these are not newly approved positive targets. Cone overlap is a shared declaration count, not a semantic equivalence. The separate classical panel contains the 78 scoped-replayed comparison endpoints, without fabricated native graph connections.

Direct premise flags identify outer binders whose registry class is noncanonical or unresolved. They do not prove that a dependency's hypothesis remains undischarged in its caller. Absence of flags is not evidence of unconditional closure. Consult the [premise index](PREMISE_INDEX.md), [open points](OPEN_POINTS.md) and exact source statements.

## Evidence and regeneration

| File | Purpose |
|---|---|
| [Explorer](THREAD_EXPLORER.html) | All profiles, searchable/paginated full frontiers, module evidence, declaration inspection, T/V path witnesses and TSV download |
| [Report](../CURRENT_RELEASE_EVIDENCE/THREAD_RECONSTRUCTION/README.md) · [summary](../CURRENT_RELEASE_EVIDENCE/THREAD_RECONSTRUCTION/SUMMARY.json) | Current counts and input hashes |
| [Membership evidence](../CURRENT_RELEASE_EVIDENCE/THREAD_RECONSTRUCTION/MEMBERSHIPS.tsv) · [frontiers](../CURRENT_RELEASE_EVIDENCE/THREAD_RECONSTRUCTION/FRONTIERS.tsv) | Full candidate association and frontier records |
| [Original selected-route map](../CURRENT_RELEASE_EVIDENCE/FADENKARTE/FADENKARTE.md) · [original target config](../CURRENT_RELEASE_EVIDENCE/FADEN_CONFIG_CURRENT.json) | Preserved selected-route reference and historical membership snapshot; superseded for current ordinary-thread navigation |
| [Registry](../RESEARCH_REGISTRY.json.zip) · [knowledge base](../PHASE_II/KNOWLEDGE_BASE_REV43/README.md) | Mathematical status, exact types and established review provenance |

From the project root (no Lean recompilation needed):

```bash
python3 -B tools/fadenkarte/reconstruct_threads.py --check
python3 -B tools/fadenkarte/reconstruct_threads.py --json
python3 -B tools/project_statistics.py --check
```

After an intentional editorial update to the policy, run `python3 -B tools/fadenkarte/reconstruct_threads.py --write`, `python3 -B tools/project_statistics.py --write`, and `python3 -B docs/render_entrypoint.py`; refresh the release manifest. For a changed native source baseline, first obtain a fresh host graph and registry/export bindings through the [host workflow](../tools/host/README.md). The original `fadenkarte.py` tool remains available to reproduce the earlier selected-route view and its distinct selectors. Current editorial reconstruction is not a new Lean kernel test. Preserve obstructions, exact premises and earlier review decisions; never classify by phase chronology alone.
