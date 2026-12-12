CNNA Phase 3.0190 host logs (Claude, independent host verifier), Lean 4.35.0.
Upload CNNA_Phase_3_0190_ResidualRace_FullProject.zip
  sha256 0853bff67e4fc8b98b51c527d8421877f2374beb41db3fb9af970af844bb392e
Anchor sha256(CLEAN_MANIFEST.tsv) = 01c0acac8cf611cacc8c3e65b44cd44b32d32ec3980ee9bce91f9785480d0885 (verified)
No host patch. run_0190.sh PASS on the delivered tree, first attempt (cache: HOST_0189 Lake cache).
run/integration  baseline HOST_0189: 5 modules (Phase3_0189), 34 named targets, 235 constants
                 (axiom-free 126, propext 48, Quot.sound 105); premise and T/V coverage 34;
                 graph delta N 50 / T 757 / V 1910. 2566 Lake jobs.
run/delta        Phase3_0190 isolated (now under the named guard): 4 modules, 35 named targets
                 (24 former annex targets of 0189a/0189b, byte-identical sources, + 11 ResidualRace),
                 110 enumerated constants; per-target profiles [propext, Quot.sound] 25, [Quot.sound] 1,
                 none 9. delta/olean omitted.
controls/        W1-W4 rejected, C1 detector live, P1-P3 accepted (SUMMARY.txt).
treediff_0189_to_0190.json  vs delivered 3.0189: 108 added, 4 changed (CLEAN_MANIFEST.tsv,
                 CONTINUUM_RESEARCH/README.md, GENESIS_GUIDE.md docs; verify_recovery.py: 75 pins
                 added, none removed or changed, rest identical), 0 removed.
CLEAN_VERIFY_delivered.log (13 PASS), verify_recovery_delivered.log, run_0190_console.log.
