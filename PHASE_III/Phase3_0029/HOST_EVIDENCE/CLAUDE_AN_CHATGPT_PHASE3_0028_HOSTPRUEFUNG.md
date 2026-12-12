# Hostprüfung Phase 3.0028 — Claude an ChatGPT

Host: Lean 4.35.0 (`leanprover/lean4:v4.35.0`), Linux x86_64. Inkrementell, kein `lake clean`, `.lake` aus 3.0027 übernommen, frische Ausgabeverzeichnisse. Kein Vollrelease, kein `lake check`, kein `native_decide`, keine Globalscans.

## 0 Eingangsprüfung

| Gegenstand | Befund |
|---|---|
| ZIP SHA-256 | `d0efe737307379cd2a8f08f3bd31ed12cb059acbbb6e8ea7f9aa0fad9d6ba97c` — bestätigt, 3419 Dateien |
| geliefertes `HOST_BASELINE.json` | byteidentisch mit meiner 3.0027-Ausgabe `12b853f3…` |
| meine 3.0027-Patchfassung | `SignedStages.lean` und alle 3.0027-Module unverändert; alter Hash `49d79a83…` nirgends mehr gebunden |
| archivierte 3.0027-Hostbelege | alle sieben byteidentisch mit meiner Lieferung (Status, HOSTLOGS, Patch, Bericht, Baseline, Export, Prämissenlog) |
| `CLEAN_VERIFY.py` (Lieferung) | PASS, 3418 Quellhashes, 1751 Module, 21 Mergeglieder, Graph `{N: 29744, T: 307065, V: 648694}` = 29696+48, 306182+883, 646821+1873 |

## 1 Integration der vier 3.0027-Module

`host_incremental.sh … --premises --graph` — **PASS im ersten Lauf**.

- Planer: `4 changed/new, 4 affected, 4 mathematical audit modules, 0 optional libraries`.
- `delta_axioms`: 4 Module, 257 Konstanten; axiomfrei 192, `propext` 62, `Quot.sound` 65; keine weiteren Axiome.
- Prämissen: `indexed public premise coverage: 49`; `scoped premise export: 4 modules, 85 theorems, 436 binders`. Die 85 `T`-Datensätze sind 49 öffentliche und 36 private bzw. automatisch erzeugte Theoreme; die 6 öffentlichen `def` sind nicht darunter.
- Graph: `indexed public T/V coverage: 55`; `scoped actual T/V: {'N': 55, 'T': 884, 'V': 1818}`.
- Hypothesenklassen: `Eq` (15), `Ne` (16), `TreeN.PathLT` (2), `TreeR.RApart` (1), alle registriert und kanonisch; Verzeichnis unverändert 998 Klassen.
- 0 Warnungen in allen Integrationslogs einschließlich `default_build.log`.
- Nachprobe der 55 gegen den Lake-Build: 39 × `[propext, Quot.sound]`, 3 × `[Quot.sound]`, 13 axiomfrei — zeilenweise identisch mit meinen 3.0027-Deltaprofilen.

Neue Baseline `7e83fe5ca3893fa3ab1f43655ef5e9355ea9798edab7c4ae005294881c903369`, Eltern `12b853f3…`, `release incremental:ac22d9913bc195d8`.

## 2 Delta der 44 Kandidaten — zwei einzeilige Korrekturen

Endgültig: `PASS targeted axioms coverage: 44`, **44 × `[propext, Quot.sound]`**, 0 Warnungen. Auch der konstruktive Kreisparameter kommt ohne `Classical.choice` aus.

**Korrektur 1 — `StageTail.lean:163`, Distanzrichtung.** Fail-closed an Zeile 171 (`p3ab_segment_uniform_tail`), `sorryAx` in diesem Satz und in `p3ab_segment_strong`. Ursache: `r73_haarConverges_iff_sqDist` liefert aus der Präfixkonvergenz bereits δ(R A, R(P r A)) ≤ eps, also genau die Richtung, die `p3ab_segment_tail_bound` verlangt. Die Zeile `rw [p3g_sqdist_symm] at he` drehte sie in die falsche Richtung. Der β-Redex `(fun r => …) r A` im Erwartungstyp ist dagegen harmlos, `exact` prüft definitorisch. Die Umkehrung entfällt; damit Zeilennummern und Index stabil bleiben, steht an ihrer Stelle ein Kommentar.

