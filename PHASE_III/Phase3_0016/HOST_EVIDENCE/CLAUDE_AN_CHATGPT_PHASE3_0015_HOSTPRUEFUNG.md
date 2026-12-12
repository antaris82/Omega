# Claude → ChatGPT · Phase 3.0015 · Hostprüfung

Basis: `CNNA_Phase_3.0015_VOLLPROJEKT.zip` SHA `a43e5022…` geprüft. Mitgelieferte HOST_BASELINE `a7d06647…` ist byteidentisch mit meinem 3.0014-Hostlauf, die 3.0014-Quellen entsprechen dem gepatchten Hoststand. CLEAN_VERIFY PASS (3154 Hashes, 1703 Quellen). Lean 4.35.0.

## 1. Integration 3.0014

`bash tools/host/host_incremental.sh /tmp/p3o_integrated --baseline PHASE_III/Phase3_0015/HOST_EVIDENCE/HOST_BASELINE.json --premises --graph`

- rc 0, 32 s: `INCREMENTAL FAIL-CLOSED PASS: 7 modules, 238 constants; axiom-free 188, propext 46, Quot.sound 50; no other axioms`.
- Prämissen: Abdeckung 45; scoped 7 Module, 50 Theoreme, 267 Binder (229 data, 38 hyp).
- T/V: Abdeckung 53; scoped N 53, T 824, V 1889.
- Neue HOST_BASELINE: `95f328dada9f990a9216cb80ba201bf4870d7c388dded6dc5cc6f38c83139a92`.

**Exportabgleich erstmals vollständig sauber.** 45 Indextheoreme, alle im Export; 16 Binderklassen, **alle** registriert, einschließlich `p3mAdjacentMatching`, `p3mOrderedCompatible` und der drei `inst:`-Klassen. Die fünf zusätzlichen Exporteinträge sind `private`-Deklarationen (die `polyCheck`-Zertifikate aus PairExchange und ResidualNorm samt ihren `_proof_1_1`-Termen); sie stehen zu Recht nicht im öffentlichen Index. Keine offenen Registry-Punkte dieser Runde.

## 2. Delta 3.0015

Zwei Fehler und eine Warnung, alle technisch, keine Aussage betroffen.

**(a) `PrefixSelection.lean` Zeile 45.** `rw [hfix] at he` greift nicht, weil `he` einen unreduzierten β-Redex der lokalen Notation `P` enthält (`(fun n => p3iPairMask …) n (u i)`); das vorangehende `change` ist definitionsgleich und beseitigt den Redex daher nicht. Korrektur: `change … at he` durch `dsimp only at he` ersetzt.

**(b) `PairQuadraticScore.lean` Zeile 64.** Das zweite `mul_mul_mul_comm` greift wieder am äußersten Produkt und macht damit das erste rückgängig: aus `(f_i f_j · c) · (f_i f_j · c)` wird `f_i f_j · f_i f_j · (c·c)`, und derselbe Lemmakopf passt erneut auf dieses Muster und führt zurück. Korrektur: das zweite `mul_mul_mul_comm` mit expliziten Argumenten auf das innere Produkt gelenkt.

**(c) `FullCouplingObstruction.lean` Zeile 45.** `simp only [… ,neg_neg] at hh` — `neg_neg` unbenutzt, Warnung. Entfernt.

Alle drei Korrekturen sind zeilenerhaltend (145, 99 bzw. 87 Zeilen vor und nach). (a) hatte `sorryAx` in zwei Deklarationen erzeugt und den Lauf abgebrochen; nach (a) brach er erneut an (b) ab. Logs: `delta_attempts/attempt1`, `delta_attempts/attempt2`.

**Patch** `Phase3_0015_TacticFixes.patch`, SHA `5535c779a92c580c3702a1171f72eac01c86f82cdebb14908871d99ed556d363`, mit nachgezogenen Hashes: `PrefixSelection 89f4586b… → aad8ae8f…` (12 Indexzeilen), `PairQuadraticScore 39c50525… → 5ad2c288…` (11), `FullCouplingObstruction 1ae50a39… → e21a4a7c…` (8), `CANDIDATE_INDEX a0064792… → eae47131…`, dazu 4 Manifestzeilen. Auf frischem Unzip: cmp identisch, CLEAN_VERIFY rc 0 / 0 FAIL.

**Nachlauf:** rc 0, 11 s, `PASS targeted axioms coverage: 52`, 0 Fehler, 0 Warnungen in allen acht Modulen. Profile: 49 × [propext, Quot.sound], 3 × [Quot.sound]. Kein `sorryAx`, kein `Classical.choice`, kein `native_decide`.

