# Review Rev46 (Claude) – D/V-Politik, Zeugenumfang, Gegentest

Status-Konvention: kandidat / kernelgeprueft / integriert.
Es wurde kein neuer Lean-Build gemacht. Alle Prüfungen laufen mit `lake env lean` gegen die vorhandenen Rev46-Oleans.
Host-Logs: `CLEAN_HOST_LOGS_REV46_CLAUDE.zip` (01–11).

## 1. Die 20 Zeugensätze (Prüfauftrag Punkt 1)

Log 09: Für alle 20 Sätze wurden `#check @` und `#print axioms` ausgeführt.

- Die Signaturen stimmen mit den Kopfangaben überein.
- Die gemeldeten Axiome stimmen mit den tatsächlichen überein. „keine“ bei WIT-01/05 ist gleich „does not depend on any axioms“.
- Kein Satz hängt von etwas anderem ab als `propext` und `Quot.sound`.

| Befund | Satz | Tatsächlicher Lean-Umfang | Bewertung |
|---|---|---|---|
| Typklasse | WIT-02/03/07/09/10/11/13/15/18/19/20 | `∀ {K : Type} [TOField K]` | Die Sperre gilt für jedes `K` mit `TOField`. Bei Zielen `LPO`, also WIT-02/03/09/20, ist die Sperre der Quelle uniform in `K`. |
| **Textfehler** | WIT-08 `formClosed_of_binaryChoice` | `∀ {b}, BinaryChoice → FormClosed b` | Im `scope_condition` steht der Text von WIT-07 („unrestricted completeness … TOField K“). Darin kommen weder `K` noch `TOField` vor. Korrekturtext steht im JSON-Kandidaten. |
| Seitenbedingung | WIT-04 `adv_baryChoice_iff_choiceNN` | `∀ {b} (c : Child b), BaryChoice b ↔ ChoiceNN` | Die Sperre gilt nur für `b` mit einem Kind. Der Text ist korrekt. |
| Instanz | WIT-05 `choiceNN_iff` | `ChoiceNN ↔ ChoiceInto TreeN` | Die Sperre gilt nur für `ChoiceInto TreeN`. Der Text ist korrekt. |
| Uniform in b | WIT-06 | `∀ b, FinPotChoice b ↔ ChoiceNN` | Die Sperre gilt für jedes `b`. Der Text ist korrekt. |
| Seitenbedingung | WIT-12 `he_scalar` | `TreeN.one.PathLT b → CompComplete (energyForm b) → UnrestrictedCompleteness QStar` | Die Sperre gilt nur für `energyForm b` mit `1 <_Path b`, und das Ziel ist die Instanz `QStar`. Der Text ist korrekt. |
| Instanz | WIT-14 `formClosed_of_locatedChoice'` | `LocatedChoice QStar → FormClosed b` | Nur `QStar`. WIT-13 gilt dagegen für allgemeines `K`. Der Text ist korrekt. |
| **Geschlossen** | WIT-16 | `… → ∀ (v : OmegaNode TreeN.zero) (c : TreeN), LPO` | `OmegaNode` hat den Konstruktor `spine`, ist also bewohnt. Die geschlossene Form `r46NestedResponseModulus_lpo : OmegaNestedBoundedResponseModulus → LPO` ist **kernelgeprueft** (G773, Log 11). Der Vorbehalt im `scope_condition` kann entfallen. |

Folgerung: Der Action-Checker vergleicht nur Kopfnamen. Damit sperrt er parametrische Köpfe für **alle** Instanzen, während die Zeugen nur bestimmte Instanzen sperren. Das betrifft BaryChoice ohne Kind, ChoiceInto X ≠ TreeN, CompComplete Q ≠ energyForm b sowie LocatedChoice K ≠ QStar in der FormClosed-Route. Diese Abweichung ist konservativ, also kein Sicherheitsproblem. Sie schließt aber legitime globale Arbeit an diesen anderen Instanzen aus. Ob das so gewollt ist, ist eine Politik-Entscheidung.

