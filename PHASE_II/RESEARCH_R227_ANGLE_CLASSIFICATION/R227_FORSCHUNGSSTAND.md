# R227 – Winkelklassifikation statt bloßer Suche nach weiteren Eigenwerten

## Status R226 (unveränderte Quellen)

R226-Vollprojekt SHA-256 `07bc7530309f4cb30ae371fb42adcb41e32720f218fe3a585a5896558e94ab00`. Eingereichtes Hostlog-Archiv: CRC und alle sieben SHA256SUMS-Einträge unabhängig überprüft. Regenerierte kombinierte R224/R225/R226-Datei byteidentisch zum Hostexport (SHA-256 `4baf56d0d8d4b3e1f874ce8260d2625f20ccef3f4fbec2440a0c105f983780a3`). Validator des Projekts erneut auf Host-Lean-Log ausgeführt: 39/39 zulässige Profile, davon 29 R226-Sätze. Eine Warnung: unbenutztes `neg_neg` in `r226_P55_i`; Quelle bewusst unverändert, um die geprüfte Fassung zu erhalten. Isoliert kernelgeprüft; nicht produktiv integriert. Kein neuer Release-Build oder Kernelgraph für diese Forschungssätze. P55 selbst bleibt produktiv hostgeprüft.

## 1. Quellbestand und aktueller Beweisgraph

G575 `omegaHaarAngleMode_of_selectedTrace` gilt für allgemeine Indizes und einen beliebigen Skalar; G575-Vektor/-Lambda und G586-Korrekturschichten sind binär/ternär spezialisiert. G560 enthält arity-parametrische RootModeStage-Konstruktionen; G420 allgemeine verschobene Moden. G464/G449 sind für Formnormschwänze und diagonale Blockenergien wiederzuverwenden. G537 `OmegaHaarAnchorLE` definiert die Verschachtelung über Arity und ausgewählte Erreichbarkeit, G556 `omegaHaarCompletion_reminimize_nested_up` und G558 `omegaHaarCompletion_reminimize_disjoint_zero` liefern die Projektionseffekte. G551/G546 erlauben Ankerwechsel. G446 `omegaBalancedPot_block_decomposition` liefert die endliche Blockzerlegung, G433 `omegaShiftedHaarMode_nested_cofinal_cross_zero` die Energieorthogonalität, G547 `omegaHaarCompletion_includeGauge_dense` globale benannte Dichte (nicht bereits die benötigte stufenspezifische endliche Blockdichte). G570/G571/G572 sind arity-unabhängige Winkel-/Cliffordgesetze. G587/G590 normalisieren speziell die P55-Mode; für allgemeine innere Winkel ist ein aus positiver rationaler Apartness konstruierter Normalisator erforderlich, unter Wiederverwendung von R84.

Aktueller produktiver Kernelgraph: V-only-Rückwärtsauswertung von `LocalStar.Rootless.r96E_P55` ergibt 3215 erreichbare Namen inklusive externer. G575-Trace-Satz und G446-Blockzerlegung sind V-Vorfahren; G556-Verschachtelung, G558-Disjunktheit, G547-Dichte, G433-Kreuzterm, G551-Rebase, G546-Rebase-Komposition und G586-exakte Korrekturenergie sind exportierte Deklarationen, aber keine V-Vorfahren. Der Graph ist unverändert; keine neue Kernelkante behauptet. Eine fehlende V-Kante beweist keine mathematische Unabhängigkeit. Kein historischer Graph oder Hostlog neu gespeichert.

## 2. Zwei konkrete Randmoden desselben P55-Operators

Für a = (o, b=0), d = (Kind0(o), b=1), A = Pa Pd Pa, e0 = (Kind0(o), b=0), e1 = (Kind1(o), b=0). Der Projektträger `OmegaHaarNamedEnergyCompletion o` wird beibehalten. Setze Vj = Rebase_{Kindj(o) -> o}(omegaHaarBinarySpectralVector(Kindj(o))). Vj ist nichtnull und durch Pej fixiert. e0 <= a,d; e1 <= a und d/e1 besitzen disjunkte primitive Kantenmengen. Aus G556/G558 folgt Pa Vj = Vj, Pd V0 = V0 und Pd V1 = 0. Also A V0=V0, A V1=0. Selbstadjungiertheit von Pd liefert E(V0,V1)=0. Beide Kommutatoren verschwinden. Das sind echte Randmoden, keine neuen komplexen Winkelebenen (die Normalisierung aus G571 ist bei 0 oder 1 unmöglich). 17 Lean-Kandidaten einschließlich der allgemeinen Linearität von A und Wirkung auf einer *gegebenen* Dreimodenzerlegung. Keine neue Lean-Kernelprüfung in der Erstellungsumgebung; tatsächliche Signaturen gelesen und Importnamen im Projektinventar geprüft. Keine Wahlaxiome, keine Standardzahlträger oder mathlib benutzt.