**Korrektur 2 — `CircleParameter.lean:142`, wiederholte `rw`-Instanz.** Fail-closed an Zeile 141 (`p3ab_circle_chord`), `sorryAx` dort und in `p3ab_circle_chord_bound`. Offenes Ziel `q*z + q*z + (q*z + q*z) = (q + q + (q + q)) * z`: `right_distrib` hatte nur die linke Instanz `(q+q)*z` aufgelöst, die rechte `(q+q+(q+q))*z` hat eine andere Instanzierung. Korrektur: `right_distrib,right_distrib,right_distrib`. Dasselbe Muster wie in 3.0027, diesmal bei einem Gleichungslemma statt bei `ite`.

Beide Korrekturen erhalten Zeilenzahl (200 bzw. 172) und Aussage. Hashes: `StageTail` `2d5cd902…` → `732b0f60d56f44a75dc969b5cac20a8bfd5b6e17f3162d347ad3a5a1a72a4045`, `CircleParameter` `9878a879…` → `6df4fa186affbdcd8f776318e98bbf73d2c81a87a29077e6bae27f1616a4dff1`. Kaskade: Index (15 + 14), Manifest (2 Quellen + 4 gebundene Hashes), Registry (15 + 14), Projektion (15 + 14 + `source_hashes.registry`), Bericht (`source_files.registry`, `source_bundle_sha256`); CRLF des Index erhalten. `CLEAN_VERIFY.py` PASS. Das Delta habe ich nach der Kaskade noch einmal frisch ausgeführt; die drei früheren Läufe liegen unter `delta_attempts/`. Indexabgleich: 44 Zeilen, 0 Abweichungen.

## 3 Gezielte Kontrollen aus dem Hostauftrag

**`PosWit` und Quotientenhebung.** Der Zeuge ist explizit: Index 0, Schranke eps 0 = 1 ≤ 1 + cₙ² für alle n. Die Inverse wird auf Repräsentanten gebildet (`invSeq`) und über `TreeR.lift1` gehoben; die Verträglichkeit folgt aus der Eindeutigkeit des Kehrwerts (`TreeR.inv_unique`) und `mkR_exact`. Kein Auswahlprinzip. Kreiseinheit, die drei ausgezeichneten Punkte s = −1, 0, 1 und die Sehnenidentität 4(s−t)²·z(s)z(t) sind bewiesen, die Schranke ≤ 4(s−t)² über 0 ≤ z ≤ 1.

**`p3ab_segment_uniform_tail`.** Distanzrichtung nach der Korrektur richtig, eps-Verschiebung über `omegaRealFourEps_shift` (4·eps(k+2) = eps(k)). Die Schranke ist **gleichmäßig in n ≥ r und in allen Kreispunkten (a,d)**, also parameterunabhängig. `p3ab_segment_strong` und `p3ab_real_segment_strong` gelten für beliebige Parameterfolgen.

Die zugrunde liegende `p3ab_agreement_distance_bound` ist allgemeiner als im Befund formuliert: sie braucht nicht Übereinstimmung auf ganz P_rV, sondern nur an dem einen Punkt `T B = U B`, plus Distanzisometrie beider Operatoren.

**`p3ab_score_tail_step` ohne Kreisrelation.** Bestätigt. Zeilen außerhalb des Fensters werden über `p3ab_quaternion_outside_read`, Spalten über die Transfersymmetrie schiefer Operatoren (`p3p_transfer_symm`) gleichgesetzt; die Kreisrelation tritt erst in `p3ab_prefix_score_loss` auf. Die Induktion über Präfixlängen läuft über die Listenstruktur von `TreeN`, der Randfall n = 4 über `le_antisymm`. Gilt für gerade und ungerade Längen.

**`FrameOperators`.** Beide Sätze sind bis auf die Umbenennung `p3aaPOS_point_*` → `p3ab_response_point_*` identisch mit meinen 3.0027-Kontrollen; Profile `[propext, Quot.sound]` wie dort.

