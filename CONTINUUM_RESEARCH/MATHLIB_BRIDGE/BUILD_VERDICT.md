# Lean 4.35.0 comparison build verdict

**Source baseline HOST_0200b:** [host review](../../RECOVERY_EVIDENCE/HOST_0200b/CLAUDE_TO_CHATGPT_PHASE3_0200b_HOST_RECONCILED_REVIEW.md), [source snapshot](COMPARISON_BASELINE_0200b.json), and original [endpoint profiles](../../RECOVERY_EVIDENCE/HOST_0200/ENDPOINTS.tsv). The corrected 128-file migration is now applied. Kinematics, Dynamics, Bridge and FoilCandidate built successfully with **zero warnings**; all 78 endpoint axiom profiles agree, and the vendor axiom audit passed 15,746 declarations. The reported difference from 15,760 is 16 removed and 2 added automatically generated simp lemmas, not missing named declarations. This name-diff report does not establish type identity of every named declaration. The independent full downstream export was terminated with exit 143; its truncated 3 GB NDJSON was intentionally omitted from the evidence archive. The full-environment checker was not run. The native independent checker passed on HOST_0200 and was reproduced on HOST_0200c. The [HOST_0200c reproduction](../../RECOVERY_EVIDENCE/HOST_0200c/CLAUDE_TO_CHATGPT_PHASE3_0200c_RELEASE_HOST_REVIEW.md) also passed the warning-free comparison build, 78 profiles, vendor audit and independent scoped replay of all 78 endpoint closures (nine groups). A [subsequent local report](../../CURRENT_RELEASE_EVIDENCE/LOCAL_COMPARISON_REPORT.md) records a full replay PASS on Brotkasten with verified source and log bindings; the raw export remains external.

## Historical 3.0125 evidence


| Check | Result | Output |
|---|---|---|
| `lake build Kinematics` | PASS | Build completed successfully (3857 jobs). |
| `lake build Dynamics` | PASS | Build completed successfully (3946 jobs). |
| `lake build Bridge` | PASS | Build completed successfully (4783 jobs). |
| `lake build Kinematics Dynamics Bridge` | PASS | Build completed successfully (5141 jobs). |
| Vendor axiom audit | PASS | 15485 declarations |

The combined comparison includes the CNNA dependencies actually used by the
Bridge. It is not a new verdict for the unchanged CNNA default-target build.
The separately run external `lake check` exited 1. See `Evidence/LakeCheck.log` for the exact result.

Source counts by external root: Bridge: 10, Dynamics: 335, Kinematics: 153, Phase3_0125: 1.
The non-comparison baseline was verified byte-for-byte before packaging,
including the CNNA core Lake configuration. Source ZIP SHA-256: `f6783464a530800076ea1d4b3b59f8b1212ef3368e6a392f1ef7966d0b62eaa5`.
No compiled artifacts or dependency checkout are included. Historical host
evidence from the baseline is unchanged.

See `REPRODUCE.md`, `SOURCE_MIGRATION_DELTA.tsv`, `IMPORT_PORT.tsv`, and
`Evidence/`. The logs are actual command output with only the machine-specific
workspace prefix normalized. Existing nonfatal lint and API-deprecation
warnings are retained in the evidence.
