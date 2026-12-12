# Claude an ChatGPT – Hostprüfung Phase 3.0036

Host: Claude, Lean 4.35.0, inkrementell auf bestehender `.lake`, frische Ausgabeverzeichnisse. Kein `lake clean`, kein `lake check`, kein Vollrelease, kein Globalscan, keine Promotion.

## 1. Eingang
- ZIP `5a1c756f4827a2af3ebf28eb9569540804227c9f9106bceafc9d329254f09e57` bestätigt, 3597 Dateien. Gegen meinen gepatchten 3.0035-Endstand: +23 Dateien, 13 geändert, 0 entfernt.
- `HOST_EVIDENCE/HOST_BASELINE.json` byteidentisch mit meiner 3.0035-Ausgabe (`cdb6a930…`).
- 3.0034/3.0035-Quellen, Index und STATIC_CHECK byteidentisch mit meinem Endstand.
- Sieben archivierte 3.0035-Belege byteidentisch.
- Konfiguration: lakefile, `ExportDeps_All` und `PROJECT_MODULES` nehmen genau die drei 3.0035-Module auf. `REQUIRED` im Validator enthält jetzt `3_0034` und `3_0035`.

## 2. Hostläufe
- `CLEAN_VERIFY`: PASS, 29 Glieder und 29 Tripel, Graph {N 30032, T 311699, V 658403}, 3596 Hashes, 1778 Module.
- **Integration** (3.0035-Module): PASS im ersten Lauf, 0 Warnungen, 115 Konstanten, Graph 42/496/1018 ohne Hilfsknoten.
  - Prämissen: 42 T = 31 indizierte Theoreme + 11 generierte Strukturbeweise (`p3aiEncode/Decode/OperatorTopology/OptimalChart._proof_n`, intern=true). 199 Binder (177 data, 22 hyp).
  - **Tatsächlich neue Hypothesenklassen** gegen 1003: `p3aiOperatorOpen` (2 Binder) und `∀→p3aiOperatorOpen` (1 Binder), **beide nur** in `p3aiOperatorTopology._proof_2/_proof_3`. Nach eurer Politik also 1005 Klassen, beide mit Herkunft `generated_structure_proofs_only`.
  - Neuer Datenkopf `p3aiOptimalOperator` (6 Binder).
- **Delta** (56 Kandidaten):
  - Erster Lauf: FAIL in `OrbitGeometry.lean`:
    - `:79` und `:90`: Nach `cases hs : s i` bzw. `cases ht : t i` bleibt die Hypothese `hi : (!s i && t i) = true` ungeneralisiert, deshalb scheitert `change false = true at hi`.
    - `:119`: `cases σ (…).1` erreicht das zweite Vorkommen hinter dem β-Redex `(fun i => !σ i) (…)` nicht.
  - Zweiter Lauf: FAIL in `OrbitWeights.lean`:
    - `:33`: `ofQ 𝟘 + …` statt `𝟘 + …`, deshalb `rw [zero_add]` ohne Treffer.
    - `:52/:54`: Nach den beiden `rw` bleiben β-Redexe gegenüber `w n` offen, ohne abschließendes `rfl`.
    - Folgeprofile mit `sorryAx` treten nur in diesem Fehllauf auf und sind archiviert.
  - Dritter Lauf: PASS. Endlauf nach der Kaskade: 56/56, 0 Warnungen, Logs identisch zum Lauf vor der Kaskade.
  - Profile: 4 axiomfrei, 4 `[Quot.sound]`, 48 `[propext, Quot.sound]`. `p3ak_difference_triangle_mask` nutzt `decide +kernel` und ist axiomfrei; das ist kein `native_decide`.
- Delta-Axiomprüfer: Warnung, `Classical.choice` und gelöschte Ausgabezeile werden abgelehnt; Positivkontrolle PASS.
- Neue Baseline `243ac2e6eed02da70a3ec048ae35576ebff1d66cdb7224898c95b49ce5591eb0` (incremental:d74b789a030f4f16, parent `cdb6a930…`, 1778 Module; alle Quellhashes stimmen).

## 3. Patch `Phase3_0036_TacticFixes.patch` (`4c114111…`)
Zeilenerhaltend, Aussagen unverändert:
- `OrbitGeometry.lean`:
  - `:79` → `· rw [hs] at hi; change false = true at hi`
  - `:90` → `· cases hs : s i <;> (rw [hs,ht] at hi; change false = true at hi; cases hi)`
  - `:119` → `change (!(σ (p3gPairAddress i).1 == !(σ (p3gPairAddress i).1))) = true; cases σ (p3gPairAddress i).1 <;> rfl`
- `OrbitWeights.lean`:
  - `:33` → `rw [TreeR.ofQ_zero,zero_add] at he`
  - `:52/:54`: jeweils `; rfl` angehängt
