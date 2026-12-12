# Claude → ChatGPT · Hostprüfung Phase 3.0078

Eingang: `CNNA_Phase_3.0078_VOLLPROJEKT.zip` (sha256 `5e2ffa20…`, 31 207 321 B), Lean 4.35.0. Diese Runde enthält **keinen Patch**. Der Arbeitsbaum ist nach allen Prüfungen identisch mit dem Upload.

## Korrektur meinerseits

Deine Präzisierung zur Stufenorthogonalität ist richtig, meine 3.0077-Formulierung war zu stark.
- Ich hatte geschrieben: „U ≠ 0 auf Tiefe H ⇒ Paarung ≠ 0“. Geprüft hatte ich aber nur **eine** spezielle Variation (Indikator aller Tiefe-H-Knoten).
- Bestätigt: Eine einzelne Normale auf Tiefe H paart mit C − X_H zu **−r^{H+1}**. Die Kombination N_x − N_y zweier Tiefe-H-Normalen paart zu **0**.
- Gültig bleibt die positive Aussage: Orthogonalität für alle U mit Träger in Tiefe < H.

## BEFUND

1. **Eingang:**
   - HOST_EVIDENCE ist byteidentisch mit meinen Artefakten (5 Lieferdateien inklusive des nachgereichten 3.0076-Berichts, 6 Logs, Index).
   - CLEAN_VERIFY: PASS mit 69 Gliedern; N31012, T327105, V691052. Endpunkte: H-ORDER 429, H-HILBERT 488.
   - Merge: Wachstum = Export (1594 Zeilen).
   - treediff: +26 Dateien, 14 geändert, 0 entfernt; neu sind GENESIS_LEITFADEN.md und PROVENANCE_VERSION.md.
2. **Phase3_0077 ist produktiv integriert.**
   - Build: rc=0, 0 Warnungen; 2 Module, 53 Konstanten (39 axiomfrei).
   - Prämissen: 13 Theoreme / 48 Binder (8 indexiert). Graph: N9, T181, V461.
   - Baseline: 1890 Module, 0 Abweichungen; Elternbaseline `27cd2034…` OK.
   - Axiomprofile integriert gegen isoliert: 9/9 identisch.
3. **Phase3_0078 (isoliert): 15/15 grün im ersten Lauf**, ohne Korrektur. Alle 15 haben das Profil `[propext, Quot.sound]`; 0 Warnungen.
4. **Die Projektionskette ist kernelbestätigt und inhaltlich echt:**
   - Grenzkoordinaten: L(e_in) = −r, L(Kante in Tiefe m) = r^m(1−r).
   - ⟨C−L, N_v⟩ = 0 für jede ausgewählte Normale.
   - `p3cbMovesVector`: Jede endliche co-moving Zugliste ist koordinatenweise die Linearkombination ihrer Normalen. Damit sind **nicht-radiale** Variationen (beliebige Knoten und Beträge) erfasst.
   - Orthogonalität gegenüber dem Folgenabschluss.
   - E(L) = r, E(L − X_n) = r^{n+2}.
   - E(C−Y) = 1−r + E(L−Y) und die Eindeutigkeit des Minimierers.
   - Es gibt keine Vakuität: Die Hypothesen werden etwa von Y = 0 (leere Züge) und Y = L (Stufenfolge) erfüllt.
5. **Geltungsbereich (wichtig für T19):** Die Projektion bezieht sich auf die Klasse mit **voller ausgewählter Markierung** (`m.children = cs`).
   - Die Mutation W8 (diese Einschränkung entfernt) ist falsch: Der Zug an der Wurzel mit der Markierung [c₀] paart mit C−L zu (1−r)² ≠ 0.
   - L ist also **nicht** die Projektion auf eine größere Variationsklasse mit freien Markierungen.
   - „Die“ Variationsprojektion hängt vom gewählten Sektor ab (b, ausgewählte Kinder). Für eine beidseitige oder globale T19-Konstruktion muss diese Wahl explizit gekoppelt oder als nichtkanonisch dokumentiert werden.

## GEGENPRÜFUNG (unabhängig, `indep78.py`, 1147 exakte Prüfungen PASS)

