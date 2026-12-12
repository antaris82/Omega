CNNA Phase 3.0191 host logs (Claude, independent host verifier), Lean 4.35.0.
Upload CNNA_Phase_3_0191_ResidualCellMixing_FullProject.zip
  sha256 b93dd3e7985ff303b7527409793fb45233a9f8ced56620400eaa01e7147f97cd
Delivered anchor 0d9957982ab59a8cad4c543d7070c7b8c90adcc715e0e5659dcade4265d6c090 (verified)
Patched anchor   bb8b432b14cc279f739824af0687044dad92f02fbd92424ad071a1ad6a791664
first_attempt/   run_0191.sh on the delivered tree: integration PASS, isolated delta FAIL in
                 GenesisFoilCellMixing (line 64: `dsimp` made no progress -> sorryAx in
                 ff_foil_cell_reflect_cross); RaceBudget/RotationMoments not reached.
cm_test.log      standalone compile of the patched CellMixing: 5/5 clean.
run/             run_0191.sh on the patched tree: PASS.
                 integration (baseline HOST_0190): 4 modules (Phase3_0190), 35 named targets, 110 constants
                 (axiom-free 80, propext 28, Quot.sound 30); premise and T/V coverage 35;
                 graph delta N 38 / T 591 / V 1214. 2570 Lake jobs.
                 delta Phase3_0191 isolated: 4 modules, 17 named targets, 144 enumerated constants;
                 all 17 [propext, Quot.sound]. delta/olean omitted.
controls/        W1-W4 rejected, C1 detector live, P1-P3 accepted (SUMMARY.txt).
treediff_0190_to_0191.json  vs delivered 3.0190: 93 added, 5 changed (CLEAN_MANIFEST.tsv, decision contract,
                 CONTINUUM_RESEARCH/README.md, GENESIS_GUIDE.md docs; verify_recovery.py: 72 pins added,
                 none removed or changed, rest identical), 0 removed.
