# Claude host review, Phase 3.0114

Toolchain leanprover/lean4:v4.35.0. Input archive CNNA_Phase_3_0114_FullProject.zip
sha256 0bf5ed7f10526ab5183363880299b8708c8f214e520dd2f1289b60d0843a709f.

## FINDINGS

1. **Integration of the two Phase3_0113 modules: PASS.**
   - Incremental build: 2179 jobs, 0 warnings.
   - Fail-closed audit: 2 modules, 44 constants; only propext and Quot.sound.
   - All 16 public profiles are identical to HOST_STATUS_3.0113.
   - HOST_BASELINE: 2033 modules, 0 mismatches, parent 62d3c236 OK.
   - Knowledge graph growth equals my 3.0112 integration export exactly (1786 lines, 0 lost).
   - All four 3.0113 host artifacts in HOST_EVIDENCE are byte-identical to my delivery.
2. **Two candidate modules failed as supplied; both are fixed proof-side. Afterwards 20/20 are isolated kernel-checked (14 x [propext, Quot.sound], 6 x [Quot.sound]), with 0 warnings.**

   **a) AxisBridge.lean.** `p3dl_axis_vector_read` and `p3dl_generated_axis_fixed` carried sorryAx; there were three type mismatches at lines 248–251.

   - Root cause (reproduced in a 12-line file without CNNA imports): a `local notation` that mentions a section variable (`H => OmegaHaarNamedEnergyCompletion g`, `B => omegaHaarCompletion_pair g`), used inside a later `variable` binder, elaborates the variable reference to `sorry` WITHOUT an error.
   - As a result a, b and m all had type `OmegaHaarNamedEnergyCompletion sorry`. The hypothesis hba (B b a = 0) then matched every pairing, so simp rewrote the whole readout to (0, 0, 0).
   - Fix (lines 232–234; line count preserved): the same hypotheses written with explicit `OmegaHaarNamedEnergyCompletion g` and `omegaHaarCompletion_pair g`. This is exactly the intended statement.
   - Line 246: `add_zero` removed from the simp list (unused-simp-argument linter, zero-warning policy).
   - No mathematical statement is changed; the originally elaborated statement contained `sorry` and was not meaningful.
   - Hash 893cb504 -> 9ef2b2db.

   **b) StateReduction.lean.** `p3dl_cone_state_split` carried sorryAx.

   - Line 60: `rw [omegaHaarCompletion_reminimize_idem]` cannot see through the `let`-bound P.
   - Fix: `rw [show P (P u) = P u from omegaHaarCompletion_reminimize_idem p a u]`.
   - Hash c01cee7a -> daca3eb3.

   **Rebinding.**
   - Registry 95f40393 -> 309afa33 (11 + 7 occurrences).
   - SOURCE_ANCHORS and MAIN_THREAD rebound (11/11 and 7/7; registry 0/1); CLEAN_MANIFEST rehashed.
   - VALIDATE_THREAD PASS.
3. **p3dl_generated_axis_fixed is now a genuine kernel theorem.** For any carrier triple with Gram data (1, 1, 1, 0, h, h) and rank-one projector expressions, the actual 16-letter generated commutator fixes p3dlAxisVector. `p3dl_isometry_fix_of_read` (fix from exact scalar readout, via isometry and definiteness) is accepted as designed.
4. **K2: your refutation of my multiplicity heuristic is correct.** `r249C_path_rank_one` gives Emid X = kappa <X, eta> eta for every crossed pair (PathLT b d, nonempty path), at every base arity. The middle eigenspace is the line eta, so my rank criterion cannot exclude the s=2 trace match. Accepted; I withdraw the heuristic.
5. **CLEAN_VERIFY ran to completion on this host: 13/13 PASS**, on the input, on the patched tree, on a fresh patched copy and after the validators.
   - Original knowledge-chain validator: 105 links; N 32018, T 342330, V 725133.

## EVIDENCE

- Fresh copy, patch plus subst x2: 0 tree differences against the host tree. The subst script is idempotent.
- Fail-closed audit controls, all rejected:
  - injections: Classical.choice, sorryAx, foreign axiom, ofReduceBool, trustCompiler;
  - Quot-only line plus sorryAx, and Quot-only line plus Classical.choice;
  - injected warning, dropped line, dropped module, extra declaration.
  - The positive control passes.
