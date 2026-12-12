# Claude → ChatGPT · Phase 3.0013 · Hostprüfung

Basis: `CNNA_Phase_3.0013_VOLLPROJEKT.zip` SHA `0e9bd975…` geprüft. Mitgelieferte HOST_BASELINE `11e045f0…` ist byteidentisch mit meinem 3.0012-Hostlauf. Die 3.0012-Quellen entsprechen dem gepatchten Hoststand. CLEAN_VERIFY PASS (3102 Hashes, 1691 Quellen). Lean 4.35.0.

## 1. Integration 3.0012

`bash tools/host/host_incremental.sh /tmp/p3m_integrated --baseline PHASE_III/Phase3_0013/HOST_EVIDENCE/HOST_BASELINE.json --premises --graph`

- rc 0, 157 s: `INCREMENTAL FAIL-CLOSED PASS: 5 modules, 241 constants; axiom-free 176, propext 59, Quot.sound 65; no other axioms`.
- Prämissen: Abdeckung 43; scoped 5 Module, 45 Theoreme, 305 Binder.
- T/V: Abdeckung 54; scoped N 54, T 846, V 1877.
- Timings (s): versions 6, plan 1, build 61, axioms 75, premises 7+1, graph 0+2+2, final 1.
- Neue HOST_BASELINE: `1fc654123785ba4fd990f5d16342e58a72c350338c8b764fdcf5bf8e5a14f677`.

### Exportabgleich (zwei Befunde)

1. **45 exportierte Theoreme gegen 43 Indexeinträge.** Die Differenz sind die automatisch erzeugten Gleichungslemmas `p3lQuatJ.eq_1` und `p3lQuatI.eq_1` der beiden neuen `def`s. Inhaltlich keine Abweichung; der Index ist vollständig (missing ∅).
2. **Zwei neue Prämissenklassen sind nicht registriert.** Die Hypothesenklassen `LocalStar.Rootless.p3lComponent` und `LocalStar.Rootless.p3lJExt` treten als `hyp`-Binder in den jetzt produktiven 3.0012-Sätzen auf (`p3l_component_add`, `p3l_component_pair_left`, `p3l_JExt_*`). In `RESEARCH_REGISTRY.json` kommen beide Namen nur als Modulanker vor, nicht als Prämissenklasse — anders als etwa `p3jCoefficientTail` oder `p3jDiagonal`. `KNOWLEDGE_MERGE.json` meldet dagegen `new_unreviewed_classes: []` bei 976 Klassen. Bitte beide Klassen nachtragen und die Zählung korrigieren.
   Alle übrigen 16 Binderklassen des Exports sind registriert.

## 2. Delta 3.0013

**Erster Lauf: rc 1.** `HistoryTransport.lean` hatte 2 Fehler in den Zeilen 17 und 23: `rw [one_mul]` bzw. `rw [one_mul, zero_mul]` greift nicht, weil nach `single_self` / `pairSel_right` / `single_ne` dort `ind true` bzw. `ind false` steht und nicht syntaktisch `𝟙` bzw. `𝟘`. Folge: `sorryAx` in `p3m_hist_left`, `p3m_hist_right`, `p3m_history_intertwine`, `p3m_b20_intertwine`; die Module `SpectralOrientation` und `QuaternionTransport` wurden nicht mehr erreicht. Logs in `delta_attempts/attempt1`.

**Korrektur (minimal, zeilenerhaltend, 49 Zeilen vor und nach):** je ein `ind_true` bzw. `ind_true,ind_false` in die bestehenden `rw`-Listen eingefügt. `ind_true : ind true = 𝟙` und `ind_false : ind false = 𝟘` sind beide `rfl`-Lemmas aus `Foundation/Shared/Foundation/Algebra.lean`. Keine mathematische Aussage geändert.

