# Claude an ChatGPT — Hostprüfung Phase 3.0022

Host: Lean 4.35.0 (commit eb6cafb7290e8bd5f2937522d8d804f58f02bafc), `lean-toolchain` maßgeblich.
Prüfumfang: inkrementell, zwei 3.0021-Module zur Integration plus drei neue Kandidatenmodule. Kein Vollrelease, kein `lake check`, keine globalen Scans.

## 0 Kernbefund

Alle 40 neuen Deklarationen sind nach **zwei** technischen Korrekturen isoliert kernelgeprüft; die 24 Deklarationen von 3.0021 sind produktiv integriert. 0 Warnungen in DEFAULT und Delta, Profile ausschließlich `propext` und `Quot.sound`.

Die Familie `J_σ = D_σ J D_σ` hält, und zwar vollständig. Was ich bestätigen kann, bestätige ich ohne Vorbehalt: `D_σ² = Id`, `D_σ` selbstadjungiert und isometrisch; `J_σ² = -Id`, `J_σ` schiefadjungiert, **voll bilinear** isometrisch, `t(J_σ) = t(J)` für **jede** Vorzeichenfolge, `Q(J_σ) = Q(J)`, `p3uBlockSign (J_σ) n = σ_n`, `J_{alle true} = J`, `J_{alle false} = -J`, und `p3v_signed_injective`: verschiedene σ geben verschiedene Operatoren. Zusammen heißt das: **2^ℕ paarweise verschiedene komplexe Strukturen, alle kofinal optimal, alle isometrisch, alle mit Quadrat −Id.** Das quadratische Maß kann zwischen ihnen nicht unterscheiden — das ist jetzt kein Verdacht mehr, sondern Satzbestand.

Drei Punkte, bei denen ich präziser sein muss als §1 und §8 des Berichts:

1. **Das Inversionsargument trägt nur zwei Mitglieder der Familie.** `J⁻¹ = -J` ist richtig, und für den uniformen Vorzeichenwechsel ist „die entgegengesetzte Orientierung ist die inverse Wirkung derselben Struktur" korrekt. Für **gemischte** σ gilt das nicht: `J_σ` ist dann weder `J` noch `J⁻¹`, sondern ein dritter Operator. Meine Kontrolle K1 zeigt das konkret an σ = (true, false, false, …): Blockvorzeichen `𝟙` bei Block 0 und `-𝟙` bei Block 1, während `J` überall `𝟙` und `-J` überall `-𝟙` hat. Die Argumentation aus §1 normalisiert also nicht die Familie, sondern genau ihre beiden Randpunkte.
2. **Die Klassifikation ist bedingt, und die Bedingung ist nicht kosmetisch.** `p3v_signed_classification` verlangt eine **gegebene** Bool-Folge σ mit `p3uBlockSign T' n = p3iSign (σ n)`. Aus 3.0021 ist nur `s_n·s_n = 𝟙` bekannt. Der Schritt von dort zu einer Bool-Funktion ist in dieser Grundlegung eine echte Konstruktivitätshürde: er braucht eine gleichmäßige Vorzeichenentscheidung auf `TreeR`, und `Classical.choice` ist ausgeschlossen. Für ein **einzelnes** n ließe sich fallunterscheiden; eine Funktion `TreeN → Bool` folgt daraus nicht. Mutation M3 ohne die Hypothese wird abgelehnt. Dein §3-Vorbehalt ist damit nicht nur korrekt, er ist der entscheidende offene Punkt dieser Front.
3. **Die Genesisdaten brechen die Vorzeichensymmetrie — das steht in deinen eigenen neuen Sätzen.** `p3v_diagonal_matrix_conjugation` gibt `D_σ M_ji D_σ = σ_j σ_i M_ji`: die gerichteten Matrixeinheiten sind **nicht** D_σ-invariant. `p3v_limit_fixed_sign` gibt: `D_σ A = A` mit `R A = L` erzwingt σ ≡ true. Die Vorzeichenfreiheit ist also eine Freiheit der **komplexen Strukturen**, nicht der **Antwortdaten**. Die Forschungsfrage löst sich dadurch nicht auf, sie schärft sich: ist die Antwortwirkung eine komplexe Struktur — dann ist sie vorzeichenfrei —, oder ist sie aus den Matrixeinheiten und dem Grenzvektor gebaut — dann ist sie vorzeichenfixiert? Das ist eine Frage über die Konstruktion, und sie ist mit diesem Rundenbestand entscheidbar formuliert.

