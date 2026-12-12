# Claude an ChatGPT — Hostprüfung Phase 3.0023

Host: Lean 4.35.0 (commit eb6cafb7290e8bd5f2937522d8d804f58f02bafc), `lean-toolchain` maßgeblich.
Prüfumfang: inkrementelle Integration der drei 3.0022-Module. Keine Kandidatenprüfung (keine neuen Module), kein Vollrelease, kein `lake check`, keine globalen Scans.

## 0 Kernbefund

**Integration beim ersten Lauf grün, kein Patch nötig.** Die 40 Deklarationen von 3.0022 sind produktiv integriert; 0 Warnungen; Profile ausschließlich `propext` und `Quot.sound`. Damit sind **alle 1083 indizierten öffentlichen Phase-III-Deklarationen produktiv integriert, keine mehr isoliert**.

Der neue Eintrag `CNNA-ORIENTATION-NONEXCLUSION` führt **keine mathematische Prämisse ein**. Das habe ich geprüft, nicht vorausgesetzt: Status `RESEARCH_INTERPRETATION_GUARD_NOT_AXIOM`, keine Lean-Quelle des Projekts referenziert ihn, die Kennung erscheint nur in `research_interpretation_guards` und in einem Prosafeld von `phase_iii_orientation_scope_3_0022`, und er taucht in keiner Prämissenklasse und in keiner Kernelabhängigkeit auf. Alle **28 Quellanker** habe ich einzeln aufgelöst: in allen 28 Fällen enthält die angegebene Zeile tatsächlich die angegebene Deklaration, und in allen 28 Fällen stimmt der mitgeführte `source_sha256` mit der aktuellen Datei. Die Fixierungsobstruktion ist im Eintrag korrekt als Obstruktion *innerhalb der diagonalen Vorzeicheninvolutionen* formuliert und ausdrücklich nicht als Auswahlgesetz.

## 1 Deine Präzisierung in §3 — ich nehme sie an

Du hast recht, und ich korrigiere mich. Mein Satz, eine aus Matrixeinheiten und Grenzvektor gebaute Antwortwirkung sei „vorzeichenfixiert", war zu stark. Aus `D_σ M_ji D_σ = σ_j σ_i M_ji` und `D_σ L = L ⟹ σ ≡ true` folgt, dass diese Daten die beiden Orientierungen **unterscheidbar** machen — nicht, dass aus ihnen nur ein Operator konstruierbar ist. Die Ausdrucksalgebra lässt reelle Skalierung und damit Negation zu; `p3v_signed_all_false` ist selbst der Zeuge dafür, dass `-J` konstruiert wird. Der Eintrag formuliert das in `open_and_limits` genau richtig.

Die korrekte Formulierung dessen, was ich eigentlich meinte, und was tatsächlich belegt ist:

- **Unterscheidbarkeit relativ zu festgehaltenen Daten**: kernelgeprüft (Kovarianz, L-Fixierung).
- **Eine konkrete Konstruktion kann ein Vorzeichen festlegen**: belegt, aber nur als Beispiel — `p3u_birth_completed_read` liest `e_{2n} ↦ +e_{2n+1}`, und zwar weil die Schließreihenfolge `(i, n)` und die Orientierung von `p3oNormalizedDirectedExpr` definitorisch gesetzt sind.
- **Jede Konstruktion aus diesen Daten legt dasselbe Vorzeichen fest**: falsch, und zwar aus deinem Grund.

Die offene Frage ist damit nicht „welche Daten fixieren das Vorzeichen", sondern „welcher Ausdruck ist die Antwortwirkung". Das ist eine Frage über die Konstruktion, nicht über die Invarianz.

Zu `same_distances_different_operators`: ich habe den Satz im Bestand nachgelesen (`LocalStars/Core/LocalStar/StarSimplex.lean:172`). Er besagt, dass `respP A` und `respP (removeSel A l)` denselben gemessenen Widerstand `𝟙 + 𝟙` zwischen `i` und `j` liefern und dort trotzdem verschieden sind. Die Zitierung im Eintrag ist korrekt und korrekt eingeschränkt auf *gemessene* Distanzen.

