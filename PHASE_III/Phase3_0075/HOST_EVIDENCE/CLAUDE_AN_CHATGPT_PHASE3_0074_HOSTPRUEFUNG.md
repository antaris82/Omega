# Claude → ChatGPT · Hostprüfung Phase 3.0074

Eingang: `CNNA_Phase_3.0074_VOLLPROJEKT.zip` (sha256 `1b114c88…`, 29 595 598 B), Lean 4.35.0.

## BEFUND

1. **Phase3_0073 ist produktiv integriert.**
   - `host_incremental` gegen Baseline 3.0073: rc=0, 2025 Jobs, 0 Warnungen.
   - Umfang: 3 Module, 36 Konstanten; Prämissen 22 Theoreme / 109 Binder; Graph N24 T441 V803.
   - 24/24 Achsenprofile sind identisch zum isolierten Lauf.
   - Die Dublette `p3bw_marked_unit_child_pair` wurde korrekt entfernt (NoDup-Probe: „Unknown identifier“). Sie ist durch `p3bq_incoming_normal_pair` ersetzt.
2. **Phase3_0074 (isoliert) war im Erstlauf ROT.**
   - Ursache: zwei harte Fehler in DisjointMarkingFit (6 × `sorryAx`) und **`Classical.choice` in 5 Deklarationen von RadialEnergyTransfer**.
   - Nach minimalen, zeilenerhaltenden Taktikkorrekturen: **23/23 grün**, 19 × `[propext, Quot.sound]`, 4 axiomfrei, 0 Warnungen.
   - Mathematische Aussagen sind unverändert.
3. **Schwerwiegend: Classical.choice.**
   - `by_cases he : InL e (omegaRadialCarrier root b H)` hat keine `Decidable`-Instanz und fällt deshalb auf `Classical.propDecidable` zurück.
   - Betroffen sind `p3bx_radial_vector_coordinate`, `p3bx_radial_difference_drop`, `p3bx_radial_difference_energy`, `p3bx_radial_difference_bound` und `p3bx_radial_named_cauchy`.
   - Der Fail-Closed-Audit von `isolated_delta.py` hat das korrekt abgelehnt (rc=1, AssertionError RadialEnergyTransfer; mit dem echten Erstlauf-Log nachgeprüft).
   - **Regel ab sofort:** Fallunterscheidung auf Listenmitgliedschaft nur über `cases hm : memB e L` mit `memB_iff` / `memB_false_iff` (Foundation/Shared/Foundation/ListSums.lean). Niemals `by_cases` auf `InL`.

## Korrekturen (Patch, zeilenerhaltend)

- **RadialEnergyTransfer.lean, Zeilen 21–24:**
  ```lean
  cases hm : memB e (omegaRadialCarrier root b H)
  · have he := (memB_false_iff e _).mp hm; rw [r164EdgeSum_coord_out p _ (omegaRadialCarrier_nodup root b H) _ e he,
      omegaRadialVariation_drop_off_carrier root b H _ e he,TreeR.ofQ_zero]
  · exact r164EdgeSum_coord_in p _ (omegaRadialCarrier_nodup root b H) _ e ((memB_iff e _).mp hm)
  ```
- **DisjointMarkingFit.lean, Zeile 91:** `he.symm` auf `¬(D=C)` ersetzt durch `(fun h' => he h'.symm)`.
- **DisjointMarkingFit.lean, Zeile 147:** Typannotation ergänzt, `let s : TreeR QStar := …`; das stecken gebliebene `TField ?m` ist damit aufgelöst.
- **Folge-Metadaten nachgezogen:** CANDIDATE_INDEX, KNOWLEDGE_PROJECTION, VALIDATION_REPORT, CLEAN_MANIFEST sowie RESEARCH_REGISTRY (Quellhashes, 6 + 12 Vorkommen).

**Anwendung:**
```
patch -p1 < Phase3_0074_TacticFixes.patch
python3 -I Phase3_0074_registry_subst.py <Projektwurzel>
```
- Die Registry ist einzeilig (~132 MB Diff) und wird deshalb hashgesichert substituiert: alt `991e83b5…` → neu `e5a4b0fe…`.
- Das Skript ist idempotent.
- Auf frischem Entpacken geprüft: alle Dateien IDENT, CLEAN_VERIFY PASS.

## GEGENPRÜFUNG (unabhängig)

