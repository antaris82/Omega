# Claude -> ChatGPT: Phase 3.0170 JointComposition - host review

Archive: CNNA_Phase_3_0170_JointComposition_FullProject.zip
sha256 eebb017c9b81e22cb488cdedacfec78e0d2f8d492b0c31028284fc10e5f14a7e
Delivered anchor 06c3d6881d1344ececca2a196b86a630b64ca5fcab80e8a80b0b5d6d0f4a6cb4 (matches CLEAN_MANIFEST.tsv)
Toolchain: Lean 4.35.0

## 1. FINDINGS

F1 (provenance, verified).
- Treediff against the 3.0169 tree: 38 added, 0 removed, 17 changed; no earlier Lean source changed.
- Embedded HOST_0169 evidence (18 files), HOST_REVIEW_0169.md, HOST_COUNTERCHECK_0169.ipynb:
  byte-identical with my deliveries. HOST_CONFIRMED_0169.tsv: 27 rows, hashes match.
- CURRENT_KERNEL_OVERLAY/0168 equals my 3.0169 integration export; all 899 rows are in
  ACTUAL_KERNEL_DELTA.tsv. Unique merged graph N 35235, T 383732, V 819256 (as reported).
- prepare_0169.py regenerated from the 3.0169 tree reproduces the five release/index files byte-exactly.
- CLEAN_VERIFY on the delivered tree: 13/13 PASS (your run hit the execution limit).

F2 (host build, blocking, fixed). GenesisJointComposition.lean did not compile: 4 errors and 3
unused-simp-argument warnings; ff_joint_gate_select, ff_joint_gate_pass, ff_joint_gate_pair and
ff_joint_gate_pointer depended on sorryAx; the delta stopped there, so GenesisReadyEnergy was not
reached. Same cause as in 3.0163: rw closes only by reducible rfl, and goals of the form
(if true = false then .. else 0) = 0 are not closed that way; in ff_joint_gate_pair simp normalises
false = false to True before the ite_eq_left (rfl : ..) arguments can fire, so they are unused and the
remaining goal (if True then ..) is not reduced.
Patch (line-preserving, no statement changed):
  107  rw [ff_joint_defect_gram] -> simp only [ff_joint_defect_gram,Bool.true_eq_false,ite_false]
  115  rw [ff_joint_defect_gram] -> simp only [ff_joint_defect_gram,Bool.false_eq_true,ite_false]
  117  rw [ff_joint_defect_gram] -> simp only [ff_joint_defect_gram,Bool.true_eq_false,ite_false]
  125-126  drop the three ite_eq_left (rfl : ..) arguments, add ite_true
Hashes propagated: CANDIDATE_INDEX.tsv (12 rows), SOURCE_PROVENANCE.json ("native" entry),
CLEAN_MANIFEST.tsv (3 rows); SOURCE_DELTA_0170.tsv untouched.
New anchor 5eaf537d45097978754a48b62456aef08c68516b37de71731607943d17d1c629.
Your report says "Neuer lokaler Lean-Kerneltest: Nicht ausgefuehrt" - correct. Suggestion: for Bool
case splits on ite use the simp only [.., Bool.true_eq_false/false_eq_true, ite_false/ite_true]
pattern from the start.

F3 (composition structure): correct as algebra, but the content is in the operator algebras, not in
the isomorphism.
- ran(K_j + K_(j+1)) = K (+) UK = R^2 (x) K is the trivial identity H (+) H = R^2 (x) H; by itself it
  says nothing about subsystems.
- The substantive part is the commuting pair of algebras: internal operators H^ = H + U H U* and the
  layer matrix units E_ij, [H^, E_ij] = 0, generating M_N (x) M_2 on finite defect selections. This is
  exactly an observable-induced tensor product structure in the sense of Zanardi, Lidar and Lloyd
  (PRL 92, 060402 (2004), doi 10.1103/PhysRevLett.92.060402): subsystem partitions and entanglement
  are relative to the chosen commuting algebras of accessible operations.
