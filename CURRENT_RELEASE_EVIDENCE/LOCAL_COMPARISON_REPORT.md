# Full imported comparison-environment replay — Brotkasten

**HOST_BROTKASTEN_0200d, 12 December 2026. PASS, source- and log-bound host evidence.** The original [evidence archive](../RECOVERY_EVIDENCE/HOST_BROTKASTEN_0200d/CNNA_0200c_MATHLIB_FULL_20261212_010207-evidence.tar.gz) is retained unchanged. Its SHA-256 is `d10e4012c29391bbc7c99c8ec81acdda5cee0e90bc08bcf7e07ac102b20b1904`. This is not a new mathematical source baseline; HOST_0200c remains the native reproduction and scoped comparison reference.

The run `CNNA_0200c_MATHLIB_FULL_20261212_010207` used Lean 4.35.0 / Lake commit eb6cafb and `tools/host/full_0200_verification.sh "$OUT" --comparison-only`. All eleven recorded steps have exit 0; the comparison success marker is present, and no blocked marker is present. The build completed 5,398 jobs with zero warnings. All 78 classical endpoint profiles match, and the vendor audit passed 15,746 declarations. The three before/after snapshots match each other, the HOST_0200b lock, and the independently recomputed current snapshot: 506 comparison sources, 1,132 core dependencies and 10 configuration/evidence bindings.

| Stage | Seconds |
|---|---:|
| Build | 1027 |
| Vendor audit | 22 |
| Environment export | 435 |
| Independent checker | 2195 |
| All recorded stages | 3686 |

The checker output records `Lean default kernel accepts the solution` and `Uses axioms: propext, Quot.sound, Classical.choice`; its exit code is 0. The final marker is `PASS comparison-only verification; native full verification NOT_RUN`. This mode checks the full imported default-target comparison environment, not every unimported Mathlib module, and does not repeat the native run. The trusted host source build/export and the independent checker of exported proof objects are distinct.

The raw `comparison.ndjson` was deliberately excluded from transfer. Both original hash manifests bind the same digest, `1c7ea747779c8f2f7f65b7845424aedd39bea35517b141403ca46f8e8ec31ac6`. All retained run files covered by SHA256SUMS are verified; the digest of the omitted payload cannot be independently recomputed here. The original tee log is retained inside the outer archive. No RAM peak, minimum memory requirement or export size was measured in this evidence. No new Lean run is claimed by the consolidator.

Run `python3 -B CHECKPOINT/verify_full_comparison_brotkasten.py` to check the retained evidence against the current source snapshot and the original endpoint profiles. See [current status](STATUS.json). Mathematical O1–O6, semantic thread review and previously identified tooling/layering issues retain their existing status.
