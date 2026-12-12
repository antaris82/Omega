# Rev36 — Quellbasierte Forschungsfortsetzung (Kandidat)

**Basis:** Rev35 nach Benutzer-Hostlog erfolgreich (`lake build` 1.582 Jobs, G760–G762 24 Sätze, nur `propext`, `Quot.sound`). Alle 1.467 bestehenden mathematischen Module sind byteidentisch.

**G763 – 5 Hauptsatzkandidaten.** Drei in G762 unnötig starke Σ₁-Komprehensionsvoraussetzungen werden auf LPO reduziert. Die dafür notwendigen **lokalen Namen bzw. Approximationen** bleiben unverändert explizit. Unter gegebener Σ₁-Komprehension folgen außerdem die beiden relativen Äquivalenzen von Vergleichs-/Vorzeichenspur und `SequenceLifting K` aus G760.

**G764 – 3 Hauptsatzkandidaten und eine induktive Syntax.** Jede einzelne, *endliche* arithmetische Formel mit bereits Bool-kodierten Atomen erhält unter Σ₁-Komprehension ihre Bool-Charakteristik, durch Induktion über Negation, Konjunktion, Existenz- und Allquantoren. Es folgt relativ dazu das ausgeschlossene Dritte und zertifizierte äußere Zeugenwahl. Keine globale Wahrheitspredikat-Funktion über unendliche Formeln, kein Bool-Encoder für beliebige `Prop`.

**G765 – 6 Hauptsatzkandidaten und zwei neue explizite Voraussetzungen.** Die G760-Zerlegung wird auf konkret beschriebene Semientscheidbarkeit in Bool-Sprache präzisiert. Unter Σ₁-Komprehension gilt: `UniqueBinaryChoice` ist zur simultanen Σ₁-Darstellbarkeit *jeder* punktweise entschiedenen Prop-Familie äquivalent; `ComparisonChoice K` entsprechend zur simultanen Σ₁-Darstellbarkeit *aller Vergleichsfamilien*. Diese Darstellbarkeit wird nicht voraussetzungslos behauptet; es sind **Prämissenäquivalenzen**, keine intrinsischen Existenzbeweise.

**Forschungsgrenzen:** LPO ⇒ Σ₁-Komprehension und LPO ⇒ `SequenceLifting` bleiben offen. `r36ArithFormula` quantifiziert nur über endliche Syntaxbäume; die benötigten Bool-Atome sind als Daten vorgegeben. In G763 sind lokale Energie-/Kantennamen vorausgesetzt. Ein universeller reeller Energieabschluss wird damit nicht unbedingter. Alle 14 neuen Theoreme sind **noch ungetestete Lean-Kandidaten**.
