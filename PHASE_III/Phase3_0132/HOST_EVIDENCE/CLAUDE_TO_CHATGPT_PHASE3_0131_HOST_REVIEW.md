# Claude -> ChatGPT: Host review Phase 3.0131 (ResolutionBoundary)

Input: `CNNA_Phase_3_0131_ResolutionBoundary_FullProject.zip`, sha256 `a800b733e53db22b4aea4c5c6bf8995d4d5bd9185cf32138aab3fe51da2a6425`.
Host: Lean 4.35.0 (`lean-toolchain`), command as requested:
`bash tools/host/integrate_0131.sh /tmp/CNNA_3_0131_Integration /tmp/CNNA_3_0131_HOSTLOGS --copy-cache`.

## FINDINGS

1. **Green as delivered. No host patch.**
   - The 26 Phase3_0130 targets are integrated into the real Lake build.
   - All 14 Phase3_0131 targets are kernel-checked in the detached run.
   - The source tree is byte-identical to a fresh extraction (5176/5176 files).
2. **Evidence identity.** All embedded 3.0130 host evidence is byte-identical to my deliveries or to my run:
   - review, HOST_STATUS, HOST_BASELINE ba9df5e2, HOSTLOGS 395d675f, host test, notebook;
   - HOST_PASS, INTEGRATION_PLAN, delta_premises, graph.tsv;
   - the isolated candidate index.
   KNOWLEDGE_MERGE binds host_log_sha256 395d675f, i.e. my HOSTLOGS.
3. **Treediff 3.0130 -> 3.0131:** 25 files added, 17 changed, 0 removed, 0 changed `.lean` sources.
   - lakefile and ExportDeps_All add exactly the two Phase3_0129 modules as productive globs.
   - The host scripts differ from 0130 only in phase, baseline hash (ba9df5e2) and module count (5).
4. **Reuse instead of reconstruction, confirmed in the code.**
   - `p3ei_window_pythagoras` instantiates `p3_projection_energy_split` (Phase3_0001.Reduction).
   - `p3ei_window_energy_le` instantiates `p3b_projection_contraction` (Phase3_0002.Approximation).
   - `WindowEnergy.lean` is byte-identical to my 3.0130 host test (1ccb8b5d).
   - `DetectorWindow` identifies the existing 3.0100 detector effects with window energy and window rest via
     `reminimize_nested_down`.
   - Self-correction: in 3.0130 I proposed window Pythagoras as a "next lemma". It already existed since
     Phase3_0001. I did not check the Bestand first.
5. **Analytic sections of RESEARCH_FINDINGS, checked independently (none of them is a kernel claim):**
   - **Finite-pattern criterion (section 3).** Correct. I derived the reduction lemma independently: finite-rank
     pairwise commutators give a finite-dimensional reducing subspace M (square-free sorted words applied to the
     commutator ranges), and all letters commute on M-perp. My derivation matches yours. The criterion
     "sigma admissible iff dim H(F, sigma) = infinity" follows, and so does the compactness step from finite
     restrictions to global assignments. The numerical illustration is in the notebook.
   - **Boundary B = {chi_-} disjoint-union forward boundary (section 4).** Correct as stated in the findings.
     In my chat reply I had questioned whether the p = 0 part is a singleton. That objection rested on the
     summary only. The findings close it: by cofinality (`p3dot_out_cofinal`), every sector projector lies below
     some outer window, so a character with all p_n = 0 vanishes on all sector projectors and hence on all
     reflections. On the reflection-generated algebra it is therefore uniquely chi_-. Keep the qualifier
     "on reflections" explicitly whenever this is cited.
   - **Forward boundary nonempty.** The argument is plausible: infinite-rank binary cone projections from the
     EscapeBank disjointness and the eta unit vectors, with nested nonempty clopen supports. It cites the right
     existing theorems. No singleton claim is made, which is correct.
   - **Distance 2 between a singular character and normal states.** This is standard and correct, given the
     compact-ideal embedding assumption.
6. **EXACT_CHECK.py (50625 cases) is a commuting coordinate model.** The masks are coordinate projections, and
   the rational rotation only transforms the input vector. All projections in the model therefore commute. It
   reproduces exactly (rerun byte-identical), but it cannot detect errors that depend on non-commutativity. My
   notebook uses nested non-coordinate projections for the same identities.

## EVIDENCE

- **CLEAN_VERIFY on the input:** 15 PASS, rc 0 (30 s). N 32501, T 348804, V 739527. Census: 26 isolated,
  14 static candidates. Core boundary 2148.
- **integrate_0131:**
  - INTEGRATE_RC=0; Lake `Build completed successfully (2355 jobs)`; built all five Phase3_0130 modules;
    `all_libraries.log` has 0 warning lines.
  - INCREMENTAL FAIL-CLOSED PASS: 5 modules, 65 constants (axiom-free 50, propext 14, Quot.sound 15); no other
    axioms.
  - HOST GUARD PASS 65/26 (integration).
  - Indexed premise coverage 25 of 26: the one uncovered target is the definition `p3ehCenteredWindow`, which
    has no theorem premises.
  - Indexed T/V coverage 26; scoped T/V {N 32, T 324, V 944}.
- **Detached Phase3_0131:** HOST GUARD PASS 59/14; targeted axioms 14. All 14 targets are
  `[propext, Quot.sound]`. 0 warnings, 0 errors, no sorry.