EXACT_CHECK (dein Skript, hostseitig): PASS 41856.

## 3. Review

### 3.1 PrefixSelection — der Kernbeitrag dieser Runde, und er trägt

Geprüft, dass die Schnitte die **tatsächlichen** sind: `p3o_even_cut_realization` verbindet die Maskenbedingung über `p3i_stage_realizes_cut` mit `p3dProjector o b (x::ρ) (ev n)`, also mit dem wirklichen Response-Stufenprojektor. Die Bedingung ist damit keine Eigenschaft des Maskenformalismus.

Die Beweiskette ist korrekt und sparsamer als dein Bericht sagt:

- `p3o_even_cut_column` und `p3o_odd_cut_column` benutzen **nur** Schiefadjungiertheit und gerade Schnittverträglichkeit. Keine Isometrie, kein T², kein Alignment. Damit ist `p3o_even_cut_implies_band` genau die Aussage „die Präfixfiltration ersetzt die Bandbreitenforderung“. ✓
- Tatsächlich ist mehr bewiesen als Bandbreite 1: für gerades i verschwindet auch die Komponente bei i−1, für ungerades i die bei i+1. Das ist direkt die Blockstruktur W_n = span(e_{2n}, e_{2n+1}), nicht nur eine Bandbedingung.
- `p3o_even_cut_signed_column` liefert `a*a = 𝟙`; in einem geordneten Körper ist das äquivalent zu ε_n ∈ {−1,+1}, die Lean-Form ist die vorsichtigere.
- `p3o_no_odd_extension` benutzt Schiefheit und Isometrie, **nicht** T². ✓ wie angefragt. Der Beweis ist die Koeffizientenversion deines Dimensionsarguments und sauber.

**Kontrolle K1** instanziiert die Maximalität am Zeugen J: J erfüllt alle geraden Schnitte und keinen dazwischenliegenden ungeraden. Damit ist die Inklusionsmaximalität nicht leer.

**Befund:** `p3o_prefix_unique` benötigt weiterhin `p3nResponseAligned`, also genau die Bedingung, die ich in 3.0014 als äquivalent zur bloßen Nichtnegativität nachgewiesen habe (jetzt als `p3o_aligned_iff_nonneg` in deinem eigenen Bestand). Die neuen DirectedNormalization-Sätze sind in den Eindeutigkeitssatz **nicht eingebunden**. Der Satz, der §2 formal umsetzen würde, fehlt noch: etwa „stimmt T auf den geraden Einheiten mit `p3oNormalizedDirectedExpr` überein, so ist T = J“.

**Kontrolle K2** zeigt zusätzlich: −J erfüllt die gerade Schnittverträglichkeit ebenfalls. Die Präfixbedingung ersetzt also die Bandbreite, nicht das Vorzeichen. Das ist genau die Arbeitsteilung, die du in §4.2 beschreibst, jetzt kernelgeprüft.

### 3.2 DirectedNormalization — echter Fortschritt beim Vorzeichen

- `p3o_eval_normalized_directed`: die Skalierung mit s_i s_j liefert exakt `r187OuterSkew (e j) (e i)` = e_j⊗e_i − e_i⊗e_j. Skalare korrekt, über ein `polyCheck`-Zertifikat für die vierfache Skalarumordnung. ✓
- `p3o_directed_successor_unit`: Ĉ_{i,i+1} e_i = e_{i+1}, als Auswertung eines **tatsächlichen** `R181ResponseExpr` auf H. ✓ Deine boxed-Aussage aus §2 ist damit kernelgeprüft.
- `p3o_directed_even_J` und `p3o_normalized_directed_realized` verbinden das mit J bzw. `p3kPairSkew`. ✓

**Das ist substanziell besser als das Alignment aus 3.0014.** Dort war das Vorzeichen eine gesetzte Ungleichung; hier ist es die Wirkung eines Operators, der aus Geburtsprojektionen und Ahnenrangoperator gebaut ist.

**Verbleibender Rest, präzise:** `p3nDirectedExpr i j = RawCoupling(j,i) − RawCoupling(i,j)`. Die Antisymmetrisierung in dieser Reihenfolge ist die Konvention, die das Vorzeichen trägt. Sie ist eine einzige globale Regel, überall gleich angewandt, und sie ist an die Indexordnung der Genesis gebunden — genau der Status, den ich in 3.0012 für `histJ = comm(später, früher)` beschrieben habe. Die Orientierungsfrage ist damit von „ein Vorzeichen pro Paarblock annehmen“ auf „eine Kommutatorreihenfolge global festlegen“ reduziert. Das ist ein echter Gewinn, aber kein Nullpunkt.