## 3. Allgemeines Radialmodell: p >= 2, q > p, k >= 1

Hier sind p und q die tatsächlichen Kindzahlen, nicht der Lean-Index b (= p-2 bzw. q-2). Der q-Sektor beginne an einem über k ausgewählte p-Kanten erreichbaren Nachfahren v des p-Sektorankers o; Kinderwahl ist die gleiche Anfangseinbettung der Child-Alphabete wie G537. Das normalisierte Eingangspotential am q-Anker habe entlang rein p-ären Wörtern der Tiefe m den Wert F_m = 1-p^(-m), und friere beim ersten Austritt aus den ersten p Kindern ein (G420/G261-Muster). Definiere aus der Forderung der korrekten Randwerte, nicht durch Einsetzen des gewünschten Eigenwerts:

- a = (q-p)/(q-1), delta = (p-1)/(q-1) = 1-a.
- Auf rein p-ären Präfixen der Tiefe m: alpha_m = a(p-1)p^(-m-1) in den ersten p Richtungen, beta_m = -p alpha_m/(q-p) in den restlichen q-p Richtungen. Auf anderen Präfixen null. Konstante delta.
- Balance folgt unmittelbar p alpha_m + (q-p) beta_m = 0. Die Austrittsrandwerte erzwingen a: delta + a(1-p^(-m)) + beta_m = 1-p^(-m).
- Mit n = Worttiefe und m = Länge des maximalen p-ären Anfangsstücks (m=n, falls kein Austritt) lautet der Lift H(w)=1-p^(-m)+delta q^(-n). Dies folgt aus zwei endlichen geometrischen Summen des q-Haar-Profils. H ist im q-Sektor einschließlich Wurzel harmonisch; der Trace-Fehler H-F beträgt delta q^(-n). Die Identifikation als tatsächliches `omegaHaarCompletion_sectorStage` bedarf des benannten Formnorm-Cauchy-Lifts und der Trace-Eindeutigkeit (G551/G575/R96).

### Energie unabhängig auf zwei Wegen

Haar-Blockenergie pro m: p^m (p alpha_m² + (q-p) beta_m²)(1-1/q) = [(p-1)²(q-p)/(p(q-1))] p^(-m). Summe E(H)=(p-1)(q-p)/(q-1).

Direkte primitive Kanten: auf Tiefe m gibt es q^(m+1) Kanten, davon p^(m+1) reine p-Kanten. Bis auf letztere ist der Drop B=(p-1)q^(-m-1), auf letzteren B-A mit A=(p-1)p^(-m-1). Daher Schichtenergie (p-1)²[p^(-m-1)-q^(-m-1)]. Geometrische Summe ergibt unabhängig denselben E(H).

Für den ursprünglichen binären Zeugen bei k=1 ist die Eingangsvariation F/2 und die unskalierte Zeugenenergie im Modell 1. Folglich lambda_q=E(H)/4=(q-2)/(4(q-1)). Die reine q-Haar-Formnorm-Schicht der ursprünglichen Halbamplitude ist höchstens C_q 2^(-m) mit C_q=q(q-2)/(8(q-1)²)<1/8 (Formgewicht q^(-m-1)+(1-1/q)<=1). Der Schwanz ab i ist damit <=(1/4)2^(-i), unabhängig von q. Der binäre Rücktrace-Fehler lässt sich auf allen ausgewählten Wörtern der Tiefe n durch 2^(-n) beschränken: für erste Richtung 0, n>=1, ist er (-1+lambda_q)2^(-n)+(delta/2)q^(-(n-1)), mit delta<=1/2; für Richtung 1 ist er -lambda_q 2^(-n), an der Wurzel -lambda_q. Damit liegt die analoge geometrische Beweisstruktur wie in R96 vor; keine allgemeine Lean-Identifikation behauptet.

## 4. Größerer Kandidat: Rang eins für den Ahnenraum

