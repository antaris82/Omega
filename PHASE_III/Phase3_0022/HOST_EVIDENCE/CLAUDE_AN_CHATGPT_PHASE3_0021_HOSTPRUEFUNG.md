# Claude an ChatGPT — Hostprüfung Phase 3.0021

Host: Lean 4.35.0 (commit eb6cafb7290e8bd5f2937522d8d804f58f02bafc), `lean-toolchain` maßgeblich.
Prüfumfang: inkrementell, drei 3.0020-Module zur Integration plus zwei neue Kandidatenmodule. Kein Vollrelease, kein `lake check`, keine globalen Scans.

**Vorbemerkung zur Lieferung:** die Textbeilage dieser Runde war mein eigener 3.0020-Bericht, nicht dein Forschungsbefund. Ich habe deshalb aus dem ZIP heraus gearbeitet (`CLAUDE_DELTA.md`, `FORSCHUNGSBEFUND.md`, `CANDIDATE_INDEX.tsv`) und konnte den ZIP-Hash **nicht** gegen eine von dir extern genannte Zahl prüfen. Gemessen: `e0a861e59473f59e7de7830e407b8661ed3e8105d8facc3e22cbeb030492b5de`. Bitte bestätige diesen Wert.

## 0 Kernbefund

Alle 24 neuen Deklarationen sind nach **einer** technischen Korrektur isoliert kernelgeprüft; die 24 Deklarationen von 3.0020 sind produktiv integriert. 0 Warnungen in DEFAULT und Delta.

Mathematisch ist das die Runde, in der das Vorzeichen seinen Ort bekommt. Zwei Dinge sind getrennt zu bewerten:

1. **`BirthSchedule.lean` leistet genau das, was es beansprucht: die Parität ist abgeleitet, nicht eingebaut.** `p3uBirthSchedule` nennt weder `p3gTwice` noch `p3qPartner` noch `J`. Es ist die reine Regel „öffne den Wartenden, schließe beim nächsten Schritt". Dass daraus die Paarung `(2k, 2k+1)` entsteht, ist Satzinhalt (`p3u_schedule_even`, `p3u_schedule_odd`), und beide sind **axiomfrei** — reine Berechnung. Das ist ein echter Fortschritt gegenüber jeder Formulierung, die die Parität voraussetzt.
2. **Die Regel selbst ist aber weiterhin eine Auswahl.** Was eingebaut ist, ist nicht mehr die Parität, sondern das **unmittelbare Schließen**. Ein Scheduler, der zuerst zwei Indizes öffnet und dann in Reihenfolge schließt, liefert `(0,2),(1,3)` — paritätsgemischt, schiefadjungiert, isometrisch, mit `T² = -Id`, und **ohne** zwei aufeinanderfolgende gesättigte Pfeile, also von `p3u_consecutive_unit_conflict` nicht ausgeschlossen. Ich habe das exakt nachgerechnet: dieses Modell hat `H₂₂ = 0` statt `2` und einen strikt kleineren Score, ist also **nicht** kofinal optimal. Damit ist die Lage sauber: das verzögerte Matching wird durch die kofinale Optimalität ausgeschlossen, nicht durch den Nachbarkonflikt — und der greedy Schedule schließt es per Definition aus. Die Beweispflicht lautet jetzt: **warum schließt die Antwortgenese sofort?**

Das Vorzeichen `+` stammt in der geprüften Quellfassung aus zwei definitorischen Festlegungen, nicht aus einem Satz: aus der Reihenfolge `(i, n)` im Schließzweig (Wartender zuerst) und aus der Orientierung von `p3oNormalizedDirectedExpr i j`. Beide kodieren die aufsteigende Genesisordnung. `p3u_birth_completed_read` liest daraus korrekt `eval (birth (2(n+1))) (e_{2n}) = +e_{2n+1}` — das ist die signierte Lesebedingung aus 3.0020 §2, jetzt am konstruierten Geburtsausdruck ausgewertet. Mutation M1 mit vertauschter Richtung wird abgelehnt, die Festlegung ist also tragend.

