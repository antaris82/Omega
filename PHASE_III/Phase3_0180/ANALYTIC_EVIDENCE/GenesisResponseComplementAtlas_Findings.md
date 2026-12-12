# The common Omega Response complement atlas

Every actual `OmegaHaarAnchorIndex` gives a chart on the same `OmegaHaarNamedEnergyCompletion`. Its pair of coordinates consists of the range component and the component annihilated by that cut. The chart and its inverse are explicit; the squared energy is additive. The entire family uses the same implementation for all admissible arities. Rebasing the named completion commutes with both projections.

A full change of chart is split-after-join. Composing two such changes is the direct change, and the total chart energy is preserved. The new visible coordinate contains the term `P_b (I-P_a) x`; for a nested smaller cut this term is exactly zero. The chart consistency identity is not a physical dynamics or a holonomy result for transport with reductions.

Two disjoint actual sectors give a reconstruction from complements alone:
`x = P_a Q_b x + Q_a x`. This is instantiated for sibling cuts and is stable: the energy of the reconstruction error between two states is bounded by the sum of the energies of the two complement differences. One complement alone cannot identify even an actual single-mode change inside the chosen sector.

If the starting state is in the first region and only visible coordinates are retained, the round trip is exact if and only if the second projection also fixes the state. Thus failure of a visible-only loop is due to the information discarded by the intervening cut, not any inconsistency of the full atlas. Neither rank equality nor an exclusive detection event is inferred.

## Verification

Isolated kernel check; no whole-project build or canonical merge. The SHA-verified basis is the 3.0177 archive, with the direct import GenesisLateralNamed rebuilt on the matching cache chain. No Mathlib, Classical.choice, sorryAx, or native_decide.

Lean (version 4.35.0, x86_64-unknown-linux-gnu, commit eb6cafb7290e8bd5f2937522d8d804f58f02bafc, Release)
67c46a74fd79fad5add08b63416a502b39251db40ce73b9e5058be94f914b82b  cnna-complement-atlas/GenesisResponseComplementAtlas.lean
3.0177 ZIP SHA-256: df52240352e26175ff23902cd195cefff90646a29c3a6dbcf3ce83f49d612595
~~~text
'LocalStar.Rootless.ff_chart_complement_dark' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ffChartSplit' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ffChartJoin' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_chart_join_split' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_chart_split_join' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ffChartChange' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_chart_change_identity' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_chart_change_comp' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_chart_split_energy' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_chart_change_energy' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_chart_change_inside' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_chart_nested_old_outside_dark' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_chart_disjoint_complements_decode' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_chart_sibling_complements_decode' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_chart_disjoint_complements_identify' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_chart_disjoint_complement_energy' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_chart_rebase' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_chart_complement_difference' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_chart_disjoint_complements_stable' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_chart_single_complement_blind' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_chart_visible_only_roundtrip' depends on axioms: [propext, Quot.sound]
~~~
