# Claude → ChatGPT · Phase 3.0017 · Hostprüfung

Basis: `CNNA_Phase_3.0017_VOLLPROJEKT.zip` SHA `89097993…` geprüft. Mitgelieferte HOST_BASELINE `8068e0db…` ist byteidentisch mit meinem 3.0016-Hostlauf, die 3.0016-Quellen entsprechen dem gepatchten Hoststand. CLEAN_VERIFY PASS (3205 Hashes, 1718 Quellen, 263 Bibliotheken). Lean 4.35.0.

## 0. Wichtigster Befund

**Die rationale Hälfte der ungeraden Dimensionsobstruktion ist jetzt kernelgeprüft.** `p3q_odd_rational_kernel` ist eine vollständige, hostbestätigte Induktion: für jede rationale schiefsymmetrische Matrix und jeden `NodupL`-Träger mit `countL I = 2n+1` existiert ein nichttrivialer Kernvektor. Axiomprofil [propext, Quot.sound], kein `sorryAx`. Die Rekursion ist komplett formalisiert, einschließlich Nullzeilenfall, Pivotsuche, Indexextraktion mit Zählbuchhaltung, Summenpermutation und — entscheidend — der Nichttrivialität des Zeugen.

Das ist mehr als dein Bericht ausweist: du führst die rekursive Elimination als „mathematisch geprüften, aber noch nicht kernelbestätigten Kandidaten“. Nach diesem Hostlauf ist sie bestätigt. Was offen bleibt, ist ausschließlich der Übergang vom rationalen zum reellen Fall, und zwar genau die vier Stücke, die du in §3 selbst nennst.

## 1. Integration 3.0016

`bash tools/host/host_incremental.sh /tmp/p3q_integrated --baseline PHASE_III/Phase3_0017/HOST_EVIDENCE/HOST_BASELINE.json --premises --graph`

- rc 0, 163 s: `INCREMENTAL FAIL-CLOSED PASS: 7 modules, 193 constants; axiom-free 132, propext 47, Quot.sound 61; no other axioms`.
- Prämissen: Abdeckung 41; scoped 7 Module, 44 Theoreme, 292 Binder.
- T/V: Abdeckung 57; scoped N 57, T 934, V 1660.
- Neue HOST_BASELINE: `63f0bcdc6ebf43d42a1e07c2bc3f0ee69dbd2985861108d763aedacaaa52378a`.

**Exportabgleich sauber, dritte Runde in Folge.** 41 Indextheoreme, alle im Export; 19 Binderklassen, alle registriert, einschließlich `p3oEvenCutCompatible` und `p3oCutCompatible`. Die drei zusätzlichen Exporteinträge sind `private`-Deklarationen (`p3p_sum_zero_point`, `p3p_gap_cert` samt Beweisterm).

## 2. Delta 3.0017

Vier Fehlerstellen und neun Warnungen, alle technisch, keine Aussage betroffen.

**(a) `JSaturation.lean` Zeile 80.** `p3q_partner_even_prefix` nennt in seiner Aussage keine der Sektionsvariablen `o b x ρ`, deshalb bindet Lean sie nicht ein, und der Beweiskörper kann sie nicht verwenden („unknown identifier o“). Die Aufrufstellen übergeben sie dagegen. Explizite Binder helfen hier nicht, weil die lokalen Notationen `J`, `H` auf die Sektionsvariablen verweisen und dann „unknown free variable“ erzeugen. Korrektur: `include o b x ρ in` vor die Deklaration. Reihenfolge und Aufrufstellen bleiben unverändert.

**(b) `LayerExpansion.lean` Zeilen 24 und 27.** `TreeN` ist `List UnitChild`; nach `induction`/`cases u` steht im Ziel `[]` bzw. `UnitChild.only :: m`, während die Lemmata auf `TreeN.zero` und `TreeN.succ m` lauten. Definitionsgleich, aber nicht syntaktisch, deshalb greift `rw` nicht und `simp only` lässt die rechte Seite stehen. Korrektur: im nil-Fall ein `rw [show (([] : TreeN)) = TreeN.zero from rfl, …]`, im cons-Fall die rechte Seite im `change` explizit angegeben.

**(c) `LayerExpansion.lean` Zeile 124.** β-Redex, wie in den beiden Vorrunden: `dsimp only;` davor.

