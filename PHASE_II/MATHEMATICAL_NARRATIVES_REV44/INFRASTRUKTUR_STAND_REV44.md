# Stand der Dokumentationsinfrastruktur (Rev44-Hostpatch) – erster Abschluss

Zweck: Halluzinationen in der Dokumentation unterbinden und strikt entlang der mathematischen Aussagen des Codes dokumentieren. Die Infrastruktur fokussiert und registriert; sie ersetzt keine fachliche Prüfung.

## Was mechanisch garantiert ist

| Gefahr | Gegenmittel | Werkzeug |
|---|---|---|
| Ein Satz wird beschrieben, den es so nicht gibt | Deklaration, Quelldatei, Zeile, Quellhash und Typ werden geprüft | `validate_narratives.py`, `knowledge.py validate` |
| Eine Voraussetzung wird weggelassen oder erfunden | Hypothesen und Objekte werden mit den Lean-Bindern abgeglichen, inklusive Typklassen-Annahmen | `export_decl_facts.py`, `validate_narratives.py` |
| Das Axiomprofil wird falsch angegeben | Abgleich mit `Lean.collectAxioms`; nur propext und Quot.sound sind zulässig | ebenda |
| Der Code ändert sich, die Prosa nicht | Quellhash im Export; ein veralteter Baustein kann nicht zertifiziert werden | ebenda |
| Ein widerrufenes Urteil wird weiter verwendet | Supersession über stabile Datensatz-IDs; `assemble` liefert nur aktive Urteile | `INPUTS/SUPERSESSIONS.tsv` |
| Reviewer-Aussagen gehen beim Übernehmen verloren | Originalzeilen unter `reviewer_fields`, Abgleich 45/40/103/8 | `tests_rev44.py` |
| Beziehungen werden aus Namen oder Imports gefolgert | Beziehung nur mit Zeugensatz, sonst Kandidat | Projektion, `ASTRA_OUTPUT_CONTRACT.json` |
| Etwas wird vergessen | 1.481 Altmitgliedschaften, 70 Fäden, Prämissenköpfe und Future-ToDos sind vollständig registriert; Ungeprüftes bleibt sichtbar ungeprüft | `KNOWLEDGE_PROJECTION.json` |

## Was bewusst redaktionell bleibt

- ob der Wortlaut einer Aussage den Typ trifft (Quantorenreihenfolge, ↔ gegen →, Bedeutung der Begriffe);
- welche Sätze Endziele eines Fadens sind und welche Beziehungen ein Faden behauptet;
- Interpretation, Einordnung, Neuheit, Motivation.

Solche Freigaben tragen `reviewer` und `semantic_approval` und sind nie Standard.

## Arbeitsablauf für einen neuen Prosabaustein

1. Satz wählen und einen Baustein in `NARRATIVE_BLOCKS.json` anlegen: Objekte, Hypothesen, Aussage, Grenzen.
2. Auf dem Host `export_decl_facts.py` ausführen, ohne Neubau, mit dem vorhandenen `.lake`.
3. `validate_narratives.py` ausführen; jede Abweichung muss behoben werden.
4. Redaktionelle Prüfung des Wortlauts, dann `reviewer` und `semantic_approval` setzen.
5. `--strict` muss bestehen; erst dann darf der Baustein in eine Komposition.

## Offene Infrastrukturpunkte

- G769, G770 und G771 produktiv integrieren, danach Graph und Binder genau einmal neu exportieren.
- Der Koverageabgleich gilt für Bausteine mit genau einer Deklaration; Mehrfachbausteine werden abgewiesen.
- Die Kompositionsregel (Übergänge nur mit Zeugensatz) ist spezifiziert, ein Kompositionsprüfer existiert noch nicht. Bis dahin lehnt der Prüfer Übergänge ab.
