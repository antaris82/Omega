# CNNA — Provenance Version 3.0200d

**Editorial edition: 2026-12-12, mathematical integration 3.0200, warning-free comparison revision 3.0200b and reproduced release HOST_0200c.** This editorial revision incorporates the 0200d documentation audit, not a new mathematical release or a claim of priority. The [audit report](RECOVERY_EVIDENCE/DOC_AUDIT_0200d/CLAUDE_TO_CHATGPT_PHASE3_0200d_DOCUMENTATION_AUDIT.md) and [editorial reconciliation](RECOVERY_EVIDENCE/DOC_AUDIT_0200d/RECONCILIATION.md) retain the original audit scope and explain the final wording. The research question and construction sequence are described in [Constructive Genesis](GENESIS_GUIDE.md); [README](README.md) is the canonical public overview; [AI_ENTRYPOINT.md](AI_ENTRYPOINT.md) and [AI_INDEX.json](AI_INDEX.json) route reviewers to the existing research and evidence network without duplicating it. These subsequent editorial additions on the public branch are not a new mathematical checkpoint. The tagged PDF preserves the original 3.0200d entrypoint. The [mathematical core](docs/MATHEMATICAL_CORE.md) identifies the decision-strength equivalences, the first working harmonic-oscillator comparison prototype with its dimensionless effective commutator scale, and the expressly open discrete–continuum conjecture.

## Project responsibility and AI assistance

**Jan Seeck** is the project initiator, editor and responsible human investigator. The principal AI-assisted contributors are recorded below using the model/agent labels supplied by the project initiator. They are historical project identifiers, not a claim about a provider's public model catalogue or the identity of the model generating this edition.

| Provider | Agent labels used in the project | Principal role |
|---|---|---|
| OpenAI | Sol 6.0 and 6.2; Dot | Mathematical exploration, Lean formalisation, architecture, integration, documentation; Dot also carried out independent computation and host-export work. |
| Anthropic | Claude, Opus 5.5 | Adversarial mathematical review, independent host validation and knowledge-base maintenance. |
| Harmonic | Aristotle | Early Lean-assisted formalisation, up to the end of Lean support available to this project, as reported by the initiator. |

These roles describe the collaborative development record; they do not assign every individual theorem to a model or claim external peer review. Formal evidence is bound to the actual Lean sources, elaborated types, toolchain and kernel/audit results, not to an agent's reputation. The model labels and endpoint of the Aristotle workflow are project-supplied attribution, not independently verified vendor release or discontinuation dates.

## Reference snapshot and evidence

The current 2,463-module native baseline is `HOST_0200`, pinned to Lean 4.35.0. The [status](CURRENT_RELEASE_EVIDENCE/STATUS.json), [registry](RESEARCH_REGISTRY.json.zip) and [knowledge projection](PHASE_II/KNOWLEDGE_BASE_REV43/README.md) are the current research authority. The fresh native host build, `lake check`, all libraries, audits and global exports passed; the downstream comparison build passed after an exact statement-preserving patch. All 101 endpoints are bound to [host profiles](RECOVERY_EVIDENCE/HOST_0200/ENDPOINTS.tsv). The subsequent [HOST_0200b review](RECOVERY_EVIDENCE/HOST_0200b/CLAUDE_TO_CHATGPT_PHASE3_0200b_HOST_RECONCILED_REVIEW.md) confirms the corrected warning migration: zero warnings, 78 classical profiles, and a 15,746-declaration audit. The independent full comparison export was resource-blocked (exit 143); its full-environment checker was not run. [HOST_0200c](RECOVERY_EVIDENCE/HOST_0200c/CLAUDE_TO_CHATGPT_PHASE3_0200c_RELEASE_HOST_REVIEW.md) subsequently reproduced all seven native export hashes and passed the independent scoped replay of all 78 classical endpoint closures in nine groups. See the [current evidence](CURRENT_RELEASE_EVIDENCE/CONSOLIDATION_VALIDATION.md) for retained evidence and omitted large payloads. See the [host review](RECOVERY_EVIDENCE/HOST_0200/CLAUDE_TO_CHATGPT_PHASE3_0200_SEMICLASSICAL_INTERFACE_HOST_REVIEW.md). Historical version fields preserve their original scope. The later [local comparison report](CURRENT_RELEASE_EVIDENCE/LOCAL_COMPARISON_REPORT.md) records the full imported-environment replay PASS on Brotkasten, with verified source and log bindings. The raw NDJSON is not included; its recorded digest is retained.