Sei der q-Anker v über einen ausgewählten p-Weg der Länge k erreichbar. Auf dem endlichen Raum der balancierten p-Haar-Amplituden an den k strikten Ahnen von v bezeichne A_j die Amplitudentafel am j-ten Ahnen (0<=j<k), c_j die Weg-Richtung. Nach Rebase an v ist die Variation der j-ten Ahnenmode auf den q-Wörtern genau p^(-(k-j)) A_j(c_j) F_m. Somit hängen sämtliche Ahnenvariationen nur von dem linearen Funktional ell(A)=sum_j p^(-(k-j)) A_j(c_j) ab. Die korrigierte q-Stufe ist im Modell ell(A) H. Die balancierten Ahnenblöcke sind energieorthogonal; ihre Energieform ist (1-1/p) sum_c A_j(c)^2. Der Riesz-Vektor der Auswertung A_j(c_j) hat Wert 1 an c_j und -1/(p-1) an den anderen Kindern, und Energie 1. Damit ist der Riesz-Vektor eta von ell die entsprechend gewichtete Blocksumme und E(eta)=sum_{r=1}^k p^(-2r). Der Kompressionsblock hat Form E(H) eta ell und Rang eins. Sein einziger von null verschiedener Eigenwert ist

lambda_(p,q,k) = E(H) E(eta) = (q-p)/((p+1)(q-1)) (1-p^(-2k)).

Für p=2,q=3,k=1 ergibt sich 1/8, für k=2 5/32, k=3 21/128, k=4 85/512. Die Tiefenänderung erzeugt verschiedene Operatoren, keine mehreren inneren Eigenwerte desselben Paares. Fuer allgemeine feste vergleichbare Sektoren mit groesserer Arity am tieferen Anker erwarten wir die Zerlegung in gemeinsamen Unterraum (A=I), disjunkten Unterraum (A=0) und endlichen Ahnenraum (rang eins). Diese Klassifikation muss über G446/G447 auf endlichen *balancierten* Stufen und dann mittels stufenspezifischer Dichte, Projektor-Kontraktion (G556) und dargestellten Grenzwerten auf den vollständigen P_a-Bereich übertragen werden. Der aktuelle G547-Dichtesatz allein liefert das noch nicht. Falls dies gelingt, gilt für A auf dem Bild von P_a die polynomial annihilating identity A(A-I)(A-lambda I)=0; eine Aussage über ein konstruktives Spektrum erfordert zusätzlich die Definition des Resolventen mit passenden Inversenzertifikaten. Auf ker P_a wirkt A=0. Gleiche oder geschachtelte Arity und nicht ausgewählt erreichbare Wurzeln gesondert über G537/G558 behandeln. Kein allgemeiner Spektralsatz oder mehrere innere Winkelwerte eines einzelnen Paares nachgewiesen.

## 5. Unabhängige Prüfungen und nächste Schritte

`R227_AngleClassification_exact.py`: symbolische Identitäten mit exakter Rationalarithmetik; unabhängig Haar-Block- und primitive Kantenenergiesummen; 2840 Wort-/Harmonieprüfungen, 48 primitive Schichtenergieprüfungen, 48 endliche Ahnen-Rang-eins-Matrizen (p=2..5, q=p+1..p+3, k=1..4). Die Matrizen modellieren den aus den oben beschriebenen Trace- und Energieannahmen abgeleiteten Block, nicht den Lean-Kernel. Keine Float-Toleranz. Ausgangsmodell p55_q_sector_model.py ebenfalls tatsächlich ausgeführt. Die allgemeine Herleitung setzt voraus, dass die konstruierten Stufen im tatsächlichen Träger realisiert und durch G551/G575 identifiziert werden; ein erfolgreiches Modell beweist diese Brücke nicht.

Priorität: (i) 17 R227-Sätze im Host prüfen; (ii) die endliche Blockzerlegung stufenweise in common/disjoint/ancestor trennen und Rebase der verschobenen Blockstufen beweisen; (iii) q-parametrischen Formschwanz/Trace mit G464/G449/R96 nachweisen und den Riesz-Ahnenblock schließen; (iv) Dichte und Klassifikation. Erst danach entscheiden, ob für eine mehrdimensionale intrinsische Spektraltheorie ein einzelnes Paar überhaupt reicht oder eine Familie regionaler Winkelkompressionen auf orthogonalen Trägern nötig ist. Die frühere R226-Eigenwerte ±i bleiben algebraisch aus J²=-I; nicht als zweiter Winkelwert zählen.

Host: `bash PHASE_II/RESEARCH_R227_ANGLE_CLASSIFICATION/host_check_R227.sh /tmp/cnna_r227_angles`.

## Aktueller Hoststatus

R227: 17/17 isoliert kernelgeprueft, 0 Fehler, 0 Warnungen. 3 axiomfrei, 1 propext, 13 propext/Quot.sound. Sechs Hostlog-Pruefsummen und Bytegleichheit der regenerierten Pruefdatei durch R228 bestaetigt. Keine Produktivintegration.
