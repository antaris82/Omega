# Claude host review - Phase 3.0149 Word Adjoints and Structural Direction

Input: CNNA_Phase_3_0149_WordAdjoints_FullProject.zip, sha256 6a20039a08a96d7670a71cc61534a60adf8ab8c3b3c3b31c132b28faee91b01b.

## Input checks

- Treediff against the verified 3.0148 tree: 39 added, 28 changed, 0 removed.
- Source hygiene in 3.0148, verified line by line: in all 9 modules ONLY the `set_option maxRecDepth/maxHeartbeats` lines were blanked, plus `import Init.Omega` in IntrinsicLaneRead. Line counts are unchanged.
- The 0148 candidate index carries the new hashes. The old hashes remain in the isolated index and in SOURCE_HYGIENE_3.0148.json.
- The extended verify_current_snapshot.py reconstructs the old host hashes from the blanked lines, and admits only these two kinds of change.
- My core-sign host lemma is ported verbatim (CoreSign.lean) and extended to arbitrary words (p3sd_core_word_sign).
- My 3.0148 deliveries are byte-identical: review 9501a40d, notebook 14543a7b, HOSTLOGS 6555845c, host test.
- The promoted 3.0149/HOST_EVIDENCE files are byte-identical to my 3.0148 integration logs: graph e616dd18, baseline 4a676e25, premises 7764ae0d, HOST_PASS b5d09cde.
- The scripts contain phase shifts only.
- Input CLEAN_VERIFY: RC 0. It reports "9 modules require integration recheck".

## FINDINGS

1. **Host GREEN on the first run, no patch.** lake build: 2427 jobs, 0 warnings.
   - **3.0148 integrated from the HYGIENE-EDITED sources:** INCREMENTAL FAIL-CLOSED PASS (13 modules, 836 constants), HOST GUARD 176 named targets. The 137 recheck targets are thereby kernel-confirmed, and removing `Init.Omega` is confirmed harmless.
   - **3.0149 detached:** HOST GUARD PASS (684 constants, 152 named targets), axiom coverage 152. Profiles: 112 x [propext, Quot.sound], 26 x [propext], 1 x [Quot.sound], 13 axiom-free.
   - Foundation scan clean. No set_option in any new module.
2. **The hygiene mechanism withstands a deep consistent attack.**
   - Variant Q: blank a real proof line (CellCovariance line 12) and declare it in SOURCE_HYGIENE, rehashing the registry, projection and manifest. Rejected, but already by the main-thread source-anchor binding.
   - Variant Q2: the same blanking, with the source hash then propagated through ALL bindings to a fixed point exactly like a real host patch, and the hygiene record updated and propagated too. Rejected by exactly the intended clause in verify_current_snapshot.py (removed text must be a set_option line or the single Init.Omega import).
   - NCH2 (tampered hygiene record, no rehash): rejected.
3. **Kernel-backed now** (isolated):
   - [A, C] = P - Q = K on the longitudinal carrier, with A = C*, AC = P, CA = Q;
   - no injective S swaps C and A (p3sd_no_adjoint_swap);
   - the layer oscillation with J^2 = -(K0 + K1);
   - the reversal of J on the start layer by the cut reflection;
   - geometric step is not the cell step (p3sd_anchor_step_not_cell_step);
   - the word and list genesis lemmas;
   - fork and mixed-arity readouts.
4. **Two trivial statements.** p3sd_all_parents_removed and p3sd_all_children_removed only say that every node has a child and a parent. That is correct, but please do not register them as structural direction results.

## ATTACK

A1. **The scattering cell is exactly time-reversal symmetric; the arrow must come from the geometry.**
   - On the main bank, the involution Theta (i_k <-> r_k, h -> -h) is orthogonal and satisfies Theta L Theta = L^-1 (exact; notebook).
   - Hence <h, L^n h> = <h, L^-n h> = c^n, and no unitary invariant of L distinguishes L from L^-1.
   - p3sd_no_adjoint_swap is correct, but it concerns swapping C = UP and A = PU^-1. That is not time reversal: a Theta with Theta U Theta^-1 = U^-1 and Theta P Theta^-1 = P maps C to U^-1 P, not to A.
   - The asymmetry it proves is the strict nesting Q < P, i.e. the order, which you already state ("Richtung der Konstruktion").
   - The precise arrow obligation is now: show that NO response-geometric Theta (for example, one preserving the cut-projection lattice or the cone order) satisfies Theta L Theta^-1 = L^-1.
   - The explicit Theta above fails this only because it maps the unary ancestral inflow line onto the branching descendant emission cones. That is exactly the "one parent versus b children" asymmetry I proposed in 3.0148 A2. This is the right next kernel target.
A2. **R J R = -J is automatic.** J is off-diagonal (odd) for the Z2 grading K0 + K1, and R = -I on K0 and +I on K1 is that grading. Every odd operator anticommutes with the grading, so the reversal of the oscillation carries no information beyond J being odd. Your conclusion (no forced oscillation direction) stands, but the evidence is weaker than it looks.
A3. **Anchor family versus time family.** I did not claim U = L. My 3.0148 point was conditional ("if anchor shifts realise time shifts on the bank"), and Uh != Lh does not decide density, as you note.
   - A concrete reduction: the aperture at anchor j contains the corrected output O_j, which is the range of a deep cut projection. Along the spine these output ranges are nested upward.
   - If the closed union of the output ranges over upstream anchors is the whole carrier (equivalently, the intersection of the kernels is {0}), then the union of the geometric apertures is dense, independently of the cell part.
   - So the decisive lemma is the exhaustion or non-exhaustion of the spine cut ranges. It concerns the response geometry only.
A4. **Mutations:**
   - W1 (no_adjoint_swap without injectivity): rejected. The statement is false, since S = 0 satisfies both intertwinings.
   - W2 (anchor step = cell step): rejected. False by the original theorem.
   - W3 (reversal without the sign): rejected. False on any start vector with J x != 0.
   - Positive control P1 (C != A as a corollary with S = id) compiles.

## HOST STATUS

- CLEAN_VERIFY on input and at the end: RC 0.
- The final tree is identical to a fresh extraction: 0 changed files.
- Validators:
  - checkpoint 6;
  - knowledge PASS (NOT_READY);
  - R218 162 profiles;
  - CURRENT-R218 PASS;
  - chain 139 links, N 33179, T 357932, V 758879;
  - H-CONTINUUM 2235 anchors;
  - unified thread PASS;
  - classical 6 profiles.
- Census: 0149 152/152 and 0148 176/176 hash+line ok. Guards: 566 anchors, bad {}, lag 0. Gate NOT_READY, blocker 7bd97eec.
- Controls:
  - CLEAN_VERIFY negatives: 37/37 rejected, NC0 accepted.
  - Chain validator: 14 in-scope rejections.
  - adv A-H: rejected.
  - Repair attacks I, J, K, M, N, Q, Q2: rejected; positive control P passes.
  - Classical sorry/axiom: rejected.
  - EXACT reruns 0127, 0136, 0138-0146, 0148 and 0149: identical. 0147 has no script.

## OPEN ITEMS

1. Arrow (A1): prove that no response-geometric Theta reverses L; the ancestral-line versus branching-cone asymmetry is the candidate mechanism.
2. Density (A3): exhaustion or non-exhaustion of the upstream spine cut ranges.
3. Re-label p3sd_all_parents/children_removed as trivial lemmas.
4. Optional: add an EXACT_CHECK for 0147, or record explicitly that it has none.
