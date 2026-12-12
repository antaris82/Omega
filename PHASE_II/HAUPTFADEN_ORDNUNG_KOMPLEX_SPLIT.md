# Constructive genesis, arity and depth order: complex, split/para-complex and Lorentz structures

**ID:** `H-ORDER-COMPLEX-SPLIT` · R235 on the host-corrected R234/R233 genesis base; productive Lean sources unchanged. The following retains the historical statuses of the original main-thread document, including its later updates.

Current navigation source: `RESEARCH_REGISTRY.json/main_threads`. No new productive Lean modules.

## ORD-0 — Constructive genesis

**Status:** `PARTIAL_PRODUCTIVE`

Lean type theory, inductive types, List and quotients are explicit foundations, not project-derived theorems. UnitChild → UnaryPath = List UnitChild → TreeN; addition by concatenation, multiplication by repetition, PathLT/PathLE by induction. Child b and Word.depth use the same TreeN carrier. DepthQuotient shows counting after forgetting letters; TriplePath, TreeQ and TreeR have their own relations/quotients. ArityEmbedding preserves word extension and depth; raw word embedding commutes with word extension. Numbers must not be identified with word representatives. Rootless OmegaNode is not WordOmega; G259 provides selected word coordinates relative to an anchor.

**Open:** Determine for each later operator the actual structural premises, transport maps and first nonzero naturality/compression defect. Check information loss through depth, rational and Cauchy quotients, alphabet order preserved under chart transport, and additional choices in energy, boundary conditions and response. Do not claim to derive Lean type theory from the empty tree.

### Why? Investigation programme

- Record type theory (Sort, Type, Prop, induction, recursion, dependent types, equality, quotients) as explicit foundations. Lean-Core List is used, not rederived.
- Distinguish word and number carriers: `TreeN.recN_unique`; `DepthQuotient.cls_eq_iff`, `realize_letter_indep`, `count_add`, `count_mul`. Equal depth is not word equality. Since the latest step is stored at the head, geometric prefix order corresponds to the list suffix relation (`Word.IsDesc`).
- `ArityEmbedding.mapWord_cons`, `depth_mapWord`, `wordOmega_wordSucc`, `vertex_union`, `edge_union`: elementary arity/depth compatibility is already proved. Distinct letters can yield noncommutative concatenation, but this does not prove a response commutator.
- `TriplePath.unary_no_universal_witness`, `TreeQ.ofF_letter_indep`, `TreeQ.ofFrac_letter_dependent`, `TreeQ.arityIso`, `TreeQ.realArityIso`: distinguish representation dependence from arity-independent scalar structure. Number carriers alone do not explain an angle spectrum. Real transfer isomorphisms retain their actual type constraints; no general inversion or completeness is asserted.
- `OmegaNode` is a distinct rootless carrier. `omegaSelectedWordReach_iff_image` and `omegaSelectedWordNode_injective` provide relative word charts. Check axis/anchor selection and permitted automorphisms separately.
- Trace actual type/proof dependencies of G537, G558, G562, G576–G579, B13 and P55 backwards; investigate forwards which elementary diagrams still commute after embedding, energy pairing, harmonic extension and orthogonal projection. The first nonzero defect is a research goal, not an already known origin.

Foundation threads T01–T14 and relevant response/transport threads are included under the same main-thread ID. The full project is navigable through the registry and module graph. No independent new genesis thread is created.

## ORD-1 — Two orders

**Status:** `PARTIAL_PRODUCTIVE`

Separate prefix relation and nested selected alphabets; AnchorLE connects arity with anchor reachability. Rootless Ω: relative chart depth, not an absolute global root. b counts vertices; simplex dimension b−1. Alphabet inclusion is not sector inclusion.

**Open:** Intrinsic character under permitted chart transport; classify incomparability with overlap; no identification with time.

## ORD-2 — Local histories and complex transition planes

**Status:** `PARTIAL_PRODUCTIVE`

B20 historical child compression; G576–G579 stage projectors and response commutators in the four-child ambient star. G577: L_B² equals the stage identity, not an unverified global identity. G579: anticommutation and opposite squares under selection premises.

**Open:** General arity with project number carriers; local commutator carriers, normalisations and multiplicities; check coordinate transport to B20 separately.

## ORD-3 — Split, para-complex, Clifford and Lorentz

**Status:** `PARTIAL_PRODUCTIVE`

B13 signature (1,3) on DoubleZero; b17 final 3→4 transition with B13 form; b18 uniqueness only under historical compatibility. An involution with eigenspaces of dimensions 1 and 3 is not para-complex on the full carrier in the equal-dimensional sense. Two-dimensional carriers can jointly support complex and para-complex operators.

