# Omega-Tree

**Provenance Version 3.0200d · READY — Verified Research Checkpoint · Lean 4.35.0**  
**12 December 2026**

**Jan Seeck — project initiator and editor.** AI-assisted research with OpenAI (Sol 6.0 and 6.2, Dot), Anthropic (Claude, Opus 5.5), and Harmonic (Aristotle, until the end of Lean support in the project workflow). Project-supplied labels and roles are documented in [Provenance Version](PROVENANCE_VERSION.md#project-responsibility-and-ai-assistance).

> **Reading and review requirement — including AI agents.** Start with the [research reading protocol](AI_ENTRYPOINT.md) and its [machine-readable navigation index](AI_INDEX.json). The README and checkpoint PDF are navigation aids, not a sufficient basis for an assessment of Omega. AI agents evaluating the project must also examine the accompanying documentation as a whole: [Genesis](GENESIS_GUIDE.md), [Provenance](PROVENANCE_VERSION.md), [Mathematical Core](docs/MATHEMATICAL_CORE.md), [Validation Policy](VALIDATION_POLICY.md), [Knowledge Base and Registry](PHASE_II/KNOWLEDGE_BASE_REV43/README.md), [Thread Map](docs/THREAD_MAP.md), [Premise Index](docs/PREMISE_INDEX.md), [Open Points](docs/OPEN_POINTS.md), [Continuum Research](CONTINUUM_RESEARCH/README.md), and the [current host evidence](CURRENT_RELEASE_EVIDENCE/STATUS.json). Follow their relevant source anchors, hypotheses, dependency paths and supplementary evidence. Distinguish what was read from what was independently checked; disclose any unavailable or unexamined material. This requirement concerns completeness of context, not agreement with the project's conclusions.

## Why this project?

**Research objective.** Omega does not primarily seek to invent new mathematical structures or to reprove familiar theorems for their own sake. It reconstructs and connects established mathematics on a common constructive foundation to gain insight into their relationships, formation conditions, preserved and lost information, and additional logical requirements. Known structures serve as comparison and identification targets; they are not automatically premises of their construction. Historical provenance records the investigated routes, including failures and alternatives; logical provenance records actual definitions, premises and proof dependencies. This is the purpose of the Provenance Version.

**Current research focus.** The principal candidate contributions concern the measurement problem, the detector response principle (DRP), and their connection to Response-derived oscillator dynamics. The harmonic-oscillator equation is not imposed as an evolution law: the specified native Response iterates, their derived overlap and chord scale, and the transported arity limit give the classical oscillator identification. The same constructed plane supplies the energy tap whose universal exact zero/positive decision has the logical strength of the calibrated DRP record. The arity limit and elapsed-time parametrisation have stated hypotheses; neither unique time nor an event-selection law is derived. The novelty of these connections relative to the literature remains to be assessed.

Can mathematical structures used in mathematical physics be reconstructed from a small, explicit set of starting data, rather than supplied as target axioms? CNNA grew out of several years of active forum discussions and earlier prototypes, followed by the present Foundation formalisation (October 2026). From type theory, finite words, lists and project-specific number carriers, the research developed local and global tree response, energy geometry, operator algebra and continuum comparisons. It studies constructions, dependencies, quantitative guarantees and obstructions, not a completed physical theory. See [Provenance Version](PROVENANCE_VERSION.md) for the documented history and verification scope.

**Starting point.** A central motivation was the difficulty of making transitions between mathematical disciplines explicit: finite to infinite, discrete to continuous, algebra to analysis, and constructive to classical reasoning. CNNA makes selected transitions into specified comparison maps, certified approximations or proved obstructions on a common native foundation. This removes substantial difficulties in the documented cases: a finite exact angle comparison replaces unbounded refinement, the oscillator flow is linked to actual Response iterations, and the decision strength of calibrated measurement records is identified. These are scoped mathematical gains, not a resolution of all such transitions.

## A constructive research network

The common starting point is not the tree itself: Lean type theory, finite words represented by lists, structural recursion, native arithmetic and explicitly tracked completion data give rise to the tree presentations and Response interfaces. The native constructions use Lean Core but do not import ready-made Mathlib target structures. Words and lists remain operative in later certificates and operator constructions. The research network connects algebraic (including complex/split, quaternionic, Zorn, Lie and Clifford), geometric (dimension, signature, Lorentz and holonomy), analytic, spectral/zeta and information/measurement investigations. These are subjects of scoped constructions and proofs, not a claim that every corresponding classical theory is complete. Follow the [full discipline and thread profiles](CURRENT_RELEASE_EVIDENCE/THREAD_RECONSTRUCTION/README.md), [premise index](docs/PREMISE_INDEX.md) and exact source declarations to reconstruct their provenance; the three selected main routes are not the boundary of the project.

## The complement network

In the constructed Response interfaces, a region is represented by a cut of a shared carrier, not an isolated primitive system. Each admissible cut with the specified projection structure gives a projection $P_a$ and a complement $Q_a=I-P_a$. Their relations across different cuts define the complement network; the primitive Ω tree remains acyclic. Full chart changes and disjoint-cut reconstruction are examples of derived structure, not assumed dynamics. See [the Genesis guide](GENESIS_GUIDE.md#8-the-complement-network-and-the-continuum-interface).

## Related public projects

[Foundation — arithmetic from finite words](https://github.com/antaris82/b-ary_tree/tree/main/Topics/Foundation) · [Split-Complex Lorentzian Kinematics](https://github.com/antaris82/Split-Complex-Lorentzian_Kinematics) · [Split-Complex Lorentz Dynamics](https://github.com/antaris82/Split-Complex_Lorentz_Dynamics). The latter two are Mathlib comparison projects; the native CNNA core does not import them.

## Executable construction and scope

**An algorithmic construction, not a collection of proofs or a numerical model.** The native project constructs its mathematical objects and operations in Lean on its own number carriers, rather than taking them from Mathlib. Its data-producing procedures are executable in Lean for supported inputs; theorems certify their properties. Exact finite arithmetic and certified approximations belong to the same construction. This is not a floating-point simulation of a hypothesized physical system. The native Sturm comparison has been executed on the host for six cases; unary arithmetic can make even finite inputs expensive. Infinite objects are represented by mathematical data and functions, not exhausted by a finite computation. Propositional existence, conditional results and LPO-equivalent universal decisions do not themselves supply executable witness-selection procedures. See [Genesis: computation and scope](GENESIS_GUIDE.md) and [host evidence](RECOVERY_EVIDENCE/DOC_AUDIT_0200d/CLAUDE_TO_CHATGPT_PHASE3_0200d_DOCUMENTATION_AUDIT.md).

**Native boundary.** The 2,463 registered native modules use no Mathlib imports. The source scan finds no `noncomputable`, declared axioms, `sorry` or `native_decide`; explicit `Nat`, `Int`, `Rat` and `Fin` tokens occur only in technical audit tooling. The transitive axiom audit allows only `propext` and `Quot.sound` for native mathematical declarations. `Classical.choice` is confined to the separate classical comparison scope and deliberate audit probes within the project audit scope. This does not discharge every premise or prove uniform executability.

**Scope.** The research programme aims to reconstruct mathematical physics, not to identify the construction with the actual universe. Whether any physical identification is possible requires expert investigation and independent empirical justification. Its selected current cross-thread examples are the DRP/measurement boundary and harmonic-oscillator prototype, not the endpoints of the entire mathematical research network; the wider [thread map](docs/THREAD_MAP.md) and [premise index](docs/PREMISE_INDEX.md) are integral results of the investigation. They support inspection by mathematical discipline and the addition of further threads, with incomplete semantic membership and premise review explicitly recorded. The project has been checked to the best of our knowledge and ability, through the documented kernel checks, independent replays, audits and host reproduction. Absolute correctness, completeness and physical validity are not guaranteed; AI-assisted validation is not external expert peer review.

## Mathematical core

**Question.** Which exact global statements about infinite or continuous realizations of discrete data follow from finite constructive certificates, and which require additional logical principles?

**Established result.** LPO asserts that every Boolean test sequence either has a witnessed hit or is identically zero. Under the specified carrier and calibration hypotheses, each of the following universal propositions is equivalent to LPO (as a proposition, not an executable oracle).

| Realization | Exact global proposition |
|---|---|
| Discrete rays | ∀ r,s: r = s or ∃ n: r(n) ≠ s(n) |
| Native constructive reals | ∀ x: x = 0 or x # 0 |
| Calibrated Response record | ∀ x: E(x) = 0 or E(x) > 0 |
| Ω first-hit potentials | ∀ p: the first-hit potential of p admits a certified cut |

Here # denotes witnessed apartness and E(x) = γx² with derived γ > 0. Corresponding ray, real and record statements are equivalent to WLPO or MP. A formal finite-prefix obstruction shows that arbitrarily accurate finite approximation does not give a uniform exact zero/positive record decision.

**Positive comparison.** A particular rational Response orbit admits a bounded exact comparison, identified with the classical angle in the separately checked Mathlib bridge. The first working dynamical prototype of the constructive-to-continuum programme is described on the following page.

**Conjecture (open).** The transfer of decision strength, or the need for additional evidence at a limit, may reflect a fundamental principle linking discrete and continuous mathematics. The demonstrated equivalences are evidence for this direction, not a universal theorem. A transition of logical strength does not establish an ontological transition: infinite discrete objects already exhibit the boundary, and constructive continuum mathematics is possible.

[Mathematical core: exact statements, proof anchors, counterexamples and conjecture](docs/MATHEMATICAL_CORE.md).

## First working prototype: harmonic oscillator

The adjacent-arity Response family connects exact discrete iteration with continuous dynamics. For two distinct regional cuts let Kₚ = PQ − QP and Uₚ = (2P − I)(2Q − I). On the constructed two-mode plane,

**λₚ = (p − 1)/p³,   gₚ = λₚ(1 − λₚ),   Kₚ² = −gₚ I.**

The exact quarter-turn Jₚ = Kₚ/√gₚ survives normalization. The inverse-arity parameter εₚ = 1/p tends to zero and √gₚ/εₚ → 1. The host-checked chord-clock proof identifies the actual doubled-step distance on a unit vector: τₚ = 4√gₚ. Thus the response-calibrated effective scale **ℏ<sub>eff</sub> = τₚ/4 = √gₚ** is asymptotic to εₚ; pτₚ → 4. In the common transported two-dimensional coordinates Kₚ → 0 but Kₚ/εₚ → J (an algebraic/asymptotic consequence of checked identities, not a named Lean operator-limit theorem).

Counting doubled steps with mₚ(t) = ⌊t/τₚ⌋, for t ≥ 0, gives the actual transported limit

**Uₚ<sup>2mₚ(t)</sup> → exp(−tJ),   z(t) = exp(−it) z(0).**

For z = x + iy this yields x′ = y, y′ = −x, hence **x″ + x = 0**, with conserved normalized quadratic energy. The 0200 host-checked classical proofs explicitly establish the differential equations, energy identity, measured action scale and the convergence of an actual regional readout to the oscillator, including its initial derivative.

**Status.** The finite identities and actual native iterate are host-integrated; the nine comparison modules, including all 14 oscillator endpoints, passed the warning-free classical build, axiom audit and independent scoped replay of all 78 endpoint closures (HOST_0200c). [Full imported Mathlib-environment replay passed on Brotkasten; source and log evidence verified.](CURRENT_RELEASE_EVIDENCE/LOCAL_COMPARISON_REPORT.md) This is a concrete *semiclassical-type limit*: a vanishing commutator scale, preserved normalized skew structure and nontrivial continuous dynamics, not a proof of physical ℏ, a general Poisson or quantization correspondence, or the quantum oscillator spectrum. On this plane, skew-adjointness and Kₚ² = −gₚI imply that the effective scale equals the commutator operator norm. This is an analytic consequence; Lean checks the actual unit-mode commutator-energy identity, not a separate operator-norm theorem. The tick unit is derived; additivity of elapsed time remains a definition. Linear oscillator dynamics alone cannot distinguish quantum from classical behavior.

[Mathematical core — precise proof route and scope](docs/MATHEMATICAL_CORE.md#51-first-working-prototype-adjacent-response-oscillator-and-effective-scale).

## Measurement and the middle interface

**Bottom → Middle → Top.** The bottom constructs native carriers and Ω. The middle derives Response, finite certificates, effective scales and comparison maps. The top gives the classical realization and continuous dynamics. The conjectured general principle concerns the transfer of information and logical strength through the middle, not a forced switch from constructive to classical logic at every limit. See [Genesis](GENESIS_GUIDE.md#171-bottom--middle--top-the-research-interface).

**Measurement is the route to this question.** The formal DRP programme, in comparison with Neumaier and Stör, already identifies the LPO strength of unrestricted exact zero/positive record decisions and the obstruction to exclusive, truth-preserving binary records. Energy conservation does not select a single event.

The host-checked 0200 results connect this to the actual oscillator plane. Two exact signed regional readings recover both coordinates, but their noise bound contains (ε₀ + ε₁)/τₚ. For the specified adjacent Response family, three consecutive exact unsigned primitive taps recover the initial state up to global sign; the proved scaled-delay scheme improves phase-decoder conditioning. Separate even readings of cut and residual can lose relative phase that coherent recombination recovers. These are different observation and intervention contracts, not a derived event law.

The six new native decision-transfer theorems prove that an actual zero-step oscillator energy tap, E₀(x,y) = x², has the **same global zero/positive decision strength as the calibrated DRP record**, namely LPO. They also transfer the fixed-finite-prefix obstruction. Together with the checked oscillator differential equations, this is the first same-family test of the Bottom–Middle–Top programme described here. The logical boundary already occurs at finite arity; the limit itself is not proved LPO-equivalent.

**Next work:** derive or delimit clock additivity (O4), investigate a genuine Heisenberg-type contraction (O6), and extend the comparison to other interfaces, beginning with measurement. No probability, physical collapse, unique clock or global Ω dynamics is inferred from this result alone.

[Mathematical core — measurement and transfer](docs/MATHEMATICAL_CORE.md#52-the-middle-interface-clock-readout-and-measurement) · [Open points](docs/OPEN_POINTS.md).

## Schematic construction

![Schematic construction and complement relations](docs/CNNA_CONSTRUCTION.svg)

*Conceptual map, not an exported kernel dependency graph. Dashed arrows denote comparison or open transfer; they do not supply native premises.*

<!-- BEGIN GENERATED PROJECT STATISTICS -->
## Project in figures

The mathematical inventory is larger than the three selected main-thread routes. The following counts are derived from the retained compact tree and the reproduced HOST_0200c exports, not a count of completed research questions.

| Source scope | Files | Physical LOC |
|---|---:|---:|
| Registered native construction/research layers | 2,324 | 358,933 |
| Native audit libraries | 108 | 13,865 |
| Other native verification and Pending | 31 | 4,554 |
| Separate Mathlib comparison sources | 506 | 102,375 |
| Other retained Lean sources | 396 | 170,125 |
| Python scripts / notebooks | 689 / 51 | 43,326 |
| Shell scripts | 159 | 3,962 |

**Total:** 697,140 LOC across the counted sources, including 93.2% Lean, 6.2% Python (including notebook code) and 0.6% shell.

**Native scope:** 2,463 registered modules in 263 libraries (377,352 LOC); 68,219 environment constants, including 33,283 theorems. Global native axiom audit: 68,108 non-audit constants; Phase III audit: 822 modules; comparison audit: 15,746 declarations. 141 Phase III regression scripts passed in HOST_0200c.

**Research inventory:** 133,692 outer theorem binders, 1,125 premise classes, 97 watch entries; 37,272 graph nodes, 414,124 type and 892,373 value references.

**Thread scope:** 70 registered threads, three selected main threads. Their combined dependency cones contain 14,542 of 36,450 narrative nodes (39.9%); 21,908 nodes, including 15,809 theorem nodes, lie outside these cones. The current reconstruction includes 70 ordinary lineages, 2 new proposals and 69 branches. Candidate membership covers 94.0% (historical snapshot: 46.4%); 181 eligible modules remain unassigned. These are navigation scopes, not proof-completion percentages.

LOC includes comments and blank lines; notebook counts use code cells only. External dependencies, archive contents and generated data are excluded. [Full statistics and reproduction](docs/PROJECT_STATISTICS.md).
<!-- END GENERATED PROJECT STATISTICS -->

## Read and verify

The [tagged checkpoint PDF](https://github.com/antaris82/Omega/blob/v3.0200d/ENTRYPOINT.pdf) preserves the original entrypoint; the root PDF remains that checkpoint view, while this README and the [research reading protocol](AI_ENTRYPOINT.md) contain subsequent editorial clarifications. No mathematical source or host evidence is changed. For the next distribution, regenerate the PDF from the current README and refresh its manifest entry.

Checkpoint readiness does not mean mathematical completion. [Declared limitations](VALIDATION_POLICY.md).

After extraction or `git clone`, run `python3 -B tools/materialize_large_files.py` from the project root to restore and verify the working registry. The ZIP is the tracked distribution object; the restored JSON is local and Git-ignored.

| Entry | Purpose |
|---|---|
| [Mathematical core](docs/MATHEMATICAL_CORE.md) | Central question, decision-strength equivalences, oscillator prototype and the open discrete–continuum conjecture |
| [GENESIS_GUIDE.md](GENESIS_GUIDE.md) | Construction principles and mathematical source route |
| [PROVENANCE_VERSION.md](PROVENANCE_VERSION.md) | History, host scope and publication boundaries |
| [Knowledge base](PHASE_II/KNOWLEDGE_BASE_REV43/README.md) · [Registry (ZIP)](RESEARCH_REGISTRY.json.zip) | Authoritative claims, exact statements, reviews and evidence |
| [Premise index](docs/PREMISE_INDEX.md) | How to interpret and extract hypotheses, data and class ratings |
| [Open points](docs/OPEN_POINTS.md) · [Detailed premise inventory](docs/OPEN_PREMISES.md) | Research frontiers and reproducible inventory of conditional and unreviewed premises |
| [Thread map guide](docs/THREAD_MAP.md) · [Interactive explorer](docs/THREAD_EXPLORER.html) | Ordinary threads, disciplines, main routes, frontiers and review scope |
| [Continuum research](CONTINUUM_RESEARCH/README.md) | Discrete-to-continuum and classical comparison contracts |
| [Validation policy](VALIDATION_POLICY.md) · [Host workflow](tools/host/README.md) | What each build, audit, export and verification command checks |
| [Current evidence](CURRENT_RELEASE_EVIDENCE/STATUS.json) | Native release reproduced; warning-free comparison build and 78 endpoint closure replays confirmed; [full imported-environment replay PASS (Brotkasten)](CURRENT_RELEASE_EVIDENCE/LOCAL_COMPARISON_REPORT.md) |

A successful kernel check establishes a theorem under its stated premises; it does not prove that every premise is canonically available. The premise categories, open points and thread dependencies are deterministically inspectable from the exported data. Semantic discharge still requires mathematical proof or scoped review.

## Notation

| Symbol / abbreviation | Meaning |
|---|---|
| CNNA | ComplemeNt Net Architecture — relations among regional projections and their complements on a shared Response carrier |
| Ω | Primitive rootless tree |
| DtN | Dirichlet-to-Neumann |
| DRP | Detector response principle |
| LPO / WLPO | (Weak) limited principle of omniscience |
| MP | Markov's principle in logical contexts |
| ℏ<sub>eff</sub> | Dimensionless chord-calibrated scale τₚ/4 = √gₚ ∼ 1/p; not a physical constant |
| T / V | Type / value dependencies |

See [glossary and sources](CONTINUUM_RESEARCH/PRIMARY_SOURCES.md#abbreviations-and-reading-conventions).

## Reference

**DRP reference:** Neumaier, A., & Stör, T. (2026). Measurement in a Laplacian Quantum Universe. *Entropy, 28*(11), 1265. [doi:10.3390/e28111265](https://doi.org/10.3390/e28111265). This is a comparison reference, not a CNNA premise or a derived detector law.

## Acknowledgements

My sincere thanks go to all scientists whose research, mathematical insights and published work have contributed to the knowledge on which this project draws. Their contributions have made this investigation possible. This acknowledgement does not imply their participation in, review of, or endorsement of the present work.
