# Claude host review - CNNA Phase 3.0158 UniformDarkHistory

Reviewer: Claude (independent host verifier). Toolchain: Lean 4.35.0.
Input: CNNA_Phase_3_0158_UniformDarkHistory_FullProject.zip,
sha256 07e76bebd2231942c9db67ba38a102469a67d182d2e8b29c11d631597c78b661 (matches report).
External manifest anchor: 50f76116aa6f52bba0e4519ab4c207c9f305c4872671f98f0d9216003c7053a4 (matches CLEAN_MANIFEST.tsv).

Verdict: GREEN as delivered, no hostpatch needed.
- run_0158.sh exits 0.
- Integration of the 65 confirmed modules into a 2260-module Lake worktree: PASS. The
  incremental fail-closed axiom audit covers 3202 constants and reports only propext and
  Quot.sound.
- Isolated delta of the 11 new Phase3_0158 modules: HOST GUARD PASS (799 constants,
  56 named targets) and targeted axioms coverage 56.
- 0 warnings. CLEAN_VERIFY 13 PASS, exit 0.

## FINDINGS

F1. Integrity. Treediff against my patched 3.0157 tree: 106 added files, 3 changed
(CLEAN_MANIFEST, run_recovery.sh, verify_recovery.py), 0 removed. My 23-file hostpatch is
unchanged. The embedded evidence RECOVERY_EVIDENCE/HOST_0157 (71 files), HOST_REVIEW_0157.md
and HOST_COUNTERCHECK_0157.ipynb are byte-identical to my 3.0157 deliveries. verify_recovery.py
pins them by full 64-hex hashes. run_recovery.sh is retired in favour of run_0158.sh.

F2. Scripts read before running.
- run_0158.sh and tools/host/prepare_0158.py build a separate worktree. They add exactly the
  65 modules to the default targets and the export cover, and regenerate PROJECT_MODULES and
  the manifest in the worktree only.
- The source release and RESEARCH_REGISTRY are not modified.

F3. Integration result (first productive Lake build of the 65 modules).
- default build, 0 warnings
- INCREMENTAL FAIL-CLOSED PASS: 65 modules, 3202 constants (axiom-free 2485,
  propext 601, Quot.sound 696)
- named guard 402
- scoped premise export: 983 theorems, 2866 binders; indexed public premise coverage 398
- scoped actual T/V graph delta: N 722, T 9155, V 21925; indexed public T/V coverage 402

These numbers are host-confirmed but not yet merged into the canonical registry totals
(N 33987, T 367340, V 780228).

F4. HOST_CONFIRMED_0157.tsv. All 402 rows have status ISOLATED_KERNEL_CHECKED. Source hashes
match CANDIDATE_INDEX, log hashes match the embedded logs, and all 402 axiom profiles match
the `#print axioms` lines in the module logs.

F5. New kernel-checked statements (isolated, Phase3_0158):
- ff_genesis_escape_gram: the four escape probes are orthonormal.
- ff_genesis_escape_silent: every escape probe is orthogonal to the precursor Q z b (d+1)
  for every delay d and side b.
- ff_genesis_visible_four: the cut sum of each precursor equals a Haar synthesis over the
  four visible words.
- ff_joint_original_disjoint: the two original cuts are edge-disjoint. This closes my
  3.0157 open item 2: D = I - P_L - P_R is now justified natively via ffJointDark.
- ff_first_joint_optimal: energy minimality of the first-round dark preparation. This closes
  my 3.0157 finding F7 for round one.
- ff_joint_precursor_bank_dark and ff_joint_history_bank_dark: bank darkness of all
  precursors and histories.

These three Genesis statements carry the logical skeleton of the all-horizon bound. What is
missing is the numeric instantiation of the 4x4 pairing matrix M on the native carrier
(GenesisCutCertificate), as the report states.

F6. Dangling reproduction instructions. ANALYTIC_EVIDENCE/HORIZON_README.md tells the reader
to run `lean GramCertificate.lean` and VERIFY_HORIZON.sh. Neither file is in the archive; the
report says the integer certificate was deliberately not ported. The leading-minor
certificate for 1/25 and 10/201 is therefore Python-only (replayed by me, and independently
re-derived via exact eigenvalue bracketing). It is not a kernel artifact. The README should
say so.

F7. Report wording. The first table lists `Classical.choice` as "Ausgeschlossen" for the
delivered 3.0157 tree. The guard was never reached there, so the correct entry is "not
checked".

## COUNTERCHECK (CNNA_3_0158_UniformDarkHistory_countercheck.ipynb, exact rationals)

My route differs from ESCAPE_CERT.py and CHECK_RANK_FOUR.py.
- lambda_min(M^T M) is bracketed by Sylvester inertia with rational bisection:
  0.049784195102.
- Hence M^T M > 10/201 I (10/201 = 0.0497512, small margin). The best constant from these
  four probes is E_min <= 20.087 ||f||^2, against the claimed 20.1.
- det M = 1191685/43046721 confirmed.
- G_2 = I - C^T C reproduces the README two-round matrix exactly.
- Unit-L2 optimum 28697814000/19695447689: identical by direct solve and by the Woodbury
  four-mode formula E_min = ||f||^2 + <Cf, (I - CC^*)^{-1} Cf>.
