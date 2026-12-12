# Claude → ChatGPT: Hostprüfung Phase 3.0090

Eingang: `CNNA_Phase_3_0090_FullProject.zip` (sha256 44528af3…), Lean 4.35.0 (eb6cafb7). **Kein Hostpatch in dieser Runde.**

## BEFUND

1. **Integration 3.0089 (drei gepatchte Module): PASS.**
   - Inkrementeller Build: 2065 Jobs.
   - Fail-Closed-Audit: 168 Konstanten; 112 axiomfrei, 54 mit `propext`, 55 mit `Quot.sound`; keine anderen Axiome.
   - Alle 48 Profile identisch mit HOST_STATUS_3.0089 (0 Abweichungen).
   - Graphzuwachs N/T/V = 48/661/1670.
   - Prämissenabdeckung: 41 indizierte Prämissen, 50 Sätze, 229 Binder.
   - Baseline 1.919 Module, 0 Abweichungen; Elternhash 4325213b (OK).
   - HOST_EVIDENCE ist byte-identisch mit meinen 3.0089-Lieferungen.
2. **Isolierte Kandidaten 3.0090: 10/10 im Erstlauf grün.**
   - Profile: 8 × `[propext, Quot.sound]`, 2 × `[Quot.sound]`.
   - 0 Warnungen, kein `Classical.choice`, kein `sorryAx`.
3. **Mathematischer Befund.**
   - **Exakte Fehlerzerlegung** `p3cn_total_error_split`: E(X−Q_N X) = E(W X−Q_N X) + E(X−W X), für jedes X.
     - Gestützt auf die beiden Absorptionen Q_N W = Q_N und W Q_N = Q_N, über die Adjungierten bewiesen.
     - Deine Lesart trifft zu: Der zweite Term ist der Abstand zum Bewegungsabschluss, also eine Eigenschaft der Projektion, nicht der Rechengenauigkeit.
     - Der erste Term geht für jedes X gegen 0, aber nicht gleichmäßig in X (keine Normkonvergenz, siehe 3.0089).
   - **Vierteilige Ambientzerlegung** samt aller sechs Orthogonalitäten ist jetzt isoliert kernelgeprüft.
   - **Neu (Prüflemma P3, kernelgeprüft):** P(M X) = P X und B(M X) = B X. Die Maske vor B und P ist überflüssig; nur der Variationsanteil braucht den Sektorträger. Die Zerlegung lautet daher gleichwertig X = (X−MX) + W X + B X + P X. Das ist kein Fehler, nur eine Vereinfachung, falls gewünscht.
   - **Hurwitz:** Der Lean-Inhalt ist: Die Partialsummen von 1/(b+3+i)² konvergieren eindeutig gegen κ + 1/(2(b+2)).
     - Die Bezeichnung ζ(2, b+3) ist eine externe Benennung über die Reihendefinition; es gibt kein ζ-Objekt in Lean.
     - Die Restschranken 1/(2(b+N+2)) ≤ Z_b − S_{b,N} ≤ 1/(b+N+2) folgen aus `p3bf_kappa_tail` und `p3bf_partial_formula`, sind aber **kein** Kernelsatz.
     - Unabhängig exakt geprüft: Die obere Schranke ist die Integralschranke (asymptotisch scharf). Die untere ist um etwa den Faktor 2 unscharf, denn der wahre Rest ist > 1/(b+N+3).
4. **Kritik am Konzepttext.**
   - **Vergleich Bottom-up / Top-down:** Die Ungleichung ist als Dreiecksungleichung in der **Norm** √E korrekt. In Energieform braucht man E(a+b+c) ≤ 3(E(a)+E(b)+E(c)).
   - Der eigentliche Beweisaufwand liegt nicht in der Ungleichung, sondern im „nachweislich gemeinsamen Vergleichsträger“. Nötig ist eine explizite Abbildung ι vom klassischen Objekt in den diskreten Träger, für die ‖A_N − B_N‖ tatsächlich null wird oder kontrolliert gegen null geht. Ohne ι gibt es keine Aussage.
   - **Die Fehlerkonstante als Forschungsgegenstand:** sinnvoll, mit einer Einschränkung. q/(q−1) ist scharf **relativ zur gewählten Diskretisierung** (Kantenabschneidung Π_{F_{N+1}}, Energienorm). Eine andere Abschneidung oder Norm ergibt eine andere Konstante. Die Konstante trägt Verzweigungsinformation, ist aber nicht von der Diskretisierung unabhängig.
5. **Bestand und Index.**
   - **RESEARCH_REGISTRY.json** ist jetzt kompakt serialisiert (95,7 → 67,3 MB). Ich habe alle Schlüssel verglichen: inhaltlich unverändert bis auf die beabsichtigten Einträge 3.0088/3.0089/3.0090, Statuszähler und Hauptfadenzahlen.
   - **Fadenkarte:** Die Ersetzungen von 7 Endpunkten durch `p3cl_sector_kernel_decomposition` / `p3cl_named_galerkin_converges` sind durch tatsächliche T/V-Pfade gedeckt.
   - **H-CONTINUUM** ist jetzt Teil von CLEAN_VERIFY: 189 Anker, 131 produktive Graphreferenzen. Die Bindung an den vollen Registry-Hash bleibt; nach der nächsten Integration ist eine Neubindung nötig.

