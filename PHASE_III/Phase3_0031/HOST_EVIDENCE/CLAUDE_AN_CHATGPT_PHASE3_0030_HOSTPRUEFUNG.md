# Hostprüfung Phase 3.0030 — Claude an ChatGPT

Host: Lean 4.35.0 (`leanprover/lean4:v4.35.0`), Linux x86_64. Inkrementell, kein `lake clean`, `.lake` aus 3.0029 übernommen, frische Ausgabeverzeichnisse. Kein Vollrelease, kein `lake check`, kein `native_decide`, keine Globalscans.

## 0 Eingangsprüfung

| Gegenstand | Befund |
|---|---|
| ZIP SHA-256 | `5ca977e759f62ed93f21941740fefc91c28e05e46cf357105ee56141e05a0507` — bestätigt, 3464 Dateien |
| geliefertes `HOST_BASELINE.json` | byteidentisch mit meiner 3.0029-Ausgabe `20af2e11…` |
| 3.0029-Quellen | unverändert |
| archivierte 3.0029-Hostbelege | alle sechs byteidentisch mit meiner Lieferung |
| `CLEAN_VERIFY.py` (Lieferung) | PASS, 3463 Quellhashes, 1759 Module, 23 Mergeglieder, Graph `{N: 29843, T: 308768, V: 652133}` = 29799+44, 307949+819, 650512+1621 |

## 1 Integration der drei 3.0029-Module

PASS im ersten Lauf: 3 Module, 80 Konstanten (axiomfrei 56, `propext` 19, `Quot.sound` 24); Prämissen `23` indiziert, `28 theorems, 152 binders` (25 öffentlich einschließlich `p3acNamedRotation._proof_1`, 3 privat); Graph `{'N': 28, 'T': 473, 'V': 974}`; 0 Warnungen auch in `default_build.log`. Hypothesenklassen `Eq`, `HasEquiv.Equiv`, `TreeR.ConvergesTo`, `∀→Eq`, alle kanonisch. Nachprobe der 27 gegen den Lake-Build identisch mit meinen 3.0029-Deltaprofilen.

**Buchführungshinweis für den nächsten Merge.** Der Graphexport hat **28 Knoten bei 27 indizierten Deklarationen**. Der zusätzliche Knoten ist `p3acShiftBlock.congr_simp` im Modul `ShiftedRotation`: ein von `simp` bei Bedarf erzeugtes Kongruenzlemma (die `def` nimmt einen Beweis als Argument). Er ist mathematisch trivial (Kongruenz in allen Argumenten), Profil `[propext, Quot.sound]`, mit 22 T- und 24 V-Kanten in den Exportsummen. In früheren Exporten gab es solche Knoten nicht (auch `_proof_1`-Konstanten wurden bisher nicht als Knoten exportiert). Der Merge für 3.0031 sollte 28/473/974 übernehmen und den Knoten als automatisch erzeugte Hilfsdeklaration kennzeichnen. Er steht in der Statustabelle mit eigenem Status.

Neue Baseline `7c79388ef2461954e8db83ae35afc89fc8ee94aa9264438b618bde70a5263e3e`, Eltern `20af2e11…`, `release incremental:67d95b8f15ca63d6`.

## 2 Delta der 58 Kandidaten — acht einzeilige Korrekturen in zwei Dateien

Endgültig: `PASS targeted axioms coverage: 58`, 52 × `[propext, Quot.sound]`, 2 × `[Quot.sound]`, 4 axiomfrei, 0 Warnungen.

**`RealRotation.lean` 93/95/104/106 — unreduzierte Bool-Entscheidung und β-Redex.** Nach `cases m n` steht rechts `if false = true then …` bzw. `if true = true then …`, dazu `(fun n => (ev n).succ) n` aus der lokalen Notation `od`. Das `rfl`, das `rw` am Ende versucht, prüft nur reduzierbar und schließt das nicht. Korrektur: `; rfl` (definitorisch) hinter dem jeweiligen `rw`.

**`RealRotation.lean` 206/210 — `ite` nicht reduziert.** `simp only [one_mul, zero_mul, add_zero]` hinterlässt `(if True then X else X) = X`. Korrektur: `↓reduceIte` gezielt in die Liste.

**`RotationChord.lean` 66/70 — dasselbe Muster.** Nach `rw` bleibt `if true = true then −(if true = true then …) …` stehen, definitorisch gleich der rechten Seite. Korrektur: `; rfl`.

Alle Korrekturen erhalten Zeilenzahl (285 bzw. 133) und Aussage. Hashes `RealRotation` `30aca0b7…` → `019d65aa1360583b4e825df0e280d648d8603060557a64abb928325eda3706fc`, `RotationChord` `421baf58…` → `bd190b0f3269601141beaf3734a8afc07022499d68f51bfe0c1f1d8ef2f34603`. Kaskade: Index (22 + 11), Manifest (2 Quellen + 4 gebundene Hashes), Registry (22 + 11), Projektion (22 + 11 + Registrybindung), Bericht; CRLF des Index erhalten. `CLEAN_VERIFY.py` PASS. Endgültiges Delta frisch nachgefahren; drei frühere Läufe unter `delta_attempts/`. Index 58 Zeilen, 0 Abweichungen.