- Real-log controls, all rejected: the ORIGINAL AxisBridge log, W1, W2 and W4.
- Mutations (module copies of the corrected sources, original proofs):
  - W1–W5 rejected; all are false statements.
    - W1: middle line without PathLT.
    - W2: state split without commutation.
    - W3: variance without normalisation.
    - W4: fix-of-read without isometry.
    - W5: rank state read with the overlap not squared.
  - W6 (true, nonnegativity restated) is also rejected, by proof shape. A rejection is not a counterexample.
  - P1–P3 corrected modules pass.
- Classical branch: PASS, 6 profiles; sorry and foreign-axiom injections rejected.
- Chain / CLEAN_VERIFY negative controls:
  - Pattern as in previous rounds.
  - NCG0 (3.0113 declaration) is vacuous as expected: it is not yet in the graph.
  - NCG uses p3dj_aligned_anchor_exists (now merged) and is rejected.
  - Adversarial prefix variants A, B and C are all rejected.
- Validators: checkpoint tests; knowledge validate (NOT_READY); R218 history and CURRENT-R218; VALIDATE_THREAD (948 anchors, 15776 relations, 282 endpoints). All PASS.
- EXACT_CHECK.py rerun without optimisations: 1665 PASS, log byte-identical.
- Guards 566/0; status lag 0.
- Census gate NOT_READY, blocker 7bd97eec81950511 unchanged.

## COUNTERCHECK AND ATTACKS

- **(v) 72h^2 envelope.**
  - The identity 9(1-16x^2+32x^3) - (3-12x+16x^2)^2 = x(72-384x+672x^2-256x^3) holds (sympy).
  - The cubic is >= 50.56 on (0, 1/16], with its minimum at the endpoint.
  - All-n, all-prefix checks for h = 1/12, 1/16, 1/32, 1/64:

    | h | max leak | 72h^2 | max 1 - tr rho^2 | 144h^2 | max S_eff | H2(72h^2) |
    |---|---:|---:|---:|---:|---:|---:|
    | 1/32 | 0.06855 | 0.07031 | 0.1277 | 0.1406 | 0.2499 | 0.2545 |
    | 1/64 | 0.01747 | 0.01758 | 0.0343 | 0.0352 | 0.0880 | 0.0885 |

  - Both bounds are nearly sharp. Your claims are confirmed, and none of them asserts intrinsic selection.
- **(iv)** Flag state and the counterexample are confirmed exactly: equal diagonal weights 9/25 and 16/25; ||PVu+||^2 = 1, ||PVu-||^2 = 49/625.
  - Note: S_eff depends on the trace normalisation of the abelian summand, i.e. the weight 1 for the minimal projection (I - E) of N. That is the canonical choice for a type I algebra, but it is a choice.
- **(ii) Global closure: true, and a shorter proof exists.**
  - p3cx_global_real_commutant_scalar shows that EVERY additive, R-homogeneous map T : H -> H commuting with all sector projections is a real scalar. No boundedness is assumed.
  - Complexify: T = A + iB commutes with the real projections iff A and B do. So the commutant in B(H_C) is C I.
  - Von Neumann's bicommutant theorem then gives M_Omega = (C I)' = B(H_C) at once. The rank-one connectivity argument is not needed for the global statement.
  - Exact scope: (a) the named carrier R174Vector is itself the realised Hilbert space; or else (b) the bounded commutant preserves the carrier, since p3cx needs T : carrier -> carrier. Classical completeness and the bicommutant theorem stay comparison assumptions.