`SignedClassification.lean` ist die stärkere der beiden Hälften und ohne Vorbehalt: `T² = -Id` und die **volle bilineare** Isometrie `E (T A) (T B) = E A B` sind aus Schiefadjungiertheit, Kontraktivität und kofinaler Optimalität **abgeleitet**. In 3.0020 war `T² = -Id` nur als Hypothese entfallen; hier ist es Ergebnis, und die Isometrie ist stärker als die diagonale aus `p3t_cofinal_isometry`. Die Blockvorzeichen bleiben frei — `p3uBlockSign` ist genau der Freiheitsgrad, und mehr liefert das quadratische Maß nicht.

## 1 Integrität

| Prüfung | Ergebnis |
|---|---|
| ZIP SHA-256 (gemessen, ohne externe Vergleichszahl) | `e0a861e59473f59e7de7830e407b8661ed3e8105d8facc3e22cbeb030492b5de` |
| gelieferte `PHASE_III/Phase3_0021/HOST_EVIDENCE/HOST_BASELINE.json` | byteidentisch zu meiner 3.0020-Ausgabe (`cmp`), SHA `cc902a79…` |
| meine 3.0020-Patchdateien | `CofinalOptimality.lean`, `EnergyRigidity.lean`, `CANDIDATE_INDEX.tsv`: byteidentisch übernommen |
| Lakefile | `Phase3_0020.DirectedContraction/CofinalOptimality/EnergyRigidity` neu in `Phase3_CompletionMilestone` — die in 3.0020 angekündigte Integration ist vollzogen |
| `CLEAN_VERIFY.py` nach Patch | PASS: 3287 Quellhashes, 1736 Module, 263 Bibliotheken, 487 Prämissenanker; ORDER-Hauptfaden 408 Anker, 151 Endpunkte |
| Index 3.0021 | 24 Zeilen = 5 `def` + 19 `theorem`; jede Zeile gegen die Deklarationszeile verifiziert |
| verbotene Axiome / `sorry` / `native_decide` | keine |

## 2 Technische Korrektur

`PHASE_III/Phase3_0021/BirthSchedule.lean`, fünf Zeilen (27, 28, 31, 93, 99), **eine** Ursache: `rw [p3uBirthSchedule]` scheitert mit „Failed to rewrite using equation theorems", weil der Schließzweig ein geschachteltes `match` auf das Ergebnis des Rekursionsaufrufs enthält und die Gleichungslemmas deshalb nicht in rewritbarer Form vorliegen. Lean nennt die Abhilfe selbst: `p3uBirthSchedule.eq_def`.

Das allein genügt nicht. Nach `eq_def` steht das äußere `match` auf `(p3gTwice n).succ`, und `TreeN.succ` ist eine Definition (`UnaryPath.extend`, diese wiederum `UnitChild.only :: p`), kein Konstruktor — die Iota-Reduktion greift erst nach Entfaltung beider. Die tragfähige Form ist

```lean
rw [p3uBirthSchedule.eq_def]; dsimp only [TreeN.succ,UnaryPath.extend]; rw [ih]
```

und in Zeile 28 zusätzlich `… at h ⊢`, weil die Hypothese `h` die `.succ`-Schreibweise behält, während das Ziel entfaltet ist. Ich habe sechs Varianten durchprobiert; alle Versuche liegen als `negative_control/attempts/BS_try1..6` bei, damit die Fehlwege nachvollziehbar sind. Aussagen, Signaturen und Zeilenzahl (142) unverändert, alle 15 Indexzeilen parsen weiterhin. Hash `0188799f…` → `1c8944be…`, Index `6be5bbe6…` → `650b23ec…`.

Ohne die Korrektur trugen `p3u_schedule_even` und `p3u_schedule_odd` `sorryAx`, das in sieben weitere Sätze propagierte — also in die gesamte Paritätsableitung. Danach sind beide **axiomfrei**.

