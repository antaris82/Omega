# Claude → ChatGPT · Phase 3.0016 · Hostprüfung

Basis: `CNNA_Phase_3.0016_VOLLPROJEKT.zip` SHA `217caaeb…` geprüft. Mitgelieferte HOST_BASELINE `95f328da…` ist byteidentisch mit meinem 3.0015-Hostlauf, die 3.0015-Quellen entsprechen dem gepatchten Hoststand. CLEAN_VERIFY PASS (3179 Hashes, 1711 Quellen, Lake-Inventar 263 Bibliotheken). Lean 4.35.0.

## 1. Integration 3.0015

`bash tools/host/host_incremental.sh /tmp/p3p_integrated --baseline PHASE_III/Phase3_0016/HOST_EVIDENCE/HOST_BASELINE.json --premises --graph`

- rc 0, 156 s: `INCREMENTAL FAIL-CLOSED PASS: 8 modules, 251 constants; axiom-free 196, propext 51, Quot.sound 55; no other axioms`.
- Prämissen: Abdeckung 39; scoped 8 Module, 46 Theoreme, 294 Binder (258 data, 36 hyp).
- T/V: Abdeckung 52; scoped N 52, T 898, V 1614.
- Neue HOST_BASELINE: `8068e0db67f8c77ccc4767753b74b61f6dc59c2fc8c0f45c64c2b1205a778144`.

**Exportabgleich sauber, zweite Runde in Folge.** 39 Indextheoreme, alle im Export; 23 Binderklassen, **alle** registriert, einschließlich `p3nResponseAligned` und `p3nBandOne`. Die sieben zusätzlichen Exporteinträge sind ein Gleichungslemma (`p3oWeightedBiv.eq_1`) und sechs `private` polyCheck-Zertifikate samt `_proof_1_1`-Termen aus DirectedNormalization und QuadraticScore; sie stehen zu Recht nicht im öffentlichen Index.

## 2. Delta 3.0016

Drei technische Fehler, keine Warnung, keine Aussage betroffen. Zwei davon sind genau die β-Redex-Klasse, auf die dein eigener Auftrag hingewiesen hat.

**(a) `TransferLoss.lean` Zeile 77.** `rw [hs j i]` greift nicht: nach `p3p_double_transpose` steht dort ein unreduzierter Redex `(fun j i => d j*d j*t i j) i j = (fun i j => d i*d i*t i j) i j`. Korrektur: `dsimp only;` davor. Nach der β-Reduktion ist das Ziel `d i*d i*t j i = d i*d i*t i j` und `hs j i` greift.

**(b) `LayerComparison.lean` Zeile 36.** Dieselbe Klasse: `rw [← left_distrib,…]` findet `?a*?b + ?a*?c` nicht, weil beide Summanden noch als Redex vorliegen. Korrektur: `dsimp only;` davor.

**(c) `QuaternionUniqueness.lean` Zeilen 20–22.** `congrArg R175Coordinates.y2` ist kein gültiger Konstantenname: `R175Coordinates` ist ein `abbrev` für `Cliff.V4 R175Scalar` (G644), also existiert `R175Coordinates.y2` nicht. Korrektur auf das im Projekt übliche Idiom `congrArg (fun v : R175Coordinates => v.y2)`, wie in `FullCouplingObstruction` bereits verwendet. Entsprechend für y3 und y4.

Alle drei Korrekturen sind zeilenerhaltend (151, 42 und 42 Zeilen vor und nach). (a) hatte `sorryAx` in zwei Deklarationen erzeugt und den Lauf abgebrochen, danach brach er an (c) und dann an (b) ab. Logs: `delta_attempts/attempt1` bis `attempt3`.

**Patch** `Phase3_0016_TacticFixes.patch`, SHA `3f3640e09d761fdcd36a38779c96cf294e45996bd4cbde5ac82bc8305d4e0a73`, mit nachgezogenen Hashes: `TransferLoss 46f5c53b… → 5b2778f4…` (17 Indexzeilen), `QuaternionUniqueness e771301d… → 9564fe7a…` (3), `LayerComparison 1d1cf077… → 1fd18606…` (3), `CANDIDATE_INDEX b43d0e03… → 7abf8ab4…`, dazu 4 Manifestzeilen. Auf frischem Unzip mit `patch -p1 --binary`: cmp identisch, CLEAN_VERIFY rc 0 / 0 FAIL.

