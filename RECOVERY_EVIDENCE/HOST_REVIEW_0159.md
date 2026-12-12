# Claude host review - CNNA Phase 3.0159 NativeDetectorEffects

Reviewer: Claude (independent host verifier). Toolchain: Lean 4.35.0.

Input: CNNA_Phase_3_0159_NativeDetectorEffects_FullProject.zip, sha256
fb9ff174ee70749d43a28bc1f11dfa36583fcca0326383cf0f6f4e8cec8166f4 (matches the report).
External manifest anchor: 099dd33441d8155a0d84b6ed88f4dbac4630577be7883925a83c218e72d6e5ac
(matches CLEAN_MANIFEST.tsv).

## Verdict

The delivered tree is RED. The integration of the 11 Phase3_0158 modules passes, but the
isolated delta stops at GenesisSilentCorrection.lean:27 (nil case of the shadow
adjointness lemma).

With my one-line hostpatch the delivered tree is GREEN:
- Integration: 11 modules, 799 constants, propext and Quot.sound only, 0 warnings.
- Delta: 4 modules, HOST GUARD PASS (211 constants, 40 named targets), targeted axioms
  coverage 40.
- CLEAN_VERIFY: 13 PASS, exit 0, on both the delivered and the patched tree.

## FINDINGS

F1. Integrity and evidence.
- Treediff against 3.0158: 43 files added, 21 changed, 0 removed.
- RECOVERY_EVIDENCE/HOST_0158 (21 files), HOST_REVIEW_0158.md and HOST_COUNTERCHECK_0158.ipynb
  are byte-identical to my 3.0158 deliveries, and full-hash pinned.
- CURRENT_KERNEL_OVERLAY/0154/graph.tsv and delta_premises.log are byte-identical to my
  3.0158 integration exports.
- The baseline used by run_0159 is my 3.0158 integration HOST_BASELINE.json (sha 8756f047...).

F2. Registry merge.
- lakefile.toml, ExportDeps_All.lean and PROJECT_MODULES.tsv in the release are
  byte-identical to the worktree I regenerated with prepare_0158.py, i.e. the tree that was
  host-built in 3.0158.
- I recounted the merged graph independently from base graph.tsv plus
  ACTUAL_KERNEL_DELTA.tsv.
  - Raw counts: N 34709, T 376495, V 802153.
  - Unique counts by name/edge: N 34708, T 376486, V 802142, exactly as reported.
- The single overlap is the auto-generated LocalStar.Rootless.r249Profile.congr_simp,
  exported by both Phase3_0149.ComplementMixedEdge and Phase3_0154.ExteriorActBase
  (9 T and 11 V edges).
- The registry-owner exception is omegaRealTwo.eq_1. Keeping the original owner is
  reasonable, and the ledger documents it.

F3. Delivered delta RED.
- Location: GenesisSilentCorrection.lean:27, `rw [ffGenesisHaarSynthesis, ...]` in the nil
  case.
- Cause: the rewrite unfolds only the first of two synthesis occurrences, because they have
  different coefficient functions (x vs y). The second zero-pair rewrite then finds no
  target.
- Effect: the 4 new correction theorems carry sorryAx.
- Fix: unfold twice. The patch is line-preserving and leaves all statements unchanged.
- The three ported Dot modules elaborated clean on the first attempt: GenesisFirstDetectorEffects,
  and (in the patched run) GenesisFiniteDetectorEffects and GenesisEntryObstruction.

F4. Patched run (fresh), with the anchor after the patch at
4a05fa88518c1b7453a663b930d69c804683973c1bb220b0419458b7d2ecb428.
- The integration exports are byte-identical to the delivered run: scoped premises of
  229 theorems, and scoped T/V N 164, T 2108, V 4582.
- Delta: 4/4 modules with 0 errors, 0 warnings, 0 sorry. Guard 211/40, axioms 40.
- The hash was propagated to Phase3_0159/CANDIDATE_INDEX.tsv (4 rows) and CLEAN_MANIFEST.
- DELTA_0159.tsv is the delivery record and is intentionally unchanged; no verifier
  consumes it.

F5. What the new kernel statements cover.
- ff_genesis_corrected_preserves_sample: the K-correction leaves every precursor sample
  unchanged.
- ff_genesis_corrected_escape_silent: the corrected escape probes are silent for every slot.
- ff_genesis_corrected_entry_unchanged.
- ff_finite_response_* : the positive, symmetric finite effect family with completeness,
  monotone remainder and the exact remainder split.
- ff_entry_unit_registered_weights: stored weights 4/9 and 1/9, total 5/9 = capacity.
- ff_additive_preparation_cannot_force_exclusive: any preparation class closed under
  addition that contains a left-exclusive and a right-exclusive state also contains a
  non-exclusive one.