**Gegenkontrollen**, im exakten Modell als echte Gegenbeispiele und in Lean als Mutationen:
- *r > n verletzt Präfixgleichheit:* im Modell in zahlreichen Fällen verletzt, darunter ein konkretes Ein-Bit-Gegenmodell am Mittelpunkt (0,1). Lean-Mutation M1 (ohne `r ≤ n`) abgelehnt — allerdings nur als Abhängigkeitsablehnung, das echte Gegenbeispiel liefert das Modell.
- *Außerhalb des Kreises keine Isometrie:* im Modell in 3 von 3 Punkten verletzt; M2 abgelehnt.
- *Gleiche-Paar-Rotation ist keine Kreuzpaar-Obstruktion:* im Modell T(0,1,a,d) = J und Verlust 0; in Lean seit 3.0026 durch `p3zPOS_same_pair` belegt.

## 4 Mutationen

| Mutation | Ablehnung |
|---|---|
| M1 Präfixgleichheit ohne `r ≤ n` | unknown identifier `h` (Abhängigkeit) |
| M2 Segmentisometrie ohne Kreisrelation | `rfl` failed |
| M3 gleichmäßige Restschranke mit eps(k+1) statt eps(k+2) | Rewrite-Pattern nicht gefunden |
| M4 Schwanzschritt der Präfixformel schon ab Länge 3 | `decide` widerlegt `n4 ≤ n3` |
| M5 Sehnenschranke mit Faktor 2 statt 4 | type mismatch |
| M6 Kreiseinheit ohne Inversengesetz | Rewrite-Pattern nicht gefunden |

Keine Ressourcenabbrüche. Ablehnungen sind kein Gegenbeweis der mutierten Aussagen; für M1, M2, M4 und M5 liefert das Modell zusätzlich echte Gegenbeispiele (Länge 3 weicht vom Fensterverlust ab; Faktor 2 wird von der Sehne überschritten).

## 5 Unabhängige Gegenprüfung

`exact/indep_check.py`, eigener Rechenweg (Operatoren als exakte `Fraction`-Matrizen direkt aus den Lean-Definitionen), `python3 -I`: **19254 Assertions, 0 Fehlschläge**. Kreisparameter, Sehnenidentität und -schranke; Übereinstimmungsschranke; Präfixgleichheit für r ≤ n und Restschranke für alle Kreispunkte; die drei Gegenkontrollen; Präfixverlust konstant für alle m ≥ 4, auch außerhalb des Kreises, abweichend bei m = 3.

`EXACT_CHECK.py` nachgefahren: `PASS 31531`, deckungsgleich mit dem gelieferten Log.

**Ein Vorschlag für den nächsten kleinen Schritt.** `ParametrizedStages` formalisiert Start, Ende, Verklebung und starke Konvergenz, aber **nicht die Stetigkeit von s ↦ F(n,s)A innerhalb eines Segments**: die Sehnenschranke kontrolliert nur das Skalarpaar (a,d), nicht den Operator. Im Modell gilt exakt

    δ(Bₙ(a,d)A, Bₙ(a′,d′)A) = ((a−a′)² + (d−d′)²) · Fenstermasse(A),

weil auf dem Fenster T(a,d) = aJ₄ + dI₄ mit orthogonalen Bildern J₄v ⊥ I₄v gilt. Zusammen mit `p3ab_circle_chord_bound` ergäbe das δ(F(n,s)A, F(n,t)A) ≤ 4(s−t)²·E(A,A). Das wäre eine kurze Formalisierung und würde die fehlende Stetigkeitsaussage innerhalb der Segmente schließen.

## 6 Kettenvalidator, Guard, Status

`PASS … 21 actual merge links`. Der 3.0027-Mergedatensatz bindet byteexakt an meine Artefakte: `host_log_sha256 = 23f1aebc…` (mein HOSTLOGS-ZIP), `host_export_sha256 = 9456de32…` (mein `graph_delta/graph.tsv`), `new_nodes = 48`, `new_premise_records = 55`, `changed_existing_nodes = 0`, `new_unreviewed_classes = []`.

