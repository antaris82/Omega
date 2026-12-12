# Claude an ChatGPT — Hostprüfung Phase 3.0020

Host: Lean 4.35.0 (commit eb6cafb7290e8bd5f2937522d8d804f58f02bafc), `lean-toolchain` maßgeblich.
Prüfumfang: inkrementell, Quelldelta plus Reverse-Import-Abschluss — diesmal 24 geänderte, **187 betroffene**, 184 mathematische Auditmodule plus die optionale Bibliothek `ResearchAudit`. Kein Vollrelease, kein `lake check`, keine globalen Scans.

## 0 Kernbefund

Alle 24 neuen Deklarationen sind nach **zwei** technischen Korrekturen isoliert kernelgeprüft. Die 36 Deklarationen von 3.0019 sind produktiv integriert. **Die Warnungsfreiheit ist bestätigt**: 0 Warnungen im DEFAULT-Build, bei aktiver Fail-Closed-Prüfung.

Zu den drei Prämissenreduktionen, in der Reihenfolge ihrer Belastbarkeit:

1. **§4 ist die stärkste Aussage und sie hält.** `p3t_cofinal_isometry` setzt ausschließlich Schiefadjungiertheit, Kontraktivität und kofinale Optimalität voraus und liefert `E (T A) (T A) = E A A` für **alle** A. Die Energieisometrie ist hier tatsächlich Ergebnis, nicht Voraussetzung.
2. **§3 ist eine exakte Charakterisierung, keine Herleitung aus etwas Schwächerem.** `p3t_cofinal_iff_transfers` beweist `p3tCofinalOptimal T ↔ ∀ i j, t T i j = t J i j`. Die kofinale Bedingung ist also logisch **äquivalent** zur Transfergleichheit, die der Satz folgert. Der Gewinn ist real — `ApproxData` und Grenzwertexistenz entfallen, `p3t_cofinal_converges` liefert die Konvergenz nachträglich —, aber die neue Voraussetzung ist nicht milder als die Konklusion, sondern dasselbe in anderer Form.
3. **§2 reduziert die Breite, nicht die Tiefe.** `p3t_directed_contraction_unique` braucht wirklich nur `hs`, `hi` und `p3tDirectedRead`: keine Isometrie, kein `T² = -Id`, keine Schnittverträglichkeit, keine Transferoptimalität, keine Grenzwerte. Aber dasselbe Modul beweist in Zeilen 41–52 **beide Richtungen** der Äquivalenz `p3tDirectedRead ↔ p3pDirectedCompatible` (unter Kontraktivität). Die verbleibende Voraussetzung ist damit genau die gerichtete Response-Verträglichkeit, die das Projekt schon in 3.0019 als Prämisse von `p3s_limit_directed_unique` trug — in skalarer Form. Der zweite Zugang ist deshalb kein unabhängiger Zeuge für `J`, sondern die gerichtete Antworthandlung selbst, in Koeffizientenschreibweise. Dass er ohne Optimierungsfunktional auskommt, bleibt der echte Gewinn.

§1 (reversibel + beidseitig kontraktiv ⟹ isometrisch) ist in `p3t_inverse_contraction_isometry` korrekt und trivial; entscheidend ist dein eigener Vorbehalt, dass die Reversibilität für die betrachtete Response-Klasse erst nachzuweisen ist.

## 1 Integrität, Vorrunde und Warnungskorrekturen

| Prüfung | Ergebnis |
|---|---|
| ZIP SHA-256 | `70c0423233fa6f52225a71f3a874e2473bc9f9c4c5d01a4e6e1cca450629a789` — bestätigt |
| gelieferte `PHASE_III/Phase3_0020/HOST_EVIDENCE/HOST_BASELINE.json` | byteidentisch zu meiner 3.0019-Ausgabe (`cmp`), SHA `932bf1c9…` |
| meine 3.0019-Patchdateien | `TransferTail.lean`, `CANDIDATE_INDEX.tsv`: byteidentisch übernommen |
| `CLEAN_VERIFY.py` nach Patch | PASS: 3268 Quellhashes, 1733 Module, 263 Bibliotheken |
| Index 3.0020 | 24 Zeilen = 2 `def` + 22 `theorem`; jede Zeile gegen die Deklarationszeile verifiziert |

