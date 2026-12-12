# Reviewauftrag zur Fertigstellung der disziplinären Fadenklassifikation

**Ziel:** Die in Rev40 bereits vorgelegten **459** ungeprüften Fachzuordnungen und die **280** real existierenden, aber noch nicht als Endziel bestätigten Sätze quellengebunden bearbeiten. Keine Mathematik für Astra voraussetzen. Kein Astra-Lauf.

## Verbindliche Prüfregeln

1. Quelle stets in der jeweils aktuellen Lean-Datei prüfen; kein Schluss allein aus Verzeichnisnamen, Präfix, Louvain-Cluster oder alten `theme_candidates`.
2. Fadenrolle pro **Komplex** entscheiden (`haupt`, `neben`). Mehrfachzuordnung ist erlaubt. Dass ein Modul einem Faden formal als Lemma hilft, ist nicht automatisch thematische Mitgliedschaft.
3. Unterfäden können mehrere Komplexe schneiden; `teil_von` ist Navigationshierarchie. Für jeden der 60 vorgeschlagenen Unterfäden mindestens ein aussagekräftiges Endtheorem mit vollständigem Typ und ggf. Gegenbeispiel bestimmen.
4. Die 280 Zielsätze auf `quellbestaetigt`, `redaktionell_bestaetigt` oder `verworfen` setzen; neue Zielsätze nur mit vorhandenem vollqualifiziertem Lean-Namen, Modul und Source-Line. Ein nichttrivialer Satz ist nicht notwendigerweise ein terminaler Satz.
5. Brücken (`analog_kandidat`) nie zu `transportiert` ohne exakten überprüften Satz hochstufen. Unabhängigkeitsbehauptungen erfordern metatheoretische Gegenmodelle oder kernelgeprüfte negative Sätze.
6. Präzise Geltungsbereiche der Nichtkanonizität aus `FUTURE_PRAEMISSEN_73.json` kontrollieren. Parametrischer Satz ist nicht leer, wenn für die intendierten Daten eine Konstruktion vorliegt.
7. Jede tatsächliche Freigabe muss eine maschinenlesbare Statusänderung erhalten. Nur vollständige geprüfte Zuordnungen dürfen in `RESEARCH_REGISTRY.json/threads[].modules` übernommen werden. Weder bloße Namenszuordnung noch eine pauschale Future-ToDo-Markierung genügt.

## Reihenfolge

- Zuerst **K-CPLX, K-ZORN, K-B13 und K-HOL**: Clifford, gerade Clifford, Quaternion, Lie, Zorn/G₂, B13, Split, Holonomie. Diese Komplexe zeigen die stärksten Überlappungen.
- Danach **K-GLOBAL, K-DTN, K-COMP und K-HAAR**, weil dort Domain-/Rand- und Namensannahmen voneinander zu trennen sind.
- Danach alle übrigen Komplexe mit Fokus auf die dokumentierten nichtkanonischen Voraussetzungen.
- Schließlich Prüfexport neu erzeugen und Gate erst nach dokumentierter Gegenprüfung öffnen.

## Ergebnisformat

Für jede Entscheidung: `modul`, `primärfaden`, `weitere_faeden`, `komplexe_mit_rollen`, `zieldeklaration`, `Quellort`, `Originaltyp`, `Status`, `Begründung`, `Restunsicherheit`. Für neue Beziehungen: `Relationstyp`, `Zeugensatz` oder `hypothetisch`, `Axiome`, `Geltungsbereich`.

Das Rev40-Paket ist ein **Quell-/Klassifikationskandidat**, keine mathematische Konvergenzbestätigung.
