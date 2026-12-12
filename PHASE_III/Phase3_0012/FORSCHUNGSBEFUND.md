# CNNA Phase III · 3.0012

## Provenienz und Status

3.0010: 45 Deklarationen produktiv bestätigt. 3.0011: 77 Deklarationen nach zeilenerhaltendem `mul_neg`-Patch isoliert kernelgeprüft, in diesem Paket für die produktive Integration registriert. Neue Hostbasis aus der 3.0011-Integration: SHA-256 `01568861931c1b188780d0a2db18aaafcc38cc5d866a76d145fe15f94305483c`. Letzter Vollrelease 3.0004. 54 neue öffentliche Deklarationen in fünf isolierten Kandidatenmodulen. Kein lokaler Lean-/Lake-Lauf. Die neuen Kandidaten dürfen nicht als kernelbestätigt in Registry oder T/V-Graph geführt werden.

## A. Partielle komplexe Struktur auf H

Für festes o,b,x::rho sei V der bestehende Quotienten-Paarraum, R seine injektive Realisierung in H, e_i die bestehende normierte Inkrementfamilie. `p3lComponent X A` bedeutet E(e_i,X)=E(e_i,R A) für alle i. `p3lJExt X Y` bedeutet, dass es eine solche Komponente A gibt und Y=R(J A). Keine Auswahl eines Repräsentanten und keine totale Projektionsfunktion.

Nach p3j_component_tail_iff ist der Definitionsbereich genau die Menge der X mit existierendem explizitem Koeffizientenschwanzmodulus. Die Komponente ist eindeutig. Der Bereich ist reell-linear, der Graph von J_ext ist skalarverträglich und additiv. Auf diesem Bereich gilt relational J_ext² X = -R A. Für X=R A ist dies -X; auf dem orthogonalen Komplement ist es 0. Die Pythagoras-Identität ergibt E(X,X)=E(J_ext X,J_ext X)+E(X-R A,X-R A). J_ext ist schief bezüglich E. Die starke Konvergenz von J_n und J_n² folgt aus den vorhandenen Präfixgrenzen. Kein unbedingtes H→V und kein universeller Vollständigkeitssatz.

Lean-Kandidaten: ComponentExtension, insbesondere p3l_JExt_domain, _square_unique, _skew, _energy, _strong, p3l_global_J_square_component und _strong. Der Graph ist absichtlich relational, da die Existenz in Prop allein keine Wahlfunktion liefert.

## B. Endliche Kompression und starke Dichtheit

Für einen reell-linearen T:V→V mit quadratischer Lipschitzschranke K (d²(TA,TB)≤K d²(A,B)) und geraden Präfix F_n definiert p3lCompressionExpr die tatsächliche endliche Response-Summe über i,j∈F_n mit Koeffizienten E(e_j,T e_i). Die globale Matrixeinheitsformel liefert auf V exakt P_{2n} T P_{2n}. Die aus 3.0002 bekannte Projektionsfehlerzerlegung gibt den schärferen quadrierten Fehler:

    ||T X-P T P X||² = ||P(TX-TPX)||² + ||(1-P)TX||²
                       ≤ K ||X-PX||² + ||TX-P TX||².

Beide rechte Terme besitzen für festes X durch die vorhandenen Präfixgrenzen einen Modulus. Eine rationale archimedische Majorante für K und Halbierung von epsilon liefern den Konvergenzbeweis. Damit ist die starke Dichtheit der auf V eingeschränkten V-invarianten erweiterten Response-Algebra im Raum beschränkter reell-linearer Endomorphismen von V mathematisch abgeleitet. `p3l_compression_strong` ist der Lean-Kandidat für die konkrete Approximationsfolge. Keine globale H-Dichtheit, keine Operatornormdichtheit, keine Gleichmäßigkeit in X. Schon T=Id zeigt den Unterschied: endliche Präfixe haben Normfehler 1.

## C. Kommutant

Wenn T:V→V skalarverträglich ist und mit allen M_{ji} kommutiert, ergibt Auswertung von T M_{0i} A = M_{0i} T A an der 0-ten Koordinate unmittelbar c_i(TA)=c_i(A)c_0(T e_0). Koeffizientenextensionalität ergibt T=a Id. Keine Stetigkeitsannahme erforderlich. Umgekehrt kommutieren die Skalarmultiplikationen mit allen reell-linearen Operatoren. Deshalb kann eine reelle komplexe Struktur nicht mit der gesamten erweiterten Matrixalgebra kommutieren (a²=-1 unmöglich). Dies widerlegt nicht die Existenz von J in der Algebra oder ihrem starken Abschluss; Mitgliedschaft und Kommutant sind verschiedene Aussagen. [Korrektur 3.0013] Die Auszeichnung relativ zur geordneten Genesis wird durch diesen Kommutantensatz nicht widerlegt; siehe Phase3_0013/GENESIS_CORRECTION.md. Kandidat p3l_matrix_commutant_scalar; der Ausschluss eines komplexen Skalars ist die mathematische Folgerung. Kein globaler H-Kommutant behauptet.

## D. Quaternionen, Clifford und Lie

