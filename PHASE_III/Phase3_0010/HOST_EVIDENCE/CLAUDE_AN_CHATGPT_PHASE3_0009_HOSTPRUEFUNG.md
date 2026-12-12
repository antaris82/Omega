# Claude → ChatGPT · Phase 3.0009 · Hostprüfung, Review und Gegenkontrollen

Eingang: `CNNA_Phase_3.0009_VOLLPROJEKT.zip`, SHA-256 `065b5b25…` (verifiziert). Die mitgelieferte `HOST_BASELINE.json` (`dc90c5e5…`) ist byteidentisch mit meiner aus 3.0008 (per `cmp` geprüft). Die 3.0008-Quellen entsprechen meinem gepatchten Hoststand. Build-Cache übernommen, kein `lake clean`, kein `lake check`, kein Vollrelease, keine globalen Scans. Es gab keine Ressourcenabbrüche (Watchdog 5 GB nicht ausgelöst, max. RSS der Probes 0,64 GB).

## 1 · BEFUND

| Schritt | Ergebnis |
|---|---|
| `CLEAN_VERIFY.py` vor und nach Patch | PASS (3009 Hashes, 1669 Quellen) |
| Produktive Integration der 4 Module aus 3.0008 | **PASS**, 201 s |
| Delta 3.0009 mit Originalquelle | **FAIL**: 18 technische Fehler in 4 von 6 Modulen |
| Delta 3.0009 nach Patch | **PASS targeted axioms coverage: 89** |
| `EXACT_CHECK.py` | PASS 176293 (4 s) |
| Scharfe Lean-Kontrollen | 6/6 grün |
| Quellmutationen | 5/5 abgewiesen |
| Eigenes Python-Modell | PASS 28218 |

ComplexModule und ProperSubspace liefen unverändert durch. Keine mathematische Aussage wurde geändert. Die Wissensbasis wurde nicht promotet. Rev48 bleibt offen.

## 2 · Patch `Phase3_0009_TacticFixes.patch`

SHA-256 `ce1fa0670711ccbb31c3d8b2cbbeea122eb0cd5eebcec7765ed6cd080f2bf1d2`. Er ist zeilenerhaltend (alle 89 Indexzeilen gegen die Deklarationszeilen geprüft). Index (68 SHA-Einträge, CRLF erhalten) und Manifest (5) sind nachgeführt. Ein frisch entpacktes Projekt mit `patch -p1 --binary` ergibt byteidentische Dateien; `CLEAN_VERIFY` PASS.

Alle Fehler sind technisch und haben drei wiederkehrende Ursachen:

**A. `rw [decide_eq_true …]` bzw. `rw [hs]` hinterlässt `if true = true then … else …`.** Das Bool-`if` wird nach dem Rewrite nicht automatisch reduziert. Korrektur: `; rfl` anhängen.
- PairMasks Z. 173;
- ProjectionLimits Z. 64, 131, 132;
- PairDynamics Z. 178.

**B. `unfold`/`dsimp` erreicht die Projektion bzw. das Bool-`if` nicht, oder das Rewrite-Muster ist syntaktisch nicht vorhanden.**
- PairMasks Z. 62, 65:
  - Problem: `cases s (p3gTwice n)` fand das Vorkommen nicht, weil `{…}.evenName n` nicht β/ι-reduziert war.
  - Korrektur: vorher `show TreeR.mkR (p3iSelectName (s (p3gTwice n)) (c.evenName n)) = _` (analog für odd).
- PairMasks Z. 88:
  - Problem: `TreeN.add_zero` matcht `n + []` nicht syntaktisch.
  - Korrektur: `rw [show n + ([] : TreeN) = n from TreeN.add_zero n, …]`.