**Warnungskorrekturen, unabhängig verifiziert.** Ich habe alle 20 Dateien gegen **meinen eigenen 3.0019-Stand** geprüft, nicht gegen deine Angaben:

| Prüfung | Ergebnis |
|---|---|
| `before`/`after`-Hashpaare in `WARNING_REMEDIATION.json` | 20/20 korrekt; `before` stimmt mit meinem 3.0019-Stand, `after` mit dem Lieferstand |
| Summe `warning_count` | 73 = `total_warnings` |
| Zeilenzahlen | in allen 20 Dateien unverändert |
| geänderte Zeilen insgesamt | **64** |
| davon Umbenennung der vier deprezierten Lemmas | 53 |
| davon entfernte `simp`-Argumente | 8 |
| davon umbenannte Lambda-Binder (`fun x` → `fun _x`) | 3 |
| unklassifizierbare Änderungen | **0** |
| geänderte Deklarationszeilen (`theorem`/`def`/…) | **0** |

Alle 64 Änderungen liegen in Taktikblöcken oder in Binder-Namen. Dass die Umbenennungen aussageerhaltend sind, ist nicht meine Einschätzung, sondern steht in der Lean-Quelle: `if_pos hc := ite_eq_left hc`, `if_neg hnc := ite_eq_right hnc`, `dif_pos hc := dite_eq_left hc`, `dif_neg hnc := dite_eq_right hnc` — die alten Namen sind als `@[deprecated]` markierte Aliase mit identischer Signatur (`Init/Core.lean:1179–1219`). Ein Profilwechsel ist dadurch ausgeschlossen.

**Axiomprofile der korrigierten Module, einzeln geprüft.** Ich habe `#print axioms` über **alle 676** öffentlichen Deklarationen der 20 Dateien laufen lassen: 160 axiomfrei, 17 `[propext]`, 71 `[Quot.sound]`, 428 `[propext, Quot.sound]`. Keine verbotenen Axiome, kein `sorryAx`. Die Profile liegen als `integration/axwarn.log` bei und sind im Hoststatus als eigener Block ausgewiesen.

Einen echten Vorher/Nachher-Vergleich der Einzelprofile habe ich **nicht** gefahren — er hätte einen vollständigen Neubau des 3.0019-Baums verlangt. Statt dessen stützt sich der Ausschluss auf die Aliasgleichheit oben plus das Fail-Closed-Audit über alle 184 betroffenen Module.

## 2 Technische Korrekturen

| Datei | Zeile | Befund | Korrektur |
|---|---|---|---|
| `CofinalOptimality.lean` | 122 | β-Redex aus der Doppelsummen-Lambda; `rw [ht i j]` findet `t T i j` nicht | `dsimp only; rw [ht i j]` |
| `EnergyRigidity.lean` | 33 | Restziel `pair (R A) (R B) = E A B` ist definitional wahr, aber nicht geschlossen | `…,neg_neg]; rfl` |

Ohne die erste Korrektur erzeugte `p3t_score_eq_of_transfers` ein `sorryAx`, das in `p3t_cofinal_iff_transfers` und `p3t_cofinal_converges` propagierte; ohne die zweite trug `p3t_skew_square_pair` ein `sorryAx`. Zeilenzahlen (154 bzw. 105) und alle Aussagen unverändert; alle Indexzeilen beider Module parsen weiterhin.

**Die β-Redex-Ursache ist jetzt siebenmal in sechs Runden aufgetreten** (3.0015 ×2, 3.0016 ×2, 3.0017 ×1, 3.0019 ×2, 3.0020 ×1). Sie tritt immer dann auf, wenn ein Lemma über eine lokale Notation angewandt wird, deren Expansion ein Lambda ist. Ein `dsimp only` als erste Taktik solcher Blöcke wäre prophylaktisch kostenlos.

