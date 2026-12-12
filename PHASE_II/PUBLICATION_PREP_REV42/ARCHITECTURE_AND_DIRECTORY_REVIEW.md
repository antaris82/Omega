# Directory and architecture review (optional physical refactor)

**Recommendation:** Do not physically reorganize the productive Lean source tree before the next convergence run. The current mathematically meaningful import-layer separation is more valuable than an aesthetically flatter directory hierarchy.

## Existing source layers

| Directory | Role | Key risk if moved blindly |
|---|---|---|
| `Foundation/` | primitive word, number, algebra and completion carriers | accidental changes to foundational imports |
| `LocalStars/` | finite local-star constructions and local responses | promotion of local results to global claims |
| `GlobalOmega/` | global primitive tree, ends, finite slices and free responses | conflation of local and global object identities |
| `Interfaces/` | deliberate comparisons, operators and local/global bridges | an implicit bridge assumption sneaking into a primitive layer |
| `Interdisciplinary/` | cross-topic mathematical constructions | module names incorrectly interpreted as thread memberships |
| `Research/`, `Pending/` | exploratory/alternative work, tracked review | accidental promotion into productive proof chain |
| `Verification/` | tests and audit profiles | audit modules treated as mathematical definitions |
| `PHASE_II/`, `FUTURE_RESEARCH/`, `tools/` | reports, open questions and export pipelines | stale derived data used as current environment evidence |
| `SOLL_REFACTOR/` | historical/refactor plan metadata | an obsolete plan mistaken for the current architecture |

`lakefile.toml` assigns source directories (`srcDir`) to Lean modules. A historical module prefix such as `Rootless_Global` can occur physically under `Interfaces/`; the physical path does **not** prove mathematical equivalence or primitive-layer membership.

## Actual documentation problems

- The root `README_CLEAN.md` begins with an older Rev29 candidate and contains accumulated subsequent milestones; it is not a reliable current entry point.
- Many revision-scoped Markdown files are in German, including active taxonomy/review documentation; external readers cannot reliably distinguish the authoritative current layer.
- Multiple versioned copies of the research classification and old candidate targets coexist. Their validity dates and input graph hashes must be explicit.
- The giant `RESEARCH_REGISTRY.json` is the central research ledger, but is not itself a vetted English paper narrative. Its existing machine field names are contractual and should not be bulk-renamed.
- Separate graph exports must be regenerated after G769/G770 productive integration, or their source provenance would become stale.

## Recommended non-invasive target layout

```
README.md                         # current English entry point
Foundation/ ...                  # unchanged mathematical source
LocalStars/ ...
GlobalOmega/ ...
Interfaces/ ...
Interdisciplinary/ ...
Verification/ ...
Research/ ...
PHASE_II/PUBLICATION_PREP_REV42/ # new English documentation contract
FUTURE_RESEARCH/                 # precise open-problem records
PHASE_II/REVxx/ ...              # immutable historical evidence
RESEARCH_REGISTRY.json           # machine ledger, no silent schema edit
```

Defer any movement of `Rootless_Global` files or reorganization of mathematical namespaces. Potential cleanup of obsolete revision prose and duplicate generated files should be a separate reversible step with source hashes; it is **not a prerequisite** to completing the mathematical thread review.