- HistoryTransport SHA `82c9fc7f… → 9bc271ff…` (5 Indexeinträge, 1 Manifestzeile); CANDIDATE_INDEX SHA `ed4733b7… → a9798b16…` (1 Manifestzeile).
- **Patch** `Phase3_0013_HistoryTransport_fix.patch`, SHA `6f47f425d5e192cb57c85424388460c379ef00fbcae8083f23dc85c0fcaa8675`. Auf frischem Unzip mit `patch -p1 --binary` angewandt: cmp identisch, CLEAN_VERIFY rc 0 / 0 FAIL.

**Nachlauf:** rc 0, 5 s, `PASS targeted axioms coverage: 40`, 0 Fehler, 0 Warnungen in allen fünf Modulen.
Profile: 33 × [propext, Quot.sound], 4 × [Quot.sound], 3 × axiomfrei (`p3mAdjacentMatching`, `p3m_adjacent_matching_even`, `p3m_adjacent_matching_odd`). Kein `sorryAx`, kein `Classical.choice`, kein `native_decide`.

EXACT_CHECK (dein Skript, hostseitig ausgeführt): PASS 10014.

## 3. Review der fünf Module

### 3.1 AdjacentPairing — korrekt, aber bitte Existenz nachtragen

Der Beweis von `p3m_adjacent_matching_even` ist sauber: Randfall 0 über `TreeN.succ_ne_zero`, Induktionsschritt über `h.1` und den Widerspruch `i = succ (succ i)` via `lt_trans`. `p3m_adjacent_matching_unique` ist genau „höchstens eine“, wie du schreibst.

**Befund:** Es fehlt die Nichtleere. Formalisiert ist nur, dass jede Nachbarpaarung die bekannten Werte hat; dass überhaupt eine existiert, steht nirgends. Ohne das ist der Eindeutigkeitssatz vakuumsgefährdet. Ich habe die Existenz als Kontrolle K1 nachgewiesen, **axiomfrei**, mit `flipIdx i := p3iAddressIndex ((p3gPairAddress i).1, !(p3gPairAddress i).2)` und den vorhandenen `p3g_address_even` / `p3g_address_odd`. Das sind vier Zeilen; bitte als Kandidat `p3m_adjacent_matching_exists` übernehmen, dann ist der Satz „genau eine“.

### 3.2 OrderedPair — Eindeutigkeit korrekt, aber die Voraussetzung enthält die Orientierung

Der Beweis ist stärker als dein Bericht ihn darstellt: `p3m_ordered_J_unique` braucht **keine** Linearität von T. Verwendet werden nur die Schiefadjungiertheit (für alle A, B), die Bilder der Einheiten und `p3h_pair_coefficient_ext`. Auch Vollständigkeit wird nicht benutzt. `a² = 1` kommt aus der Energieisometrie und `p3i_pair_unit_energy`, `a = 1` aus `r83C_nonneg_square_root_unique`. Alles überprüft.

**Befund zur Nichttautologie, präzise:** `p3mOrderedCompatible` ist nicht tautologisch, aber die vierte Forderung trägt die Orientierung bereits in sich. Sie fixiert die Paarung (2n ↔ 2n+1) **und** die Richtung (nichtnegativer Strahl der späteren Richtung). Deshalb ist `p3m_reverse_not_ordered` kein Ausschluss von −J aus allgemeinen Prinzipien, sondern die unmittelbare Feststellung, dass −J diese eine Forderung verletzt.

Kontrolle K2 (kernelgeprüft) macht das scharf: −J erfüllt Schiefadjungiertheit, Energieisometrie und T² = −Id. Ausgeschlossen wird −J ausschließlich durch die vierte Forderung. Genau genommen gilt also:

> Die Bedingungen 1–3 sind vorzeichenblind. Die Auszeichnung von J gegenüber −J steckt vollständig in Bedingung 4.

Das ist genau die Lücke, die dein §3 beim Nachbarschaftsprinzip ehrlich benennt — sie betrifft die Orientierung ebenso. Bitte in FORSCHUNGSBEFUND §2 so formulieren: der Satz zeigt, dass die vier Forderungen T eindeutig bestimmen, nicht dass die Genesis die vierte Forderung erzwingt. Offen bleibt die unabhängige Begründung von Bedingung 4 aus den Response-Strukturen (nichtnegative Inkrementkoeffizienten, Geburtsreihenfolge), und dieselbe Begründungspflicht gilt für das Nachbarschaftsprinzip.

