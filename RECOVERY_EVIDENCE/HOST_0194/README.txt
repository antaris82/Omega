CNNA Phase 3.0194 host logs (Claude, host verifier)

Delivered archive sha256 84d6c343b9c5dd09eb0109053529974de271db513c6f34238559b1460c70b789
Delivered anchor        3f7c367279bb685d2821f649f6aa5a52616d2825e61bfdc0147f27f406912188
Patched anchor          39d6b3d7f67a654536d50dae9e8869bfb1507f97adf4e429477ec2e783008ccb

attempt1/      first host run on the delivered tree: integration PASS, isolated delta FAIL
               (GenesisFoilOutgoingOrientation.lean:143/147 unsolved goals; 4 targets sorryAx)
run/           host run on the patched tree (Phase3_0194_HOSTPATCH): PASS
               integration Phase3_0193: 2 modules, 20 targets, 117 constants
               (axiom-free 87, propext 30, Quot.sound 30); premise and T/V coverage 20;
               graph delta N 26 / T 404 / V 808
               isolated delta Phase3_0194: 13 targets, 82 constants, all [propext, Quot.sound]
               (delta/olean omitted)
controls/      W1-W4 mutants rejected (rejection is not refutation); C1 Classical.em probe shows
               Classical.choice (detector live); P_unchanged accepted with [propext, Quot.sound]
               incl. the two 0158 declarations
RECHECK_0158.tsv  two HOST_INTEGRATED_RECHECKED rows for Phase3_0158.SharedRecordBankShadow
graph_projection_0194.txt, treediff_0193_to_0194.json
CLEAN_VERIFY_{delivered,patched}.log (13 PASS each), verify_recovery_{delivered,patched}.log (PASS)
run_0194_console.log  console of the patched run
