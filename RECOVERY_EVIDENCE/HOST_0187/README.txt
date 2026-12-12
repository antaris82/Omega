CNNA Phase 3.0187 host logs (Claude, independent host verifier), Lean 4.35.0.
Upload CNNA_Phase_3_0187_BeforeReadHostConsolidation_FullProject.zip
  sha256 3fdc1121f84794e327eaaf036df88d68e7629870d98823f6f4b9ae34208af200
Anchor sha256(CLEAN_MANIFEST.tsv) = 1ed5c89d501f3faa63dab8acba997323c9f2f5f735dc235b752d4c684b021f92 (verified)
No host patch. run_0187.sh PASS on the delivered tree, first attempt (cache: HOST_0186 Lake cache).
run/integration  baseline HOST_0186: 16 modules (Phase3_0186), 184 named targets, 1194 constants
                 (axiom-free 740, propext 323, Quot.sound 450); premise coverage 183, T/V coverage 184;
                 graph delta N 254 / T 4848 / V 10932. 2554 Lake jobs.
run/delta        Phase3_0187 isolated: 4 modules, 29 named targets, 218 enumerated constants;
                 per-target profiles [propext, Quot.sound] 24, [Quot.sound] 4, none 1.
                 delta/olean omitted (size).
controls/        W1-W4 rejected, C1 detector live, P1-P3 accepted (SUMMARY.txt).
treediff_0186patched_to_0187.json  vs Claude's patched 3.0186 tree: 146 added, 2 changed
                 (CLEAN_MANIFEST.tsv, verify_recovery.py pins only), 0 removed; all 15 host-patched
                 sources byte-identical.
CLEAN_VERIFY_delivered.log (full, 46 s), verify_recovery_delivered.log, run_0187_console.log.