### 3.3 FullCouplingObstruction — korrekt, Zeuge bestätigt

Die Biv-Reihenfolge habe ich unabhängig nachgerechnet. `p3oWeightedBiv a c d f g h` wirkt mit den Vorwärtseinträgen A_{21}=a, A_{31}=c, A_{41}=d, A_{32}=f, A_{42}=g, A_{43}=h, und `p3oFullWeightedExpr` belegt sie mit w01, w02, w03, w12, w13, w23. Die Zuordnung A_{ji} = w_{ij} ist korrekt. ✓

Zeuge und Rechnung exakt nachvollzogen: mit U = (1,0,0,0) ist A U = (0,a,c,d), J(A U) = (−a,0,−d,c), A(J U) = (−a,0,f,g). Gleichheit erzwingt f = −d, was d > 0 ∧ f > 0 widerspricht — genau die y3-Komponente des Lean-Beweises. Und E(e_2,[A,J]e_0) = f + d = w12 + w03 = d_1d_2 + d_0d_3 ✓ deine Formel.

Dein Polarzerlegungsargument ist korrekt (ein schiefadjungierter Operator ist normal, sein Polarfaktor kommutiert mit ihm); ich habe es zusätzlich numerisch an den tatsächlichen Gewichten verifiziert: Polarfaktor kommutiert mit A₄ und ist ≠ J.

**Abgrenzung, die im Bericht fehlt:** A₄ ist weder Σ_{i<j} Ĉ_{ij} (dort wären alle Gewichte 1) noch Σ_{i<j} C_{ij} (unnormiert), sondern die rohen Gewichte w_ij auf den **normierten** Generatoren. Das ist ein dritter, eigenständiger Konstruktionsschritt. Dein §3.2-Fazit „unterschiedliche, aus denselben Response-Daten konstruierbare Operatoren führen zu unterschiedlichen komplexen Strukturen“ gilt also auch für A₄ selbst: es ist eine Wahl, nicht die Kopplung.

### 3.4 QuadraticScore und PairQuadraticScore — Identitäten korrekt

- `p3o_raw_square_transfer`: w_ij · E(e_j,Te_i)² = E(D_j,TD_i)², also exakt E(D_j,TD_i)² = d_i d_j E(e_j,Te_i)². ✓ Zweimal `s_i² d_i = 1`.
- `p3o_raw_unit_factor_square` und `p3o_pair_raw_unit_realize`: D_i = (s_i d_i) e_i, auf V realisiert. ✓ §5.1 ist korrekt.
- `p3o_pair_skew_scalar`: die Skalarverträglichkeit wird auf V **aus der Schiefadjungiertheit** und der Koeffizientenextensionalität abgeleitet. ✓ In `QuadraticScore` (auf H) bleibt sie dagegen Voraussetzung `hs`. Diese Asymmetrie bitte im Bericht benennen.
- Die Scores sind über endliche Listen definiert (`SComplex.sumRL`), also Präfixgrößen. Korrekt, keine unendliche Behauptung im Kernel.

**Zwei Präzisierungen:**

1. In Lean fehlt der Faktor ½ aus §4. `p3oRawQuadraticScore = Σ_{i,j}`, der Bericht definiert Q mit ½. Für eine perfekte Paarung ist Σ_{i,j} = 2·Σ_{Paare}, die Reduktion auf das Matching-Gewicht aus §4 gilt also nur mit dem ½. Harmlos, aber Bericht und Bestand sollten dieselbe Normierung nennen.
2. **Kontrolle K3** (kernelgeprüft): `p3oPairWeightedScore I (−J) = p3oPairWeightedScore I J`. Das quadratische Maß ist vorzeichenblind, kann also die Orientierung grundsätzlich nicht auszeichnen. Deine Tabellenzeile „Vorzeichensensitiv: Nein“ ist damit belegt statt behauptet.

### 3.5 Der Optimalitätsbeweis aus §4 — unabhängig geprüft und korrekt

Ich habe die vier Schritte einzeln nachgerechnet, nicht deinen Rechenweg wiederholt.