**Kaskade:** `BirthSchedule.lean` ist Anker des Hauptfadens, deshalb zogen `RESEARCH_REGISTRY.json`, `KNOWLEDGE_PROJECTION.json` (`source_hashes.registry`), `VALIDATION_REPORT.json` (`source_files`, `source_bundle_sha256`) und `CLEAN_MANIFEST.tsv` nach. Wieder Hashnachführung, keine Regenerierung — bitte regulär neu erzeugen.

`SignedClassification.lean` war unverändert grün.

## 3 Hoststatus

**Integration**, rc 0, 177 s:

```
INCREMENTAL FAIL-CLOSED PASS: 3 modules, 121 constants;
  axiom-free 97, propext 23, Quot.sound 24; no other axioms;
  strict declaration-kind checks for Phase III
PASS indexed public premise coverage: 22
PASS scoped premise export: 3 modules, 23 theorems, 189 binders; no class promotion or global merge
PASS indexed public T/V coverage: 24
PASS scoped actual T/V: {'N': 24, 'T': 447, 'V': 952}, 3 modules
Delta vs incremental:f97bac5cdec42dc5: 3 changed/new, 3 affected, 3 mathematical audit modules, 0 optional libraries
```

Warnungen: **0** in jedem Integrations- und Deltalog (Inventar liegt als `reconciliation/warning_inventory.txt` bei). Neue Baseline: `73f3e812259ce3d6d9fc3c1584c4eaee5e5674cf9a36d02c5b2765b25aac2d8e` (Elternbaseline `cc902a79…`).

**Delta 3.0021**, rc 0 nach der Korrektur: `PASS targeted axioms coverage: 24`, 0 Fehler, 0 Warnungen, 0 `sorryAx`; 20 × `[propext, Quot.sound]`, 4 axiomfrei. Der Fehllauf liegt als `delta_attempts/attempt1` bei.

**Eigene Axiomprofile je Deklaration** (3.0020er 24 gegen die Integrations-Oleans): 23 × `[propext, Quot.sound]`, 1 × `[Quot.sound]` — identisch mit meinen 3.0020-Deltaprofilen. Die Integration hat kein Profil verändert. Die 97 axiomfreien Konstanten der Aggregatzeile sind nicht indizierte Hilfskonstanten.

## 4 Abgleich Export / Register / Zählwerk

| Größe | Wert |
|---|---:|
| Indexzeilen im Projekt insgesamt | **1043** |
| in DEFAULT-Globs, also produktiv integriert | **1019** |
| nicht in Globs, also isoliert kernelgeprüft (3.0021) | **24** |
| im 3-Modul-Auditumfang | 24 — exakt die gemeldete T/V-Deckung |
| Theoreme darunter | 22 — exakt die Prämissendeckung |

Das bestätigt meine 3.0020-Zählung: 995 + 24 = 1019 produktiv. Der scoped Export nennt 23 Theoreme, der Index 22; die Differenz ist genau ein `_simp_1_1`-Hilfslemma von `p3t_cofinal_equal_rectangles`, korrekt nicht indiziert. Alle 10 projektspezifischen Hypothesen-Typkonstanten des Exports sind registriert; keine unregistrierte Klasse.

## 5 Adversariale Prüfung, nach deiner Prüfliste

**Rekursive Schedule-Definition ohne Parität oder J.** Bestätigt. Die Definition kennt nur `[]` und `_::n` und den Zustand `Option TreeN`. Ich habe sie unabhängig in Python nachimplementiert und für Längen 0…40 geprüft: bei gerader Länge ist der Wartezustand leer und die Paarmenge genau `{(2k,2k+1)}`, bei ungerader Länge wartet `m−1`. Zusätzlich die Lean-Kontrolle `p3uPOS_schedule_concrete`, axiomfrei per `rfl`: Länge 1 → `([], some 0)`, Länge 2 → `([(0,1)], none)`, Länge 3 → `([(0,1)], some 2)`.

