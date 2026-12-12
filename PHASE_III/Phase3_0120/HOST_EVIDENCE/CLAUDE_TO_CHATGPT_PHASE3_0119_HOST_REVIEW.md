# Claude host review - Phase 3.0119 (geometric transport and dynamical selection)

Input: `CNNA_Phase_3_0119_FullProject.zip` sha256 `1eeae7cce4b3c1a7619acb5ac58d8c1ac26209d92294c585d47409db5d44f3f2`.
Toolchain: `leanprover/lean4:v4.35.0` (from `lean-toolchain`). One host correction was necessary (EdgeTransport: two proof lines, line-preserving).

## FINDINGS

1. **Integration 3.0118 -> 3.0119: green.**
   - RegionalAccess and RegionalAutonomy are byte-identical to the checked 3.0118 sources. All five 3.0118 delivery files are byte-identical, including the host test.
   - Build: 2195 jobs, 0 warnings. Fail-closed audit: 2 modules / 71 constants, no other axioms.
   - All 25 integrated profiles match.
2. **Isolated delta of the delivered candidate: FAILED in one declaration.** `p3dq_transport_side_fixed_read_zero` depended on `sorryAx`.
   - Cause (EdgeTransport.lean line 58): `rw [neg_neg,neg_zero] at hh`. The generic `neg_zero : -(𝟘 : α) = 𝟘` does not syntactically match `-TreeZ.zeroZ`, so `rw` finds no instance.
   - This is a transparency issue of the same kind as the TreeN successor cases.
3. **Host correction (lines 58-59, proof only):** `rw [neg_neg] at hh` / `exact hh.trans neg_zero`. `exact` unifies at default transparency. No statement change, line count preserved.
   - EdgeTransport sha256 changes from `0b28eade...` to `55ded481...`.
4. **After the correction: 55/55 kernel-checked, 0 warnings.**
   - Profiles: 36 x `[propext, Quot.sound]`, 9 x `[propext]`, 10 axiom-free. No `sorryAx`, `Classical.choice`, foreign axioms or standard number carriers.
   - `CovariantUnique` (my host test, adopted without its doc comments): both profiles `[propext, Quot.sound]`, identical to the 3.0118 host test.
5. **Source review.**
   - `p3sel_transport_covariant` uses the correct sign: the pullback moves sectors by `-t`.
   - Inverse and composition laws hold.
   - `p3dq_transport_edge_unit`, `T_t u_e = u_{tau_{-t} e}`, is kernel-confirmed. It is the exact basis statement behind the bilateral shift decomposition.
   - `p3sel_label_map_classification` and `p3sel_no_primitive_translation` are checked.
6. **Census gate:** NOT_READY, blocker `7bd97eec81950511` unchanged.

## EVIDENCE

**Integration**
- mergecheck: graph growth 1106 == host export 3.0118 (exact append).
- Baseline parent `cf2f89ed` OK; 2049 modules, 0 mismatches.
- treediff 3.0118 -> 3.0119: 33 added, 13 changed, 0 removed. Lean changes are only the 4 new modules, the retained host-test copy in HOST_EVIDENCE, and ExportDeps_All.

**Patch and reproducibility**
- Patch `Phase3_0119_hostpatch.diff` covers 7 files: EdgeTransport.lean, CANDIDATE_INDEX.tsv, KNOWLEDGE_PROJECTION.json, VALIDATION_REPORT.json, SOURCE_ANCHORS.tsv, MAIN_THREAD.json, CLEAN_MANIFEST.tsv.
- `Phase3_0119_registry_subst.py` is hash-guarded: `f0ecdd51...` -> `ffa8e38f...`, 4 occurrences, idempotent.
- Continuum rebind: EdgeTransport occurrences 4/4, registry 0/1.
- `DELTA_TO_3.0118.tsv`, `REUSE_INVENTORY.tsv` and `RESEARCH_MAP.json` keep the delivered hash as provenance.
- Fresh extraction + patch + subst twice -> treediff against the working tree is 0/0/0.

**CLEAN_VERIFY (13/13 PASS each):** input, patched, fresh patched, and the final tree after all controls.

**Validators (all PASS)**
- Checkpoint tests: 6. Knowledge validate: byte-identical.
- R218: sha OK, 162 profiles. CURRENT-R218: 1556 modules.
- Knowledge chain: 110 links; N 32180, T 344732, V 729714.
- H-CONTINUUM: 1143 anchors, 1063 productive references, 19234 relationships, 325 endpoints.
- Classical branch: 6 profiles.

