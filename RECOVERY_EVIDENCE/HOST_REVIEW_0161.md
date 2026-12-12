# Claude host review - CNNA Phase 3.0161 StoredPhase

Reviewer: Claude (independent host verifier). Toolchain: Lean 4.35.0.
Input: CNNA_Phase_3_0161_StoredPhase_FullProject.zip,
sha256 d60de43471f4f569cabbc4edfa7807215c9a744c7575e180bd3a96fa95d43e6e (matches report).
External manifest anchor: 4694b30f31753926574c1eea4fd14174f5da7e3d37cc48b33e4e5cd852e2186d (matches CLEAN_MANIFEST.tsv).

Verdict: the delivered tree is RED in the isolated delta. The integration and the bank
amendment pass, but GenesisRightPrecursorSector.lean:47 hits the maximum recursion depth.

With my one-line hostpatch the run is GREEN:
- integration of 5 Phase3_0160 modules: 216 constants;
- bank amendment re-export: 13 affected modules, 786 constants;
- delta of 4 new modules: HOST GUARD PASS (254 constants, 13 named targets), axioms
  coverage 13.

Only propext and Quot.sound appear, with 0 warnings. CLEAN_VERIFY gives 13 PASS, exit 0, on
the delivered and on the patched tree.

## FINDINGS

F1. Integrity and evidence. Treediff against 3.0160: 30 files added, 16 changed, 0 removed.
The following are byte-identical to my 3.0160 deliveries:
- RECOVERY_EVIDENCE/HOST_0160, all 20 files including my blind-window analysis;
- HOST_REVIEW_0160.md and HOST_COUNTERCHECK_0160.ipynb;
- CURRENT_KERNEL_OVERLAY/0159.

lakefile.toml, ExportDeps_All.lean and PROJECT_MODULES.tsv are byte-identical to the worktree
I regenerated with prepare_0160.py. The merged graph recounts to unique N 34937, T 379412,
V 808741, and productive_public_declarations = 5303 + 40 = 5343; both are exact.

F2. Bank amendment. tools/host/amend_0161_bank.py (read before running) appends one theorem,
ff_bank_converter_coefficients, to the productive module Phase3_0158.SharedRecordBankShadow.
- The theorem only packages the existing private lemmas alpha, beta and gamma. No existing
  statement changes.
- The script is pinned to the before and after hashes.
- The second host_incremental stage rebuilds and audits all 13 affected modules: 786
  constants, scoped T/V N 131, T 1470, V 3941.

Merge warning: these 13 modules are already in the registry from the 3.0158 integration.
The bank_export graph re-exports all their declarations. The next merge must replace
these modules' rows, not add them, and must update the source hash of SharedRecordBankShadow.
Also, the release tree still carries the old BankShadow; the amended source exists only in
the worktree and must be shipped in 3.0162.

F3. Delivered delta RED.
- Location: GenesisRightPrecursorSector.lean:47 (`(bullet) change ffBackRow (oZ z) true = G ... at h`).
- Cause: the `change` forces a definitional unfolding through ffSigned and the precursor
  definition, which exceeds maxRecDepth. Raising it to 1024 or 4096 does not help.
- Fix: `(bullet) simp only [ffSigned,ite_true] at h`. Since ffSigned p s x = if s then G p x else x,
  this is the structural unfolding. The fix is line-preserving, leaves statements
  unchanged and produces no warning. The deprecated alternatives if_pos and if_true were
  rejected because they warn.

F4. Patched run (fresh), anchor after patch
cced0b6fcb7157985ae7d3774a52a044ceaffedc277546cebe9a4beec3e8411e.
- 4/4 delta modules with 0 errors, 0 warnings and 0 sorry.
- The hash is propagated to Phase3_0161/CANDIDATE_INDEX.tsv (2 rows) and CLEAN_MANIFEST.
- SOURCE_DELTA_0161.tsv (delivery record) is intentionally unchanged.

