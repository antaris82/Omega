# Compatibility changes in the 4.35.0 downstream consumer

The source remains split between the unchanged CNNA project and the downstream
comparison package. Both external projects use the same pinned Mathlib. The
vendor directories keep their existing mathematical namespaces and cover
their complete source trees.

The update replaces legacy calls with the current API: explicit operation
coercions, the `Set.domRestrict` continuity interface, manifold and bundle
imports and names, quotient-map packaging, and finite enumeration where
the old derived proof no longer elaborates. Some established definitions
now need a `noncomputable` annotation since their imported instances are
noncomputable in this Mathlib. It also narrows blanket Mathlib imports to
documented dependencies. Missing instances or lemmas are imported at the
relevant use, or a specific canonical instance is provided where the former
global instance no longer exists.

Where definitional equality was previously inferred by tactics, proofs now
expose the needed carrier, coercion or reduction, or enable elaboration
transparency for the individual affected declaration. These changes do not
alter the logical meaning of the migrated statements. The source-delta
manifest records the precise files and byte hashes.

The existing intrinsic comparison dependency checks still have their
positive controls. The theorem-level checks request proof bodies explicitly
from Lean's constant metadata. The separate vendor axiom audit verifies the
compiled trees; it does not depend on textual searches for proof escapes.

The comparison examples use the actual E1 and E2 consumers. CNNA never
imports either experiment or Mathlib. In particular these mappings establish
tests on a marked Response chart, not identities of the full physical models.