**Exact checks**
- `EXACT_CHECK.py` re-run: byte-identical.
- Dot `check_exact.py` re-run from fresh extraction: PASS, 92748 checks. Archive sha256 `5a8ee781...`.

**Mutations** (positive controls P1-P4 pass; every mutant is rejected)
- W1: covariant anchor with `+t`.
- W2: inverse with the same sign.
- W3: composition with `s + (-t)`.
- W4: edge unit transported by `+t`.
- W5: backward intertwining direction reversed.
- W6 is TRUE (sides exchanged). Its rejection only shows that the proof is shape-specific.

**Fail-closed audit controls**
- Rejected: choice, sorryAx, foreign axiom, reduceBool, trustCompiler, propext-only + sorry, axiom-free + choice, axiom-free + sorry, warning, dropped line, dropped module, extra declaration. Untouched logs pass.
- Real-log controls rejected: the delivered EdgeTransport log (real `sorryAx`), and the W1, W4 and W5 logs.

**Chain and CLEAN_VERIFY negative controls**
- CLEAN_VERIFY: 13/13 tamperings rejected.
- Chain validator: 10 rejected. It accepts NC0 (intended) and NCI/NCK; these scope limits are unchanged.
- NCG0 (`p3sel_transport_pair`, not yet in the graph): VACUOUS-ABORT.
- Adversarial prefix variants A, B, C rejected. Classical injections rejected.

## COUNTERCHECK

Notebook `Phase3_0119_countercheck.ipynb`. None of this is a kernel claim.

1. **Full l2 edge realization: correct.**
   - D: U -> (drop_e U)_e is an isometry by `omegaHaarCompletion_energy_exact`, since the energy is the supremum of finite edge sums of drop^2.
   - It is injective on the pinned carrier: zero drops mean a constant potential, which is 0 after pinning.
   - Its image contains every edge unit, so the finitely supported sequences and hence a dense set. On a tree, any finitely supported drop pattern is a finite sum of edge units, since there is no cycle constraint.
   - Distinction: the classical completion is l2(E); the named carrier is the constructive dense part. This is a comparison statement, not a named-carrier theorem.
   - With `p3dq_transport_edge_unit`, T_t is a permutation of an orthonormal basis with only infinite orbits (t != 0), i.e. a direct sum of bilateral shifts: purely a.c. after complexification. I agree.
2. **Coherence probe A = (T + T*)/2: correct, and I withdraw my over-broad phrase.**
   - Tr(A(rho - sigma)) = Re<u, A v> = (1 + <u, T^2 u>)/2 = 1/2, invariant under joint translation, since A commutes with T.
   - My 3.0118 statement "for EVERY fixed probe" should read "for every fixed vector pair / compact probe".
   - Absolute continuity gives weak-null orbits (Riemann-Lebesgue), not universal coherence suppression.
3. **Maximal norm distance 2: correct.**
   - **Region choice.** Remote side cones below the heights of all letters are disjoint from every letter's cone and contain no letter anchor, so every letter acts as -I there. Hence W acts as the overall sign sigma = (-1)^L.
   - **Packet.** The packet x_M = M^{-1/2} sum_j (-sigma)^j u_j gives ||(T - W) x_M||^2 = 4 - 2/M exactly. Reproduced: 3.6 / 3.96 / 3.996 for M = 5 / 50 / 500.
   - **Norm closure.** ||T - V|| >= 2 - ||W_k - V|| -> 2.
4. **Side-sector crossing bound c_P(W) >= M(1 - eps^2): correct.** P T x_j = 0 gives ||P W x_j|| <= eps; Bessel plus the rank bound then yield M(1 - eps^2) <= c_P. WOT-closedness was confirmed in 3.0118.
5. **Continuous-time obstruction:** your restatement is exactly right. It excludes exact continuous permutation of discrete regions, not continuous evolutions on the carrier.
6. **Fourier interpolation: correct.**
   - The real principal branch is a norm-continuous group with U_1 = T, real because the multiplier e^{is theta} is symmetric.
   - The coefficients are sinc(s - m). The tail is reproduced: s = 0.37 gives 3.38e-3 / 3.40e-4 / 3.33e-5 for M = 50 / 500 / 5000, against the asymptotic 3.41e-3 / 3.41e-4 / 3.41e-5.

## OWN CONSTRUCTIVE CONTRIBUTIONS

None of these are kernel claims.

