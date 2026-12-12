CNNA Phase 3.0186 host logs (Claude, independent host verifier), Lean 4.35.0.
Upload: CNNA_Phase_3_0186_DotOvernightMigration_FullProject.zip
  sha256 acf2fa7c8a19f677813cf232ffe1f67529a92fc0870267341aaebb38711ea000
Delivered anchor sha256(CLEAN_MANIFEST.tsv) = c4ccdac9a5183130a1c8a2fd681edd0913e827eaea5560ac36ed130ed6fc6cf1
Patched anchor                                = 931ef346ef273241c697d4467ff1f6d895f836a622984076c3c35bfa3399185b

first_attempt/  run_0186.sh on the delivered tree: integration build FAILED
                (IntrinsicLists, Metastability, ReadyCapacity, PhasePreparation; dependents not built).
standalone/     per-module standalone compiles used to locate and fix all failures
                (final state of each module; Phase3_0185 and Phase3_0186).
run/            run_0186.sh on the patched tree: PASS.
                integration: 17 modules (0184 incl. extended bridge, 0185), 202 named targets,
                1179 constants (axiom-free 635, propext 345, Quot.sound 542), premise and T/V exports.
                delta: Phase3_0186 isolated, 16 modules, 184 named targets, 1194 enumerated constants;
                per-target profiles: [propext, Quot.sound] 175, [Quot.sound] 8, [propext] 1.
                delta/olean omitted (size).
controls/       W1-W4 mutants rejected, C1 detector live, P1-P3 accepted (see SUMMARY.txt).
graph_projection_0186.txt  projected actual graph N 36442 / T 400625 / V 861463.
verify_recovery_*.log, CLEAN_VERIFY_*.log  delivered and patched tree checks (all PASS).
treediff_0184_to_0186.json  file-level delta vs 3.0184 (231 added, 6 changed).
