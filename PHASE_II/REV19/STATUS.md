Hostbestätigte Ergänzung: Rev19-Hostpatch erfolgreich (1553 Jobs; 4 Module/55 Konstanten; 27 Hauptsätze, erlaubte Axiome). Aktuelle Freigabe steht in Rev20. Nachfolgend historischer Kandidatentext.

# Rev19 – tatsächliche Randantwort, beschriftete Hülle und konstruktive Strahlentscheidungen

Basis: Claudes integrierter Rev18-Hostpatch. Die 1434 Lake-Quellen bleiben unverändert. Die 38 Hauptsätze der sechs Module sind hostbestätigt. P91 und P94–P96 sowie B12.3 und B28.1 sind im jeweiligen Geltungsbereich integriert. B12.5 erhält den integrierten Umfang von G736–G738; die weitere Brücke bleibt Kandidat. P87/B38 behalten die offene generische Arity und globale Operatoridentifikation; die Redundanzen sind eliminiert, ohne b=4 herzuleiten.

Claude: TreeAnalysis.RayDecisionPrinciples ist byteidentisch mit der extern kernelgeprüften Datei. Die drei Hauptäquivalenzen brauchen nur Quot.sound. Keine Validität von MP/WLPO/LPO vorausgesetzt. B03.1 ist bis zum Lake-Build `kernelgeprueft`, nicht schon `integriert`.

Neue direkte Produktivkandidaten:
- G740: gemeinsamer Quotient aus Labels, Höhen und gemeinsamen Pfadtiefen, Evaluation, genaues Bild, Distanz, Adjazenz, Terminalmarken, eindeutige Korrespondenz und Eindeutigkeit einer terminalmarkierten Isometrie auf dem gemeinsamen Träger (11 Hauptsätze).
- G741: tatsächliche DtN-Matrix unter gemeinsamen endlichen Labels; nachweisbare Green-Matrixwirkung, beide Richtungen Matrixgleichheit iff Terminaldistanzgleichheit, Rückgewinnung von Ankerzeile/Spalte über Zeilensummen. Gemeinsame natürliche Überlappungsmatrix für G740 (9 Hauptsätze).
- G742: konkrete verzögerte Cut-Kette des Strahl-Differenztests und universelle Modulusfrage, direkte Brücke zu reeller Inversion und ZeroOrApart (4 Hauptsätze).

Geltungsbereich: OmegaNode TreeN.zero, primitive Einheitskanten, freie rationale DtN, nichtleere duplikatfreie Liste von Terminaletiketten, gegebenes Ankeretikett, injektive Realisierungsabbildungen und entscheidbare Gleichheit der Labels. Das sind explizite Domänenparameter, keine behauptete kanonische Etikettierung. Der gemeinsame Codequotient liefert zwei injektive Realisierungen mit genauem Bild und eindeutiger relationaler Zuordnung. Kein neuer Wahloperator wird verwendet. Ein expliziter berechenbarer inverser Kartentransport auf tatsächlichen Hüllenknotensubtypen und ein standalone Decoder für beliebig vorgelegte numerische Matrizen werden damit nicht behauptet. Äußere terminalfreie Äste, ursprüngliche Adressen und Elternrichtung bleiben nicht identifizierbar. Bei anderen Kantengewichten ist die Aussage nicht automatisch übertragbar. Die Einpunktmatrix ist null; leere Terminaldaten ohne Anker sind ausgeschlossen. Keine globale Auswahl eines logischen Prinzips.

Unabhängiges Modell: exakte Fraction-Schur-Eliminierung auf 146 gelabelten Bäumen einschließlich Einzelknoten, 7579 beschrifteten Realisierungen; 7350 Vergleiche in jeder Richtung, 5992 davon mit anderer Gesamtzahl primitiver Knoten; 91477 Distanzvergleiche, 24391 eindeutige Zuordnungen, 41612 Green-Matrixwirkungen, 28786 nichtverankerte Doppelsummen. Modelltests ersetzen keinen Lean-Beweis.

Host: `bash PHASE_II/REV19/check_host.sh`. Kein lake check. Nach größerem mathematischem Abschluss `bash CLEAN_HOST_CHECK.sh` einschließlich bisheriger Phase-II-Axiomaudits und neuer Kontrollmodelle. Kein Hostlog im Archiv. Prämissenexport separat `bash tools/refresh_premises.sh`, wenn der neue Build grün ist; keine automatische mathematische Hochstufung durch Kopfklassen.