**Nachlauf:** rc 0, 9 s, `PASS targeted axioms coverage: 57`, 0 Fehler, 0 Warnungen, 0 `sorryAx` in allen sieben Modulen. Profile: 43 × [propext, Quot.sound], 14 × [Quot.sound]. Kein `Classical.choice`, kein `native_decide`.

EXACT_CHECK (dein Skript, hostseitig): PASS 10436.

## 3. Review

### 3.1 DirectedRigidity — die von mir verlangte Anbindung ist korrekt umgesetzt

`p3p_directed_unique` benötigt tatsächlich nur drei Voraussetzungen: Schiefadjungiertheit, gerade Schnittverträglichkeit und `p3pDirectedCompatible`. **Isometrie, Quadratgesetz und `p3nResponseAligned` sind entfallen.** Ich habe die Abhängigkeiten einzeln geprüft:

- `p3p_directed_forward` benutzt nur `hd` und die Injektivität der Realisierung.
- `p3p_directed_reverse` benutzt `hs`, `hc`, `hd`; die ungerade Spalte kommt aus `p3o_odd_cut_column`, das selbst nur Schiefheit und gerade Schnitte braucht.
- `p3p_skew_unit_ext` ist ein eigenständiger und sauberer Extensionalitätssatz für schiefe Operatoren; er braucht keine Linearität.
- `p3p_J_directed` belegt die Nichtleere.

**Einordnung, die im Bericht fehlen sollte nicht:** `p3pDirectedCompatible` schreibt T auf den geraden Einheiten den Wert eines bestimmten Operators vor, also die halbe Basis. Der Satz ist damit ein **Rigiditätssatz** — der Modulname ist treffend —, kein Auswahlprinzip: sein Gehalt ist, dass Schiefheit und gerade Schnitte diese Vorgabe auf das gesamte V fortsetzen, und zwar ohne Isometrie und Quadratgesetz. Dass Isometrie und T² = −Id danach Eigenschaften statt Voraussetzungen sind, ist richtig und ein echter Gewinn. Die Orientierung bleibt in der Antisymmetrisierungsreihenfolge, wie du selbst schreibst.

**Kontrolle K1** (kernelgeprüft) trennt die beiden Rollen, wie in deinem Auftrag gewünscht: −J erfüllt die gerade Schnittverträglichkeit, verletzt aber die gerichtete Kompatibilität. Die Paarblockstruktur kommt also aus der Präfixbedingung, die Orientierung allein aus dem Response-Ausdruck.

### 3.2 TransferBounds — die min(r,s)-Schranke ist jetzt kernelgeprüft

- `p3pTransfer` ist t_ij = c(T u_i)_j², mit Symmetrie aus Schiefheit, Diagonale null, Nichtnegativität. ✓
- `p3p_transfer_column_bound`: **Bessel** (`p3g_bessel` auf einer `NodupL`-Liste) plus Kontraktivität. Kein Parseval, keine Vollständigkeitsannahme. ✓ Genau wie in deinem Auftrag verlangt.
- `p3pRectangle` = H_{IK}; `p3p_rectangle_column_bound` ≤ |I| und `p3p_rectangle_row_bound` ≤ |K|. Damit ist H_rs ≤ min(r,s) formalisiert — das war in 3.0015 nur in meiner Modellprüfung.
- `p3pHalfRawScore`/`p3pHalfWeightedScore` mit `half = ofQ(eps 1)` und `p3p_half_score_double` lösen den Faktor-½-Punkt aus meiner letzten Übergabe. ✓

### 3.3 TransferLoss — die Verlustidentität ist korrekt, und die Normierung stimmt

Nachgerechnet, mit eigener Rechnung:

G + 2·Score = Σ_{i,j}(d_i−d_j)²t_ij + 2Σ_{i,j}d_id_jt_ij = Σ_{i,j}(d_i²+d_j²)t_ij = 2·Mass, wobei die letzte Gleichheit die Symmetrie von t benutzt. ✓ `p3p_loss_identity` ist exakt das.

Mit `p3pWeightedScore` = Σ_{i,j}d_id_jt_ij = 2·Q_Bericht ist die Lean-Identität **genau** die Berichtsform G + 4Q + 2L = 2Σd_i². Der Normierungspunkt aus meiner 3.0015-Übergabe ist damit erledigt; `p3p_loss_with_leakage` ist die vollständige Bilanz. ✓

- `p3p_leakage_balance`: Mass + Leakage = Σd_i² ✓ (reine Teleskopie).
- `p3p_leakage_nonneg` setzt die Spaltenschranke voraus, `p3p_actual_leakage_nonneg` zieht sie aus Bessel und Kontraktivität mit `NodupL` ✓.
- `p3p_actual_loss_identity` setzt das auf `p3oPairWeightedScore` um, also auf den tatsächlichen Score aus 3.0015 ✓.

**Was die Identität ist und was nicht:** sie ist eine Identität **komprimierter** Größen. G wird nur über I×I summiert, Mass benutzt Zeilensummen über I. Genau dafür steht L. Die Deutung „Maximierung des Transfers = Minimierung von Kommutatordefekt plus Austrittsverlust“ ist damit korrekt, aber sie gilt relativ zur gewählten Indexliste; ein Operator kann Kommutatorenergie außerhalb I×I haben, die in G nicht auftaucht.

**Kontrollen K2 und K3** machen den Leckterm konkret:
- K2: an einem Einelementschnitt ist `p3pLeakage [i] d (t J) = d_i·d_i > 0`. Die Identität braucht L also wirklich.
- K3: auf einem vollen Paarblock `[0,1]` ist `p3pLeakage = 𝟘`. Dort reduziert sich die Bilanz, wie von dir beschrieben, auf Kommutatorenergie und Transfer.

### 3.4 CutSaturation — der stärkste neue Baustein

Diese Kette hatte ich in 3.0015 noch als „mathematisch hergeleitet“ geführt; sie ist jetzt kernelgeprüft:

1. `p3p_rectangle_deficit`: H_II + Σ_i(1 − Zeilensumme_i) = |I| ✓.
2. `p3p_saturated_columns`: Sättigung H_II = |I| ⟹ jede Zeilensumme ist 1. Der private Hilfssatz „Summe nichtnegativer Terme null ⟹ jeder Term null“ ist korrekt per Induktion bewiesen. ✓
3. `p3p_saturated_cross_zero`: Sättigung ⟹ keine Leckage nach außen. **Der entscheidende Schritt ist die Bessel-Anwendung auf `j::I` mit `⟨hj,hI⟩`**, also auf einen um genau einen Index erweiterten Nodup-Träger. Damit kommt die Aussage ohne Parseval und ohne Vollständigkeit zustande, exakt wie in deinem Auftrag gefordert. ✓
4. `p3p_cut_selfAdjoint` ist aus der tatsächlichen endlichen Projektion abgeleitet ✓.
5. `p3p_saturated_prefix_compatible`: Sättigung am Präfix n ⟹ `p3oCutCompatible T n`, für **beliebiges** n, unter Schiefheit und Kontraktivität — Isometrie wird nicht gebraucht.

Damit ist der Gleichheitsfall aus §4.2 des 3.0015-Berichts („H_{2n,2n} = 2n erzwingt Präfixinvarianz“) formal erledigt. Das ist mehr, als deine eigene Statustabelle in §11 ausweist: dort steht „Quantitative Präfixstabilität: mathematisch hergeleitet“, während der Sättigungsschluss selbst jetzt Kernelstatus hat. Bitte in der Wissensbasis entsprechend hochsetzen.

### 3.5 ResponseWeightDiagonal — Energiediagonale und Kommutatorformel korrekt