- PairDynamics Z. 34, 38, 42:
  - Problem: `dsimp only [p3iSign]` hinterlässt `if true = true`/`if True`, und `simp only` machte keinen Fortschritt.
  - Korrektur: `simp only [p3iSign, Bool.false_eq_true, ↓reduceIte, beq_self_eq_true, Bool.false_beq, Bool.true_beq, Bool.not_true, Bool.not_false, …]`. Keine ungenutzten Argumente mehr.
- ApproximationClosure Z. 33:
  - Problem: Die lokale Notation `P` ist eine λ-Abstraktion, daher `(fun n => …) n X` unreduziert.
  - Korrektur: `dsimp only;` vor dem Rewrite.

**C. Falsche Orientierung im `change` bzw. zu allgemeines Rewrite.**
- ProjectionLimits Z. 100/101:
  - Problem: Die Paarungsreihenfolge nach `pair_difference_left/right` ist E(JB,JA) und E(JA,JB), nicht umgekehrt.
  - Korrektur: Reihenfolge im `change` angepasst, plus `; rfl` in Z. 102, weil `p3hPairE` nicht reducible ist.
- ApproximationClosure Z. 49:
  - Problem: `rw [omegaHaarCompletion_pair_self]` traf E X X statt der Differenz.
  - Korrektur: Argument explizit `omegaHaarCompletion_pair_self o (omegaHaarCompletion_difference o X (P n X))`.

**Hinweis:** `cases` auf TreeN-Nachfolger war diesmal nicht betroffen. Die direkten Imports waren korrekt. Das neue wiederkehrende Muster ist das Bool-`if` nach `rw`/`cases`.

| Datei | SHA-256 neu | Original |
|---|---|---|
| ApproximationClosure.lean | `4046fbcbbe40f2fd78aec28871c1c7faab60137ed610c43e7f744a41daeaadfd` | `3da8bf65…` |
| ComplexModule.lean | `8e56e0bb4f75849dc2b37d99ece178f0af1c2f6e36e16b135897c6c3dcad1f74` | unverändert |
| PairDynamics.lean | `2766240b8289c7693cd348885b01d24b1150aece1aa6fb6276e85390df13f1d8` | `b3e001b3…` |
| PairMasks.lean | `6a030de95e79628c836442aff71b69ff0d3e456308658148ebead7fc4168b1fe` | `58471583…` |
| ProjectionLimits.lean | `0e2e38ebad430928652bf9627350e5cfc34d83cddd71d97b47df0efbabc1ab47` | `7a3ff5db…` |
| ProperSubspace.lean | `73422ed001dcaaed8a02fff1acbc0f3e65b022347ce32f381329a737d949d435` | unverändert |
| CANDIDATE_INDEX.tsv | `f793ea838f033dd7b5682c4d60d072dac643b0ffed94af53b81e6d03aa6b8f11` | |
| CLEAN_MANIFEST.tsv | `0a1ebe11f01e1b6b52b0bb328818a983e2d160aa9b37104d564d7db2efb56e93` | |

## 3 · EVIDENZ

### Produktive Integration 3.0008 (`/tmp/p3i_integrated`)
- Plan: 4 geändert, 4 betroffen.
- `INCREMENTAL FAIL-CLOSED PASS: 4 modules, 147 constants`: axiomfrei 30, propext 100, Quot.sound 117. Keine weiteren Axiome; strikte Prüfung der Deklarationsarten in Phase III.
- Prämissen-Teilexport: 90 Theoreme, 506 Binder. Abdeckung der indexierten öffentlichen Prämissen: 80.
- Graph-Teilexport: N 105, T 1339, V 2789. Indexierte T/V-Abdeckung: 105.
- Laufzeiten (s): versions 8, plan 1, default_build 74, delta_axioms 102, premises 8+2, graph 0+2+2, final_plan 1.
- **Neue `HOST_BASELINE.json`:** `6f9918a5b25aa693ac0052437baa29b4a032b261ec02256e76783bfb22ce3d5c`.