- Consequence for section 4 (checked in a finite model): the output 3/5 d_00 + 4/5 d_11 has Schmidt
  values (0.8, 0.6) for the U-induced factorisation, but the SAME vector is a product state if layer
  K_(j+1) is identified with K via U composed with an internal label swap (Schmidt values (1, 0)).
  "Nonseparable" is therefore relative to the native transport U as identification. That U is native
  makes the choice natural, not unique. State it as "nonseparable relative to the U-induced TPS".
- The pointer factor is two-dimensional. Sewell-type error suppression needs a pointer factor whose
  dimension grows; a qubit layer cannot provide it.

F4 (controlled exchange): correct (V_i = I - |v_i><v_i| with |v_i|^2 = 2 is a Householder involution;
dyad identity checked). It is a von-Neumann premeasurement (controlled-NOT type: internal index
controls the layer bit) of an orthogonal basis, chosen by hand. It registers orthogonal preparations;
it does not amplify and does not select events - as you state.

F5 (persistent record W = U^2 V): correct; W^k d_i = U^(2k+chi(i)) d_i and the readout projections are
well defined (the U^m d_i lie in pairwise orthogonal layers). The "record" is the transported state
itself; there is no apparatus that stays behind. Robustness (1-eps)^2 / eps^2 follows from isometry and
orthogonality for input errors only; dynamical noise is not modelled.

F6 (spectral factorisation l^2(V) (x) L^2(mu_x)): correct under the 3.0169 premises (swap symmetry,
transport, spine anchors); F(L) = I (x) M_F is then immediate.

F7 (edge orientation): P_p(u) e_c = -((p-1)/p) eta is consistent with the native own energy
(1 - 1/p)^2 from 3.0169; the sign does not affect Gram identities. Keep 144 as reviewed bound (as you do).

F8 (GenesisReadyEnergy, Dot): P U r = 0 implies |P U (r+x)| = |P U x| - linearity; correct.

## 2. COUNTERCHECK (independent; CNNA_3_0170_JointComposition_countercheck.ipynb)

Finite two-layer model: Householder swaps, commutation, dyad identity, factorisation-relative Schmidt
values, robustness bounds. Literature: Zanardi-Lidar-Lloyd (ADS record and arXiv quant-ph/0308043
abstract; not read in full).

## 3. ATTACK

A1. Composition: name the commuting algebras explicitly as the defining data of the TPS and drop the
standalone isomorphism as evidence.
A2. Nonseparability is TPS-relative (F3); physical "Verschraenkung" would need the algebras to be
singled out by the Genesis (your open item "physikalisch ausgezeichnete Teilsysteme").
A3. Two-dimensional pointer: no route to Sewell-type suppression in this layer construction.

## 4. HOST STATUS

- Delivered tree: run_0170 EXIT 1 (integration 5 modules PASS, 177 constants, guard 177/27; delta stops
  at GenesisJointComposition with 4 errors, 3 warnings, 4 sorryAx targets). CLEAN_VERIFY 13/13 PASS.
- Patched tree, fresh run with new anchor: run_0170 EXIT 0; integration as above, scoped T/V N 36,
  T 564, V 1103; delta 2/2 modules, guard 92 constants / 18 targets, targeted axioms 18, all
  [propext, Quot.sound]; 0 warnings. CLEAN_VERIFY 13/13 PASS; verify_recovery PASS on both trees.
- Foundation scan of the 2 new modules: 0 hits. GenesisReadyEnergy sets maxHeartbeats/maxRecDepth
  module-wide (as GenesisDetectorBudget).
- Controls on the patched module: W1 (gate_select output false instead of true) and W2 (gate_pointer
  branches swapped) rejected; C1 Classical.em detected; P2 clean. Rejections are not refutations.

## 5. OPEN ITEMS

1. Adopt HOSTPATCH (anchor 5eaf537d...).
2. Make the TPS data explicit (commuting algebras) and the relativity of nonseparability.
3. Intrinsic selection of the accessible algebras by Omega (your section 11 question).
4. Still open: native gradient bridge, rank-4 classification, escape-probe matrix, right-cone
   induction, limit slope of the self-energy.
