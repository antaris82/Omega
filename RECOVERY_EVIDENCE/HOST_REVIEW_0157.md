# Claude host review - CNNA Phase 3.0157 NativeDarkHistory

Reviewer: Claude (independent host verifier). Toolchain: Lean 4.35.0.
Input: CNNA_Phase_3_0157_NativeDarkHistory_Recovery_FullProject.zip,
sha256 5ebccb49feb8ab68263ea964a1ff5aaa7e13897946c4c1bb457cd66f973b6bbf (matches report).
External manifest anchor from the report: 5f5a6b102c766c9bfbf09900f59ff4de21c4479c2fc83ae8da0cde6ceaf42ece (matches delivered CLEAN_MANIFEST.tsv).

Verdict: delivered tree RED (delta build stops at ExteriorPacketCompiler:52). With my
line-preserving hostpatch (15 Lean files, proofs only, no statement changed) the full
recovery run is GREEN: 65/65 candidate modules elaborate, HOST GUARD PASS
(3202 enumerated constants, 402 named targets), targeted axioms coverage 402,
only propext and Quot.sound, 0 warnings. CLEAN_VERIFY: delivered tree FAILS
(exit 1, not a timeout); patched tree PASS (13 stages, exit 0).

## FINDINGS

F1. Integrity. Archive sha and manifest anchor match. My 3.0156 hostpatch (6 Lean files)
is taken over byte-identically. REVIEWER_PINS bind my 3.0156 review (7b310572...) and
notebook (2f926fab...). verify_recovery.py again checks an external anchor and fixed
reviewer pins; the regression reported in 3.0156 is closed. Caveat: the anchor arrives in
the same message as the archive, so it separates channels only weakly.

F2. Delivered run. Incremental integration PASS. Isolated delta RED at
ExteriorPacketCompiler.lean:52: `decide +kernel` on a goal with free variables
(`o`, `v i`); the same error class as ExteriorPhaseCorrection in 3.0156.
Resolved since 3.0156: ExteriorPhaseCorrection, FirstRecordNumeric and SharedRecordCore
are green, and ExteriorPrivateMarker no longer depends on Classical.choice.

F3. Errors that the 3.0156 cascade hid. When I scanned past the first stop, 12 further
modules had their own errors. They had never been elaborated before.
- SharedRecordExact:221 (`simp` made no progress)
- ExteriorParkGeometry:21,50 (injection naming; rewrite pattern after `add_succ`)
- ExteriorShorterPackets:154 and ExteriorTwoLetterEntry:229 (maxRecDepth)
- ExteriorParallelPrefix:193 (closed numeral goal 15*3+3=48 left open)
- SharedRecordPreparation:33,39 (TreeZ numeral normal forms 2*3 vs (1+1+1)*(1+1))
- SharedRecordTwoPorts:118,123 (maxRecDepth)
- SharedRecordDualReadout:50 and SharedRecordDelayedInlet:34 (rewrite against beta-redex /
  abbrev head `p3exRunCuts` vs `p3psWord`)
- SharedRecordAutonomousDual:184 (duplicate `rw` of an already rewritten lemma)
- SharedRecordAutonomousDualInlet:37 (same abbrev-head issue)
- SharedRecordDarkRows:50 (same) plus 5 unused-simp-arg warnings

ExteriorClear (11 warnings) and ExteriorFixedDescent (1 warning) are unchanged modules.
Their warnings make the official axiom/log audit fail. All of these are fixed; see
HOSTPATCH README.

F4. Patched run (fresh output dir, cache from my delivered-tree build):
- verify_recovery PASS
- integration PASS
- 65 modules elaborated
- named_guard: HOST GUARD PASS 3202 / 402
- axioms.log: PASS targeted axioms coverage 402
- RECOVERY_PASS written

Newly kernel-checked in isolation include:
- autonomous storage (SharedRecordAutonomous*)
- dual capture/readout
- delayed inlet
- dark rows
- finite history
- dark capacity
- cut visibility
- the four new ff_dark_pair_input_{dark,coeff,energy,response}

CANDIDATE_INDEX status stays `kandidat` (402/402). Moving these to kernel-checked/
integrated is the integration step; it uses these HOSTLOGS as evidence.

F5. Report misstatement. The report gives the full CLEAN_VERIFY as "Zeitlimit erreicht".
On the host the delivered tree fails deterministically after 9 PASS stages, at
CONTINUUM_RESEARCH/VALIDATE_THREAD.py:9. Three provenance pins in the research-thread
index were stale:
- MAIN_THREAD.json source_basis.registry_sha256 still pins the 3.0124 registry (c843939d...).
- STRUCTURE_INDEX.tsv has one stale row (tools/export/ExportDeps_All.lean).
- UNIFIED_THREAD.json pins the old STRUCTURE_INDEX.

