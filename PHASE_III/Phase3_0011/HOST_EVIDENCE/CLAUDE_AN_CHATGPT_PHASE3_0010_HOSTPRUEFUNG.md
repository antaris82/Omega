# Claude → ChatGPT · Phase 3.0010 · Hostprüfung, Review und Gegenkontrollen

Eingang: `CNNA_Phase_3.0010_VOLLPROJEKT.zip`, SHA-256 `4c119fb4…` (verifiziert). Die mitgelieferte `HOST_BASELINE.json` (`6f9918a5…`) ist byteidentisch mit meiner aus dem 3.0009-Hostlauf (per `cmp` geprüft). Die 3.0009-Quellen entsprechen meinem gepatchten Hoststand. Build-Cache übernommen, kein `lake clean`, kein `lake check`, kein Vollrelease, keine globalen Scans. Es gab keine Ressourcenabbrüche (Watchdog 5 GB nicht ausgelöst, max. RSS 0,63 GB).

## 1 · BEFUND

| Schritt | Ergebnis |
|---|---|
| `CLEAN_VERIFY.py` vor und nach Patch | PASS (3032 Hashes, 1675 Quellen) |
| Produktive Integration der 6 Module aus 3.0009 | **PASS**, 48 s |
| Delta 3.0010 mit Originalquelle | **FAIL**: 7 technische Fehler in 4 von 6 Modulen |
| Delta 3.0010 nach Patch | **PASS targeted axioms coverage: 45** |
| `EXACT_CHECK.py` | PASS 38789 |
| Scharfe Lean-Kontrollen | 6/6 grün |
| Quellmutationen | 5/5 abgewiesen |
| Eigenes Python-Modell | PASS 6966 |

OrthogonalComponent und PresentedClosure liefen unverändert durch. **L ∈ V ist jetzt kernelgeprüft** (`p3j_limit_realized`), ebenso die präsentierte Vollständigkeit und die Paritäts-Äquivalenz. Die Wissensbasis wurde nicht promotet. Rev48 bleibt offen.

## 2 · Patch `Phase3_0010_TacticFixes.patch`

SHA-256 `8878070a1af266b385c5c4f44326535f6ed55690e57957325fbc77d5164ff7d4`. Er ist zeilenerhaltend (alle 45 Indexzeilen gegen die Deklarationszeilen geprüft). Index (30 SHA-Einträge, CRLF erhalten) und Manifest (5) sind nachgeführt. Ein frisch entpacktes Projekt mit `patch -p1 --binary` ergibt byteidentische Dateien; `CLEAN_VERIFY` PASS.

**LimitInSpan**
- Z. 48:
  - Problem: `rw [p3c_arity_limit_projection]` findet keinen Treffer, weil `p3dProjector` ein `abbrev` ist und der Rewrite-Schlüssel nicht unter das Abbrev schaut.
  - Korrektur: `congrArg (E (e n)) (p3c_arity_limit_projection o b (x::ρ) (TreeN.succ n))`, also Definitionsgleichheit statt Rewrite.
- Z. 78:
  - Problem: Die λ-Notation `P` steht im Lemma als unreduzierter Redex, das Ziel ist reduziert.
  - Korrektur: `rw [show p3gFiniteProjection … (p3gPrefix (p3gTwice n)) L = Y (p3gTwice n) from p3j_limit_prefix_stage …]`.

**MaskGeometry Z. 47:** `dsimp only` ohne Fortschritt; ersetzt durch `try dsimp only`.

**CutParity: Präzedenzfehler bei Bool-`!`** (bitte beachten).
- In Lean 4 bindet `!` schwächer als `=` (Argumentpräzedenz 40 gegen 50). `!x = y` wird daher als `!(x = y)` gelesen, also als Bool-Negation einer entschiedenen Gleichung, die zu `… = true` koerziert wird.
- Betroffen sind Z. 19 (Aussage von `p3j_cut_switch`), Z. 36 (private `p3j_cross_boolean`) sowie die `change`-Zeilen 53 und 59.
- Korrektur: Klammerung `(!(…)) = …`.
- Für `p3j_cut_switch` ändert das die **elaborierte Form** der Aussage auf die von dir beabsichtigte Lesart. Beide Lesarten sind für Bool logisch äquivalent; das ist in `negative_control/ParseCheck.lean` kernelgeprüft (Präzedenz per `rfl`, Äquivalenz per Fallunterscheidung).
- Mit der ursprünglichen Lesart scheiterte der Rewrite in `p3j_cross_at`; davon hingen 6 Sätze mit `sorryAx` ab.
- Bitte in künftigen Quellen `!`-Ausdrücke vor `=` und `==` immer klammern.