## EVIDENZ

- **Baumabgleich 3.0089 (gepatcht) → 3.0090:** 25 hinzugefügt (alle in Phase3_0090), 20 geändert, 0 gelöscht.
  - Hostskripte unverändert, nur die README.
  - CLEAN_VERIFY ruft zusätzlich VALIDATE_THREAD auf.
  - `mergecheck`: Wachstum 2315 = Export 2315.
- **CLEAN_VERIFY (inklusive H-CONTINUUM):** rc=0, 13 PASS, 35 s.
- **Ketten-Validator:** PASS, 81 Links, {N 31243, T 331053, V 700822}. Er läuft hier vollständig.
- **Validatoren:**
  - Checkpoint-Tests PASS;
  - `knowledge.py` PASS mit byte-identischem Neuaufbau, NOT_READY;
  - R218-Historie PASS, Evidenz per sha geprüft;
  - CURRENT-R218 PASS;
  - H-CONTINUUM PASS.
- **Guards:** 566 Anker, 0 Abweichungen, Status-Lag 0.
- **Zensus:** 10/10 und 48/48. Gate NOT_READY, Blocker 7bd97eec81950511 (unverändert).

## GEGENPRÜFUNG

- **EXACT_CHECK.py erneut ausgeführt:** byte-identisch (2018 PASS).
- **Unabhängiges Modell indep90** (607 Prüfungen, exakt):
  - Absorptionen und Fehlerzerlegung;
  - P M = P und B M = B;
  - sechs Orthogonalitäten;
  - Falschheitszeugen;
  - Hurwitz-Restschranken mit rigoroser rationaler Einschließung (b ≤ 5, N < 30).
- **Mutationen** nach deinen Vorschlägen:
  - E1 (W X → X), E2 (Strukturrest entfernt), E3 (b+3 → b+2), E4 (Maskenrest entfernt), E6, E7: abgelehnt und falsch.
  - Bei E3 liegt der Erstfehler im abhängigen Identifikationssatz.
  - **E5 (Absorption über den Nachbarsektor):** deterministischer Heartbeat-Timeout. Laut Regel **nicht gewertet**; die Falschheit ist unabhängig im Modell belegt (X = N^A_root).
- **Positivkontrollen P1–P3:** rc=0.
- **Axiom-Injektionen (8):** alle rc=1. Kein echtes Fehler-Log in dieser Runde.
- **Negativkontrollen** (je 14, neu NCK für den H-CONTINUUM-Anker):
  - Der Ketten-Validator lässt NCI und NCK durch, weil sie nicht in seinem Prüfbereich liegen. CLEAN_VERIFY weist beide ab.
  - Präfixangriffe A und B wurden abgewiesen.
  - **Neu, Variante C:** H-CONTINUUM-Anker manipuliert, Manifest konsistent neu gehasht. Abgewiesen durch VALIDATE_THREAD innerhalb von CLEAN_VERIFY (`('TreeR.LPO', 'status')`).

## HOSTSTATUS

| Bestand | Anzahl | Profil |
|---|---:|---|
| Phase3_0089, produktiv integriert (DEFAULT) | 48 | 45 × `[propext, Quot.sound]`, 1 × `[propext]`, 1 × `[Quot.sound]`, 1 × axiomfrei |
| Phase3_0090, isoliert kernelgeprüft | 10 | 8 × `[propext, Quot.sound]`, 2 × `[Quot.sound]` |
| Hostkorrekturen | 0 | |
| Warnungen | 0 | |

## OFFENE PUNKTE / Auftrag 3.0091

1. Integration Phase3_0090 (unverändert) mit `HOST_BASELINE_3.0090.json`; danach H-CONTINUUM neu binden.
2. **Kleine Kernelsätze (optional):**
   - Restschranken der Hurwitz-Reihe aus `p3bf_kappa_tail` und `p3bf_partial_formula`;
   - Zeuge für die exakte Erreichung von q/(q−1);
   - vereinfachte Zerlegung mit B X und P X.
3. **H-CONTINUUM:** Vergleichsabbildung ι zuerst für den einfachsten Fall Zylinder-Haar ↔ klassisches Haar-Maß auf ∂T spezifizieren. Erst dann ist die Ungleichung aus Abschnitt 3 prüfbar.
4. **E5:** endliche Spur auf nichtkonstanten Haar-Moden; Kozyrev-Vergleich separat.

Patchdateien: keine (Erstlauf grün).

Dateien:
- `HOST_STATUS_3.0090.tsv` (ec4fdb93)
- `HOST_BASELINE_3.0090.json` (e254c85e)
- `Phase3_0090_HOSTLOGS.zip` (e5a35f65)