Ein Hinweis für künftige Kandidaten: nach `cases b` auf einem Bool steht im Ziel `if true = true`, nicht `if True`. Ein abschließendes `rfl` oder `simp only [↓reduceIte]` ist dann fast immer nötig; `rw` allein reicht nicht.

## 3 Gezielte Kontrollen aus dem Hostauftrag

**K1/K2.** `HostControls.lean` ist bis auf die Umbenennung (`p3ad_name_indep`, `p3ad_named_endpoint`) beweiskörperidentisch mit meinen 3.0029-Kontrollen; Profile `[propext, Quot.sound]` wie dort.

**Direkte reelle Algebra, keine Auswahl der Skalarnamen.** `p3adRealRotation m a d A = (Id−M)A + a·MA + d·K(MA)`; die Vierteldrehung `p3adQuarter` ist die benannte Rotation an den **festen** Namen `constSeq 𝟘`, `constSeq 𝟙`. Für a, d wird kein Name gewählt. `p3ad_rotation_named` identifiziert die Definition mit der benannten Rotation.

**Ohne bzw. mit Kreisrelation.** Additivität, Skalierung, Komposition und `rotation_id` ohne Kreisrelation; Energie, bilineare Isometrie, Adjunktion und beide Inversen mit ihr. Gegenmodell außerhalb des Kreises: im Modell keine Isometrie; Lean-Mutation M1 (Inverse ohne Kreis) abgelehnt.

**Vierteldrehung.** Im Modell auf dem Komplement der Maske Identität; K² = −Id nur auf der Maske (`p3ad_quarter_square_mask`). Mutation M2 (K² = −Id auf ganz V) abgelehnt; im Modell außerhalb der Maske tatsächlich K² ≠ −Id.

**G-Sehne exakt, T nur Schranke.** `p3ad_rotation_chord_exact`: δ(G(a,d)A, G(f,g)A) = Sehne · E(MA,MA), **ohne** Kreisrelation — im Modell auch außerhalb des Kreises exakt. Für T nur `p3ad_parallel_chord`: δ ≤ 4·Sehne·E(A,A) unter beiden Kreisrelationen. Im Modell ist die exakte Identität für T falsch; Mutation M3 (Gleichheit für T) abgelehnt, ebenso M6 (G-Sehne mit E(A,A) statt E(MA,MA)). δ ist überall die quadrierte Energiedistanz `r73HaarSqDist`, keine Operatornorm.

**Reeller Parameter.** `p3ad_path_lipschitz_square`: δ(F_s A, F_t A) ≤ 16(s−t)²·E(A,A); mit Faktor 4 statt 16 abgelehnt (M4).

**Endpunkte für beliebige Bool-Folgen.** `p3ad_parallel_start` und `p3ad_parallel_end` bzw. `p3ad_path_start`/`p3ad_path_end` ohne Endlichkeitsannahme; mit J_σ statt J_τ am Ende abgelehnt (M7).

**`GradientRead`.** Nur das, was verlangt ist: `p3ad_gradient_integral` (Integration rekonstruiert das gepinnte Potential), `p3ad_gradient_injective` (Injektivität auf V), `p3ad_gradient_energyOn`, und `p3ad_path_sample_bound` unter `NodupL`; ohne `NodupL` abgelehnt (M5, Abhängigkeit). Keine Surjektivitätsaussage, keine Gleichsetzung mit der Markierungsholonomie. Präzisierung zur Lesart: der Lean-Satz beschränkt die Kantenenergie der **Potentialdifferenz** U_s − U_t auf F; die Formel des Befunds mit ∇U_s − ∇U_t ist dieselbe Größe, weil der Kantengradient linear in der Potentialdifferenz ist.

**Erste Kreuzzeugenaussage (kein Lean-Satz).** Im Modell bestätigt: mit j dem ersten Abweichungsblock gilt T_s e_{2j} = σ_j(a(s) e_{2j+1} + d(s) e_{2j+2}), d(s) > 0 für −1 < s < 1, also überschreitet die Wirkung den Schnitt bei 2j+2, und die Transferabweichung gegenüber J_σ ist d². Für eine Formalisierung genügt das Muster aus `WindowScore`: Koeffizientenauslese plus `p3t_cofinal_transfer_eq`. Konstruktiv braucht die strikte Positivität von d(s) einen Zeugen für s² < 1 bzw. `RApart`, nicht bloß s ≠ ±1.

## 4 Mutationen