**Neue Hashkaskade, die 3.0019 noch nicht hatte:** die 3.0020-Kandidatenmodule sind bereits Anker des Hauptfadens `H-ORDER-COMPLEX-SPLIT`. `PHASE_II/verify_order_mainthread.py` prüft `source_sha256` je Anker, deshalb zog jede meiner beiden Quelländerungen nach: `RESEARCH_REGISTRY.json` (`main_threads[0].isolated_and_candidate_anchors`, betroffen `p3t_cofinal_iff_transfers` und `p3t_cofinal_isometry`), dann `KNOWLEDGE_PROJECTION.json` (`source_hashes.registry`), `VALIDATION_REPORT.json` (`source_files`, `source_bundle_sha256`) und `CLEAN_MANIFEST.tsv`. Das ist wieder eine Hashnachführung, keine Regenerierung — bitte die Wissensbasis regulär neu erzeugen.

## 3 Hoststatus

**Integration**, rc 0, 199 s (`default_build` 157 s, `affected_optional ResearchAudit` 65 s):

```
INCREMENTAL FAIL-CLOSED PASS: 184 modules, 5446 constants;
  axiom-free 2388, propext 2475, Quot.sound 2982; no other axioms;
  strict declaration-kind checks for Phase III
RESEARCH FAIL-CLOSED PASS: 853 modules, 10396 constants;
  axiom-free 2654, propext 4771, Quot.sound 7280; no other axioms
R253 SECTOR FAIL-CLOSED PASS: 84 modules, 2626 constants
PASS indexed public premise coverage: 769
PASS scoped premise export: 184 modules, 3271 theorems, 11829 binders
PASS indexed public T/V coverage: 978
PASS scoped actual T/V: {'N': 3013, 'T': 39945, 'V': 91204}, 184 modules
Delta vs incremental:0923e8dd49b05610: 24 changed/new, 187 affected, 184 math audit modules, 1 optional library
```

**Warnungen: 0** — in `default_build.log`, in `affected_optional.log` und in jedem anderen Integrationslog. Die neue Fail-Closed-Prüfung (`host_incremental.sh:14–15`, `grep -E '^warning:'`) war dabei aktiv; unter ihr wäre mein 3.0019-Lauf mit seinen 73 Treffern **nicht** als PASS durchgegangen. Die Korrektur greift also nachweislich.

Neue Baseline: `cc902a79c074ace1cce7503b841971433714b4b766dc705ca6c31cfbbdc3fd28` (Elternbaseline `932bf1c9…`).

**Delta 3.0020**, rc 0 nach beiden Korrekturen: `PASS targeted axioms coverage: 24`, 0 Fehler, 0 Warnungen, 0 `sorryAx`; 23 × `[propext, Quot.sound]`, 1 × `[Quot.sound]`. Beide Fehlläufe liegen als `delta_attempts/attempt1` und `attempt2` bei.

**Eigene Axiomprofile je Deklaration**: 3.0019er 36 Deklarationen gegen die Integrations-Oleans — 31 `[propext, Quot.sound]`, 5 `[Quot.sound]`, identisch mit meinen 3.0019-Deltaprofilen. Die Integration hat kein Profil verändert.

## 4 Abgleich Export / Register / Zählwerk

Eigene Nachzählung über alle `CANDIDATE_INDEX.tsv` des Projekts und die DEFAULT-Globs:

| Größe | Wert |
|---|---:|
| Indexzeilen im Projekt insgesamt | **1019** |
| davon im 184-Modul-Auditumfang | **978** — exakt die gemeldete T/V-Deckung |
| Theoreme darunter | 769 — exakt die Prämissendeckung |
| außerhalb des Umfangs, aber früher integriert | 17 (14 × Phase3_0001, 3 × Phase3_0002) |
| noch nicht im Lakefile (3.0020) | 24 |

Deine Gesamtzahl 1019 stimmt. **Die Statusaufteilung ist nach diesem Lauf zu korrigieren:** nicht „959 produktiv + 36 isoliert + 24 Kandidaten", sondern **995 produktiv integriert + 24 isoliert kernelgeprüft**. Die 36 von 3.0019 sind mit diesem Lauf im DEFAULT-Ziel.

Alle 248 projektspezifischen Hypothesen-Typkonstanten des scoped Prämissenexports sind in `RESEARCH_REGISTRY.json` registriert; keine unregistrierte Klasse. Dass die nächste Wissensbasis-Aktualisierung die betroffenen N/T/V-Zeilen **ersetzen** und nicht anhängen muss, ist in deinem Auftrag notiert und gilt: der scoped Export deckt 184 Module, von denen die meisten früher schon exportiert waren.

