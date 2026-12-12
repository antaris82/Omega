# Rev47 – Evidence-based transitive D/V policy correction

**Status: policy candidate; host verification requested.** Mathematical Lean modules remain unchanged from the uploaded Rev46 full project. The candidate G773 is staged outside Lake and retains its explicit `import LocalStar.L2Codes`. A separate self-contained WIT-08 probe now imports `LocalStar.L2Codes` as well, resolving the missing-import risk in the probe context.

### Final tallies for the current *single-premise witness graph*

- 47 noncanonical heads reviewed for global D / local V.
- 10 directly protected as separate Future Research programs (three dossiers, unchanged).
- 22 additional heads conservatively protected by verified direct or composed implication witnesses (WIT-01–26); no new Future Research dossiers created.
- 15 heads **not blocked by this evidence**; independence, strength and global derivability are not established by absence of a witness.
- All 47 may propose concrete *occurrence discharge* for specific fully scoped existing theorems; no global principles may be smuggled in as conclusions.

The D propagation now uses the *transitive closure* of the directed witness graph. Every path retains its original theorem/source anchor and every scope condition. A chain is not promoted to a universally quantified theorem across unrelated instances: for example, `CompModFreeComplete Q` reaches the protected completeness principle through `Q = energyForm b` with `TreeN.one.PathLT b`, while `CauchyPointApprox` uses `QStar`. The present **head-only** policy deliberately blocks all head instances for safety; this overblocking requires a separate instance-sensitive policy decision, not an invented global equivalence.

### Additional evidence

- WIT-08: `LocalStar.Energy.formClosed_of_binaryChoice`, directly from `LocalStar.L2Codes`. Its statement does **not** quantify a type K or a `TOField K` instance. The old scope text is replaced.
- WIT-16: `OmegaNode TreeN.zero` has a spine inhabitant. The closed G773 corollary `r46NestedResponseModulus_lpo` removes the earlier vacuity concern; source proof is externally kernel-checked according to uploaded logs.
- WIT-21–26: six externally kernel-checked source implications; eight closed G773 corollaries externally kernel-checked according to the uploaded host logs, not integrated into the productive Lake.

### Checks and limitations

`python3 -B PHASE_II/PREMISE_ATTACK_REV45/check_policy.py` verifies source anchors, SHA-256s, D path closure and the imports. `test_transitive_locks.py` rejects global exploration on all 32 protected heads and fake local discharges with the six new strength witnesses or any G773 corollary. `test_astra_scope.py` covers existing regression cases. No checker can certify semantic claims in unrestricted prose; this is an action-manifest gate, not a proof assistant.

The language of older documents is not a pre-Astra barrier. The remaining mathematical and thread-classification gates remain open. No Astra run has been launched.


## Supersession Rev48 — Future Research is not a mathematical or Astra prohibition
The earlier Rev45–Rev47 policy that prohibited global research into protected heads is superseded. The full formal implication graph stays in the provenance archive; current actions `attempt_global_derivation`, `explore_relation` and `attempt_local_discharge` are available for **all 47** heads. The `G774` candidate and its external kernel evidence appear under `STAGED_G774/`. See `LOCK_BASIS_REV48/ASTRA_RESEARCH_DECISION_PROTOCOL.md`.