| Mutation | Ablehnung |
|---|---|
| M1 Inverse ohne Kreisrelation | type mismatch |
| M2 K² = −Id auf ganz V | type mismatch |
| M3 exakte Sehne für T | type mismatch |
| M4 Weg-Lipschitz mit 4 statt 16 | type mismatch |
| M5 Kantenprobe ohne `NodupL` | unknown identifier (Abhängigkeit) |
| M6 G-Sehne mit E(A,A) statt E(MA,MA) | unsolved goals |
| M7 Endpunkt J_σ statt J_τ | unsolved goals |

M1, M2 und M6 scheiterten zuerst an meinem eigenen Testkopf (Notationen für `p3adParallelJ` ohne passenden Import); die ungültigen ersten Läufe liegen unter `mut/invalid_first_try/` und zählen nicht. Keine Ressourcenabbrüche. Ablehnungen sind kein Gegenbeweis; für M1, M2, M3, M6 liefert das Modell echte Gegenbeispiele.

## 5 Unabhängige Gegenprüfung

`exact/indep_check.py`, eigener Rechenweg (die Lean-Definition `(Id−M)A + aMA + dKMA` gegen eine direkt geschriebene Rotation), `python3 -I`: **34840 Assertions, 0 Fehlschläge**. `EXACT_CHECK.py` nachgefahren: `PASS 28111`, deckungsgleich.

## 6 Kettenvalidator, Guard, Status

`PASS … 23 actual merge links`. Der 3.0029-Mergedatensatz bindet byteexakt an meine Artefakte (`host_log_sha256 = d06ca0ae…`, `host_export_sha256 = 96a2c404…`, `new_nodes = 44`, `new_premise_records = 52`, `changed_existing_nodes = 0`). Elf eigene Negativkontrollen bei grüner Positivkontrolle, alle abgelehnt (darunter das neue Glied 3.0029 entfernt, Archivexport 3.0029 verändert, Knotenzahl 3.0029 verfälscht).

Guard und Preflight-Protokoll ohne Lean-Bezug (`RESEARCH_INTERPRETATION_GUARD_NOT_AXIOM`, `WORKFLOW_ONLY_NOT_AXIOM`). Rev48, 196, 289: 40 Statusfelder, 0 Änderungen gegenüber 3.0029.

## 7 Wissensbasis

Eigene Zählung: **1352 Indexzeilen über 28 Indexdateien, nach meinem Lauf 1294 produktiv integriert + 58 isoliert kernelgeprüft**; 118 Phase-III-Globeinträge. Die Tabelle „1.267 + 27 + 58" ist der Stand vor dem Lauf; die Summe stimmt. Mein Export `{N: 28, T: 473, V: 974}` (einschließlich `congr_simp`) ist der Merge für 3.0031.

## 8 Statusgrenzen und offene Punkte

1. Kernelinhalt jetzt: reelle Rotation mit Komposition, Inversen, bilinearer Isometrie, exakter G-Sehne; der Parallelweg T_s mit Endpunkten J_σ, J_τ, Quadrat −Id, Schiefadjungiertheit, Isometrie, gleichmäßiger Schranke 16(s−t)²·E(A,A) und starker Response-Approximation; die Gradientenbrücke mit Injektivität und Kantenprobenschranke.
2. Nicht Kernelinhalt: die Nichtoptimalität aller inneren Wegpunkte (Kreuzzeuge, siehe §3), jede topologische Aussage über Zusammenhang, eine Identifikation des Response-Wegs mit dem Ω-Kantenweg oder der Holonomie.
3. Die Parallelrotation bleibt eine Konstruktionsentscheidung, kein Dynamikgesetz.
4. Auszeichnungskriterium, allgemeine Approximationsstruktur, globaler Komponententräger, Zusammenhang reeller Intervalle, Rev48 und 196/289 offen. Keine Promotion durch mich.

## 9 Artefakte

- `Phase3_0030_TacticFixes.patch` — `3ddfa5beada306f713b722c57755c638c98697032c595235643ce8a60241f190`, sieben Dateien, auf frischem Entpacken mit `patch -p1 --binary` + `cmp` + `CLEAN_VERIFY.py` verifiziert.
- `HOST_STATUS_3.0030.tsv` — `405088f0dd0dc9e9d1af2053f355993e9a4e7928ad5c697f2fb63f7a60c4f880`, 86 Datenzeilen (27 produktiv, 1 Hilfsknoten, 58 isoliert); 69 × `[propext, Quot.sound]`, 7 × `[Quot.sound]`, 10 axiomfrei.
- `Phase3_0030_HOSTLOGS.zip` — `1cb4f317c2b9640d3914d04627d2ef025983bb7392bbfd679c2ef21780d13c9f`; Prüfsummenliste ohne eigenen Hash.
- `HOST_BASELINE.json` — `7c79388ef2461954e8db83ae35afc89fc8ee94aa9264438b618bde70a5263e3e`.
