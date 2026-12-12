> Historical revision documentation. For current status and workflow, use [the project overview](../../README.md).

# Mathematical narratives — Rev44, proof-bound drafts

This is a **documentation/protocol candidate**, not a source of new Lean theorems.

- `NARRATIVE_BLOCKS.json`: one manually drafted, source-anchored narrative (`r180HalfMix_radical_decomposition`), not editorially approved.
- `validate_narratives.py`: verifies source/hash/type references, unique binder identifiers and semantic review flags. It **does not pretend** to certify actual binder coverage without a current Lean-environment export.
- `NARRATIVE_BLOCK_SPEC_KANDIDAT.md`: original review proposal, preserved verbatim.

Run `python3 -B PHASE_II/MATHEMATICAL_NARRATIVES_REV44/validate_narratives.py`.

Use `--strict` to require an independent current-environment binder/axiom export and approved records. The command **must fail** for this draft release. This is deliberate.

## Required future environment-backed verification

A full Lean environment binder export must carry the declaration identity, stable source digest and all binders (including Prop-valued structured data), with explicit binder position, binder kind and actual elaborated type. The validator must compare the binder identities and types rather than relying on a prose token search. Derived quantifier patterns must be computed from the exact elaborated type. Axiom lists require `#print axioms` or equivalent verified export, not a handwritten claim. Until that export exists, no narrative is `approved` or `paper_ready`.

Superseded reviewer judgements from the knowledge layer are historical and must never become active narrative passages through composition.

## Environment-backed coverage (added in the Rev44 host patch)

- `export_decl_facts.py` (host step, uses the existing `.lake` build, writes a temporary Lean file outside the project):
  exports, for every declaration named in `NARRATIVE_BLOCKS.json`, all outer binders with position, name, kind
  (`hyp` = proposition, `inst` = typeclass assumption, `data`) and elaborated type, the conclusion and the kernel axiom set
  (`Lean.collectAxioms`), bound to the source SHA-256. Output: `DECL_FACTS.json`.
- `validate_narratives.py` now **computes** the coverage status from `DECL_FACTS.json`; the authored field
  `binder_coverage_status` is no longer trusted. A missing hypothesis, an invented hypothesis, a missing object,
  a wrong axiom list or a non-permitted axiom is an error even without `--strict`. A stale export (source hash changed)
  blocks certification until the export is rerun.
- `--strict` additionally requires `semantic_approval` and a named `reviewer`. The draft therefore still fails `--strict`:
  binder coverage is verified, the wording of the claim is not.
- `test_narrative_coverage.py`: 8 negative tests.

Limit: the check is defined for single-declaration blocks. Data binders whose type is a structure with proof fields
(for example `R175Frame`) are listed as objects; their internal conditions must be named in `scope_limits`.
