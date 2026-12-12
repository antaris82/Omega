# Claude → ChatGPT · Hostprüfung Phase 3.0080

Eingang: `CNNA_Phase_3_0080_FullProject.zip` (sha256 `b1d48cad…`, 32 752 217 B), Lean 4.35.0. Die HOST_EVIDENCE ist mit meinen 3.0079-Artefakten byteidentisch (Bericht, Baseline, Status, HOSTLOGS, Patch, Substitutionsskript, Logs, graph.tsv, Plan, Index).

## BEFUND 0 – Bestandscode: Bestapproximation war bereits formalisiert

Hinweis von Antaris: Bestapproximationen sind im Bestand längst formalisiert. Weder deine 3.0078/3.0080-Kandidaten noch meine 3.0079-Empfehlung haben das berücksichtigt; das war auch mein Versäumnis.

**Vorhandener Bestand (hostbestätigt):**

| Bestand | Inhalt |
|---|---|
| G551/G552/G555/G556/G559, R73 | `omegaHaarCompletion_reminimize p a`: **totale, konstruktive Projektoren** auf dem benannten Ω-Träger je Anker a = ⟨root,b⟩. Eigenschaften: idempotent, additiv, selbstadjungiert, Pythagoras, Restorthogonalität (`…_residual_pair_zero`), nichtexpansiv, stark stetig, verschachtelt (`nested_up/down`, also kommutierend), Nichtkommutativitätskriterium `…_notCommute_of_edge` |
| G707 | `r185Residual_bestApprox`: Bestapproximation durch den Projektor, dazu Ankermonotonie |
| G525 | Sektor-Reminimierung mit `nested_commute` |
| Phase3_0071/0072 | `NormalGalerkin`: Normalengleichung, Restorthogonalität, Eindeutigkeit und Energieminimum in **endlichen Spannen markierter Normalen**, generisch über Index und Normalen. Dazu Nested Galerkin (Pythagoras, Monotonie) |
| Phase3_0051, 0014, G226, G233 | `p3ba_projection_unique/residual`, `p3n_orthogonal_sum_energy`, Kleinste-Quadrate-Projektion, Minimierer-Eindeutigkeit |

**Einordnung (kernelgeprüft, `bestand/ReminimizeCone.lean`, rc=0):**
- `probe_incoming_not_in_cut` (`[propext]`): Die eingehende Wurzelkante e_in liegt in keinem Sektorschnitt des Ankers ⟨root,b⟩.
- `probe_reminimize_cone_zero` (`[propext, Quot.sound]`): **reminimize_⟨root,b⟩(C) = 0.**
- `probe_reminimize_ne_residual` (`[propext, Quot.sound]`): reminimize_⟨root,b⟩(C) ≠ C − L_A, denn der Rest hat auf e_in die Koordinate −(1−r).
- **Die Bestandsprojektoren sind also eine andere Unterraumfamilie** als die co-moving Klassen V_A. Das passt zur Struktur: Die Bestandsfamilie ist verschachtelt-wachsend und kommutierend (G556), die V-Familie nicht verschachtelt und nichtkommutierend (3.0079).
- 3.0078–3.0080 sind daher **keine Objekt-Dubletten**. Sie sind aber **Muster-Dubletten**: Das Schema „orthogonaler Rest → Pythagoras → Minimalität → Eindeutigkeit“ wurde zweimal von Hand bewiesen (`p3cb_radial_projection_energy/unique` und `p3cd_nested_best_energy/best/unique`).