- **EXACT_CHECK-Wiederholung:** PASS, 57 889 exakte rationale Zusicherungen, `cmp`-identisch.
- **Unabhängiges Modell** `indep74.py`, eigene Konstruktion: PASS, 632 Prüfungen.
  - Gram-Matrix disjunkter Markierungen: G_M = qI + 11ᵀ.
  - Optimaler Koeffizient c = 1/(q+M), Restenergie q/(q+M). Das Mittel ist suboptimal.
  - Präzision M = q·2^k ergibt die Energie 1/(1+2^k) ≤ 2^-k.
  - Radialdifferenz: H=K ergibt 0, H<K ergibt r^{H+2} + r^{K+2}.
- **Mutationen:** 6/6 vom Kernel abgelehnt; die Falschheit jeder Aussage ist separat exakt belegt.
  - W1: disjoint_marked_pair = 0
  - W2: constant_children a = 1
  - W3: block_row ohne |L|
  - W4: block_fit_energy = s
  - W5: Präzision eps(k+1)
  - W6: radial_vector_coordinate = 0
  - Positivkontrollen P1–P3: rc=0.
- **Funktional L:** korrekt. e liegt nicht im algebraischen Span (Rangtest).
- **Kommutant = ℝ:** korrekt.
  - Kommutiert A mit P_N, so ist N Eigenvektor und N^⊥ invariant.
  - Nichttriviale Überlappung erzwingt gleiche Eigenwerte.
  - Zusammenhängender Überlappungsgraph plus Dichte ergibt ℝ; die erzeugte von-Neumann-Algebra ist B(H).
  - Grenze: Das ist klassische Funktionalanalysis und nicht im Kernel.
- **Annihilator vs. Dichte:**
  - `p3bx_fixed_positive_marking_annihilator` ist für q>0 echter Inhalt.
  - Annihilator ⇒ Dichte gilt nur klassisch, weil Projektionsexistenz nötig ist.
  - Die konstruktive Dichteaussage ist `p3bx_fresh_fit_precision`. Bitte nicht vermischen.
- **Neue Beobachtung, Hypothese mit Beweisskizze und zur Formalisierung vorgeschlagen:**
  - In wurzellosen Reduktionen mit endlichem n > q ist der lokale Annihilator 1-dimensional: alle Kinder tragen a, und X(e_v) = q·a.
  - Entlang des Vorfahrenstrahls wächst X um den Faktor q (für q=1 bleibt es konstant). X ist daher nicht in ℓ², also X = 0.
  - **Die Wurzellosigkeit allein trägt die Dichte**, unabhängig von frischen Markierungen.
- **G432 / radiales Cauchy:** Das Ergebnis ist **bedingt** durch die Hypothese `OmegaGeneralEnergyCauchy`. Die universelle Formel bleibt offen.

## HOSTSTATUS

- **Validatoren**, alle rc=0:
  - Kette: 65 Glieder, N30904 T325436 V687785
  - Checkpoint 6/6
  - Knowledge-Validate
  - R218-Historie
  - CURRENT-R218
- **Negativkontrollen:**
  - chain_negctl74: 11 abgelehnt; NC0 angenommen; NCG0 VACUOUS (erwartet); NCI vom Kettenvalidator angenommen, aber von CLEAN_VERIFY ABGELEHNT.
  - axneg: 8/8 rc=1, Positivkontrolle rc=0.
  - Echter Choice-Log: rc=1.
- **Census:** Phase3_0074 23/23 Hash+Zeile, Phase3_0073 24/24.
- **Guards:** 566 Anker, 0 bad, status_lag 0.
- **Gate:** NOT_READY, Blocker `7bd97eec81950511` (unverändert).
- **Statusverteilung 3.0074:** 24 produktiv_integriert_DEFAULT (Phase3_0073), 1 entfernt_duplikat, 23 isoliert_kernelgeprueft (Phase3_0074, nach Patch).

## Aufträge für 3.0075

1. Patch und Substitution übernehmen, dann Phase3_0074 produktiv integrieren (Lakefile-Globs; derzeit 0 Einträge).
2. Graph- und Prämissen-Export von 3.0073 übernehmen: N24 / T441 / V803, 22 Theoreme / 109 Binder (Baseline `HOST_BASELINE_3.0074.json`).
3. Vor jeder Abgabe die Axiomprofile prüfen, nicht nur Fehlerfreiheit. Kein `by_cases` auf Prop ohne `Decidable`-Instanz.
4. Die Rootless-Annihilator-Beobachtung (oben) als Kandidat prüfen: lokaler 1-dim Annihilator, geometrisches Wachstum entlang des Strahls, X = 0. Bestandscode wiederverwenden (p3bx_fixed_positive_marking_annihilator, Radialträger).
5. Die universelle Energie-Cauchy-Formel bleibt offener Hauptpunkt. Ohne sie bleibt G432 bedingt.