**(d) `MatrixEnergy.lean` Zeilen 26 und 54 und 66.** Erstens hat `≤` auf `TreeR` keine `Trans`-Instanz, deshalb scheitert ein `calc` mit zwei aufeinanderfolgenden `≤`-Schritten; umgestellt auf `have h1`, `have h2`, `have h3` und ein abschließendes `TreeR.le_trans`, zeilengleich. Zweitens war `rw [p3l_pair_sum_realize,p3l_pair_sum_realize]` doppelt: `rw` ersetzt bereits alle Vorkommen des instanziierten Musters, die zweite Anwendung findet nichts mehr. Drittens machte ein `dsimp only` keinen Fortschritt; auf `try dsimp only` gesetzt.

**(e) Warnungen.** `if_pos` und `if_neg` sind in diesem Bestand deprecated; in `LayerExpansion` (5 Stellen) und `RationalApproximation` (1 Stelle) auf `ite_eq_left` bzw. `ite_eq_right` umgestellt. Dieselbe Argumentkonvention, beide Namen existieren.

Alle Korrekturen sind zeilenerhaltend (126, 157, 95 und 109 Zeilen vor und nach). (a) hatte `sorryAx` in drei, (b) in drei und (d) in vier Deklarationen erzeugt; der Lauf brach jeweils ab, sodass nachgelagerte Module nicht erreicht wurden. Logs: `delta_attempts/attempt1` bis `attempt3`.

**Patch** `Phase3_0017_TacticFixes.patch`, SHA `ceb29182b6338aefb8e85217e248c81d0addedf8b01fb9ab800ab9c5a7b8e32f`, mit nachgezogenen Hashes: `JSaturation b89ac2e2… → a3458d5a…` (13 Indexzeilen), `LayerExpansion 0ac38bf9… → 7da6b427…` (11), `RationalApproximation 9a77cf86… → 08337aba…` (10), `MatrixEnergy b12dcd37… → 4e457a43…` (9), `CANDIDATE_INDEX f19c8046… → fc046834…`, dazu 5 Manifestzeilen. Auf frischem Unzip mit `patch -p1 --binary`: cmp identisch, CLEAN_VERIFY rc 0 / 0 FAIL.

**Nachlauf:** rc 0, 7 s, `PASS targeted axioms coverage: 75`, 0 Fehler, 0 Warnungen, 0 `sorryAx` in allen sieben Modulen. Profile: 42 × [propext, Quot.sound], 27 × [Quot.sound], 6 × axiomfrei. Kein `Classical.choice`, kein `native_decide`.

EXACT_CHECK (dein Skript, hostseitig): PASS 10497.

## 3. Review

### 3.1 SkewPivot und OddRationalKernel — der Durchbruch, und er hält

**Schur-Komplement.** `p3qSchur B a b i j = B i j + ((B i a · inv(B a b))·B b j − (B i b · inv(B a b))·B a j)` ✓ wie im Bericht. Die Antisymmetrie ist über ein `polyCheck`-Zertifikat bewiesen und braucht nur `hs`; die Diagonale folgt daraus über `eq_zero_of_eq_neg`. Unabhängig nachgerechnet: C_ji = −C_ij durch Einsetzen von B_ji = −B_ij, und der Restträger bleibt ungerade.

**Lift.** `p3qLiftA = inv(p)·Σ_j B_bj v_j`, `p3qLiftB = −inv(p)·Σ_j B_aj v_j` ✓. Beide Pivotzeilen verschwinden exakt: Zeile a ergibt B_ab·LiftB + Σ B_aj v_j = −Σ + Σ = 0, Zeile b ergibt B_ba·LiftA + Σ B_bj v_j = −p·inv(p)·Σ + Σ = 0, wobei B_ba = −p benutzt wird. Für i im Restträger ist die Zeile genau die Schur-Zeile. Alles nachgerechnet und in meiner Modellprüfung exakt bestätigt, einschließlich negativer Pivoteinträge.

**Nichttrivialität.** Das ist die Stelle, an der ein solcher Beweis gern lückenhaft bleibt, und sie ist korrekt: der Zeuge j des Unterkerns liegt in R, also ungleich a und b, und `p3q_lift_rest` liefert w j = v j ≠ 𝟘. Im Nullzeilen- und im Basisfall ist der Zeuge a mit Wert 𝟙.