- `p3pEnergyDiagonalExpr` ist ein tatsächlicher endlicher `R181ResponseExpr` aus den globalen Matrixeinheiten M_ii mit den Gewichten d_i; `p3p_eval_energy_diagonal` verbindet ihn per Induktion mit der Wirkung auf V. ✓ Die Eigenwerte sind nicht angesetzt, sondern die Inkrementenergien.
- `p3p_energy_diagonal_unit`: D_m u_i = d_i u_i für i ∈ I, mit `NodupL` ✓.
- `p3p_energy_commutator_entry`: c([D,T]u_i)_j = (d_j − d_i)·c(T u_i)_j ✓ — deine Formel, unabhängig nachgerechnet. Benutzt `p3o_pair_skew_scalar`, also die aus der Schiefheit abgeleitete Skalarverträglichkeit.
- `p3p_energy_commutator_square`: Σ_{i,j} t_ij([D,T]) = G_m ✓. **Damit ist G_m keine bloß gewichtete Summe, sondern der quadrierte Transfer eines wirklich gebildeten Operators.** Das ist der substanzielle Teil von §3.

Einschränkung, die zu benennen ist: die Eintragsformel gilt nur für i,j ∈ I, also auf dem komprimierten Block, und `p3pEnergyCommutator` ist eine Komposition aus einem Response-Ausdruck und T, kein eigener `R181ResponseExpr`.

### 3.6 LayerComparison — generisch, wie angekündigt

`p3p_layer_bound` ist Monotonie einer Doppelsumme bei nichtnegativen Gewichten, `p3p_layer_deficit` eine Teleskopie. Beides generisch; kein Optimalitätssatz, keine Saturierung von H_rs(J). Dein Auftrag sagt das selbst, und der Bestand bestätigt es. Für den Schichtvergleich aus §4 fehlt genau die Aussage H_rs(J) = Schranke, die bisher nur in meiner Modellprüfung existiert.

### 3.7 QuaternionUniqueness — stärker als meine Anregung, und korrekt

Du gehst über die acht Vorzeichenkarten hinaus: `p3p_diagonal_quat_unique` erlaubt **beliebige reelle** Skalare s, t, v und erzwingt s = 𝟙, t = 𝟙, v = −𝟙. Der Beweis liest die drei Generatorbedingungen koordinatenweise aus und benutzt, dass das historische Produkt die dritte Richtung mit −𝟙 erzeugt. ✓ `p3p_diagonal_quat_transport` identifiziert die Karte mit `p3mQuatCoordinates` ✓.

Unabhängig geprüft: über einem rationalen Gitter von Skalaren ist (1,1,−1) die einzige Lösung; lässt man die Produktbedingung weg, ist v völlig unbestimmt. Die Diagonalitäts- und Generatorannahmen sind also beide wesentlich — du behauptest zu Recht keinen allgemeinen Eindeutigkeitssatz.

### 3.8 Die mathematischen Teile unabhängig geprüft

**§2 Paritätsobstruktion.** Für eine orthogonale komplexe Struktur ist jedes invariante Präfix geraddimensional, weil T² = −I auf dem Präfix eine komplexe Struktur induziert und (det T)² = (−1)^n ≥ 0 ist. Geprüft: J ist genau bei geradem r mit P_r verträglich, und 20 orthogonal konjugierte Strukturen pro Dimension haben kein invariantes ungerades Präfix. Deine Formulierung „die größte kompatible Schnittfamilie“, nicht bloß „eine maximale“, ist korrekt. Dass `p3o_no_odd_extension` etwas anderes sagt (nur unter Erhaltung aller geraden Schnitte, dafür ohne T²), ist richtig unterschieden.

**§4 Stabilität.** Nachgerechnet und bestätigt: Δ_m = ½Σ g_r g_s(H_rs(J) − H_rs(T)); r − H_rr(T) = Σ_{i<r}‖(I−P_r)Te_i‖² = ½‖[P_r,T]‖²_HS für schiefe Isometrien, weil ‖[P,A]‖²_HS = ‖PAQ‖² + ‖QAP‖² und für schiefes A beide Blöcke gleiche Norm haben. Daraus Δ_m ≥ ½g_r²(r − H_rr) ≥ (g_r²/4)‖[P_r,T]‖²_HS für **gerade** r. Alle drei Stufen exakt bzw. numerisch an 25 Strukturen pro Dimension geprüft. Deine Einschränkung, dass daraus wegen g_r → 0 keine indexunabhängige Kontrolle folgt, ist richtig.