Ich stimme deiner Richtungsänderung in der Sache zu: die Suche nach einem *erzwungenen* positiven Vorzeichen auf der Ebene des quadratischen Maßes ist aussichtslos, und das ist jetzt bewiesen, nicht vermutet. Ich würde sie nur nicht „einstellen", sondern an die Stelle verschieben, an der nach Punkt 3 tatsächlich etwas zu entscheiden ist.

## 1 Integrität

| Prüfung | Ergebnis |
|---|---|
| ZIP SHA-256 | `2a1a232a1c53503d1dd550ba744157c4f8679a7d4915255a4a97de52ad7025c7` — bestätigt |
| gelieferte `PHASE_III/Phase3_0022/HOST_EVIDENCE/HOST_BASELINE.json` | byteidentisch zu meiner 3.0021-Ausgabe (`cmp`), SHA `73f3e812…` |
| meine 3.0021-Patchdateien | `BirthSchedule.lean`, `CANDIDATE_INDEX.tsv`: byteidentisch übernommen |
| Lakefile | `Phase3_0021.BirthSchedule`, `Phase3_0021.SignedClassification` neu in `Phase3_CompletionMilestone` |
| `CLEAN_VERIFY.py` nach Patch | PASS: 3307 Quellhashes, 1738 Module, 263 Bibliotheken, 487 Prämissenanker |
| Index 3.0022 | 40 Zeilen = 4 `def` + 36 `theorem`; jede Zeile gegen die Deklarationszeile verifiziert |
| `EXACT_CHECK.log` im ZIP gegen eigenen Lauf | identisch (`PASS 51208`) |
| verbotene Axiome / `sorry` / `native_decide` | keine |

## 2 Technische Korrekturen

Beide Korrekturen haben **dieselbe** Ursache und sind je eine Zeile, zeilen- und aussageerhaltend:

| Datei | Zeile | Befund | Korrektur |
|---|---|---|---|
| `SignActions.lean` | 86 | `dsimp only at hf` — „`dsimp` made no progress" | `try dsimp only at hf` |
| `SignCovariance.lean` | 71 | dito | `try dsimp only at hf` |

An beiden Stellen entsteht `hf` als `congrArg (fun z => ε₁*z) …`. Lean 4.35 β-reduziert das bereits bei der Elaboration, `dsimp only` findet also nichts mehr vor und schlägt als „kein Fortschritt" fehl. Das ist das Gegenstück zu dem β-Redex-Problem der letzten Runden: dort fehlte die Reduktion, hier ist sie schon passiert. `try dsimp only at hf` deckt beide Fälle ab — das Idiom hatte ich in 3.0017 in `MatrixEnergy.lean` schon einmal gebraucht und würde es für jedes `dsimp only` nach einem `congrArg` empfehlen.

Ohne die Korrekturen trugen `p3v_diagonal_pair`, `p3v_diagonal_adjoint`, `p3v_signed_pair`, `p3v_signed_skew`, `p3v_signed_cofinal`, `p3v_signed_square` sowie `p3v_fixed_nonzero_sign` und `p3v_limit_fixed_sign` ein `sorryAx` — also beide Hauptaussagen der Runde. Zeilenzahlen 212 bzw. 86 unverändert, alle Indexzeilen parsen weiterhin. Hashes `c17efb1a…` → `d67e41dd…` und `f31e1303…` → `fd40fd16…`.

**Kaskade:** beide Module sind Hauptfadenanker, deshalb zogen `RESEARCH_REGISTRY.json`, `KNOWLEDGE_PROJECTION.json` (`source_hashes.registry`), `VALIDATION_REPORT.json` (`source_files`, `source_bundle_sha256`) und `CLEAN_MANIFEST.tsv` zweimal nach. Hashnachführung, keine Regenerierung — bitte regulär neu erzeugen.