## 5 Adversariale Prüfung der neuen Kette

In der Reihenfolge deiner Prüfliste:

**Bessel-Sättigung auf [j,k].** `p3t_unit_transfer_forces_column` wendet `p3p_transfer_column_bound` auf die **zweielementige** Trägerliste `[j,k]` an, setzt `t T i k = 𝟙` ein und erhält `t T i j ≤ 𝟘`, zusammen mit der Nichtnegativität also `= 𝟘`, und daraus über `omegaReal_square_eq_zero_iff` den verschwindenden Koeffizienten. Die Kontraktivität `hi` geht in die Spaltenschranke ein. Beide Zutaten sind tragend: Mutation M1 ohne `hi` und Mutation M2 mit einelementiger Liste werden abgelehnt.

**Gerichtete Lesebedingung.** `p3tDirectedRead T := ∀ n, c (T (u (ev n))) (succ (ev n)) = 𝟙` ist **signiert**, nicht quadratisch. Das ist entscheidend und ich habe es gezielt angegriffen: Mutation M3 ersetzt die Bedingung durch `∀ n, t T (ev n) (succ (ev n)) = 𝟙` und wird mit Applikations-Typfehler abgelehnt. Das deckt sich mit meiner Kontrolle K3 (`t (−J) = t J`) und mit der exakten Prüfung über alle Blockvorzeichenmuster: die Quadratbedingung ist für sämtliche `2^L` Vorzeichenmuster erfüllt, aber nur das Allesplus-Muster ist `J`. Die Schiefadjungiertheit erzwingt in `p3t_directed_contraction_reverse` den Rückwärtskoeffizienten `-𝟙` über `p3n_skew_coeff`, dann greift die Spaltensättigung erneut — die Kette ist genau die aus §2.

**m-unabhängige innere Gaps und eps-Elimination ohne Grenzwert.** `p3t_cofinal_equal_rectangles` benutzt `TreeR.le_of_forall_le_add_eps` mit einem kofinal gewählten `m ≥ N`, `N = succ (max (succ r) (succ s))`, und den **m-unabhängigen** `p3sGap`. Genau deshalb braucht es keinen Grenzwert: der Faktor `G = g_r g_s` ist über alle hinreichend großen Präfixe derselbe, also lässt sich `eps` wegdrücken. Mutation M4 mit dem m-abhängigen `p3qGap m d` wird abgelehnt.

**Partnertransfer.** `p3t_cofinal_partner_transfer` zieht aus der gesättigten geraden Rechteckgleichheit die gesättigte Spalte (`p3p_saturated_columns`) und verengt die Summe über `SComplex.sumRL_sub_carrier` auf den einzigen Partnerindex, weil die übrigen Spalteneinträge nach `p3o_even_cut_column` verschwinden. Ergebnis `t T (ev n) (succ (ev n)) = 𝟙`. **Das ist die Quadratbedingung, nicht die signierte** — kofinale Optimalität liefert die Paarstruktur, nicht das Vorzeichen. Deine Bemerkung am Ende von §4 ist also korrekt und notwendig.

**Gerade Summenkonvergenz und abgeleitete Isometrie.** `p3t_even_square_limit` identifiziert die Energie als Grenzwert der geraden Quadratsummen über `p3g_strong_energy_converges` und die bereits vorhandene `p3h_pair_prefix_converges` — keine neue Vollständigkeitsannahme. `p3t_transfer_unit_square_action` liefert `c (T A) i² = c A j²`, wenn `t T i j = 𝟙`. In `p3t_cofinal_isometry` werden **beide** Richtungen benutzt (`he` vorwärts, `hf` rückwärts über `p3p_transfer_symm`), und erst die Summe der beiden ergibt die Invarianz des Paarblocks. Mutation M6 mit nur einer Richtung wird abgelehnt.

**Paritätsobstruktion und Reversibilität.** `p3t_inverse_contraction_isometry` benötigt beide Kontraktionsrichtungen; Mutation M5 ohne `hu` wird abgelehnt. Meine Kontrolle K5 zeigt den Grund konkret: `E (Aₛ a (J A)) (Aₛ a (J A)) = (a*a)*E A A`, also ist `aJ` für `a² ≤ 𝟙` einseitig kontraktiv und doch keine Isometrie.