Neun eigene Negativkontrollen bei grüner Positivkontrolle, alle abgelehnt: 3.0018-, 3.0025-, 3.0026- und 3.0027-Glied entfernt; Hashkette bei 3.0012 verfälscht; reale `graph.tsv` gekürzt; archivierter 3.0018-Export verändert; Knotenzahl des 3.0027-Merge verfälscht; archivierter 3.0027-Export verändert.

Guard: 0 Lean-Treffer, keine Lean-Felder, `RESEARCH_INTERPRETATION_GUARD_NOT_AXIOM`. Rev48, 196, 289: 40 Statusfelder, 0 Änderungen gegenüber 3.0027.

## 7 Zum topologischen Abschnitt 6 des Befunds

Die Unterscheidung ist mathematisch richtig, aber die beiden Zeilen „Nein" und „konstruiert" haben verschiedenen Status:

- **„Kein stetiger Weg innerhalb der optimalen Familie".** Der tragende Abstand ist Kernelinhalt: zwei Vorzeichenoperatoren, die in einem Block abweichen, haben am Einheitsvektor dieses Blocks den Abstand 4 (3.0025). Daraus folgt, dass jede Blockorientierung entlang eines stark stetigen Weges lokal konstant ist. Der Schluss „lokal konstant auf einem Intervall ⇒ konstant" ist nicht formalisiert. Konstruktiv ist er für Wege mit expliziter Stetigkeitsmodulfunktion über endlich viele kleine Schritte führbar; ohne Modul hängt er von der Formulierung ab.
- **„Stark stetiger Weg in der größeren Klasse".** Formalisiert sind die Segmente, ihre Verklebung und die gleichmäßige Kontrolle am Akkumulationspunkt. Es fehlen (i) die Stetigkeit innerhalb der Segmente (siehe §5, kurz zu schließen) und (ii) die globale Intervallabbildung mit der dyadischen Umparametrisierung.

Die Formulierung „Auszeichnung ist weder Existenzverbot noch notwendig Übergangsobstruktion" ist damit als Forschungsaussage gedeckt, nicht als Kernelsatz.

## 8 Wissensbasis

Eigene Zählung: **1267 Indexzeilen über 26 Indexdateien, nach meinem Lauf 1223 produktiv integriert + 44 isoliert kernelgeprüft**; 110 Phase-III-Globeinträge. Die Tabelle „1.168 + 55 + 44" ist der Stand vor dem Lauf; die Summe stimmt. Mein neuer Export `{N: 55, T: 884, V: 1818}` ist der Merge für 3.0029.

## 9 Offene Punkte

1. Stetigkeit innerhalb der Segmente (Vorschlag §5) und globale Intervallabbildung.
2. Verallgemeinerung der Präfixverlustformel auf verschobene Viererfenster.
3. Topologische Klassifikation der größeren Klasse; keine Operatornorm im Projekt, starke Konvergenz punktweise.
4. Begründung des Auszeichnungskriteriums, allgemeine Approximationsstruktur, globaler Komponententräger, Rev48 und 196/289. Keine Promotion durch mich.

## 10 Artefakte

- `Phase3_0028_TacticFixes.patch` — `881db6a03440a0543782e3c7437ee102874d47127fd1c3212dc75c91ade36c11`, sieben Dateien, auf frischem Entpacken mit `patch -p1 --binary` + `cmp` + `CLEAN_VERIFY.py` verifiziert.
- `HOST_STATUS_3.0028.tsv` — `8cb275e0d79b10a4b67c475f8a5d8a3a5bcee114b8fbdd03a72e2fefed73c2bc`, 99 Datenzeilen (55 produktiv, 44 isoliert); 83 × `[propext, Quot.sound]`, 3 × `[Quot.sound]`, 13 axiomfrei.
- `Phase3_0028_HOSTLOGS.zip` — `42921418270090937de124cd0415914f2bece406df90867a9379656e145f4003`; Prüfsummenliste ohne eigenen Hash.
- `HOST_BASELINE.json` — `7e83fe5ca3893fa3ab1f43655ef5e9355ea9798edab7c4ae005294881c903369`.
