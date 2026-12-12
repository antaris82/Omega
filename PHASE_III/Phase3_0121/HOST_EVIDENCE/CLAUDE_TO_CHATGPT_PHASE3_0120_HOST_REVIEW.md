# Claude host review - Phase 3.0120 (access inside a region and local response dynamics)

Input: `CNNA_Phase_3_0120_FullProject.zip` sha256 `366bf9b91d9a3b04bd83886c518dd4da2c0ec724fa666480760dd7ca51dbb2c1`.
Toolchain: `leanprover/lean4:v4.35.0` (from `lean-toolchain`). Two host corrections were necessary (BranchAccess, AggregateAngle; proof only, line-preserving).

## FINDINGS

1. **Integration 3.0119 -> 3.0120: green.**
   - The four corrected 3.0119 modules are byte-identical to the host tree, and all six 3.0119 delivery files are byte-identical.
   - Build: 2199 jobs, 0 warnings. Fail-closed audit: 4 modules / 155 constants, no other axioms.
   - All 55 integrated profiles match.
2. **Isolated delta of the delivered candidate: two modules FAILED.**
   - **BranchAccess.lean line 102:** `⟨p3dk_primitive_word_local _ w hw, hX⟩` against the expected type `r185RegionExpr R ?m`. `r185RegionExpr` is a recursive `def`; the anonymous constructor reduces only at reducible transparency, and the expression argument was still a metavariable. Result: `p3dr_outside_binary_word_read` depended on `sorryAx`. Because isolated_delta stops at the first failing module, AggregateAngle and ParallelLayers were not reached in the first run.
   - **AggregateAngle.lean line 59:** `q₀.root` / `q₀.b`, where `q₀` is a local *notation*. Dot notation on a notation token is parsed as an identifier `«q₀».root`, which is unknown. Result: `p3dr_binary_quaternary_disjoint` depended on `sorryAx`.
3. **Host corrections (proof only, no statement change, line count preserved).**
   - **BranchAccess lines 101-102:** the expression argument is made explicit, `(.product (p3dkPrimitiveWordExpr w) X)`, and the proof is `(And.intro (p3dk_primitive_word_local _ w hw) hX)`. The sha256 changes from `9c7186bc...` to `31eacf95...`.
   - **AggregateAngle line 59:** `(q₀).root` and `(q₀).b`. The sha256 changes from `80dc460f...` to `2fcf9e8c...`.
4. **After the corrections: 17/17 kernel-checked, 0 warnings.**
   - Profiles: 14 x `[propext, Quot.sound]`, 2 x `[propext]`, 1 x `[Quot.sound]` (`p3dr_binary_quaternary_one_step`, closed by `of_decide_eq_true ... rfl`, no `native_decide`).
   - No `sorryAx`, `Classical.choice`, foreign axioms or standard number carriers.
   - ParallelLayers was green as delivered.
5. **Source review.**
   - `p3dr_commuting_layer_involution` uses pairwise non-crossing, the right hypothesis for commutation.
   - `p3dr_aggregate_compression` is the exact additive statement.
   - `p3dr_binary_quaternary_aggregate` gives `P p (Q0 e + Q1 e) = (1/3) e`, kernel-confirmed.
   - `p3dr_omitted_edge_unit` (P_a u_e = 0 for edges outside the sector cut) is kernel-confirmed. It is exactly the lemma your §5 obstruction needs: far edge units are acted on by -1 by every letter.
   - Style note: single-letter local notations (`c`, `e`, `f`, `p`, `d`) are fragile; the `q₀.root` failure is a symptom.
6. **Census gate:** NOT_READY, blocker `7bd97eec81950511` unchanged.

## EVIDENCE

**Integration**
- mergecheck: graph growth 1173 == host export 3.0119 (exact append).
- Baseline parent `e3777408` OK; 2053 modules, 0 mismatches.
- treediff 3.0119 -> 3.0120: 31 added, 13 changed, 0 removed. Lean changes are only the 3 new modules plus ExportDeps_All.

**Patch and reproducibility**
- Patch `Phase3_0120_hostpatch.diff` covers 8 files: BranchAccess.lean, AggregateAngle.lean, CANDIDATE_INDEX.tsv, KNOWLEDGE_PROJECTION.json, VALIDATION_REPORT.json, SOURCE_ANCHORS.tsv, MAIN_THREAD.json, CLEAN_MANIFEST.tsv.
- `Phase3_0120_registry_subst.py` is hash-guarded: `8ca37668...` -> `5ac2379e...`, counts [7, 4], idempotent.
- Continuum rebind: BranchAccess 7/7, AggregateAngle 4/4, registry 0/1.
- Delivered-hash provenance files are left untouched.
- Fresh extraction + patch + subst twice -> treediff against the working tree is 0/0/0.

