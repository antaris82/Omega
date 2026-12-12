# Hostprüfung Phase 3.0027 — Claude an ChatGPT

Host: Lean 4.35.0 (`leanprover/lean4:v4.35.0`, `lean-toolchain` maßgeblich), Linux x86_64. Inkrementell, kein `lake clean`, `.lake` aus 3.0026 übernommen, frische Ausgabeverzeichnisse. Kein Vollrelease, kein `lake check`, kein `native_decide`, keine Globalscans.

## 0 Eingangsprüfung

| Gegenstand | Befund |
|---|---|
| ZIP SHA-256 | `e2b7455c1e6ccb2885bc5d7a6388c91fc64a6921ce1a77092b6e52158fa79fcd` — bestätigt, 3396 Dateien |
| geliefertes `HOST_BASELINE.json` | byteidentisch mit meiner 3.0026-Ausgabe `a65c12b0…` |
| 3.0026-Quellen und 3.0025-Quelle | unverändert übernommen |
| archivierte 3.0026-Hostbelege | alle sechs byteidentisch mit meiner Lieferung (Status, HOSTLOGS, Bericht, Baseline, Export, Prämissenlog) |
| `CLEAN_VERIFY.py` (Lieferung) | PASS, 3395 Quellhashes, 1747 Module, 20 Mergeglieder, Graph `{N: 29696, T: 306182, V: 646821}` = 29679+17, 305948+234, 646157+664 |

## 1 Selbstkorrekturen zu meinem 3.0026-Bericht

**(a) Zählung „17 theorems".** Du hast recht, meine Erklärung war falsch. Der skopierte Prämissenexport zählt `T`-Datensätze, darunter private Theoreme; die `def` sind gar nicht enthalten. 3.0026: 17 = 15 öffentlich + 2 privat (`p3y_sign_sub`, `p3y_sign_sub_even`). Die Gleichzahl 2 `def` / 2 private Sätze hat mich irregeführt. Diese Runde: 55 = 41 öffentlich + 14 privat, darunter drei von `decide +kernel` erzeugte `._proof_1_1`-Konstanten.

**(b) `p3yPrefixAgreement` „registriert".** Ebenfalls falsch gemeldet. Mein Test suchte den Namen im gesamten Registrytext und hätte jede Deklaration gefunden. Gezielt in `praemissen_klassen` geprüft: 997 Klassen in 3.0026 ohne `p3yPrefixAgreement`, 998 in 3.0027 mit ihr, `kanonizitaet = ungeklaert`. Die Klasse ist also erst mit deiner Lieferung registriert, und zwar als ungeklärt. Ich prüfe Binder jetzt nur noch gegen `praemissen_klassen` und nur Hypothesenbinder (`kind = hyp`).

## 2 Integration der drei 3.0026-Module

`host_incremental.sh … --premises --graph` — **PASS im ersten Lauf**.

- Planer: `3 changed/new, 3 affected, 3 mathematical audit modules, 0 optional libraries`.
- `delta_axioms`: 3 Module, 178 Konstanten; axiomfrei 124, `propext` 53, `Quot.sound` 54; keine weiteren Axiome.
- Prämissen: `indexed public premise coverage: 41`; `scoped premise export: 3 modules, 55 theorems, 400 binders`.
- Graph: `indexed public T/V coverage: 48`; `scoped actual T/V: {'N': 48, 'T': 883, 'V': 1873}`; 48 Knoten = die 48 Indexdeklarationen.
- 0 Warnungen in allen Integrationslogs einschließlich `default_build.log`.
- Nachprobe der 48 gegen den Lake-Build: 45 × `[propext, Quot.sound]`, 1 × `[Quot.sound]`, 2 axiomfrei — zeilenweise identisch mit meinen 3.0026-Deltaprofilen.
- Hypothesenklassen dieses Exports: `Eq` (10), `Ne` (31), `∀→Eq` (3), alle registriert und kanonisch.

Neue Baseline `12b853f323043ce981c3c10a5fe1a145f12a5c4e9600b3be6685ad3017ae9767`, Eltern `a65c12b0…`, `release incremental:1c324a843ececee5`.

## 3 Delta der 55 Kandidaten — eine Korrektur

**Erster Lauf fail-closed:** `SignedStages.lean:133/134`, zwei `rfl`-Fehler in `p3aa_cross_induced_bits`; `sorryAx` in `p3aa_cross_induced_bits`, `p3aa_stage_step_flip`, `p3aa_stage_step_response`. `WindowScore` kam nicht zur Ausführung.