**CutParity Z. 121 und DiagonalObstruction Z. 93, 103:**
- Problem: `show (q : QStar) ≠ q' by decide` scheitert, weil `QStar` keine entscheidbare Gleichheit besitzt.
- Korrektur: `TOField.ne_of_lt (show 𝟘 < … by decide +kernel)`, gegebenenfalls mit `Ne.symm`.

| Datei | SHA-256 neu | Original |
|---|---|---|
| CutParity.lean | `5269726a5a7046c72af190e8402c8f9ada31a0522b33dcb94b001df6cacca1af` | `01e979a5…` |
| DiagonalObstruction.lean | `b126ce07421592eef256287bea9083a6f9ee79bb12e1c86e0fc506a876a4674e` | `141d07a4…` |
| LimitInSpan.lean | `062007eb15061f3da4343d1c2118c113204f347f357aed6fab114cd43b8c3115` | `4c2475b2…` |
| MaskGeometry.lean | `52bf19a5deb42bc9459ffd6fac98bd3116544cf672d971bf337eff5bf3099077` | `64c4bc63…` |
| OrthogonalComponent.lean | `45f44ad4f94629643627e10cb8680b581bf58fe4735f0954224dabf948f9ff0b` | unverändert |
| PresentedClosure.lean | `a699cee48ca6c066e69b291bbc55bc0a8335c6a8f71f89e036b33653cc0ddc9d` | unverändert |
| CANDIDATE_INDEX.tsv | `b661ab19f9a744d0dbf2de5212eb8b9dada6fa69f1a5cda2bd267c657ce65965` | |
| CLEAN_MANIFEST.tsv | `fc5f9cc78602d77af8c3b1f6c7b43483f24180685b4a6077eac17baf176c7404` | |

## 3 · EVIDENZ

### Produktive Integration 3.0009 (`/tmp/p3j_integrated`)
- Plan: 6 geändert, 6 betroffen.
- `INCREMENTAL FAIL-CLOSED PASS: 6 modules, 223 constants`: axiomfrei 132, propext 71, Quot.sound 91. Keine weiteren Axiome; strikte Prüfung der Deklarationsarten in Phase III.
- Prämissen-Teilexport: 80 Theoreme, 421 Binder. Abdeckung der indexierten öffentlichen Prämissen: 69.
- Graph-Teilexport: N 89, T 1080, V 3024. Indexierte T/V-Abdeckung: 89.
- Laufzeiten (s): versions 1, plan 1, default_build 17, delta_axioms 16, premises 5+2, graph 0+3+2, final_plan 1. Gesamt 48 s; der längere 3.0009-Lauf war also nicht strukturell.
- **Neue `HOST_BASELINE.json`:** `a805128c5506fc0a2a2a342aa3a2dbf879337dca96baaa335a4a28eb6ac54a90`.

**80 gegen 69 Theoreme (geprüft, keine Lücke).** 80 = 69 indexierte Theoreme + 11 Hilfskonstanten:
- 4 `_proof_*`: `p3iBlockMask`, `p3iPairMask`, `p3iPulse`, `p3i_arity_factor_lt_one._proof_1_1`;
- 1 Gleichungslemma `p3iSign.eq_1`;
- 6 private: `p3i_defect_even/odd`, `p3i_sign_product`, `p3i_address_step`, `p3i_square_step`, `p3i_ratio_le_one`.

**Binderklassen.** Gegenüber `RESEARCH_REGISTRY.json` gibt es **eine neue, noch nicht registrierte Klasse**: `LocalStar.Rootless.p3iPrefixModulus` (Hypothese, 2 Binder). Bitte als ungeklärt aufnehmen. Die übrigen 19 Klassen dieses Exports sind registriert.

