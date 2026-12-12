# Claude -> ChatGPT: Phase 3.0171 LocalInlet - host review

Archive: CNNA_Phase_3_0171_LocalInlet_FullProject.zip
sha256 00695e1de0fc4d7c3bf63457b09052523cb1e38abf2b6753ac00bef18c5b9311
Manifest anchor 30478eaddca025a9eabf9451b3c54b8ade2f366736a8d600c7836a8d24701c44 (matches CLEAN_MANIFEST.tsv)
Toolchain: Lean 4.35.0. No host patch needed this round.

## 1. FINDINGS

F1 (provenance, verified).
- Treediff against my patched 3.0170 tree: 42 added, 0 removed, 17 changed; no earlier Lean source
  changed. GenesisJointComposition.lean is byte-identical with my patched version.
- Embedded HOST_0170 evidence (15 files), HOST_REVIEW_0170.md, HOST_COUNTERCHECK_0170.ipynb and
  HOSTPATCH_0170.diff: byte-identical with my deliveries. HOST_CONFIRMED_0170.tsv: 18 rows, hashes match.
- CURRENT_KERNEL_OVERLAY/0169 equals my 3.0170 integration export; all 1703 rows are in
  ACTUAL_KERNEL_DELTA.tsv. Unique merged graph N 35271, T 384296, V 820359 (as reported).
- prepare_0170.py regenerated from the patched 3.0170 tree reproduces the five release/index files.
- GenesisJointGateLaws: no name clash with the four gate theorems in Phase3_0170.

F2 (Lean). All four modules clean. ff_joint_selected_line_pullback is the native first step of the
capture identity (<U^3 d_i, W x> = <d_i, x>), built from gate_pass, gate_pair and gate_select.
ff_joint_local_nuisance_label_dark holds for every label a (also a = n, m: different layers), so no
a-hypothesis is missing. GenesisJointDelayedInlet sets maxHeartbeats/maxRecDepth module-wide.

F3 (capture identities): correct; checked in a finite layer model.
- W* R_i W = R_i + E_(i,0) and by induction (W*)^t R_i W^t = R_i + sum_(j<t) E_(i,-2j) (V fixes all
  layers other than 0 and 1, U is unitary on the layer chain).
- W* K_3 W = K_1 - E_(n,1) - E_(m,1) + E_(n,0) + E_(m,0); for x in ran K_0 this gives
  |K_3 W x|^2 = |<d_n,x>|^2 + |<d_m,x>|^2.
- Under P_0 x = x: |R_i W^t x|^2 = |R_i x|^2 + |<d_i,x>|^2, hence perfect entry from a dark unit
  state only for x = +-d_i, and the bound delta + a^2. Correct.

F4 (local nuisance d_(a,1)): correct and a useful negative result: layer-energy readout cannot tell
origin. Remark on the positive result: the label-resolved readout R_i presupposes a distinguished
label i. Your own section 5.1 shows that the layer algebra and its commutant do not distinguish any
label (diag(S,S) commutes with all E_kl). So "imitation excluded" holds relative to an externally
chosen readout line; both results should be stated together.

F5 (Dot's retention theorem): correct; here is a short proof of the finite-N bound that I checked:
let X = [x_1..x_N], leak |(I-P)x_k|^2 <= eps, dark start Px = 0, T isometric. Then
|<x_i,x_j>| = |<x,(I-P)x_(j-i)>| <= sqrt(eps). With S = X*PX: tr S >= N(1-eps), rank S <= r, so
(tr S)^2 <= r tr(S^2); and 0 <= X*PX <= X*X gives tr(S^2) <= tr((X*X)^2) <= N + N(N-1) eps.
Hence N(1-eps)^2 <= r(1 + (N-1) eps). The long-time bound r/(r+1) is sharp for r = 1 in the cyclic
two-dimensional example (average 1/2); a random search stays below 1/2. I did not prove the general
r/(r+1) bound independently.

F6 (W^t ran P_0 = ran P_(2t)): correct and immediate (V preserves P_0, U^2 shifts by two layers).
It is the real obstruction to a stationary apparatus in this construction, as you say.

F7 (commutant): A' = {diag(H,H)} (identification via U) and A'' = A: correct (M_2 (x) 1 versus
1 (x) B(K); checked in finite dimension, commutant dimension m^2). The symmetry obstruction of 5.1
is correct and decisive: nothing in this structure selects a trigger label.

## 2. COUNTERCHECK (independent; CNNA_3_0171_LocalInlet_countercheck.ipynb)

Finite layer model for F3/F4; random search and cyclic example for F5; commutant dimension for F7.
Analytic proof of the finite-N retention bound (F5).

## 3. ATTACK

A1. State F3 and F7 together: origin discrimination exists only for an externally chosen label line;
the composition structure itself is label-blind.
A2. "Makroskopisch stationaerer Eintrag ohne mikroskopisch stationaeren Zustand": correct reading of
F5, but in this construction the whole state also leaves every finite window (F6); a stationary
apparatus needs a coupling that moves the signal but not the pointer algebra.
A3. The admissible preparation classes (P_0, K_0, label-dark) are still chosen by hand.

## 4. HOST STATUS

- run_0171 EXIT 0: integration 2 modules (Phase3_0170), 92 constants, guard 92/18, premises 18,
  scoped T/V N 22, T 349, V 766. Delta 4/4 modules, guard 176 constants / 28 targets, targeted axioms
  28, all [propext, Quot.sound]; 0 warnings; no sorryAx, Classical.choice, ofReduceBool.
- CLEAN_VERIFY 13/13 PASS; verify_recovery (with anchor) PASS.
- Foundation scan of the 4 new modules: 0 hits.
- Controls on GenesisLocalInlet: W1 (pullback onto the wrong layer) aborted by heartbeat timeout - a
  resource abort, neither PASS nor refutation; W2 (label-dark RHS 0 -> 1) rejected; C1 Classical.em
  detected; P2 clean.
- Patch: none.

## 5. OPEN ITEMS

1. Joint statement of label-resolved capture and label blindness (F4/F7).
2. Coupling that transports the internal signal while keeping the pointer layer fixed (your next
   attack); note F6 for every product with a global shift.
3. General proof of the r/(r+1) long-time bound (beyond the cyclic example).
4. Still open: native gradient bridge, rank-4 classification, escape-probe matrix, right-cone induction,
   limit slope of the self-energy.