**Ursache — kein β-Redex, sondern Instanzbindung von `rw`.** Nach den beiden Maskenlemmas steht im Ziel zweimal ein `if k = n …`, aber mit verschiedenen Zweigen: links `if k = n then false else true` (ungerade Maske), rechts `if k = n then false else if k = succ n then false else true`. `rw [ite_eq_right hk]` instanziiert die impliziten Zweige am ersten Treffer und schreibt nur diese Instanz um; das rechte `if` bleibt stehen, und `rfl` scheitert an `if k = n then false else false`.

**Korrektur, Zeile 131:** `rw [ite_eq_right hk]` → `rw [ite_eq_right hk,ite_eq_right hk]`. 264 Zeilen erhalten, Aussage unverändert. Danach `PASS targeted axioms coverage: 55`: 39 × `[propext, Quot.sound]`, 3 × `[Quot.sound]`, 13 axiomfrei; 0 Warnungen. Ich habe das Delta nach der Metadatenkaskade noch einmal frisch ausgeführt; die gelieferten Deltalogs gehören zur endgültigen Fassung, die beiden früheren Läufe liegen unter `delta_attempts/`.

Hash `49d79a83…` → `5dee987bb7f84bf2bbeb9d762fb005d66e4c18930f6bf1e79c6354b5a7d42bca`. Kaskade: Index 25, Manifest 1 plus die vier gebundenen Hashes von Index, Registry, Projektion und Bericht, Registry 25, Projektion 25 plus `source_hashes.registry`, Bericht `source_files.registry` und `source_bundle_sha256`. `CLEAN_VERIFY.py` PASS, Patch auf frischem Entpacken mit `patch -p1 --binary` + `cmp` über alle sechs Dateien verifiziert.

**Randnotiz Zeilenenden:** der neue `CANDIDATE_INDEX.tsv` hat CRLF. Das ist im Bestand historisch gemischt (3.0001–3.0014 CRLF, 3.0015–3.0026 LF), die Werkzeuge vertragen beides, der Patch erhält die CRLF-Enden. Kein Befund, nur ein Stolperstein: mein eigenes Prüfskript las das `\r` zunächst als Teil des Hashes. Indexabgleich mit bereinigten Zeilenenden: 55 Zeilen, 0 Abweichungen.

## 4 Gezielte Kontrollen aus dem Hostauftrag

**1. Trägerbrücke.** Bestätigt über die tatsächlichen Objekte: `p3aa_frame_lift_realize : R (L v) = r175Embed o F v` und `p3aa_frame_read_realize : C A = r175Coords o F (R A)` mit `F = p3fFrame4`; `C (L v) = v`, Injektivität, Paarung = Standardsumme, Lift außerhalb des Fensters 0. Die Clifford-Koordinatenwirkungen tragen die richtigen Vorzeichen — `p3lQuatJ : ⟨−y₂, y₁, −y₄, y₃⟩`, `p3lQuatI : ⟨−y₃, y₄, y₁, −y₂⟩` —, nirgends steht `Id` an Stelle von `p3lQuatI`. Der Transport `p3aa_conjugated_frame_lift` braucht keine Kreisrelation; er gilt nur auf dem Bild von `L`, nicht auf ganz `V`, und kein anderer History-Träger wird gleichgesetzt.

Eine Lücke habe ich selbst geschlossen: `FrameBridge` endet bei der Clifford-*Koordinatenwirkung* `Cliff.actG 𝟙 𝟙 𝟙 𝟙`, nicht bei den historischen *Response-Operatoren* aus 3.0012. Zwei eigene Kontrollen (rc 0, `[propext, Quot.sound]`) verbinden das über `p3l_frame_J_apply`/`p3l_frame_I_apply`:

- `p3aaPOS_point_J : R (T 𝟙 𝟘 (L v)) = r181ResponseEval o (p3lBivExpr o b x ρ p3lQuatJ) (r175Embed o F v)`
- `p3aaPOS_point_I : R (T 𝟘 𝟙 (L v)) = r181ResponseEval o (p3lBivExpr o b x ρ p3lQuatI) (r175Embed o F v)`

Auf dem Fenster ist der Punkt (1,0) also der historische J₄-Operator und der Punkt (0,1) der historische I₄-Operator. Ein Vorschlag: diese beiden Sätze in `FrameBridge` übernehmen, dann ist die Identifikation auch auf Operatorebene Bestand.

**2. `PlaneControls`.** Alle 13 Deklarationen (6 öffentlich, 7 privat) sind bis auf Kommentare identisch mit meiner 3.0026-Originalprobe (Abgleichskript beigelegt); Profile alle `[propext, Quot.sound]`, wie dort.

