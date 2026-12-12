# R54 · Mathematische Herleitungen und kritische Randfälle

## A. Konkrete Clifford-Untergruppe und gespaltene Homomorphie

Quellen: `CliffordShell.lean` definiert das wirkliche Element `uS` und seine Potenzen `upow`; die bereits kernelgeprüften R51-Sätze beweisen `upow (n+m)=upow n·upow m`, entsprechend `nupow` für das andere Element `−uS`. R53 verifiziert dessen exakte Ordnung fünf.

Der neue Lean-Entwurf verwendet keinen von außen vorausgesetzten abstrakten C10-Gruppenträger. Er **definiert** zuerst `r54UPowerCarrier := TreeN / (n∼m ⇔ upow n=upow m)`. Die induzierte Multiplikation `[(n)]·[(m)] := [(n+m)]` ist nur wohldefiniert wegen des tatsächlich vorhandenen Potenzadditionssatzes. Inversen entstehen aus `u¹⁰=1` konkret durch `[(n)]⁻¹ := [(9n)]`. Dies liefert als Kandidat eine Kommutativgruppe, deren Auswertungsabbildung injektiv und multiplikativ ist.

Für die Potenzen von `−u` entsteht der zweite Quotient `r54NUPowerCarrier`; die wohldefinierte Abbildung `f([n]_u)=[n]_{−u}` verwendet die Identität `(−u)^n=u^(6n)`. Ein Kandidat zeigt Multiplikativität und Surjektivität. Die Abbildung `s([n]_{−u})=[6n]_u` ist wohldefiniert, multiplikativ und `f∘s=id`. Die Restklassenrechnung für `C10→C5` ist exakt getestet, aber noch **nicht** mit der eigentlichen Quotientenstruktur verbunden. Die **Gleichheit des tatsächlichen Kerns mit `{[0],[5]}` ist weiterhin offen**; insbesondere darf keine Kardinalität des Quotienten als Eingangsaxiom verwendet werden.

## B. Vollständigkeit ohne umbenannte Assembly-Hypothese

Die bestehende Sequenzapproximation lautet `TreeR.seqApprox_of_choice : TreeR.ChoiceNN → TreeR.SequenceApprox K`. Die Kanten sind über `r26EdgeDecode/r26EdgeIndex` konstruktiv kodierbar; `Scalar.pairDec/r31PairIndex` kodiert Indexpaare. Die `pairDec_le`-Aussage gibt für `m=r31PairIndex(k,n)` den Fehlerindex `n≤m`. Aus `RClose(f_m,ofQ(q_m),eps m)` folgt daher `RClose(f_m,ofQ(q_m),eps n)`.

Genau damit liefert die Wahl **einer einzigen** rationalen approximierenden Folge `q:TreeN→QStar` ein getracktes `OmegaPinnedRealEdgeApproxData V` für alle Zeit-Kanten-Indexpaare gleichzeitig. `omegaPinnedRealEnergyCauchy_gradientLimit_of_approxData` konstruiert daraus den Grenzgradienten. Der vorhandene Äquivalenzsatz `omegaPinnedRealEnergyCauchy_strongExists_iff_gradientExists` liefert starke gepinnte Konvergenz. Diese Ableitung ist als `R54PinnedCompletionOfChoice.lean` formuliert, nicht kernelgeprüft.

**Keine versteckte unabhängige Existenzbehauptung:** `ChoiceNN` ist eine **explizit nichtkanonische** Prämisse; das Ergebnis ist eine bedingte konstruktive Vollständigkeit. Daraus folgt weder die unbedingte Vollständigkeit noch die sequentielle Vollständigkeit des benannten Haar-Quotienten. Letztere benötigt eine zusätzliche Darstellung der Cauchyfolge durch kompatible benannte Stufen und deren gemeinsame Diagonalmoduli.

## C. Coxeter-Haar – Markierung und exakte Ordnung

Das vom externen Host geprüfte R53C-Modul `FiveEdgeOperatorLaws.lean` beweist für *jedes gegebene* `FiveEdgeMark M` die Identität `ambientSignedCycle_fifth`, Paarungsisometrie und die Verschränkung der markierten Schalenkarte mit `coxF`. Als neuer *ungeprüfter* Schritt verwendet `R54MarkedCoxeterNontrivial.lean` die erste Kanteneinheit und zeigt, dass `readFive (T(writeFive e0))` den ersten Koordinatenwert von `1` auf `0` ändert. Zusammen mit `T⁵=id` und Primzahl fünf kann man (unter vollständiger Gruppendefinition) exakt Ordnung fünf ableiten. Auch diese weitere Gruppenidentifikation ist im neuen Lean-Satz noch nicht formal ausgesprochen.

Ein globaler Haar-Operator ist **kein** Baumautomorphismus; weder die fünffache Ordnung noch die Isometrie beweisen eine intrinsische Auswahl der Kanten, einen natürlichen Transport zwischen Markierungen, eine stetige 1-Parametergruppe oder Spektraltheorie.

## D. Weitere exakte Prüfung

Die Kontrollrechnung `TESTS/exact_groups.py` überprüft alle 100 Additionspaare der Restgruppen `C10→C5`, die Teilmenge `{0,5}` als Kern, den expliziten Schnitt `s(j)=6j (mod 10)` sowie seine Homomorphie. Diese Rechnungen sind **endliche Modelle** der Zielaussage, keine Beweise über den in Lean neu konstruierten Quotienten.

## E. Scope- und Axiomgrenzen

Alle alten produktiven mathematischen Quellen sind byteidentisch. Die vier R53/R53C-Quellen sind extern auf dem Host einzeln kernelgeprüft; erst der gemeinsame R54-Lake-Build prüft ihre Zusammensetzung. Die drei R54-STAGED-Dateien sind komplett ungetestete Lean-Kandidaten. Weder `r54CliffordGeneratedGroup` noch `r54_global_pinned_complete_of_choice` sind deshalb als Kernel-PASS zu behandeln.
