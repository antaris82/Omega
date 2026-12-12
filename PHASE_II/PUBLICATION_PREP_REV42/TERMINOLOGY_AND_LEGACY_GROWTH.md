# Model scope and legacy terminology: no primitive tree growth

## Canonical statement

The global primitive Ω graph is a **static, rootless, acyclic mathematical structure**. Its vertices and edges are not born at successive times. The project does not currently derive a temporal evolution law for that primitive carrier. This negative statement concerns the **model's claims**, not the absence of source identifiers containing a word such as `growth`.

## Distinct legitimate operations

| Mathematical operation | Preferred publication term | Not established |
|---|---|---|
| Add a symbol to a finite word | `word extension`, `prefix/child relation` | Physical generation of new graph vertices in time |
| Compare finite slices of distinct arities | `strict finite-slice inclusion` | Evolution of the primitive global tree |
| Vary an index in a family of potentials | `indexed potential family`, `amplitude scaling` | Growth of the underlying graph |
| Change a response/history state | `response update`, `history transition` | Primitive edge creation or external physical time |
| Compare energy along larger finite truncations | `monotone exhaustion energy` | Ontic creation of energy-bearing vertices |
| Record a birth rank in NumberFoundation | `rank`, `construction index`, with type-specific definition | Literal time of birth of a universe node |

## Two source files with `Growth` in their module names

1. `GlobalOmega/FiniteSlices/Rootless_Global/G0oFiniteSliceStrictGrowth.lean`: its theorem `finiteSlice_succ_has_new_vertex` asserts an exact proper inclusion of finite slices when the arity is increased. The file's existing documentation explicitly denies a limit/dynamic statement. English conceptual label: **strict inclusion of indexed finite slices**.
2. `Interfaces/LocalGlobalBridge/Rootless_Global/G362UnitEnergyRayGrowth.lean`: `omegaUnitEnergyRayGrowth_arbitrarilyLarge` constructs a family of potentials whose far-ray values exceed an arbitrary bound at **uniform energy bound one**. English conceptual label: **unbounded ray amplitude under unit energy**.

Neither file formalizes ontic temporal growth. These old module paths are retained because they are referenced from imports, source-index hashes and audit declarations. A mechanical rename is forbidden before a coordinated module-name migration and complete host regression.

## Older growth-oriented names in the local model

`growthToE`, `eToGrowth`, `growth_parent_two`, `growth_comm_one` and related names occur in local word/parent relations, algebraic distances or commutators. They may encode **algebraic edge orientation**, not primitive Ω creation. Classify every occurrence by its exact definition. Renaming such terms as `evolution` would be equally misleading.

The word `birth` is present in local history and finite-sign modules. It should be preserved as a literal historical identifier in Lean and treated as **an explicitly defined rank/operation or response-history term**, not evidence of universal ontic growth. The term `genesis` can designate the order of mathematical construction without asserting cosmological chronology.

## Backward-compatible publication aliases

| Existing identifier or family | English display alias | Formal replacement status |
|---|---|---|
| `G0oFiniteSliceStrictGrowth` | Finite-slice strict inclusion | English documentation alias only |
| `omegaUnitEnergyRayGrowth` | Unit-energy, unbounded-ray-amplitude family | English documentation alias only |
| `growthToE` / `eToGrowth` | Word-coordinate conversion | Depends on concrete definition |
| `growth_comm_*` | Local parent-relation commutator | Legacy theorem name retained |
| `Birth*` / `ResponseGenesis*` | Indexed birth/rank or response-history constructions | Requires theorem-specific scope review |

## Migration acceptance criteria

A terminology change may change editorial prose immediately. A Lean symbol/module rename requires: an exact map of references, proof-preserving alias/migration strategy, import and audit update, `lake build`, axiom audit and regenerated graph/binder indexes. Until then preserve stable machine identifiers and document semantic aliases separately.

**Prohibited editorial claim:** “The Ω tree grows” unless a new independently derived temporal operator acting on the primitive carrier has been formally defined and proved to have that meaning. Even then, it would be a new result, not a retroactive interpretation of old names.
