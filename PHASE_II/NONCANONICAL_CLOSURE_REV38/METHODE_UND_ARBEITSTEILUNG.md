# Klassifikation der 481 ungeklärten Prämissenköpfe (Rev37)

**Basis:** Rev37-Kandidat, hostgeprüft (G766: 4 Sätze, nur `propext`/`Quot.sound`).
**Quelle der Daten:** aktueller Lean-Environment-Export aller 1.471 Lake-Module
(18.532 Sätze, 76.537 Binder), nicht der ältere Rev23-Export.
**Status:** Vorschlag. Registry nicht verändert; Übernahme durch ChatGPT.

## Klassifikationsregeln (mechanisch, im Kernel-Environment ausgewertet)

Für jeden Binder eines Satzes wird geprüft, ob sein Typ von früheren Bindern abhängt,
getrennt nach *Datenbindern* (Term, keine Sorte, keine Instanz) und Typbindern.

| Code | Regel | Vorschlag |
|---|---|---|
| K-PAR | Prop-Kopf; **jedes** Vorkommen hängt von einem Datenparameter des Satzes ab (bei logischen Köpfen `And`, `Eq`, `∀→…` auch von Typparametern). Der Satz ist eine Implikation über eigene Daten; keine globale Annahme. | kanonisch_im_geltungsbereich |
| K-DAT | Datenparameter (kein Prop); Standard-/Projekttyp, induktiver Typ, definierter Typ oder Typ mit projektinterner Konstruktion. | kanonisch_im_geltungsbereich |
| K-STRUKT | Instanzimplizit bzw. Klasse (CRing, LT, …). | kanonisch_im_geltungsbereich |
| K-DEC | Entscheidungsverfahren als explizites Datum. | kanonisch_im_geltungsbereich |
| K-BEW | Geschlossene Aussage, im Projekt bereits bewiesen. | kanonisch (Hypothese entfernbar) |
| P-PRIN | Geschlossene Prop-Definition (nur Typ-/Instanzargumente): globales Prinzip. | beweisen oder nicht_kanonisch |
| P-FAM | Datenparametrisierte Prinzipfamilie: Definitionsrumpf quantifiziert über Funktionsdaten und behauptet Existenz; oder definitorische Rückführung auf ein Prinzip (Rumpfkopf). | pro Satz prüfen |
| P-GESCHL | Kopf parametrisch, aber einzelne Vorkommen hängen von keinem Parameter ab (geschlossene Instanz oder Inline-Prinzip). | Vorkommen schließen oder markieren |
| P-VAK | Datenparameter ohne gefundene projektinterne Konstruktion. Logisch unbedenklich (Allquantor), Vakuität aber nicht ausgeschlossen. | Inhabitant konstruieren |

## Validierung der Regeln am bereits entschiedenen Bestand

- **42/42** bereits als `nicht_kanonisch` geführte Köpfe werden von den Regeln erkannt
  (32 P-PRIN, 9 P-FAM, 1 durch Rückführung: `FormClosed b := CompComplete …`), wenn man
  ihre Registry-Einstufung ausblendet.
- Von 378 als `kanonisch_im_geltungsbereich` geführten Köpfen markieren die Regeln genau
  **einen** (`∀→PresentedOn.IsNFOn`, abhängig nur vom Typparameter α; Eigenschaft des
  gegebenen Typs, Fehlalarm der Datenbinderregel). 23 weitere kommen nur in Hilfsbeweisen
  (`._proof_`) vor und sind laut Registerbeispielen parametrisch.

## Ergebnis für die 481 ungeklärten Köpfe

| Code | Anzahl | Vorschlag |
|---|---:|---|
| K-PAR | 266 | kanonisch_im_geltungsbereich |
| K-DAT | 181 | kanonisch_im_geltungsbereich |
| K-STRUKT | 6 | kanonisch_im_geltungsbereich |
| K-DEC | 1 | kanonisch_im_geltungsbereich |
| K-BEW | 1 | kanonisch (Hypothese entfernbar) |
| **P-VAK** | **19** | ChatGPT: Konstruktion liefern |
| **P-GESCHL** | **7** | ChatGPT: geschlossene Vorkommen schließen/markieren |