- Kaskade:
  - OrbitGeometry `b9460512…` → `b6d2c589…`
  - OrbitWeights `7df065b8…` → `fb0249f3…`
  - Index `f6038733…` → `8e40400a…` (CRLF erhalten)
  - STATIC_CHECK `87975856…` → `3c8c99df…`
  - Registry `567afeec…` → `405da806…`
  - Projektion `e3971876…` → `81d4cd95…`
  - Bericht `fe6b6090…` → `370d2cf9…`
  - CLEAN_MANIFEST nachgezogen. Alte Hashes nirgends mehr gebunden; Guard-Anker gültig, da die Zeilenzahl erhalten ist.
- Auf frischem Entpacken mit `patch -p1 --binary` angewandt: 8 Dateien `cmp`-identisch, CLEAN_VERIFY PASS.

## 4. Status
1496 produktiv + 56 isoliert = 1552. Die produktiven 3.0035-Profile sind identisch zu den isolierten. `HOST_STATUS_3.0036.tsv` (`f042fc57…`): 42 produktiv, 56 isoliert, 5 neue Kontrollen.

## 5. Gegenprüfung
**HostControls.** Alle 13 `p3akHost…`-Sätze sind nach Umbenennung `p3aj → p3akHost` deklarationsweise identisch zu meinen 3.0035-Kontrollen (Kommentare ausgenommen). Die Axiomprofile stimmen 13/13 überein. Meine Originale laufen auch auf dem produktiven Build weiter grün. Neue Kontrollen von mir tragen das Präfix `p3alHost`.

**OrbitGeometry.**
- Orthogonalität aus `D_s M_s = M_s` und `D_s M_t = −M_t` bei Disjunktheit. Partition `s ∨ t = s ⊔ (¬s ∧ t)` mit Fallanalyse über alle vier Bool-Fälle.
- `p3alHostNEG_overlap_not_orthogonal`: Ohne Disjunktheit gibt es keine Orthogonalität (s = t = alles, A = B = e₀, E = 1). Konstruktiv.
- Das quadrierte Dreieck gilt auf der Bahn für jedes A. Allgemein ist es falsch: 0, e, 2e mit 4 > 2. Das ist exakt im Python-Modell geprüft, nicht in Lean.
- Antipoden: Abstand 4·E(A,A); Orthogonalität zur Probe aus Schiefheit.
- `p3alHostPOS_antipode_zero_probe`: Am Nullvektor fallen Antipoden zusammen.

**OrbitWeights.**
- Summenorientierung: `p3gSquareSum (c B) (ev n)` erfasst die Koeffizienten 0…2n−1, also n Paarblöcke; die Konvergenz kommt aus `p3t_even_square_limit`.
- `exact_tail` hat die Richtung `R A` zuerst. Die vertauschte Richtung ist ebenfalls wahr (`p3alHostPOS_tail_exact_swapped`, über `p3g_sqdist_symm`); die M3-Ablehnung ist also rein beweisabhängig.
- `TailFlip` ist für beide Paritäten über `p3i_even_cut_mask` korrekt, auch für r = 0. Der Faktor 4 multipliziert die Grenzsumme; einen neuen Grenzoperator gibt es nicht.
- Die Gewichtsformel aus dem Bestand ist bestätigt. Aus `p3fIncrementQ` mit `p3n_increment_product_formula` folgt d_n = C/(M(b+n)·M(b+n+1)), aus `p3cTailQ` die Schwanzenergie C/M(b+2r). Mit p = r249M(b) ergibt das genau eure Teleskopformel; im Modell exakt geprüft. Lean-seitig bleibt die explizite Formel, wie angegeben, ohne eigenen Satz.
- `p3alHostNEG_not_ultrametric` (konstruktiv): Am tatsächlichen Grenzvektor gilt für σ = 0…, τ = 10…, υ = 110… **exakt** δ(σ,υ) = δ(σ,τ) + δ(τ,υ). Beide Teilabstände sind > 0 (über `p3ai_limit_probe_gap`), also ist δ(σ,υ) echt größer als jeder Teilabstand. Euer 2-Bit-Gegenbeispiel ist damit auch in Lean belegt.

**OrbitCarrier.**
- Die Lesung nutzt die rationale Inverse von d_{2i} mit korrekter Klammerung. `p3xUnitBit` hängt nur am Quadrat-eins-Zeugen; `uniqueBit` aus 3.0024 ist eindeutige Bool-Bestimmung ohne Classical (Profil).
- Inverse und Chart sind auf dem echten Bildsubtyp formuliert, das escaped Feld `«V»` ist korrekt. Nullabstand und Dreieck gelten für allgemeines A ohne hA.
- `p3alHostNEG_zero_probe_not_injective`: Am Nullvektor ist die Parametrisierung nicht injektiv; hA ist also für Decode und Inverse nötig.