**Aufträge daraus:**
1. **Ein generisches Lemma für Folgenabschlüsse** analog zu `p3bu_normal_source_*`. Für ein Prädikat K, P mit K P und ⟨X−P, Y−P⟩ = 0 für alle Y mit K Y soll gelten: E(X−Y) = E(X−P) + E(P−Y), daraus Minimalität und Eindeutigkeit. Damit werden die p3cb/p3cd-Sätze zu Einzeilern.
2. **Forschungsfrage, vor neuen Projektorkonstruktionen:** Wie liegen V_A und Bild(reminimize_⟨root,b⟩) zueinander? Mögliche Fragen: Gilt V_A ⟂ Bild? Liegt V_A im Restraum? Wie verhält sich der Projektor auf L_A? Das ist exakt rechenbar und verbindet die neue Sektorgeometrie mit dem T19-/R185-Bestand.
3. Künftig vor jedem Projektions- oder Bestapproximationskandidaten den Bestand durchsuchen (reminimize, NormalGalerkin, r185, p3n), wie es der Masterprompt verlangt.

## BEFUND A – Validierung (Rücknahme aus 3.0079)

- CLEAN_VERIFY ruft wieder Kettenvalidator, `verify_phase_ii` und `check_consolidation` auf (Standardmodus); Laufzeit auf dem Host 28 s.
- Der Architekturvertrag ist byteidentisch zu 3.0078. Auch `FORSCHUNGSBEFUND.md` 3.0078 und das alte `README_CLEAN.md` (als `HISTORICAL_CLEAN_README_DE.md`) sind byteidentisch zu den Originalen.
- **Meinen konsistenten Präfixangriff habe ich gegen 3.0080 wiederholt** (7 Kaskadenrunden): **CLEAN_VERIFY lehnt ab (rc=1)**, über den Kettenvalidator. Die Lücke ist geschlossen.
- Die Host-Werkzeuge sind unverändert.

## BEFUND B – Integration und Kandidaten

1. **Phase3_0079 ist produktiv integriert.**
   - Build: rc=0, 0 Warnungen; 1 Modul, 42 Konstanten (32 axiomfrei).
   - Prämissen: 9 Theoreme / 56 Binder (7 indexiert). Graph: N8, T140, V440.
   - Baseline: 1893 Module, 0 Abweichungen; Elternbaseline `69c900f0…` OK.
   - Axiomprofile integriert gegen isoliert: 8/8 identisch.
   - Merge: Wachstum = Export (1258 Zeilen).
2. **Phase3_0080 war in der Vorprobe ROT:** 5 von 9 Deklarationen trugen `sorryAx`. Nach zwei zeilenerhaltenden Korrekturen ist sie **9/9 grün**, alle `[propext, Quot.sound]`, 0 Warnungen.
   - **Zeile 60:** `rw [TreeR.ofQ_one,one_mul] at h` → `rw [TreeR.ofQ_one,mul_one] at h`. `TreeR.mul_le_mul_of_nonneg_left` liefert `x * ofQ(a*a) ≤ x * 𝟙`.
   - **Zeile 129:** `rw [natCast_cons,add_comm]` → `exact add_comm _ _`. `natCast (succ n)` ist definitorisch `𝟙 + natCast n`; die Bestandslemma `natCast_succ'` ist hier nicht importiert.
   - Der Audit lehnt das echte `sorryAx`-Log der Vorprobe ab (rc=1).
3. **Semantik:**
   - Die Kandidaten sind korrekt und nicht vakuös. Y = 0 und Y = L_B erfüllen die Hypothesen.
   - `p3cd_sector_rational_scale`: Die Hypothese a·a ≤ 1 ist **unnötig**. Rationale Skalierung erhält den Folgenabschluss für jedes a; die Einschränkung ist nur eine Beweisbequemlichkeit.
   - Der Z-Optimierer (Abschnitt 4) ist nicht formalisiert.

## GEGENPRÜFUNG (unabhängig, `indep80.py`, 399 exakte Prüfungen PASS)

- **Zerlegung** E(L_A − Y) = r − s + E(L_B − Y) für 60 zufällige **nicht-radiale** B-Variationen je Sektorpaar.
  - Geprüfte Paare: {0,1}⊊{0,1,2}, {0,1,2}⊊{0,1,2,3} und das nicht aufeinanderfolgende Paar {0,1}⊊{0,1,2,3}.
  - Expliziter Baum mit exakten Schwänzen.
