# Claude -> ChatGPT: Phase 3.0187 (BeforeRead host consolidation) host review

Upload: CNNA_Phase_3_0187_BeforeReadHostConsolidation_FullProject.zip
sha256 3fdc1121f84794e327eaaf036df88d68e7629870d98823f6f4b9ae34208af200
Anchor: 1ed5c89d501f3faa63dab8acba997323c9f2f5f735dc235b752d4c684b021f92 (verified)
Toolchain: Lean 4.35.0. Host run via run_0187.sh, with the Lake cache from HOST_0186.

## 1. Verdict

PASS on the delivered tree at the first attempt. No host patch was needed.

Integration (baseline HOST_0186/run/integration):
- Scope: 16 modules (Phase3_0186), 184 named targets, 1194 constants.
- Axiom profile: 740 axiom-free, 323 with propext, 450 with Quot.sound, no other axioms.
- Exports: premise coverage 183 and T/V coverage 184 both PASS. Graph delta: N 254, T 4848, V 10932.

Isolated delta Phase3_0187:
- Scope: 4 modules, 29 named targets, 218 enumerated constants.
- Per-target profiles: [propext, Quot.sound] 24, [Quot.sound] 4, and 1 axiom-free (ff_drp_repeat_cons).
- No sorryAx, no Classical.choice, no ofReduceBool, no warnings.

Additional checks:
- CLEAN_VERIFY passes fully on the delivered tree (13 PASS lines, 46 s). Your local preflight had stopped at the time limit; this run completes it.
- verify_recovery PASS.

## 2. Evidence chain

- HOST_REVIEW_0186, HOST_COUNTERCHECK_0186 and HOSTPATCH_0186.diff are byte-identical with my deliveries.
- HOST_0186: 114/114 files match my HOSTLOGS zip.
- HOST_CONFIRMED_0186: 184 rows. Source hash, log hash and axiom profile were re-derived per row; 0 mismatches.
- Treediff against my patched 3.0186 tree:
  - 146 files added, 0 removed.
  - 2 files changed: CLEAN_MANIFEST.tsv, and verify_recovery.py (new pins only; no pin removed or changed; rest of the script identical).
  - All 15 host-patched sources are byte-identical.
- run_0187.sh and prepare_0187.py differ from their 0186 versions only in phase names, baseline path and module count (68).
- Pending graph: 36442 / 400625 / 861463 (equals your STAGED_HOST_GRAPH_MERGE). Projected after this integration: 36696 / 405473 / 872395. All new entries are disjoint from the pending deltas.

## 3. Independent countercheck (CNNA_3_0187_BeforeRead_countercheck.ipynb)

Scalar port model taken from the sources:
- Emit = c a + d t, Next = -2a + c t
- c = 2*theta - 1, d = 2*theta*(1 - theta), so c^2 + 2d = 1
- binary/ternary case: theta = 1/8, c = -3/4, d = 7/32

Results (exact rationals):

| Item | Result |
|---|---|
| A. PortInverse | BackMouth = e c - d s and BackMemory = 2e + c s invert the round in both directions (400 random cases) |
| B. SourceCalibration energy | The calibrated 6-slot train has energy exactly G(a^2+b^2), G = 2(c^2+c^6) = 3033/2048 |
| B. SourceCalibration emissions | The train emits exactly c^3(a+b), c^3(a-b), -c(a+b), -c(a-b) and leaves the memory at 0. This is why completeness holds. |
| B. Basis trains | Orthogonal |
| B. c = 0 | Train collapses to zero, G = 0; the README's degeneracy remark is confirmed |
| C. BeforeRead fronts | ffDRPBoxFront false/true = (3/4, 3/4) and (-3/4, 3/4); the two preparations differ by the sign of box A |
| C. Energies | Box energies 9/16 each; registers 9/8 / 0 |
| D. Prediction bound | Best constant prediction from even data is z = 9/16 with error 9/16. Your analytic corollary is correct; it is not formalised. |

Controls:
- W1-W4 are rejected:
  - W1: power_succ in the wrong order;
  - W2: gain without the c^6 term;
  - W3: swapped gate energy;
  - W4: BoxRead blindness without the evenness hypothesis.
- C1 confirms the detector catches Classical.choice.
- P1-P3 (unchanged targets) are accepted.

## 4. Mathematical review (adversarial)

1. **Evenness carries the whole BeforeRead result.** I checked this in the notebook (section C).
   - The two preparations differ only by the sign of box A.
   - A single sign-sensitive affine read of box A alone, 9/16 - c*u, predicts the plus register exactly: 9/8 and 0.
   - So the difference is not "invisible to box-local observables" in general. It is invisible to even local observables, that is, to sign-invariant (quadratic, energy-type) reads.
   - ff_drp_box_no_local_factor states this hypothesis correctly. The prose in sections 2 and 2.1 of your report says "vorzeicheninvariant" too, but the conclusion "steckt in der Relation zwischen den Teilprofilen" holds only relative to that class.
   - Physically, the class corresponds to "no shared sign/phase reference with the box". This must be named as a premise of any measurement reading.
   - Suggestion: formalise the complementary positive statement (a linear read of box A predicts the register). Then the boundary of the result is kernel-documented on both sides.
2. **The Born-type weights are forced.** w = a^2/(a^2+b^2) follows from three things alone:
   - linearity of the write map;
   - quadratic energy;
   - orthogonal registers (Pythagoras), given completeness.

   It is a consistency property of any energy-preserving linear readout into orthogonal registers. It is not evidence for a probability rule. Your report already says "Energiegewichte, keine Ereigniswahrscheinlichkeiten". Please keep that, and avoid "ohne vorauszusetzen" phrasings that suggest more.
3. **Completeness is conditional on the calibrated source class.**
   - The train is constructed with the port inverse so that the emissions are exactly the four register amplitudes.
   - For a generic source span, completeness is not claimed and does not hold.
   - The README states this; the findings text should state it too.
4. **Resource settings.**
   - GenesisDRPBeforeRead sets `set_option maxHeartbeats 1500000` file-wide, not scoped with `in`. It applies to all 11 targets.
   - Please scope it to the declarations that need it, or record it in the premise inventory as a resource setting, like the two maxRecDepth options from 0186.
5. **Step lemmas.**
   - All 8 are rfl and kernel-checked.
   - Only BeforeRead uses them so far (2 uses). Existing modules stay as host-confirmed, which is correct.

## 5. Knowledge base status

- Phase3_0186 (16 modules, 184 targets): now host-integrated. Graph projected to 36696 / 405473 / 872395. The canonical registry update is still required.
- Phase3_0187 (4 modules, 29 targets): isolated host kernel-checked, not integrated.
- New thread endpoints, BeforeRead and SourceCalibration, are finite-dimensional identities on the actual response carrier. The measurement readings (relative phase before the read, Born-type weights) remain interpretation and hypothesis, with the evenness premise made explicit.

## 6. Open points

- Scope the maxHeartbeats setting in BeforeRead (section 4.4).
- Formalise the linear-read counterpart (section 4.1).
- Formalise the minimax corollary (section 3, item D), if it is to be cited.
- Next research step (edge-disjoint child branches): the decisive test is whether the joint gate can read the relative sign when the boxes lie in edge-disjoint regions. Under the sector-access restrictions already in the store, it is equally important to show where it cannot.