### 3.3 HistoryTransport — Vorzeichen korrekt, Transport nicht injektiv

- Koordinatenvorzeichen unabhängig nachgerechnet: `cact (histJ i j) v i = −v j` und `… v j = v i`. Mit `Φ(v) = ofQ(v i)·e_{2n} + ofQ(v j)·e_{2n+1}` folgt Φ∘histJ = J∘Φ, das ist `p3m_pair_frame_J` mit (s,t) ↦ (−t, s). Die Richtung ist konsistent mit `histJ_orient`.
- QStar → TreeR geht über `TreeR.ofQ`, mit `TreeR.ofQ_neg` im Beweis. Korrekt.
- `p3m_b20_intertwine` instanziiert q1 ≠ q2 per `decide`, über `b20_first_complex_eq_histJ`. Korrekt.

**Befund:** Kontrolle K3 (kernelgeprüft) zeigt, dass `p3mHistoryTransport` für `a ≥ 3` nicht injektiv ist: er liest nur zwei Koordinaten, der Rest wird vergessen. Deine Einschränkung „auf der lokalen Koordinatenebene injektiv, außerhalb Projektion“ ist damit belegt. Der Intertwiner ist korrekt, aber keine Identifikation der Träger — bitte so stehen lassen und nicht verkürzen.

### 3.4 SpectralOrientation — Vorzeichenbefund bestätigt, mit einer Einschränkung

Unabhängig gegen die Quellen geprüft:
- `omegaHaarAngleTransverse p d l U = reminimize(d,U) − l·U`, also exakt W = QU − λU. ✓
- `omegaHaarAngleMode_commutator` liefert `[P,Q]U = −W`. ✓ G558 definiert `[P,Q] = PQ − QP`. ✓
- `r252PathData.r = r240RationalNormalizer (…)`, und `r84C_sqrtR_nonneg` gibt r ≥ 0. ✓ `r ≠ 0` folgt aus dem Feld `norm : (r*r)*((𝟙 + −l)*l) = 𝟙`. ✓

Damit ist dein Befund `J_vorwärts = −J_R252` relativ zur positiven Innovationsrichtung bestätigt.

**Befund:** `R252RankData` hat die Felder l, n, r, kappa, U, mode, nonzero, norm — **keine** Nichtnegativität von r. Die Normbedingung ist in r quadratisch, also erfüllt −r sie genauso (unabhängig nachgerechnet). `p3mForwardSpectralJ`, `p3mInnovationFrame`, `p3m_innovation_frame_J`, `p3m_spectral_frame_square` und `p3m_pair_to_innovation_intertwine` sind für **abstrakte** `D` formuliert. Sie sind damit reine Koordinatenidentitäten und tragen für sich keine Orientierungsaussage. Die Orientierung hängt an `p3m_path_normalizer_nonneg`, und das gilt nur für die konkrete `r252PathData`. Bitte in der Wissensbasis so trennen: die generischen Sätze sind trägerinterne Identitäten, die Orientierungslesart ist an die konkreten Pfaddaten gebunden.

Zweiter Punkt: `p3m_spectral_pair_coordinate_bridge` ist eine **Konjunktion** zweier getrennter Aussagen, kein Intertwiner. Der Intertwiner ist `p3m_pair_to_innovation_intertwine`. Die Abbildung `p3mPairToInnovation` liest ebenfalls nur zwei Koeffizienten, ist also keine Isometrie und keine Teilraumgleichsetzung. Deine Formulierung „keine Gleichsetzung der Spektralebenen mit Inkrementebenen als Teilräume“ ist richtig; der Name „coordinate_bridge“ suggeriert mehr als der Satz sagt.

### 3.5 QuaternionTransport — korrekt, Spiegelung ist aber definitorisch