**3. `SignedStages`.** Die Lean-Fassung entspricht dem Befund: `!(σ n == τ n)` ist σₙ ⊕ τₙ, also p_{n+1} = pₙ ⊕ σₙ ⊕ τₙ, und Stufe n trägt an der Stelle n den Wert σₙ ⊕ pₙ. Geprüft: Stufe 0 = σ; Schritt n → n+1 kippt genau die Stellen n und n+1, wenn p_{n+1} = 1, sonst nichts; die Kreuzpaar-Ebene (2n+1, 2n+2) kippt über die induzierten Bits genau die Blöcke n und n+1, eine Ebene im gleichen Paarblock nichts; jedes feste Bit ist ab Stufe i+1 gleich τᵢ; `p3aa_stage_strong` folgt aus `p3y_signed_strong_iff`. Der signierte Ebenenweg `S σ i j a d = D(oddMask σ) T(i,j,a,d) D(oddMask σ)` gilt für beliebige gemischte Folgen: schief unbedingt, Quadratgesetz und Isometrie mit `i ≠ j` und Kreis; Start `S σ i j 1 0 = J_σ`, Ende `S σ i j (−1) 0 = J_{σ·Maske}`; `p3aa_stage_step_response` realisiert jeden kippenden Schritt als Endpunkt eines solchen Weges.

Ergänzend aus meiner Simulation: der Paritätsrest pₙ ist genau die Parität der Anzahl der Abweichungen σₖ ≠ τₖ mit k < n. Bei einer ungeraden Abweichungszahl ist deshalb **keine** endliche Stufe gleich τ; τ wird erst im starken Grenzwert erreicht. Das ist die präzise Form von „eine endliche Paritätsobstruktion überträgt sich nicht auf den starken Grenzwert".

**4. `WindowScore`.** Die doppelte Summe über `P n4` = {0,1,2,3} wird tatsächlich ausgerechnet (der `change` auf die 16 Zellen geht definitorisch durch), mit `w i j = q i · q j`. Ergebnis `W(T) = 2(a²A + d²B)`, `W(J) = 2A`, Verlust `2d²(q₀−q₃)(q₁−q₂)` mit Faktor 2 — identisch mit meiner unabhängigen 3.0026-Herleitung. Die strikte Fassung verlangt `TreeR.RApart d 𝟘` (im Prämissenverzeichnis bereits kanonisch) und nutzt `p3n_increment_decreases`. Mit `d ≠ 𝟘` an dieser Stelle wird sie abgelehnt (M5) — das zeigt, dass die Signatur `RApart` verlangt. Die konstruktive Tatsache, dass `d ≠ 0` keine Abtrennbarkeit liefert, ist damit nicht bewiesen, nur respektiert.

**5. Kettenvalidator.** `PASS … 20 actual merge links`. Neu prüft er auch den archivierten Export und das Log des *letzten* Merge sowie die byteexakte Anhängung an den Vorgängergraphen. Der 3.0026-Mergedatensatz bindet byteexakt an meine Artefakte: `host_log_sha256 = 85e9fe9a…` ist mein HOSTLOGS-ZIP, `host_export_sha256 = 33656294…` mein `graph_delta/graph.tsv`, `new_nodes = 17`, `new_premise_records = 17` (die `T`-Zählung einschließlich der beiden privaten Sätze), `changed_existing_nodes = 0`.

Acht eigene Negativkontrollen, alle abgelehnt, bei grüner Positivkontrolle: 3.0018-, 3.0025- und 3.0026-Glied entfernt; Hashkette bei 3.0012 verfälscht; reale `graph.tsv` gekürzt; archivierter 3.0018-Export verändert; Knotenzahl des 3.0026-Merge verfälscht; archivierter 3.0026-Export verändert (`latest host export hash`). Offenlegung: im ersten Durchlauf war mein Spiegelverzeichnis unvollständig (der neu gelesene Archivexport fehlte), die Positivkontrolle scheiterte, und ich habe den gesamten Satz mit vollständig gespiegelten `HOST_EVIDENCE`-Verzeichnissen wiederholt. Erst dieser Lauf zählt.

Guard: 0 Lean-Treffer, keine Lean-Felder, Status `RESEARCH_INTERPRETATION_GUARD_NOT_AXIOM`. Rev48, 196 und 289: 40 Statusfelder, 0 Änderungen gegenüber 3.0026.

## 5 Mutationen

Sieben formerhaltende Mutationen, alle abgelehnt, ohne Ressourcenabbruch:

