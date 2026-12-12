# R243 – Konkrete Winkeleigenmoden für binär–quaternär und binär–senär

## Status und Basis

R242 (73/73 Profile) aus den beiden Hostpatches byteidentisch reproduziert, inklusive ExpectedProfiles, aller sieben Archivhashes und Originalvalidator. R242C unverändert übernommen; Quellenhash, 44 öffentliche Namen (42 Sätze und zwei Definitionen) und Axiomprofile gegen das Hostlog abgeglichen. Der kombinierte R242C-Prüftext selbst liegt nicht im Hostarchiv; keine Behauptung eines byteidentischen C-Prüftextvergleichs. Beide Stufenresultate bleiben isoliert hostgeprüft. R243: 17 neue öffentliche Prüfkandidaten, keine eigene Lean-Ausführung, keine Produktionsintegration.

## Beweiskette

R241C konstruiert die Formschwänze für alle b (q=b+3). R242C liefert die explizite Liftformel und die tatsächlichen gepinnten Projektionen. R243 verwendet die fünf voraussetzungsfreien Fehlerdarstellungen aus R242C. Für einen verbleibenden binären Wortteil s der Tiefe j gilt bei k≤j sowohl eps_j≤eps_k als auch die entsprechende q-NoteDecay≤eps_j≤eps_k (G269). Alle benötigten Koeffizienten liegen in [0,1], einschließlich C6=5/16 und 1/4*(1/4−1/16)=3/64. Dies wird mittels vorhandener Ordnungs- und Multiplikationssätze gezeigt, nicht durch große Zahlzertifikate. Sind A,B∈[0,eps_k], so −eps_k≤−A+B≤eps_k. Quadratabschätzung: r96E_sq_le im nichtpositiven Fall, TOField.mul_le_mul im nichtnegativen Fall. eps_k²≤eps_k. Für beide Paare genügt deshalb die gemeinsame Tiefe k+2. Die Randwörter der Länge null bzw. eins sind ausgeschlossen durch die Ordnungsvoraussetzung, nicht durch eine neue analytische Annahme.

`r243_q4_return_bound` und `r243_q6_return_bound` führen mittels G397 zu `r243_q4_meanSquareNull` und `r243_q6_meanSquareNull`. R242s Offset-Nullkriterium liefert daraus die beiden `OmegaHaarAngleMode`-Sätze. Damit lauten die endgültigen *Kandidaten* PQ4P W=W/6 und PQ6P eta=eta/4, für jeden o und ohne Lift-/Formschwanzhypothese. Nichtnullheit und P-Fixierung stammen aus R96E und R240. Die bereits hostgeprüften bedingten Periodizitätssätze werden nun ohne Modehypothese angewandt: keine positive Periode des quaternären Gesamtoperators, drei Schritte auf der senären spektralen Ebene. Zwei weitere Sätze schließen Identität auf dieser Ebene nach einem oder zwei Schritten aus; exakte Ordnung drei auf der Ebene, nicht notwendig auf jedem einzelnen Vektor und nicht auf dem ganzen Haar-Träger.

## Noch offen

Die vollständige Spektralklassifikation beider Paare, Rang des mittleren Anteils, weitere möglicherweise vorhandene Eigenmoden, Gesamtordnung des senären Operators und die allgemeine p,q,k-Winkelformel. Insbesondere kann aus der existierenden dreiperiodischen Ebene nicht auf eine endliche Gesamtgruppe geschlossen werden. Die allgemeine Formschwanz-/Liftfamilie ist binärer Eingang gegen q≥3, keine allgemeine p-parametrische Antwort. Longitudinaler Transport und Zeitrekonstruktion bleiben getrennte offene Forschungsfragen. Keine physikalische Interpretation.

## Prüfungen

R243_Exact.py: unabhängige rationale Rückspurmodelle und algebraische Matrixpotenzen; endliche Stichproben ersetzen keine Beweise. Die Beweiskette ist statisch anhand der tatsächlichen Projektquellen überprüft, Kernelprüfung ausschließlich am Host. Der neue Delta-Prüftext enthält 44 hostgeprüfte R242C-Profile (erstmals in der Lieferkette) sowie 17 neue R243-Profile, insgesamt 61; 574 alte Profile werden nicht erneut ausgegeben. Kein zusätzlicher Vollbuild oder Audit. Die bisherige Warnung zum veralteten if_pos aus dem R242-Hostpatch bleibt in der unveränderten Hostquelle erhalten, um byteidentische Basis zu sichern; bei der späteren Integration beheben.

## Hostnachtrag
R243 ohne Patch 61/61, Prüftext und Profilliste byteidentisch reproduziert. R243C vier hostbestätigte Sätze unverändert aufgenommen; die senäre Winkelebene ist nichtkommutativ und hat Ordnung drei. Die Gesamtordnung bleibt ohne Zielwert offen. Keine Produktionsintegration.