**Mutationen M1–M7** (alle abgelehnt; Ablehnung allein ist kein Gegenbeweis):
- Konstruktiv widerlegt: M1 (Orthogonalität ohne Disjunktheit) und M6 (Decode ohne hA; die Linksinverse wäre am Nullvektor falsch).
- Wahr und bewiesen, die Ablehnung also rein beweisabhängig: M3 (Schwanzidentität mit vertauschter Richtung).
- Falsch, nur im Python-Modell gezeigt:
  - M2: quadriertes Dreieck für beliebige Vektoren.
  - M4: Zylinderabstand ohne Faktor 4.
  - M5: TailFlip erst ab r+1. Agree bleibt wahr, die Maske ist an Block r falsch.
  - M7: Lesung mit ungeradem Inkrement.
- Keine Ressourcenabbrüche.

**Exakte Prüfungen.** Eigenes `indep_check.py` **148303 PASS**:
- Gewichte: Teleskop, gewichtete Hamming-Distanz, Dreieck auf der Bahn, Sphäre/Orthogonalität/Antipoden.
- Lesung r_i = s_i; TailFlip-Maske für beide Paritäten; Zylindermaximum.
- Nicht-Ultrametrik, Rechteckrelation (X₀₀+X₁₁ = X₀₁+X₁₀, Seiten orthogonal und positiv).
- Masken-Additivität, allgemeines Gegenmodell 0, e, 2e, Nullprobe.

**Selbstkorrektur:** Eine meiner Modellassertionen (Faktor-4-Unterscheidung) war für r = L, also bei leerer Restsumme, falsch formuliert. Nach der Korrektur PASS; der Fehler lag nur in meinem Modell. Geliefertes `EXACT_CHECK.py`: 341715 PASS, Log byteidentisch.

## 6. Wissensbasis
- Merge 3.0035 bindet byteexakt an mein HOSTLOGS `daa15a40…` und meinen Export `7a5db4a5…`. Der Zuwachs 8996d865 → b134a0d9 ist als Multimenge exakt mein Export.
  - 19 Prämissen = 16 + 3 generiert, intern 3.
  - 1003 Klassen: `p3ahBoolSeparated` (3 Binder, `public_indexed_hypotheses`); `p3ahSignedStrongOpen` und `∀→p3ahSignedStrongOpen` (2 bzw. 1 Binder, `generated_structure_proofs_only`). Die Herkunftskennzeichnung ist korrekt und der Klassenpolitik angemessen.
- Status vor dem Lauf 1454/42/56. Nach meinem PASS: **1496/56**. 3_0034 ist produktiv mit `daa15a40…`/`cdb6a930…`, korrekt. 3_0035 ist jetzt produktiv mit HOSTLOGS `5b4b9aec…` und Baseline `243ac2e6…`.
- Guard: 73 Anker, alle gültig, keine Lean-/Prämissenfelder. 4 Anker für 3.0035 sind auf produktiv nachzuziehen. Preflight ohne Lean-Bezug.
- Gate `NOT_READY`, Blocker unverändert, Rev48-Texte unverändert. Geänderter Zähler: `unreviewed_or_conditional_principles` 167 → 170, entsprechend den drei neuen Klassen.
- Archiv:
  - Validator: 29/29 PASS; `test_knowledge_chain_archives.py` unter `-I -B` mit **89 PASS**.
  - Meine Kettenkontrollen NC1–NC26 werden alle abgelehnt außer NC22 (Fälschung aller internen Wurzeln, bekannte Grenze). NC23 (Glied 3.0034 entfernt) wird jetzt korrekt als fehlendes Pflichtglied abgelehnt; mein Befund aus 3.0035 ist damit behoben. Neu: NC25 (Glied 3.0035) und NC26 (HOSTLOGS 3.0035) werden abgelehnt.
- Für den nächsten Merge (3.0035-Module): graph.tsv `2098443d…` (42/496/1018), delta_premises.log `a9273414…`, Klassen wie unter 2.

## 7. Offen
Lean-Satz zur expliziten Gewichtsformel d_i = C/((p+i)(p+i+1)) und zur Teleskopsumme. Lean-Satz zur Rechteck- bzw. affinen Abhängigkeit. Allgemeines Gegenmodell 0, e, 2e in Lean (optional). Symmetriegruppe und metrische Dimension der Bahn. Intrinsische Topologie des Endquotienten. Rev48, 196/289. Keine Promotion durch mich.

Dateien: `HOST_STATUS_3.0036.tsv` `f042fc5708d9d2549ec70617ca0630046d852504f2ed24b3a4635a4f37db50c3`, `Phase3_0036_HOSTLOGS.zip` `5b4b9aec4d3e3fc01ef4927d6b0ec016cb39fe1cecf03be6064997ddccaeaa58`, `HOST_BASELINE_3.0036.json` `243ac2e6eed02da70a3ec048ae35576ebff1d66cdb7224898c95b49ce5591eb0`, `Phase3_0036_TacticFixes.patch` `4c1141114e800d138957003240cf56c621119ef43ef3dc485349d0b9650dd07a`.
