# Host handoff
The 2082 configured core modules match HOST_EVIDENCE/HOST_BASELINE_3.0127.json. Do not repeat the 3.0125/26 integration. Run the new detached Phase3_0128 guard, then integrate the patched 3.0127 in a separate worktree using the existing incremental protocol. The new candidates depend only on productive modules. The comparison bridge must be rebuilt separately after copy retirement (Lean/mathlib 4.35.0). Do not report a replay as a fresh build. Keep the two axiom profiles separate.

Run `bash tools/host/integrate_0128.sh /tmp/CNNA_3_0128_Integration /tmp/CNNA_3_0128_HOSTLOGS` from the release root. Optional third argument `--copy-cache` copies existing build caches.
