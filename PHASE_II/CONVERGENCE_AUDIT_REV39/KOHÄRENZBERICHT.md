# Rev39 – Kohärenzprüfung der Konvergenzinfrastruktur

## Ergebnis: bedingte Vorbereitung, noch KEINE Astra-Freigabe

Grundlage: das hochgeladene, als hostbestätigt berichtete Rev38-Hostpatch-Vollprojekt und der externe Fadenkarten-Erstlauf. Die aktuellen Lean-Buildartefakte sind hier nicht vorhanden. Der Erstlauf enthält keinen Rohgraphen; dessen Graphkanten konnten deshalb nicht unabhängig aus dem Export neu berechnet werden.

### 1. Datengleichheit und Reichweite

- Registry: **1472 Module**, **70 Registerfäden** und **906 Prämissenkopfklassen**.
- Prämissenstatus: **833 relativ kanonisch**, **47 nichtkanonisch**, **26 ungeklärt**. Eine Kopfklasse ist kein Satz-/Axiomzähler.
- **860 Module** sind einem Registerfaden zugeordnet, **612 Module** nicht (davon **476 außerhalb Verification**). Die fehlenden Modul-Fadenzuordnungen gefährden die Vollständigkeit jedes Fadenberichts.
- **460 der 476 unzugeordneten mathematischen Module** besitzen bereits `theme_candidates` in der Registry; nur **16** haben keinen solchen Hinweis. Eine priorisierte **editorielle Prüftabelle** liegt in `FADENZUORDNUNG_476_VORSCHLAEGE.tsv`. Diese Kandidaten dürfen nicht automatisch als bewiesene Zuordnungen eingetragen werden.
- Die Demo-Fadenkarte erfasst **25092 Konstanten**, davon sind gerundet **67.2%** durch Registerfäden abgedeckt. Dies ist *nicht* die Abdeckung aller mathematischen Möglichkeiten.
- Der exportierte Erstlauf enthält ausdrücklich **nur zwei Demo-Hauptfäden**. Es sind keine redaktionell finalen Ω-, DtN-, Green-, Haar- und Geometrie-Endsatzmengen.
- Für die Demo-Zielmengen [(188, 50), (245, 50)] wurden bei gleicher angegebener Anzahl jeweils nur die ersten 50 Konstantennamen gespeichert. Der Rev39-Generator behebt diese verlustbehaftete Ausgabe.

### 2. Methodische und semantische Risiken

1. **T- und V-Kanten trennen:** Gleiches Vorkommen einer Konstante im Typ (T) belegt weder Gleichheit noch eine Beweisabhängigkeit. Beweis-/Rumpfverwendung (V) ist eine andere Evidenzklasse; vorhandene `uses`-Kanten sind die Vereinigung beider. Das muss Astra sehen.
2. **Hilfslemmata und Tiefenmaß:** `konstruktionstiefe` ist ein syntaktisches Maximum über Konstruktionen. Keine Genesiszeit, keine Erklärung der mathematischen Notwendigkeit; Zyklen werden derzeit nur rekursiv abgefangen.
3. **Mehrfachzuordnung:** 354 der zugeordneten Module haben mehr als einen Forschungsfaden. Die Fadenkanten gewichten daher Referenzen mehrfach; kein statistischer Unabhängigkeitsnachweis.
4. **Geltungsbereich:** Die Kopfheuristik hat auf 47 bekannten Prinzipköpfen eine Trefferprüfung bestanden, ist aber kein Vollständigkeitsbeweis für verborgene Strukturfelder oder semantisch eingeschmuggelte Existenz.
5. **Prämissen:** Ein gegebener Datenparameter ist nur eine *bedingte* Aussage; tatsächliche Instanzen und Nichttrivialität müssen separat nachgewiesen werden.
6. **Historische Schnappschüsse:** Registry-Satzindex und neu erzeugter Environment-Export dürfen nicht ohne Abgleich von Exportmethode, Gültigkeitszeitpunkt und Definitionsmenge mengenmäßig gleichgesetzt werden.
7. **Archiv:** Die Demo-Lieferung enthält `FADENKARTE.json`, jedoch keine `graph.tsv`. Einzelkanten sind aus diesem Lieferumfang nicht unabhängig verifizierbar. Der nächste Hostlauf muss Rohgraph und Binderexport samt SHA-256 bewahren.

### 3. Neue konkrete Abbauten – Lean-Prüfkandidaten

- `LocalStar.TransverseAlternating.r39AlternatingZero`: Nullform in jedem `AlternatingBilinear b`; der Eingabeträger ist für jedes b bewohnt. Keine nichttriviale alternierende Form und keine Symmetriecharakterisierung.
- `LocalStar.Rootless.r39TrackedHaarZero`: aus einer expliziten endlichen balancierten Named-Stage und G545 eine `OmegaHaarTrackedPrimitiveEnergy p` mit tatsächlichem Trunkierungszeugnis für jedes p. Über G557 soll das gepinnte Potential exakt null sein.
- Diese beiden bisher datenvertraglich ungeklärten Kopfklassen dürfen **erst nach Lean-Kernelprüfung** als lokal geschlossen geführt werden; die alten Theorem-Signaturen bleiben unverändert.
- Die 28 früher geschlossenen parameterfreien Hypothesen besitzen gemäß Hostbericht bereits Beweise. Die ursprünglichen Hypothesen wurden nicht aus allen Originalsignaturen entfernt; diese formale Restschuld ist weiterhin sichtbar.

### 4. Astra-Gate

Nicht „bereit“ behaupten, bevor: (i) kuratierte Endsatzmengen mit vollständigen Namen, (ii) konkrete Modulzuordnung/Lückenliste, (iii) Rohgraph + Binderexport + Hashes, (iv) T/V Evidenztrennung, (v) Prämissen-Ladungs- und Geltungsbereich, (vi) finale Frei-/ToDo-Entscheidung je erforschtem Vertrag vorliegen.

Die Vorlage `FAEDEN_KONFIG_ASTRA_KANDIDAT.json` ist eine **redaktionelle Arbeitskonfiguration** mit sechs Angriffsfeldern, keine wissenschaftlich validierte Themenauswahl. Kein Ersatz einer vollständigen eigenständigen Sichtung.