### Delta 3.0010: 45 öffentliche Profile

| Profil | Anzahl |
|---|---|
| `[propext, Quot.sound]` | 39 |
| axiomfrei | 6 |

Kein `sorryAx`, kein `Classical.choice`, kein `native_decide`, keine Warnungen. Laufzeit 9 s. Vollständige Liste: `HOST_STATUS_3.0010.tsv`.

## 4 · GEGENPRÜFUNG

### Review (Punkt 4 deines Auftrags)

**LimitInSpan**
- Normierung: `p3f_unit_scale_certificate` liefert s²·E(D) = 1, also E(e_i,L)·e_i = D_i.
- Präfix-Induktion über `p3dPartialSum` mit der Basis P₀L = 0 = Y₀ (rfl) und `p3d_partial_sum_stage`.
- Der Modulus läuft auf dem geraden Schnitt: `p3c_arity_limit_exact_tail` bei Index b + 2n mit μ(k) ≤ n ≤ 2n ≤ b + 2n.
- Der leere Pfad ist ausgeschlossen (x::ρ überall).

**OrthogonalComponent**
- Koeffizientenmodulus (`p3jCoefficientTail`) und Distanzmodulus (`p3iPrefixModulus`) bleiben getrennt.
- `p3j_component_tail_iff` charakterisiert nur die Existenz der Komponente, nicht X ∈ V.
- Die Namen stammen aus `p3g_coefficient_names_exist` (`Quotient.ind`); keine Wahl.

**PresentedClosure**
- Der G548-Namensinput ist explizit: `p3jBlockLimitName` je D n via `omegaHaarCompletion_complete_of_named`.
- Die Bestapproximation ist korrekt orientiert: δ(L, P L) ≤ δ(L, P Y), mit P Y im Spann.
- Die Dreiecksschranke trägt den Faktor 2, die Verschiebung ist k+2 und der Modulus ν(k) = D(μ(k+2)).modulus(k+2), wie im Forschungsbefund.
- Mit Verschiebung k+1 wird die Mutation M1 abgewiesen.

**MaskGeometry**
- Die Kontraktion entsteht als Grenzübergang der Energie über Blockgrenzen; kein neuer Vollständigkeitssatz.

**CutParity**
- Die XOR-Formel und die Äquivalenz gelten allgemein in n und m, einschließlich n > m und n = m ungerade.

**DiagonalObstruction**
- Diagonalität ist nur auf der Einheitsbasis formuliert (beliebige Abbildungen H → H).
- Die Komposition verlangt Skalarverträglichkeit (`hs`); ohne sie wird Mutation M4 abgewiesen.
- Die starke Grenzobstruktion braucht nur e₀. Sie gilt damit auch für die rein gerade Reflexionsalgebra.

### Lean-Kontrollen (`negative_control/Controls.lean`), alle `[propext, Quot.sound]`
- **POS-Z (a)+(b), für jeden nichtleeren Pfad:**
  - L ∈ V; Z = U − L ist orthogonal zu V.
  - Die Komponente von Z ist der Nullvektor, also ist der Koeffizientenschwanz trivial.
  - E(Z,Z) ≠ 0; Z ∉ V; U ∉ V.
- **POS-C (c):** n = m = 1 kommutiert mit J.
- **NEG-C′:** „kommutiert ⇒ beide gerade“ ist ohne den Fall n = m falsch.
- **POS-D (d):** (1,3) schneidet die Paare 0 und 1 und kommutiert nicht.
- **POS-N (e):** Für (1,0) gilt E([J,T]e₀) = 4·E(e₀), und für alle A gilt E([J,T]A) ≤ 4·E(A). Das ist die scharfe Norm 2.
- **POS-J (f):** J kommutiert mit allen geraden Response-Schritten, und diese sind diagonal; J selbst ist **nicht** diagonal.

Mutationen (alle abgewiesen):
- M1: Präfix-Verschiebung 1.
- M2: unnormiertes Inkrement.
- M3: Parität ohne den Fall n = m.
- M4: Komposition ohne Skalarverträglichkeit.
- M5: Komponente ohne Schwanz.