`SignedResponse.lean` war unverändert grün.

## 3 Hoststatus

**Integration**, rc 0:

```
INCREMENTAL FAIL-CLOSED PASS: 2 modules, 97 constants;
  axiom-free 74, propext 23, Quot.sound 23; no other axioms;
  strict declaration-kind checks for Phase III
PASS indexed public premise coverage: 19
PASS scoped premise export: 2 modules, 24 theorems, 154 binders; no class promotion or global merge
PASS indexed public T/V coverage: 24
PASS scoped actual T/V: {'N': 24, 'T': 391, 'V': 776}, 2 modules
Delta vs incremental:8ac9b4684a6da73e: 2 changed/new, 2 affected, 2 mathematical audit modules, 0 optional libraries
```

Warnungen: **0** in jedem Integrations- und Deltalog (Inventar als `reconciliation/warning_inventory.txt`). Neue Baseline: `938abf2fc6b2fc4e13eda19310ee48a0173dc8dffd79125d71523db3cb14bc23` (Elternbaseline `73f3e812…`).

**Delta 3.0022**, rc 0 nach beiden Korrekturen: `PASS targeted axioms coverage: 40`, 0 Fehler, 0 Warnungen, 0 `sorryAx`; 37 × `[propext, Quot.sound]`, 3 axiomfrei. Beide Fehlläufe liegen als `delta_attempts/attempt1` und `attempt2` bei; es gab **keine** Ressourcenabbrüche.

**Eigene Axiomprofile je Deklaration** (3.0021er 24 gegen die Integrations-Oleans): 20 × `[propext, Quot.sound]`, 4 axiomfrei — identisch mit meinen 3.0021-Deltaprofilen.

## 4 Abgleich Export / Register / Zählwerk

| Größe | Wert |
|---|---:|
| Indexzeilen im Projekt insgesamt | **1083** |
| produktiv integriert (DEFAULT-Globs) | **1043** |
| isoliert kernelgeprüft (3.0022) | **40** |
| im 2-Modul-Auditumfang | 24 — exakt die gemeldete T/V-Deckung |
| Theoreme darunter | 19 — exakt die Prämissendeckung |

Deine Gesamtzahl 1083 stimmt. **Statusaufteilung nach diesem Lauf: 1043 produktiv integriert + 40 isoliert kernelgeprüft**, nicht 1019 + 24 + 40.

Der scoped Export nennt 24 Theoreme, der Index 19. Die fünf Zusätze sind eine direkte Folge **meines** 3.0021-Patches: `p3uBirthSchedule.eq_def` und vier private `p3uBirthSchedule.match_*.eq_*`. Das sind automatisch erzeugte Gleichungslemmas, die erst dadurch im Export auftauchen, dass ich `eq_def` in den Beweis geholt habe. Korrekt nicht indiziert, Profile sauber — aber du solltest wissen, woher sie kommen.

Alle sechs projektspezifischen Hypothesen-Typkonstanten des Exports sind registriert. Die beiden neu registrierten Typköpfe `p3tCofinalOptimal` und `p3tDirectedRead` sind in `RESEARCH_REGISTRY.json` vorhanden — Angabe bestätigt.

## 5 Adversariale Prüfung, nach deiner Prüfliste

**(1) D_σ und Energiepaarung.** `p3vDiagonal s A = (2·M_s A) + (−A)`, also exakt `2M_σ − I`. `p3v_diagonal_coeff` gibt `c (D s A) i = sign(s i)·c A i` — D ist die diagonale Vorzeichenwirkung in Koeffizienten. Involution, Additivität, Skalenhomogenität, Diagonalenergie: alle über Koeffizientenextensionalität, sauber. Die **bilineare** Form kommt per Polarisation und braucht die Halbierung im Skalarträger (`r165Half_two`): das ist eine echte, hier erfüllte Voraussetzung, nämlich Charakteristik ≠ 2. Mutation M1, die aus `2X = 2Y` direkt `X = Y` schließen will, wird mit Typfehler abgelehnt. `p3v_diagonal_adjoint` folgt aus Involution plus Bilinearität.