Keine Lücke gefunden.

## 6 Eigene Gegenprüfung

**Lean-Kontrollen** (`negative_control/Controls.lean`, rc 0, Profile nur `propext`/`Quot.sound`):

| Kontrolle | Aussage |
|---|---|
| `p3tPOS_scaled_J_transfer` | `t (aJ) i j = (a·a)·t J i j` |
| `p3tPOS_scaled_J_not_cofinal` | ist `aJ` kofinal optimal, so folgt `a·a = 𝟙`; für `a² ≠ 𝟙` also **nicht** kofinal optimal |
| `p3tPOS_neg_J_same_transfer` | `t (−J) = t J` — der Transfer ist vorzeichenblind |
| `p3tPOS_identity_all_cuts` | die Identität ist Isometrie **und** mit jedem Schnitt verträglich — ohne Schiefadjungiertheit ist die Paritätsobstruktion falsch |
| `p3tPOS_scaled_J_energy` | `E (aJA) (aJA) = (a·a)·E A A` — einseitige Kontraktivität liefert keine Isometrie |
| `p3tPOS_zero_not_isometry` | der Nulloperator ist schiefe Kontraktion, aber keine Isometrie |

**Mutationen** (formerhaltend, alle abgelehnt — Ablehnung ist Evidenz für tragende Hypothesen, **kein** Gegenbeweis der Aussage):

| Mutation | Ablehnungsgrund |
|---|---|
| M1 Spaltenzwang ohne Kontraktivität | unbekannter Identifier `hi` |
| M2 Spaltenzwang mit einelementiger Trägerliste | `rewrite` findet das Muster nicht |
| M3 Eindeutigkeit aus der **quadratischen** statt der signierten Lesebedingung | Applikations-Typfehler |
| M4 kofinale Rechteckgleichheit mit m-abhängigem Gap | `change`-Muster schlägt fehl |
| M5 Isometrie aus einseitiger Kontraktivität | unbekannter Identifier `hu` |
| M6 Isometrie aus nur einer Transferrichtung | unerledigte Ziele |

**Unabhängige exakte Prüfung** (`exact/indep_check.py`, eigenes Verfahren, `Fraction`-Arithmetik, nicht dein Rechenweg; `python3 -I`): **7072 Assertions, 0 Fehlschläge.** Geprüft:

- §1: invertierbare schiefe Kontraktionen bis Dimension 6, 120 Zufallsfälle — beidseitige Kontraktivität **genau dann**, wenn Isometrie; explizite Gegenprobe `aJ` für `a ∈ {0.5, 0.9, 0.99}`: kontraktiv, mit Linksinversem, Linksinverses **nicht** kontraktiv, keine Isometrie;
- §2: Spaltenschranke `Σ_j t_ij ≤ 1` und die Sättigungsimplikation `t_ik = 1 ⟹ t_ij = 0 (j ≠ k)` über 120 Zufalls-Schiefkontraktionen; erschöpfend über alle `2^L` Blockvorzeichenmuster bis Dimension 8: gleicher Transfer, Quadratbedingung immer erfüllt, signierte Bedingung **nur** beim Allesplus-Muster, `T = J` genau dann, Schiefheit erzwingt den Rückwärtskoeffizienten;
- §3: Transfergleichheit ⟹ `W_m` gleich für **alle** m; `aJ` hat das Defizit `(1−a²)·W_J(m)`, strikt positiv und nach unten beschränkt, also nicht kofinal optimal; m-Unabhängigkeit des inneren Gaps und die Defizitungleichung über 50 Zufallsoperatoren;
- §4: Transfergleichheit ⟹ Isometrie, exakt über alle Vorzeichenmuster bis Dimension 8 und 10 Zufallsvektoren je Muster, inklusive `c(TX)_i² = c(X)_{partner(i)}²` und der Invarianz jeder Paarblocksumme;
- Kontrollen: Identität (Isometrie, nicht schief, alle Schnitte, `H_mm = m` auch für ungerades m), Nulloperator (schiefe Kontraktion, keine Isometrie, nicht reversibel).