**Open:** Prove support, equal-dimensional ± eigenspaces, anticommutation, transport and normalisation explicitly. Do not identify B20, B13 and P55 or assume b=4 is privileged.

## ORD-4 — Global crossed sector order

**Status:** `HOST_CHECKED_ISOLATED_P55_GENERAL_OPEN`

P55 binary at o, ternary at its child: concrete noncommutativity. R228–R230 classify 0,1/8,1, middle rank one, commutator rank two, J²=−S. R230C reducing commuting remainder.

**Open:** Model formula λ=(q−p)(1−p^(−2k))/((p+1)(q−1)) for 2≤p<q, k≥1, anchor within the selected p sector; general proof and multiplicity open. Incomparability alone does not suffice (disjoint pairs). R228QFormTail remained Claude's task.

## ORD-5 — Orientation, histories, holonomy and operator families

**Status:** `PARTIAL_PRODUCTIVE_AND_ISOLATED`

Arity order enables a sorted commutator definition relative to the order; −J remains definable from the same data. G564 inverse reflection products, G639/G657 rotations, R230 concrete rotation bridge. R226 complexified P55 plane host-checked; R231/R231C global complexified carrier isolated host-checked. R234 concrete reflection-product spectrum and anchor incomparability isolated host-checked. Index order is not application order.

**Open:** Orientation uniqueness only relative to precise compatibility; multi-pair overlap, groups, quaternions, split/Clifford algebras; local/global carrier morphisms; spectrum of actual response steps.

## ORD-6 — Possible physical time

**Status:** `OPEN_HYPOTHESIS_NO_PHYSICS_CLAIM`

Open question whether a temporal structure follows from coexistence and coupling of arity order, relative depth and reversible/ordered response actions. Primitive Ω remains static.

**Open:** Distinguish partial order, iteration index, orientation, Lorentz signature, causal order, continuous/discrete dynamics and metric/operational time. Check nontriviality, invariance, composition, if applicable time measurement/scaling and empirical applicability. R235: nonperiodicity of response iteration as a Lean candidate via UnaryPath.iterate, TreeZ, twoPow and FiveSq.z_even_ne_odd; no physics. No assumed time, growth process or physical interpretation from signature alone.

## Boundaries

- Seven research branches are editorial groups, not new mathematical axioms or dependency edges.
- No necessary linear derivation complex → para-complex → Lorentz → physical time is claimed. Coexistence, independence, obstruction and negative findings have equal standing.
- Separate local and global carriers. A fixed rank-one theorem cannot be transferred to other sector pairs without proof.
- Geometric dimension, simplex dimension and signature indices are not established spacetime dimensions.

## Kernel relation (historical counts)

73 productive graph anchors, 42 maximal target declarations; 4,345 internal T/V dependencies, 2,981 shared with H-HILBERT. Three further productive source anchors were absent from the then-current export and listed separately. No new kernel edges. Isolated and candidate theorems are separate in the registry.

## Navigation (native layout)

```bash
python3 PHASE_II/KNOWLEDGE_BASE_REV43/knowledge.py assemble H-ORDER-COMPLEX-SPLIT
python3 tools/fadenkarte/fadenkarte.py PHASE_II/HAUPTFADEN_HILBERT_R79/CURRENT_KERNEL RESEARCH_REGISTRY.json tools/fadenkarte/FAEDEN_KONFIG.json /tmp/cnna_fadenkarte
```

## Historical developments R237–R252

**R237:** R236 isolated host-checked (365). R237 candidates: discrete response equations, common P55 complex/split plane and Lorentz boost, longitudinal stage covariance, combinatorial crossed position, analytic cross-pairing reduction, half-action and Height/Green obstruction. No physical time, global transport or continuous group claimed. See `RESEARCH_R237_GENESIS_DYNAMICS/R237_RESEARCH_STATUS.md`.

**R237/R238:** R237 isolated host-confirmed, 414 profiles. R238 studies pullback orbit of the indefinite form and concrete Q→P half-action (19 candidates, kernel pending). Form orbit is not autonomous metric dynamics; longitudinal coupling and general cross-pairing open.

**R240:** R239/R239C isolated host-checked. R240 studies rational double trace, general G570/G572 response bridge and possible exception p=2,q=6,k=2 (model angle 1/4, order 3 on one plane). No universal nonperiodicity or physical time. See R240 research status.