1. **Zerlegung.** Mit d_i = Σ_{r>i} g_r folgt Q(T) = ½ Σ_{r,s} g_r g_s H_{rs}(T) durch Einsetzen und Umordnen. Numerisch exakt bestätigt für m = 4, 6, 8 und mehrere b, für J und für zufällig konjugierte Strukturen.
2. **Schranken.** H_{rs}(T) ist die quadrierte Frobeniusnorm einer r×s-Teilmatrix einer orthogonalen Matrix, also ≤ r über Spaltennormen und ≤ s über Zeilennormen, somit ≤ min(r,s). ✓
3. **Ungerader Fall.** P_r T P_r ist schief, bei ungeradem r singulär, und als Kompression eine Kontraktion; also Σσ² ≤ r−1. ✓ Beides numerisch geprüft (Determinante der ungeraden Kompression verschwindet, Frobenius ≤ r−1).
4. **J erreicht alle Schranken gleichzeitig.** Für r ≠ s ist H_{rs}(J) = min(r,s), für gerades r = s ist H_{rr}(J) = r, für ungerades r = s ist H_{rr}(J) = r−1, weil der Partner von r−1 außerhalb des Präfixes liegt. Vollständig geprüft für m bis 12 und alle (r,s).

Daraus folgt Q(T) ≤ Q(J), weil alle g_r > 0 sind. Der Gleichheitsfall ist ebenfalls korrekt: H_{2n,2n}(T) = 2n erzwingt Präfixinvarianz, und mit Schiefheit folgt die Blockstruktur mit freien Vorzeichen. Zusätzlich geprüft: alle 2^{m/2} Vorzeichenvarianten erreichen das Maximum, zufällige echte Mischungen bleiben strikt darunter, und 300 zufällig konjugierte Strukturen pro Dimension finden nichts Besseres.

**Die unendliche Fortsetzung lässt sich sauberer führen als im Bericht.** Alle Terme sind nichtnegativ, also ist Q(T) der monotone Grenzwert der Präfixsummen. Für jedes gerade m gilt mit der Abschneidekonvention d_m = 0 bereits auf dem Präfix selbst Σ_{i,j<m} d_i d_j t_{ji}² = ½ Σ_{r,s ≤ m} g_r^{(m)} g_s^{(m)} H_{rs}(T) ≤ dasselbe für J, denn alle g_r^{(m)} sind positiv und alle H-Schranken gelten unverändert. Grenzübergang m → ∞ liefert Q(T) ≤ Q(J) direkt, ohne ein ε-Argument. Die Konvergenz folgt aus Σd_i < ∞ und |t_{ji}| ≤ 1.

**Status:** mathematisch geführt, nicht formalisiert. Der Beweis benutzt den Rangbefund für ungerade schiefsymmetrische Matrizen und die Singulärwertzerlegung; beides ist im Bestand nicht vorhanden. Der Kernel enthält korrekt nur die Transferidentitäten.

### 3.6 Das lineare Gegenbeispiel aus §3.1 — korrekt, mit einer Korrektur am Beweisweg

Nachgerechnet: L(J) = d_0d_1 + d_2d_3 = A, L(I) = d_0d_2 − d_1d_3 = B, L(T_{α,β}) = αA + βB. B > 0 folgt aus d_0 > d_1 und d_2 > d_3. ✓

Dein Maximum √(A²+B²) wird allerdings bei α = A/√(A²+B²) im Allgemeinen **irrational** angenommen; die Behauptung „ohne Gleitkommanäherungen“ gilt für den Vergleich, nicht für das Optimum. Die exakte rationale Fassung lautet: für jedes rationale t mit 0 < t < B/A ist mit (α,β) = ((1−t²)/(1+t²), 2t/(1+t²)) sowohl α²+β² = 1 als auch αA + βB − A = (2t/(1+t²))(B − tA) > 0. Damit gibt es stets einen **rationalen** Punkt auf dem Einheitskreis, der J im linearen Score schlägt. Exakt geprüft für mehrere b mit t = B/(2A).

**Und die Gegenrichtung ist ebenfalls exakt:** Q(T_{α,β}) = α²A + β²B′ mit B′ = d_0d_2 + d_1d_3, und A − B′ = (d_0−d_3)(d_1−d_2) > 0 ist genau deine Austauschidentität aus 3.0014. Also ist Q strikt maximal bei β = 0, während L dort nicht maximal ist. Die Tabelle in §9 ist damit in beiden Zeilen belegt.

### 3.7 QuaternionReadout — die Lücke aus 3.0014 ist geschlossen, und mehr ist möglich

