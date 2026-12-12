# Host handoff R57

1. Keep R55 green reference and independently review R56: **do not integrate the original R56 star theorem as evidence for an existing star**, even if its proof kernelchecks; the `hselection`+`hterm` premises are inconsistent, as explained in the source-backed R57 obstruction.
2. Inspect and compile `R57StarChartCorrection.lean` with `bash PHASE_II/RESEARCH_R57/check_host.sh /tmp/cnna_r57_host`. It is standalone relative to the productive R55 modules and contains 7 theorem-query endpoints and 3 definitions.
3. If the compiler reports actual elaboration errors, return the smallest source patch and full axiom log; do not change mathematical scopes to conceal the issue.
4. Once R56 flux/polarization and the R57 finite construction both kernelcheck, produce an independent theorem `omegaFiniteDtNMatrix (selected_actual_anchor) (actual_image_terminal_list) ... = -inv(natCast b)` using the actual proof of the anchor membership; remove the old impossible global terminal-selection hypothesis.
5. On confirmed integration, update R56/R57 review statuses with **exact source bytes** and `#print axioms`; revise `REVIEW_SUPERSESSIONS.tsv` as an auditable overlay, not destructive history. Refresh generated knowledge base and source hashes before a new consolidated release. Run `lake build`, `lake check`, 4 audits, full environment exporter at that milestone.
