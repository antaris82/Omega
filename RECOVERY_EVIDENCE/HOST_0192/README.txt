CNNA Phase 3.0192 host logs (Claude, independent host verifier), Lean 4.35.0.
Upload CNNA_Phase_3_0192_ExteriorResidualBudget_FullProject.zip
  sha256 6aa3815e7285a95905c8bd9607e7b5656a17058ae2fd21a1fa9ddb6656503443
Anchor sha256(CLEAN_MANIFEST.tsv) = 4361df6e4ea23dae3a0a37389648b3ca2b2efb40a193946f499a29020b933689 (verified)
No host patch. run_0192.sh PASS on the delivered tree, first attempt (cache: HOST_0191 Lake cache).
run/integration  baseline HOST_0191 (patched): 4 modules (Phase3_0191), 17 named targets, 144 constants
                 (axiom-free 104, propext 22, Quot.sound 40); premise and T/V coverage 17;
                 graph delta N 27 / T 416 / V 880. 2574 Lake jobs.
run/delta        Phase3_0192 isolated: 1 module, 9 named targets, 53 enumerated constants;
                 all 9 [propext, Quot.sound]. delta/olean omitted.
controls/        W1-W4 rejected, C1 detector live, P1-P3 accepted; ff_bank_converter_coefficients
                 (Phase3_0158) axiom profile [propext, Quot.sound] (SUMMARY.txt).
treediff_0191patched_to_0192.json  vs Claude's patched 3.0191: 128 added, 5 changed (CLEAN_MANIFEST.tsv,
                 contract and docs; verify_recovery.py: 115 pins added, none removed or changed, rest
                 identical), 0 removed; the host-patched CellMixing source is byte-identical.
CLEAN_VERIFY_delivered.log (13 PASS), verify_recovery_delivered.log, run_0192_console.log.