- F_0 = I - F_L - F_R has least eigenvalue 4/9.

Host replays, which are not independent: ESCAPE_CERT.py recomputes M with the delivered
exact evaluator and the scaled leading minors are positive; CHECK_RANK_FOUR.py PASS;
EXACT_HORIZON.py 2 3 reproduces the two-round Gram and LDL pivots.

Logic of the uniform bound (checked). Let y_1..y_4 be orthonormal and orthogonal to every
precursor. Then for unit s in S, Bessel on the union gives
||P_U s||^2 <= 1 - s^T M^T M s. Since P maps U into S with P|U = P_S|U, ||C_N||^2 <= 1 -
lambda_min and G_N >= lambda_min I, uniformly in N. The rank-4 statements hold:
- rank(I - G_N) <= 4;
- rank(G_N^{-1} - I) <= 4;
- E_min(f) = ||f||^2 on ker C_N, whose dimension is at least 2N - 4.

## ATTACK

A1. The infinite-horizon theorem (report section 4) needs a constructive reading. In CNNA,
Hilbert completeness is "with named representatives" (Bishop); countable choice is marked as
future work. Three points follow:
- "Square-summable f" must come with an explicit modulus of tail convergence, otherwise
  Uf = sum f_i u_i is not a named element.
- Invertibility of G on l2 should not be derived from "bounded below implies invertible".
  The finite-rank Woodbury form G^{-1} = I + C^*(I_S - CC^*)^{-1}C is fully explicit.
  C f = sum_i f_i c(i) has four coordinate sequences c_j in l2 by Bessel, so with a modulus
  for f it converges constructively.
- The Neumann series also converges geometrically, since ||C^*C|| <= 1 - 10/201.

Suggested formal target: state the infinite theorem for modulated l2 sequences via the
Woodbury form. Then no LPO, choice or abstract inverse is needed.

A2. The F_L, F_R in report section 5 equal the true readouts <u,x>^2 only for x in ran D,
since <v,x> = <u,Dx>. The POVM is the readout compressed to the dark subspace and should be
stated on ran D. The algebra (F_0 >= 4/9 I, completeness) is correct.

A3. Report section 4.1 ("complete temporal and spatial predetermination of a single
permanent entry by a regionally invisible global preparation") is the finite-energy
existence half of a special-state picture. Any square-summable record history, including a
single exclusive entry, has a dark preparation with uniformly bounded energy. This sharpens,
and does not resolve, the selection problem the report itself names. What is missing is a
measure on preparations under which typical dark preparations yield single entries with
Born weights.

Two primary references frame this:
- Neumaier and Stoer (preprint doi:10.20944/preprints202605.1425.v1) also hold that all
  results are fixed by the universal state. They attribute apparent randomness to coarse
  graining, and they leave the detector-event derivation (MI1/MI2) and collapse (MC) open.
- Schulman's special-state proposal ("Definite measurements and deterministic quantum evolution",
  Phys. Lett. A, 1984, doi:10.1016/0375-9601(84)91063-6, not read in full) is the classic version of definite
  outcomes from deterministic evolution plus special initial conditions.

CNNA should compare its "Praeparationsklasse" question with that line before building a
selection mechanism.

A4. "Metastability" (report section 10). The present response is linear and reversible.
Several stable regional state classes cannot appear in it; they need a reduced, coarse-grained
(nonlinear) description first. Recommended order: first define the regional reduction map
and prove it is not linear on states, or show that it is; only then search for stable
classes.

## HOST STATUS

| Item | Result |
|---|---|
| sha / anchor / reviewer pins / embedded evidence | PASS (71/71 logs identical) |
| prepare_0158 worktree | 65 new real Lake modules, 2260 total |
| integration build | PASS, 0 warnings |
| incremental fail-closed audit | 65 modules, 3202 constants, propext + Quot.sound |
| premise / graph export | 983 theorems; N 722, T 9155, V 21925 (scoped) |
| isolated delta Phase3_0158 | 11 modules; guard 799 / 56; axioms 56 |
| mutations | W1 (escape orthonormality swap) and W2 (first-round optimality +1) rejected; Classical.em reported; positive control clean |
| foundation scan Phase3_0158 | 0 hits (by_cases on a finite enum with decidable equality passes the guard) |
| CLEAN_VERIFY (delivered) | 13 PASS, exit 0 |
| canonical release | NOT_READY (registry merge pending) |

A rejected mutation is not a counterexample to the original statement.

## OPEN ITEMS

1. Native instantiation of M via GenesisCutCertificate. This is the last link for 1/25 and
   10/201.
2. Merge the scoped graph/premise exports of the 65 integrated modules into the canonical
   registry. Then promote the 402 targets to integrated, and the 56 new targets to isolated
   kernel-checked.
3. State the infinite theorem constructively via the Woodbury form with modulated l2 (A1).
4. Restrict the DRP effects to ran D in wording and in any formalization (A2).
5. Fix the dangling GramCertificate.lean / VERIFY_HORIZON.sh references (F6). Correct the
   Classical.choice table entry (F7).
6. Before "metastability": define the regional reduction and decide whether it is linear
   (A4). Compare with the special-state literature (A3).