**455 Köpfe** können als kanonisch im Geltungsbereich eingestuft werden, **26** bleiben als
Arbeitsauftrag. Es gibt unter den 481 **keinen** weiteren versteckten Prinzipkopf.

## Wichtigster Zusatzbefund: geschlossene Voraussetzungen außerhalb der 42

Projektweit gibt es 292 Prop-Binder ohne jede Parameterabhängigkeit; 250 davon gehören zu
den 42 nichtkanonischen Köpfen. Die übrigen **42 Vorkommen** stehen in
`GESCHLOSSENE_VORKOMMEN_42.tsv`:

| Vorschlag | Anzahl | Bedeutung |
|---|---:|---|
| ELEMENTAR_BEWEISBAR | 26 | Zahlfakten wie `𝟘 < natCast 2` als Hypothese: beweisen und entfernen |
| NEUER_PRINZIPKOPF | 5 | `r32DecidedCountableChoice`, `r32Pi1CountableChoice`, `r33Pi2CountableChoice`, `r33Sigma2CountableChoice`, `r28SquareCauchyPrinciple` fehlen in `praemissen_klassen` |
| UNTERSUCHTES_UNIVERSALPRINZIP | 4 | Hypothesen von Stärke-/No-go-Sätzen (G746: ∀U … TailTight; G750; universelle Schnittzertifikate) |
| NEGATIVE_PRINZIPANNAHME | 2 | `¬LPO`, `¬UnrestrictedCompleteness QStar` |
| BEREITS_BEWIESEN | 2 | durch `b22e_actual_coordinates` bzw. `omegaFiniteFreeResponse_splitStep` entlastbar (Kernel-Suche, reduzible Defeq) |
| BEWEISVERSUCH | 2 | geschlossene ∀G-Aussage über `Op four` (b12b) |
| INLINE_PRINZIP | 1 | `TOField.exists_modulus_of_choice` enthält ChoiceNN ausgeschrieben statt über den Kopf |

## Arbeitsteilung

- **Claude (diese Lieferung):** Klassifikation, Validierung der Regeln, Fundstellen.
- **ChatGPT (Schließen):**
  1. 455 Vorschläge übernehmen (Spalten `code`, `begruendung`).
  2. 26 elementare/bereits bewiesene Hypothesen entfernen (28 Vorkommen) — echte Abbauten.
  3. 5 neue Prinzipköpfe als `nicht_kanonisch` registrieren; Inline-ChoiceNN umstellen.
  4. 19 P-VAK: Inhabitanten konstruieren.
  5. 2 BEWEISVERSUCH-Aussagen (b12b) beweisen oder markieren.

## Grenzen

- `kanonisch_im_geltungsbereich` heißt hier: Der Satz ist eine Implikation über seine
  Parameter. Ob die Voraussetzung für die beabsichtigten Objekte erfüllbar ist, ist eine
  separate Frage (Vakuität), nur bei P-VAK markiert.
- Die Prinzipfamilien-Erkennung (P-FAM) ist eine Formregel; sie hat am bekannten Bestand
  alle Fälle gefunden, ist aber kein Beweis der Vollständigkeit.
- Die Beweissuche (BEREITS_BEWIESEN) vergleicht nur bis reduzible Definitionsgleichheit.

## Reproduktion

`tools/Klass.lean`, `tools/Heads.lean`, `tools/Discharge.lean` (je `lake env lean` im
gebauten Projekt, zusammen < 1 Minute), danach `tools/classify.py`.
Rohdaten: `export/binders.tsv`, `export/heads.tsv`, `export/defheads.tsv`,
`export/discharge.tsv`.