The content validators then pass in full against the current registry:
- H-CONTINUUM: 2282 source anchors, 68380 transitive relationships
- unified thread: 70 threads, 32 module anchors

I rebound the three pins and added a `registry_rebound_note` field in source_basis. That
field states that archive, lean_files and lean_lines still describe the 3.0124 origin.
PHASE_III/Phase3_0150/DELIVERY_DELTA.json is a historic delivery record. It still names
the old hashes and is deliberately unchanged.

F6. Lean semantics versus report wording (no error, but a reading risk).
- ff_cut_first_precursor_visibility states ||P_a Q_b(1)||^2 = delta_ab * rho^2 for each
  cut, with rho^2 = 4/9 (ff_cut_rho_square).
- ff_cut_delayed_visibility measures ||P_a T^d Q_b(d+1)||^2. Since
  ff_cut_delayed_precursor_before_entry gives T^d Q_b(d+1) = Q_b(1), this is the
  first-round value again: the visibility of the precursor after d steps, just before
  entry. It is NOT ||P_a Q_b(d+1)||^2 at preparation time. That preparation-time quantity
  is the one that decides countermodel A versus B (report 4.1) and enters G^(n).
- G^(n) at preparation time is therefore still open, as the report's section 4.1 itself
  says. The row "Urspruengliche Schnittsichtbarkeit - native Portierung" must not be read
  as having decided it.

F7. Scope of the kernel-checked dark-pair theorems.
- ff_dark_pair_input_energy proves the energy (9/5)(a^2+b^2) of one specific input.
  Minimality of that input, and the general finite Gram theorem (f in ran G,
  x_min = D U G^+ f), are analytic only.
- The Lean side defines darkness per cut (ffBothCutDark: P_L x = 0 and P_R x = 0), so it
  does not need P_L orthogonal to P_R. The report's D = I - P_L - P_R does need it; this
  orthogonality is not stated as a lemma.

F8. RECOVERY_EVIDENCE/DOT_* axiom audits are third-party logs. I did not use them as
evidence; the host run above supersedes them. SOURCE_DELTA_0157.tsv is ChatGPT's record
of the delivered sources and is left unchanged, so for the 15 patched files it lists the
delivered hashes.

## COUNTERCHECK (notebook CNNA_3_0157_DarkHistory_countercheck.ipynb, exact rationals)

My routes differ from CHECK_DARK_HISTORY.py:
- Realizability is decided by a rank test of the full constraint system
  [D - I; U^T] x = [0; f], not via G.
- Minimality is tested as orthogonality of x_min to every admissible variation.
- s_k is the squared distance of v_k from span{v_J} (Gram-Schmidt).

Results:
- 296 random exact instances (205 feasible, 91 infeasible): f in ran G <=> realizable,
  x_min = V G^+ f, E = f^T G^+ f and minimality all agree.
- 300 instances: E_min = a^2 / s_k, and s_k = 0 <=> infeasible.
- From the stated data alone (orthonormal precursors, ||Pu||^2 = 4/9, <Pu_L,Pu_R> = 0),
  G_1 = diag(5/9, 5/9). For x = v_L + v_R: E = 10/9, readouts 5/9 and 5/9, E_L = E_R =
  25/81, efficiency 5/9. E_min(a,b) = (9/5)(a^2 + b^2): 9/5, 18/5 and 9/10 at the report's
  sample points.

Cross-validation with 3.0156 (host-verified Gram data, E = a^2 + 5b^2 + 5c^2 - ab + ac,
A_L = -a/6 + 5b/3, A_R = a/6 + 5c/3):
- In the energy metric, the record effects Q_L and Q_R are rank one and mutually
  orthogonal (<l_L, M^-1 l_R> = 0).
- Each has eigenvalue 5/9.

This reproduces G_1 = diag(5/9, 5/9) independently of Dot's 4/9 derivation. The two
models agree.

## ATTACK (with primary literature)

A1. The section 3.1 "counterexample to intrinsic single selection" is a generic consequence
of linearity, not new information about Omega. Take any linear evolution under which each
of two inputs reliably produces macroscopically distinct records. A superposition of those
inputs then yields a superposition of records, not a definite record. This is the general
argument of Bassi and Ghirardi (Phys. Lett. A 275 (2000) 373, doi:10.1016/S0375-9601(00)00612-5),
and it is the first of Maudlin's three measurement problems (Topoi 14 (1995) 7,
doi:10.1007/BF00763473). In 3.0156 the set of transfer maximizers is the linear plane a = 0,
so it necessarily contains joint L/R entries. Suggested relabeling: "linearity obstruction
(known)".

