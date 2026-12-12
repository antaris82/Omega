# Kohärenz-Audit der Forschungsinfrastruktur – Fadenklassifikation Rev40

**Status: NICHT ASTRA-FREIGEGEBEN.** Dieser Bericht dokumentiert die gesamte maschinenlesbare Vorarbeit und ihre offenen redaktionellen Beweispflichten.

## Geprüfte Quellbasis

- Projekt: Rev39 Hostpatch (mathematische Basis unverändert).
- Die exportierten Lean-Daten stammen aus den bereitgestellten Rev39-Hostlogs; dieses Paket hat den Kernel nicht selbst erneut gestartet.
- Registry: 1.472 Lake-Module, 70 Registerfäden, 906 Prämissenkopfklassen.
- Rohgraph: 25.909 Konstanten; davon können die Fadenkartenwerkzeuge ausgewählte Schichten ausschließen. Der Rohgraph ist kein vollständiger Semantik- oder Axiomgraph.
- Binderexport wird mit Source- und Registrystatus getrennt gehalten.

## Redaktioneller Klassifikationsstand

- 16 Disziplinen, 25 sich überlappende Komplexe, sämtliche 70 T-Fäden mit Haupt- oder Nebenrolle je Komplex.
- 60 mehrstufige Unterfäden; jeder besitzt mindestens einen konkreten Modulnamenanker. Eine erschöpfende Unterfadenpartition ist nicht bewiesen.
- 860 ältere Registry-Modulmitgliedschaften; 136 unzugeordnete Verifikationsmodule werden als technische Infrastruktur behandelt.
- Von 476 bislang thematisch nicht zugeordneten mathematischen Modulen wurden 17 anhand konkreter Quellbegriffe redaktionell eingeordnet, 459 haben maschinenunterstützte Prüfvorschläge. **Nicht** alle 476 gelten als zugewiesen.
- Alle 70 T-Fäden besitzen vorhandene Lean-Theoremziele als Vorschlag; deren semantischer Endzielstatus ist offen.

## Typisierte Beziehungen

- 60 `teil_von`: redaktionelle Verschachtelung.
- 353 `kreuzt`: gemeinsame Registry-Module; keine Isomorphie.
- 1.083 gerichtete `benutzt`: belegte direkte Importbeziehungen zwischen Modulen der Fäden.
- 38 `analog_kandidat`: aus offenen Registry-Brückenfragen, keine bewiesene Transportgleichheit.
- **Keine** unbewiesene Kante wurde als `transportiert` oder `obstruiert` freigegeben.

## Prämissen und Nichtleerheit

- 833 relativ kanonische Kopfklassen; 26 Kopfklassen brauchen weitere Kontextprüfung; 47 explizit nichtkanonische Kopfklassen.
- 73 Premisen-Akten sind Navigationsdaten: weder 73 unabhängige Axiome noch 73 neue mathematische Beweise.
- Die beiden G768-Zeugen für `AlternatingBilinear` und getrackte Haar-Energie sind laut Hostprotokoll kernelgeprüft; nur Nichtleerheit, keine interessante Nichttrivialität.
- Die übrigen Datenverträge sind im Einzelfall zu prüfen; ein beliebiger allquantifizierter Datentyp wird dadurch nicht automatisch konstruiert.

## Negativprüfung / methodische Risiken

1. Die 6 Rev39-Demo-Hauptfäden wurden nicht als Taxonomie übernommen. Die Vorab-Konfiguration der neuen 70 Fäden hat ausdrücklich Kandidatenstatus.
2. Der Louvain-Cluster ist ein syntaktisches Signal. Abweichende Clusterzuordnung widerlegt keine interdisziplinäre Beziehung.
3. Kein syntaktischer T-/V-/Import-Pfad ersetzt einen Satz über Gleichheit, Äquivalenz, Kanonizität oder Invarianz.
4. Ein im Träger verwendetes Lemma mit bedingtem Binder bedeutet nicht, dass sein Aufrufer dieselbe Voraussetzung als Axiom benutzt.
5. Das bloße Markieren aller 476 Module als Future-ToDo würde ein Gate formal umgehen, aber die Forschungszuordnung gerade nicht leisten.
6. Unterfäden können mehrere Komplexe schneiden; die `teil_von`-Kante ist nur eine Navigationshauptachse.

## Nächste konkrete Abschlussarbeiten vor Astra

Zuerst die 459 noch nicht geprüften Fachzuordnungen, anschließend die inhaltliche Bestätigung und Ergänzung sämtlicher Zielsatzmengen sowie die indirekten Prämissenrisiken auf den Hauptfaden-Trägern prüfen. Nur danach die Fadenkarte aus dem aktuellen Hostexport neu erzeugen. Astra nicht vor Gate-PASS ausführen.

## Epistemischer Abschluss

**Bewiesen:** Nur die bereits hostbestätigten Lean-Sätze, soweit im beigefügten Hostprotokoll dokumentiert. **Geprüft:** ZIP-, Registry-, Graph-, Quell- und Taxonomie-Konsistenz der vorliegenden Daten. **Offen:** redaktionelle Zuordnung, logische Unabhängigkeit, strukturelle Konvergenz und neu zu beweisende Brückensätze.