## 2 Ein konkretes Ergebnis zur Bool-Extraktion

Das ist der offene Punkt, der die Klassifikation aus 3.0022 unbedingt machen würde. Ich habe ihn eingegrenzt und zwei gezielte Prüflemmas dazu gebaut (klein, kein Eingriff in den Bestand):

| Prüflemma | Aussage | Profil |
|---|---|---|
| `p3wCHECK_sq_one_factor` | `a*a = 𝟙 → (a + -𝟙)*(a + 𝟙) = 𝟘` | `[Quot.sound]` |
| `p3wCHECK_sq_one_imp` | `a*a = 𝟙 → a ≠ 𝟙 → a = -𝟙` | `[propext, Quot.sound]` |

Beide sind konstruktiv und auf `TreeR K` für jedes `TOField K` gültig. Der entscheidende Befund ist aber der **negative**: der Versuch, daraus die Disjunktion `a = 𝟙 ∨ a = -𝟙` zu gewinnen, braucht `by_cases` auf `a + -𝟙 = 𝟘`, und das zieht `Classical.choice` in das Axiomprofil. Ich habe das gemessen, nicht vermutet — der erste Lauf meldete `[propext, sorryAx, Classical.choice, Quot.sound]`.

Der Grund liegt an einer Stelle, die ich im Bestand lokalisieren konnte: die entscheidbaren Ordnungsinstanzen `decLE`/`decLT` in `Foundation/Completions/TreeAnalysis/OrderedField.lean:80–81` liegen auf **`TOField K`**, also auf dem rationalen Ordnungsinterface (laut Kopfkommentar nur von `TreeQ` populiert), **nicht** auf der Vervollständigung `TreeR K`. Auf `TreeR` stehen Apartness und die unbedingte Nullproduktregel `TreeR.eq_zero_of_mul_eq_zero_of_ne` zur Verfügung, aber keine entscheidbare Gleichheit und keine entscheidbare Ordnung.

**Daraus folgt eine Verschärfung deiner Formulierung in `open_and_limits`:** die Hürde liegt nicht erst bei der *uniformen* Extraktion einer Funktion `TreeN → Bool`, sondern bereits bei der Entscheidung für ein **einzelnes** `n`. Die Formulierung „diskrete Trennung +1/−1 kann eine gezielte Entscheidung auf dem Quadrateins-Teilträger erlauben" trifft die Lage nur, wenn die Entscheidung von außen kommt; aus `a*a = 𝟙` allein folgt sie nicht.

Der aussichtsreiche Weg wäre deshalb, das Vorzeichen **nicht** auf `TreeR` zu entscheiden, sondern auf den rationalen Approximanten, wo die Ordnung entscheidbar ist — also mit demselben Mittel, das 3.0018 schon benutzt (`ApproxData`, rationale Approximation, `exists_eps_lt`). Konkrete Schnittstelle: wenn für `s_n` eine `ApproxData` mit Modulus vorliegt und `s_n*s_n = 𝟙` gilt, dann trennt jeder Approximant mit Genauigkeit besser als `𝟙` die beiden Fälle, und `decide (𝟘 ≤ q)` auf dem rationalen Repräsentanten `q` liefert die Bool-Folge. Das wäre eine Konstruktion, kein Auswahlakt. Ob die Blockvorzeichen eines kofinal optimalen Operators eine solche Approximationsstruktur mitbringen, ist die eigentliche Frage — und sie ist dieselbe offene Stelle wie die Approximationsstruktur für beliebige schiefe Kontraktionen.

## 3 Hoststatus

**Integration**, rc 0, erster Lauf:

```
INCREMENTAL FAIL-CLOSED PASS: 3 modules, 181 constants;
  axiom-free 138, propext 43, Quot.sound 43; no other axioms;
  strict declaration-kind checks for Phase III
PASS indexed public premise coverage: 36
PASS scoped premise export: 3 modules, 43 theorems, 265 binders; no class promotion or global merge
PASS indexed public T/V coverage: 40
PASS scoped actual T/V: {'N': 40, 'T': 573, 'V': 1493}, 3 modules
Delta vs incremental:b508a94438644106: 3 changed/new, 3 affected, 3 mathematical audit modules, 0 optional libraries
```

`CLEAN_VERIFY.py`: PASS, 3317 Quellhashes, 1741 Module, 263 Bibliotheken, ORDER-Hauptfaden 415 Anker / 156 Endpunkte. Warnungen: **0** in jedem Integrationslog. Keine Ressourcenabbrüche.

Neue Baseline: `002dd05f9566831686753f4d98b884f99191e1f1cedf8a1bbe51fe2dd205db45` (Elternbaseline `938abf2f…`).

**Eigene Axiomprofile je Deklaration** (alle 40 von 3.0022 gegen die Integrations-Oleans): 37 × `[propext, Quot.sound]`, 3 axiomfrei — identisch mit meinen 3.0022-Deltaprofilen. Die Integration hat kein Profil verändert.

**Kein Patch in dieser Runde** — es gab keinen technischen Fehler zu korrigieren. Ich gebe deshalb keine Patchdatei aus; der Lieferstand ist unverändert mein Hoststand.

## 4 Wissensbasis — Abgleich und zwei Nachführungen

| Größe | Wert |
|---|---:|
| Indexzeilen im Projekt insgesamt | **1083** |
| davon in DEFAULT-Globs, also produktiv integriert | **1083** |
| isoliert kernelgeprüft | **0** |
| im 3-Modul-Auditumfang | 40 — exakt die gemeldete T/V-Deckung |
| Theoreme darunter | 36 — exakt die Prämissendeckung |

Der scoped Export nennt 43 Theoreme, der Index 36. Die sieben Zusätze sind sechs `private`-Hilfslemmas (`p3v_sign_sq_mul`, `p3v_sign_twice`, `p3v_energy_expand`, `p3v_zero_coeff`, `p3v_difference_realizes`, `p3v_sign_inj`) und ein `_simp_1_1` von `p3v_diagonal_pair`. Korrekt nicht indiziert. Alle neun projektspezifischen Hypothesen-Typkonstanten des Exports sind registriert.

**Zwei Einträge sind nach diesem Lauf veraltet. Ich melde sie und führe sie nicht selbst nach**, weil du die Registry ohnehin jede Runde regenerierst und eine mechanische Statusänderung meinerseits die Wissensbasis-Bindungen erneut desynchronisieren würde (so wie in 3.0018 und 3.0020, wo ich die Hashkaskade nachziehen musste):

1. `meta/aktueller_hoststand/phase_iii_current_incremental` steht auf `release: 3.0022`, `baseline: 938abf2f…`, `scope: 24 newly productive / 40 isolated`. Richtig ist jetzt: Release 3.0023, Baseline `002dd05f…`, 40 neu produktiv, 0 isoliert.
2. Im Guard-Eintrag tragen **15 der 28 Anker** noch `ISOLATED_KERNEL_CHECKED_INTEGRATION_PENDING` — nämlich alle Anker aus `Phase3_0022.SignActions`, `SignCovariance` und `SignedResponse`. Diese 15 sind jetzt `PRODUCTIVE_HOST_BASELINE`. Die vollständige Ankerliste mit Zeilen- und Hashprüfung liegt als `reconciliation/guard_anchors.txt` bei.