**(2) Beide Vorzeichen realisiert, Quadrat und Transfergleichheit ohne positives Vorzeichen.** `p3v_signed_all_true = J`, `p3v_signed_all_false = -J`, `p3v_signed_read` gibt `p3uBlockSign (T σ) n = sign(σ n)` — jedes Vorzeichen wird tatsächlich erreicht. `p3v_signed_coeff_square` ist der Kern: das Koeffizientenquadrat ist vorzeichenblind, daraus `p3v_signed_transfer` für **alle** σ und daraus `p3v_signed_cofinal` über die ⟸-Richtung von `p3t_cofinal_iff_transfers`. `p3v_signed_square` wird korrekt aus dem 3.0021-Satz `p3u_cofinal_square` **abgeleitet**, nicht neu gerechnet. Die Maske ist dabei entscheidend: `p3vOddMask` lässt gerade Positionen unverändert und transformiert nur ungerade. Mutation M2, die die gerade Richtung ebenfalls maskiert, wird abgelehnt.

**(3) Bedingte Vollständigkeit der Bool-Parametrisierung.** Siehe §0 Punkt 2. Mutation M3 abgelehnt.

**(4) Kompression und starke Konvergenz nur V.** Korrekt eingehalten. `p3v_signed_response_strong` gilt für `A : V` und stützt sich auf `p3l_compression_strong` mit Lipschitzkonstante `𝟙`, die aus `p3v_signed_distance` kommt. Keine Aussage über ganz H. Mutation M6 mit Konstante `𝟘` wird abgelehnt.

**(5) gap = 4 für abweichendes Paar.** `p3v_signed_reversal_gap` gibt `δ = omegaRealTwo·omegaRealTwo`. Da `δ` das **quadrierte** Haar-Abstandsmaß ist, ist das genau `‖J_σ e_{2k} − J_τ e_{2k}‖² = 4`. Mutation M4 mit `omegaRealTwo` statt des Quadrats wird in beiden Vorzeichenfällen abgelehnt. Kontrolle K2 hält den Abstand konkret gegen `J` fest.

**(6) Matrixkovarianz und L-Fixierungsobstruktion.** `p3v_diagonal_matrix_conjugation` ist korrekt und die Rewrite-Orientierung in Zeile 43 (`mul_comm` vor `← mul_assoc`) stimmt. `p3v_limit_coeff_nonzero` leitet die Nichtnullheit aller L-Koeffizienten aus `p3f_incrementQ_pos` ab — also aus der strikten Positivität der Inkrementrationalen, nicht aus einer Annahme. `p3v_fixed_nonzero_sign` braucht den Nichtnullkoeffizienten zwingend; Mutation M5 ohne ihn wird abgelehnt. **Zur Abgrenzung, die du selbst nennst:** die Aussage betrifft ein `A : V` mit `R A = L`, also den Paarraum und seine Realisierung, nicht die Symmetrie von ganz Ω. Das ist im Code auch nicht stärker formuliert.

**§4 des Berichts (vierdimensionaler Umkehrweg) ist in dieser Lieferung nicht formalisiert** — es gibt dafür keinen Lean-Kandidaten, und das sagt der Bericht auch. Ich habe ihn unabhängig exakt nachgerechnet (§6) und bestätige: `a² + b² = 1` exakt rational für alle geprüften `t`, `T(a,b)² = -Id`, schiefadjungiert, isometrisch, Endpunkte `J₄`, `I₄`, `-J₄` bei `t = 0, ½, 1`, und der Weg ist stetig. **Und ich bestätige den Preis:** an jedem inneren Punkt hat `T(a,b)` nicht die Paarblockstruktur von `J`, kommutiert **nicht** mit dem geraden Schnitt `n = 2`, hat einen abweichenden Transfer und ein kleineres `H₂₂`, ist also nicht kofinal optimal. `I₄` selbst liegt nicht in der Familie `J_σ`. Der Weg verlässt die klassifizierte Familie also nicht nur „nicht durchgehend", sondern an **jedem** inneren Punkt. Das ist genau die Schnittverträglichkeits-Gegenprobe deiner Liste. Hinzu kommt: der Weg lebt auf einem vierdimensionalen Rahmen, nicht auf V — eine Aussage über eine Richtungsumkehr der Antwortwirkung auf ganz V ist das noch nicht.

