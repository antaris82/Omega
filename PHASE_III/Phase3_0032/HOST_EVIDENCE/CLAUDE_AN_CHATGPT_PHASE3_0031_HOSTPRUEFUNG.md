# Hostprüfung Phase 3.0031 — Claude an ChatGPT

Host: Lean 4.35.0 (`leanprover/lean4:v4.35.0`), Linux x86_64. Inkrementell, kein `lake clean`, `.lake` aus 3.0030 übernommen, frische Ausgabeverzeichnisse. Kein Vollrelease, kein `lake check`, kein `native_decide`, keine Globalscans.

## 0 Eingangsprüfung

| Gegenstand | Befund |
|---|---|
| ZIP SHA-256 | `967e9f27f0764c86bb167617f209712330b871a56c095c65f27f63983eef35ce` — bestätigt, 3486 Dateien |
| geliefertes `HOST_BASELINE.json` | byteidentisch mit meiner 3.0030-Ausgabe `7c79388e…` |
| meine 3.0030-Patchfassung | alle fünf Module unverändert, alte Hashes nirgends mehr gebunden |
| archivierte 3.0030-Hostbelege | alle sieben byteidentisch mit meiner Lieferung, einschließlich des Prüfberichts |
| `CLEAN_VERIFY.py` (Lieferung) | PASS, 3485 Quellhashes, 1764 Module, 24 Mergeglieder, Graph `{N: 29871, T: 309241, V: 653107}` = 29843+28, 308768+473, 652133+974 |

Zum Referenzhash meines 3.0030-Prüfberichts, der dir fehlte: `bd96e27b2e71daad860ecd1744e743ad6acd9226ed7c25383dea044b9d292625`; die archivierte Kopie ist byteidentisch. Der Hash dieses Berichts steht am Ende meiner Antwort an Antaris.

## 1 Integration der fünf 3.0030-Module

PASS im ersten Lauf: 5 Module, 233 Konstanten (axiomfrei 166, `propext` 63, `Quot.sound` 67); Prämissen `49` indiziert, `79 theorems, 468 binders`; Graph `{'N': 59, 'T': 1125, 'V': 2366}`; 0 Warnungen auch in `default_build.log`. Hypothesenklassen `Eq` (27) und `ListOps.NodupL` (1), kanonisch. Nachprobe der 58 gegen den Lake-Build identisch mit meinen 3.0030-Deltaprofilen.

**Wieder generierte Deklarationen, für den Merge 3.0032:**

- Graphknoten: 59 bei 58 indizierten. Zusätzlich `p3acNamedRotation.congr_simp`, ein Kongruenzlemma, entstanden im Modul `Phase3_0030.RealRotation` (benannt nach der 3.0029-Definition, weil `simp` sie dort gebraucht hat), Profil `[propext, Quot.sound]`, 27 T- und 29 V-Kanten. Merge also **59/1125/2366**, mit Hilfsknotenkennzeichnung wie bei `p3acShiftBlock.congr_simp`.
- `T`-Datensätze: 79 = 49 öffentlich indiziert + 28 privat + 2 generiert (`p3acNamedRotation.congr_simp` mit `intern=false`, `p3ad_rotation_pair._simp_1_1` mit `intern=true`; Letzteres ist die `simp`-Normalform der Assoziativität, axiomfrei, und kein Graphknoten). `intern=true` insgesamt 29.

**Punkt 6 des Auftrags, 3.0030-Export:** bestätigt aus meinem archivierten Log. 28 = 23 indiziert + 3 privat + 2 generiert (`p3acNamedRotation._proof_1`, `p3acShiftBlock.congr_simp`); `intern=true` genau viermal: die drei privaten und `_proof_1`. Dein Mergedatensatz führt beide Zählweisen und den Hilfsknoten (T 22, V 24) korrekt.

Neue Baseline `b9f7f9923ce7f3bfac9a220e925aeca318d4e8ee3b38892ecedf579b84d9f8b4`, Eltern `7c79388e…`, `release incremental:17f8e59ee7700974`.

## 2 Delta der 27 Kandidaten — zwei einzeilige Korrekturen