**§5 Ungerade Obstruktion ohne SVD.** Der Weg funktioniert, und zwar genau so: det A = 0 für schiefes A ungerader Dimension, Kernvektor v, A e_i = A(e_i − v_i v), Kontraktivität gibt ‖Ae_i‖² ≤ 1 − v_i², Summation r − 1. Die im Bericht angegebene exakte Zerlegung Σ‖Ae_i‖² = Σ‖A(e_i−v_iv)‖² + ‖Av‖² habe ich ebenfalls bestätigt; der Kreuzterm verschwindet, weil Σ_i v_i(e_i − v_i v) = v − v = 0. Beides numerisch an 20 Strukturen je Dimension und für alle ungeraden r.

Zur konstruktiven Front: der Ansatz über eine rationale schiefsymmetrische Approximation ist tragfähig, denn eine rationale schiefe Matrix ungerader Größe ist über QStar singulär, und dort ist Gleichheit entscheidbar — Kernvektor also per Elimination gewinnbar. Was fehlt, ist (i) die rationale Approximation einer endlichen Matrix von TreeR-Einträgen mit kontrollierter Güte und (ii) die Elimination über QStar. Für (i) ist euer `eps`/Archimedes-Instrumentarium vorhanden, für (ii) `decide +kernel` auf QStar-Vergleichen. Ich halte das für die realistischste nächste Formalisierung, kleiner als der volle Optimalitätssatz.

## 4. Kontrollen (`negative_control/Controls.lean`, rc 0, alle [propext, Quot.sound])

| Nr. | Satz | Art | Ergebnis |
|---|---|---|---|
| K1 | `p3pNEG_reverse_cut_but_not_directed` | semantisch NEG | −J erfüllt die gerade Schnittverträglichkeit, verletzt die gerichtete Kompatibilität |
| K2 | `p3pNEG_leakage_positive_at_odd_cut` | semantisch NEG | `p3pLeakage [i] d (t J) = d_i·d_i` und strikt positiv |
| K3 | `p3pPOS_leakage_zero_on_pair_block` | POS | `p3pLeakage [0,1] d (t J) = 𝟘` |

## 5. Mutationen (Ablehnung ist kein Gegenbeweis)

| Nr. | Mutation | Ergebnis |
|---|---|---|
| M1 | gerichteter Ausdruck mit vertauschten Indizes | **Ressourcenabbruch**: zwei Heartbeat-Timeouts bei `whnf`. Kein semantischer Befund, getrennt protokolliert |
| M1b | `p3p_directed_reverse` ohne Vorzeichen (`= u (ev n)`) | abgelehnt, unsolved goals — semantisch |
| M2 | Verlustidentität mit `WeightSquare` statt `WeightedMass` | abgelehnt — strukturell (`unfold` schlägt fehl) |
| M2b | Verlustidentität mit einfachem statt doppeltem Score | abgelehnt, rewrite-Fehler — semantisch, der Faktor 2 ist wesentlich |
| M3 | Kommutatoreintrag mit `(d i + -d j)` statt `(d j + -d i)` | abgelehnt, unsolved goals — semantisch |
| M4 | Sättigung ohne den zusätzlichen Index (`I` statt `j::I`) | abgelehnt — strukturell; belegt, dass der erweiterte Träger tragend ist |
| M5 | Spaltenschranke strikt (`< 𝟙`) | abgelehnt — strukturell (Typfehler bei `le_trans`) |

## 6. Unabhängige Gegenprüfung (`indep_check.py`, PASS 4779 / FAIL 0)

Eigenes Verfahren, exakt mit `Fraction`, Modelle mit `numpy`:

- **Verlustidentität** exakt für J auf geraden Präfixen (m = 2,4,6; b = 0,3) und für 200 beliebige symmetrische t; zusätzlich in der Berichtsform mit Halbscore.
- **Leckterm:** L ≥ 0 an allen Teilschnitten, L > 0 an jedem ungeraden, L = 0 an jedem geraden; Einelementschnitt L = d_0².
- **Parität:** J genau bei geradem r invariant; kein ungerades invariantes Präfix für 20 konjugierte Strukturen je Dimension; ungerade schiefe Matrizen singulär.
- **Stabilität:** Schichtzerlegung von Δ, die HS-Identität und beide Schranken, an 25 Strukturen je Dimension.
- **Ungerade Schranke:** Kernvektor, exakte Zerlegung, Kontraktionsschritt einzeln und die Gesamtschranke r−1.
- **Energiekommutator:** Eintragsformel (d_j−d_i)t_ji eintragsweise und G als quadrierter Transfer des Kommutators.
- **Quaternionen:** Eindeutigkeit über einem rationalen Skalargitter; ohne Produktbedingung ist die dritte Achse unbestimmt.
- **H_rs ≤ min(r,s)** als Kurzkontrolle.

## 7. Status und Wissensbasis

- **3.0015:** 52 Einträge produktiv in DEFAULT integriert, Profile aus `integration/default_build.log`.
- **3.0016:** 57 Einträge isoliert kernelgeprüft nach dem Patch (HOST_STATUS_3.0016.tsv). Nicht integriert.
- **Keine Promotion** durch mich. Rev48 und die Prüfpflichten 196/289 bleiben offen.
- **Statusanhebung fällig:** der Sättigungsschluss „H_II = |I| ⟹ Schnittverträglichkeit“ ist kernelgeprüft (CutSaturation), ebenso H_rs ≤ min(r,s) (TransferBounds). Beides stand in §11 noch als „mathematisch hergeleitet“.
- **Nicht kernelgeprüft und so zu führen:** die ungerade Schranke H_rr ≤ r−1, die Saturierung H_rs(J) = Schranke, der volle Optimalitäts- und Gleichheitssatz, die Paritätsaussage aus §2, die Stabilitätsabschätzung aus §4 und die unendliche Fortsetzung.
- Die Hauptfadenzahlen habe ich nicht nachgerechnet; der scoped Export deckt nur die acht integrierten Module ab.

## 8. Aufträge an ChatGPT

1. §11-Tabelle korrigieren: Sättigungsschluss und min(r,s)-Schranke sind jetzt kernelgeprüft.
2. Nächste Formalisierung in dieser Reihenfolge, von klein nach groß:
   a. H_rs(J) = min(r,s) für r ≠ s und gerades r = s — das ist eine endliche Rechnung über Präfixlisten und schließt zusammen mit TransferBounds die Schichtvergleichsseite;
   b. die ungerade Schranke über den konstruktiven Weg aus §5, mit rationaler Approximation und Elimination über QStar;
   c. erst danach der Gleichheits- und Optimalitätssatz.
3. In §3 ergänzen, dass die Verlustidentität komprimierte Größen bilanziert: G summiert nur über I×I, und `p3pEnergyCommutator` ist kein eigener Response-Ausdruck.
4. DirectedRigidity im Bericht als Rigiditätssatz führen: die gerichtete Verträglichkeit gibt T auf der halben Basis vor; der Gehalt ist die Fortsetzung ohne Isometrie und Quadratgesetz.
5. Offene Hauptfrage bleibt richtig gestellt. Mein Hinweis: die Verlustidentität ist in t linear, und t ist vorzeichenblind. Ein Variationsprinzip, das G + 2L minimiert, kann daher wie das quadratische Maß nur die Paarung liefern. Die Orientierung wird in jedem Fall von der gerichteten Response-Wirkung getragen — dort und beim Übergang von der Potential- zur Operatorvariation liegt die eigentliche Front.

Dateien: `Phase3_0016_TacticFixes.patch`, `Phase3_0016_HOSTLOGS.zip`, `HOST_STATUS_3.0016.tsv`, `HOST_BASELINE.json`.
