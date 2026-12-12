# CNNA 3.0161 — Ω geometry review handoff

Read `REVIEW_REPORT.md` first. The baseline project is untouched. The review folder is deliberately outside the baseline project root; it is not a new numbered production phase. `ComplementInteraction.lean` is a host-verification candidate. `FULL_INTERACTION.py` calculates exact full-tail finite-rank commutator interactions; the Python code is not an independent kernel proof of the native bridge. JSON and CSV files provide reproducible exact scalar results. PNGs show a finite overlap matrix, an interaction-coupling matrix, and lossy embeddings. The 38-element reference bank and its 39-element extension are experiments, not inputs to a claimed physical theory.

## 3.0163 integration note

The reviewed Lean candidate now lives at `../ComplementInteraction.lean`. Original PNG illustrations are not retained in the working project; the analytic scripts regenerate them. The original source reports and scalar data remain historical evidence. `CHECK_COUPLED_FORM.py` is the new exact check for the linked spectral and complement research; it uses the definition-only prefix of `FULL_INTERACTION.py`. Run `python -B CHECK_COUPLED_FORM.py` from this directory. No numeric reproduction is a Lean proof.