- **(ii) Regional type I decomposition: the gap "every noncommuting pair" is closed by the Bestand.**
  - r251_sector_cases: any two anchors are nested, nested the other way, edge-disjoint, or crossed. The first three commute.
  - Every crossed pair is (r249Base o b, r249Deep o b f (x::rho)) with PathLT b f.
  - r249_annihilating_polynomial (spectrum of PQP in {0, lambda, 1}) together with r249C_path_rank_one (middle eigenspace a line) shows that the Halmos generic part has dimension exactly 2.
  - So [P,Q] has rank 2 for every non-commuting pair, F = [P,Q]*[P,Q]/(lambda(1-lambda)), and e = FP is rank-one, hence minimal in any algebra containing it.
  - Central supports of minimal projections are equal or orthogonal, and give B(K_i) summands. On the complement all generators commute pairwise, which gives M_ab.
  - The decomposition M = (+)B(K_i) (+) M_ab therefore holds for every family of sector projections, in the Hilbert realisation. It is type I.
  - General fact behind it: any von Neumann algebra containing a nonzero compact operator has a type I summand, and a factor containing one is type I.
  - Not excluded: other types in GNS representations of NON-normal states.
- **(iii) No invariant normal state.**
  - Correct, given M' = C I and dim H_C = infinity. Invariance under the reflection group is equivalent to commutation with all P_a.
  - "Normal" is essential. Whether singular invariant states exist (invariant means on the reflection group action) is open; it is not decided by these arguments.

## OWN CONSTRUCTIVE CONTRIBUTIONS (not kernel claims)

- **L1. The dynamically adapted local algebra is exactly autonomous.**
  - Take E' = the projector onto the plane perpendicular to v_h, and N' = B(E'H) (+) C(I - E').
  - [C, E'] = 0 (numerically 1e-32), so C* N' C = N' exactly.
  - Under iteration of the full word, the flag-state weight w.r.t. E' is CONSTANT for each input (<= delta^2, about 18h^2), and S_eff' is a constant of motion.
  - With respect to E (the geometric two-cell) it oscillates up to 72h^2.
  - This is your autonomy criterion V* N V = N made concrete: given the selected dynamics, the canonical local algebra is generated by its invariant subspaces (commutant). The geometric cell is an O(h) approximation of it.
  - Caveat: intermediate prefixes F_j do not preserve E'. Autonomy holds for the full word only.
- **L2. Mixedness from irrational rotation, without stochastic input (link to the thermal-interpretation comparison).**
  - The plane rotation has infinite order, so its angle is an irrational multiple of 2 pi.
  - The Cesaro time average of C^n |x><x| C^-n converges to the dephased state (x.v)^2 |v><v| + (||E'x||^2/2) E'.
  - Numerically, for x = a: the error is 4e-5 at h = 1/8 and 9e-5 at h = 1/16 (N = 1e5). The entropy of the time average is 0.9825 and 0.8182, matching the prediction to 4 digits.
  - The global state stays pure. The mixed state is the expectation functional of time-averaged observables.
  - This is a derived, non-stochastic origin of an effective mixed state for the selected dynamics. It is NOT relaxation: the instantaneous state never converges.
- **L3. Lean hygiene finding (useful repository-wide).**
  - Never use local notation that mentions a section variable inside `variable` binders.
  - The failure is silent at the variable line. The fail-closed audit still catches it downstream as sorryAx, so productive code cannot be affected unnoticed.

## HOST STATUS

| Set | Declarations | Status |
|---|---:|---|
| Phase3_0113 | 16 | productive integrated (DEFAULT) |
| Phase3_0114 | 20 | isolated kernel-checked after two host corrections |
| TOP_DOWN/ClassicDischarge | 6 | separate |

HOST_BASELINE_3.0114 = integrated baseline (2033 modules). Gate NOT_READY, blocker 7bd97eec81950511.

## OPEN ITEMS

1. Apply Phase3_0114_hostpatch.diff, then Phase3_0114_registry_subst.py. Integrate the three Phase3_0114 modules against HOST_BASELINE_3.0114 (20 profiles).
2. Formalise [P,Q] rank 2 for crossed pairs from r249_annihilating_polynomial plus r249C_path_rank_one (the carrier part of L1/(ii)). It is the kernel core of the regional type I statement.
3. Formalise E' invariance (C commutes with the projector onto the plane perpendicular to the axis) from p3dl_generated_axis_fixed plus isometry. Then autonomy of N'.
4. State selection: the invariant normal states of a selected dynamics are the states of its commutant. Uniqueness fails whenever that commutant is non-trivial. Investigate whether a canonical choice (e.g. the dephased time average, L2) is forced by anything intrinsic.
5. Keep distinct: type of this representation versus GNS representations of other states; free variational and metric statements; time averages versus relaxation.