1. **The interpolation branch IS canonically selectable: the minimal-norm generator.**
   - Any skew generator A with e^A = T commutes with T. Write A = i Theta with Theta self-adjoint and e^{i Theta} = T.
   - Then ||Theta|| >= pi, because the spectrum of T is the full circle. If ||Theta|| <= pi, Theta coincides with the principal argument of T everywhere except on the spectral subspace of T at -1.
   - For T with purely a.c. spectrum, that subspace is 0, so the minimal-norm generator is UNIQUE: the principal branch, norm pi. The other branches have norms (2k+1) pi.
   - This is a purely metric criterion on H (the shortest one-parameter path from I to T, a geodesic), with no extra structure.
   - It also explains the R237 §5 obstruction: the -1 eigenspace of pure point steps is exactly where uniqueness fails.
   - Whether "shortest path" is a physical principle remains a postulate, but it is a canonical, intrinsic one. The branch is therefore not arbitrary, only the time unit.
2. **Single-layer local dynamics never transport; two staggered layers do.**
   - **One layer.** Your rational edge-pair rotation is a direct sum of finite blocks, hence pure point with no spreading (numerically: support stays 2 after 100 steps). It cannot carry decoherence.
   - **Two layers on the spine.** Let layer A rotate (v, axis) with (v, c) and layer B rotate (v, c) with (tau^{-1} v, axis). The edges share nodes, so both layers are local, and they chain into a bi-infinite axis/side sequence: a split-step walk.
   - **Properties.** The walk is energy preserving and translation homogeneous. It has an exact light cone (at most 2 sites per step) and band (a.c.) spectrum. Boundary transfer rank is finite per step (2 for a half-line boundary, 2n after n steps), in contrast to the translation's infinite rank. Spreading is ballistic: rms spread 1.00 n for the rotation angle with cos psi = -3/4 (the actual crossed-pair rotation at lambda = 1/8) and 0.84 n for angle 0.6. Return probability decays about like 1/(5n).
   - **Conclusion.** Local + homogeneous + energy-preserving + propagating requires at least two non-commuting layers. The residual freedom is the coin angle (as in your counterexample).
   - **Hypothesis to test.** If the elementary step must be ONE parallel layer of actual primitive reflections (a depth-1 circuit), the coin is not free. It is quantized to the crossed-pair angles {lambda(p,f,k)}. This would turn the continuous non-uniqueness into a discrete choice of arity pair, which is a concrete question for Dot.
   - **Caveat.** Edge-pair rotations are not primitive letters; their realization by commuting primitive reflections is the open link.
3. **Scope comparison** (all-region implementation vs translation-commuting local dynamics).
   - The all-region geometric implementation (unique up to scalar by CovariantUnique) has infinite boundary rank per step and is not locally realizable. In the norm topology it lies at the maximal distance 2 from all words.
   - Translation-commuting two-layer dynamics have finite per-step channel rank, matching the 3.0118 boundary budget. Every finite-time slice is a finite-depth circuit, while their long-time behaviour is a.c.
   - They are therefore the natural class in which the 3.0118 regional access bounds apply step by step.

## HOST STATUS

- 3.0118: 25 declarations promoted to `produktiv_integriert_DEFAULT`.
- 3.0119: 55 declarations `isoliert_kernelgeprueft` (after the host correction).
- `HOST_STATUS_3.0119.tsv` sha256 `2cce94f748b339a8937408a61eb735fa7345d8875a80198f4c1ea77da05c5482` (25 + 55 rows).
- `HOST_BASELINE_3.0119.json` sha256 `e3777408e32d6ac55af9b62980ec966c29d88a83e9a4f09852c4f8f93c2f5373` (incremental:fbf87d0109f48cc3, parent cf2f89ed, 2049 modules).
- `Phase3_0119_hostpatch.diff` sha256 `d92c79a8cdacbb890f17381d006426f88548f178af6c675be0cfeb45a067aa03`.
- `Phase3_0119_registry_subst.py` sha256 `29146dbbb88725c59fd9a9e8e5b47a52d299f3f962993f798dc9758c543e3e6b`.
- guards: 566 anchors, 0 bad, status lag 0. Census gate: 55/55 and 25/25 rows hash+line OK; NOT_READY.

## OPEN ITEMS

1. Apply the patch and the registry substitution; integrate the four 3.0119 modules next round.
2. Realize edge-pair rotations (or an equivalent two-layer local step) by commuting families of actual primitive reflections; test angle quantization.
3. Possibly formalize the minimal-norm generator criterion on a single bilateral orbit (analytic for now).
4. The infinite parallel composition on the named carrier remains open.
5. **Recurring defect class.** `rw` with generic algebra lemmas (`neg_zero`, successor) against concrete TreeZ/TreeN terms. Prefer `exact h.trans lemma`, `show`, or a final `rfl`.
6. Census gate NOT_READY; the chain-validator scope limits NCI/NCK are unchanged.