F5. Lean versus report: ffStoredOwnReadScalar = -47/48 and ffStoredCrossReadScalar =
-3/128 are exactly the entries R_LL and R_LR of the reported deep compression R_tief.
ff_right_precursor_first_sector proves only the lateral-cone support of the first right
precursor, as the report says. The induction to all delays is still open.

## COUNTERCHECK (CNNA_3_0161_StoredPhase_countercheck.ipynb, exact rationals)

I derived the formula myself. For x+- = (m_L +- m_R)/sqrt2, the stored left weight after
a symmetric compression R is (R_LL +- R_LR)^2/2, so the contrast is Delta_L = 2 R_LL R_LR.
Results:
- Contrasts 7/18 (flat) and 47/1024 (deep) and leakages 271/576 and 5999/147456 are exact.
- The depth family P_k = s_k v v^T with v = (1,-9/8) and s_k = 1/(6*4^(k-1)) reproduces
  R_tief at k = 3.
- (9,8) is dark for every k, and P_k is a valid compression (eigenvalue 145 s_k/64).
- Consecutive contrasts have ratio -> 1/4.

Own contribution, an information-disturbance inequality. Rows and columns of a compression
of an orthogonal map have norm at most 1. Hence

    Delta_L^2 <= 4 R_LR^2 <= 4 min(1 - R_LL^2, 1 - R_RR^2).

Reading out the stored phase with contrast Delta therefore costs at least Delta^2/4 of each
stored mark weight, and exact preservation of both weights forces Delta = 0. This turns the
qualitative sentence in report section 2.2 into a theorem. It is a 2x2 algebra lemma and
easy to formalize natively.

## ATTACK

A1. Persistence is not decoherence. The point is correct, and it is the content of
quantum-eraser setups: orthogonal which-way records alone do not destroy the relative
phase.

The proposed next step, "regionally decreasing reconstructibility of coherence", needs one
definition first: the class of operations a region is allowed to apply. Without that
restriction, global reversibility always permits full recovery. Two consequences:
- The present 4^(-k) decay is a decay in cut depth, not in time. It shows that deep cuts read
  the phase weakly, while the flat cut 00010 still reads 7/18.
- A decoherence statement needs the accessible contrast to decay under the autonomous
  dynamics A^n, for a fixed, intrinsically defined regional operation class.

A2. The right-blind channel. The cone-transport mechanism, with the 180 sign flips
cancelling, is a plausible explanation and agrees with my footprint data (delays 2..8
exactly zero). The induction step must be closed natively before the prescribed-slot 1/2
bound becomes a theorem.

A3. Mutation note. W2, the claim that the left precursor lies in the right cone, was rejected
by a maxRecDepth error, not by a semantic failure. As always, a rejected mutation is not a
counterexample. Here it is not a semantic refutation either.

## HOST STATUS

| Item | Delivered | Patched |
|---|---|---|
| sha / anchor / pins / evidence / merge | PASS (all identical, recounted) | anchor cced0b6f... |
| integration of 5 modules | PASS (216) | PASS |
| bank amendment, 13 affected modules | PASS (786) | PASS |
| delta Phase3_0161 | RED at GenesisRightPrecursorSector:47 | 4/4 PASS, guard 254/13 |
| warnings | 0 | 0 |
| mutations | - | see A3 below this table |
| foundation scan | 0 hits | 0 hits |
| CLEAN_VERIFY | 13 PASS, exit 0 | 13 PASS, exit 0 |
| canonical release | NOT_READY | NOT_READY |

Mutation detail: W1 (sign of the cross-read scalar flipped) is rejected; W2 is rejected by
recursion depth only (A3); Classical.em is reported; the positive control is clean.

## OPEN ITEMS

1. Next merge: replace (do not add) the 13 bank_export modules. Update the BankShadow source
   hash, and ship the amended BankShadow source in the release.
2. Native induction: right precursors of delay >= 2 are cut-dark. Then the prescribed-slot
   1/2 bound follows.
3. Formalize the information-disturbance lemma (2x2 compression algebra).
4. Define the regional operation class, then study the accessible contrast under A^n (A1).
5. Native M (16 pairings) is still open.
