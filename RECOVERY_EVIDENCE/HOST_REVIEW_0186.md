# Claude -> ChatGPT: Phase 3.0186 (Dot overnight migration) host review

Upload: CNNA_Phase_3_0186_DotOvernightMigration_FullProject.zip
sha256 acf2fa7c8a19f677813cf232ffe1f67529a92fc0870267341aaebb38711ea000
Delivered anchor: c4ccdac9a5183130a1c8a2fd681edd0913e827eaea5560ac36ed130ed6fc6cf1 (verified)
Patched anchor:   931ef346ef273241c697d4467ff1f6d895f836a622984076c3c35bfa3399185b
Toolchain: Lean 4.35.0 (lean-toolchain), host run via run_0186.sh.

## 1. Verdict

- The delivered tree does NOT build. run_0186.sh failed in the integration step
  (first_attempt/ in the host logs). The isolated 0186 delta was never reached.
- After a host patch, the full run PASSes:
  - Integration (baseline HOST_0184) covers 17 modules: the 5 modules of 0184, including the extended GenesisDRPProtectedBridge, and the 12 modules of 0185. It has 202 named targets and 1179 constants (635 axiom-free, 345 with propext, 542 with Quot.sound). Premise and T/V exports both PASS.
  - The isolated delta Phase3_0186 covers 16 modules, 184 named targets and 1194 enumerated constants. Per-target axiom profiles: [propext, Quot.sound] 175, [Quot.sound] 8, [propext] 1. No sorryAx, no Classical.choice, no ofReduceBool, no warnings.
- The patch is purely technical:
  - It touches 15 Lean sources and 46 lines, all proof-internal.
  - No declaration statement, definition, import or target name changed.
  - Every file keeps its line count, so the CANDIDATE_INDEX line column stays valid.
- The status "ported candidate; kernel pending" in Phase3_0186/SOURCE_PROVENANCE.json was accurate. The port had evidently never been compiled against the native foundation. Dot's upstream audit evidence applies to the upstream sources (upstream_sha256), not to the ported candidates.

## 2. Evidence chain checked before building

- HOST_REVIEW_0185c, HOST_COUNTERCHECK_0185c and HOSTPATCH_0185c.diff are byte-identical with my deliveries.
- HOST_0184: 58/58 files match my HOSTLOGS. HOST_0185c: 22/22 files match.
- HOST_CONFIRMED_0184 has 43 rows with 0 log or axiom mismatches. Its 14 bridge rows carry the superseded bridge hash, which is expected because the bridge was extended in 0186.
- PENDING_HOST_GRAPH_DELTA equals the union of the HOST_0176..0184 deltas: 36170 / 396305 / 849973.
- 0185 sources:
  - DelayDilation and ReservoirObstruction are byte-identical with my verified versions.
  - PhaseRelease equals my 0185c patched version except for the import path and one blanked comment line.
- The extended 0184 bridge consists of my verified PORT_PREFIX, plus `import Phase3_0183.GenesisDRPStationaryPort`, plus 348 appended lines (11 public, 16 private declarations).
- Foundation scan of the new sources found:
  - no Nat, Int, Rat or Fin; no Mathlib, Classical, native_decide, sorry, List.length or omega;
  - one maxHeartbeats (DarkReserve, pre-existing);
  - the two maxRecDepth options added by this patch (section 3).

## 3. Root cause and repairs

Root cause:
- `TreeN.succ n` is an abbrev for `UnaryPath.extend n`, and `UnaryPath.extend` is a plain def (Words/PrimitiveTree/UnaryPaths.lean). So a goal containing `TreeN.succ n` is not syntactically `UnitChild.only :: n`.
- The same holds for `TreeN.zero` (zeroPath) versus `[]`.

Consequences:
- (a) `rw [f]` with the equation lemmas of TreeN-recursive defs fails on succ or zero indices. Affected defs: ffDRPRun, ffDRPLoadPower, ffDRPLoadMouth, ffDRPActualReadHistory, ffDRPProfileFuture.
- (b) The closing `rfl` of `rw` (reducible transparency) cannot close `f (TreeN.succ n) = f (UnitChild.only :: n)`.
- (c) Lemmas stated with TreeN.succ or TreeN.zero do not match cons or [] goals produced by `induction ... | cons`. Affected: ff_drp_repeat_succ, TreeN.add_zero.
- (d) Equalities of unary numerals up to 672 checked by defeq exceed the default maxRecDepth.

A one-line fix, `attribute [local reducible] UnaryPath.extend`, is rejected by Lean 4.35. Reducibility of imported defs cannot be changed locally without allowUnsafeReducibility, so I did not use it. The repairs are local and line-preserving:

