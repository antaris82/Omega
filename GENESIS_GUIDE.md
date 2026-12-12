# CNNA — Constructive Genesis: Origin, Construction Principles and Mathematical Coherence

**Permanent orientation ID:** `ORIENT-GENESIS`  
**Nature:** Cross-thread editorial guide; not a research thread, a new theorem or a kernel-graph node.  
**Edition:** 3.0200 provenance documentation, 2026-12-11. Historical examples retain their original scope; current formal status is in the knowledge base.  
**Reading rule:** Links lead to actual project sources and knowledge structures. This is a reading order, not a new proof dependency. Signatures, premises, host evidence and the registry determine formal status.

For research navigation, use the [AI and human review protocol](AI_ENTRYPOINT.md) and [machine-readable index](AI_INDEX.json). Trace constructive origins through the actual sources and shared thread dependencies; the overview examples are not a classification of all native mathematics.

## 1. The question

Can mathematical objects, operations and structural relationships used in mathematical physics be reconstructed from a common elementary constructive framework, including their computational procedures, quantitative guarantees and constructive limitations?

CNNA investigates one concrete route: Lean's type theory, typed words and recursively processed lists. It develops its own number carriers and mathematical interfaces. Neither a physical target theory, spacetime, temporal evolution nor a privileged finite arity is assumed as a desired result. Physical interpretations are outside the mathematical claims made here.

For numerous individual mathematical constructions, this question can already be answered affirmatively. The source corpus contains explicit constructions, formal proofs, counterexamples, quantitative estimates and recorded open obligations. It is no longer merely a proposal. This does not mean that all established theories have been reconstructed or that every structure encountered is necessary. The objective is to make a different perspective on their common constructive origin accessible, not to complete all mathematics. An alternative constructive route would not contradict this one.

Reconstructing established mathematics is part of the subject of investigation, not an objection to it. CNNA claims neither priority for familiar individual objects nor exclusivity among constructive programmes. Particular results about constructions or their limitations must be assessed separately.

### 1.0 Historical Genesis