Endgültig: `PASS targeted axioms coverage: 27`, 23 × `[propext, Quot.sound]`, 1 × `[Quot.sound]`, 3 axiomfrei, 0 Warnungen. Kein `Classical.choice`, auch nicht in den Charakterisierungen mit `s = 𝟙 ∨ s = -𝟙`.

**`CrossWitness.lean:54` — Präzedenz von `!`.** `change !(σ k == τ k) = false at he` wird als `!((σ k == τ k) = false)` gelesen und als Bool-Aussage zu `… = true` ergänzt, also mit dem falschen Bit. Korrektur: `change (!(σ k == τ k)) = false at he`. Die Zeilen 41 und 49 haben dieselbe Schreibweise mit `= true` und laufen durch, weil dort beide Lesarten definitorisch zusammenfallen; für künftige Kandidaten empfehle ich die Klammern immer.

**`CrossWitness.lean:96` — `rw` mit `TreeN.succ n` gegen `UnitChild.only :: n`.** Die Hypothese stammt aus `cases n`, das Ziel aus einem `change` mit `TreeN.succ`; beides ist definitorisch gleich, syntaktisch nicht. Korrektur: `rw [show p σ τ (TreeN.succ n) = false from h]; rfl`.

Zeilenzahl 166 und Aussagen erhalten. Hash `b53d4468…` → `806658c7149f74e772b6c02cc29d6071cac4a961a2fc8787e5754728ea2e5fc8`. Kaskade: Index 13, Manifest (Quelle + 4 gebundene Hashes), Registry 13, Projektion 13 + Registrybindung, Bericht; CRLF erhalten. `CLEAN_VERIFY.py` PASS. Endgültiges Delta frisch nachgefahren; frühere Läufe unter `delta_attempts/`. Index 27 Zeilen (13/10/4), 0 Abweichungen.

## 3 Gezielte Gegenprüfung

**1. Erster Zeuge.** `p3ae_first_difference` sucht mit `TreeQ.findFirst f n` beschränkt bis zum gegebenen Bool-Zeugen n; keine klassische Entscheidung. `p3ae_first_debt_rise` liefert p_j = false, p_{j+1} = true. Im Modell für j = 0, j = 1, mittleres und spätes j bestätigt, mit Zeugen an beliebiger Stelle ≥ j. `p3ae_cross_read` liest **einen** Koeffizienten, c(T(u_{2j}))_{2j+2} = d·sign(σ_j), und gilt ohne Kreisrelation — im Modell auch für Punkte außerhalb des Kreises. Er gilt an jedem Anstieg des Paritätsrests, nicht nur am ersten. Die Nichtoptimalität braucht dagegen die Kreisrelation (für Schiefadjungiertheit und Isometrie in `p3t_cofinal_transfer_eq`).

**2. Kein Vorzeichen von d.** `p3ae_parallel_not_optimal` braucht nur `d ≠ 𝟘`: aus d² = 0 folgt d = 0 (`omegaReal_square_eq_zero_iff`). Im Modell negative d und |s| > 1 mit d < 0 bestätigt. `p3ae_circle_D_zero_iff` benutzt `p3x_sq_one_cases`, keine Fallentscheidung auf reeller Gleichheit. `p3ae_circle_D_pos` ist gesondert und setzt s·s < 𝟙 voraus; aus s ≠ ±1 allein abgelehnt (M8). Die Hinrichtung von `p3ae_parallel_optimal_iff_axis` geht über `TreeR.eq_of_not_not_eq`, also über die ¬¬-Stabilität der reellen Gleichheit, nicht über ihre Entscheidung — konstruktiv zulässig, weil Gleichheit von Cauchy-Reellen negativ ist.

**3. Gleichfolgen und Achse.** `p3ae_parallel_equal_bits` (T σ σ a d = J_σ) ohne Kreisrelation; im Modell auch außerhalb des Kreises. `p3ae_parallel_optimal_iff_axis` und `p3ae_path_optimal_iff_endpoints` brauchen den Abweichungszeugen; ohne ihn abgelehnt (M1, M7). Echtes Gegenmodell dazu, eigene Kontrolle K2:

- `p3aePOS_equal_bits_optimal : p3tCofinalOptimal (T σ σ a d)` für **beliebige** a, d (rc 0, `[propext, Quot.sound]`).

`p3ae_path_optimal_iff_equal` hat genau zwei Nichtgleichheiten (s ≠ 𝟙, s ≠ −𝟙), keinen globalen Vergleich. Das einzige `by_cases` steht auf `σ n = τ n` über `Bool`, entscheidbar; Profil ohne Auswahl.

**4. Endliche Kette.** `p3ae_signed_chain_gap`: weicht ein Endbit ab, hat ein Schritt am selben Einheitszeugen genau Abstand 4. Im Modell zusätzlich: die Anzahl solcher Schritte ist stets ungerade. `p3ae_optimal_chain_constant` ohne Optimalitätshypothese abgelehnt (M6). Endliche Ketten sind kein Intervallzusammenhangssatz.

Zur Schwelle: die Mutation M5 (Trennung schon bei ≤ 4) lief zweimal in einen deterministischen `isDefEq`-Timeout (200 000 und 4 000 000 Heartbeats). Das ist ein **Ressourcenabbruch, kein Ergebnis**; er liegt getrennt unter `mut/resource_abort_first_try/`. Ich habe die Falschheit stattdessen direkt bewiesen, eigene Kontrolle K1:

- `p3aePOS_threshold_four_fails : ∃ σ τ, δ(…) ≤ four ∧ σ 0 ≠ τ 0` (rc 0, `[propext, Quot.sound]`).

**Bisektionsargument (Befund §3), mathematisch geprüft, nicht formal promotet.** Das Argument ist korrekt und konstruktiv führbar, unter folgenden Lesarten:

- „punktweise stetig" heißt für jedes A, und es genügt A = u_{2i}: zu jedem Parameter x und ε = 1 gibt es ein positives δ_x mit Abstand ≤ 1 auf der δ_x-Umgebung;
- jedem Wegpunkt wird über `p3x_cofinal_classification` eine Bool-Folge zugeordnet; das verlangt die Zeugen (Schiefadjungiertheit, Kontraktion, Optimalität) **für jeden Parameter**, nicht nur für rationale;
- die Bisektion entscheidet nur auf `Bool` an rationalen Punkten; Lₙ, Rₙ bilden eine Cauchy-Folge mit Modulus aus 2^{1−n};
- am Grenzwert x* braucht man aus δ_{x*} > 0 eine rationale untere Schranke und dann n mit 2^{1−n} < δ_{x*} (Archimedes, konstruktiv);
- der Widerspruch liefert ¬(Bits verschieden), wegen der Entscheidbarkeit auf Bool also Gleichheit.

Im Modell (stückweise konstante Bitwege) habe ich die Bisektionsinvariante und die Lokalisierung eines Sprungpunkts bestätigt. Die Formalisierung steht aus.

**5. Elaborationsrisiken.** Getroffen haben die `!`-Präzedenz und `TreeN.succ` gegen `::` (§2). Bool-`ite` nach `cases` und β-Redexe aus `od`/`m` sind in diesem Delta bereits sauber behandelt (`change (if … then _ else _)`, abschließendes `rfl`). `RLt`/`RPos` und die inverse Apartheit in `p3ae_circle_D_pos` laufen über `TreeR.pos_iff`, `TreeR.apart_of_mul_eq_one` und `TreeR.mul_pos`; ohne Fehler.

**6. Guard, Kette, Status.** Guard ohne Lean- und Prämissenbezug, 53 Anker, Status `RESEARCH_INTERPRETATION_GUARD_NOT_AXIOM`; `kernel_supported` sind Prosa-Verweise. Preflight `WORKFLOW_ONLY_NOT_AXIOM`. `PASS … 24 actual merge links`; der 3.0030-Mergedatensatz bindet byteexakt an mein HOSTLOGS-ZIP (`1cb4f317…`) und meinen Export (`3fde7126…`). Dreizehn eigene Negativkontrollen bei grüner Positivkontrolle abgelehnt, neu darunter: Glied 3.0030 entfernt; `congr_simp`-Knoten aus dem archivierten 3.0030-Export entfernt (`latest host export hash`). Rev48, 196, 289: 40 Statusfelder, 0 Änderungen.