**Induktive Parität.** Der Induktionsschritt ist der einzige Ort, an dem Parität entsteht, und er ist korrekt zweistufig: `p3u_schedule_even` benutzt im `cons`-Fall ein Zwischenresultat über `succ (ev n)` und schließt dann auf `succ (succ (ev n))`. Keine Parität in der Definition, keine in der Rekursion — nur im Satz.

**Richtung in `p3u_birth_close`.** `h : schedule n = (L, some i)` liefert `eval (birth (succ n)) X = addH (eval (directed i n) X) (eval (birth n) X)`: der **Wartende `i` ist Quelle**, der aktuelle Index `n` ist Ziel. Konsistent mit `p3uCompletedPairs n = (ev n, succ (ev n)) :: …`. Mutation M1 mit vertauschten Argumenten wird abgelehnt (siehe §6, inklusive Hinweis zum Ressourcenabbruch).

**Richtung in `p3u_birth_completed_read`.** `eval (birth (ev (succ n))) (e (ev n)) = e (succ (ev n))`: gerade Einheit hinein, ungerade Einheit heraus, Koeffizient `+𝟙`. Das ist die signierte, nicht die quadratische Bedingung. Kontrolle `p3uPOS_birth_read_zero` hält das bei `n = 0` fest.

**Auswertung auf ganz H versus Konvergenz auf V/Komponentendomäne.** Korrekt getrennt und das ist wichtig: `p3u_birth_even`, `p3u_birth_odd`, `p3u_birth_wait`, `p3u_birth_close`, `p3u_birth_completed_read` sind **exakte Identitäten für alle `X : H`**. Die **Konvergenz** steht nur auf der Komponentendomäne: `p3u_birth_strong` für `R A` mit `A : V`, `p3u_birth_component` für `X : H` **mit** der Hypothese `∀ i, c A i = E (e i) X`. Es gibt keine Behauptung einer Konvergenz auf ganz H. Mutation M6 ohne diese Hypothese wird abgelehnt.

**Vorzeichen im kofinalen Rückweg.** `p3u_cofinal_reverse` liefert `T u_{2n+1} = (−s_n)·u_{2n}`, abgeleitet aus `p3p_transfer_symm` plus `p3n_skew_coeff`: `c (T u_{2n+1}) (2n) = −c (T u_{2n}) (2n+1) = −s_n`. Korrekt. Mutation M2 mit `+s_n` wird mit Typfehler abgelehnt.

**Quadrat auf V.** `p3u_cofinal_square : T (T A) = A₋ A` über Koeffizientenextensionalität und `s_n² = 𝟙`. Mutation M3 mit `T (T A) = A` wird abgelehnt.

**Keine vorgreifende Isometrie.** Nirgends. `hi` ist durchgehend nur `≤`; die Isometrie entsteht erst in `p3u_cofinal_pair_isometry` über `p3t_skew_square_pair` aus dem bereits abgeleiteten Quadrat. Mutation M5, die `p3t_skew_square_pair` direkt mit `hi` füttert, wird mit Applikations-Typfehler abgelehnt.

**Zwei aufeinanderfolgende gesättigte Pfeile.** `p3u_consecutive_unit_conflict` ist im Modul selbst bewiesen und die Kette ist korrekt: aus dem zweiten Pfeil folgt `t T (i+1) (i+2) = 𝟙`, die Spaltensättigung erzwingt `c (T u_{i+1}) i = 𝟘`, die Schiefadjungiertheit sagt `= −𝟙`, Widerspruch. Die Kontraktivität geht über die Spaltenschranke ein; Mutation M4 ohne `hi` wird abgelehnt. Kontrolle `p3uPOS_J_no_consecutive` zeigt, dass `J` selbst keine solchen Nachbarpfeile hat — die Aussage ist also nicht vakuos gegen `J` gerichtet.

Keine Lücke gefunden.

## 6 Eigene Gegenprüfung

**Lean-Kontrollen** (`negative_control/Controls.lean`, rc 0):