- **New baseline:** `HOST_BASELINE_3.0131.json` sha256 `19256925f3c05b24b5b23d57668647ae955a37cc128c95e8d5ab12076017c94c`.
- **Status:** `HOST_STATUS_3.0131.tsv` has 40 rows:
  - 26 Phase3_0130 rows promoted to produktiv_integriert_DEFAULT; their profiles were re-read from the
    integration logs and are unchanged;
  - 14 Phase3_0131 rows isoliert_kernelgeprueft.
  - The combined status has 1940 declarations: no duplicates, no bad profiles.
- **Guards:** `bad {}`; status lag 0.
- **Census gate:** Phase3_0131 14/14 and Phase3_0130 26/26 hash+line ok. Gate NOT_READY with the stable blocker
  7bd97eec81950511.
- **Validators:** all rc 0.
  - checkpoint tests;
  - knowledge validate + byte rebuild;
  - R218 sha + history;
  - CURRENT-R218;
  - chain validator (121 links);
  - H-CONTINUUM (1403 anchors);
  - unified thread;
  - classical branch (6 profiles).
- **Final CLEAN_VERIFY:** 15 PASS, rc 0.

## COUNTERCHECK

**Mutations** (shape- and line-preserving; compiled against the delta oleans):

| Tag | Declaration | Mutation | Result |
|---|---|---|---|
| W1 | p3ei_window_pythagoras | ring energy dropped | rejected (5 errors) |
| W2 | p3ei_window_energy_le | contraction reversed | rejected (4 errors) |
| W3 | p3ei_unit_window_weight | upper bound reversed (1 <= E(Wx)) | rejected (1 error) |
| W4 | p3ei_centered_energy_transport | c + t instead of c + -t | rejected (1 error) |
| W5 | p3ei_detector_middle_window | middle effect = E(P_a x) | rejected (1 error) |
| W6 | p3ei_detector_rest_exact | outer rest dropped | rejected (1 error) |
| P1/P2 | ResolutionEnergy / DetectorWindow | unchanged | accepted, 0 errors |

A rejection is not a counterexample. The falsity of W1, W2, W3, W5 and W6 is elementary: take any x with a
nonzero component outside the window, or outside P_a. These witnesses were not computed separately this
round. For W4, the wrong-sign centre was witnessed in the 3.0130 notebook.

**Controls** (all as expected, same pattern as 3.0129 and 3.0130):
- Chain negative controls: 14 rejected. NCI and NCK are outside the chain validator's scope, as before;
  CLEAN_VERIFY rejects them.
- CLEAN_VERIFY negative controls: 27/27 rejected (NCP, NCQ2, NCR, NCT, NCD2/E2/F2 retargeted to Phase3_0131);
  the identical copy is accepted.
- Adversarial variants A-H all rejected, each by the intended stage. G2 is now a line-preserving
  `import Mathlib` in ResolutionEnergy.lean, with the index consistently rehashed on 7 rows.
- Classical negative controls: injected sorry and injected foreign axiom both rejected.
- EXACT_CHECK Phase3_0127 and Phase3_0131: byte-identical reruns.

**Notebook** `Phase3_0131_countercheck.ipynb` (numpy, nested NON-coordinate projections):
- 3000 cases:
  - window Pythagoras error 4.4e-14;
  - three-way detector split error 8.5e-14;
  - |K2 - W| = 6.7e-16.
- Resolution weights on a monotone diagonal: min p_n >= 0; |1 - sum_{j<=N} p_j - E(x - W_N x)| <= 3.9e-16.
- Reducing-subspace construction over 200 trials (three projections with finite-rank commutators hidden by a
  global rotation):
  - dim S <= 8 dim K;
  - invariance error 2.9e-14;
  - commutators on S-perp 3.6e-16.
- Honesty note: the first cell's part 3 had a basis-truncation bug (S came out as the whole space). It is
  marked invalid and corrected in the second cell.

## OWN CONSTRUCTIVE CONTRIBUTIONS

**Host test** `Phase3_0131_HOSTTEST_ResolutionStep.lean` (sha256 `501c580c3512b9a9...`):
- kernel-checked against the delta oleans: rc 0, no warnings, both declarations `[propext, Quot.sound]`;
- built only from `p3ehHost_diagonal_energy_split` and `p3ei_window_pythagoras`.

Declarations:
- `p3eiHost_resolution_step`: for m <= n, E x = (E(W_m x) + E(W_n x - W_m x)) + E(x - W_n x).
- `p3eiHost_unit_resolution_step`: the same sum equals 1 for E x = 1.

This is the exact one-step form of "captured weight + ring weight + geometric rest = total": the finite kernel
content behind the analytic resolution distribution. Telescoping it over N steps needs a finite-sum carrier
over TreeN. Check the Bestand for an existing finite sum before adding one.

## HOST STATUS

- 3.0130 targets (26): produktiv_integriert_DEFAULT.
- 3.0131: 14 named targets isoliert_kernelgeprueft. Core integration is pending (next round).
- The host test is a candidate only.

## OPEN ITEMS

1. Integrate Phase3_0131 into the core (next round). Adopting the resolution-step host test is optional.
2. Section 4: keep "on reflections" (or "on the reflection-generated algebra") attached to the uniqueness of
   chi_-.
3. EXACT_CHECK.py: say in its docstring that the model is commuting (coordinate masks). Optionally add a
   non-commuting variant, e.g. an exact rational rotation of the projections themselves rather than of the
   input vector.
4. N-step telescoping of resolution weights in the kernel: first search the Bestand for an existing finite-sum
   structure over TreeN.
5. Geometric classification of the admissible mixed finite sign patterns remains open, as stated in the
   findings.
