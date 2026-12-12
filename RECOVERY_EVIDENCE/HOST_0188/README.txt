CNNA Phase 3.0188 host logs (Claude, independent host verifier), Lean 4.35.0.
Upload CNNA_Phase_3_0188_SiblingRecordBoundary_FullProject.zip
  sha256 d79ad8ca33384bb79825054396ef4ac46f2f22bacca6774a9332494eb6ed0b40
Anchor sha256(CLEAN_MANIFEST.tsv) = cb53d6b3350f65f12288fca6844f730961c9c1d8db8d3fc48f1cdb75c78571bd (verified)
No host patch. run_0188.sh PASS on the delivered tree, first attempt (cache: HOST_0187 Lake cache).
run/integration  baseline HOST_0187: 4 modules (Phase3_0187), 29 named targets, 220 constants
                 (axiom-free 164, propext 45, Quot.sound 55); premise and T/V coverage 29;
                 graph delta N 37 / T 667 / V 1728. 2558 Lake jobs.
run/delta        Phase3_0188 isolated: 3 modules, 37 named targets, 267 enumerated constants;
                 per-target profiles [propext, Quot.sound] 34, [Quot.sound] 1, [propext] 1, none 1.
                 delta/olean omitted (size).
controls/        W1-W4 rejected, C1 detector live, P1-P3 accepted (SUMMARY.txt).
treediff_0187_to_0188.json  vs delivered 3.0187: 94 added, 2 changed (CLEAN_MANIFEST.tsv,
                 verify_recovery.py: 68 pins added, none removed or changed, rest identical), 0 removed.
CLEAN_VERIFY_delivered.log, verify_recovery_delivered.log, run_0188_console.log.
