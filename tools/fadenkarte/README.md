# Thread map and premise classification tools

These tools describe the mathematical corpus through actual Lean type and value dependencies, and mechanically classify premise heads. They do not establish physical interpretations or equivalences of distinct carriers.

```bash
# From the project root with a compatible built environment:
bash tools/fadenkarte/run.sh /tmp/cnna_thread_export [configuration.json]
```

Use a fresh external output directory. `gen_lean.py` produces export code outside the project. `graph.tsv` contains N/T/V rows; `binders.tsv`, `heads.tsv`, `defheads.tsv`, `discharge.tsv` record the elaborated binder and construction information. The `klassifikation/` outputs contain mechanical premise classification, parameter-free occurrences and counts. Keep exact machine names in the command interface.

A premise's dependence on earlier term/data or type binders is an observation of its elaborated type, not proof that the premise is canonical or can be discharged. A mechanical head classification must not replace semantic scope review. The register allows overlapping disciplines, complexes, threads and nested subthreads. Given selected target declarations, the graph computes dependency cones, common dependencies, maximal shared nodes, contributing and side threads and premise profiles. A common constant is literally the same declaration; similarity between different declarations requires a separate equality or isomorphism theorem. A graph crossing is not an equivalence.

`FAEDEN_KONFIG.json` supplies selected targets and excluded/base layers; existing keys are `ausgeschlossene_schichten`, `basisschichten`, `binderexport`, `hauptfaeden`, `ziele`, `ziel_faeden`. The output files include `FADENKARTE.md`, `FADENKARTE.json`, `FADENGRAPH.tsv`, `fadengraph.dot`, `FADEN_PROFIL.tsv` and `ABDECKUNG.json`. The existing Rev39 gate rejects missing oleans, unknown targets, incomplete lists and cyclic construction dependencies. Its demo configuration is historical; use the current registry and actual graph for the latest endpoints. The separate `rev40/` and `rev41/` tools preserve historical procedures. The current main-thread check is `python3 -B PHASE_II/verify_order_mainthread.py`. For routine integration prefer the scoped export in [host workflow](../host/README.md).


For the 0199R current view, use [the generated current thread map](../../CURRENT_RELEASE_EVIDENCE/FADENKARTE/FADENKARTE.md) and [fresh global graph](../../CURRENT_RELEASE_EVIDENCE/graph.tsv). Earlier generated snapshots are historical; semantic coverage is not implied by graph coverage.
