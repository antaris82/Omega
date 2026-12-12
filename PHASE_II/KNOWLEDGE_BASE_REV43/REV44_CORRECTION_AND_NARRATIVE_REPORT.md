# Rev44 — Reviewer Fidelity, Explicit Supersession, Narrative Draft Protocol

## Baseline and scope

- Input: **externally host-confirmed Rev43 hostpatch full archive** (user supplied).
- All productive Lean files, Lake declarations, imported proofs and `RESEARCH_REGISTRY.json` remain **byte-identical** to this archive.
- No new mathematical theorem, proof or structural implication is asserted in Rev44.
- G769, G770 and G771 remain staged, not inserted into the productive Lake target. A current full environment re-export after integration is still required.

## Actual correction

The earlier default `assemble` included both a withdrawn Tranche-1 verdict and the corrected Tranche-2 verdict for `LocalStar.Rootless.omegaRepresentedResponse_split_fixed_iff_current`. A reader could therefore mistake the rejected homonym judgement for active evidence.

The source of truth is now `INPUTS/SUPERSESSIONS.tsv`: explicit **old review-record ID**, **new review-record ID**, exact declaration, reviewer reason. IDs are calculated deterministically from `(review source, original review owner, full Lean declaration)`; collisions or ambiguous source records abort the build. The resolver rejects missing links, identical links, cross-declaration replacements, duplicate old IDs and cycles. Chains are resolved to the active terminal review.

- Historical record: retained with `effective_status=superseded` and `superseded_by`.
- Current `assemble` / `search`: **active evidence only**.
- `supersession_history`: the provenance edge, without presenting the original verdict as an active result.
- `supersession_resolutions`: includes the corrected active review for a requested old owner even when the successor belongs to a different complex.

## Reviewer field preservation

The complete original reviewer row is now held under `reviewer_fields` for all 45 Tranche-1 theorem decisions, all 40 Tranche-2 theorem decisions, all 103 Tranche-2 membership decisions, and all 8 Tranche-2 relation records. Additional normalized fields retain role, countercase/scope, misassignment and open bridges, without replacing the exact source wording. Tranche-2 authored types are additionally checked against the environment registry types.

Current projection counts: 85 theorem-review occurrences, **84 active + 1 superseded**; this is not a count of distinct Lean theorems or approved publication goals. The 1,481 historical membership rows remain in scope; none was silently promoted to fully reviewed.

## Narrative draft layer

The original reviewer proposal for mathematical prose blocks is copied verbatim to `PHASE_II/MATHEMATICAL_NARRATIVES_REV44/NARRATIVE_BLOCK_SPEC_KANDIDAT.md`. The new example for `r180HalfMix_radical_decomposition` is **draft**, source-anchored and scope-qualified. `validate_narratives.py` checks exact source anchor, byte SHA-256 and environment-indexed theorem type SHA-256. A full independent binder/axiom environment export is **not** available in this archive, so hypothesis coverage and quantifier derivation are **not** formally certified. `--strict` must reject the sample. Reviewer approval remains false.

This corrects the previous risky suggestion that listing four hypotheses from a manually written example would constitute mechanical verification of *all* theorem assumptions.

## Verification commands

```bash
python3 -B CLEAN_VERIFY.py
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/knowledge.py validate
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/tests_rev44.py
python3 -B PHASE_II/MATHEMATICAL_NARRATIVES_REV44/validate_narratives.py
# Expected FAIL (publication gate):
python3 -B PHASE_II/MATHEMATICAL_NARRATIVES_REV44/validate_narratives.py --strict
```

The Astra gate remains `NOT_READY`. Legacy language is not a blocker; incomplete disciplinary review, open premise dispositions and missing fresh post-G769–771 formal exports are.
