# FP-TOPO-03 — Constructive fan and interval topology strength

**Status:** protected independent project for *unrestricted topological strength*, not for routine finite-star topology. No independence from the foundation has been proved.

## Exact sources

- `RayUniform.FanPrinciple` in `LocalStar.PrefixUniformCompletion`: an explicit uniformity principle; not a theorem of the primitive tree just because finite prefix sets are available.
- `Topology.Compact` is a general predicate head; a closed occurrence in `TopologicalObstructions` may encode a stronger domain-specific compactness contract. Its own generic head is not a global axiom.
- `TreeR.IntervalsConnected` in `TreeAnalysis.ManifoldConditions` is a distinct condition and must not be equated to a fan principle without a named proof.

## Testable open questions

1. Which finite-prefix compactness or local-cover statements follow algorithmically from the present explicit finite data without a fan principle?
2. Where do existing theorems require uniformity over infinite choice sequences, as opposed to compactness of an actually finite list?
3. Does a restricted fan/uniformity statement suffice for the specific current paper/faden target?
4. If attempting genuine independence, give a model satisfying the actual constructively defined path topology and violating the exact principle; no verbal comparison to classical compactness is enough.

## Why protected

Unrestricted fan compactness and relative constructive topology have their own semantics and potential model theory. The routine local finite cases are not large research projects and remain active in the 37-head queue.

## Resume / completion criteria

Reopen only if a certified result shows a connection with a currently reviewed Faden end theorem, a new topological countermodel is constructed, or the user explicitly approves the workstream. A completion requires an exact typed proof or formally verified semantic counterexample.

**Astra:** audit the research dossier and report already-existing counterexamples only; do not conduct unrestricted fan-principle research.

## Rev46 clarification: D / V separation

**D — Global derivation:** The original deferred problem and any witness-proven sufficient antecedent remain out of Astra's independent proof scope. The existing 20 implication/equivalence theorems are indexed in the single active `ASTRA_PREMISE_SCOPE.json`, subject to their exact parameter conditions.

**V — Local occurrence discharge:** Removing this principle from a *particular named theorem* using explicit weaker assumptions, names, or certificates is allowed as a new candidate. This never licenses an unconditional proof of a deferred principle. Local proposals require semantic review; the action manifest alone cannot certify the conclusion.
