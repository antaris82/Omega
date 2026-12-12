CNNA Phase 3.0195 host logs (Claude, host verifier)

Delivered archive sha256 12d9c44a74c257749152f2de31b033fb3e7a6b26a0141a19e49e22e00f767282
Delivered anchor        0ef386de55a121e2d8c4ac6d294cbc1d19a21cd861e0c2c045eaff647780a4b2
Patched anchor          99123daa0dda7dea5b96b04430ef0f98ef38b57d291d34be507480c897a2abcf

attempt1/   first host run on the delivered tree: integration PASS; isolated delta:
            GenesisFoilProjectiveBoundary.lean:45 type mismatch (3 targets sorryAx);
            GenesisFoilProductBoundary clean
run/        host run on the patched tree (Phase3_0195_HOSTPATCH): PASS
            integration Phase3_0194 (patched source): 1 module, 13 targets, 82 constants
            (axiom-free 58, propext 24, Quot.sound 24); premise and T/V coverage 13;
            graph delta N 19 / T 283 / V 641
            isolated delta Phase3_0195: 2 modules, 12 targets, 101 constants,
            all 12 targets [propext, Quot.sound]  (delta/olean omitted)
controls/   W1-W4 rejected (rejection is not refutation); C1 Classical.em shows Classical.choice
            (detector live); P_unchanged accepted with [propext, Quot.sound]
graph_projection_0195.txt, treediff_0194patched_to_0195.json
CLEAN_VERIFY_{delivered,patched}.log (13 PASS each), verify_recovery_{delivered,patched}.log (PASS)