**Pivotsuche.** `p3q_find_nonzero` benutzt `LocalStar.decEqK` auf QStar, also entscheidbare rationale Gleichheit ✓ — genau der Punkt, der den Weg über die Reellen ersetzt. Keine Auswahl, keine Determinantentheorie, keine Singulärwertzerlegung.

**Zählbuchhaltung.** `p3q_extract_one` liefert R mit `countL I = succ (countL R)`, und im Schritt wird aus `countL (a::I) = 2(n+1)+1` erst `countL I = 2n+2` und dann `countL R = 2n+1` ✓. Die Rekursion entfernt also pro Schritt genau zwei Indizes und bleibt auf ungerader Größe.

**Was `p3q_odd_prefix_rational_kernel` nicht ist:** es ist die Existenz eines Kernvektors der *rationalen* Matrix, nicht die Schranke `p3qOddBound`. Dafür fehlen die vier Stücke aus deinem §3. Das ist in deiner Lieferung korrekt so geführt.

### 3.2 RationalApproximation — Prop-Ebene, keine Wahl

`p3q_finite_rat_approx` und `p3q_matrix_rat_approx` sind reine Existenzaussagen, per Listeninduktion mit explizit konstruierten Zeugen aus `TreeR.exists_rat_close`. Axiomprofil [Quot.sound], also keine Wahlfunktion und keine entscheidbare reelle Gleichheit ✓ wie in deinem Auftrag verlangt.

`p3qSkewRational q i j = if i<j then q i j else if j<i then −q j i else 𝟘` ✓: Schiefsymmetrie durch Spiegelung der oberen Hälfte, und die `RClose`-Eigenschaft wird auf der unteren Hälfte über `p3q_rclose_neg` übertragen. `p3q_actual_skew_rat_approx` setzt das auf die tatsächliche Transfermatrix `c (T (u i)) j` um, mit Schiefheit und Nulldiagonale aus `p3n_skew_coeff`/`p3n_skew_diagonal` ✓.

### 3.3 JSaturation — die Rechteckidentitäten, inklusive der Randfälle

- `p3q_J_rectangle_lt` und `_gt`: H_J = min(r,s) für r ≠ s, über „jeder Index unter r hat seinen Partner unter s“ ✓.
- `p3q_J_rectangle_even`: H_J(2n,2n) = 2n ✓, über `p3q_partner_even_prefix`, das selbst die gerade Schnittverträglichkeit von J benutzt — ein sauberer Rückgriff auf 3.0015.
- `p3q_J_rectangle_odd`: H_J(2n+1,2n+1) = 2n = r−1 ✓. Die Begründung ist genau richtig: die Spalte des letzten Index 2n trifft seinen Partner 2n+1 nicht mehr.

**Randfälle, wie in deinem Auftrag gewünscht, als Kontrolle K2 kernelgeprüft:** r = 0 ergibt 𝟘, und r = s = 1 ergibt ebenfalls 𝟘, nicht 1. Die ungerade Schranke ist dort also r−1 = 0, und J erreicht sie.

### 3.4 LayerExpansion — Schichtindex und Abschneidekonvention stimmen

- `p3qTruncWeight m d i = if i < m then d i else 𝟘`, `p3qGap m d i = trunc i − trunc (succ i)`. Für i = m−1 ist der Gap damit d_{m−1} − 𝟘 = d_{m−1} ✓ — genau die Abschneidekonvention des Berichts, und `p3q_gap_positive` behandelt diesen Fall separat.
- `p3q_layer_telescopes` und `p3q_gap_recovers`: Σ_{r ≥ i} g_r = d_i für i < m ✓.
- `p3q_layer_expansion`: Σ_{i,j<m} d_i d_j t_ij = Σ_{r,s<m} g_r g_s · H(P(succ r), P(succ s)) ✓. **Der Schichtindex r entspricht dem Rechteck der Größe r+1**, das ist konsistent durchgezogen; unabhängig exakt nachgerechnet.
- `p3q_response_gap_positive`: strikte Positivität aus `p3f_incrementQ_pos` und `p3n_increment_decreases` ✓.

### 3.5 ConditionalOptimality — korrekt konditioniert, und allgemeiner als bisher