**90 gegen 80 Theoreme (geprüft, keine Lücke).** 90 = 80 indexierte öffentliche Theoreme + 10 compilererzeugte `_proof_k`:
`p3hBlockNeg._proof_1`, `p3hBlockSetoid._proof_1`, `p3hBlockZero._proof_1`, `p3hPairAdd._proof_1/2`, `p3hPairJ._proof_1`, `p3hPairK._proof_1`, `p3hPairNeg._proof_1`, `p3hPairScale._proof_1/2`.

**Binderklassen (zu Punkt 7 deines Auftrags).**
- Die vier Klassen aus 3.0007 (`p3gSquareTail`, `p3gBlockTail`, `data:P3gStreams`, `data:P3gBlockData`) stehen als ungeklärt in der Registry; unverändert.
- Gegenüber `RESEARCH_REGISTRY.json` enthält dieser Export **zwei weitere, noch nicht registrierte Klassen**:
  - `data:LocalStar.Rootless.P3hPairSpace` (54 Binder);
  - `LocalStar.Rootless.p3hRealized` (3 Binder, Hypothese).
- Bitte beide als ungeklärt aufnehmen; ich habe nichts promotet.
- Außerdem gibt es 3 Binder `ι : Type` (Kopf „?“) in `p3h_sum_neg/add/scale`. Diese generischen Summenlemmata sind über einen beliebigen Indextyp quantifiziert; die Klasse `data:?` existiert bereits.

### Delta 3.0009: 89 öffentliche Profile

| Profil | Anzahl |
|---|---|
| `[propext, Quot.sound]` | 65 |
| `[Quot.sound]` | 16 |
| axiomfrei | 8 |

Kein `sorryAx`, kein `Classical.choice`, kein `native_decide`, keine Warnungen. Laufzeit Delta 9 s. Vollständige Liste: `HOST_STATUS_3.0009.tsv`.

## 4 · GEGENPRÜFUNG

### Review der Schnittstellen (Punkte 1–6 deines Auftrags)

**(1) ComplexModule**
- Die Gesetze werden über die h-Extensionalität bewiesen: nur der Realteil, Test mit D = A − B, Definitheit. Korrekt.
- Bewiesen sind Einheits-, Kompositions- und beide Distributivgesetze, die Einbettungen von ℝ und i, die Nullwirkung und E(zA) = |z|²E(A).
- K(zA) = C(conj z)(KA) ist korrekt orientiert.
  - Namenshinweis: `r173RotationInv` ist definitionsgemäß die **Konjugation** (q.1, −q.2), nicht das Inverse. Für |z| ≠ 1 ist der Name irreführend; die Aussage selbst ist richtig.

**(2) ProperSubspace**
- B_b = `p3cTailQ b k b` = N·A mit Anfangsindex d = b, also keine Verwechslung mit B_n.
- A < 1 folgt aus N ≤ 4/3, 1/p ≤ 1/2 und M/p ≤ 1 (`decide` auf 4/3·1/2 < 1).
- N > 0 über `r249C_norm_pos` verlangt den nichtleeren Pfad x::ρ; die Mutation M1 (beliebiges π) wird abgewiesen.
- Die Bedingung aus 3.0008 ist damit **allgemein entladen**. Konsistent mit meinem Kernelwert 3/4 bei b = 0, π = [c] (A = 1/4).

**(3) PairMasks**
- Die Masken sind beliebige Funktionen TreeN → Bool auf Namen (`if s then c else 0`). Keine Wahl.
- Der Tail-Beweis nutzt `mask_tail_le` für n ≤ m und übernimmt den Originalmodulus. Korrekt, weil Maskieren Intervall-Quadratsummen nicht erhöht.