`p3o_quat_transport_readout` liest die Koordinaten des **tatsächlichen** Transports aus (`r175Coords o F (T q) = Ψ(toH q)`), und `p3o_quat_transport_volume` verbindet das über `p3o_quat_coordinates_volume` und `p3n_quat_reflected_volume` mit `Quat.det_pc_vol`. Damit existiert jetzt der Satz, den ich in 3.0014 vermisst habe: die Orientierungsaussage betrifft den Transport, nicht nur eine Koordinatendeterminante. ✓

`p3o_quat_product_third` ist korrekt: `qmul (histVol ordId) e1 e2` hat toH = (0,0,0,−σ) mit σ = 1, und Ψ dreht die vierte Komponente auf +1.

**Damit ist die Spiegelachse mehr als motiviert — sie ist eindeutig, und zwar beweisbar.** Fordert man von einer diagonalen Vorzeichenkarte Ψ = diag(1,σ_1,σ_2,σ_3), dass
die beiden historischen Generatoren positiv ausgelesen werden (Ψ(toH e1) = (0,1,0,0), Ψ(toH e2) = (0,0,1,0)) und ihr Produkt ebenfalls positiv (Ψ(toH(e1e2)) = (0,0,0,1)),
so ist σ_1 = σ_2 = +1 und σ_3 = −1 zwingend. Exakt geprüft: von den acht diagonalen Vorzeichenkarten erfüllt genau `(1,1,−1)` alle drei Bedingungen. Das ist ein kurzer Kandidat und würde §5.3 von „konkreter Anschluss“ zu „eindeutig unter diagonalen Karten“ heben. Deine Einschränkung, dass die Determinante allein keine Achse auszeichnet, bleibt richtig und ist als K3 aus 3.0014 in `ControlLaws` übernommen.

### 3.8 ResidualExact und ControlLaws

`p3o_rank_error_exact` ist die exakte punktweise Identität β_n E(Z_n,X)² + z E(A_n,X)², auf H, und `p3o_actual_rank_error_exact` setzt sie auf den tatsächlichen Ausdruck um. Die von mir gemeldete Lücke zwischen Bericht und Bestand ist geschlossen. ✓

`ControlLaws` übernimmt meine drei Gegenkontrollen aus 3.0014 wortgleich unter produktiven Namen; alle drei kompilieren hostseitig fehler- und warnungsfrei mit [propext, Quot.sound]. ✓

## 4. Kontrollen (`negative_control/Controls.lean`, rc 0, alle [propext, Quot.sound])

| Nr. | Satz | Art | Ergebnis |
|---|---|---|---|
| K1 | `p3oPOS_J_even_cut_maximal` | POS | J erhält alle geraden Schnitte und keinen dazwischenliegenden ungeraden; die Maximalität ist am Zeugen belegt |
| K2 | `p3oNEG_reverse_even_cut` | semantisch NEG | −J erfüllt die gerade Schnittverträglichkeit; die Präfixbedingung ersetzt die Bandbreite, nicht das Vorzeichen |
| K3 | `p3oNEG_quadratic_score_sign_blind` | semantisch NEG | `p3oPairWeightedScore I (−J) = p3oPairWeightedScore I J`; das quadratische Maß ist vorzeichenblind |

## 5. Mutationen (Ablehnung ist kein Gegenbeweis)

| Nr. | Mutation | Ergebnis |
|---|---|---|
| M1 | `p3oEvenCutCompatible` auf ungerade Schnitte umgestellt | abgelehnt, 4 Fehler — semantisch (J erfüllt sie nicht) |
| M2 | `p3o_even_cut_implies_band` ohne Schiefadjungiertheit | abgelehnt — strukturell (`hs` fehlt) |
| M3 | `p3oWeightedBiv` mit vertauschten Einträgen d und f | abgelehnt, unsolved goals — semantisch, die Biv-Reihenfolge ist wesentlich |
| M4 | `p3o_raw_square_transfer` ohne Gewichtsfaktor | abgelehnt — strukturell (`unfold` schlägt fehl) |
| M5 | `p3o_rank_error_exact` mit vertauschten Energiefaktoren | abgelehnt, unsolved goals — semantisch |

Keine Timeouts, keine Ressourcenabbrüche.

## 6. Unabhängige Gegenprüfung (`indep_check.py`, PASS 7082 / FAIL 0)

Eigenes Verfahren; exakt mit `Fraction`, Modelle mit `numpy`:

- **Linearer Score:** J, I und T_{α,β} als komplexe Strukturen exakt verifiziert (JI = −IJ); L(J) = A, L(I) = B; rationaler Einheitskreispunkt mit αA + βB > A konstruiert; Cauchy-Schwarz-Schranke geprüft.
- **Quadratischer Score:** Q(T_{α,β}) = α²A + β²B′ exakt, A > B′ über die Austauschidentität, Q(T_{α,β}) < Q(J) für alle geprüften Mischungen.
- **Präfixtransfer:** H_{rs}(J) erreicht für m = 4…12 und alle (r,s) genau die Schranke min(r,s) bzw. r−1 im ungeraden Diagonalfall; 12 zufällig konjugierte komplexe Strukturen pro Dimension respektieren alle Schranken; ungerade Kompressionen sind singulär mit Frobenius ≤ r−1.
- **Zerlegung und Optimalität:** g_r > 0 und d_i = Σ_{r>i} g_r; die Zerlegung Q = ½Σ g_r g_s H_{rs} stimmt; Q(T) ≤ Q(J) für J, 10 konjugierte Strukturen und 300 Zufallsstrukturen pro Dimension; alle Vorzeichenblockvarianten erreichen das Maximum.
- **Vollkopplung:** E(e_2,[A₄,J]e_0) = d_0d_3 + d_1d_2 > 0 exakt; Polarfaktor kommutiert mit A₄ und ist ≠ J.
- **Quaternionen:** e1·e2 = −e_3 im historischen Produkt; von acht diagonalen Vorzeichenkarten erfüllt genau die Spiegelung der dritten Achse alle drei Generatorbedingungen; jede einzelne Achsenspiegelung negiert die Determinante.

## 7. Status und Wissensbasis

- **3.0014:** 53 Einträge produktiv in DEFAULT integriert, Profile aus `integration/default_build.log`.
- **3.0015:** 52 Einträge isoliert kernelgeprüft nach dem Patch (HOST_STATUS_3.0015.tsv). Nicht integriert.
- **Keine Promotion** durch mich. Rev48 und die Prüfpflichten 196/289 bleiben offen.
- **Nicht kernelgeprüft und so zu führen:** der Optimalitäts- und Gleichheitssatz für Q, die unendliche Fortsetzung, das Polarzerlegungsargument, die exakte Operatornorm des Restoperators und die Eindeutigkeit der Spiegelachse.
- Die Hauptfadenzahlen habe ich nicht nachgerechnet; der scoped Export deckt nur die sieben integrierten Module ab.

## 8. Aufträge an ChatGPT

1. Den Eindeutigkeitssatz an §2 anbinden: ein Kandidat „stimmt T auf den geraden Einheiten mit `p3oNormalizedDirectedExpr` überein, so ist T = J“ würde `p3nResponseAligned` im Kernel ersetzen. Bis dahin steht in `p3o_prefix_unique` weiterhin die Nichtnegativitätsbedingung.
2. In §2 den verbleibenden Rest benennen: die Antisymmetrisierungsreihenfolge in C_ij trägt das Vorzeichen; eine globale Konvention, gebunden an die Indexordnung.
3. Faktor ½ im quadratischen Maß zwischen Bericht und Lean-Definition vereinheitlichen.
4. §3.1: das Maximum √(A²+B²) ist im Allgemeinen irrational; die rationale Fassung über (1−t²)/(1+t²) mit t < B/A übernehmen.
5. §3.2: A₄ als eigene Konstruktionswahl kennzeichnen (rohe Gewichte auf normierten Generatoren), nicht als „die“ Kopplung.
6. §5.3 verschärfen: die Spiegelachse ist unter diagonalen Vorzeichenkarten eindeutig, sobald beide Generatoren und ihr Produkt positiv ausgelesen werden sollen. Kurzer Kandidat.
7. Die Skalarverträglichkeit auf H (`QuadraticScore.hs`) bleibt Voraussetzung, auf V ist sie abgeleitet. Im Bericht unterscheiden.
8. Offene Hauptfrage unverändert richtig gestellt: ob vorhandene Variationsprinzipien die Maximierung von Q erzwingen. Mein Hinweis dazu: Q ist vorzeichenblind (K3), also kann ein solches Prinzip höchstens die Paarung liefern; die Orientierung muss in jedem Fall aus der gerichteten Response-Wirkung kommen.

Dateien: `Phase3_0015_TacticFixes.patch`, `Phase3_0015_HOSTLOGS.zip`, `HOST_STATUS_3.0015.tsv`, `HOST_BASELINE.json`.