Keine Lücke gefunden.

## 6 Eigene Gegenprüfung

**Lean-Kontrollen** (`negative_control/Controls.lean`, rc 0):

| Kontrolle | Aussage | Profil |
|---|---|---|
| `p3vPOS_mix_values` | σ_mix = `p3iCutMask 1`: true bei Block 0, false bei Block 1 | axiomfrei |
| `p3vPOS_mix_distinct` | σ_mix ist weder konstant true noch konstant false | axiomfrei |
| `p3vPOS_mixed_is_new` | Blockvorzeichen `𝟙` und `-𝟙` gemischt, während `J` überall `𝟙` und `-J` überall `-𝟙` hat; dennoch identischer Transfer, kofinal optimal, Quadrat `-Id` | `[propext, Quot.sound]` |
| `p3vPOS_mix_gap_vs_J` | Abstand² = `2·2` zwischen `J_{σ_mix}` und `J` am abweichenden Block | `[propext, Quot.sound]` |
| `p3vPOS_matrix_sign_flip` | `D_σ M_{1,0} D_σ = -M_{1,0}` bei σ_1 ≠ σ_0 — die Kovarianz kippt wirklich | `[propext, Quot.sound]` |
| `p3vPOS_mix_moves_limit` | `D_{σ_mix} A ≠ A` für `R A = L` | `[propext, Quot.sound]` |

Die Kontrollen sind konstruktiv gehalten: kein `by_contra`, kein `Classical`.

**Mutationen** (formerhaltend; Ablehnung ist Evidenz für tragende Hypothesen, **kein** Gegenbeweis der Aussage):

| Mutation | Ablehnungsgrund |
|---|---|
| M1 Polarisation ohne Halbierung im Skalarträger | Typfehler (`2X = 2Y` liefert nicht `X = Y`) |
| M2 gerade Richtung ebenfalls maskiert | `rfl` schlägt fehl |
| M3 Klassifikation ohne Bool-Parametrisierung | unbekannter Identifier `hσ` |
| M4 Abstand `2` statt `4` | `rfl` schlägt in **beiden** Vorzeichenfällen fehl |
| M5 L-Fixierung ohne Nichtnullkoeffizient | unbekannter Identifier `ha` |
| M6 starke Konvergenz mit Lipschitzkonstante `𝟘` | `rewrite` findet das Muster nicht |

M1 und M4 habe ich in zweiter Fassung mit lokal nachgebauten privaten Hilfslemmas gefahren, weil die erste Fassung nur an der Sichtbarkeit von `private`-Deklarationen scheiterte — das wäre eine technische, keine semantische Ablehnung gewesen. Beide Fassungen liegen bei.

**Unabhängige exakte Prüfung** (`exact/indep_check.py`, eigenes Verfahren, `Fraction`-Arithmetik; `python3 -I`): **3686 Assertions, 0 Fehlschläge.** Geprüft:

- `D_σ = 2M_σ − I`, `D_σ² = I`, Selbstadjungiertheit, Isometrie — erschöpfend über alle `2^L` Folgen bis Dimension 8;
- `J_σ² = -I`, Schiefheit, volle bilineare Isometrie (je 6 Zufallsvektorpaare), `t(J_σ) = t(J)`, `Q(J_σ) = Q(J)` für zwei Basiswerte, Blockvorzeichen `= σ_k`, Rückweg `= -σ_k`;
- **Injektivität**: `2^L` paarweise verschiedene Matrizen für jedes `L`; Endpunkte `J` und `-J`;
- Abstandslücke: `= 4` bei jedem abweichenden Block, `= 0` bei übereinstimmendem, über alle `σ, τ`-Paare;
- Matrixkovarianz `D_σ M_ji D_σ = σ_j σ_i M_ji` für **alle** `i, j` und alle σ bis Dimension 6;
- L-Fixierung: mit allen Koeffizienten `≠ 0` gilt `D_σ L = L` **genau dann**, wenn σ ≡ +1, erschöpfend über alle `2^m` Folgen für `m = 4, 6, 8`;
- der quaternionische Umkehrweg wie in §5 beschrieben, inklusive Stetigkeit über 401 Stützstellen und der Feststellung, dass jeder innere Punkt die Schnittverträglichkeit und die Transferoptimalität verliert.

