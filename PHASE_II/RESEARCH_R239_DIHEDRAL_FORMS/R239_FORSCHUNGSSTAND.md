# R239 – Reflexionsfamilie, Parität und Halbtransport

## Evidenz und Status
R238: beide Hostpatches übernommen; alle drei Prüftexte und ExpectedProfiles byteidentisch regeneriert; Originalvalidatoren 414/427/433 und je sieben SHA256SUMS-Einträge geprüft. R238C: Originaldatei unverändert übernommen, Hostprüftext beginnt mit vollständigem R238-all-Prüftext und enthält die Originaldatei; alle 436 Axiomprofile einschließlich der drei Ergänzungen anhand der ausgegebenen Namen und Axiome abgeglichen. Kein eigener Lean-Lauf. Isolierte Hostprüfung ist keine produktive Integration.

## Mathematik
Schreibe L=2P−I, L′=2Q−I, T=LL′. R238C beweist LT=L′. Definiere M_k=LT^k und F_k(X,Y)=E(X,M_kY) für k im vorhandenen TreeN. Keine neue Zahlstruktur. Aus LT^k=T^(−k)L folgt M_k²=I; Energieerhaltung aus G563/G565. Gleichheit der Formen impliziert Gleichheit der Spiegelungen per Paarungsextensionalität, also Gleichheit der Zeugenbahnpunkte nach Anwendung von L. R236 liefert k=j. F_k ist nichtausgeartet. Die Verschiebung lautet F_{k+2n}(X,Y)=F_k(T^n X,T^n Y). Damit entsprechen die geraden Indizes der R238-Bahn und die ungeraden den Pullbacks der ternären Form. FiveSq.tn_parity und FiveSq.z_even_ne_odd liefern Ausschöpfung und Disjunktheit. Dies sind Kandidaten für 12 öffentliche Sätze in ReflectionFamily; die Formulierung erfasst alle nichtnegativen Indizes, nicht bereits eine Lean-Implementierung der gesamten zweiseitigen Gruppenstruktur.

## Diedergruppe, informeller Beweis
Für ganzzahlige k entstehen T^k und LT^k; die Reflexionsrelation LT^k=T^(−k)L reduziert jedes Produkt auf diese Normalformen. Die T-Potenzen sind paarweise verschieden wegen R235. Die LT-Potenzen sind es ebenfalls. Eine Gleichheit L=T^k würde T^(2k)=I erzwingen, daher k=0, also L=I, im Widerspruch zur Wirkung auf V. Damit ist die erzeugte Gruppe isomorph zur unendlichen Diedergruppe, Z ⋊ C2 (Inversion). Auf den Reflexionsformen wirkt T durch Verschiebung um zwei; im zweiseitigen Orbit existieren genau zwei Konjugationsklassen von Reflexionen (gerade/ungerade), weil auch L die Parität erhält. Bei nur nichtnegativen Iterationen sprechen wir von zwei disjunkten Teilbahnen, nicht von vollständigen Gruppenorbits. Die Einbettung signierter Exponenten und Gruppenisomorphie sind noch nicht in Lean. Der Begriff Aritätsklasse wäre missverständlich: Parität klassifiziert Reflexionen des konkreten Projektorpaars, nicht beliebige Aritäten oder alle Sektoren.

## Halbtransport
H auf P55-Ebene mit H²=T und H Q=P H. Der neue Kandidat r239_half_pullback zeigt g_bin(HX,HY)=g_ter(X,Y) auf dieser Ebene. Ein privates Polynomzertifikat reduziert die linke Seite auf x(cu−sv)−y(su+cv), mit c=a²−b²,s=2ab aus R237. Die Halbwirkung transportiert auf der Ebene zwischen beiden Klassen; keine globale reelle Wurzel auf dem −1-Anteil konstruiert. Mathematisch gilt auf der Ebene H^(−1) M_k H=M_(k+1), woraus die Klassenvertauschung folgt. Die vollständige iterierte Halbtransportformel ist noch nicht Lean.

## Grenzen und nächster Angriff
Keine physikalische Zeit, kein autonomer Metrikwandel; Formen sind Pullbacks und isometrisch äquivalent. Insbesondere sind Paritätsklassen keine neuen Aritätsstufen. Keine Rückkehr der ganzen Zeugenbahn; noch keine zeitliche Kopplung an omegaHeight. Die Hauptaufgaben bleiben allgemeine gekreuzte Sektorpaare, globaler Translationslift, lokale Lorentz-(1,3)-Brücke, kontinuierliche Gruppe. R228QFormTail bleibt unverändert parallel. Nach R239 wieder verbreitern statt nur P55-Algebra fortsetzen.

## Prüfungen
13 neue öffentliche Lean-Kandidaten; kein Kerneltest verfügbar. Symbolische Identität des Halbtransports unabhängig expandiert; R239_Exact.py prüft Halbtransport, Reflexionsrelation, signierte Produkte und 41 verschiedene Reflexionsoperatoren in einem exakten endlichen Modell; Gegenmodell endlicher Ordnung 3 zeigt, warum unendliche Ordnung für Klassentrennung wesentlich ist. Hostmodi base 436, forms 448, all 449. Keine Produktionsintegration; nur vorhandene Typen, Definitionen und Hilfslemmata.

## Hostabschluss
R239 alle drei Modi (436/448/449) ohne Patches hostbestätigt. R239C weitere 3 Profile, isoliert hostbestätigt. Hostquelle unverändert. Noch keine produktive Integration.