| Authority | Scope |
|---|---|
| [Host baseline](RECOVERY_EVIDENCE/HOST_0200/HOST_BASELINE.json) | Native registered source hashes and toolchain |
| [Current status](CURRENT_RELEASE_EVIDENCE/STATUS.json) | Actual global host and export status |
| [Registry and knowledge base](PHASE_II/KNOWLEDGE_BASE_REV43/README.md) | Formal signatures, reviewed semantic records, premises and open obligations |
| [Validation policy](VALIDATION_POLICY.md) | Meaning of checks, audit boundary and reproduction |
| [Current graph](CURRENT_RELEASE_EVIDENCE/graph.tsv) | Actual type/value dependencies, not chronological links |
| [Editorial audit](docs/EDITORIAL_REVIEW.tsv) · [Revision 2 delta](docs/EDITORIAL_REVISION_2.tsv) | Disposition of original documents and subsequent editorial changes |
| [Editorial archive index](docs/EDITORIAL_ARCHIVE_INDEX.tsv) | Original bytes of displaced/superseded documents, external archive |

## Historical Genesis

The initiator describes the programme as arising from several years of active discussion in online forums. Its conceptual prehistory includes earlier investigations and prototypes exploring constructions of natural, integer and rational numbers from primitive branching and word structures. Earlier formal work also existed; the history of CNNA as a whole must not be collapsed into the start of its present Foundation implementation.

