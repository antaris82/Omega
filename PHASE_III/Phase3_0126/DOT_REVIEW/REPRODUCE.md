# Scoped recheck and host handoff

The archive contains the full project, not just patches. These are detached
3.0126 candidates. No production Lake target, dependency registry, graph
export, or downstream migration provenance was rewritten.

From the extracted project root, use Lean 4.35.0:

```sh
python3 -B CLEAN_VERIFY.py
./tools/host/staged_0126.sh /absolute/path/to/a/fresh/output-directory
python3 -B PHASE_III/Phase3_0126/DOT_REVIEW/EXACT_SAMPLES.py
```

The existing host path reads the current candidate indexes. The original host
handoff's 32 for 3.0126 becomes 49; its 51 for both phases becomes 68.
Do not co-import the staged intrinsic MarkedAlgebras with its frozen
downstream copy. The external snapshot has not been rebaselined.

The included Dot logs are from an isolated Lean build against the
byte-identical registered source shared with the verified 3.0125 local
core dependency cache. They are not a fresh execution of the host
integration/export pipeline. The actual named guard and per-module axiom
profiles are reported separately from finite arithmetic and conditional
classical Hilbert-space results.