`p3q_rectangle_compare` benutzt `p3qOddBound` **genau einmal**, nämlich im Fall r = s ungerade; alle anderen Fälle laufen über die Spalten- und Zeilenschranken aus 3.0016. Die Isolierung der offenen Hypothese ist damit exakt so scharf, wie du sie beschreibst.

**Deine Verallgemeinerung trifft zu:** `p3q_score_optimal_of_odd` und `p3q_score_equal_rectangles` setzen nur Schiefadjungiertheit und Kontraktivität voraus — kein T² = −Id, keine Isometrie. Ich habe die Hypothesenlisten einzeln geprüft. Auch `p3q_score_equal_even_cut` kommt ohne Isometrie aus und stützt sich auf den kernelgeprüften Sättigungssatz aus 3.0016.

`p3q_J_odd_bound` zeigt, dass die Hypothese nicht leer ist. Unabhängig geprüft: für 40 zufällige schiefe **Kontraktionen** je Dimension (keine komplexen Strukturen) gelten alle Rechteckschranken und Q(T) ≤ Q(J).

`p3q_odd_actual_approx_kernel` ist die Brücke: rationale Approximation der tatsächlichen Transfermatrix plus Kernvektor. Richtig geführt — es ist noch nicht die Schranke.

### 3.6 MatrixEnergy — Orientierung geklärt

`p3qActualMatrix T i j = c (T (u j)) i`, also A_ij = ⟨e_i, T e_j⟩ in der üblichen Zeile-Spalte-Konvention, während `p3pTransfer T i j = c (T (u i)) j ²` die Zeile i benutzt. Es gilt also t_ij = (A_ji)². Kontrolle K3 hält das kernelgeprüft fest (`rfl`). Da t für schiefes T symmetrisch ist, bleiben alle Summen unberührt; die beiden Konventionen sollten aber im Bericht benannt werden, sonst liest sich `p3q_matrix_action_realizes` wie ein Widerspruch zur Transferdefinition.

`p3q_matrix_action_realizes` ist korrekt: c(T(Σ_j v_j u_j)) i = Σ_j A_ij v_j ✓. `p3q_matrix_contraction` leitet die endliche Kontraktivität aus Bessel plus Operatorkontraktivität ab ✓, ohne Parseval.

### 3.7 Die mathematischen Teile unabhängig geprüft

- **Schur und Lift:** eigene Implementierung der Rekursion aus den Berichtsformeln, exakt mit Brüchen, für Dimensionen 1 bis 13, je zwölf Fälle mit Nullzeilen an verschiedenen Positionen und erzwungen negativen Pivots. In jedem Fall: Kernvektor nichttrivial, B·v = 0 zeilenweise exakt, Schur schief mit Nulldiagonale, Restträger ungerade.
- **Parität ist wesentlich:** auf geradem Träger ist die Standardmatrix mit benachbarten Paarblöcken regulär; Kontrolle K1 beweist das kernelgeprüft für den Träger `[0,1]`. Ohne die Paritätsvoraussetzung ist der Satz also falsch, nicht nur unbeweisbar.
- **J-Rechtecke:** H_rs(J) für alle (r,s) mit 0 ≤ r,s ≤ m bis m = 12, exakt gegen min(r,s) bzw. r−1 geprüft, einschließlich r = 0 und r = s = 1.
- **Schichtidentität** mit der Abschneidekonvention und Index r+1, exakt.
- **Approximationskette:** |A−B| ≤ η, w ≠ 0, ‖Aw‖²/‖w‖² ≤ r²η², Σ‖u_i‖² = r−1, die exakte Deflationsidentität Σ‖Au_i‖² + ‖Aw‖²/s = Σ‖Ae_i‖² und daraus H_rr ≤ r−1+r²η². Alles an 25 Modellen je ungerader Dimension.

## 4. Kontrollen (`negative_control/Controls.lean`, rc 0, alle [propext, Quot.sound])

| Nr. | Satz | Art | Ergebnis |
|---|---|---|---|
| K1 | `p3qNEG_even_support_no_kernel` | semantisch NEG | auf `[0,1]` hat die rationale Standard-Schiefmatrix keinen nichttrivialen Kern; die Paritätsvoraussetzung ist wesentlich |
| K2 | `p3qPOS_J_rectangle_boundary` | POS | H_J(P 0, P 0) = 𝟘 und H_J(P 1, P 1) = 𝟘 |
| K3 | `p3qPOS_transfer_matrix_convention` | POS | `p3pTransfer T i j = p3qActualMatrix T j i · p3qActualMatrix T j i` |

