# Rev49B — formal export completeness correction (host candidate)

The Rev49 host Lean build and the 23 individual theorem axiom checks **passed**. Independent inspection of the exported binder and graph tables found 566 binder rows for 149 names absent from the graph. Of these, 95 names are generated equation auxiliaries (`.eq_1`, `.eq_def`, ...); **54 are ordinary mathematical theorem names**, e.g. `TreeR.eq_of_not_apart`, `TreeN.eq_or_lt_of_le` and `TreeR.eq_zero_of_no_gap`. `gen_lean.py` and `generate_full_types.py` shared a mistakenly broad exclusion of every name containing `.eq_`, so their theorem inventories agreed while both omitted legitimate theorems.

## Changes

- The two exporter filters exclude only the generated equation auxiliaries with a terminal `.eq_<number>` or `.eq_def`; mathematical `eq_of_*` theorems are now included.
- `check_host_inputs.py` now checks that every non-generated declaration in the binder export has an actual graph node in the same source module; it also requires identical graph/theorem-type theorem name sets. This independently catches the omission.
- Host attestation now binds the **actual exporter and input checker source hashes**. The Stage-1 package creator rejects old attestations after an exporter change, even when Lean sources are byteidentical.
- `reexport_formal_only.sh` reuses already compiled Lean modules, regenerates graph/binders/complete theorem types and writes a fresh attestation. A full `lake build` is not necessary if the source hashes and existing compiled environment remain current. No old build or audit logs are fabricated.

## Verification status

- The Rev49 host-produced *old* export and full project agree in their old sources, but the new completeness check deliberately rejects it.
- **No new Lean-run was performed here.** Rev49B is a host re-export candidate. Do **not** release the previously produced Stage-1 package as the final neutral corpus.
- All existing mathematical Lean sources are **byteidentical**; only export/check scripts and documentation were changed.

## On the original host with existing `.lake`

Apply these script changes to the existing project tree, preserving `.lake` and the original external host output. Then:

```bash
bash PHASE_II/BLIND_CONVERGENCE_REV49/reexport_formal_only.sh "$HOME/cnna_rev49_formal_host_output"
python3 -B PHASE_II/BLIND_CONVERGENCE_REV49/pack_astra_inputs.py stage1 \
 --host "$HOME/cnna_rev49_formal_host_output" --output "$HOME/ASTRA_STAGE1_CODE_ONLY.zip"
```

The resulting attestation must contain `exporter_sources_sha256`, and `check_host_inputs.py` must report zero dropped non-generated binder declarations. Only then start isolated Astra Stage 1.
