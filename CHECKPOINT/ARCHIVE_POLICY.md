# Historical evidence storage — 3.0200d compact distribution

The original compact distribution was a storage-only revision of the HOST_0200c-reproduced Provenance Version 3.0200d. All Lean files, the registry, current global exports, frozen graph inputs, premise logs, current source baselines, phase reports, exact tests and current build/verification runners are retained unchanged. The seven other original nested ZIPs and their manifests remain available, including the three release host log archives. The subsequent statistics edition adds generated editorial views and a census tool, without changing mathematical claims or host status. Three exact predecessor files are retained in `CHECKPOINT/STATISTICS_PREDECESSOR/` solely for restoration of the pre-compaction tree. At that archived baseline full downstream environment replay remained open; see the [subsequent local report](../CURRENT_RELEASE_EVIDENCE/LOCAL_COMPARISON_REPORT.md).

## What was externalised

The [machine-readable path index](ARCHIVE_INDEX_0200d.tsv) and [archive metadata](ARCHIVE_STATUS_0200d.json) identify every original byte sequence moved out of the working tree. These include raw historical host build/replay logs and superseded source/baseline snapshots from earlier rounds 0157–0196, and the original Dot contribution ZIP (the documentation audit ZIP remains in the project because it is referenced by the retained audit record). Current import-port bindings, endpoint profiles, original hashes, summaries, graph deltas and premise/axiom records remain in the project. Original versions of the two amended policy documents are also stored in the companion archive. A content hash is an integrity reference, not a substitute for unavailable bytes; the external archive is supplied separately.

The original historical manifests and registry paths are deliberately not rewritten. Earlier individual historical validators or historical whole-directory checksum manifests can require files listed in this index. For these uses, restore the original 3.0200d tree into a separate directory. Existing earlier cold archive references (before this distribution) are independent; their payloads are not re-packaged here. No historical Lean rerun is implied.

## Verify or restore

Materialise the working registry first (`python3 -B tools/materialize_large_files.py`). The packed registry is a transport representation, separate from the historical cold archive.

From the compact project root, with the supplied companion archive stored alongside the project:

```bash
python3 -B CHECKPOINT/restore_0200d_evidence.py \
    ../CNNA_3.0200d_Historical_Evidence.tar.xz
```

To reconstruct every file of the original 3.0200d project (including its original manifest):

```bash
python3 -B CHECKPOINT/restore_0200d_evidence.py \
    ../CNNA_3.0200d_Historical_Evidence.tar.xz \
    --restore ../CNNA_3.0200d_Restored
```

The script verifies the archive SHA-256, every object and indexed path, and the original files in the compact tree (or, for the three later editorial changes, their exact retained predecessor bytes). Restoration is accepted only into a fresh external directory; the final file set and hashes must match the original manifest exactly. This reproduces the file tree, not the original ZIP container byte sequence. No `.lake` cache is copied. The companion archive is not required for the current release checks. The subsequent Brotkasten evidence update changes only the registry release-status block; its exact predecessor is retained and restoration verifies the reconstructed whole-file hash rather than storing a duplicate registry.
