CNNA Phase 3.0193 host logs (Claude, independent host verifier), Lean 4.35.0.
Upload CNNA_Phase_3_0193_PulledFeedback_FullProject.zip
  sha256 c56de7e93290c48289d92843e611fcddf994ed057f64949ca54d1d8701f07345
Anchor sha256(CLEAN_MANIFEST.tsv) = 78ae65316c24dc26c448189af45393a7859c2bab405260eb76cff9db790ba194 (verified)
No host patch. run_0193.sh PASS on the delivered tree, first attempt (cache: HOST_0192 Lake cache).
run/integration  baseline HOST_0192: 1 module (Phase3_0192), 9 named targets, 53 constants
                 (axiom-free 42, propext 11, Quot.sound 11); premise and T/V coverage 9;
                 graph delta N 10 / T 195 / V 378. 2575 Lake jobs.
run/delta        Phase3_0193 isolated: 2 modules, 20 named targets (13 Dot RecordPullback, byte-identical
                 with UPSTREAM, + 7 PulledFeedback), 117 enumerated constants; all 20 [propext, Quot.sound].
                 delta/olean omitted.
controls/        W1-W4 rejected, C1 detector live, P1-P3 accepted (SUMMARY.txt).
treediff_0192_to_0193.json  vs delivered 3.0192: 89 added, 5 changed (CLEAN_MANIFEST.tsv, contract,
                 HOST_CONFIRMED_0158.tsv (+1 row ff_bank_converter_coefficients, original preserved as
                 HOST_CONFIRMED_0158_ORIGINAL.tsv, byte-identical), REVIEWER_PINS.json (original preserved as
                 REVIEWER_PINS_PRE_0193.json, byte-identical), verify_recovery.py: one PINS.update line,
                 70 pins added, 1 changed (HOST_CONFIRMED_0158.tsv), none removed, no other code change), 0 removed.
CLEAN_VERIFY_delivered.log (13 PASS), verify_recovery_delivered.log, run_0193_console.log.
