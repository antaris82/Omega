# Rev49: host integration, neutral convergence experiment, and reproducibility

This is an **integration-and-protocol candidate**. It is not an Astra research result. Lean is not present in the artifact creation environment. There must be no invented host PASS or launch readiness.

## Step A — verify and compile G769–G774 together

Unpack the **complete project** to a fresh working directory; use `leanprover/lean4:v4.35.0` from `lean-toolchain`. The new productive source files are under `Interfaces/LocalGlobalBridge/Rootless_Global/G769...G774...`, registered in the existing R87 library, the exact module inventory, `ExportDeps_All`, and `RESEARCH_REGISTRY.json`. Their bytes are identical to the six staged source files of Rev48; no historical Lean file was modified.

Run on the host, choosing an **external directory** for the outputs:

```bash
bash PHASE_II/BLIND_CONVERGENCE_REV49/host_integrate_and_export.sh "$HOME/cnna_rev49_formal_host_output"
```

The script performs `CLEAN_VERIFY.py`, static release checks, targeted productive Lake library build, default build, audit builds, `lake check`, 23 `#print axioms`, all-module environment export, direct type and proof-dependency graph/binder export (NO editorial classification, NO handpicked premise-head list), the new **complete theorem type exporter**, and source-hashed host attestations. An early failure is a **host integration failure** and no Stage-1 bundle may be released. The user may run the script after verifying exact imports/memory. `lake check` is a release milestone operation, not part of the regular research iteration loop.

### Reviewer controls

Inspect the **actual** Lean log for all 23 new theorems and check that no `sorryAx` or `Classical.choice` occurs. Host metadata records programmatic checks, not a cryptographic identity signature. Verify the source/historical hash difference and that `G769/G770/G771` scope constraints have not been promoted. Compare partial aliases and source order. The legacy `satzindex` is explicitly stale, regardless of a green `CLEAN_VERIFY.py`.

## Step B — formal-source-only Stage 1

After Step A produced `HOST_ATTESTATION.json` outside the project:

```bash
python3 -B PHASE_II/BLIND_CONVERGENCE_REV49/pack_astra_inputs.py stage1 \
  --host "$HOME/cnna_rev49_formal_host_output" \
  --output "$HOME/ASTRA_STAGE1_CODE_ONLY.zip"
```

Launch Astra in a **new isolated task/session** with **only this Stage-1 ZIP** and the dedicated `STAGE1_PROMPT_EN.md` already inside the ZIP. Do not mount the full project, its registry, the research history, chat summaries, any editorial assumptions, this instructions file, or the Stage-2 package. The stage-1 archive itself contains the appropriate neutral instructions and output schema. Raw code still contains semantic names/comments; they are to be treated as untrusted mnemonic labels.

Collect `STAGE1_FINDINGS.json`, then seal:

```bash
python3 -B PHASE_II/BLIND_CONVERGENCE_REV49/pack_astra_inputs.py seal \
  --stage1 "$HOME/ASTRA_STAGE1_CODE_ONLY.zip" \
  --result "$HOME/STAGE1_FINDINGS.json" \
  --commit "$HOME/STAGE1_COMMIT.json"
```

An empty finding list is an acceptable result; a theorem type or source hash not in the **fresh code-only** host bundle is rejected.

## Step C — taxonomy as test target, not search seed

Only after sealed Stage 1:

```bash
python3 -B PHASE_II/BLIND_CONVERGENCE_REV49/pack_astra_inputs.py stage2 \
  --host "$HOME/cnna_rev49_formal_host_output" \
  --stage1 "$HOME/ASTRA_STAGE1_CODE_ONLY.zip" \
  --result "$HOME/STAGE1_FINDINGS.json" \
  --commit "$HOME/STAGE1_COMMIT.json" \
  --output "$HOME/ASTRA_STAGE2_TAXONOMY.zip"
```

Then a **separate Stage-2 analysis** receives the Stage-2 taxonomy ZIP, which also contains an exact nested copy of the sealed Stage-1 code/evidence ZIP so all formal claims remain independently inspectable. The taxonomy is a hypothesis under test: 70 threads, 61 subthreads, 1,481 historical memberships; 85 theorem-review occurrences (84 active, one superseded), associated with eight parent threads. Review quality is uneven. Stage 2 must record support, contradiction, alternative clustering and no-finding without prioritizing any expected physics or dimension. It must not treat a historical membership as a formal theorem.

## Step D — independent verification and decisions

Any new proof obligations, changes to thread membership, and new cross-disciplinary claims require independent source review and kernel checking, not simply an Astra recommendation. Distinguish partial local equivalences, quantitative models, `False` from inconsistent assumed hypotheses, and actual unconditional theorems. Formerly deferred Future Research is **open to all reasonable mathematical approaches**, not off limits. Published-paper readiness is governed separately and is **not** waived by this exploratory workflow.

## What the present deliverable provides

- Six complete, byte-identical staged mathematical files now added to the production Lake inventory **as a candidate**.
- Fail-closed host-only current evidence exporter and module/axiom checks.
- Neutral, equal-outcome, stage-separated Astra protocol and manifest schemas.
- Tools that **prevent packaging** a code-only input before the host attestation and prevent opening Stage 2 with modified/unsealed Stage-1 findings.

## What has NOT been done

- No new Lean compilation or kernel audit in this artifact environment.
- No fresh Rev49 graph/theorem/binder environment exports exist in this release.
- No Stage-1 or Stage-2 Astra runs have happened.
- No guarantee of unbiased cognition: text-level and training-prior biases cannot be mechanically eliminated. A blind stage and unbiased scoring reduce this risk rather than erase it.