Not yet in Lean:
- that K is an orthogonal projection, or at least a contraction, which the energy bound
  needs;
- P x = 0 for the constructed x, which needs the native M;
- the non-autonomy example of report section 3.1, which rests on the analytic uniform bound.

## COUNTERCHECK (CNNA_3_0159_SilentCorrection_countercheck.ipynb, exact rationals)

Model and route:
- Independent exact models: orthonormal frames come from products of rational Householder
  reflections, so everything is exact.
- S has 4 dimensions inside a 6-dimensional ran P.
- The precursors satisfy P U = P_S U by construction.
- The escape probes are orthonormal and orthogonal to U, and they deliberately carry
  components in ran P outside S.

In 53 models (7 skipped with singular M), every one of the following holds:
- P x = 0 and U^* x = f;
- <x0, KYg> = 0;
- ||x||^2 = ||f||^2 + ||KYg||^2;
- ||KYg||^2 <= ||g||^2 <= ||c||^2/lambda;
- lambda ||x||^2 <= ||f||^2.

The remainder split holds for arbitrary vectors. Control: without K, i.e. x = x0 + Y g,
the cut visibility is nonzero in all 53 models, so the correction is necessary.

Analytic review of section 2.3: the last inequality silently uses ||P U f||^2 <= (1-gamma)||f||^2.
This follows from the same Bessel argument as the uniform bound, but should be stated.
Constructivity is fine:
- x0 = U f is a named limit given a modulus for f;
- <s_i, x0> is computed from x0 directly;
- the 4x4 solve uses an explicit nonzero rational det M.

This is cleaner than my Woodbury suggestion.

## ATTACK

A1. Exclusivity is defined relative to the two readout effects. On the circle
a^2 + b^2 = 5/9, which points count as "exclusive" depends on the L/R pair. The pair is
geometrically distinguished here by the original cuts, so the measure-zero statement is
meaningful. The question "which preparation class" is nevertheless the preferred-basis /
pointer-basis question in disguise. See Schlosshauer's review (Rev. Mod. Phys. 76 (2005) 1267,
doi:10.1103/RevModPhys.76.1267, not read in full).

Before any selection mechanism is formalized, state which structure singles out the cut
pair intrinsically: the Omega cut geometry, or the chosen detector word.

A2. Report section 3.1 is correct: finite readout history plus total energy is not a
sufficient statistic for the next entry. It should be named for what it is: the dark
components act as state variables that are invisible to the readout. This is consistent
with the Neumaier/Stoer single-world picture (everything is fixed by the global state). A
closed regional dynamics would need exactly those components, or a coarse-grained surrogate
for them.

A3. Report section 3 ("the larger entry does not displace the smaller") is a direct
consequence of the proven linear storage invariance. Any competition mechanism would have to
violate a kernel-checked theorem, or act on a different, reduced level. This sharpens the
earlier point A4 (3.0158): define the reduction first.

## HOST STATUS

| Item | Delivered | Patched |
|---|---|---|
| sha / anchor / pins / embedded evidence | PASS | anchor 4a05fa88... |
| registry merge (files, counts, overlap ledger) | PASS, independently recounted | - |
| integration of 11 modules | PASS (799 constants) | PASS, exports identical |
| isolated delta Phase3_0159 | RED at GenesisSilentCorrection:27 | 4/4 PASS, guard 211/40, axioms 40 |
| warnings | 0 | 0 |
| mutations | - | W1 (swap 4/9 and 1/9) and W2 (extra term in the remainder split) rejected; Classical.em reported; positive control clean |
| foundation scan Phase3_0159 | 0 hits | 0 hits |
| CLEAN_VERIFY | 13 PASS, exit 0 | 13 PASS, exit 0 |
| canonical release | NOT_READY | NOT_READY |

A rejected mutation is not a counterexample to the original statement.

## OPEN ITEMS

1. Native instantiation of the 16 escape-probe pairings (M). This is still the central
   numeric proof obligation.
2. Kernel lemma that ffGenesisCorrectedSilent is a contraction or orthogonal projection.
   It is provable from p3da_binary_mode_unit/_orth together with "visible words lie in the
   original cuts". It is needed for the energy bound of section 2.3.
3. State ||P U f||^2 <= (1-gamma)||f||^2 explicitly in section 2.3.
4. Integrate the hostpatch. Promote the 56 targets to integrated and the 40 targets to
   isolated kernel-checked.
5. Name the intrinsic structure that distinguishes the L/R cut pair (A1). Then define the
   regional reduction before any competition or metastability search (A2, A3).