The project initiator identifies **15 October 2026** as the starting date of the fresh Lean formalisation underlying the present Foundation. A public chronological anchor is [Astronews, *The Relational Spin Closure Hypothesis*, post #277 (post ID 156832)](https://www.astronews.com/community/threads/the-relational-spin-closure-hypothesis.12718/post-156832). The initiator reports that the forum's date tooltip displays **15 October 2026, 15:02**. This is the displayed time of the public record, not a measured timestamp of the first code edit. No timezone is assigned without verified source metadata. The permalink is supplied for independent inspection; direct retrieval of the post failed in an earlier editorial revision, so the displayed timestamp and post contents have not been independently rechecked here.

The Foundation was developed as an independent mathematical construction, rather than as a continuation of an already supplied standard number library. The project record identifies the associated paper as *Reconstructing Arithmetic from Finite Words: A Formal Study of Methods and Limits* and the associated source publication as the [Foundation repository](https://github.com/antaris82/b-ary_tree/tree/main/Topics/Foundation). The earlier project account describes their public presentation in the October 15 discussion. These bibliographic details are retained as reported project-history information. On 2026-12-11 the public Foundation README was retrieved through GitHub (blob `192b173febf6195938cbb6e685150832b11d56ee`). It identifies the Task-06 theme paper and frozen Lean 4.28.0 sources. This confirms the public source location, not the reported October timestamp. A separately verified publication date or DOI is not asserted. The paper and repository are distinct publication objects; the forum timestamp is not automatically their creation or publication timestamp.

The later interdisciplinary development reuses the resulting number carriers, word and list operations, and proof infrastructure. Its expansion through local response, global Omega, energy geometry and higher algebra belongs to the subsequent development history. This chronology is not a logical derivation graph: mathematical dependencies remain governed by the actual source signatures, proof terms, explicit premises and host evidence.


## Why the development trace matters

The discovery route is itself an object of investigation. It records which constructions became accessible, what additional information they required, and where alternative routes separated or joined. Retrospectively smoothing the corpus into selected final results can lose this information even when the remaining theorems are correct.

| Development record | Information preserved |
|---|---|
| Earlier definition or design | Documented starting point for a subsequent revision |
| Failed construction or proof attempt | Concrete attempt and observed limit, not yet an impossibility theorem |
| Proved obstruction or counterexample | Demonstrated boundary with explicit scope |
| Alternative construction or thread connection | Comparison of premises and actually witnessed relationships |
| Premise reduction | Proof that a particular additional premise is unnecessary in a specified construction |
| Certified approximation or error bound | Quantitative information about computational realisation |
| Candidate, open obligation or degenerate theorem | Accurate epistemic status rather than apparent completeness |

Historical discovery order and logical dependency order are different. The former is recorded through retained versions, reports, patches and checks; the latter through exact signatures and type/value dependencies. Chronology alone establishes neither mathematical dependence nor causality. A later shorter proof must not silently overwrite evidence of earlier work. The compact working corpus does not contain every historical file; indexed external evidence is referred to by path and hash. Missing evidence must not be described as present.

## Principle of preserving open threads

> No mathematical construction should be removed from the research corpus solely because its present relevance is unknown, it appears redundant, or a development attempt has so far failed.
>
> Classifying a construction as an obstruction, a dead end or a completed thread is not a final judgement on its future mathematical applicability.
>
> Later constructions, newly discovered relationships or corrected interpretations may reopen previously blocked threads.
>
> The existing thread taxonomy is a provisional orientation within the investigated mathematical corpus. It remains open to new relationships, mergers and reassessments. The [current reconstruction](docs/THREAD_MAP.md) recomputes candidate associations and exact relative frontiers from HOST_0200c, without changing mathematical status or the original review records.
>
> Erroneous constructions and proved obstructions must be preserved in a historically traceable form, marked according to their actual mathematical status.

This is a preservation principle, not a requirement to duplicate files or retain known false statements as productive theorems. Exact duplicate storage may be eliminated with a canonical reference and verified hashes. A faulty proof must not enter the productive corpus as a valid result. A superseded or withdrawn assertion remains traceable with its correction and scope; an impossibility theorem remains an impossibility theorem under its proved hypotheses. A thread closed under one set of assumptions may acquire a new branch under different assumptions, without invalidating the earlier result. Administrative closure, graph endpoint status and mathematical exhaustion are different notions.

## Publication and maintenance

The provenance version records the actual constructive route, including limitations and failed attempts. A verified snapshot is a separate scope-specific claim about source identity, build, axioms and evidence; a research atlas is a navigation view of the knowledge base. None certifies physical interpretation or novelty. The project is intended for expert examination and criticism, not as a substitute for mathematical physics or established foundations. AI-assisted development and internal review are not external peer review.

The [Foundation publication](https://github.com/antaris82/b-ary_tree/tree/main/Topics/Foundation) and two public split-complex projects are related comparison objects. Their external GitHub links are in the entrypoint. The pinned source port has its own provenance in [the bridge](CONTINUUM_RESEARCH/MATHLIB_BRIDGE/BRIDGE_CONTRACT.md); repository existence is not evidence that an unpinned future revision matches this project.

Use the knowledge base as the single authoritative source for current claims. Keep explanatory guides scoped to methodology and navigation. Do not copy rolling status tables into README, Genesis, or other overview documents. Historical evidence and phase-build Markdown are preserved at their own revision; exact duplicate bytes may be retained when separately bound by evidence manifests. Store displaced editorial originals once by content hash. The [historical root relocation table](PHASE_II/LEGACY_ROOT_EVIDENCE/ROOT_RELOCATIONS.tsv) preserves original names and frozen Rev10 checks. The [documentation audit](docs/EDITORIAL_REVIEW.tsv) records the disposition of every original Markdown file, including those explicitly exempted as phase evidence. The [duplicate inventory](docs/EXACT_DUPLICATES.tsv) records exact-byte groups rather than treating equal bytes as automatically disposable.

Before any public upload, confirm licence/rights, attribution and private data in raw logs, reviewer reports and archives. No upload is authorised by this package. The registry exceeds GitHub's regular 100 MiB file limit. The distribution contains [RESEARCH_REGISTRY.json.zip](RESEARCH_REGISTRY.json.zip), not a Git LFS pointer. Run `python3 -B tools/materialize_large_files.py` after extraction or clone to recover the exact working JSON. See [validation policy](VALIDATION_POLICY.md#distribution-and-working-tree). A snapshot identifier does not certify priority. Open premises and mathematical claims remain open until proved in scope.

The [historical evidence storage policy](CHECKPOINT/ARCHIVE_POLICY.md) identifies the externalised historical raw logs and superseded snapshots by their original paths and SHA-256 hashes. The companion archive is optional for current reproduction and supports byte-exact restoration of the pre-compaction tree.