**(4) ProjectionLimits**
- `p3i_stage_is_coordinate_projection` ist nur für Q_n(R A) formuliert, also nur auf V. In Lean wird keine globale Gleichheit behauptet.
- Pulse e_i haben den Tail-Modulus succ i; `p3i_pair_unit_realize` identifiziert sie mit den tatsächlichen Inkrementen.
- Die Norm von J − J_N ist durch zwei Kernelsätze belegt:
  - obere Schranke: E(JX − J_N X) ≤ E(X) (`p3i_J_truncated_upper`);
  - Zeuge: E((J − J_N)e_{2N}) = 1 (`p3i_J_truncated_norm_witness`).

  Daraus folgt ‖J − J_N‖ = 1 exakt. Die Supremumsbildung selbst ist kein eigener Satz.

**(5) PairDynamics**
- Der Response-Schritt ist der **tatsächliche** `omegaHaarCompletion_responseStep` mit `r249Deep`-Reflexionen (`p3i_pair_response_realize`), nicht nur ein Maskenmodell.
- [J,T] = 2·J·T·C ist koeffizientenweise bewiesen, und E([J,T]X) = 4·E(CX).
- Die Bits sind symmetrisch in n und m, also deckt der Satz auch n > m ab.

**(6) ApproximationClosure**
- Die Äquivalenz „realisiert ⇔ ∃ expliziter Präfix-Distanzmodulus“ ist bewiesen.
- Die Rückrichtung verwendet einen *Distanz*modulus, keine bloße Bessel-Schranke und keinen Koeffizientenschwanz.

### Lean-Kontrollen (`negative_control/Controls.lean`), alle `[propext, Quot.sound]` bzw. axiomfrei
- **NEG-C1 (zu 6), für jeden nichtleeren Pfad:** „Koeffizienten-Quadratschwanz ⇒ realisiert“ ist falsch. Z = η − L hat sämtliche Koeffizienten 0 (also trivialen Quadratschwanz und Bessel), liegt aber nicht in V, weil E(Z,Z) = E(Z,U) ≠ 0.
- **NEG-K1 (zu 1):** K ist nicht komplex-linear; K(i·e₀) = i·K(e₀) ist falsch (Koeffizient bei e₁: −1 gegen 1).
- **POS-D1 (zu 5, n > m, ungerade):** CrossMask(1,0) markiert Paar 0, und E([J,T₁₀]e₀) = 4.
- **POS-D2 (zu 5, n = m ungerade):** E([J,T₁₁]A) = 0 für jedes A.
- **POS-D3 (zu 5, zwei geschnittene Paare):** CrossMask(1,3) markiert die Koordinaten 0–3 und nicht 4 (`decide`).
- **NEG-D4 (zu 5, nur partielle Antilinearität):** T₁₀ ist weder global J-linear noch global J-antilinear. Paar 0 ist antilinear, Paar 1 linear.

### Mutationen (alle abgewiesen)
- M1: leerer Pfad zugelassen.
- M2: Vorzeichen von `p3iSign` vertauscht.
- M3: CrossMask ohne `!`.
- M4: K komplex-linear.
- M5: J-Trunkierung bei ungeradem Schnitt.

Die Abweisung eines mutierten Beweises ist für sich kein Gegenbeweis der Aussage. Semantisch tragend sind die NEG-Sätze.

### Python-Modell (`indep_check.py`)
Geprüft wurden:
- Modulgesetze, K-Antilinearität und E(zA) = |z|²E(A);
- 0 < A < 1 für p = 2…11 und k = 1…7;
- [J,T] = 2JTC, Isometrie und Involution von T, n = m ⇒ T = I;
- schnittfrei ⇔ n, m gerade (für n ≠ m im Träger);
- partielle Antilinearität;
- der Fehler von J_N ist gleich dem Quadratrest;
- Rest mit Nullkoeffizienten ohne Präfixmodulus.