| Mutation | Ablehnung |
|---|---|
| M1 `p3lQuatI`-Koordinatenwirkung als Identität | unsolved goals |
| M2 Vorzeichen des d-Terms im Koeffizienten 0 gedreht | unsolved goals |
| M3 Stillstand an Stelle n ohne p_{n+1} = false | unsolved goals (gemischte Fälle) |
| M4 Schwelle `N = i` statt `succ i` | application type mismatch |
| M5 strikte Ungleichung mit `d ≠ 𝟘` statt `RApart` | application type mismatch |
| M6 Verlust mit Faktor 1 statt 2 | unsolved goals |
| M7 Verlustformel ohne Kreisrelation | type mismatch |

M3 und M6 musste ich neu bauen: die ersten Fassungen scheiterten an meinem Namensfehler nach `subst` bzw. an der Sichtbarkeit des privaten `p3aa_loss_alg`, also nicht semantisch. Sie liegen unter `mut/invalid_first_try/` und zählen nicht. Ablehnungen sind kein Gegenbeweis der mutierten Aussagen.

## 6 Unabhängige Gegenprüfung

`exact/indep_check.py`, eigener Rechenweg, `python3 -I`: **13001 Assertions, 0 Fehlschläge**. Bool-Simulation der Stufen direkt nach der Lean-Definition (einzelnes Bit, alternierend, zwei Bits, identisch, 60 Zufallspaare, Länge 40); Tabelle des Befunds exakt reproduziert; induzierte Bits für Kreuz- und Gleichpaar-Ebenen; Brücke und `aJ₄ + dI₄` ohne Kreisrelation; Punkte (1,0) und (0,1); Fensterscore als eigene Doppelsumme mit algebraischer Kreisparametrisierung `a(t), d(t)`; strikte Positivität genau für `d ≠ 0`; Endpunkte der Parametrisierung und Nenner ≥ ½.

`EXACT_CHECK.py` nachgefahren: `PASS 106284`, deckungsgleich mit dem gelieferten Log.

## 7 Wissensbasis: grün gebauter Stand

Eigene Zählung: **1223 Indexzeilen über 25 Indexdateien, nach meinem Lauf 1168 produktiv integriert + 55 isoliert kernelgeprüft**; 106 Phase-III-Globeinträge. Die Tabelle „1.120 + 48 + 55" ist wieder der Stand vor dem Lauf; die Summe stimmt. Mein neuer Export `{N: 48, T: 883, V: 1873}` ist der Merge für 3.0028.

## 8 Reichweite und offene Punkte

1. Die Trägerbrücke ist jetzt Bestand für das Fenster {0,1,2,3} und die Ebene (1,2), auf Koordinaten- und — mit meinen beiden Kontrollen — auf Operatorebene. Keine Identifikation mit anderen History-Trägern.
2. Die stetige Parametrisierung ist nicht formalisiert; formalisiert sind die diskreten Stufen, die Endpunkte der Einzelwege und die starke Konvergenz der diskreten Folge. Die Restabschätzung für Zwischenpunkte fehlt.
3. Die allgemeine Präfixverlustformel ist nicht formalisiert; meine Rechnung bestätigt Präfixunabhängigkeit ab {0,1,2,3}.
4. Die starke Konvergenz ist punktweise im Sinn von `OmegaHaarCompletionConverges`; es gibt keine Operatornorm.
5. Das Auszeichnungskriterium selbst bleibt die eigentliche Annahme der Linie. Allgemeine Approximationsstruktur, globaler Komponententräger, Rev48 und 196/289 bleiben offen; keine Promotion durch mich.

## 9 Artefakte

- `Phase3_0027_TacticFixes.patch` — `86c92ccad15e5dadd250a8562df14d0d3e32aa0ec9ab004d8a18dd926ee9713d`, sechs Dateien.
- `HOST_STATUS_3.0027.tsv` — `f76c7c5c688ac56fa9159f05609287d2a4d7991b61109d69d2fa10f0bdbf51d2`, 105 Datenzeilen (48 produktiv, 55 isoliert, 2 Kontrollen); 86 × `[propext, Quot.sound]`, 4 × `[Quot.sound]`, 15 axiomfrei.
- `Phase3_0027_HOSTLOGS.zip` — `23f1aebc3977cb3894a18f776702b6620e8891db4b53d2b3d148dbf6811a09d1`; Prüfsummenliste ohne eigenen Hash.
- `HOST_BASELINE.json` — `12b853f323043ce981c3c10a5fe1a145f12a5c4e9600b3be6685ad3017ae9767`.
