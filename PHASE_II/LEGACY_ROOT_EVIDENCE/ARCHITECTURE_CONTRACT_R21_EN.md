# R21/P15 — Architecture contract: LocalStar, GlobalOmega, LocalGlobalBridge

**Historical status (2026-11-12):** Binding rule for subsequent module development; physical separation statically checked in the R21 source snapshot, Lean host build then pending. This is a translation of the historical contract, not an update to its host status.

**Objective:** The mathematical relationship between the local star construction and the homogeneous rootless Ω tree is a research result, not a premise. The two routes must be amenable to independent formalisation. Equivalence is neither assumed nor ruled out.

## 1. Layers and separate logical dependencies

| Layer | Role | Permitted imports | Must not presuppose |
|---|---|---|---|
| `Foundation` | General primitive number, word, list and algebraic objects | Other primitive foundations | LocalStar, GlobalOmega, LocalGlobalBridge |
| `LocalStar` | Local stars, finite computations, local compositions, possible global extensions from stars | Foundation, local predecessors | GlobalOmega, LocalGlobalBridge |
| `GlobalOmega` | Rootless homogeneous Ω tree, intrinsic words, ends and globally derived primitive statements | Foundation, global predecessors | LocalStar, LocalGlobalBridge |
| `Interfaces/LocalGlobalBridge` and other `Interfaces` | Comparisons, charts, restrictions, transport, Schur/DtN and response couplings | Both sides and Foundation | Equality without proof |

Optional verification/audit may import all layers, but is not a primitive mathematical premise. The source layer is determined by `srcDir` in `lakefile.toml`, not merely by historical module prefixes such as `Rootless_Global`. The 70 files moved to `Interfaces/LocalGlobalBridge/Rootless_Global/` retain their Lean module names and proofs; this physical relocation is not a mathematical isomorphism.

R21 contained 655 Lean modules: 30 physically independent GlobalOmega modules, 70 byte-identical relocated mixed Rootless_Global modules in LocalGlobalBridge, and nine existing interface modules. The remaining modules included local constructions, foundations, tests and verification. This was an organisational separation; decomposition of the 70 historical mixed proof chains into mathematically independent theorems remained open.

## 2. Two independent research routes

Local-compositional: `local star → compatible composition of local stars → possible global b-ary tree L_b`. Whether the composition yields a connected homogeneous rootless tree, which markings are required and whether composition order matters are open mathematical statements, not part of the definition of LocalStar.

Global-restrictive: `Ω → [b-family / b→∞ structure to be defined] → Ω_b → Ω_4 as an investigated case`. The bracketed construction was not a proved limit structure. A family of finite branching degrees, a colimit and a countably infinitely branching tree cannot be identified without proof. The arrows from Ω to selected excerpts require concrete definitions and properties. `Ω_4` denotes the special case `b=4` after the definition of general `Ω_b`.

Each route must justify its own objects and assumptions through explicit definitions and proofs; the existence of the other route may not serve as an auxiliary axiom.

## 3. Possible comparison results belong to the bridge

These hypotheses are not automatically project theorems:

- Comparison maps `F_b : L_b → Ω_b` and `G_b : Ω_b → L_b`, only after the actual carriers and maps are constructed.
- Embedding, surjectivity, retraction and one-sided invertibility must be checked separately.
- Isomorphism requires structure-preserving maps and proved inverse laws `G_b ∘ F_b = id` and `F_b ∘ G_b = id`, where applicable relative to markings, quotients and precise tree structure.
- Response compatibility is separate. Given suitable `R_local`, `R_global` and `H`, the relation `H ∘ R_local = R_global ∘ F_b` needs its own proof. Tree equivalence alone does not force it.
- A successful downstream construction (e.g. Schur/DtN reduction, geometric or physical interpretation) can motivate or provide empirical support for a comparison, but cannot substitute for an unproved comparison map.

Neither impossibility nor existence of such a relationship may be assumed. Negative results must specify their hypotheses.

## 4. No built-in arity teleology

The historical R21 contract describes `b=4` as an anthropologically motivated external case selection, not a derived or necessary arity. Neither a general selection rule nor its nonexistence is assumed. Any future rule must be assessed with its premises and consequences.

In particular, `b>4` remains mathematically admissible wherever the construction is defined. A theorem restricted to `b=4` must be marked accordingly and not silently transferred to Ω or arbitrary b. The current methodological orientation is described in [Constructive Genesis](GENESIS_GUIDE.md): examine all admissible contexts without an ontic selection.

## 5. Primitive level versus effective response

The primitive word/Ω tree substrate uses unit edge weights. Effective rational couplings may arise by Schur/DtN reduction and belong to the response or comparison level. Do not interchange these levels in definitions or interpretations. A downstream response cannot retrospectively justify primitive edge parameters.

## 6. Minimal control mechanism (historical commands)

In the original R21 layout, `bash SOLL_REFACTOR/tools/p15/host_check.sh static` checks the R20→R21 relocations, Lake assignment and all transitive forbidden import dependencies without calling Lean. The `build` mode adds three targeted Lean build targets for local construction, global ends and the mixed bridge, not a full build, `lake check`, environment export or large audit. `SOLL_REFACTOR/tools/p15/check_layers.py` continues the boundary check for future Lake-listed modules. New pure GlobalOmega modules must not import bridges indirectly; mixed work initially belongs in the bridge.

Passing the checks establishes source/import structure and, after host build, Lean type checking, not global/local equivalence or new physics. Equivalence proofs, constructive star composition, a justified arity selection or further separation remain permitted research changes. Add them as new theorems under their proved premises, never as retrospectively existing axioms. The historical commands are quoted as evidence; the English reader layout must be restored to the native layout for execution.