## 2. D und V getrennt (Prüfauftrag Punkt 2)

**V (Vorkommensentladung, 47 Köpfe).**
`attempt_local_discharge` ist für alle 47 Köpfe zulässig, wenn drei Bedingungen erfüllt sind: das Ziel ist voll qualifiziert, ein Scope ist angegeben, und es gibt `result_claim ∈ {conditional_same_scope, weaker_assumptions_only}`. Das Ziel darf kein Zeugensatz sein. Diese Prüfung greift aber nur für die 20 registrierten Sätze, siehe Abschnitt 4.

**D (globale Ableitbarkeit).**
Die 10 direkten Köpfe sind korrekt gesperrt.
Für die 16 indirekten Köpfe hat der Implikations-Scan alle Kanten nachgewiesen (Log 07). Der Scan umfasst 18 553 Sätze und 170 Kanten. Gezählt wurden nur Sätze mit genau einer Prämissen-Hypothese plus Daten- und Typklassen-Bindern. Jeder der 16 Köpfe ist durch eine solche Kante gedeckt; keiner ist ungedeckt.

**Lücke in D:** Der transitive Abschluss sperrt **22** Köpfe, Rev46 nur 16. Es fehlen sechs Köpfe. Für jeden ist der Zeuge kernelgeprueft (Log 08):

| Neu | Kopf | Zeuge | Kette | Axiome |
|---|---|---|---|---|
| WIT-21 | CompModFreeComplete | `Energy.complete_of_modFree` | → CompComplete → UC QStar (WIT-12-Umfang) | Quot.sound |
| WIT-22 | r28SquareCauchyPrinciple | `Rootless.r28SquareCauchy_implies_lpo` | → LPO | propext, Quot.sound |
| WIT-23 | r32Pi1CountableChoice | `Rootless.r32DecidedChoice_of_pi1Choice` | → DecidedChoice ↔ UBC | keine |
| WIT-24 | r33Pi2CountableChoice | `Rootless.r33DecidedChoice_of_pi2Choice` | → DecidedChoice ↔ UBC | keine |
| WIT-25 | r33Sigma2CountableChoice | `Rootless.r33DecidedChoice_of_sigma2Choice` | → DecidedChoice ↔ UBC | keine |
| WIT-26 | CauchyPointApprox | `Scalar.scalar_locatedChoice_of_cauchyPointApprox` | → LocatedChoice QStar → UC QStar / FormClosed b | propext, Quot.sound |

Die zusammengesetzten Ketten liegen als geschlossene Korollare in `G773TransitiveLockWitnesses.lean` vor. Es sind 8 Sätze, alle **kernelgeprueft** (Log 11), mit höchstens propext und Quot.sound, kein sorry, kein Classical.

Nach der Integration ergibt sich: 10 direkte + 22 indirekte = 32 gesperrte Köpfe, und **15** bleiben für die globale Ableitung offen:
CompCauchyApprox, CompCauchyLifting, CompSeqApprox, CompSeqLifting, r36ComparisonSigmaOnePresentability, r36DecidedSigmaOnePresentability, BaryLifting, NeImpliesApart, DecidableZero, IntervalsConnected, MarkovPrinciple, ModulusSelection, RatModulusSelection, UnrestrictedLUB, WLPO.

Grenze des Scans: Er erfasst nur direkte Ein-Prämissen-Implikationen. Sätze mit zusätzlichen Prämissen, etwa `A ∧ B → LPO`, oder mit Konstruktionen innerhalb eines Beweises werden nicht erfasst. „Offen“ heißt deshalb nur, dass in der Bibliothek kein solcher Zeuge vorhanden ist. Es heißt nicht, dass der Kopf beweisbar schwächer ist. WLPO und MP sind klassisch echt schwächer als LPO, eine Sperre aus der Bibliothek ist dort also auch nicht zu erwarten.

