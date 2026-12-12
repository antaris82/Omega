CNNA Phase 3.0196 host logs (Claude, host verifier)

Delivered archive sha256 89029bf7699907fda5159ce61ef6d22426f8a1c3db2224cc6ffbe174c3083b88
Delivered anchor        c5cad2d3a692a08157d106f906cf952105b317290d33f3296c7b2b0d65d53d03
Patched anchor          7a8c743bd0f5b2060111972240caa8c533b51bb8fc902fc41c4f8755fc9ced23

attempt1/   first host run on the delivered tree: integration PASS; isolated delta stopped at
            GenesisDRPWordBank.lean:397 (type mismatch, migrated proof); WordDistance not reached
run/        host run on the patched tree (Phase3_0196_HOSTPATCH): PASS
            integration Phase3_0195 (patched source): 2 modules, 12 targets, 101 constants
            (axiom-free 86, propext 15, Quot.sound 15); premise and T/V coverage 12;
            graph delta N 13 / T 245 / V 467
            isolated delta Phase3_0196: 6 modules, 81 targets, 480 constants;
            77 [propext, Quot.sound], 3 [Quot.sound], 1 [propext]  (delta/olean omitted)
controls/   W1-W3 rejected (rejection is not refutation); C1 Classical.em shows Classical.choice;
            P_unchanged accepted [propext, Quot.sound]
            RECHECK_0184_0185.{lean,log,tsv}: 159 integrated targets without HOST_CONFIRMED rows,
              rechecked against the current build (148 [propext, Quot.sound], 4 [Quot.sound], 7 none)
            phaseII/: compile logs of the 8 undecided Phase II candidate files
            INTEGRATION_COMPLETENESS_AUDIT.md, integration_audit_raw.txt, cleanup_inventory.txt
graph_projection_0196.txt, treediff_0195patched_to_0196.json
CLEAN_VERIFY_{delivered,patched}.log (13 PASS each), verify_recovery_{delivered,patched}.log (PASS)
