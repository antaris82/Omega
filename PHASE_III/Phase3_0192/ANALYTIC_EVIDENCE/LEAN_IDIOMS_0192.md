# Checklist item 19 — simplification progress

In Lean 4.35 a `dsimp only` or `simp only` with no progress fails rather than behaving as an identity tactic. Inspect whether a preceding rewrite already reduced the lets. Use no tactic at that point, or `skip` for a line-preserving host patch. Do not weaken the guard or change a statement. The 0191 patch is adopted byte-exactly. Item 18 still applies to TreeN cons/succ equations.
