# Projection reuse and carrier reconciliation

This is an editorial mathematical map, not a new kernel dependency graph. The original host report is retained unchanged in HOST_EVIDENCE.

## Source preflight

Before writing the candidates, all 1,973 existing Lean files were searched lexically for approximation, orthogonality, projection, trace and scaling declarations. The current registry and module dependency inventory were consulted. Targeted interfaces were read, including G551/G552/G555/G556/G559, G707, G525, G346, G361, G391, G0j45, G560, G420, G433, R73 HilbertBridges, R242 GaugeReturn, Phase3_0003.LimitGeometry, Phase3_0014.ResidualNorm, Phase3_0051.ProjectionRealization, Phase3_0071.NormalGalerkin, Phase3_0072.NestedGalerkin, Phase3_0078.RadialVariational, Phase3_0079.SectorOverlap and Phase3_0080.SectorBestApproximation. This is a whole-inventory lexical search with targeted semantic review, not a claim that every proof was semantically read or that no other relevant theorem can exist.

| Existing result | Classification | Use |
|---|---|---|
| `r185Residual_bestApprox`, G707 | Same pattern, different subspace | Prior fixed points of `omegaHaarCompletion_reminimize`; not an instance on co-moving closures |
| `p3bu_normal_source_energy/minimum`, NormalGalerkin | Same pattern, different contract | Finite spans, equal source pairings; not arbitrary sequential closures |
| `p3ba_projection_unique`, ProjectionRealization | Same general goal, different carrier | Pair-space coefficients, not arbitrary marked variations |
| `p3n_orthogonal_sum_energy` | Exact reusable identity | Generic candidate energy split |
| `r242_reminimize_of_offset_eventual` | Exact reusable trace interface | Finite co-moving moves have constant eventual rebased trace |
| `omegaRealEdgeDrop_eq_constant`, G0j45 | Exact reusable gauge bridge | Recover actual sector-input potential from drops |
| `r73_reminimize_strongContinuous` and `omegaHaarCompletion_limit_unique` | Exact reusable limits | Pass finite-move annihilation to named sequential closure |
| `p3h_sum_scale`, `p3h_sqdist_scale`, `LocalStar.Green.eps_rate_le` | Exact reusable scaling and precision | Remove artificial contractivity restriction |

## Semantic relations

The five existing p3cb/p3cd best-approximation declarations are linked in the registry to r185/NormalGalerkin by `PATTERN_OF_NOT_INSTANCE_OF`. These are editorial relations, not actual T/V edges. The three host probes from `bestand/ReminimizeCone.lean` are retained byte-for-byte as host evidence; the public candidate versions have changed names and removed comments, and must be checked under their new names.

## Safe refactoring policy

Do not rewrite the integrated or isolated host-confirmed mathematical sources before the generic candidate is validated. The eventual consolidation must preserve each declaration's type and verify all affected downstream imports, hashes, premise records and actual dependency edges. It must not be simulated by editing the old graph. Since the generic source uses only the older `Phase3_0014.ResidualNorm`, it can later be moved to an earlier common library without a circular import.

Replacement proof for the core of `p3cb_radial_projection_energy`: obtain the same `hz` as in the current proof, invoke `p3ce_best_energy p C L Y hz`, then rewrite the first energy by `omegaHaarCompletion_pair_self` and `p3ca_radial_capacity_attained`. For `p3cb_radial_projection_unique`, invoke the generic uniqueness lemma using the same orthogonality and convert the supplied equality to equality of distance energies using capacity attainment. For `p3cd_nested_best_energy/best/unique`, use the existing residual orthogonality on M and Y to obtain `E (D L M) (D M Y) = 0`, then invoke the generic theorem and, for the explicit energy formula, rewrite `p3cd_nested_distance`. The older source proofs remain intact in this delivery. No fabricated refactored kernel graph is introduced.

## Next construction gate

Before any construction of the reverse optimiser Z, distinguish the fixed-point space of reminimize, its kernel, the co-moving sequential closure, and the support-restricted Dirichlet space. In particular, proving that V_A is contained in the old kernel does not prove that the two are equal. The cone vector is a counterexample to equality. The old residual operator is not the co-moving projector. Use the existing harmonic root-mode and trace interfaces (G560, G420, G433, R242) to study the converse cross-sector action before introducing new operators.
