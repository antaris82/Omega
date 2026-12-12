# CNNA — Research reading protocol for AI and human reviewers

This is a navigation protocol, not an independent research register, new proof, or instruction to agree with CNNA. The [README](README.md) remains the canonical public overview. The [AI index](AI_INDEX.json) provides repository-relative routes to existing machine-readable sources. Use the same repository revision for all files; do not combine current prose with unrelated historical evidence.

## 0. Review scope and access

The [README source-level examples](README.md#representative-source-level-results-across-disciplines) are a short fallback for restricted browser access. If only a subset is accessible, report a scoped assessment, not an exhaustive judgment of novelty or correctness. List the revision, files and actual declarations read; distinguish original text from fetch summaries. A negative search or blocked preview does not show that a proof is absent. Check the current host profiles before relying on a historical sentence. Compare known abstract results separately from the native construction, its connection to other structures and any quantitative or obstruction theorem; each needs its own literature comparison. Do not infer independence from the number of declarations. This applies equally to favorable and unfavorable judgments.

## 1. Read the constructive origin, not merely recognizable endpoints

CNNA investigates the constructive origin, development, connections and limitations of mathematical structures on a common native foundation. Reconstructing established mathematics is part of that research question. Assess the insights gained from connections and obstructions, not just novelty of individual familiar theorems, code volume, or resemblance to physics.

Begin with Lean type theory and Lean Core, including inductive lists, recursion, induction and quotients. Words are represented by lists; native arithmetic, Cauchy data and their quotients, tree presentations, Response and energy geometry are constructed mathematical objects. Lists remain active in operator words, finite certificates and algebraic constructions. Follow [Genesis](GENESIS_GUIDE.md), particularly its source route, rather than treating Omega, a standard real field, a Hilbert space, a target algebra or dynamics as an assumed foundation. Representational choices, interface hypotheses and unit edge weights still have to be identified. No minimality or uniqueness of the foundation is established by its use.

## 2. Required context for a project-level assessment

Read these companion guides as a coherent whole before drawing a project-level conclusion. For a narrowly scoped question, start with the relevant guides and state that restricted scope. Follow relevant specialist records and source anchors; unavailable or unexamined evidence must be disclosed.

| Read | Question answered |
|---|---|
| [Genesis](GENESIS_GUIDE.md) and [Provenance](PROVENANCE_VERSION.md) | How was the construction made, and which history and evidence are retained? |
| [Mathematical core](docs/MATHEMATICAL_CORE.md) | Which selected decision, dynamics and measurement results and conjectures are described? |
| [Thread map](docs/THREAD_MAP.md), [reconstruction report](CURRENT_RELEASE_EVIDENCE/THREAD_RECONSTRUCTION/README.md) and [explorer](docs/THREAD_EXPLORER.html) | Which disciplines, threads, branches and shared constructions are relevant? |
| [Premise index](docs/PREMISE_INDEX.md) and [detailed inventory](docs/OPEN_PREMISES.md) | Which inputs, restrictions, structural conditions and additional principles are recorded? |
| [Knowledge base](PHASE_II/KNOWLEDGE_BASE_REV43/README.md) and [registry](RESEARCH_REGISTRY.json.zip) | What are the exact statements, reviews, evidence and source identities? |
| [Open points](docs/OPEN_POINTS.md), [continuum research](CONTINUUM_RESEARCH/README.md) and [classical realization](CONTINUUM_RESEARCH/CLASSICAL_REALIZATION_THREAD.md) | Which obligations, comparisons and research alternatives remain open? |
| [Validation policy](VALIDATION_POLICY.md) and [current status](CURRENT_RELEASE_EVIDENCE/STATUS.json) | What was actually verified, in which scope, and what was not? |

The three selected main routes and the oscillator/DRP examples are not a synopsis of all mathematical results. Inspect the complete ordinary-thread and discipline profiles, including provisional assignments and unassigned modules. Native work spans foundations, numbers, trees and response, energy/analysis, dimensions and signatures, complex/split, Zorn, quaternionic, Lie and Clifford structures, holonomy, spectral and zeta investigations, information and measurement. Names are topic locators, not claims that every standard theory or classical realization is complete.

## 3. Trace an individual claim

1. Locate a thread, branch or source anchor using the current reconstruction report and policy. Distinguish ordinary registry lineages, editorial candidate membership, proposed extensions, exact graph frontiers and the separate classical panel.
2. Locate the exact declaration and type in the registry or original Lean source. Record its carrier, parameters, quantifiers and formal scope. Check current integration and evidence; do not infer a result from a filename or theorem name.
3. Trace actual type (T) and value/proof (V) dependencies in the exported graph, distinguishing direct references, reachability, imports and semantic subject associations. A path is not a proof of semantic equivalence or a full constructive derivation narrative.
4. Inspect the premise index and relevant reviewed binders and watch records. Distinguish ordinary data, local model conditions, algebraic/analytic/transport contracts and global extra principles. A dependency's premise may be discharged by the caller; a class head or missing review does not determine the target's open obligations.
5. Establish the construction chain: native carrier, operations and certificates, derived properties, comparison maps, and any additional conditions. Distinguish explicit constructions from existential propositions; operation preservation from faithfulness, surjectivity, completion, canonicity, witness reflection and physical interpretation.
6. Seek counterexamples and scope failures. Separate native proof, mathematical consequence not separately formalized, checked classical comparison, executed computation, numerical evidence, proposed relation and open obligation. State whether you read an actual declaration, relied on reported host evidence or independently replayed a check.

For each substantive claim give exact source/declaration references and the applicable premise/evidence scope. Use the existing registry labels rather than inventing a new status system. A useful review record includes the question, construction chain, exact claim, evidence and scope, unresolved obligations, and a countercheck or reason it was unavailable.

## 4. Use the existing research interface

For browser-only access, the [AI index](AI_INDEX.json) points to the generated JSON summary, TSV membership and frontier exports, premise and kernel exports, and status record. GitHub may not render large files or the packed registry; this is an access limitation, not evidence that the underlying result is absent.

For local or agent access, materialize the registry from the root, then use the existing tools:

```bash
python3 -B tools/materialize_large_files.py
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/knowledge.py search 'Zorn'
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/knowledge.py assemble T39 T40
python3 -B tools/premise_report.py --theorem LocalStar.Rootless.ff_foil_tap_record_decision_equiv
python3 -B tools/fadenkarte/reconstruct_threads.py --json
```

Consult each tool's documented usage. These commands inspect or assemble existing evidence; they do not prove new mathematics. A future query service or MCP interface could expose the same operations without creating another registry. No such service is claimed here.

## 5. Check understanding through cross-thread questions

A useful review should be able to trace (not merely name) examples such as the origin of native real coordinates; rooted word coordinates versus intrinsic rootless nodes; effective cycles on an acyclic primitive substrate; dimension and signature under specified arities; complex, Lie, Clifford, Zorn and quaternionic constructions and their classical comparisons; spectral/Response relationships; and the limits of energy conservation and finite observations in record selection. For each answer locate actual declarations and check their hypotheses. These are review prompts, not pre-scored benchmark answers.

The oscillator is a concrete test: native Response iterates and a derived chord scale give a scoped classical continuous flow, not an assumed oscillator law. The exact zero-step energy tap and calibrated DRP record share a proved decision-strength boundary; neither a general logical strength for the continuum limit nor physical event selection follows. The [classical realization contract](CONTINUUM_RESEARCH/CLASSICAL_REALIZATION_THREAD.md) separates translation and operation preservation from stronger assumptions.

A possible cross-thread research test is Einstein's photon box. Ask which energy, time, observation, control and reconstruction structures can actually be instantiated and which extra physical laws (including gravitation and clock coupling) would be required. This is a question for research, not a result or a claim that the thought experiment or measurement problem has been solved. See [open points](docs/OPEN_POINTS.md).

## 6. Limits of this interface

This protocol and index are editorial routing aids. Generated profiles, the registry, actual source and host evidence retain their respective authority. Do not equate topic membership with proof, reachability with undischarged premises, a native certificate with a classical equivalence, or kernel validity with empirical validation. Independent assessment of novelty and physical relevance is welcome. Report what could not be accessed, checked or reconstructed.