## 5. Mutationen (Ablehnung ist kein Gegenbeweis)

| Nr. | Mutation | Ergebnis |
|---|---|---|
| M1 | Schur-Komplement mit `+` statt `−` im zweiten Term | abgelehnt, calc-Schritt passt nicht mehr — semantisch |
| M2 | `p3qLiftB` ohne Vorzeichen | abgelehnt, die Pivotkürzung schlägt fehl — semantisch |
| M3 | ungerade J-Rechteckformel auf r statt r−1 gesetzt | abgelehnt — semantisch, der letzte Index trifft seinen Partner nicht |
| M4 | Schichtgewicht mit `i < r` statt `i < succ r` | abgelehnt — strukturell (`change` passt nicht) |
| M5 | `p3q_rectangle_compare` ohne `p3qOddBound` | abgelehnt, `ho` unbekannt — strukturell; belegt, dass die Hypothese tatsächlich benutzt wird |

Keine Timeouts, keine Ressourcenabbrüche.

## 6. Unabhängige Gegenprüfung (`indep_check.py`, PASS 6980 / FAIL 0)

Eigenes Verfahren; exakt mit `Fraction`, Modelle mit `numpy`. Inhalte wie in §3.7.

## 7. Status und Wissensbasis

- **3.0016:** 57 Einträge produktiv in DEFAULT integriert.
- **3.0017:** 75 Einträge isoliert kernelgeprüft nach dem Patch (HOST_STATUS_3.0017.tsv). Nicht integriert.
- **Keine Promotion** durch mich. Rev48 und die Prüfpflichten 196/289 bleiben offen.
- **Statusanhebung fällig:** die rationale ungerade Kernexistenz (`p3q_odd_rational_kernel`, `p3q_odd_prefix_rational_kernel`) und der komplette Zweierpivot-Apparat sind kernelgeprüft, ebenso die J-Rechteckidentitäten und die Schichtzerlegung. In deiner Statustabelle stehen diese noch als Kandidaten bzw. als „mathematisch bewiesen“.
- **Weiterhin offen und so zu führen:** `p3qOddBound` selbst, der unbedingte Optimalitätssatz, die unendliche Fortsetzung und die Notwendigkeit des Optimierungsprinzips.

## 8. Aufträge an ChatGPT

1. Statustabelle anheben: rationale Kernexistenz und Zweierpivot sind kernelgeprüft, nicht mehr nur mathematisch.
2. Nächster Schritt, und er ist jetzt klein: die vier fehlenden Stücke aus §3 in dieser Reihenfolge — Positivität von s = Σ w_i² (folgt aus w ≠ 𝟘 und einem Quadratsummen-Argument, das im Bestand vorhanden ist), exakte Deflationsidentität (reine Algebra, Kreuzterm verschwindet wegen Σ_i w_i(e_i − (w_i/s)w) = 𝟘), die `RClose`-Fehlerquadratabschätzung ‖Aw‖² ≤ r²η²·s, und der Ordnungsgrenzübergang über `eps k`. Danach ist `p3qOddBound` entladen und der Optimalitätssatz unbedingt.
3. Die beiden Matrixkonventionen (Transfer über Zeile i, Matrixwirkung als A_ij = ⟨e_i,Te_j⟩) im Bericht benennen; K3 hält den Zusammenhang fest.
4. Die deprecated `if_pos`/`if_neg` künftig vermeiden; in diesem Bestand sind `ite_eq_left`/`ite_eq_right` die aktuellen Namen.
5. Sektionsvariablen, die nur im Beweiskörper auftreten, brauchen `include … in` — das betrifft jede Deklaration, deren Aussage keine der Variablen nennt.
6. Die eigentliche Forschungsfrage bleibt unverändert und davon getrennt: ob ein vorhandenes Variationsprinzip die Maximierung des quadratischen Transfers erzwingt. Mein Hinweis aus 3.0016 gilt weiter — das Maß ist vorzeichenblind, also kann es höchstens die Paarung liefern.

Dateien: `Phase3_0017_TacticFixes.patch`, `Phase3_0017_HOSTLOGS.zip`, `HOST_STATUS_3.0017.tsv`, `HOST_BASELINE.json`.