See [Historical Genesis in the provenance record](PROVENANCE_VERSION.md#historical-genesis) for the documented project history.

### 1.1 Epistemic starting point: construction before properties

What do we know about a mathematical object when its properties have been formally described, but its concrete construction and the origin of its structure have not yet been investigated?

An abstractly characterised carrier, an existence theorem and an explicit realisation with traceable operations are different mathematical achievements. The abstract approach remains legitimate and indispensable, but does not automatically answer the question of constructive origin. Constructive mathematics can itself be axiomatic and abstract; classical mathematics can provide explicit constructions. Axiomatics and classical logic must therefore not be conflated.

CNNA combines two requirements: do not substitute a ready-made target structure for its construction, and do not bridge constructive obstacles by classical choice. Formal validity is distinguished from the suitability of definitions, the informational content of a proposition and the justification of its premises.

In Lean, `∃ x : A, P x` is propositional existence in `Prop`, whereas an element of `{x : A // P x}` in `Type` (for `A : Type` and `P : A → Prop`) contains a value and a proof of its property. The latter supplies data; the former does not generally provide a data function selecting witnesses. Classical reasoning can establish existence without a generating procedure. Constructive logic does not erase this distinction, and a data-bearing type alone does not guarantee practical runtime. Concrete constructions, executable operations, certified approximations and unresolved constructive existence questions must be considered separately.

### 1.2 Construction possibilities as the blueprint

An illustrative analogy is a building system without a prescribed final model or supplied blueprint. Elementary components possess properties governing how they can be connected. Their combinations produce composite components with new properties and further possibilities. Structures already constructed both enable and constrain subsequent constructions.

Type theory, words, lists and their derived operations play that role in CNNA. A proved structure can become the starting point for further constructions. Alternative continuations, junctions and obstructions form a network rather than a linear hierarchy. This can be described as **constructive mathematical morphogenesis**: an editorial description, not a newly defined formal theory or a claim about physical emergence.

Development should follow demonstrated mathematical possibilities and limitations rather than adapt premises to a desired endpoint. Research questions, definitions and the order of investigation are nevertheless chosen. Mathematics need not determine a unique next step. The principle is openness of results under strict derivation rules, not an absence of human or AI-assisted research decisions.

When a construction is obstructed, distinguish a technical proof difficulty, a missing intermediate structure, a genuinely additional premise and a false proposition. An unsuccessful attempt is not an impossibility proof. A proved obstruction is as much a result as a successful construction. Stronger logical principles may be examined explicitly in premise research without making them implicit assumptions of productive mathematics.

### 1.3 Open arities and construction contexts

Branching is not restricted to a finite arity preferred on physical grounds. Investigate all mathematically admissible arities and marking contexts, their relationships and their boundary cases. A theorem for `q ≥ 2` may not be transferred without proof to `q = 1`, empty markings or the infinitely branching carrier.

The comparison distinguishes arity-independent properties, structural thresholds, special arities, quantitative dependencies, limiting behaviour and possible equivalences. A restriction is legitimate when it is an explicit scope of investigation or a derived mathematical necessity. It must not be reinterpreted as an ontic selection of the primitive tree. Nor may distinct markings or variation classes be identified merely because they occur on the same Ω. Their combination requires proofs of the relevant carrier and response relationships.

**Persistent constructive preference (project foundation).** The finite alphabets are ordered by the actual successor embeddings (`Child.inclSucc`, `Child.last`, `Child.decomp` in `Foundation/FiniteTree/PrimitiveTree/FiniteChild.lean`); the primitive presentation is not an unordered graph supplied independently of the Genesis. `omega_vertex_union` and `omega_edge_union` in `PrimitiveOmegaCore.lean` record coverage by finite arity stages. This is constructive availability, not an ontic growth chronology, a chosen arity, or a claim that the rootless ancestor relation is well-founded. The order of constructing a numeral is not the runtime order of materializing sibling nodes. Within a star the DtN can be symmetric, while relative comparisons between different arities and depths can be asymmetric. Actual nonzero skew operators require common-carrier commutator proofs, not just unequal matrices. Each node can be the parent in one local star and the child in another; systems and complements are relational cuts of the same static substrate. The complete primitive construction retains data that a response can fail to reconstruct. The historical orientation obstruction (`omegaActiveHistory_not_DtN_histJ_factor`, `G204HistoryDtNOrderObstruction`) is a concrete witness. Intrinsic preference refers to the specified constructive presentation and its data; invariance under alternative presentations and dynamical relevance are separate questions. This is an established research contract, not an additional mathematical axiom or a physical selection rule. Human representational choices and empirical interpretation remain explicit. Do not repeatedly demand an ontic selection to justify exploring a constructively preferred orientation.

**Persistent arity availability.** A restriction to one finite arity acts on the shared global Omega Response carrier; it does not erase any larger admissible arity from the primitive substrate. Information outside a selected projection may be invisible locally but is still available in the larger construction. Restoration from one compressed state is not guaranteed. Compare the same-root absorption and joint-stage energy approximation of Phase3_0130.ArityCofinality, and the all-stage reconstruction of parent order in Phase3_0148.GenesisResponseOrder. The anchor index b denotes actual arity b+2 in those APIs. The unary case remains separately scoped. Retrospective mathematical availability is not a claim of physical retrocausality or an assumption of a dynamical coupling.

**Persistent directional asymmetry.** The rootless ancestor relation has unbounded predecessor chains, but it is not symmetric under reversal. The unique parent and incoming label of a child are recovered by `omegaParent_step` and `omegaIncoming_step`; `omega_shared_past` gives a shared ancestor. In a finite arity q >= 2 there is one ancestor at distance n and q^n descendants. At q=1 this branching distinction disappears. These statements compare relative cones, not total level cardinalities. Label-preserving primitive maps are translations (`p3sel_label_map_classification`, Phase3_0119.SelectionGeometry), and the height increases by the translation displacement (`r237_height_translate`). The positive unit step is the least strictly positive displacement of the ordered integer carrier. Its induced Response transport is `p3selTransport (-TreeZ.oneZ)`; `p3dz_spine_monotone` proves nondecreasing readout at fixed spine sectors. This directional preference is part of the existing construction, not a physical clock or an ontic selection. A translation need not send each side node into its own descendant cone (`p3sel_forward_label_map_identity`).

### 1.4 Constructive proximity rather than predetermined disciplinary boundaries

Abstract proximity concerns similarities or established relationships between already characterised objects. Constructive proximity, as used here, concerns shared elementary operations, carriers, intermediate constructions and additional premises. These notions need not coincide. This is an editorial investigative principle, not a metric on theories.

The development suggests an asymmetry: ℓ²-like carriers, energy pairings and Hilbert constructions were comparatively accessible; Lorentz, signature and symmetry structures occur in several threads, while a complete reconstruction of manifolds or spacetime has not been demonstrated. This is an observation about the research route, not a fully audited chronology, an identification of all Hilbert carriers or a universal hierarchy of mathematical objects. Any additional data or limiting transitions required by manifold constructions remain research questions. Actual premises and kernel dependencies determine any claimed constructive proximity.

### 1.5 Physics and CNNA: complementary directions of inquiry

Physics investigates the observable world through observation, measurement, modelling and mathematical description. Mathematical physics studies the mathematical structures and laws relevant to such models, often with independent mathematical questions of its own. CNNA focuses specifically on the constructive space of mathematical structures that may be used in such descriptions.

| Physics: empirical and theoretical inquiry | CNNA: constructive mathematical inquiry |
|---|---|
| What can we learn about physical reality? | What mathematical structures can be constructively obtained? |
| Which mathematical models describe observations? | Under which explicit premises can their mathematical objects be reconstructed? |
| Which model assumptions are empirically justified? | Which structural assumptions are constructively necessary within a specified construction? |
| Where does a physical model fail or cease to apply? | Where are the constructive limits of a mathematical structure or route? |
| Investigation of observable reality | Investigation of the constructive space of mathematical possibilities |

This comparison distinguishes questions and responsibilities, not the worth or legitimacy of disciplines. Physics can inspire new mathematics, and mathematical physics can itself investigate foundations and constructive methods. Successful empirical description does not by itself establish the ontological uniqueness of a mathematical representation; conversely, mathematical reconstructibility does not establish empirical adequacy. Neither inquiry replaces the other.

CNNA does not assert that physical reality consists of words, lists or a tree. It does not claim that its chosen substrate is the only possible mathematical foundation. Established structures are investigated as possible outcomes of an open constructive development, not as predetermined target states. The mathematical reconstruction of several such objects is already realised, with varying scope and evidence. Physical identification, dynamical laws and empirical tests remain distinct tasks.

### 1.6 Abstraction, information and the zeta thread

Abstraction is powerful precisely because it identifies common features while disregarding some distinctions. CNNA asks which distinctions survive a transition, which are lost, which new effective structures become available, whether the transition is reversible, and whether a property belongs to the underlying construction or to an additional idealisation.

The FR-ARI-007 investigations offer an example. In the model of periodic inhomogeneous branching, the spectral expressions for ordered pairs `(2,3)` and `(3,2)` need not coincide as functions of the spectral parameter, even though `2·3 = 3·2`. This is a statement about the specified branching model, not an established identification with the Riemann zeta function. In particular, the distinction is not a claim of inequality at every parameter value. The ordinary Euler product is commutative; the ordered response model can retain additional ordering information. A coincidence at one parameter value does not establish equality of functions or a multiplicative product carrier.

Could a familiar commutative structure arise, under precisely identified conditions, through quotienting, symmetrisation or compression of a structure retaining more information? This remains an open mathematical question. The model evidence, formal results and unresolved B4 product-carrier question must be kept separate. The example motivates comparison, not an assumption of a connection to the Riemann zeta function.

This is why preserving arities, alternative contexts and research threads matters: information should not be discarded at the outset merely because its later mathematical role is not yet known. See the [open-thread preservation principle](PROVENANCE_VERSION.md#principle-of-preserving-open-threads).

Before asking whether mathematics completely describes reality, one can investigate how completely we understand the mathematics with which we describe it. This is a complementary mathematical question, not a challenge to empirical physics.

### 1.7 Primitive and Effective Structural Levels

The primitive substrate and its derived mathematical structures must not be conflated. The relevant definition is in [`PrimitiveOmegaCore.lean`](GlobalOmega/Primitive/Rootless_F0_A0/PrimitiveOmegaCore.lean):

```lean
inductive OmegaNode (axis : TreeN) : Type where
  | spine (z : TreeZ) : OmegaNode axis
  | side (z : TreeZ) (c : TreeN) (off : c ≠ axis)
      (w : Word TreeN) : OmegaNode axis
```

This is a fixed inductive node carrier with an integer spine and finite word descriptions of side branches. `omegaStep` and `omegaParent` define adjacency relations; they are not a physical time-evolution law. The axis parameter is part of the mathematical presentation, not an asserted physically preferred direction. No evolving primitive graph, primitive manifold, metric tensor, physical time or continuum is postulated here. The use of a static graph and unit edge weights is part of the specified construction, not a theorem about reality.

| Primitive structure | Derived or effective investigations |
|---|---|
| Own discrete number carriers and finite words | Real and complex carriers, infinite sequences, completions and explicit moduli |
| Countable node descriptions | Infinite path spaces, continuum-type carriers and questions of uncountability |
| Connected, acyclic primitive graph | Cyclic operator relations, return maps and holonomy on specified derived carriers |
| Static adjacency relations | Response, effective coupling, operator evolution and mathematical dynamics |
| No assumed primitive manifold | Derived metric, topological and geometric structures; manifold reconstruction remains open |

In ordinary external set-theoretic terms, the node descriptions are countable: the integer and natural path carriers are countable, finite words over a countable alphabet are countable, and the displayed finite sum/product construction preserves countability. The proof field `off` does not add an independent node label. This is a metamathematical countability observation, not a new internal enumeration theorem or a new cardinality result for `TreeR`. A set of infinite paths may be uncountable even when its finite prefixes form a countable set (for example, all infinite binary sequences, by diagonalisation). Whether a particular internal path or completion carrier has the requisite full family and corresponding cardinality theorem must be proved separately. The primitive graph is already connected: `omega_primitive_connected` proves `OmegaReach` for every pair at `axis = TreeN.zero`. The theorem `omega_no_primitive_cycle` excludes `OmegaPrimitiveCycle axis` for arbitrary axis in the project's defined sense. Graph connectivity, topological connectedness, continuity, operator cycles and graph cycles are different mathematical notions. No assertion about a connected continuum follows merely from graph reachability.

These distinctions identify a precise research question: **which properties are constructible on effective carriers even though they are not primitive properties of the underlying graph, and which extra data are required?** The existing [word-graded shifts](Interfaces/LocalGlobalBridge/Rootless_Global/G725OmegaWordGradedShift.lean), [holonomy/Lie connection](Interfaces/LocalGlobalBridge/Rootless_Global/G657HaarHolonomyLieOperatorConnection.lean) and [implicit dynamics](Interfaces/LocalGlobalBridge/Rootless_Global/G721HaarImplicitDynamics.lean) are routes to examine, each with its own scope and premises. They do not establish ontic dynamics, a continuum manifold, or physical laws. Nor does word noncommutativity alone imply noncommutation of effective projection operators: the latter requires its own proof.

The [selected radial variation](PHASE_III/Phase3_0078/RadialVariational.lean) and [conditional sector noncommutation](PHASE_III/Phase3_0079/SectorOverlap.lean) illustrate that the effective geometry can depend on the choice of cut and carrier without the primitive graph changing. The precise hypotheses are indispensable; existence of every proposed total projection does not follow. Later developments belong to the [current kernel and editorial knowledge base](PHASE_II/KNOWLEDGE_BASE_REV43/README.md), not a rolling log in this guide.

### 1.7.1 Bottom — Middle — Top: the research interface

**Bottom (constructive genesis):** finite words, lists, paths, the native number construction and the primitive Ω tree. Constructive infinite objects and constructive real coordinates are already permitted; bottom is not a synonym for a finite set. No continuum dynamics, physical clock, quantum state or classical decision principle is imported as an input.

**Middle (derived interface):** actual Response projections, complements, energy forms, chart transports, noncommuting ordered products, finite observation certificates and controlled approximation. The middle is not an assumed intermediate physics. It is the place to derive and test the transfer of structure, information and logical decision strength between discrete construction, semiclassical-type scaling and classical realization. For the adjacent Response family the exact commutator defect and actual doubled-step chord determine a vanishing dimensionless action scale; the same family also supports exact and noisy regional readout, signed reconstruction and phase-sensitive energy tests. The measurement/DRP work is the historical route by which the logical boundary became a research question.

**Top (classical comparison):** operation-preserving evaluation, continuous flows, differential equations and exact global propositions on specified classical carriers. Top is an optional comparison layer, not a premise of the native mathematical core; a classical realization need not be an unconditional constructive decision procedure. The two-dimensional harmonic oscillator is the first concrete dynamical prototype of this route. Its limit is semiclassical in the structural sense of a vanishing noncommutativity scale and a surviving normalized generator. A physical quantization or a general quantum-to-classical limit has not been proved.

The **same-family** logical and dynamical transfer has now been checked in Lean within its stated scopes. The next research transition is to test its generality on other interfaces, beginning with the existing DRP/measurement constructions. The [mathematical core](docs/MATHEMATICAL_CORE.md) gives the exact current results and remaining proof obligations. The [open points](docs/OPEN_POINTS.md) and [premise guide](docs/PREMISE_INDEX.md) distinguish derived quantities, calibration choices and unresolved principles. Bottom–Middle–Top is a research organization, not an additional axiom or a theorem claiming that every mathematical construction passes through three unique stages.

### 1.8 Information Preservation and Reconstruction

The distinction between ordered branching and its commutative arithmetic summary in [FR-ARI-007](PHASE_III/Phase3_0058/PREPARED_RESEARCH/FR-ARI-007_MULTIPLIKATIVE_AUSSCHNITTE.md) has a conceptual parallel in the [sector-overlap model of Phase 3.0079](PHASE_III/Phase3_0079/RESEARCH_FINDINGS.md). Equal products need not determine the ordered spectral expressions, and equal arities need not determine energetic relations between different selections. In each case a scalar summary can lose structural information. This is an open cross-thread relationship, not an established mathematical bridge to zeta functions or a new research-thread ID.

The sector model offers a concrete inverse problem. Let $A,B$ be finite label sets used homogeneously at every selected node from the same root. Set $q=|A|\ge 2$, $t=|B|\ge 2$, $k=|A\cap B|$, $r=1/q$, $s=1/t$. In the ordinary real edge-energy model the incoming edge contributes $rs$ to the cross-pairing, and the common outgoing layer of depth $m$ contains $k^m$ edges. Thus

$$
K=\langle L_A,L_B\rangle=rs+\frac{(1-r)(1-s)krs}{1-krs}.
$$

This convergent geometric sum uses $krs<1$. Writing $D=K-rs$ gives $D(1-krs)=(1-r)(1-s)krs$, hence

$$
\boxed{k=\frac{K-rs}{rs\big((1-r)(1-s)+K-rs\big)}}.
$$

The denominator is positive on the stated model domain. For known arities the pairing uniquely determines the **cardinality of the pairwise overlap**, including the zero-overlap case. In the same model the diagonal energies $E(L_A)=r$, $E(L_B)=s$ also determine the arities if those energies are available. This is an exact algebraic consequence of the model formula, not a new Lean theorem for arbitrary relabelled sectors. The cited phase records investigate nested-sector pairing and noncommutation on the actual named Omega carrier; their current proof status is given by the registry. No general projector existence or arbitrary relabelling theorem is assumed.

The inverse does not reconstruct the complete joint selection. Consider the two labelled families of binary sets

| Family I | Family II |
|---|---|
| $A=\{a,b\}$ | $A'=\{a,b\}$ |
| $B=\{a,c\}$ | $B'=\{a,c\}$ |
| $C=\{a,d\}$ | $C'=\{b,c\}$ |

All pairwise overlaps have size one and both families therefore have the identical Gram matrix

$$
G=\begin{pmatrix}1/2&1/3&1/3\\1/3&1/2&1/3\\1/3&1/3&1/2\end{pmatrix}.
$$

Nevertheless, $|A\cap B\cap C|=1$ whereas $|A'\cap B'\cap C'|=0$; their union cardinalities are four and three. The two set systems are not equivalent even up to a common relabelling. The pairwise Gram data cannot distinguish them. This is a precise information-loss counterexample within the stated model, rather than a claim that energetic structures retain no higher-order information.

The resulting questions are whether higher operator products or additional joint observables can distinguish these systems, what information is lost by passing to pairwise Gram geometry, and which reconstruction properties can be transferred to the actual constructive Omega carrier. These questions are open. In particular, no link between the two kinds of information loss in the zeta and sector investigations has yet been formally established. Preserve their potential relationship without adding fictitious type/value dependencies, asserting an Euler product, or presupposing a preferred physical interpretation.

Editorial countercheck: 3,192 exact rational inverse substitutions over integer arities $2\le q,t\le20$ and all $0\le k\le\min(q,t)$, together with the two explicit Gram, triple-intersection and union checks, passed. These finite checks support the displayed algebra; they neither replace its derivation nor constitute a Lean kernel test.

## 2. Three persistent elements

Type theory, words and lists are not three independent axiom systems. Type theory is the formal foundation, `List` is an inductive Lean-Core type, and `Word α` is realised as `List α`. Words give ordered sequences of generators mathematical meaning; lists enable finite structural recursion. The distinction is functional, not a claim of logical independence.

```lean
abbrev Word (α : Type) : Type := List α

def appL : List α → List α → List α
  | [], l => l
  | a :: l, m => a :: appL l m
```

Sources: [`FiniteWords.lean`](Foundation/FiniteTree/PrimitiveTree/FiniteWords.lean) and [`ListOps.lean`](Foundation/Words/PrimitiveTree/ListOps.lean). The latest word step is at the head: `w ⟶ c :: w`. A word is neither its depth nor automatically an intrinsic global node. Lean-Core and type theory are used, not derived from a tree.

**Continuity:** Structural recursion, ordered composition, finite enumeration and proved compatibility recur in arithmetic, tree coordinates, finite edge probes, energy projections, symbolic algebra and limit constructions. The original ingredients are not discarded after number construction. Not every later declaration directly depends on `Word`; semantic and transitive dependencies must be established separately. Shared type theory alone does not prove a specific mathematical relationship.

## 3. A reading route through the construction

### L0 — Structure rather than assumed arithmetic

Begin with [`UnaryPaths.lean`](Foundation/Words/PrimitiveTree/UnaryPaths.lean), [`PathNaturals.lean`](Foundation/Numbers/TreeNumbers/PathNaturals.lean) and [`WordAlgebra.lean`](Foundation/Shared/Foundation/WordAlgebra.lean).

`UnaryPath := List UnitChild` gives the carrier `TreeN`. Addition is concatenation and multiplication is structural repetition; the order and arithmetic laws are proved. The general alphabet is investigated as a free monoid with explicit universal property (`lift_isHom`, `lift_unique`, `appL_comm_iff`). Two distinct letters distinguish composition order. Word noncommutativity is not yet a statement about quantum operators.

### L1 — Numbers, quotients and explicit precision

[`PathIntegers.lean`](Foundation/Numbers/TreeNumbers/PathIntegers.lean): normalised pairs of path numbers and their equality. [`PathRationalField.lean`](Foundation/PathRationals/TreeNumbers/PathRationalField.lean): `TreeQ α` as a quotient of triple paths; the auxiliary fractions in [`PathFractions.lean`](Foundation/Numbers/TreeNumbers/PathFractions.lean) are not the definition of this carrier. Arithmetic operations and compatibility with representatives are proved separately.

[`CauchyData.lean`](Foundation/Completions/TreeAnalysis/CauchyData.lean) defines `CSeq` with a sequence, explicit modulus and correctness proof. [`RealQuotient.lean`](Foundation/Completions/TreeAnalysis/RealQuotient.lean) constructs `TreeR` by Cauchy equivalence. `TreeN`, `TreeZ`, `TreeQ`/`QStar` and `TreeR` are project-specific number carriers. Mathematical sources must not replace them with standard `Nat`, `Int`, `Rat` or `Fin`, or silently import ready-made mathematics. Lean-Core, type classes, Boolean data, induction and quotients are explicit foundations.

A concrete example is the total function `r84C_sqrtR` on `TreeR QStar` in [`SqrtTotal.lean`](Interfaces/LocalGlobalBridge/ConsolidatedR84/SqrtTotal.lean). `r84C_sqrtR_square` proves the exact square identity for nonnegative inputs and `r84C_sqrtR_unique` proves uniqueness of the nonnegative root. The definition is total; the root theorem is scoped. [`MetricComplexRoot.lean`](Interfaces/LocalGlobalBridge/ConsolidatedR87/MetricComplexRoot.lean) contains `r87C_upper_root` and `r87C_lower_root` for the respective sign conditions on the imaginary part. This is not an unconditional global choice of a complex root.

[`ApartnessStrength.lean`](Foundation/Completions/TreeAnalysis/ApartnessStrength.lean) contains `inv_iff_markov` and `zeroOrApart_iff_lpo` under its stated carrier and interface assumptions. Negated equality does not automatically provide an explicit separation witness. Decidable equality or general trichotomy of arbitrary reals is not claimed. Explicit rational approximations and proved error bounds are compatible with exact mathematical identities.

### L2 — Two methodologically distinct routes to response

Read the [R21 architecture contract (English)](PHASE_II/LEGACY_ROOT_EVIDENCE/ARCHITECTURE_CONTRACT_R21_EN.md) ([frozen original](PHASE_II/LEGACY_ROOT_EVIDENCE/ARCHITEKTURVERTRAG_R21.md)). Its historical counts and statuses are not current host findings.

- **LocalStar:** Local stars, their mathematical composition and possible global extensions; entry point [`DtN.lean`](LocalStars/Response/LocalStar/DtN.lean).
- **GlobalOmega:** Static rootless substrate, global potentials and free response, followed by selected excerpts; entry points [`PrimitiveOmegaCore.lean`](GlobalOmega/Primitive/Rootless_F0_A0/PrimitiveOmegaCore.lean), [`G0uPrimitiveResponse.lean`](GlobalOmega/FreeResponse/Rootless_Global/G0uPrimitiveResponse.lean) and [`G100IndependentMultiTerminalExistence.lean`](GlobalOmega/FreeResponse/Rootless_Global/G100IndependentMultiTerminalExistence.lean).
- **LocalGlobalBridge:** Concrete comparison maps, restrictions, transport and response relations. An equivalence of the two routes is neither a definition nor an assumption. The architecture contract is a development rule, not a proof of independence of every historical mixed proof chain.

The rooted `WordOmega` in [`OmegaTree.lean`](Foundation/Tree/TreeFoundation/OmegaTree.lean) differs from the rootless `OmegaNode`. [`G259SelectedWordSector.lean`](GlobalOmega/FreeResponse/Rootless_Global/G259SelectedWordSector.lean) provides relative selected word coordinates (`omegaSelectedWordNode_injective`, `omegaSelectedWordReach_iff_image`). Arities, markings, anchors and boundary conditions must remain explicit. The primitive substrate is static. Unit edge weights are part of the specified mathematical construction; effective weights are derived at response level. Word extension, historical compression and variation of potentials are not ontic dynamics of the tree. No choice of `b=4` is assumed.

### L3 — Energy, Hilbert carriers and constructive limits

[`G593HaarFiniteEdgeProjection.lean`](Interfaces/LocalGlobalBridge/Rootless_Global/G593HaarFiniteEdgeProjection.lean): `r164EdgeSum` processes a list of actual primitive edges; `r164EdgeProjection_idem` and `r164EdgeProjection_selfAdjoint` certify the finite projection under the stated assumptions. `r164EdgeCoord_ext` connects edge coordinates to the energy carrier. [`G548HaarCompletionDiagonal.lean`](Interfaces/LocalGlobalBridge/Rootless_Global/G548HaarCompletionDiagonal.lean): `omegaHaarCompletion_complete_of_named` completes Cauchy sequences with explicitly supplied names. This is not unrestricted SequenceLifting for arbitrary quotient sequences.

The [Hilbert main thread](PHASE_II/HAUPTFADEN_HILBERT_R79/CONSUMER_CONTRACT.md) navigates to the current kernel graph and its limits. [`G424HaarWordIsometry.lean`](Interfaces/LocalGlobalBridge/Rootless_Global/G424HaarWordIsometry.lean) connects word and Haar structures. A named energy completion carrier does not imply unconditional completeness of every associated quotient or sequence space.

### L4 — Order, response algebra and geometry

The [order main thread](PHASE_II/HAUPTFADEN_ORDNUNG_KOMPLEX_SPLIT.md) already contains the mathematical genesis in ORD-0 and follows arity, depth and compression relationships. It remains authoritative; this guide does not duplicate it as a research thread.

| Actual source anchor | Role and limit |
|---|---|
| [G725OmegaWordGradedShift](Interfaces/LocalGlobalBridge/Rootless_Global/G725OmegaWordGradedShift.lean) | `r187WordPush`, `r187WordPull` and height relations on Ω; no proof of physical time evolution. |
| [G579HistoricalCliffordRelations](Interfaces/LocalGlobalBridge/Rootless_Global/G579HistoricalCliffordRelations.lean) | Historical projector relations on the particular four-child carrier; not transferred to all arities. |
| [CliffordCore](LocalStars/Algebra/LocalStar/CliffordCore.lean), [QuaternionLie](LocalStars/Algebra/LocalStar/QuaternionLie.lean), [ZornCarrier](LocalStars/Algebra/LocalStar/ZornCarrier.lean), [ZornProduct](LocalStars/Algebra/LocalStar/ZornProduct.lean) | Distinct algebraic carriers, products and relations. The Zorn carrier for b=4 has an explicit eight-dimensional structure with split norm; the product route addresses split octonions. No identification with arbitrary octonions or all arities is asserted. |
| [G661HaarLorentzLieGeneration](Interfaces/LocalGlobalBridge/Rootless_Global/G661HaarLorentzLieGeneration.lean) | `r177Lorentz_mixed` uses `Cliff.eqB_of_check (lookup [a,b,c,d,e,f]) r177Lorentz_mixed_cert`: list-based symbolic certificates in Lorentz–Lie algebra. |
| [G657HaarHolonomyLieOperatorConnection](Interfaces/LocalGlobalBridge/Rootless_Global/G657HaarHolonomyLieOperatorConnection.lean) | Concrete holonomy/Lie connections; respect carriers, connection and selection conditions. |
| [G721HaarImplicitDynamics](Interfaces/LocalGlobalBridge/Rootless_Global/G721HaarImplicitDynamics.lean) | Mathematical implicit operator evolution, not empirically derived laws of motion. |

This list is not exhaustive. A representation of a Clifford, quaternionic, Zorn, complex or Lorentz structure is not a complete reconstruction of a physical theory. The zeta/spectral research is likewise assessed by actual constructions and open B4/limit obligations, not as completed analytic zeta theory.

## 4. A vertical evidence example: capacity rather than an assumed limit

For the selected G432 family, the primitive cone gradient C and finite variations X_H are built from existing objects. For q≥2 and r=1/q, the residual energy is 1−r+r^(H+2). Representatives and Cauchy moduli are constructively significant, not merely consequences of hypothetical Hilbert completeness.

| Step | Source | Historical status at 3.0088 (not current verdict) |
|---|---|---|
| Exact finite energy and sharp capacity | [G432](Interfaces/LocalGlobalBridge/Rootless_Global/G432RadialCapacitySharpness.lean), `omegaGeometricVariation_energy_exact`, `omegaCanonicalConeCapacity_least` | Established; actual selected variation class. |
| Concrete Cauchy modulus without the extra assumption | [RadialCauchy](PHASE_III/Phase3_0075/RadialCauchy.lean), `p3by_radial_cauchy`, `p3by_radial_named_cauchy` | Productively host-integrated. |
| Explicit name, limit and uniqueness | [RadialLimit](PHASE_III/Phase3_0076/RadialLimit.lean), `p3bzRadialLimit`, `p3bz_radial_limit_converges`, `p3bz_radial_limit_unique` | Productive according to host 3.0077. |
| Energy of the limiting residual | [RadialCapacity](PHASE_III/Phase3_0077/RadialCapacity.lean), `p3ca_radial_capacity_attained` | Productively integrated at host 3.0078. |
| Orthogonality, named closure, exact tail and projection | [RadialProjection](PHASE_III/Phase3_0078/RadialProjection.lean), [RadialVariational](PHASE_III/Phase3_0078/RadialVariational.lean) | Productively integrated at host 3.0079. |
| Sector support, nested cross pairing and conditional noncommutation | [SectorOverlap](PHASE_III/Phase3_0079/SectorOverlap.lean) | Productively integrated at host 3.0080. |
| Directed best approximation and strict reverse gap | [SectorBestApproximation](PHASE_III/Phase3_0080/SectorBestApproximation.lean) | Nine declarations productively integrated at host 3.0081. |
| Generic best approximation and bridge to existing projectors | [Phase 3.0081](PHASE_III/Phase3_0081/PROJECTION_REUSE.md) | Thirteen declarations productively integrated at host 3.0082. |
| Kirchhoff fixed-point characterisation on the named carrier | [SectorFlowCharacterization](PHASE_III/Phase3_0082/SectorFlowCharacterization.lean) | Seven productively integrated at host 3.0083. |
| Enlarged-sector support, annihilator splitting and named cut modulus | [Phase 3.0083](PHASE_III/Phase3_0083/RESEARCH_FINDINGS.md) | Twenty-six productively integrated at host 3.0084. |
| Finite potential energy and normal row; corrected Green solve | [Phase 3.0084](PHASE_III/Phase3_0084/RESEARCH_FINDINGS.md) | Twenty-five productively integrated at host 3.0085. |
| Actual grounded action and rational Galerkin witnesses | [Phase 3.0085](PHASE_III/Phase3_0085/RESEARCH_FINDINGS.md) | Twenty productively integrated at host 3.0086. |
| Exact finite real projection and named rational source | [Phase 3.0086](PHASE_III/Phase3_0086/RESEARCH_FINDINGS.md) | Twenty-one productively integrated at host 3.0087.
| Named radial frontier continuation and Galerkin cut flow | [Phase 3.0087](PHASE_III/Phase3_0087/RESEARCH_FINDINGS.md) | Forty-four isolated kernel-checked unchanged; configured for integration. |
| Quantitative error, named density and supported kernel decomposition | [Phase 3.0088](PHASE_III/Phase3_0088/RESEARCH_FINDINGS.md) | Thirty-four static candidates. |

See the [host status 3.0087](PHASE_III/Phase3_0088/HOST_EVIDENCE/HOST_STATUS_3.0087.tsv) and [research findings 3.0088](PHASE_III/Phase3_0088/RESEARCH_FINDINGS.md). At that historical stage, the finite real projection was productively integrated while converse density and supported decomposition were candidates. The current formal status is in the registry. The radial construction is reused to continue finite cut flows without introducing a general completion axiom. The confirmed projection applies to the full selected marking class with named sequential witnesses, not free markings or a total projection operator on arbitrary inputs. The global/bilateral T19 problem and general Rev48 obligation are not closed by this particular example.

## 5. What constructive evidence establishes — and what it does not

Construction, existence, uniqueness, canonicity, necessity and universality are distinct. One constructive route need not be the only route. A desired structure must not be hidden in its own assumptions. A general theorem may be generic; applying it to an actual project carrier requires proof of its hypotheses.

The productive mathematical development excludes Mathlib, `Classical.choice`, `sorryAx` and additional project axioms. The permitted profiles include `propext` and `Quot.sound`; this is not axiom freedom. The policy does not mean every candidate or diagnostic module has already passed these checks. See [Provenance Version](PROVENANCE_VERSION.md) for the actual inventory and host scope.

The native project is an algorithmic construction certified by theorems, not a collection of unrelated proofs or a numerical simulation. Computational procedures belong to the same formal constructions. The finite Sturm comparison is a concrete Lean-executed example (see [mathematical core](docs/MATHEMATICAL_CORE.md) and the [0200d host documentation audit](RECOVERY_EVIDENCE/DOC_AUDIT_0200d/CLAUDE_TO_CHATGPT_PHASE3_0200d_DOCUMENTATION_AUDIT.md)); this is not a benchmark of all native procedures. A `Prop` proof need not supply an extractable data function. Computable definition, certified approximation algorithm, compiler executability and practical runtime are separate claims. No canonical quotient representative is selected without justification. Exact identities and exact error bounds do not mean every real admits a finite decimal representation.

A proved obstruction, noncanonical choice, degenerate implication or premise dependence is as much part of the map as a successful construction. The kernel may correctly verify an implication that degenerates in the intended carrier; the 3.0075 ancestor statements are an example. Such evidence is retained but not presented as a stronger mechanism.

## 6. Reading the knowledge base

- [`RESEARCH_REGISTRY.json`](RESEARCH_REGISTRY.json): editorial threads, premises, evidence anchors, statuses and relations. `main_threads` groups existing mathematical threads. `ORIENT-GENESIS` is outside that taxonomy.
- [`H-ORDER-COMPLEX-SPLIT`](PHASE_II/HAUPTFADEN_ORDNUNG_KOMPLEX_SPLIT.md) and [`H-HILBERT`](PHASE_II/HAUPTFADEN_HILBERT_R79/HAUPTFADEN_HILBERT.json): mathematical detail. Actual endpoints follow dependencies, not this guide's reading order.
- [`KNOWLEDGE_BASE_REV43`](PHASE_II/KNOWLEDGE_BASE_REV43/README.md): deterministic projection, search and assembly; [validation report](PHASE_II/KNOWLEDGE_BASE_REV43/GENERATED/VALIDATION_REPORT.json). Historical and superseded assessments are not current proof claims.
- [Current graph and thread map](docs/THREAD_MAP.md): actual type and value/proof dependencies from [the fresh graph](CURRENT_RELEASE_EVIDENCE/graph.tsv). The older `CURRENT_KERNEL` graph is retained only as historical evidence. Source references and editorial edges are not kernel edges.
- [`FUTURE_RESEARCH`](FUTURE_RESEARCH/FUTURE_TASKS.json) and [continuum research](CONTINUUM_RESEARCH/README.md): open boundaries, not implicit assumptions of a completed theory.

For specialist review, follow a concrete declaration to its exact signature, premises, actual dependencies and host profile. For an overview, read L0–L4 and the vertical example. This editorial guide is excluded from independent blind Astra Stage 1; the neutral Stage-1/Stage-2 protocol remains unchanged.

## 7. Maintenance and provenance edition

Keep this guide at the stable project path `GENESIS_GUIDE.md` with the stable ID `ORIENT-GENESIS`. Update concrete examples and statuses from actual evidence; do not create an artificial mathematical thread, parallel registry or theorem change for presentation. Keep the README entry visible across subsequent research rounds.

The provenance edition has a different purpose from a finished specialist paper. It fixes the actual research corpus, including incomplete work and contradictory historical attempts, in a traceable form. See [Provenance Version](PROVENANCE_VERSION.md). It does not change mathematical release status. All current navigation, README files and new documentation use English. Historical German reports and machine-bound identifiers may remain unchanged. Current validation concerns the latest source and host baseline and the integrity of retained frozen provenance, not a replay of archived releases.



## 8. The complement network and the continuum interface

For an actual cut index `a`, the named energy carrier admits the regional projection `P_a` and its complement `Q_a = I - P_a`. The full chart `x ↦ (P_a x, Q_a x)` and its join preserve energy; changing charts is split-after-join. See [the actual atlas](PHASE_III/Phase3_0180/GenesisResponseComplementAtlas.lean). Two disjoint cuts permit reconstruction from full complement data; overlapping cuts can leave a common blind component. The [reconstruction theorems](PHASE_III/Phase3_0181/GenesisComplementReconstruction.lean) specify the actual hypotheses. The [complement network construction](PHASE_III/Phase3_0148/ResponseComplementNet.lean) distinguishes nested orthogonality from relations between siblings. This is a network of relative subspaces, projections and their relations on a shared carrier, not a new primitive spatial graph. Neither its abstract graph layout nor pairwise overlaps reconstruct all joint information.

The [continuum research index](CONTINUUM_RESEARCH/README.md) links the bottom (exact constructive data), middle (certified comparison interface) and top (continuous model) contracts. The middle interface is not itself an assumed continuum. See the [logic boundary](CONTINUUM_RESEARCH/LOGIC_MEASUREMENT_THREAD.md) and [classical realization](CONTINUUM_RESEARCH/CLASSICAL_REALIZATION_THREAD.md) for the distinct questions of premise strength, event semantics and scalar/operation preservation. No physical law follows solely from an algebraic or analytic comparison. Current host and candidate status is held in [the provenance record](PROVENANCE_VERSION.md) and its referenced machine data.