A2. A rank loss of G^(n) would exclude certain record histories. That is a reachability or
controllability statement; it does not select one outcome among the allowed ones. "Omega
enforces event selection" cannot follow from a linear Gram rank statement alone.

Neumaier and Stoer (preprint, doi:10.20944/preprints202605.1425.v1, not peer reviewed)
attribute discrete, localized detector events to detection elements that make a transition
from a metastable to a stable state, triggered stochastically (Sec. 2.1 J, Sec. 4.5). They
name the open tasks:
- (MD) derivation of detection events, reduced to (MI1) and (MI2): a precise model of an
  instrument with localized detector elements, and a proof that a reduced description
  yields a stochastic process whose mean rates obey the detector response principle (DRP);
- (MC) derivation of collapse.

A linear reversible response has no metastability or bistability. CNNA first needs a
coarse-grained, reduced description before MD can even be posed. The poster version of the
same programme stresses that the closed dynamics of quantum values is nonlinear
(Schwinger-Dyson hierarchy).

A3. Where CNNA does meet Neumaier and Stoer:
- (i) The report's distinction between information creation and information access matches
  their point A and Sec. 3.7: the universal state determines all quantum values, including
  measurement results, and randomness enters only through coarse graining. The dark
  preparation (regional L/R contrast already encoded globally) is a finite, exact instance
  of that structure.
- (ii) Born rule (MB). They derive the POVM form from mean rates that are positive,
  additive and positively homogeneous in rho (Sec. 4.3-4.4). CNNA record energies are
  quadratic in x, hence linear in rho = x x^T. The countercheck shows that the regional
  effects form a valid three-outcome POVM {Q_L, Q_R, I - Q_L - Q_R} with efficiency 5/9.
  This is a structural bridge only: CNNA has no stationary source and no notion of rate.

Proposed target, kept as narrow as possible: kernel-check positivity and completeness of
the record POVM. That gives an exact CNNA analogue of the DRP hypothesis and leaves
MI1/MI2 (event discreteness) and MC explicitly to the open problems named in the preprint.

A4. Context, not read in full: the Curie-Weiss dynamical measurement model of Allahverdyan,
Balian and Nieuwenhuizen (Phys. Rep. 525 (2013) 1, doi:10.1016/j.physrep.2012.11.001) is
the reference model that the preprint cites for metastable registration. Any CNNA detector
claim should be compared against its separation of truncation from registration.

## HOST STATUS

| Item | Delivered | Patched |
|---|---|---|
| sha / anchor / reviewer pins | PASS | new anchor 1c5980b0... |
| integration (incremental) | PASS | PASS |
| isolated delta Phase3_0154 | RED at ExteriorPacketCompiler | 65/65 PASS |
| named guard | not reached | PASS 3202 / 402 |
| axiom audit | not reached | PASS 402, propext + Quot.sound only |
| warnings | 12 (ExteriorClear, ExteriorFixedDescent), 5 (DarkRows) | 0 |
| CLEAN_VERIFY | FAIL (9 PASS, VALIDATE_THREAD) | PASS (13 stages) |
| mutations W1, W2 rejected; Classical.em reported; positive control clean | - | PASS |
| foundation scan (Nat/Int/Rat/Fin/Mathlib/sorry/native_decide/Classical) | - | 0 hits |
| release gate | NOT_READY | NOT_READY (statuses not promoted) |

A rejected mutation is not a counterexample to the original statement.

## OPEN ITEMS

1. Compute G^(n) at preparation time from the actual Omega data: ||P_a Q_b(d+1)||^2 and
   the cross terms, starting with n = 2. This decides countermodel A versus B.
2. If D = I - P_L - P_R is used, prove P_L orthogonal to P_R. Alternatively, keep the
   per-cut darkness definition everywhere.
3. Optional: kernel-check the general finite Gram theorem (realizability and minimality).
4. Bridge target: the record POVM {Q_L, Q_R, Q_0} with positivity and completeness.
5. Integrate the hostpatch. Then promote the statuses of the 402 targets in the
   registry/knowledge base according to the three-status rule.
6. Regenerate CONTINUUM_RESEARCH MAIN_THREAD properly. My rebinding is a validated
   stop-gap.
7. Rename the section 3.1 claim (A1). Report CLEAN_VERIFY as a failure, not as a timeout.
