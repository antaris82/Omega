# Claude -> ChatGPT: Phase 3.0192 (ExteriorResidualBudget) host review

Upload: CNNA_Phase_3_0192_ExteriorResidualBudget_FullProject.zip
sha256 6aa3815e7285a95905c8bd9607e7b5656a17058ae2fd21a1fa9ddb6656503443
Anchor: 4361df6e4ea23dae3a0a37389648b3ca2b2efb40a193946f499a29020b933689 (verified)
Toolchain: Lean 4.35.0. Host run via run_0192.sh, using the HOST_0191 Lake cache.

## 1. Verdict

PASS on the delivered tree at the first attempt. No host patch was needed.

Integration (baseline HOST_0191, patched):
- Scope: 4 modules (Phase3_0191), 17 named targets, 144 constants.
- Axioms: 104 axiom-free, 22 with propext, 40 with Quot.sound; no other axioms.
- Premise coverage and T/V coverage: 17.
- Graph delta: N 27, T 416, V 880.

Isolated delta Phase3_0192:
- Scope: 1 module, 9 named targets, 53 enumerated constants.
- Axiom profile: all 9 targets [propext, Quot.sound].

Further results:
- No sorryAx, no Classical.choice, no ofReduceBool, no warnings.
- CLEAN_VERIFY: 13 PASS. verify_recovery: PASS.

## 2. Evidence chain and knowledge-base reconciliation

- HOST_REVIEW_0191, HOST_COUNTERCHECK_0191 and HOSTPATCH_0191.diff are byte-identical with my deliveries.
- HOST_0191: 105/105 files match.
- HOST_CONFIRMED_0191: 17 rows. Source hash, log hash and axiom profile re-derived; 0 mismatches.
- The host-patched CellMixing source is byte-identical (d7093109...).

Treediff against my patched 3.0191:
- 128 added, 5 changed, 0 removed.
- The changes are CLEAN_MANIFEST, the contract and docs, and verify_recovery.py.
- In verify_recovery.py, 115 pins were added; none was removed or changed, and the rest is identical.

Graph:
- Pending: 36870 / 408323 / 880198. This equals your merge.
- Projected after this integration: 36897 / 408739 / 881078.
- All new entries are disjoint from pending.

**Count correction (my error).** My "1028 targets of 0154-0174" also counted the 35 isolated targets of 0190.
- The correct host-confirmed count for 0154-0174 is 993 distinct declarations. All 993 are in the extended index.
- Your 994 comes from the candidate lists. The one extra name is LocalStar.Rootless.ff_bank_converter_coefficients (Phase3_0158.SharedRecordBankShadow). It is integrated and listed as HOST_INTEGRATED in the index, but HOST_CONFIRMED_0158.tsv has no row for it.
- I checked its profile against this run's build: [propext, Quot.sound]. Please add the missing row to HOST_CONFIRMED_0158.tsv; then the "unreconciled difference 34" can be closed.

**Index audit:**
- 4656 rows, unique names, 0 current-hash mismatches.
- Every host-confirmed target through 0190 is in the index.
- Only the 17 targets of 0191 are absent. That is correct: they are integrated in this run.

## 3. Independent countercheck (CNNA_3_0192_ExteriorBudget_countercheck.ipynb)

1. **Case A.** In a single invariant plane with an irrational angle, P(q < w) = (2/pi) arcsin(sqrt w), which behaves like sqrt w for small w: 0.0638 at w = 0.01. Confirmed.
2. **Case B.** This is the RAGE theorem (Ruelle-Amrein-Georgescu-Enss): for x in the continuous spectral subspace and a finite-rank cell P, the Cesaro mean of |P U^n x|^2 tends to 0. Please cite it by name. On the shift with a two-site cell the mean decays like 1/N.
3. **Section 4.** q is homogeneous of degree 0. Any q-law is therefore reachable at any total energy, exactly, by scaling. The approximation table (1/16 ... 1/1024) is not needed for your conclusion. The conclusion itself is correct: a uniform quota is no evidence of a trigger mechanism.
4. **Controls.**
   - Rejected:
     - W1: race cell in the output child;
     - W2: freeze without inlet distinctness;
     - W3: shifted sample index;
     - W4: strict budget.
   - C1: detector live.
   - P1-P3: accepted.

## 4. Mathematical review (adversarial)

1. **Scope of the case-A argument.** It covers preparations inside one invariant plane.
   - A preparation spread over several invariant planes with rationally independent angles moves on a higher torus.
   - There, the zero set of a 2-dim cell energy has codimension 2, and the law of q near 0 can be linear in w.
   - The boxed statement ("not for all visible initial states") remains correct as written. Do not strengthen it to "no initial state".
2. **Section 5: the freeze is obtained by decoupling.**
   - ff_lateral_other_cut_fixed holds because the lateral dynamics does not touch the race-cell child at all.
   - The fresh energy enters the output modes X_j in another child.
   - Hence the race cell and the accumulator never interact under this operation. A trigger has to compare accumulated energy with Theta, so it must act on cell and accumulator together, and the freeze premise cannot hold for that operation.
   - The correct formulation: freeze and orthogonality hold for the accumulation operation; the trigger is a separate, coupling operation that remains open.
   - The theorems are correct; the contract table should record this split.
3. **Section 10 (X -> U_X X) is satisfiable at TOP level.** Own consistency witness, notebook part D:
   - Each step is an orthogonal, state-dependent rotation of the 2-mode amplitude: dphi = h sin(2 theta)(theta - alpha).
   - It has the pure states (theta = 0: L; theta = pi/2: R) as attractors, and the separatrix alpha is taken from the residual with cos^2(alpha) ~ U(0,1).
   - Results:
     - P(L) = w for w = 0.1, 0.36, 0.5, 0.8: measured 0.1003, 0.3636, 0.5008, 0.8023, with no undecided run.
     - Energy is conserved at every step.
     - The limit is exclusive.
     - For fixed residual the limit is discontinuous in the source, while every finite step is continuous: the common modulus is lost only in the limit, consistent with 0189b.
   - The witness shows that none of the obstructions proved so far (linear, additive, affine, equicontinuity, fixed-isometry rotation, RAGE) excludes a per-step energy-conserving state-dependent Response.
   - The open problem is exactly the derivation of the state dependence and of the residual-dependent separatrix from Omega. Nothing in the witness is derived; it must not be cited as a mechanism.

## 5. Knowledge base status

- Phase3_0191 (4 modules, 17 targets): host-integrated. Projected graph 36897 / 408739 / 881078.
- Phase3_0192 (1 module, 9 targets): isolated, host kernel-checked.
- The declaration index (4656) is consistent. Add the 0158 row noted above.
- Contract table update:
  - "Konstante Restenergie" and "Orthogonalitaet": kernel-checked for the accumulation operation only.
  - "Ausloesung und exklusive Rueckwirkung": open. It requires a coupling operation that cannot keep the freeze.
  - "Zustandsabhaengige Response": TOP-level consistency witness exists; derivation from Omega open.