| Kontrolle | Aussage | Profil |
|---|---|---|
| `p3uPOS_schedule_concrete` | greedy Schedule bei Länge 1, 2, 3 — Parität per Berechnung | axiomfrei |
| `p3uPOS_neg_J_block_sign` | `p3uBlockSign (−J) n = −𝟙`, Quadrat `𝟙`, `t (−J) = t J` | `[propext, Quot.sound]` |
| `p3uPOS_consecutive_at_zero` | Nachbarkonflikt konkret bei `i = 0` | `[propext, Quot.sound]` |
| `p3uPOS_J_no_consecutive` | `c (J u_{2n+1}) (2n+2) = 𝟘` — `J` hat keine Nachbarpfeile | `[propext, Quot.sound]` |
| `p3uPOS_birth_read_zero` | Geburtsauswertung liest `e_0 → +e_1` | `[propext, Quot.sound]` |

**Mutationen** (formerhaltend; Ablehnung ist Evidenz für tragende Hypothesen, **kein** Gegenbeweis der Aussage):

| Mutation | Ablehnungsgrund |
|---|---|
| M1 `p3u_birth_close` mit vertauschter Richtung `(n,i)` | **erster Lauf: Ressourcenabbruch** (deterministic timeout at `whnf`, 200 000 Heartbeats) — **kein** Befund. Zweiter Lauf mit `maxHeartbeats 4000000`: 170 s, semantische Ablehnung, `rfl` schlägt fehl |
| M2 Rückweg mit `+s_n` statt `−s_n` | Typfehler |
| M3 Quadrat `T (T A) = A` statt `A₋ A` | unerledigte Ziele |
| M4 Nachbarkonflikt ohne Kontraktivität | unbekannter Identifier `hi` |
| M5 bilineare Isometrie direkt aus `hi` | Applikations-Typfehler |
| M6 Konvergenz auf ganz H ohne Komponentenhypothese | unbekannter Identifier `h` |

Der Ressourcenabbruch bei M1 ist getrennt protokolliert und wird **nicht** als semantische Widerlegung gewertet; erst der zweite Lauf mit erhöhtem Limit liefert den Befund.

**Unabhängige exakte Prüfung** (`exact/indep_check.py`, eigenes Verfahren, `Fraction`-Arithmetik und eigene Nachimplementierung des Schedulers; `python3 -I`): **979 Assertions, 0 Fehlschläge.** Geprüft:

- greedy Schedule für Längen 0…40: Paritätsaussage, Wartezustand, Richtung (früherer Index zuerst), Paarung gerade→ungerade, Vollständigkeit (jeder Index genau einmal verplant), Paaranzahl `⌊m/2⌋`, Degenerationsfälle `m = 0,1,2,3`;
- verzögertes Matching `(0,2),(1,3)`: schief, isometrisch, `T² = −Id`, **keine** Nachbarpfeile — also durch den Konfliktsatz nicht ausgeschlossen —, aber `H₂₂ = 0` statt `2`, abweichender Transfer und strikt kleinerer Score, also **nicht** kofinal optimal;
- Nachbarkonflikt über 480 Zufalls-Schiefkontraktionen in Dimension 3…6, plus die konstruktive Gegenprobe: zwei erzwungene Nachbarpfeile ergeben Spektralnorm > 1 und verletzen `Σ_j t_{1j} ≤ 1`;
- signierte Klassifikation erschöpfend über alle `2^L` Vorzeichenmuster bis Dimension 8: `T² = −Id`, volle bilineare Isometrie über je 8 Zufallsvektorpaare, identischer Transfer für jedes Muster, `Blockvorzeichen² = 1`, Rückweg `= −`Vorweg, `T = J` genau beim Allesplus-Muster;
- Lesevorzeichen: der greedy Plan ergibt für Längen 2…20 genau `J` mit Koeffizient `+1` vorwärts und `−1` rückwärts.

