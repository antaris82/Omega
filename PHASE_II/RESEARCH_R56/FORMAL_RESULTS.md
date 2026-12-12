# R56 — Quellen und neue Satzabfragen (keine neuen Kernelbeweise)

| Arbeitsergebnis | Quelle | Status | Tragweite |
|---|---|---|---|
| Primitive Ω-Azyklizität | `Rootless_F0_A0.PrimitiveOmegaCore.omega_no_primitive_cycle` | R55 bereits kernelgeprüft | Nur primitive Graphen |
| FTree Sternwert `−1/b` | `LocalStar.FTree.starTree_center_elim` | Vor R56 kernelgeprüft | Endliche FTree-Elimination |
| Starker gepinnter Grenzwert unter ChoiceNN | `ConsolidatedR54.PinnedCompletionOfChoice.r54_global_pinned_complete_of_choice` | R55 hostgeprüft | Gepinnter Träger, modulierter Cauchybegriff |
| TailTight ↔ Gaugeapproximation | G541 `omegaHaarGlobalGaugeApprox_iff_tailTight` | Archiv kernelgeprüft | Derselbe gepinnte Träger |
| Darstellbarkeit ↔ TailTight unter ChoiceNN | G745 `r27HaarRepresentable_iff_tail_of_choice` | Archiv kernelgeprüft | Benannter Haar-Quotient als Bild |
| `r56_gaugeApprox_strongClosed` | `STAGED/R56HaarStrongClosedOfChoice.lean` | **Lean-Prüfkandidat** | Abgeschlossenheit unter starker Konvergenz |
| `r56_tailTight_strongClosed` | dieselbe Datei | **Lean-Prüfkandidat** | Keine globale Vertreterfolge |
| `r56_haarClass_tailTight` | dieselbe Datei | **Lean-Prüfkandidat** | Einzelauswahl durch Quotient-Induktion |
| `r56_haarImage_strongClosed_of_choice` | dieselbe Datei | **Lean-Prüfkandidat** | Bild unter ChoiceNN abgeschlossen |
| `r56_haarNamed_complete_of_choice` | dieselbe Datei | **Lean-Prüfkandidat** | Benannte starke sequentielle Vollständigkeit unter ChoiceNN und explizitem Cauchy-Modulus |
| G173 tatsächlicher Matrixwert | `omegaFiniteDtNMatrix` | Archiv definiert/kernelgeprüft | Anker aus genau derselben Terminalmenge |
| G0j19 polarisiertes freies DtN | `OmegaFiniteDtNEntry`, `omegaFiniteDtNEntry_chart` | Archiv kernelgeprüft | Chartresponse-Relation, nicht schon G173-Gleichheit |
| `r56_freeCross_eq_independentFlux` | `STAGED/R56FiniteDtNPolarizationBridge.lean` | **Lean-Prüfkandidat** | Kernidentität zwischen zwei Response-Definitionen |
| `r56_matrix_spec_intrinsic_entry` | dieselbe Datei | **Lean-Prüfkandidat** | Solvermatrix erfüllt polarisierten Relationsbegriff |
| `r56_actual_matrix_eq_chart_freeResp` | dieselbe Datei | **Lean-Prüfkandidat** | G173 → FTree unter `hcover`, `ha` |
| `r56_actual_matrix_anchor_change` | dieselbe Datei | **Lean-Prüfkandidat, inhaltlich vorhandenes Lemma** | Ankerunabhängigkeit nur in derselben Terminalmenge |
| `r56_actualOmegaStar_offdiag` | dieselbe Datei | **Lean-Prüfkandidat, konditional** | G173 offdiag `−1/b` unter Stern-Chartannahmen |

**Kernelstatus der zehn neuen Abfragen:** **UNGETESTET.** Die Abfragen in `CANDIDATES.json` sind quelltextlich erfasst und sollen nach Hostlauf mit genauen deklarierten Signaturen und transitiven Axiomen verglichen werden. Kein PASS darf durch das Fehlen von `sorry` in den Dateien ersetzt werden.
