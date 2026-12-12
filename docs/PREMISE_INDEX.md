# How to read the premise index

The premise index answers **what is required by an elaborated theorem statement**, and the reviewed registry records **what is known about those requirements**. A checked proof of an implication is not a proof of its antecedent. The native axiom restriction is independent of this distinction.

For constructive provenance reviews, combine this inventory with the [thread map](THREAD_MAP.md), [Genesis](../GENESIS_GUIDE.md) and the [reading protocol](../AI_ENTRYPOINT.md). An origin trace is a scoped analysis of actual definitions, proof dependencies and premise discharge, not the transitive union of all encountered binders.

## Data, hypotheses, and principles

The [raw premise export](../CURRENT_RELEASE_EVIDENCE/premises.tsv) records module rows (`M`), theorem rows (`T`) with exact elaborated types and referenced constants, outer binder rows (`B`) and a `THEOREMS` footer. A binder is an outer parameter of the theorem type. The export distinguishes `data` (ordinary parameters, carriers and indices), `inst` (instance arguments/typeclass contracts), and `hyp` (propositional hypotheses). It includes implicit and explicit binders, internal generated theorem declarations, and dependent types. It does not recursively expand every predicate or enumerate all mathematical assumptions implicit in definitions and their domains. The [graph-oriented binder export](../CURRENT_RELEASE_EVIDENCE/binders.tsv) uses a separate `Klass.lean` schema and graph scope (`prop` rather than `hyp`, zero-based binder positions); do not join rows by position without checking the schemas.

The authoritative [registry](../RESEARCH_REGISTRY.json.zip) contains:

| Key | Meaning |
|---|---|
| `satzindex` | Exact theorem identity, module, elaborated type, ordered `binder` list, formal and semantic status. Four retained non-theorem anchors are explicitly distinguished. |
| `praemissen_klassen` | Classification by head of the binder type; `data:` prefix marks ordinary data heads. Class labels and review reasons are search aids. |
| `premise_watchlist` | Curated concrete investigations with stable P-identifiers, source anchors, theorem references, thread memberships, remaining requirements and next steps. |
| `threads` | Reviewed overlapping subject memberships; not a list of proved logical implications. |

A binder may be a harmless universally quantified input (for example a finite word), a local domain restriction (positive denominator, fixed admissible cut), an algebraic contract, a named approximation/energy condition, a comparison assumption, or a stronger global principle. In the actual registry these are differentiated further: e.g. `datenparameter`, `konkrete_modellbedingung`, `relation_im_gegebenen_traeger`, `algebra_invarianz_erzeugung`, `energie_grenzbedingung`, `frame_spektral_transport`, `tracking_modulus_approximation`, `response_verklebung_kompatibilitaet`, `sektor_und_selektion`, `globales_zusatzprinzip`, and other exact category keys. The full category list with counts and reasons is reproducible with the command below.

## Canonicity is not formal status

| Registry label | Reading |
|---|---|
| `kanonisch_im_geltungsbereich` | The recorded scoped construction/review supports canonicity in its stated setting. It does not discharge every use of a class head. |
| `nicht_kanonisch` | Additional requirement not established as intrinsic in the recorded scope. A conditional theorem using it can still be valid. This label is not an independence proof. |
| `ungeklaert` | Semantic review or justification remains unresolved; not a mathematical counterexample. |
| `relativ`, `relativer_satz` | A scoped/relative judgment; inspect `formal_scope` and original review, not merely the label. |
| `nicht_anwendbar` | For example technical declarations for which this mathematical rating does not apply. |

A class-wide assessment and a binder's individual assessment may differ. Missing individual `kanonizitaet` means there is no recorded individual assessment, not automatically a noncanonical hypothesis. `kernelgeprueft` and `integriert` concern formal evidence and integration, not universal mathematical applicability. `Classical.choice` in a transitive axiom list is a different issue from a theorem that quantifies over a named choice principle as a premise. One can prove a conditional statement about `TreeR.ChoiceNN` without using Lean's global choice axiom.

## Reproducible inspection of the present snapshot

The [detailed generated premise view](OPEN_PREMISES.md) contains the actual status census, every noncanonical/unresolved class, and all 97 watch records (including scoped closures). It is derived from the registry and raw premise inventory; it is not another research register. The [open points guide](OPEN_POINTS.md) explains how to turn that inventory into mathematical work.

Run from the root with Python 3 (no Lean execution or external service needed for this inspection):

```bash
python3 -B tools/premise_report.py --check
python3 -B tools/premise_report.py --class-head TreeR.ChoiceNN
python3 -B tools/premise_report.py --output "../CNNA_PREMISE_REVIEW_$(date +%Y%m%d_%H%M%S)"
python3 -B tools/premise_report.py --theorem TreeR.complete_of_choice \
    --output "../CNNA_PREMISE_CONE_$(date +%Y%m%d_%H%M%S)"
```

The first command verifies the generated Markdown against the unchanged registry and raw inventory. The second prints exact direct occurrences, with theorem names, modules, binder positions, types and the stored class review. The third exports `summary.json`, `classes.tsv`, `binders.tsv`, `theorems.tsv`, `watch.tsv` and the generated detailed Markdown outside the project. The fourth additionally follows T/V dependencies from a declaration in the exported graph and lists the reachable theorem heads. The scope of the graph is narrower than the all-constant environment; a missing graph node is not a missing theorem. A reached theorem may have a premise instantiated or discharged by its caller. Reachability is therefore a navigation result, not a propagated unfulfilled premise.

For a changed source release, first produce the actual [host exports](../tools/host/README.md#global-export). The existing `tools/premise_index.py --prepare` generates a Lean export module; `--export` parses and checks the raw rows. Its optional `--output` writes a candidate registry; `--host-confirmed` is permitted only with actual scoped host evidence. Compare previous reviews against exact types, ownership and dependencies before promoting a new registry. After a reviewed registry update regenerate the knowledge projection, this view (`--write-view`), thread map and clean manifest as appropriate. Never treat a mechanical refresh as a new proof of canonicity.