## 3. Gegentest ZeroOrApart / r32DecidedCountableChoice (Prüfauftrag Punkt 3)

Log 10: `counter_test.py` ruft `validate()` direkt auf, jeweils mit einer einzelnen Aktion.

| Aktion | ZeroOrApart | r32DecidedCountableChoice |
|---|---|---|
| attempt_global_derivation | REJECT ✔ | REJECT ✔ |
| explore_relation | REJECT ✔ | REJECT ✔ |
| attempt_local_discharge (mit Scope) | ACCEPT ✔ | ACCEPT ✔ |
| local_discharge mit Ziel = WIT-03-Satz | REJECT ✔ | – |

Die sechs neuen Köpfe ergeben dagegen bei G, E **und** L (Ziel = eigener Zeuge) jeweils ACCEPT. Damit ist die Lücke reproduzierbar. Mit dem JSON-Kandidaten verschwindet sie, denn der Checker liest beide Listen aus `ASTRA_PREMISE_SCOPE.json`. Am Code des Checkers muss nichts geändert werden.

## 4. Entfernte Vorbedingungen und indirekte Beweise (Prüfauftrag Punkt 5)

- **G772 (Rev45).** Alle 10 Sätze leiten konkrete Instanzen ab. Keiner hat als Schluss einen der 32 Köpfe, auch nicht über die Kanten des Scans. Die Lean-Abschlüsse sind `Nonempty …`, `¬ Nonempty …` (WEdge-Grenzfälle) oder Rationalitätsaussagen über Kantenabfälle (`∃ N, …`). Ein indirekter Beweis eines geschützten Prinzips liegt nicht vor.
- **Struktureller Restpfad.** `WITNESS_NAMES` umfasst nur die 20 registrierten Sätze. Ohne die Ergänzung ließe sich zum Beispiel `r28SquareCauchy_implies_lpo` als „lokale Entladung“ einreichen. Das wäre eine globale LPO-Folgerung unter falschem Etikett. Die Ergänzung um WIT-21…26 schließt diesen Pfad.
- **Restrisiko.** Ein lokaler Entlastungssatz könnte so allgemein formuliert sein, dass er per Instanziierung einen gesperrten Kopf liefert. Mechanisch ist das nicht prüfbar. Es bleibt bei `review_status = requires_semantic_review`, und das ist richtig.

## 5. Sonderfälle (Prüfauftrag Punkt 4)

- **BaryChoice:** gesperrt für `b` mit `Child b` (WIT-04).
- **ChoiceInto:** gesperrt nur für `TreeN` (WIT-05).
- **CompComplete:** gesperrt nur für `energyForm b` mit `TreeN.one.PathLT b` (WIT-12). Dieselbe Einschränkung gilt jetzt für CompModFreeComplete (WIT-21).
- **CauchyPointApprox / LocatedChoice:** in der FormClosed-Route nur für `QStar`.

Alle Fälle sind in der Signatur explizit; versteckte Typklassen gibt es keine.

## Lieferung

- `REVIEW_REV46_CLAUDE.md` (diese Datei)
- `SPERRPROPAGATION_REV46_ZUSATZ_KANDIDAT.tsv`: WIT-21…26, kernelgeprueft
- `ASTRA_PREMISE_SCOPE_REV46_ZUSATZ_KANDIDAT.json`: Integrationsfragment für ChatGPT, mit den sechs Köpfen und den korrigierten Texten für WIT-08 und WIT-16
- `G773TransitiveLockWitnesses.lean`: 8 geschlossene Korollare, kernelgeprueft, nicht in der produktiven Lake
- `counter_test.py`: reproduzierbarer Gegentest

**Kein Patch an bestehenden Projektdateien.** Die Sperrliste ist Politik-Inhalt, deshalb liefere ich nur Kandidaten. Die Rev46-Prüfskripte laufen unverändert grün (Logs 01–06).