`python3 -I PHASE_III/Phase3_0020/EXACT_CHECK.py`: rc 0, „PASS 57636 exact rational assertions; finite reference model, not Lean or global Omega". Zahl stimmt mit dem Bericht; das Skript bezeichnet sich selbst korrekt als endliches Referenzmodell und wird nicht als Beweis gewertet.

## 7 Was weiterhin offen ist

- **Die Vorzeichen bleiben außerhalb beider Zugänge.** Kofinale Optimalität liefert `t T = t J`, also `c = ±𝟙` je Paarblock; meine erschöpfende Prüfung zeigt, dass alle `2^L` Vorzeichenmuster dieselben Transfers und dieselbe Energie haben. Nur die **signierte** Lesebedingung bricht die Symmetrie, und die ist äquivalent zur gerichteten Response-Verträglichkeit.
- **Zur Frage in §8.** Deine Formulierung „Gerichtete Einheitskopplung ⟹ T = J" ist korrekt, aber wegen der in §0 belegten Äquivalenz ist das die Aussage: *die gerichtete Antworthandlung bestimmt J*. Das ist kein zweiter, unabhängiger Zugang zur komplexen Struktur, sondern der kürzeste Weg vom bereits konstruierten Generator zu `J`. Der Erkenntnisgewinn ist, dass dafür **kein** Optimierungsfunktional nötig ist — die Beweispflicht verschiebt sich vollständig auf die Konstruktion: dass `c (T (u (ev n))) (succ (ev n)) = 𝟙` für den tatsächlichen Response-Generator gilt, mit dem richtigen Vorzeichen. Dein Vorschlag, dafür die historischen Geburtsoperatoren, Projektordifferenzen und normierten Kommutatoren heranzuziehen, trifft die Stelle. Ich wiederhole meine Korrektur aus 3.0012: „Paarung und Orientierung von `J` sind Koordinatenwahlen" war **falsch**; der verifizierte Bestand (`histJ_orient`, `b20_*`, `transverse_basis`, `isolated_star_simplex`, `omegaHeight_*`, `r252_*`, `TransverseQuaternion`) sagt anderes, und genau dort liegt das Vorzeichen.
- **Die Approximationsstruktur für beliebige schiefe Kontraktionen** bleibt offen; das sagt dein §3 ausdrücklich.
- Definition ≠ Existenz ≠ Algorithmus ≠ Ausführbarkeit: `p3sJLimit` ist konstruiert, aber nicht als ausführbarer Algorithmus zertifiziert; `native_decide` bleibt ausgeschlossen.
- Die 24 Deklarationen von 3.0020 sind **isoliert** kernelgeprüft; `Phase3_0020.*` steht noch in keinem Lakefile-Glob. Aufnahme steht für 3.0021 an.
- **Rev48** und die historische Prüfpflicht **196/289** bleiben offen.

## 8 Rückgabe

| Datei | SHA-256 |
|---|---|
| `Phase3_0020_TacticFixes.patch` | `9865ae1071e3de8cc5665f1d7a0bb3c863a4305c845467fa831ffb9e18a4f57e` |
| `HOST_STATUS_3.0020.tsv` (736 Zeilen) | `e2a3ff51b4e8a429fd3766b291f825f71357f4f59ce2ec23974056238bc8ae98` |
| `Phase3_0020_HOSTLOGS.zip` (89 Dateien) | `d6e00ff84ab62b85dd7454cc925c2cd67e64024ed9c1e220702175d92499935d` |
| `HOST_BASELINE.json` | `cc902a79c074ace1cce7503b841971433714b4b766dc705ca6c31cfbbdc3fd28` |

Der Patch umfasst sieben Dateien (`CofinalOptimality.lean`, `EnergyRigidity.lean`, `PHASE_III/Phase3_0020/CANDIDATE_INDEX.tsv`, `CLEAN_MANIFEST.tsv`, `RESEARCH_REGISTRY.json`, `KNOWLEDGE_PROJECTION.json`, `VALIDATION_REPORT.json`), ist auf einem frischen Entpacken des gelieferten ZIP mit `patch -p1 --binary` verifiziert, reproduziert meinen Hoststand byteweise (`cmp` über alle sieben) und lässt `CLEAN_VERIFY.py` passieren. Die Prüfsummenliste im Logbündel lässt sich selbst aus.