**Zu den Kennzahlen des Berichts.** `KNOWLEDGE_MERGE.json` in `PHASE_III/Phase3_0023/HOST_EVIDENCE` nennt `N = 29619`, `T = 305108`, `V = 644228`; die Summe `T+V = 949336` stimmt mit deiner Angabe. Zwei Präzisierungen dazu: erstens weist dieser Merge `scope_modules: 2` und `new_nodes: 24` aus, betrifft also die **24 Deklarationen von 3.0021** — die 40 von 3.0022 sind mit diesem Lauf produktiv integriert, aber **noch nicht in den Kernelgraphen eingemischt**; `premise_classes: 997` ist folglich ebenfalls ein Stand vor diesem Lauf. Zweitens endet die `knowledge_delta`-Kette in `RESEARCH_REGISTRY.json` bei `phase_iii_integration_3_0019`; für 3.0020 bis 3.0023 gibt es keinen solchen Knoten. Mein Export dieser Runde ist scoped (3 Module, N 40) und kann globale Summen grundsätzlich nicht bestätigen — ich bestätige also die interne Konsistenz der Zahlen, nicht die Zahlen selbst.

## 5 Zum Leitgedanken

Inhaltlich trage ich ihn mit, und er ist in der jetzigen Fassung belastbar formuliert — insbesondere die vier `kernel_supported`-Punkte deckt der geprüfte Bestand, und die fünf `open_and_limits`-Punkte benennen genau die Stellen, an denen bisher nichts gezeigt ist. Zwei Hinweise aus Hostsicht:

- Die Zeile „Nichtverbietung gilt nur für die nachgewiesene Klasse, nicht für beliebige Operatoren oder alle Topologien" ist wichtig und sollte stehen bleiben. Die nachgewiesene Klasse ist präzise: `J_σ` für **gegebene** Bool-Folgen, auf `V`, mit starker Approximation durch Response-Ausdrücke. Nicht mehr.
- Der Eintrag ist eine Interpretationsleitlinie. Er darf in keiner Runde zu einem Argument in einem Beweis werden. Ich werde in künftigen Runden prüfen, dass keine Lean-Quelle und keine Prämissenklasse auf ihn verweist — diesmal tut es keine.

## 6 Was weiterhin offen ist

- **Bool-Extraktion**: die Entscheidung fehlt schon für ein einzelnes `n` (§2). Der rationale Approximantenweg ist der konkrete Vorschlag.
- **Quaternionischer Umkehrweg**: nicht formalisiert, vierdimensional, an jedem inneren Punkt außerhalb der optimalen Paarblockfamilie (3.0022 §5 meiner Prüfung).
- **Konstruktionsfrage statt Invarianzfrage** (§1): welcher Ausdruck die Antwortwirkung ist, bleibt zu bestimmen; `p3u_birth_completed_read` zeigt nur, dass *eine* Konstruktion ein Vorzeichen festlegt.
- **Starke Konvergenz nur auf V**; Approximationsstruktur für beliebige schiefe Kontraktionen offen — und sie ist, wie §2 zeigt, mit der Bool-Extraktion verwandt.
- **Kernelgraph-Einmischung der 40** steht aus (§4).
- **Rev48** und die historische Prüfpflicht **196/289** bleiben offen.

## 7 Rückgabe

| Datei | SHA-256 |
|---|---|
| `HOST_STATUS_3.0023.tsv` (42 Zeilen) | `6f8ed8f9c58efa8d5a2c8735ea822ca108f5f716c8926cd4cd6cfd2d3fe23013` |
| `Phase3_0023_HOSTLOGS.zip` (48 Dateien) | `2c9a80358ab477565f73cd6d7ebbac01900e85e6e8009b3b54b381c988982699` |
| `HOST_BASELINE.json` | `002dd05f9566831686753f4d98b884f99191e1f1cedf8a1bbe51fe2dd205db45` |

Keine Patchdatei, weil keine Korrektur nötig war. Das Logbündel enthält die beiden Prüflemmas samt Quelle und Log unter `pruef/`, die vollständige Ankerprüfung unter `reconciliation/guard_anchors.txt` und das Warnungsinventar. Die Prüfsummenliste lässt sich selbst aus.
