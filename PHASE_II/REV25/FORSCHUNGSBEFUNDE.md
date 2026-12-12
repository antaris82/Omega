# Phase IIc – Mathematische Prämissenbefunde

## 1. Quantitative Reichweite und Unterscheidungen

| Kopfklassifikation | Rev24 | geprüfte Kopfentscheidung dieser Runde | nach Bestätigung aller weiteren Vorschläge |
|---|---:|---:|---:|
| kanonisch im relativen Geltungsbereich | 135 | 217 | 388 |
| nichtkanonischer Zusatzvertrag | 34 | 36 | 36 |
| ungeklärt | 725 | 641 | 470 |
| Summe | 894 | 894 | 894 |

Die 84 geänderten Kopfentscheidungen betreffen 4.390 Bindervorkommen. Das bedeutet ausdrücklich nicht, dass diese 4.390 konkret eingesetzten Voraussetzungen vollständig semantisch geklärt wären. Eine Kopfentscheidung beantwortet die Frage nach der Art des Trägers oder Prädikats; die konkrete Erfüllung, Notwendigkeit, Invarianz und Verwendung in der Schlussfolgerung sind eigene Fragen.

470 Klassen bleiben auch nach den weiteren 171 Vorschlägen offen: 176 strukturierte Datenträger, 138 analytische oder spezielle Verträge, 75 Symmetrie-/Geometrie-/Transportverträge, 56 kontextabhängige Funktions-/Typparameter, 25 generische logische Köpfe. Diese Zahlen bezeichnen Klassen, nicht unabhängige mathematische Probleme. Besonders `Eq`, `∀→Eq`, `Exists` können sehr unterschiedliche Voraussetzungen ausdrücken.

## 2. Vorhandene Herleitungsketten wiederverwendet

### Finite Response

`omegaFiniteFreeResponse_exists_all_finite_independent` liefert für beliebige endliche Terminallisten und rationale Daten ein Paar U,E. `omegaFiniteFreeResponse_unique` liefert Eindeutigkeit von U,E unter nichtleerem Rand; `omegaFiniteFreeResponse_unique_energy` benötigt diese Nichtleerheit nicht. `omegaFiniteFreeResponse_empty_potential_nonunique` liefert zwei verschiedene Potentiale bei E=0 und leerem Rand. Aus `omegaFiniteFreeResponse_solve_data_correct` und `omegaFiniteFreeResponse_solve_anchor_independent` folgt, dass die tatsächliche berechnete Lösung auf nichtleerem Rand nicht vom gewählten Randanker abhängt.

183 direkte Response-Binder und 15 Binder mit quantifizierter Response-Kopfklasse lassen sich nun gezielt überprüfen. Ein gegebener Lösungszeuge U,E ist weiterhin an die Spezifikation gebunden; zusätzliche spezialisierte Sätze über das berechnete U,E können ohne neue Existenzannahme formuliert werden. Keine universelle Eindeutigkeit bei leerem Rand.

### Abschlussprinzipien

`CauchyPointApprox K` entspricht laut `cauchyPointApprox_iff_locatedChoice` exakt `LocatedChoice K`. Letzteres ist laut `locatedChoice_iff_seqApprox` bzw. `locatedChoice_iff_seqLifting` äquivalent zu SequenceApprox bzw. SequenceLifting. `FormClosed b` ist laut `formClosed_iff_l2` äquivalent zu `CompComplete (l2Form b)`. `l2_denseCodes` ist vorhanden; `formClosed_of_locatedChoice'` zeigt die Herleitung aus LocatedChoice QStar, während `l2_scalar` skalare UnrestrictedCompleteness folgt. R201 charakterisiert skalare Vollständigkeit genau durch starke Vollständigkeit einer einzelnen Kante bzw. bei gemeinsamem endlichem Gradiententräger. Die Umkehrung von der skalaren Vollständigkeit zur beliebigen l2-Vollständigkeit folgt nicht daraus.

FormClosed und CauchyPointApprox sind damit im aktuellen Bestand explizit als noch nicht allgemein hergeleitete Zusatzverträge einzuordnen. Die beiden Kopfklassen bleiben Gegenstand mathematischer Forschung; ihre Gleichwertigkeit mit anderen Prinzipien beweist nicht deren unbedingte Gültigkeit.

## 3. Neuer mathematischer Kandidat IIc-02: FinPotChoice

**Behauptung.** Für jedes b (einschließlich 0) gilt `FinPotChoice b ↔ TreeR.ChoiceNN`.

**Herleitung.** Im Projekt ist FinPot b ein Objekt aus Funktion fn, Stützliste supp und einem Beweis vanish. Die Liste muss nicht duplikatfrei sein. Definiere W(n) als Nullpotential mit n Kopien des leeren Wortes in seiner Stützliste. Die Vorschrift R(u)=countL u.supp liefert R(W(n))=n. Ein beliebiges Auswahlproblem P(k,n) auf TreeN wird daher auf das Auswahlproblem P(k,R(u)) auf FinPot b zurückgezogen. Die pro k existierenden W(n) liefern die notwendige Existenz, die ausgewählte Folge u_k liefert n_k=R(u_k). Dies ist die Hinrichtung, kein vorausgesetztes Auswahlprinzip zusätzlich zu FinPotChoice.