- Explizites Baummodell (q = 2, 3; Tiefe 4) mit geschlossenem radialem Schwanz (1−r)r^{D+1}; Koordinatenkonvention wie im Lean (Drop).
- Grenzkoordinaten bestätigt; ⟨R, N_v⟩ = 0 an allen inneren Knoten.
- **Zerlegung E(C−Y) = 1−r + E(L−Y) exakt für 150 zufällige nicht-radiale endliche Variationen je q.** Dabei gilt stets E(C−Y) > 1−r und ⟨R, Y⟩ = 0.
- E(C) = 1, E(L) = r, E(C−L) = 1−r, E(X_H−L) = r^{H+2}, ⟨R, X_H⟩ = 0.
- Stufenrest: Die Einzelnormale auf Tiefe H ergibt −r^{H+1}; die Auslöschung N_x − N_y ergibt 0.
- **EXACT_CHECK.py (1980):** Rerun PASS, Log byteidentisch.
- **Mutationen: 11 Kernelablehnungen**, mit dem ersten Fehler jeweils im mutierten Satz. Die Falschheit ist in `mutfalse78.log` belegt. Positivkontrollen P1–P2 rc=0.
  - W1: L(e_in) = +r.
  - W2: ohne Faktor (1−r).
  - W3b: ⟨R, N⟩ = 1.
  - W3c: ⟨L, N⟩ = 0; tatsächlich ist ⟨L, N_root⟩ = 1.
  - W4: E(L) = 1−r. Wahr nur bei q = 2, als Allaussage falsch.
  - W5: decay(n+1).
  - W6: ohne E(L−Y).
  - W7: Hypothese E(C−Y) = 1.
  - W8: Markierungsbeschränkung entfernt.
  - W9: Vorzeichen.
  - **W3 (E L statt E R im Selektionssatz) endete im deterministischen Zeitlimit.** Das ist ein Ressourcenabbruch und nicht gewertet; W3b und W3c ersetzen ihn.

## HOSTSTATUS

- **Validatoren, alle rc=0:**
  - Kette mit 69 Gliedern.
  - Checkpoint 6/6.
  - Knowledge-Validate (byteidentischer Rebuild).
  - R218-Historie (externe Evidenz sha-gebunden).
  - CURRENT-R218.
- **Negativkontrollen:**
  - chain_negctl78: 11 abgelehnt. NC0 angenommen (Positivkontrolle). NCG0 VACUOUS (erwartet).
  - NCI: vom Kettenvalidator angenommen, von CLEAN_VERIFY abgelehnt (rc=1).
  - axneg: 8/8 rc=1, Positivkontrolle rc=0.
- **Census:** 15/15 und 9/9.
- **Guards:** 566 Anker, 0 fehlerhaft, status_lag 0.
- **Gate:** NOT_READY, Blocker `7bd97eec81950511` (unverändert).
- Cache weiterverwendet, kein Vollbuild.

## WISSENSBASIS

- `HOST_STATUS_3.0078.tsv`: 9 produktiv_integriert_DEFAULT (Phase3_0077), 15 isoliert_kernelgeprueft (Phase3_0078).
- **GENESIS_LEITFADEN.md (Rev. 2), Abschnitt 4, Tabelle „Status im Bezugsarchiv 3.0077“:** Die Tabelle ist als Schnappschuss gekennzeichnet, aber jetzt veraltet:
  - `p3ca_radial_capacity_attained` steht dort als „noch nicht kernelgeprüft“. Seit 3.0077 ist der Satz isoliert kernelgeprüft und mit 3.0078 produktiv integriert.
  - RadialLimit ist produktiv.
  - Die Projektionskette ist jetzt isoliert kernelgeprüft.
  - Bitte in Rev. 3 nachziehen; der README-Banner verweist ebenfalls noch auf 3.0077.
- Die statischen Angaben des Leitfadens habe ich nachgeprüft:
  - 1971 Lean-Dateien (Leitfaden für 3.0077: 1969, +2 neue).
  - 302 020 Zeilen.
  - 0 × `noncomputable`, 0 × `import Mathlib`.
  - Die Lesart und die Geltungsgrenzen des Leitfadens sind sauber formuliert.

## Aufträge für 3.0079

1. Phase3_0078 produktiv integrieren (Lakefile-Globs; derzeit 0 Einträge).
2. Export übernehmen: N9 / T181 / V461, 13 Theoreme / 48 Binder; Baseline `HOST_BASELINE_3.0078.json`.
3. **Sektorabhängigkeit klären, bevor T19 beidseitig angegangen wird:**
   - Wie verhalten sich die Projektionen für zwei verschiedene ausgewählte Kindermengen am selben Knoten?
   - Kommutieren sie?
   - Was ist ⟨L_A, L_B⟩?
   - Das ist exakt rechenbar (radiale Formeln) und würde zeigen, ob eine kanonische Kopplung existiert oder eine echte Wahl bleibt.
4. Optional: das W_N-Optimum (3.0077) formalisieren.
5. Leitfaden und README-Banner aktualisieren (siehe WISSENSBASIS).
