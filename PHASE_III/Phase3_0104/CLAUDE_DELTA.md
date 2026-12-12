# Host handoff — Phase 3.0104

Apply no additional old patch: the 3.0103 proof correction and registry substitution are already applied. The corrected three Phase3_0103 modules (37 public declarations) are configured for integration against host baseline 3.0103 (1984 modules). The 27 Phase3_0102 declarations are productive on supplied evidence. Actual graph append 27/428/857. From a fresh checkout, use fresh external directories:

```sh
python3 -B CLEAN_VERIFY.py
bash tools/host/host_incremental.sh /tmp/cnna_0104_integration --baseline PHASE_III/Phase3_0104/HOST_EVIDENCE/HOST_BASELINE_3.0103.json --premises --graph
bash tools/host/isolated_delta.sh Phase3_0104 /tmp/cnna_0104_delta
bash CONTINUUM_RESEARCH/TOP_DOWN/check.sh /tmp/cnna_0104_delta/olean /tmp/cnna_0104_classical
```

24 public declarations in three candidate modules: 19 adopted from Dot (all declarations/proofs unchanged; four additional public axiom queries appended to BinaryAtoms) and five new in RecordReturn. Detached Dot evidence is retained without promoting it to the standard host baseline. Check all public queries and private dependencies. In RecordReturn, inspect nested reflection rewriting, the reverse additivity rewrite in the distinct-history return, and the definitional conversion of the five-letter endpoint. Correct proof scripts only if needed; record any statement change separately. The five-letter word is an involution by cancellation at its center, independently of arity; only the exceptional chosen senary case is claimed to preserve the binary carrier.

Independent review: (1) verify the full two-mode W matrix from the actual R249/247 spectral action, distinguish explicit kernel readout from the mathematical full matrix and exact model; (2) check the 288/625 population-update error and the 576/625 two-input separation, with no exterior leakage at endpoints; (3) review the finite memory elimination and the two distinct discarded components; (4) verify the chord exit proof, including the first sign crossing and 2q count (pair steps, 4q elementary reflections), without assuming trigonometry; (5) check the rank-one central-support argument, not a classification of the complementary mixed summand. All proofs of analytic closure, entropy and finite exit inequalities remain outside the new Lean census. No large host formalization task requested. Return actual raw logs, scoped graph/premise exports, status, baseline and necessary proof-only patch. Preserve classical separation and existing NOT_READY gate.