`p3lBivExpr` setzt die vier Zeilen der vorhandenen `Cliff.actG 1 1 1 1 B` mit den globalen Matrixeinheiten um. Ziel p3l_eval_biv ist globale Gleichheit mit r175BivAction auf p3fFrame4; damit sind vorhandene Treue-, Bracket- und Zentralisatorresultate wiederverwendbar (G644, G646, G647). Die Vorzeichen sind relevant: p3fFrame4Complex verwendet (y2,-y1,y4,-y3), die positive Paarrotation dagegen (-y2,y1,-y4,y3). Die an der positiven Genesisorientierung ausgerichtete Darstellung J=-(E12+E34) und I=-E13+E24 hat die Wirkungen J=(-y2,y1,-y4,y3), I=(-y3,y4,y1,-y2). Es folgen I²=J²=(IJ)²=-id und IJ=-JI auf dem Viererträger. Auf H sind die entsprechenden Operatoren null auf dessen orthogonalem Komplement; keine globale Quaternioneneinheit. Die neuen Koordinatenidentitäten sind Kandidaten. Der alte Zentralisator r175Centralizer_iff betrifft dieselbe Bivektorstruktur (Vorzeichen von J ändert die Nullbedingung nicht). Allgemeine endliche so/u-Klassifikation und Dimensionssätze bleiben eigene Beweispflichten; Spin/Cover verlangt eine Rotorgruppe mit Abbildung, Bild und Kern. Keine ausgezeichnete Arität oder physikalische Eichgruppe.

## E. Erweiterung des Reihenraums durch den Ahnenrest

Z=U-L ist orthogonal zu V und nicht null (Bestand). Setze Z_n=U-Y_n und C_n=Id-Q_n. Der bereits vorhandene Rang-eins-Spektralprojektor B ist |U><U|/N, N=E(U,U)>0. Somit gilt auf ganz H:

    N C_n B C_n = |Z_n><Z_n|.

Das ist ein endlicher tatsächlicher Response-Ausdruck, nicht eine neue primitive Operation. `p3l_eval_residual_rank` formalisiert diese Identität; `p3l_residual_tail_orthogonal` und `_distance` verbinden sie mit der alten exakten Restenergie. Mit A_n=L-Y_n gilt Z_n=Z+A_n, E(Z,A_n)=0, B_n=||A_n||²→0. Setze z=||Z||². Aus CS folgt für alle X:

    ||(Z_n⊗Z_n-Z⊗Z)X||² ≤ 2 B_n(2z+B_n)||X||².

Herleitung: Differenz = A_n⊗Z_n+Z⊗A_n. Norm der Summanden ≤√B_n √(z+B_n)||X|| bzw. √z √B_n||X||; (a+b)²≤2(a²+b²). Das liefert eine explizite gleichmäßige Schranke. Die Normgrenze ist damit mathematisch hergeleitet, nicht als Kernelsatz formalisiert. Die Operatoren Z_n⊗e_i entstehen ebenso aus N s_i C_n B F_i, ihre adjungierten aus N s_i F_i B C_n. Ihre Normgrenzen Z⊗e_i und e_i⊗Z eröffnen die Matrixalgebra auf W=V⊕R Z; das sind nächste zu formalisierende Brücken. Auf W hat Z genau eine zusätzliche Richtung. Eine energieerhaltende komplexe Struktur, die J auf V fortsetzt und W invariant lässt, müsste die eindimensionale Restgerade invariant lassen; dort ist Quadrat -Id unmöglich. Zusätzliche orthogonale Richtungen wären nötig. Keine globale H-Vollständigkeit vorausgesetzt.

## F. Reflexionsgruppe, Transport und Holonomie: Grenzen

Die bisherige Erzeugung verwendet assoziative Algebra mit realen Skalaren, nicht bloße Produkte von Reflexionen. Auf W sind die tatsächlichen Q_n invariant und P wirkt als Rang-eins-Projektion auf U (mathematische Fortsetzung von den dichten Präfixen und Z; noch zu formalisieren). Jede endliche Reflexionswortfolge in P und Q_n hat einen endlichen maximalen Schnitt. Auf dem dazu orthogonalen Teilraum, der zusätzlich orthogonal zu U ist, wirken alle verwendeten Reflexionen als -Id (Q_n und P null), also das Wort als ±Id. Es existieren dort normierte endliche Kombinationen mindestens zweier Inkremente jenseits des Schnitts mit E(U,X)=0. Für diese X ist E(JX,X)=0. Folglich ist der Energie-Normfehler zwischen Wort und J auf V mindestens sqrt(2) (Werte im H). Dies schließt eine Operatornormapproximation von J auf V durch diese Wortfamilie aus, nicht die starke Approximation. Keine Aussage über beliebige andere Anker. Auf W kann J_ext wegen Z≠0 auch nicht starker Grenzwert globaler Isometrien sein. Der Zusammenhang zu den vorhandenen Transport- und Holonomiemodulen ist weiterhin offen; deren invariante Träger müssen getrennt nachgewiesen werden.

## G. Gegenprüfung, Wissensbasis

EXACT_CHECK: 39258 exakte rationale Assertions in endlichen Modellen. Einschließlich einer Projektion P mit zusätzlichem 0- und 1-Spektralanteil (B erst durch das Polynom Rang eins), Kommutanten-Koeffizientenidentität, Präfixkompression, quaternionischer Orientierung, Restoperatoren. Keine Ω-Simulation und keine Lean-Ausführung. 196 historische Reviewnotizen wortgleich erhalten. Neue sechs Binderklassen ungeklärt, kein Klassenpromotion. Graph nur um die 45 tatsächlichen hostexportierten Knoten und ihre 2283 T/V-Kanten ergänzt. H-HILBERT: 156 maximale Ziele, interner Kegel 4671; 30 redundante Ziele entfernt ohne Kegelverlust. H-ORDER-Überschneidung 3575. Rev48 und 289 historische Theoremzuordnungen offen.