**R241:** R240 host-confirmed after patches. R241 layer/trace lemmas (13 candidates). q4/q6 form tails and mode equations open. Exception only within rational model formula; irrational finite orders may be nearby.

**R242:** R241/R241C isolated host-confirmed; form tail closed for all q≥3. R242: 59 candidates for ancestor profiles, gauge-offset back-projection, q-lift interface and conditional binary return traces. Claude: actual q-lift formula; concrete return bounds and mode equations open.

**R243:** R242/R242C isolated host-confirmed (73/44 profiles). All q lifts for b≥0. R243 return trace, MeanSquareNull, concrete AngleMode candidates and periodicity consequences. Senary order three only on angle plane; total order open. See `RESEARCH_R243_CONCRETE_MODES/R243_RESEARCH_STATUS.md`.

**R243C/R244:** R243 isolated host-confirmed (61 profiles), R243C four theorems (noncommutativity and senary plane order three). R244 binary–q, depth one: 21 new candidates; zero return trace and rank classification open. No target senary total order. See `RESEARCH_R244_BINARY_Q/R244_HANDOFF_TO_CLAUDE.md`.

**R244C/R245:** R244/R244C host-confirmed: general binary–q mode, depth one, noncommutative and no positive total period. R245: 33 candidates for cubic polynomial, end modes and q-independent middle rank-one projector. Depth ≥2 and senary total order open. See `RESEARCH_R245_BINARY_Q_RANK/R245_HANDOFF_TO_CLAUDE.md`.

**R245C/R246:** R245/R245C isolated host-confirmed; shared three projectors at relative depth one. R246: signed ancestor paths, shared Q stage, energy and paired matrix, 21 candidates. Ancestor-space invariance and global block classification open; no target senary total order. See `RESEARCH_R246_ANCESTOR_MATRIX/R246_HANDOFF_TO_CLAUDE.md`.

**R246C/R247:** R246/R246C host-confirmed (79+47 profiles), arbitrary binary paths, q≥3, ancestor invariance, norm and global cubic polynomial. R247: generic compression algebra, finite ancestor-kernel combinations and senary total period 6 as candidates, no new kernel proof. Full projector decomposition and global middle rank for arbitrary depth open (Claude). See `RESEARCH_R247_GLOBAL_ORDER/R247_HANDOFF_TO_CLAUDE.md`.

**R247/R248:** R247 isolated host-confirmed (103 profiles), senary global order six at path 00. R247C 65 host-checked theorems, common projectors for each fixed nonempty binary path. R248 general smaller arity: 22 candidates for ancestor incoming coordinate, correction truncation and conditional projection bridge. Form tail, lift, energy and global rank classification for p>2 open. No productive integration.

**R249:** R248/R248C isolated host-checked: general p-to-q form tail, lift and profile energy identity. R249 generalises block pairing, evaluation representative, density and ancestor action; global cubic identity and geometric norm sum candidates. Nonempty selected p paths, p≤q; p=q degenerates, positive middle eigenvalue only if p<q. Full projector and period classification open. No new productive kernel edges.

**R250:** R249/R249C isolated host-checked, general spectral decomposition and q-independent compression projectors at fixed p and path (p<q). R250: 46 candidates for Bézout witnesses from canonical fractions, sharp angle bound, unique exception (2,6,2), general order six in the exceptional case and exclusion of all positive periods otherwise. Geometric completeness and group isomorphisms open. No new productive kernel edges. See `RESEARCH_R250_PERIOD_CLASSIFICATION/R250_HANDOFF_TO_CLAUDE.md`.

**R251/R252:** R251 (30) and R251C (92) isolated host-checked. Geometric completeness, periods and faithful dihedral group normal forms for crossed pairs. Commuting pairs at most four normal forms; exact separation and divisibility kernel open. R252: 41 candidates, general RankData from R249C, rank-two commutator plane, orthogonal support, J²=−S, complex and split geometry on the same plane, rebase transport. No global J²=−I, no identification with B13 or time. See `RESEARCH_R252_GENERAL_COMPLEX_SUPPORT/R252_HANDOFF_TO_CLAUDE.md`. Productive kernel graph unchanged.

## Update 3.0013

Active interpretation and cross-carrier sign comparison in `PHASE_III/Phase3_0013/GENESIS_CORRECTION.md`. Already productive Phase III anchors on pair action, matrix units, diagonal obstruction and response projection supplement the actual target antichain. Forty new candidates for adjacent pairing and histJ/b20/R252/quaternion intertwiners are not yet kernel nodes at that stage. ORD-5 remains open regarding unconditional uniqueness.