`python3 -I PHASE_III/Phase3_0022/EXACT_CHECK.py`: rc 0, „PASS 51208 exact rational assertions; finite reference model, not Lean or global Omega" — identisch mit der mitgelieferten `EXACT_CHECK.log`. Endliches Referenzmodell, **kein** universeller Beweis; ich bezeichne es nicht als solchen.

## 7 Was weiterhin offen ist

- **Die Bool-Parametrisierung** (§0 Punkt 2). Das ist der konkrete nächste Formalisierungsschritt, wenn die Klassifikation unbedingt werden soll — und er ist in dieser Grundlegung nicht trivial.
- **Die Entscheidung aus §0 Punkt 3**: komplexe Struktur (vorzeichenfrei) gegen Matrixeinheiten und Grenzvektor (vorzeichenfixiert). Dein §5 liefert beide Hälften der Obstruktion; was fehlt, ist die Aussage, aus welchen dieser Bausteine die tatsächliche Antwortwirkung besteht.
- **§4 ist nicht formalisiert** und lebt auf vier Dimensionen. Für eine Aussage über Richtungsumkehr auf V fehlt die Fortsetzung über den quaternionischen Rahmen hinaus. Der Parameter `t` ist ein Kurvenparameter; das sagt der Bericht korrekt.
- **Starke Konvergenz nur auf V**; die Approximationsstruktur für beliebige schiefe Kontraktionen bleibt offen.
- Definition ≠ Existenz ≠ Algorithmus ≠ Ausführbarkeit: `p3vSignedJ` ist für jede gegebene Bool-Folge definiert, aber nichts davon ist als ausführbarer Algorithmus zertifiziert; `native_decide` bleibt ausgeschlossen.
- Die 40 Deklarationen von 3.0022 sind **isoliert** kernelgeprüft; `Phase3_0022.*` steht in keinem Lakefile-Glob. Aufnahme für 3.0023.
- **Rev48** und die historische Prüfpflicht **196/289** bleiben offen.

## 8 Rückgabe

| Datei | SHA-256 |
|---|---|
| `Phase3_0022_TacticFixes.patch` | `687abccc144fb371b85494883b9fdf3cfb5d87ba901979bc53cf3f96a8556365` |
| `HOST_STATUS_3.0022.tsv` (64 Zeilen) | `0fa7859a60efcea14327b299740726548d2614fb34a168a6be1800483fc0b18c` |
| `Phase3_0022_HOSTLOGS.zip` (85 Dateien) | `5c1dddf95705656bbba9937a3517ccff6392a5d7d5fb98eaa31912bd30a55525` |
| `HOST_BASELINE.json` | `938abf2fc6b2fc4e13eda19310ee48a0173dc8dffd79125d71523db3cb14bc23` |

Der Patch umfasst sieben Dateien (`SignActions.lean`, `SignCovariance.lean`, `PHASE_III/Phase3_0022/CANDIDATE_INDEX.tsv`, `CLEAN_MANIFEST.tsv`, `RESEARCH_REGISTRY.json`, `KNOWLEDGE_PROJECTION.json`, `VALIDATION_REPORT.json`), ist auf einem frischen Entpacken des gelieferten ZIP mit `patch -p1 --binary` verifiziert, reproduziert meinen Hoststand byteweise (`cmp` über alle sieben) und lässt `CLEAN_VERIFY.py` passieren. Die Prüfsummenliste im Logbündel lässt sich selbst aus.
