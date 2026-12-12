> Historical revision documentation. For current status and workflow, use [the project overview](../../README.md).

# R57 – Real finite Ω star chart and the hidden vacuity in R56

## Epistemic contract

The authoritative mathematical baseline is R55 (1519 Lake modules); the full R56 input (2 unverified candidate Lean files) is preserved byte-for-byte for independent Claude review. R57 is an **independent unverified Lean candidate** and no new Lake module, theorem index entry, or released axiom profile is claimed.

## Critical refutation of the R56 star endpoint

In R56 `LocalStar.Rootless.r56_actualOmegaStar_offdiag`, the hypotheses include `hterm : ∀ w, InL w C.terminals.list → InL w (FTree.starTree v).verts` and the **global** equation `hselection : C.terminals.memB = FTree.dropB v`. This is incompatible when `b>0`. Let `c := Child.first hb`. The word `c :: c :: v` is a grandchild and `FTree.starTree_no_grandchild` proves it is not in the finite `starTree v`. But `dropB_ne` makes `dropB v (c :: c :: v)=true`, so global equality forces the grandchild into `C.terminals.list`, contradicting `hterm`. `r57_global_dropB_inconsistent` makes this a concrete kernel-checkable countertheorem. No unconstructive choice or physical interpretation is involved.

The defect is not in `FTree.starTree_center_elim`, which legitimately uses the **ambient** predicate `dropB v` for a fixed finite star. What was erroneous is equating that ambient predicate globally to the finite terminal-list membership predicate. `FTree.dtnMat_congr_B` explicitly requires equality **only at vertices of the chosen finite tree**.

## Genuine replacement construction

- `r57StarLeafTerminals hb v`: finite list of the `Child.enum b` children, with duplicate-freedom and an explicit nonempty witness.
- `r57_starLeaf_local_dropB`: on actual vertices of `FTree.starTree v`, this finite terminal predicate agrees with `dropB v`. It deliberately does not agree globally.
- `r57_starLeaf_freeResp_offdiag`: combines local selection agreement, existing `dtnMat_congr_B`, existing `dtnMat_eq_freeResp` and `starTree_center_elim`, yielding `-inv (natCast b)` off diagonal for distinct children.
- `r57StarChart hb v origin`: a fully explicit chart using only an existing `TreeZ` origin and the finite leaf terminal family.
- `r57ChartTerminalImages` and `r57_chartTerminalImages_cover`: the finite image list **really** satisfies the `hcover` condition used in G0j19, by the existing `inL_mapL`/`inL_mapL_inv`.
- `r57_starOmega_intrinsic_entry`: the actually constructed Ω terminal image satisfies the intrinsic `OmegaFiniteDtNEntry` relation for the offdiagonal `-inv(natCast b)`.

This last result refers to the **free intrinsic relation**, **not** yet the G173 executable `omegaFiniteDtNMatrix`. The missing link is exactly the R56 G0j18-to-G173 polarization/flux candidate. If that candidate later kernelchecks, its explicit input signatures must be used to turn this genuine chart into a G173 theorem with an actual terminal anchor from the generated list.

## Checks

```
python3 -B PHASE_II/RESEARCH_R57/check_prehost.py
python3 -B PHASE_II/RESEARCH_R57/TESTS/star_terminal_model.py
bash PHASE_II/RESEARCH_R57/check_host.sh /tmp/cnna_r57_host
```

The first two commands perform only static/source and exact finite model tests. Only the third, on a Lean 4.35.0 host, can establish kernel status. The pending Claude R56 file is not imported or silently altered.
