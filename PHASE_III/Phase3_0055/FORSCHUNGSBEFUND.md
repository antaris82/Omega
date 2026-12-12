# CNNA 3.0055 — Projektion, inverse Transportzyklen und Schalenkopplung

## Erkenntnisstatus und Kontext

Host 3.0054: 15 Deklarationen aus 3.0053 produktiv; 42 aus 3.0054 isoliert kernelgeprüft, nach technischem Patch. GlobalProjection-Patch übernommen. 1810 Baseline-Module hashgleich. Tatsächlicher Merge: +15 N / +340 T / +749 V, 16 Prämissen-Theoremrecords. 3.0054 ist zur Integration konfiguriert, nicht produktiv bestätigt. Keine neuen Fäden aufgrund von Versionierung. Geltung: festes o,b,x,ρ; H ist der ambiente Haar-Energieträger, W das Bild des Paarraums. P ist der aus Namen und Eindeutigkeit konstruierte Projektor, nicht ein extern gesetzter Hilbertraumprojektor. Der primitive wurzellose Ω-Baum bleibt unverändert. T19 (Variationsklassen und Randdaten) ist von der Trägerreduktion zu unterscheiden. Neue Kandidaten sind statisch, ohne lokalen Lean-Lauf; keine neuen Kernelgraphkanten.

## Operatorblöcke und der Rückkehrdefekt

Q := I−P. Aus P²=P und P*=P folgen Q²=Q, PQ=QP=0, P+Q=I und E(X,Y)=E(PX,PY)+E(QX,QY). G670 ist der vorhandene allgemeine Projektionssatz, der hier auf den tatsächlich konstruierten Projektor angewandt wird. Keine neue Operatorarithmetik.

Für additive S und beliebiges T gilt P S T X = P S P T X + P S Q T X. Auf W ist der Unterschied zwischen komprimiertem Produkt und Produkt der Kompressionen daher P S Q T|W. Das ist keine Dissipation, sondern der ausgeschlossene Rückweg. Der Term ist nicht notwendig null, selbst wenn S und T globale Isometrien sind. Falls S=T⁻¹ und T die Paarung erhält, dann für X∈W:

E(X,P S P T X)=E(TX,P TX)=E(P TX,P TX).
E(X,X)=E(X,P S P T X)+E(Q TX,Q TX).

Dies nutzt die rechte Inverse T S=I; bei einer tatsächlichen historischen Drehung stehen beide Inversen aus G639 zur Verfügung. 3.0053 liefert bei endlich getragenem orthonormalem Rahmen und Einheitskoordinate die Charakterisierung E(P TX,P TX)=E(X,X) ↔ TX=X. Daher ist der komprimierte inverse Zyklus P T⁻¹ P T X genau dann X, wenn TX=X. Die unreduzierte Komposition ist immer X. Für eine nichtfixierende historische Drehung ist der komprimierte Zyklus also nicht identisch; ein konstruktives quantitatives >0 benötigt zusätzlich nachgewiesene Apartness. Das Ergebnis ist ein Kompressionsdefekt, nicht Holonomie einer intrinsischen Verbindung, nicht Zeitentwicklung, keine Lorentz-Metrik. Der projektive Abstand nach Normierung ist eine getrennte Frage. Insbesondere folgt aus einem Energieverlust nicht zwingend eine Änderung der projektiven Richtung.

Zum früheren Orientierungsthema: Wird neben den Daten auch P durch einen ambienten isometrischen Isomorphismus F mittransportiert, ist P'=FPF⁻¹ und P'F=FP. Die Energiebilanz ist dann dieselbe. Das ist ein algebraischer bedingter Transportbefund, keine bereits konstruierte Abbildung zwischen unseren konkreten Charts/Aritäten. Der bisherige Vorzeichentransport auf W liefert nicht automatisch eine solche ambient/chart-übergreifende Abbildung. J_ext²=−P bleibt unverändert; eine komplexe Struktur auf W⊥ folgt nicht.

## Schalenkopplung

Die neuen Kandidaten spezialisieren G594/G595/G596/G599 auf die Einblatt-Schalenmode A=r165ShellMode o t c [c]. Der Faktor a=r164MarkedShellReciprocal [c] ist 1/2. Die Schalenenergie ist 1−a=1/2. Für X mit eingehender Kantenkoordinate null gilt E(X,A)=(1−a) c_(t,c)(X). Insbesondere haben die tatsächlichen normierten Inkremente U_n die eingehende Koordinate null. Der Satz zur globalen Parseval-Reihe spezialisiert sich somit direkt auf deren aus dem Response hergeleiteten Kantenkoordinaten, nicht auf postulierte Schalenkoeffizienten.

Mathematische Auswertung (noch keine Lean-Formalisation der rationalen Vereinfachung): p=b+2≥2, q=p+n, C=p3bbProfileC. Bei einem Basiskind c, über p3az_pure_edge_closed bei leerem Wort, ist die Differenz der unnormierten Ausgangs-Kantenkoordinaten C(1/(q+1)−1/q). p3bb_increment_factor ergibt d_n=C²(1/(q−1)−1/q). Beide Faktoren sind für q≥2 definiert; C>0 folgt aus p3bb_profileC_pos, und die Normierung aus p3f_unit_scale_certificate. Daher a_n²=(q−1)/(4q(q+1)²). Keine Aussage für ein beliebiges nicht im Basisalphabet liegendes Kind. Mit 4a_n²=−1/q+1/(q+1)+2/(q+1)² folgt für N≥0:

2Σ_{n<N}a_n²=Σ_{m=p+1}^{p+N}1/m²−1/(2p)+1/(2(p+N)).

a_n²≤1/(4q(q+1)), also Schwanz ≤1/(4(p+N)). Das liefert eine konstruktive rationale Auswertung mit Restschranke; im Limes κ(p)=‖PA‖²/‖A‖²=Σ_{m>p}1/m²−1/(2p). Klassische Schreibweise ζ(2)−H_p^(2)−1/(2p), ohne ζ als neue Grundlage. κ(p)>0 folgt aus der ersten positiven Summandenschranke; κ(p)≤1/(2p), κ(p)→0. Das ist die Projektion einer konkreten Schalenmode, kein Naturparameter. Für die formal geschlossene κ-Fassung fehlen noch die Vereinfachung der realen Koeffizienten mit dem Normierungssatz, der rationale Teleskopsatz und der konstruktive Grenzwerttransport. Die neue Kandidatenkette schließt diese noch nicht.

## Gegenprüfung und Grenzen

EXACT_CHECK.py: 16480 exakte rationale Prüfungen. Finite Modelle mit W∩F={0}, F eine ausgewählte Rahmenebene, nicht der gesamte endlichdimensionale Raum; zufällige rationale S,T und rational parametrisierte orthonormale Drehungen; Identität, Defekt und Rückkehrkriterium. Skalaridentitäten unabhängig als Quotient von rationaler Kanteninkrementformel und Inkrementenergie, Teleskop und Restabschätzung. Keine Aussage über den Lean-Kernel und keine erneute Verifikation der tatsächlichen Ω-Potentialdefinitionen. M6 (ohne Isometrievoraussetzung) ist falsch; Gegenbeispiel der Vorrunde bleibt mathematisch, Ω-Version nicht kernelgeprüft. N3 (NodupL im Budget) und N6 (k+1 statt k+2) bleiben offen. Die naive Schwanzaddition liefert mit k+1 nur 2 ε_k, nicht ε_k; kein Gegenbeweis gegen den konkreten feineren Modulus. Rev48/196/289 bleiben offen. Kein Vollrelease.