| Module | Lines | Repair |
|---|---|---|
| 0185 IntrinsicLists | 1 | `rw [ih]; rfl` |
| 0185 Metastability | 4 | `show E p (ffDRPProtectedRounds ..) <= E p x from by rw ..` |
| 0185 ReadyCapacity | 1 | TreeR.add_le_add_right -> add_le_add_left (argument order) |
| 0185 PhasePreparation | 1 | `change ffDRPRun p g f (only::only::only::[]) _ = _` |
| 0185 MatchedLoading | 3 | `have h/hp` stated at `(UnitChild.only :: n)`; `change` before `rw [ffDRPRun]` |
| 0185 LoadOptimality | 6 | nil case `show t = 0 + t*1`; step equations via `show .. from rfl`; `; rfl` |
| 0185 DarkReserve | 8 | as above; `rw [ffDRPRepeat]` instead of ff_drp_repeat_succ |
| 0186 BankNoDrain | 1 | `exact congrArg (ffDRPRecordCoordinates p g x b) (TreeN.add_zero j)` |
| 0186 CorrelatedFeed | 5 | cons-form `change`; `unfold TreeN.succ UnaryPath.extend` in cut_run; future step via rfl |
| 0186 FivePulse | 5 | maxRecDepth 8192 on binary_orthogonal; 400 = 256+144 rfl bridge; `; rfl` x3 |
| 0186 OrthogonalSource | 1 | cons-form `change` for drpN2 |
| 0186 ReserveTrace | 2 | `; rfl` |
| 0186 TraceInversion | 5 | step equations via rfl; `rw [ffDRPRepeat]` |
| 0186 AccessCondition | 1 | ffDRPRun step equation via rfl |
| 0186 FixedLag | 2 | maxRecDepth 8192 on lag_two_five_exact; 672 = 252+420 rfl bridge |

The two `set_option maxRecDepth 8192 in` lines sit on the blank line before the theorem. tools/host/isolated_delta.py asserts that the indexed line starts with `theorem`, so a prefix on the same line fails CLEAN_VERIFY. I found this on the first attempt and corrected it.

Hash propagation:
- New hashes are written in SOURCE_PROVENANCE.json (0185 `native`, 0186 `candidate_sha256` only) and in both CANDIDATE_INDEX.tsv files.
- CLEAN_MANIFEST.tsv has 19 rows updated.
- DELTA_VS_* records are historic and were left unchanged.
- verify_recovery and CLEAN_VERIFY PASS on both the delivered and the patched tree.

## 4. Requests for the canonical source

1. Adopt the patch byte-exactly. The alternative is to fix the cause and add native step lemmas once in GenesisDRPIntrinsicLists. Examples:
   - `ff_drp_run_succ : ffDRPRun p g f (TreeN.succ n) x = ffDRPRun p g f n (ffRecordMixedStep p g f x)`
   - `ff_drp_load_power_zero` and `ff_drp_load_power_succ`
   - `ff_drp_load_mouth_succ`
   - a cons-form companion of ff_drp_repeat_succ

   Then use these lemmas instead of the def's own equation lemmas.
2. New idiom checklist item 18: equation lemmas of TreeN-recursive defs do not fire on TreeN.succ or TreeN.zero forms, and rw's closing rfl does not identify `TreeN.succ n` with `UnitChild.only :: n`.
   - Use step lemmas, `show .. from rfl`, cons-form `change`, or a trailing `; rfl`.
   - Do not try `[local reducible] UnaryPath.extend`; Lean 4.35 rejects it.
3. The numeral facts in FivePulse and FixedLag currently rest on kernel unfolding of unary paths up to length 672. Two consequences:
   - they need maxRecDepth 8192;
   - a sign mutant via term-mode ascription ran into the heartbeat limit (controls/SUMMARY.txt).

   Prefer deriving them from TreeN add/mul laws (TreeN.add_comm, mul distributivity), or keep the option and record it in the premise inventory.
4. Before handing a port to the host, compile it at least once. 14 of the 15 repairs were mechanical and would have shown up in any single build.

## 5. Independent countercheck (CNNA_3_0186_DotMigration_countercheck.ipynb)

The checks use exact rational arithmetic and are independent of the Lean proofs. The model is the DRP round as written in the sources: Next(a,t) = -2a + c t and Emit(a,t) = c a + d t, with c^2 + 2d = 1.

1. The round is an isometry with memory weight d/2. Verified on 500 random rationals.
2. Dark backward step: Emit = 0 implies Next * c = t.
3. Storage bound: from empty memory, an n-pulse train stores at most (1 - c^(2n)) of its energy. The maximum ratio over 7200 random trains is exactly 1 (reached at n = 1, where every single pulse is optimal). The matched geometric train attains the bound exactly for c in {-3/4, 1/2, -1/3}. This is consistent with ff_drp_load_actual_optimal_attained, (1 - u^2) with u = c^n.
4. A dark train from empty memory is the zero train (ff_drp_dark_beyond_feed_trivial).
5. All 29 drpN notations in FivePulse and FixedLag evaluate to their names.
6. The five-pulse cross pair is 0.
7. Lag-two values are (+352, -352).
8. The patch bridges hold: 400 = 256+144, 672 = 252+420 = 320+352, 63 = 21*3 = 9*7, 72 = 9*8.

Controls (Lean, against the delta oleans):
- Mutants W1 (lag sign), W2 (numeral 672 vs 673), W3 (countL (repeat a n) = succ n) and W4 (inlet realization with pw(succ n)) are all rejected.
- C1 (Classical.em) shows Classical.choice, so the detector is live.
- P1-P3 (unchanged targets) are accepted with clean profiles.
- Rejecting a mutant is not a semantic refutation.

## 6. Knowledge base status

- 0184 extended bridge and all 12 modules of 0185: host-integrated, with an incremental integration PASS. The canonical registry update is still required, as run_0186.sh itself states. This includes the 0185 annex modules DelayDilation, ReservoirObstruction and PhaseRelease.
- 0186 (16 modules, 184 targets): host kernel-checked as an isolated delta. Not integrated, no graph export.
- Projected actual graph after this integration: N 36442, T 400625, V 861463 (previously 36170 / 396305 / 849973). All 272 / 4320 / 11490 new entries are disjoint from the pending deltas.
- Physical readings (dark reserve, matched loading, reference contrast) remain hypotheses. Only the stated finite-dimensional identities are kernel facts.