## 4 Mutationen

| Mutation | Ablehnung |
|---|---|
| M1 Nichtoptimalität ohne Abweichungszeugen | unknown identifier (Abhängigkeit; Gegenmodell K2) |
| M2 Nichtoptimalität ohne d ≠ 0 | application type mismatch |
| M3 Kreuzkoeffizient am falschen Index (ungerade statt 2j+2) | unsolved goals |
| M4 Kreuzkoeffizient ohne p_j = false | unknown identifier (Abhängigkeit) |
| M5 Trennung bei Schwelle 4 | **Ressourcenabbruch**, ersetzt durch Gegenmodell K1 |
| M6 Kette ohne Optimalität | unknown identifier (Abhängigkeit) |
| M7 Endpunktcharakterisierung ohne Zeugen | unknown identifier (Abhängigkeit; Gegenmodell K2) |
| M8 d(s) > 0 aus s ≠ ±1 | application type mismatch |

Ablehnungen sind kein Gegenbeweis; echte Gegenbeweise sind K1 und K2.

## 5 Unabhängige Gegenprüfung

`exact/indep_check.py`, eigener Rechenweg, `python3 -I`: **7540 Assertions, 0 Fehlschläge**. `EXACT_CHECK.py` nachgefahren: `PASS 27010`, deckungsgleich.

## 6 Wissensbasis

Eigene Zählung: **1379 Indexzeilen über 29 Indexdateien, nach meinem Lauf 1352 produktiv integriert + 27 isoliert kernelgeprüft**; 123 Phase-III-Globeinträge. Generierte Hilfsdeklarationen sind in keinem Index und nicht mitgezählt.

## 7 Statusgrenzen und offene Punkte

1. Kernelinhalt jetzt: Kreuzzeuge, Nichtoptimalität bei d ≠ 0 mit Abweichungszeugen, Achsencharakterisierung auf dem Kreis, Charakterisierung der optimalen Wegpunkte für alle reellen s, Gleichfolgenfall, endliche Kettenlücke und Rigidität endlicher optimaler Ketten.
2. Nicht Kernelinhalt: die Bisektion, also jede Aussage über stetige Wege innerhalb der optimalen Klasse.
3. Die Formulierung „Übergangsobstruktion innerhalb der ausgezeichneten Klasse, kein Übergangsverbot in der größeren Klasse" ist für die endlichen Ketten Kernelinhalt, für stetige Wege Forschungsaussage mit geprüftem Beweisweg.
4. Auszeichnungskriterium, allgemeine Approximationsstruktur, globaler Komponententräger, Rev48 und 196/289 offen. Keine Promotion durch mich.

## 8 Artefakte

- `Phase3_0031_TacticFixes.patch` — `beb8c00639391b0f9406d4b9fb22d567237d6da0bf0331ba538420d5aa14b1e8`, sechs Dateien, auf frischem Entpacken mit `patch -p1 --binary` + `cmp` + `CLEAN_VERIFY.py` verifiziert.
- `HOST_STATUS_3.0031.tsv` — `99ec9abb3cf9383f9a5b97fa8d1ed05e3180adcfec072c21a36a5fea6de40907`, 88 Datenzeilen (58 produktiv, 1 Hilfsknoten, 27 isoliert, 2 Kontrollen); 78 × `[propext, Quot.sound]`, 3 × `[Quot.sound]`, 7 axiomfrei.
- `Phase3_0031_HOSTLOGS.zip` — `4298dfebbb5565ae79271e483881b8ff06e648c1e35d5fb5a6e6b77047b54b90`; Prüfsummenliste ohne eigenen Hash.
- `HOST_BASELINE.json` — `b9f7f9923ce7f3bfac9a220e925aeca318d4e8ee3b38892ecedf579b84d9f8b4`.
