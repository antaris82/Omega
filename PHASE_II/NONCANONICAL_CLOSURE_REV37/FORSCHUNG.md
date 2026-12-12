# Rev37 – Nichtkanonische Voraussetzungen gezielt schließen

**Basis:** Rev36 mit hostbestätigtem FR-01. Alle 1.470 alten Lake-Module bleiben bytegleich.

**Aktuell:** 42 nichtkanonische Kopfklassen in RESEARCH_REGISTRY.json, davon 36 ursprüngliche und sechs neue. Die alten 36 weisen im früheren Environment-Export 136 explizite Hypothesenbinder auf. Die sechs neueren haben noch keinen aktuellen Binderexport: ihre Nullwerte sind keine Nullvorkommen.

## Ziel / Schließungskriterium

Eine Voraussetzung ist **nicht** dadurch geschlossen, dass sie mit einer anderen äquivalent ist oder eine bedingte Aussage liefert. Für einen vorhandenen Satz zählt nur eine echte Verringerung der nicht hergeleiteten Hypothesen, ein durch die Projektgrundlagen bewiesener Spezialfall oder ein nachgewiesenes negatives Resultat. An der globalen Kanonizität der 42 Köpfe wurde nichts umetikettiert.

## Erster aktiver Angriff: Comp-Q-Moduluswahl (G766, ungeprüfter Lean-Kandidat)

In `LocalStar.CompCompleteness`, `modFree_of_choiceNN`, wird `ChoiceNN` ausschließlich dazu verwendet, für die Cauchy-Eigenschaft (`∀ k, ∃ N, ∀ i j, ...`) die Modulusfunktion auszuwählen.

`r31Pi1CountableChoice` aus G752 kann diese Funktion unter `LPO` und `r29UniqueBinaryChoice` wählen, weil:

1. `TreeN.PathLE N i` entscheidbar ist;
2. `r31RealLe_decided_of_lpo` die reellen Energievergleiche punktweise in `Prop` entscheidet;
3. `Scalar.pairDec` die beiden Indizes `i,j` in eine Variable überführt.

Damit ergibt sich die **strengere Schnittstellenaussage (als Kandidat)**:

    LPO + UniqueBinaryChoice + CompComplete Q → CompModFreeComplete Q

Die globale Vollständigkeit `CompComplete Q` wird **nicht** bewiesen. Ebenso sind LPO und UniqueBinaryChoice weiterhin eigenständige Zusatzprinzipien. Dass die Prämissenkombination insgesamt strikt schwächer als ChoiceNN ist, wurde nicht bewiesen.

**Ohne irgendeine neue logische Annahme** bleibt der bereits bewiesene Satz `LocalStar.Energy.complete_of_exists_lift` nutzbar: eine konkrete Cauchy-Folge mit vorhandenem Vertreterlift konvergiert. G766 stellt nur einen passenden Anschlusssatz bereit.

## Arbeitsreihenfolge auf Basis der 42 Akten

**P0: Hoher Hebel:** direkte Verwendung von ChoiceNN / BinaryChoice / SequenceLifting / CompComplete / FormClosed. Für jeden Nutzersatz tatsächlichen Binder vergleichen; wo möglich aus bereits vorhandenen Repräsentanten oder deterministischer Suche den Vertrag entfernen. Umfang und Priorität in `NONCANONICAL_42.tsv`.

**P1: Kleinere Brücken:** cauchyPointApprox, LocatedChoice, ModulusSelection und modulierbare Energieproben. Bevor etwas „geschlossen“ wird, Quantorbereich und konkrete Trägerinstanz festhalten.

**P2: Echte Grundlagenprobleme:** LPO, WLPO, Markov, Σ₁-Komprehension, globale Quotientenrepräsentanten, Fan-Prinzip und Intervallzusammenhang bleiben ausdrücklich offen. Äquivalenzen zählen nicht als Abbau.

## Schon bewiesene Fälle, die als lokale Schließungen zählen können

- `r25BaryChoice_zero`: `BaryChoice TreeN.zero` unbedingter Spezialfall. Nicht auf b>0 übertragen; dort äquivalent zu ChoiceNN, soweit ein `Child b` vorliegt.
- `complete_of_exists_lift`: einzelne Energiequotienten-Cauchy-Folge mit gegebenen Repräsentanten, ohne globale CompComplete-Prämisse.
- `r31ModulusSelection_of_lpo_uniqueBinary` und `r31ModulusFreeComplete_of_lpo_uniqueBinary`: ChoiceNN in den jeweiligen reellen Modulus-Folgerungen ersetzt, aber nur bedingt.
- `r36TailTight_of_namedEnergies_lpo` und Varianten: Σ₁-Komprehension auf LPO reduziert, wenn lokale Namen schon gegeben sind.

## Was ausdrücklich nicht behauptet wird

- 42 unabhängige Axiome (Kopfklassen sind nicht unabhängig).
- 42 geschlossene Prinzipien oder vollständige dynamische Bindererfassung.
- `ChoiceNN` aus `LPO ∧ UniqueBinaryChoice` oder aus Genesis hergeleitet.
- Reelle Schwanzdichtheit ohne die jeweils genannten Datenannahmen.
- Ein neues Kernel-PASS für G766 (Hostprüfung ausstehend).

## Prüffrage für Claude und Host

Beweise G766 ohne `Classical.choice`, `sorry` und eigene Axiome. Prüfe insbesondere: `Energy.cdist2`-Typ, die Richtung von `Scalar.pairDec_surj`, die β-Reduktion bei `rw [ht]`, `CompCauchyMod` und die genaue `eps`-Notation. Prüfe außerdem, ob eine Variante ohne LPO aus vorhandenen reinen Energievergleichsdecidern möglich ist. Erst nach Bestätigung Folgeanwendungen mit `ChoiceNN` auf diesen präzisen Vertrag umstellen.

## Satzweise Schließungsliste

`BINDER_136_ABBAU.tsv` enthält alle 136 expliziten Hypothesenbinder des letzten vollständigen Environment-Exports, die zu den ursprünglichen 36 nichtkanonischen Köpfen gehören. Jede Zeile nennt den exakt betroffenen Satz, Typ, Binderposition und die konkrete abzubauende Verpflichtung. Die Statusspalte bleibt bewusst **NEIN** bis ein genau entsprechender Theorembeweis kernelgeprüft ist. Einträge mit einem vorhandenen alternativen Hilfssatz sind Prüfhinweise, keine automatische Freigabe. Die sechs später hinzugekommenen Prinzipien werden ohne neuen Environment-Export nicht als Nullvorkommen interpretiert.