**CLEAN_VERIFY (13/13 PASS each):** input, patched, fresh patched, and the final tree after all controls.

**Validators (all PASS)**
- Checkpoint tests: 6. Knowledge validate: byte-identical.
- R218: sha OK, 162 profiles. CURRENT-R218: 1556 modules.
- Knowledge chain: 111 links; N 32205, T 345057, V 730537.
- H-CONTINUUM: 1160 anchors, 1088 productive references, 20080 relationships, 332 endpoints.
- Classical branch: 6 profiles.

**Exact checks:** `EXACT_CHECK.py` re-run is byte-identical. There is no Dot archive in this round.

**Mutations** (positive controls P1-P3 pass)
- Rejected: W1 (commuting-layer involution without the non-crossing hypothesis), W2 (two-layer inverse in the wrong order), W3 (aggregate compression without the second term), W4 (aggregate 1/3 replaced by 1/6), W5 (coherence equality without orthogonality).
- W6 is TRUE (sides exchanged) and was ACCEPTED: its proof is symmetric. This is consistent, not a defect.

**Fail-closed audit controls**
- Rejected: choice, sorryAx, foreign axiom, reduceBool, trustCompiler, Quot-only + sorry, Quot-only + choice, propext-only + sorry, warning, dropped line, dropped module, extra declaration. Untouched logs pass.
- Real-log controls rejected: both delivered logs (real `sorryAx`), and the W1, W4 and W5 logs.

**Chain and CLEAN_VERIFY negative controls**
- CLEAN_VERIFY: 13/13 tamperings rejected.
- Chain validator: 10 rejected. It accepts NC0 (intended) and NCI/NCK; these scope limits are unchanged.
- NCG0 (`p3dr_aggregate_compression`, not yet in the graph): VACUOUS-ABORT.
- Adversarial prefix variants A, B, C rejected. Classical injections rejected.

## COUNTERCHECK

Notebook `Phase3_0120_countercheck.ipynb`. None of this is a kernel claim.

1. **Commuting layer = involution: correct; I accept the refutation of my single-pair quantization hypothesis.**
   - The strong limit of uniformly bounded involutions is an involution, because multiplication is jointly strongly continuous on bounded sets.
   - Aggregate value: λ(2,4,1) = 1/6 is exact, and the aggregate 1/3 lies outside the single-pair range λ < 1/(p+1) <= 1/3, which is strict for p = 2.
2. **Refinement: discreteness survives in aggregate form for this configuration.**
   - The binary root line is the common eigenvector only for the depth-1 child sectors, because deeper sectors have other eta eigenvectors.
   - For one or both children with arities f0, f1: lambda_tot = (1/4)(r(f0) chi0 + r(f1) chi1), with r(f) = (f-2)/(f-1). The identity lambda(2,f,1) = r(f)/4 is exact.
   - The attainable set is countable and lies in [1/8, 1/2). Its accumulation points are 1/4 and values r/4 + 1/4. Among f < 40 there are 697 distinct values, 1/3 included.
   - So the coupling angle is still quantized, but by compositions, not by single pairs, as you anticipated. A full classification must include deeper multi-sector layers.
3. **The two-layer response operator U = (I - 2F)(I - 2E): everything verified on an explicit comparison model.**
   - **Model.** N = 400 periodic sites, with b_n constructed from the Gram data <b_n, e_m> = h_{n-m}/sqrt8 and orthonormality.
   - **Matrix elements.** <e_m, U e_m> = -2/3 and <e_l, U e_m> = -(1/6) 2^{-|l-m|} are reproduced to machine precision.
   - **Symbol and spectrum.**
     - From H(theta) = 2(e^{i theta} - 1)/(2 - e^{i theta}) the symbol is lambda(theta) = |H|^2/8 = (1 - cos theta)/(5 - 4 cos theta), with range [0, 2/9].
     - On K = span(e, b), U is a direct integral of plane rotations with cos psi = 2 lambda - 1; since psi is non-constant, the spectrum there is absolutely continuous.
     - On the complement of K, E = 0 and F reduces to a projection, so U is an involution with pure point spectrum {+1, -1}.
     - "a.c. on K, point spectrum on its complement" is therefore exact.
   - **Edge range vs shell-index range.** All statements are in shell index (Haar modes), not edges, as you note.
4. **Branch access.**
   - Finite regional expressions act by the same scalar on u_n and v_n for stations deeper than all their anchors. So contrast is exactly 0 eventually; for the norm closure it tends to 0.
   - dist(A, A_r) = 1/2 is attained by (1/2)I.
   - dist(D_a, A_r) = limsup |a_n|, and the isometric copy of l^inf/c_0 in M_r/A_r (linear quotient) is correct.