Für die andere Richtung zu u dessen exakte Liste `mapL (fun v => (v,u.fn v)) u.supp` bilden, ohne Deduplikation. `lookupQ_map_mem` zeigt für jeden enthaltenen v die Funktionsgleichheit; `lookupQ_map_not_mem` zusammen mit u.vanish zeigt sie außerhalb. Die Projektion der codierten Liste auf die erste Komponente ist exakt u.supp; die Beweisfelder sind proof-irrelevant. Also ist `codeFinPot` auf dieser Liste strukturell gleich u, nicht nur FinPot.Eqv. Aus `decCoefList_surj` wird ein surjektiver totaler Decoder TreeN → FinPot b. `choiceInto_of_decoder` überträgt ChoiceNN unmittelbar. Kein allgemeiner Quotientenrepräsentant muss als Funktion gewählt werden.

**Grenzen.** Der Rückgewinnungstest über countL ist nicht invariant unter FinPot.Eqv: alle W(n) stehen für das gleiche Nullpotential. Die Stärkecharakterisierung betrifft daher das tatsächlich definierte `FinPotChoice`, das über beliebige Prädikate auf der mit Stützliste ausgestatteten Struktur quantifiziert. Ein entsprechender Satz für extensionalen FinPot-Quotienten wird nicht behauptet. Für BaryChoice bei gegebenem c : Child b liefert `adv_baryChoice_iff_choiceNN` die Äquivalenz zu FinPotChoice. Für b=0 gilt dagegen BaryChoice unbeschränkt, da `baryPtE_zero_arity_eq` den Einpunktfall beweist. Der Unterschied kommt aus der Trägerdefinition, nicht aus einer angenommenen Ausnahme vom Auswahlprinzip.

**Lean-Status.** Sechs Hauptsatzkandidaten im neuen Modul `LocalStar.FinPotChoiceRetract`, auf konkret gelesenen und im aktuellen Hostexport vorliegenden Schnittstellen aufgebaut. Kein lokaler Kerneltest. Axiome werden beim vorgesehenen gezielten Hostlauf geprüft; keine neue kanonische Wahlannahme im Satzkopf.

## 4. Offene Transportfrage IIc-04

In `r188Complex_intertwine` sind vier Gesetze ausdrücklich vorausgesetzt: T erhält Differenzen, Skalarmultiplikation und beide Reminimisierungsoperatoren. Der Satz folgt durch Einsetzen dieser Gesetze in die Definition des Kommutatoroperators. Die zwei Reminimisierungsbedingungen sind im Binderreview konkret markiert; Linearität ist ebenfalls ein relativer Vertrag, aber beweist diese zusätzlichen Bedingungen nicht. Ein totaler eindeutiger Kegelchart (`r188ChartRel_total`, `_unique`, `_step`) liefert noch keinen beliebigen globalen Response-Transport. `r188Complex_rebase` ist ein tatsächlich bewiesener Spezialfall. Der nächste mathematische Schritt ist für ein gegebenes Chart die Erhaltung der Energien und anschließend beider Projektoren separat zu prüfen, einschließlich eines möglichen Spektralgegenbeispiels.

## 5. Getrackter Haar-Rand IIc-05

`omegaHaarTrackedBoundary_iff_balanced` charakterisiert Randzugehörigkeit durch eine balancierte Namensrepräsentation, `omegaHaarTrackedBoundary_iff_finite_approx` durch endliche Approximation. Die Operatorgraph-Äquivalenzen charakterisieren den Graphen im bereits getrackten Rand und die Definitionsmenge durch das Bild des entsprechenden Resolventen. Diese Charakterisierungen sind nicht als All-Domains-Resultat umzudeuten. `OmegaHaarNamedEnergyCompletion` tritt in 808 Datenbindern auf (435 Sätze; 890 Theoreme über die direkte/transitive Abhängigkeitsnavigation einschließlich Ausgangssätzen). Die Abhängigkeitszahl ist keine Zahl von Sätzen, die eine bestimmte zusätzliche mathematische Annahme erben. Der Träger und seine Aliase bleiben daher besonders zu untersuchen.

## 6. Weitere Fronten

- Vorhandener `omega_lpo_of_rational_bounded_monotone_modulus` liefert Modulusprinzip → LPO. Für eine Rückrichtung muss die zusätzlich benötigte Moduluswahl separat konstruiert werden; eine generische Existenz von Grenzwerten reicht konstruktiv nicht. Nicht mit einer konkreten Responsefolge verwechseln.
- Für 894 Klassen wurden Rollen und für 6542 tatsächliche Binder Einzelfallbefunde gespeichert. 364 Einzelfälle betreffen als Transport-/Operator-/Chart-Gleichungen markierte Voraussetzungen; 2 sind explizit als zusätzliche Projektor-Transportverträge entschieden. Die 364 Fälle sind Suchhinweise, keine 364 bewiesenen neuen Obstruktionen.
- Die wörtlichen Typvorkommen `OmegaNode TreeN.zero` (3708 Sätze) und `LocalStar.four` in Typkonstanten (1149 Sätze) markieren Geltungsbereiche. Diese Zahlen sind syntaktisch; sie beweisen weder, dass andere Sätze davon unabhängig sind, noch eine kanonische Selektion dieser Parameter.

Der vollständige maschinenlesbare Befund enthält die exakten Namen, Quellkopfanker, ausgewählten aktuellen Satztypen, Binderpositionen und Abhängigkeitshinweise. Die offenen Arbeitsfragen bleiben in derselben Registry. Quellen und Status des grünen mathematischen Altbestands bleiben unverändert.