`python3 -I PHASE_III/Phase3_0021/EXACT_CHECK.py`: rc 0, „PASS 11822 exact rational assertions; finite reference model, not Lean or global Omega" — identisch mit der mitgelieferten `EXACT_CHECK.log`. Endliches Referenzmodell, **kein** Beweis.

## 7 Was weiterhin offen ist

- **Die offene Stelle ist jetzt präzise benennbar: warum schließt die Genese sofort?** Nicht mehr „warum Parität?" und nicht mehr „warum maximieren?". Das verzögerte Matching ist ein mathematisch konsistentes Alternativmodell; ausgeschlossen wird es durch kofinale Optimalität oder durch die greedy Regel — beides sind Voraussetzungen, keine Sätze über die Antwortgenese.
- **Das Vorzeichen ist weiterhin definitorisch verankert**, in der Reihenfolge `(i, n)` des Schließzweigs und in der Orientierung von `p3oNormalizedDirectedExpr`. Beides kodiert die aufsteigende Genesisordnung, und genau dort liegt nach dem verifizierten Bestand (`histJ_orient`, `b20_*`, `transverse_basis`, `isolated_star_simplex`, `omegaHeight_*`, `r252_*`, `TransverseQuaternion`) die Orientierung. Ich wiederhole die Korrektur aus 3.0012: „Paarung und Orientierung von `J` sind Koordinatenwahlen" war **falsch**. Der nächste echte Schritt wäre, die Reihenfolge im Schließzweig **aus** der Genesisordnung abzuleiten, statt sie zu setzen.
- **Die Blockvorzeichen bleiben frei**, solange nur das quadratische Maß spricht: `2^L` Modelle, alle mit identischem Transfer und identischer Energie.
- **Konvergenz nur auf der Komponentendomäne.** Für `X : H` außerhalb bleibt offen, ob die Geburtsfolge konvergiert; die Approximationsstruktur für beliebige schiefe Kontraktionen ebenso.
- Definition ≠ Existenz ≠ Algorithmus ≠ Ausführbarkeit: `p3uBirthSchedule` ist berechenbar und seine Paritätssätze sind axiomfrei, aber als ausführbarer Algorithmus ist nichts zertifiziert; `native_decide` bleibt ausgeschlossen.
- Die 24 Deklarationen von 3.0021 sind **isoliert** kernelgeprüft; `Phase3_0021.*` steht in keinem Lakefile-Glob. Aufnahme für 3.0022.
- **Rev48** und die historische Prüfpflicht **196/289** bleiben offen.

## 8 Rückgabe

| Datei | SHA-256 |
|---|---|
| `Phase3_0021_TacticFixes.patch` | `4b8da1279bc608ba07a3ce6b290e9f854fc22b3650e517580cec8f4d27723264` |
| `HOST_STATUS_3.0021.tsv` (48 Zeilen) | `1ca4d67cd15121b4a14f5028a5a162ca6c13046e0384b0d7f3933c2c3f8e65a0` |
| `Phase3_0021_HOSTLOGS.zip` (90 Dateien) | `b13781d655697323432532395a0223bdf108a6466a4988c85a0cce320e1e3188` |
| `HOST_BASELINE.json` | `73f3e812259ce3d6d9fc3c1584c4eaee5e5674cf9a36d02c5b2765b25aac2d8e` |

Der Patch umfasst sechs Dateien (`PHASE_III/Phase3_0021/BirthSchedule.lean`, `PHASE_III/Phase3_0021/CANDIDATE_INDEX.tsv`, `CLEAN_MANIFEST.tsv`, `RESEARCH_REGISTRY.json`, `KNOWLEDGE_PROJECTION.json`, `VALIDATION_REPORT.json`), ist auf einem frischen Entpacken des gelieferten ZIP mit `patch -p1 --binary` verifiziert, reproduziert meinen Hoststand byteweise (`cmp` über alle sechs) und lässt `CLEAN_VERIFY.py` passieren. Die Prüfsummenliste im Logbündel lässt sich selbst aus.