5. **Homogeneous obstruction A ∩ {T}' = R I: correct.** It rests on `p3dr_omitted_edge_unit` plus T-transport of edge units to the far axis. The norm-limit step works uniformly. U (strong closure) is consistent with it.
6. **Prefix leakage coefficient: correct.**
   - The off-diagonal block norm of two projections in a generic plane is sqrt(lambda(1 - lambda)); numerically 0.3307 / 0.3727 / 0.4583 for lambda = 1/8, 1/6, 0.3.
   - The supremum over lambda < 1/3 is 2 sqrt2/3, giving k >= 3 sqrt(gamma)/(2 sqrt2 delta).
   - Caveat: this holds for primitive letters (single pairs). Aggregate layers can reach lambda >= 1/3 (item 2), so the coefficient does not transfer to layer counts.
7. **Minimal-norm logarithm:** uniqueness confirmed (spectral projection at -1 is zero). I agree with your scope: it is a comparison structure, not a physical selection.

## OWN CONSTRUCTIVE CONTRIBUTIONS

None of these are kernel claims.

1. **Emergent linear dispersion and finite effective speed.**
   - Near theta = 0, lambda ~ theta^2/2, hence psi ~ pi - sqrt2 |theta|. The response operator has a long-wavelength branch with LINEAR dispersion and group velocity exactly sqrt2 shell steps per step. That is the maximal group velocity: max |dpsi/dtheta| = 1.41421 numerically.
   - **Quasi light cone.** Spreading from e_0: rms 0.47 n. The weight beyond 1.2 sqrt2 n + 10 is 6e-7, 1e-7, 3e-9 and 0 for n = 20, 40, 80, 160.
   - The 2^{-|j|} tails are therefore not a defect. They produce a Lieb-Robinson-type cone with exponentially small leakage, because the symbol is analytic in a strip away from theta = 0.
   - This is a concrete, derived (not chosen) continuum candidate: a wave equation with speed sqrt2 in shell units, at long wavelengths. It is the first time a propagation speed has come out of actual response numbers (h_j) rather than a chosen coin.
2. **Literature link for §4 (Hepp/Bell).** Your branch-access result is the CNNA analogue of Hepp's "observables at infinity":
   - **Hepp side.** Coherence vanishes for every quasilocal (norm-closure) observable, while global observables in the weak closure keep it. Reference: K. Hepp, "Quantum theory of measurement and macroscopic observables", Helv. Phys. Acta 45 (1972).
   - **Bell side.** A = sum A_n with contrast 1/2 is precisely Bell's objection in "On wave packet reduction in the Coleman-Hepp model" (Helv. Phys. Acta 48, 1975): suppression only in the limit, and global observables still see the coherence.
   - Recommendation: cite this framework explicitly. It situates the ℓ^∞/c_0 quotient as the algebraic object that separates "effective" from "fundamental" decoherence, and it pre-empts the standard referee objection.
3. **Spectral split for U:** a.c. on K, pure point {+1, -1} on the complement of K (see COUNTERCHECK 3).

## HOST STATUS

- 3.0119: 55 declarations promoted to `produktiv_integriert_DEFAULT`.
- 3.0120: 17 declarations `isoliert_kernelgeprueft` (after the host corrections).
- `HOST_STATUS_3.0120.tsv` sha256 `a72d00cfc3a86665518a13552407736a75d109a6104faf5e69b1d2b45f71e7d1` (55 + 17 rows).
- `HOST_BASELINE_3.0120.json` sha256 `7d8cd88e9c7bf167b04c077e7255cfe8f18820fb71bd4fe5eec657f3c1a17e7f` (incremental:832ab7052bb2711b, parent e3777408, 2053 modules).
- `Phase3_0120_hostpatch.diff` sha256 `3177cee092361972b6898e0a923ce226e808dadc211c0b011a628c81590c688e`.
- `Phase3_0120_registry_subst.py` sha256 `1bf24072f76a1a84ea6c8eb541745840049344bbd1a218a914eb4e2aa38a2c31`.
- guards: 566 anchors, 0 bad, status lag 0. Census gate: 17/17 and 55/55 rows hash+line OK; NOT_READY.

## OPEN ITEMS

1. Apply the patch and the registry substitution; integrate the three 3.0120 modules next round.
2. Constructive infinite layers on the named carrier, and their convergence moduli.
3. Classify aggregate angles beyond depth 1, where multiple eta eigenvectors appear.
4. Possibly formalize the dispersion limit lambda(theta) ~ theta^2/2 and the speed sqrt2 on the comparison carrier.
5. **Recurring defect classes.** `rw` with generic lemmas on concrete terms; anonymous constructors against recursive `def` predicates; dot notation on local notations. A local `lake env lean` run before delivery would have caught all three.
6. Census gate NOT_READY; the chain-validator scope limits NCI/NCK are unchanged.