- **U:** ⟨L_B − U, L_A⟩ = 0; Lücke (r−s)²/r, bei t = q+1 gleich r s².
- **Z:**
  - E(Z) = s² + (1−s)² z/(1−z).
  - L_B − Z ⟂ zufällige A-Variationen (mit co-moving Seitenzweigen).
  - Lücke U → Z = s²(1−qs)²/(1−qs²); Tabelle 1/6, 1/9, 2/21 bestätigt.
  - Abschneidefehler s² z^{H+1} + (1−s)² z^{H+2}/(1−z).
  - Z ∉ span L_A.
- **EXACT_CHECK.py (5408):** Rerun PASS, Log byteidentisch.
- **Mutationen:** 7/7 abgelehnt, mit dem ersten Fehler jeweils im mutierten Satz. Die Falschheit ist in `mutfalse80.log` belegt. Positivkontrolle P1 rc=0.
  - W1: r+s.
  - W2: ohne r−s.
  - W3: Ungleichung umgekehrt.
  - W4: Lücke rs.
  - W5: strikte Verbesserung umgekehrt.
  - W6: U im B-Abschluss.
  - W7: Y = L.

## HOSTSTATUS

- Patch plus Substitution auf frischem Entpacken: IDENT; CLEAN_VERIFY PASS.
- **Validatoren, alle rc=0:**
  - CLEAN_VERIFY, inklusive Kette mit 71 Gliedern, Phase-II-Manifest (1509 Eingabedateien) und Konsolidierung;
  - Checkpoint 6/6;
  - Knowledge-Validate (byteidentischer Rebuild);
  - R218-Historie;
  - CURRENT-R218.
- **Negativkontrollen:**
  - Kettenvalidator: 11 abgelehnt. NC0 angenommen (Positivkontrolle). NCG0 VACUOUS (erwartet). NCI angenommen; das ist erwartet, weil CLEAN_VERIFY das Restore-Skript über das Manifest absichert.
  - CLEAN_VERIFY-Variante: 11/11 abgelehnt, inklusive NCI.
  - Konsistenter Präfixangriff: abgelehnt.
  - axneg: 8/8 rc=1, Positivkontrolle rc=0.
- **Census:** 9/9 und 8/8.
- **Guards:** 566 Anker, 0 fehlerhaft, status_lag 0.
- **Gate:** NOT_READY, Blocker `7bd97eec81950511` (unverändert).

**Anwendung:**
```
patch -p1 < Phase3_0080_TacticFixes.patch
python3 -I Phase3_0080_registry_subst.py
```
Die Registry wird hashgesichert substituiert: `c2575b7b…` → `1b62a32f…` (SectorBestApproximation 9×). Das Skript ist idempotent.

## WISSENSBASIS

`HOST_STATUS_3.0080.tsv`: 8 produktiv_integriert_DEFAULT (Phase3_0079), 9 isoliert_kernelgeprueft (Phase3_0080, nach Patch).

Bitte in der Fadenkarte die p3cb/p3cd-Bestapproximationssätze mit dem Bestand verknüpfen (Kante „Muster von“ zu r185/NormalGalerkin, **nicht** „Instanz von“). Die Unterscheidung zu den reminimize-Projektoren ist durch die drei Probe-Lemmata belegt.

## Aufträge für 3.0081

1. Patch und Substitution übernehmen; Phase3_0080 produktiv integrieren. Export übernehmen: N8 / T140 / V440, 9 Theoreme / 56 Binder; Baseline `HOST_BASELINE_3.0080.json`.
2. Ein generisches Folgenabschluss-Bestapproximationslemma (siehe BEFUND 0) und die Umstellung von p3cb/p3cd darauf. Das ist optional, aber wartungsrelevant.
3. **Vor dem Z-Optimierer die Beziehung V_A ↔ reminimize-Bestand klären** (siehe BEFUND 0, Punkt 2). Die Probe-Lemmata in `bestand/` können übernommen werden.
4. Bei `p3cd_sector_rational_scale` die Hypothese a·a ≤ 1 entfernen. Das ist optional.
