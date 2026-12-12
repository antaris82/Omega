# R228 – Feste P55-Kompression und allgemeine Korrekturstufe

## Status
R227 isoliert hostbestätigt: 17/17 Profile, drei axiomfrei, eines propext, 13 propext/Quot.sound. Sechs Hostlog-Prüfsummen erfolgreich geprüft, regenerierte Prüfdatei bytegleich. R228 nach vier Patches isoliert hostgeprüft: q 10, density 11, classification 58 einschließlich R227; regenerierte Prüfdateien byteidentisch, Validatoren bestanden. Keine Produktivintegration, kein neuer Kernelgraph. Kein historischer Graph, kein Hostlogarchiv im Vollprojekt.

## Fester P55-Operator
A = P_a P_d P_a, l = 1/8. `r228AnglePoly` bezeichnet A³−(1+l)A²+lA. Unbedingter kernelgeprüfter Satz `r228_P55_annihilating_polynomial` für jeden U des bestehenden benannten globalen Haar-Energieraums. Kein vorausgesetzter Dichtesatz oder eine angenommene Zerlegung des Trägers.

- `R228_SectorFiniteDensity.lean` (11 öffentliche Sätze): G543/G547 endliche benannte Stufen, G476 starke Lift-Approximation, G549 exakte Energie, G552/G556 Projektionsgesetze; Quotienteninduktion auf einem einzelnen Element, G550/G557 definitive Paarung. Selbstadjungiertheit des Polynoms (G569) und Bild im fixierten Sektor erlauben den Übergang von endlichem Verschwinden zu globalem Verschwinden ohne Auswahl einer Folge von Quotientenvertretern.
- `R228_FiniteBlocks.lean` (9): Transport endlicher Addition und Gleichheit, Reanchoring der Blöcke über allgemeinen Lift und G556; Klassifikation der Blöcke unter beiden binären Kindern über R227.
- `R228_P55Classification.lean` (21): balancierte binäre Wurzelamplitude eindimensional, Wurzelblock ist ein Vielfaches von G575/P55. Jeder andere Block liegt unter einem Kind. Konstante Potentiale verschwinden durch Pinning. G446 Blockzerlegung, additives Polynom verschwindet auf allen Komponenten; Abschluss mittels Dichte.

41 neue Klassifikationssätze sind im kombinierten isolierten Hostlauf kernelgeprüft. Die Polynomidentität ist bewiesen, nicht automatisch ein allgemeiner Spektralsatz oder Rang eins.

## Parallelauftrag q an Claude
`R228_ParametricCorrection.lean` (10 isoliert hostgeprüfte Sätze): q = b+3 (`TreeN`), q-Sektorindexparameter b+1. Auf Ebene n: t_n = 2^(-n)/(4(q−1)), alpha_n=(q−2)t_n auf ausgewählten binären Kindern, beta_n=−2t_n auf übrigen Kindern. Konstante = 1/(2(q−1)). Tabelle als Konstante plus zwei Deltaterme, Balance aus vorhandenen endlichen Summen. `r228QWord` verwendet ArityEmbedding, Schichten aus Bildern binärer Wörter; Trunkierungen aus Haar-Blöcken. `r228QStage` nimmt die explizit offene Prämisse `R228QFormTail`; keine unbedingte vollständige Stufe.

Mathematische Schwanzabschätzung: 2^n Blöcke pro Ebene; Amplitudenquadratsumme je Block 2q(q−2)t_n². Spektralgewicht (q−1)/q ergibt Schichtenergie (q−2)/(8(q−1)) 2^(-n). Gewicht q^(-n−1) ≤ 1/q im Koeffizientenanteil, also höchstens 1/(q−1) mal Spektralanteil. Gesamte Formquadratsumme pro Schicht ≤ (1/8)2^(-n), Schwanz ab i ≤ (1/4)2^(-i) ≤ eps i. In Lean über G449/G464 und R96C Kreuzterm/Teleskop beweisen. Normalisierung gegen R96C und allgemeine Gewichtsdefinitionen prüfen, bevor Spezialisierung beansprucht wird. Anschließend q-Spur und skalierte binäre Stufe beweisen. Keine Vermischung mit festem Paar.

## Unabhängige endliche Evidenz
`R228_IndependentDirichlet.py` löst endliche Baum-Dirichletgleichungen durch rationale Elimination innerer Knoten, berechnet P_a P_d P_a auf Blattpotentialen modulo Konstanten. Eigenwert aus berechneter Matrix, keine angenommene Haar-Rang-eins-Struktur. 13 Matrizen, p=2,3, q=3,4, k=1,2; Rang A(A-I)=1, exaktes kubisches Polynom, Nullräume und innere Eigenwerte, Knoten-Harmonie geprüft. Endliche Werte nähern sich in der Stichprobe der Kandidatenformel; kein Beweis des unendlichen Grenzübergangs. p=2,q=3,k=1,N=2,3,4,5: 1/18, 11/126, 17/162, 575/5022. Sympy nur Modellabhängigkeit.

## Host
```
bash PHASE_II/RESEARCH_R228_P55_CLASSIFICATION/host_check_R228.sh /tmp/r228_q q
bash PHASE_II/RESEARCH_R228_P55_CLASSIFICATION/host_check_R228.sh /tmp/r228_density density
bash PHASE_II/RESEARCH_R228_P55_CLASSIFICATION/host_check_R228.sh /tmp/r228_classification classification
```
10, 11, 58 Profile (Klassifikation inkl. 17 R227). Getrennte Ausgabeverzeichnisse außerhalb des Projekts. Optional: `python3 PHASE_II/RESEARCH_R228_P55_CLASSIFICATION/R228_IndependentDirichlet.py` (Sympy). Kein Gesamtbuild oder Releaseaudit durchgeführt.