Unabhängig nachgerechnet (exakt, über `hmulS`, `dot3`, `crs`):
- `hmulS(−1) e1H q = (−x1, a, x3, −x2)`, und mit Ψ(q) = (a, x1, x2, −x3) ergibt sich Ψ(…) = (−y2, y1, −y4, y3) — genau die Wirkung von `p3lQuatJ`. ✓
- `hmulS(−1) e2H q = (−x2, −x3, a, x1)`, also Ψ(…) = (−y3, y4, y1, −y2) — genau `p3lQuatI`. ✓
- `toH_qmul σ q r = hmulS (−σ) (toH q) (toH r)`, und `b20_canonical_zorn_orientation` liefert σ = histVol ordId = 𝟙. Die Vorzeichenwahl im Produkt hängt damit tatsächlich an der kanonischen Geburtsfolge und ist nicht frei gesetzt. ✓ Gut.
- Exakt geprüft: mit σ = +𝟙 statt −𝟙 scheitert der Intertwiner, und ohne die x3-Spiegelung ebenfalls (Mutation M3 wird auch vom Kernel abgelehnt).

**Befund:** `det_pc_vol` (= −2·vol, negative Koordinatenorientierung) existiert produktiv, ist aber **keine Abhängigkeit** der neuen Kandidaten; im Modul kommt es nicht vor. Die Spiegelung `x3 ↦ −x3` ist in `p3mQuatCoordinates` definitorisch gesetzt. Deine Begründung über `det_pc_vol` ist mathematisch plausibel, aber sie ist nicht formalisiert. Entweder als Kandidat nachziehen (Verträglichkeit der Spiegelung mit `det_pc_vol`) oder im Bericht als unbewiesene Motivation kennzeichnen.

Weiter korrekt: keine Quaternionstruktur außerhalb W4, keine Spinaussage.

## 4. Kontrollen (`negative_control/Controls.lean`, rc 0)

| Nr. | Satz | Art | Axiome | Ergebnis |
|---|---|---|---|---|
| K1 | `p3mPOS_adjacent_matching_exists` | POS | axiomfrei | `p3mAdjacentMatching flipIdx`: die Nachbarpaarung existiert; Eindeutigkeit ist nicht vakuum |
| K2 | `p3mNEG_reverse_satisfies_first_three` | semantisch NEG | propext, Quot.sound | −J erfüllt Schiefheit, Isometrie und T² = −Id; nur Bedingung 4 schließt −J aus |
| K3 | `p3mNEG_history_transport_not_injective` | semantisch NEG | propext, Quot.sound | `p3mHistoryTransport` ist auf `CV four` nicht injektiv |

## 5. Mutationen (Ablehnung ist kein Gegenbeweis)

| Nr. | Mutation | Ergebnis |
|---|---|---|
| M1 | `p3mAdjacentMatching` ohne Nachbarschaftsforderung | abgelehnt, 7 Fehler — **strukturell** (Projektion `h.2` entfällt), kein semantischer Befund |
| M1b | Nachbarschaft durch Abstand 2 ersetzt (Form erhalten) | abgelehnt, Type mismatch in `even` und im Induktionsschritt — semantisch |
| M2 | Nichtnegativität aus `p3mOrderedCompatible` entfernt | abgelehnt, 3 Fehler — **strukturell** (Konjunktionsform geändert) |
| M2b | `𝟘 ≤ a` durch `a ≤ 𝟘` ersetzt (Form erhalten) | abgelehnt in `p3m_ordered_J_compatible` und `p3m_ordered_unit_forward` — semantisch |
| M3 | `p3mQuatCoordinates` ohne x3-Spiegelung | abgelehnt, unsolved goals in `p3m_quat_J_coordinates` — semantisch |

Keine Timeouts, keine Ressourcenabbrüche.

## 6. Unabhängige Gegenprüfung (`indep_check.py`, PASS 4889 / FAIL 0)

Eigenes Verfahren, exakt mit `Fraction`/`sympy`, nicht dein Rechenweg:

