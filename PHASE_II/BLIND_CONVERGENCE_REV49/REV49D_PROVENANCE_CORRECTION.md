# Rev49D — Canonical Lean provenance: correction of the failed Stage-1 start

## Status

**PRUEFKANDIDAT, not a new host/kernel PASS.** Baseline: host-confirmed Rev49C.
The user-provided Stage-1 attempt correctly stopped before mathematical analysis.
The prior sealed `STAGE1_FINDINGS.json` has zero findings; it is historical and must never
be treated as a successful Stage-1 investigation.

## Exact failure

`LocalStar.memB.congr_simp` was attributed by `ExportDeps_All.lean` to
`Rootless_Global.G0j2GlobalEnergyCore`, but by generated `DepGraph.lean`,
`Klass.lean` and `FullTypes.lean` to `LocalStar.GreenKernel`.
This is a generated auxiliary: no source declaration of the qualified theorem
exists and no projected project constant references it. The attribution is
plausibly import-order-dependent as identified in the original Rev12 host review.
Equal type/value **reference sets** do not establish equal expression values;
the old data contained no second set of term hashes to settle identity.

## Root-cause correction

1. The raw exporter `tools/export/ExportDeps_All.lean` remains byte-identical.
   The generated DepGraph, Klass and FullTypes Lean scripts now derive their
   ordered imports **verbatim** from that raw exporter (166 import statements),
   not from the 1,478-row module inventory sorted by module name.
2. Three new, independent identity files are generated in the actual Lean
   environments: `declaration_identity.tsv` (graph), `binder_identity.tsv`
   (binder reader), `theorem_identity.tsv` (full theorem type reader). Every row
   contains the full Lean declaration name, the owner, and original Lean
   `hash ci.type` / `hash value` directly from the respective current environment.
3. The new `check_declaration_identity.py` compares these values for every
   graph node and every full theorem name to `environment_export.log`. **Any
   owner, kind, type-hash or value/proof-hash mismatch fails closed**, including
   `congr_simp`. No declaration-specific whitelist or silent omission exists.
   Excluded generated equation lemmas (which are absent from the graph but
   have binder records) are also checked for type/value identity; their owners
   are not used as graph provenance.
4. Host attestation includes all three identity files and binds the raw
   exporter and independent identity checker source hashes. The Stage-1 packet
   includes the three files for independent review. Old attestations and
   old Stage-1 ZIPs fail the updated artifact gate.
5. Five synthetic negative controls check the old owner conflict, type-hash,
   value-hash and graph-kind corruption. These are *software tests*, not a Lean
   kernel check. The import headers of all three generated Lean exporters were
   generated and compared exactly in a temporary 1,478-module fixture.

## Mathematical scope

All pre-existing Lean sources are byte-identical to the Rev49C baseline.
No mathematical theorem was added, altered, deleted or reclassified.
The old Rev49C host build and axiom checks remain historical evidence, but
**the new exporter output and new Astra package are not host-verified yet**.

## Host continuation (reuse existing `.olean` files)

Copy the overlay onto the original host project, preserving relative paths.
Run from its root:

```bash
bash PHASE_II/BLIND_CONVERGENCE_REV49/reexport_formal_only.sh \
    "$HOME/cnna_rev49_formal_host_output"
python3 -B PHASE_II/BLIND_CONVERGENCE_REV49/pack_astra_inputs.py stage1 \
    --host "$HOME/cnna_rev49_formal_host_output" \
    --output "$HOME/ASTRA_STAGE1_CODE_ONLY_REV49D.zip"
```

Run `testzip()` on the new package, record its complete SHA-256,
then give Astra **only the new ZIP** in a new isolated session. Do not reuse
`STAGE1_FINDINGS.json` from the aborted attempt. Stage 2 remains closed until
new Stage-1 mathematical findings are reviewed and SHA-sealed.

## Residual risk

Canonical import order is a concrete hypothesis about the cause, supported
by the Rev12 episode. **It is not yet an executed Lean test in Rev49D.** If
ownership or term hashes still differ, the new host gate must fail and the
specific disagreement must be investigated — not waived.

## Additional stop-state gate

The earlier aborted `STAGE1_FINDINGS.json` was structurally a zero-finding file.
The prior Stage-2 seal checker did not reject its `stage1_status: stopped_at_input_verification`.
Rev49D now requires `stage1_status: completed` for a scientific Stage-1 seal.
A new negative test confirms that an aborted zero-finding report cannot enter Stage 2.
This does not reject genuine completed runs that legitimately find nothing.

## Standalone preflight before invoking Astra

`verify_stage1_package.py ASTRA_STAGE1_CODE_ONLY_REV49D.zip` rechecks every
project-source SHA-256, all nine current formal-export hashes and the full
name/owner/type/value identity relations in the isolated ZIP, without Lean.
It is automatically invoked by the revised Stage-1 packer and fails closed.
**The old Stage-1 ZIP is invalid** because it lacks the three identity files.
This control prevents a new Astra session from being wasted on the same issue.

## Full-size synthetic control (21 November 2026)

The standalone ZIP verifier was exercised on the entire 1,478-source and
25,994-node **synthetic** fixture derived from the old Stage-1 data. Three
identity tables were simulated from the raw hashes (not computed afresh by
Lean), and the one known module-label discrepancy was normalized in the fixture.
Result: 25,994 projected identities, 18,460 theorem identities, 18,555 binder
identity records (including 95 excluded generated eq lemmas), full 1,478-source
hash control: PASS. The unmodified old ZIP was separately rejected because it
lacked the identity files. **These tests demonstrate software behavior only;
no proof hashes for the real new environment have yet been recomputed.**