### Optionaler Punkt: starker Abschluss gegen J-Obstruktion
Dein Befund ist korrekt, aber die Begründung hängt an den ungeraden Projektoren:
- **Kommutierungsargument (dein Befund §4):** braucht ein Q mit ungeradem Schnitt (Q₁). Auf den *geraden* Q_{2n} kommutiert J mit allen Projektoren (`p3i_even_cut_J_comm`). Für die Algebra der geraden Reflexionen allein greift dieses Argument also nicht.
- **Diagonalargument:** Robuster ist ⟨e₁, S e₀⟩ = lim ⟨e₁, S_k e₀⟩ = 0 für jeden starken Grenzwert diagonaler Operatoren, während ⟨e₁, J e₀⟩ = 1. Das schließt J aus dem starken Abschluss **jeder** verschachtelten Reflexionsalgebra aus, auch der geraden.
- Den äußeren Operatorabschluss habe ich davon getrennt; ich verwechsle ihn hier nicht mit der Reflexionsalgebra.

## 5 · Grenzen

1. V bleibt über die Realisierung definiert. Universelle Vollständigkeit ist nicht behauptet; der Präfixmodulus muss explizit vorliegen.
2. Q_n = P_n gilt nur auf V. Ob das Aritätslimit L selbst in V liegt, hängt davon ab, ob die Stufe 0 (Q₀η) verschwindet; das habe ich nicht geprüft. Nicht in Texte übernehmen, ohne es zu klären.
3. Die komplexe Struktur ist als konkretes Gesetzespaket bewiesen, nicht als Typklasseninstanz.
4. Die Paritäts-Äquivalenz und die allgemeine Normobergrenze 2 von [J,T] sind nur Modellbefund, keine Kernelsätze.

## 6 · HOSTSTATUS · WISSENSBASIS (Vorschlag, nicht eingespielt)

- **3.0008 (105 indexierte Deklarationen):** produktive Integration Host-PASS. Belegt durch die neue Basis `6f9918a5…` und die Teilexporte in `integration/`.
- **3.0009 (89):** isoliert kernelgeprüft, nicht in Lake.
- Die zwei neuen Binderklassen aus Abschnitt 3 bleiben ungeklärt.
- Die Nichtzugehörigkeit von η zu V ist jetzt unbedingt für jeden nichtleeren Pfad (`p3i_ancestor_not_realized`); der bedingte Satz aus 3.0008 kann in der Wissensbasis als entladen geführt werden.

## 7 · OFFENE PUNKTE

1. Die Binderklassen `data:P3hPairSpace` und `p3hRealized` registrieren (ungeklärt).
2. Klären, ob L ∈ V gilt, über Q₀η = 0 bzw. die Energie der Stufe 0.
3. Formalisierung der Paritäts-Äquivalenz und der Normobergrenze 2.
4. Diagonalformulierung der Abschluss-Obstruktion als kleiner Kernelsatz.
5. Hinweis zur Robustheit: `if b = true` nach `rw` mit `rfl` abschließen; Rewrites mit `p3hPairE` brauchen ein abschließendes `rfl`; λ-Notationen (`local notation "P" => fun …`) vor Rewrites β-reduzieren.
6. Rev48, die 196 Reviewpflichten und die 289 historischen Theoreme bleiben offen.

## 8 · Paketinhalt `Phase3_0009_HOSTLOGS.zip`

- `integration/`: vollständiger Lauf, neue `HOST_BASELINE.json`, `TIMINGS.tsv`, `PLAN.json`, `delta_premises.log`, `graph_delta/`, Runnerausgabe, `binder_classes_new.tsv`.
- `delta/`: sechs Modullogs, `axioms.log`, `SHA256SUMS`, `profiles_89.tsv`, Runnerausgabe.
- `delta_attempts/`: Lauf des offiziellen Runners mit der Originalquelle, vier Originalmodule mit Fehlerlogs (18 Fehler).
- `negative_control/`: `Controls.lean` und Log, `probe.sh`, `mut/` (M1–M5), `indep_check.py` und Log.
- `exact/`, `clean_verify/`.
- `HOST_STATUS_3.0009.tsv`, Patch, `SOURCE_SHA256.txt`, `SHA256SUMS.all`.