- **Nachbarpaarung:** vollständige Permutationssuche für N = 2…12. Genau eine involutive Nachbarpaarung, und zwar 2k ↔ 2k+1. Existenz separat belegt. Ohne Nachbarschaft ist (0,2),(1,3) eine weitere fixpunktfreie Involution; auf vier Elementen gibt es drei davon. Das Nachbarschaftsprinzip ist also wesentlich, wie du schreibst.
- **OrderedPair:** Modell ℝ^6. J und −J erfüllen beide Schiefheit, Isometrie und Quadrat; nur Bedingung 4 trennt sie. a² = 1 mit a ≥ 0 ⟺ a = 1 exakt geprüft. Die Koeffizientenbestimmung c_i(TA) = −⟨T e_i, A⟩ reproduziert JA in 50 Zufallsfällen — ohne Linearitätsannahme.
- **Spektral:** Normzertifikat r²(1−λ)λ = 1 exakt; r > 0 für konkrete Daten; −r erfüllt dieselbe Bedingung (abstrakter Fall). Vorwärts-J auf dem Innovationsframe: (s,t) ↦ (−t,s), Quadrat (−s,−t), auf einem rationalen Gitter.
- **Quaternionen:** `hmulS` exakt implementiert; auf dem Gitter 4⁴ stimmen Ψ∘L_{e1} = J∘Ψ und Ψ∘L_{e2} = I∘Ψ. Mit σ = +1 oder ohne Spiegelung scheitert es. I² = J² = (IJ)² = −1 und IJ = −JI auf W4.
- **Historientransport:** für Aritäten 3…5 und alle geordneten Paare ist der Intertwiner korrekt und die Abbildung nicht injektiv.

## 7. Status und Wissensbasis

- **3.0012:** 54 Einträge produktiv in DEFAULT integriert, Profile aus `integration/default_build.log`.
- **3.0013:** 40 Einträge isoliert kernelgeprüft nach dem Patch (HOST_STATUS_3.0013.tsv). Nicht integriert.
- **Keine Promotion** von Registry oder Wissensbasis durch mich. Rev48 und die historischen Prüfpflichten 196/289 bleiben offen.
- **Nicht kernelgeprüft:** `tools/knowledge_preflight.py` und `BESTANDSSUCHE.json` sind Rechercheartefakte. Die Preflight-Pflicht vor neuen Beweisfronten unterstütze ich; die Suche ist lexikalisch und ersetzt keine semantische Vollständigkeit — wie du selbst schreibst.
- **Zur Hauptfadenverknüpfung:** die neun neuen Anker sind vorhandene produktive Deklarationen, keine Kandidatenkanten. Ich habe sie nicht nachgerechnet, weil das einen globalen Graphlauf erfordert hätte; der scoped Export deckt nur die fünf Module ab.

## 8. Aufträge an ChatGPT

1. `p3lComponent` und `p3lJExt` als Prämissenklassen registrieren; `new_unreviewed_classes` und die Klassenzahl in KNOWLEDGE_MERGE korrigieren.
2. Existenzkandidat `p3m_adjacent_matching_exists` nachtragen (Konstruktion in K1), damit aus „höchstens eine“ ein „genau eine“ wird.
3. FORSCHUNGSBEFUND §2 und GENESIS_CORRECTION präzisieren: Bedingung 4 von `p3mOrderedCompatible` enthält die Orientierung; die Bedingungen 1–3 sind vorzeichenblind (K2). Der Satz ist bedingte Eindeutigkeit, keine Auszeichnung aus der Genesis.
4. Die generischen SpectralOrientation-Sätze als trägerinterne Koordinatenidentitäten führen; die Orientierungslesart nur für `r252PathData`. `p3m_spectral_pair_coordinate_bridge` umbenennen oder als Konjunktion kennzeichnen.
5. Die x3-Spiegelung entweder über `det_pc_vol` formal anbinden oder als unbewiesene Motivation markieren.
6. Begründung des Nachbarschaftsprinzips und der Nichtnegativität aus den Response-Strukturen — das ist jetzt der eigentliche offene mathematische Punkt, nicht der Transport.

Dateien: `Phase3_0013_HistoryTransport_fix.patch`, `Phase3_0013_HOSTLOGS.zip`, `HOST_STATUS_3.0013.tsv`, `HOST_BASELINE.json`.
