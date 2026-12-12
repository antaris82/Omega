# R57 – Minimal exact mathematical correction

Let a positive arity `b` and a fixed word `v` be given. Write `S_v = {v} ∪ {c::v | c ∈ Child b}` for the actual finite primitive star. `dropB v` is the global Boolean predicate `x ≠ v`. For any `c`, the grandchild `g = c::c::v` is not in `S_v` although `dropB v g = true`. Consequently **no finite terminal family** `B ⊆ S_v` can have `B.memB = dropB v` as a function on all words.

Define the real finite terminal family `B_v = {c::v | c ∈ Child b}`. Its membership equals `dropB v` **on `S_v`**. The existing theorem `FTree.dtnMat_congr_B` states that finite Dirichlet-to-Neumann response depends only on the selection predicate restricted to the vertices of its finite subtree. Thus

\[ \mathrm{freeResp}(B_v)(i::v,j::v) = \mathrm{dtnMat}(S_v,B_v)(i::v,j::v) = \mathrm{dtnMat}(S_v,\mathrm{dropB}(v))(i::v,j::v) = -1/b \quad (i
eq j).\]

The first equality is `dtnMat_eq_freeResp`, the second local congruence, the third existing `starTree_center_elim`. The associated `OmegaFiniteResponseChart` exists by explicitly using `origin : TreeZ` and `B_v`. Its image terminal list satisfies exact membership `hcover` by finite-list map membership. The established intrinsic `OmegaFiniteDtNEntry_chart_exists` then yields the same offdiagonal as a genuinely **represented finite Ω-DtN relation**.

The last, still separately pending, implication is the actual solver-based G173 `omegaFiniteDtNMatrix = omegaFiniteDtNEntry` bridge from R56. It must be proven for the identical terminal list and an anchor belonging to that list, and should not be confused with an arbitrary Ω-global operator or a primitive cycle. For b=1 there are no distinct children and offdiagonal hypotheses are vacuous; a nontrivial effective 3-cycle requires three distinct children.

The mathematical contradiction and repair are based on exact existing Lean declarations; **R57 itself is not yet kernelchecked**.
