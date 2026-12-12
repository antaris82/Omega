# Lean 4.35.0 build verdict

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
