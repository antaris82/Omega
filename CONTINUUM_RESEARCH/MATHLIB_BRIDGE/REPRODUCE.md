# Reproduce the Lean 4.35.0 comparison

The commands below build the registered comparison targets. The [current verdict](BUILD_VERDICT.md) records the warning-free patched build, the HOST_0200c scoped replay and the earlier resource-blocked full independent export, and the subsequent full replay PASS on Brotkasten, with verified source and log evidence.

This package is the downstream consumer of CNNA, not a dependency of CNNA.
Leave the directory structure intact when unpacking: this Lake package depends
on the CNNA root at `../..`. The pinned `lean-toolchain` uses Lean 4.35.0
and the external manifest pins Mathlib v4.35.0 to
`56a005855ea17e0b0958f73ec801ae140b0a1679`.

From the extracted CNNA project, with elan installed on Linux:

```sh
cd CONTINUUM_RESEARCH/MATHLIB_BRIDGE
lean --version
lake exe cache get || echo 'Mathlib cache unavailable: lake build will compile Mathlib from source'
lake build Kinematics
lake build Dynamics
lake build Kinematics Dynamics Bridge FoilCandidate
audit=$(mktemp /tmp/CNNAVendorAudit_XXXXXXXX.lean)
python3 -B tools/vendor_axiom_audit.py --foil > "$audit"
lake env lean "$audit"
rm -- "$audit"
```

Successful completion must be recorded; the previous external `lake check` did not pass. The [full host runner](../../tools/host/README.md) now exports the pinned default-target environment and checks the resulting NDJSON using `lake check --from-export`. This verifies the export, not a fresh sandboxed source build. The full export was attempted on HOST_0200b and aborted under memory pressure; the subsequent Brotkasten full export and checker both passed. See the [host guide](../../tools/host/README.md) for the separate build-only and scoped replay modes. The first build fetches Mathlib with Git (GitHub); `lake exe cache get` is optional. Where the cache servers are blocked (as on the Claude host), `lake build` compiles the required Mathlib part from source: about 5400 jobs, 2 h 10 min on two cores, 7 GB. The optional official Mathlib cache saves
compilation time. The package comes with its source and lockfile, not a bundled
Lean binary, Mathlib checkout, or compiled artifacts.

The named project targets include every Lean source of the corresponding
vendor tree. A build of the combined targets checks the external comparison
and its actual CNNA dependency closure. It does not claim a new validation
of unrelated default targets in the unchanged CNNA core.

`Bridge.ResponseChart` checks the same marked response chart against
Kinematics' spin form and Jordan product and Dynamics' quadratic form.
`Bridge.AlgebraEvaluation` also uses the original Dynamics multiplication,
not an alias to the bridge implementation. These are explicit chart-level
comparison results; they do not identify global algebras or assert a physical
model.

The audit checks transitive axiom profiles of declarations owned by compiled
comparison modules. Standard Lean foundations, including Classical.choice
where used by Mathlib, are accepted in this external package. A proof escape
such as sorryAx is not accepted. The upstream CNNA Lake configuration and
source requirements are unchanged.