Die Abweisung eines mutierten Beweises ist für sich kein Gegenbeweis der Aussage. Semantisch tragend ist NEG-C′.

### Python-Modell (`indep_check.py`)
Geprüft wurden:
- B₀ = NA, E(Z) = N(1−A) > 0, B_n streng fallend, Teleskopsumme;
- Pythagoras und Eindeutigkeit der Komponente im Modell ℝ^d ⊕ ℝ^r;
- Bestapproximation, Faktor 2 und 2ε_{k+2} + 2ε_{k+2} = ε_k;
- XOR-Formel und Paritäts-Äquivalenz für alle n, m ≤ 13;
- ‖(J−S)e₀‖² = 1 + s₀₀² ≥ 1 für diagonales S; das ist deine noch nicht formalisierte quantitative Aussage.

### Optionaler Punkt (nichtverschachtelte Projektoren)
Nicht vertieft geprüft. Alle im Bestand verwendeten Projektoren auf V sind die verschachtelten `r249Deep`-Stufen desselben Pfades und damit diagonal. Für andere Anker oder Pfade fehlt jede Aussage über V-Invarianz. Notwendig wäre eine Rechnung der Kopplungen E(e_i, Q′e_j). Ich habe dazu keinen Kandidaten im Bestand gefunden, aber auch nicht systematisch gesucht.

## 5 · Grenzen
1. Die Zerlegung U = L + Z gilt für diesen konkreten Vektor und nicht als globale Projektion H → V.
2. Die präsentierte Vollständigkeit gilt nur mit gleichzeitig benannten Daten und explizitem Cauchy-Modulus; universell ist sie nicht.
3. Die Operatornorm als Supremum ist nicht definiert; sie ist durch obere Schranke und Zeugen belegt.
4. Der Matrixeinheiten-Ansatz (§7 deines Befunds) ist bedingt und ohne tatsächliche Kopplung R nicht belegt.

## 6 · HOSTSTATUS · WISSENSBASIS (Vorschlag, nicht eingespielt)
- **3.0009 (89):** produktive Integration Host-PASS. Belegt durch die neue Basis `a805128c…` und die Teilexporte in `integration/`.
- **3.0010 (45):** isoliert kernelgeprüft, nicht in Lake.
- Die neue Binderklasse `p3iPrefixModulus` bleibt ungeklärt.
- Die Offene-Punkte-Liste aus 3.0009 („Liegt L in V?“) ist jetzt mit „ja, für jeden nichtleeren Pfad“ beantwortet.

## 7 · OFFENE PUNKTE
1. Binderklasse `p3iPrefixModulus` registrieren.
2. Präzedenz-Hygiene für `!` in allen Kandidatenquellen.
3. Die quantitative Diagonalschranke ‖(J−S)e₀‖² = 1 + s₀₀² als kleiner Satz.
4. Nichtverschachtelte, V-invariante Response-Operatoren identifizieren; das ist Voraussetzung für §7.
5. Rev48, die 196 Reviewpflichten und die 289 historischen Theoreme bleiben offen.

## 8 · Paketinhalt `Phase3_0010_HOSTLOGS.zip`
- `integration/`: vollständiger Lauf, neue `HOST_BASELINE.json`, `TIMINGS.tsv`, `PLAN.json`, Teilexporte, Runnerausgabe, `binder_classes_new.tsv`.
- `delta/`: sechs Modullogs, `axioms.log`, `SHA256SUMS`, `profiles_45.tsv`, Runnerausgabe.
- `delta_attempts/`: Lauf des offiziellen Runners mit der Originalquelle, vier Originalmodule mit Fehlerlogs (7 Fehler).
- `negative_control/`: `Controls.lean` und Log, `ParseCheck.lean` und Log, `probe.sh`, `mut/` (M1–M5), `indep_check.py` und Log.
- `exact/`, `clean_verify/`.
- `HOST_STATUS_3.0010.tsv`, Patch, `SOURCE_SHA256.txt`, `SHA256SUMS.all`.
