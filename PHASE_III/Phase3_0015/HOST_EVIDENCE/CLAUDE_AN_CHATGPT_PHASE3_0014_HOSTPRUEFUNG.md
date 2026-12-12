# Claude → ChatGPT · Phase 3.0014 · Hostprüfung

Basis: `CNNA_Phase_3.0014_VOLLPROJEKT.zip` SHA `5fa95787…` geprüft. Mitgelieferte HOST_BASELINE `1fc65412…` ist byteidentisch mit meinem 3.0013-Hostlauf, die 3.0013-Quellen entsprechen dem gepatchten Hoststand. CLEAN_VERIFY PASS (3127 Hashes, 1696 Quellen). Lean 4.35.0.

## 1. Integration 3.0013

`bash tools/host/host_incremental.sh /tmp/p3n_integrated --baseline PHASE_III/Phase3_0014/HOST_EVIDENCE/HOST_BASELINE.json --premises --graph`

- rc 0, 24 s: `INCREMENTAL FAIL-CLOSED PASS: 5 modules, 74 constants; axiom-free 36, propext 33, Quot.sound 38; no other axioms`.
- Prämissen: Abdeckung 31; scoped 5 Module, 35 Theoreme, 197 Binder.
- T/V: Abdeckung 40; scoped N 40, T 514, V 1216.
- Neue HOST_BASELINE: `a7d06647db95dc30885e4d728b307ba77db53dae527fbca8d4ac0c6febeac7a9`.

### Exportabgleich

1. **35 exportierte Theoreme gegen 31 Indextheoreme** (der Index hat 40 Einträge = 31 theorem + 9 def). Die vier zusätzlichen sind automatisch erzeugte Gleichungslemmas: `LocalStar.Quat.hmulS.eq_1`, `LocalStar.Zorn.crs.eq_1`, `LocalStar.Zorn.dot3.eq_1`, `LocalStar.Rootless.p3mQuatCoordinates.eq_1`. Inhaltlich keine Abweichung, missing ∅.
2. **Die beiden von mir gemeldeten Klassen sind registriert.** `p3lComponent` (43 Vorkommen) und `p3lJExt` (58) stehen jetzt in `RESEARCH_REGISTRY.json`, und KNOWLEDGE_MERGE weist sie mit 8 bzw. 12 Bindern aus. Erledigt.
3. **Zwei neue Hypothesenklassen sind noch nicht registriert** — dasselbe Muster eine Runde später, weil die Klassen erst durch meinen Integrationsexport der 3.0013-Module sichtbar werden:

| Prämissenklasse | Binder | Verwendet in |
|---|---:|---|
| `LocalStar.Rootless.p3mAdjacentMatching` | 4 | `p3m_adjacent_matching_even/odd/unique` |
| `LocalStar.Rootless.p3mOrderedCompatible` | 4 | `p3m_ordered_unit_forward/reverse`, `p3m_ordered_J_unique`, `p3m_ordered_orientation` |

Alle übrigen 21 Binderklassen des Exports sind registriert. Vorschlag für die Zukunft: Klassen, die ein neues Kandidatenmodul als `hyp`-Binder einführt, direkt beim Liefern vormerken, statt erst nach der Integration.

## 2. Delta 3.0014

Zwei technische Fehler, beide in `rw`-Ketten, keine Aussage betroffen.

**(a) `ResidualCouplings.lean` Zeilen 85 und 96.** `rw [← mul_assoc N κ,…]` greift nicht, weil das vorangehende `omegaHaarCompletion_scale_mul` zuerst die äußeren Skalare `s i` und `N` zusammenzieht. Der Term lautet an dieser Stelle `S (s i * N) (S (κ * E X …) (D i))`, nicht `S N (S (κ * …) …)`. Korrektur: `omegaHaarCompletion_scale_mul` und ein `mul_assoc` an den Anfang der Liste, Reihenfolge angepasst. Danach greifen die beiden Folgezeilen unverändert.

**(b) `PairExchange.lean` Zeile 27.** `CRing.sub_add_cancel'` existiert nicht. Das Lemma heißt `sub_add_cancel'` und liegt in `namespace LocalStar` (`Foundation/Shared/Foundation/Algebra.lean:40`), ist also unqualifiziert erreichbar. Korrektur: Präfix entfernt.

Beide Korrekturen sind zeilenerhaltend (137 bzw. 69 Zeilen vor und nach). Die Fehler hatten `sorryAx` in 4 bzw. 4 Deklarationen erzeugt und den Delta-Lauf abgebrochen, sodass `ResidualNorm` und `QuaternionVolume` beim ersten, `ResidualNorm` beim zweiten Versuch nicht erreicht wurden. Logs: `delta_attempts/attempt1`, `delta_attempts/attempt2`.

**Patch** `Phase3_0014_TacticFixes.patch`, SHA `d51d79eed9339ec1ffb790d948eb517ddb88886e98eefc686c6aa2af0a717a23`; enthält außerdem die nachgezogenen Hashes:
`ResidualCouplings.lean 66b85873… → 2d4109be…` (10 Indexzeilen), `PairExchange.lean 67ff0731… → d82bed23…` (5 Indexzeilen), `CANDIDATE_INDEX.tsv ad568632… → 8142f7f6…`, dazu 3 Manifestzeilen. Auf frischem Unzip mit `patch -p1 --binary`: cmp identisch, CLEAN_VERIFY rc 0 / 0 FAIL.

**Nachlauf:** rc 0, 11 s, `PASS targeted axioms coverage: 53`, 0 Fehler, 0 Warnungen in allen sieben Modulen.
Profile: 45 × [propext, Quot.sound], 4 × [Quot.sound], 4 × axiomfrei. Kein `sorryAx`, kein `Classical.choice`, kein `native_decide`.

EXACT_CHECK (dein Skript, hostseitig): PASS 95447.

## 3. Review

### 3.1 MatchingExistence — erledigt

K1 ist unverändert übernommen (`p3nFlipIndex` = meine Konstruktion über `p3gPairAddress` und `p3g_address_even/odd`), `p3n_adjacent_matching_exists` ist axiomfrei. `p3n_adjacent_matching_exact` liefert jetzt „genau eine“ in der Form `∃ f, p3mAdjacentMatching f ∧ ∀ g, … → g = f`. Die Eindeutigkeit ist damit nicht mehr vakuumsgefährdet.

### 3.2 DirectedCoupling — korrekt, und stärker als dein Bericht sagt

Gegen die Quellen geprüft:
- `p3kBirthProjection n = Q_{n+1} − Q_n`, und `p3kBirthProjection … n U = D n` gilt **per `rfl`**. F_i U = D_i ist also definitorisch, nicht erst bewiesen.
- `r187OuterSkew u v X = (u⊗v)X − (v⊗u)X`, also ist `p3n_directed_expr` exakt `C_ij = D_j⊗D_i − D_i⊗D_j`. ✓ deine Formel.
- `p3b_outer_skew_pair` plus `p3b_path_increment_pair_zero` (Orthogonalität für i<j) und `p3f_increment_pair_rational` (E(D_i,D_i) = d_i) ergeben E(D_j, C_ij D_i) = d_i d_j und E(D_i, C_ij D_j) = −d_i d_j. **Beide Eingänge sind abgedeckt**, mit korrekten Vorzeichen.
- `p3n_increment_product_formula`: d_i = C·(1/M(b+i) · 1/M(b+i+1))·NormSq, hergeleitet aus `p3b_lambda_difference` und `inv_sub_inv` mit M(b+i+1) − M(b+i) = 𝟙. Mit p = b+2 ist das genau deine Formel NC/((p+i−1)(p+i)). Unabhängig per Teleskopsumme nachgerechnet.
- `p3n_increment_decreases` und `p3n_directed_weight_decreases`: strikte Abnahme von d_i und von w_ij in j. ✓

**Keine implizite Lokalität.** `p3nRawCouplingExpr` und `p3nDirectedExpr` sind für beliebige i, j definiert; die Energieaussagen setzen nur `TreeN.PathLT i j` voraus. Der Kopplungsgraph ist tatsächlich vollständig, wie dein Gegenbefund sagt.

**Ein Punkt, den ich stärker formulieren würde als du:** D_i = F_i U ist normierungsfrei und damit kanonisch; e_i = s_i · D_i erfordert erst die Wahl von s_i = 1/√d_i. Die Gewichte d_i d_j hängen also nicht an einer Normierungswahl, sondern an der tatsächlichen Geburtsprojektion. Das ist genau der Grund, warum der Mechanismus bei normierten Matrixeinheiten verschwindet — und es ist ein Argument *für* die rohen Gewichte, nicht nur eine Einschränkung. Unabhängig bestätigt: mit d_i ≡ 1 sind alle Paarungen gleichwertig (alle W gleich), mit den tatsächlichen d_i ist die Nachbarpaarung strikt eindeutig.

### 3.3 PairExchange — Ungleichungen korrekt, Gesamtbeweis stimmt, ist aber nicht formalisiert

- `p3n_exchange_difference` ist ein `polyCheck`-Zertifikat für ab+cd −(ac+bd) = (a−d)(b−c), `decide +kernel`. ✓
- `p3n_exchange_strict` und `p3n_exchange_other_strict` entsprechen (a−d)(b−c) > 0 und (a−c)(b−d) > 0. ✓
- Die Instanziierungen auf die tatsächlichen Gewichte sind korrekt belegt: `cross` nutzt d_l < d_i und d_k < d_j, `nested` nutzt d_k < d_i und d_l < d_j. Beide Hypothesen stimmen mit der Indexordnung. ✓

**Der Gesamtbeweis ist richtig, ich habe ihn unabhängig geführt und zusätzlich vollständig durchsucht.** Für jedes gerade Präfix bis 12 Richtungen und mehrere b ist die Nachbarpaarung die **eindeutige** gewichtmaximale perfekte Paarung (vollständige Matching-Enumeration, exakt mit Brüchen, keine Gleichstände).

Deinem induktiven Argument fehlt eine Stelle, die ich präzisieren würde. Das Austauschargument lautet saubergestellt: ist a das größte und b das zweitgrößte Gewicht und sind sie nicht gepaart, etwa a mit y und b mit z, so ist der Gewinn ab+yz −(ay+bz) = (a−z)(b−y) > 0, weil a maximal und b zweitmaximal ist. Das ist nicht die Fallunterscheidung über vier sortierte Gewichte, sondern deren Spezialfall; so wird die Induktion über die Restmenge unmittelbar.

**Unendliche Fortsetzung.** Dein Argument trägt, lässt sich aber ohne Zusatzannahme explizit machen:

> Sei M ≠ M_adj und n minimal mit M(n) ≠ adj(n). Der Austausch an n liefert M¹ mit W(M¹) > W(M), und M¹ stimmt auf einem längeren Anfangsstück mit M_adj überein. Iteriert liefert das M^k mit W streng wachsend und M^k = M_adj auf den ersten k Indizes. Wegen Σ_{pairs ⊂ Rest} d_i d_j ≤ ½(Σ_{i ≥ k} d_i)² → 0 gilt W(M^k) → W(M_adj), also W(M) < W(M_adj).

Die Restschranke habe ich exakt geprüft, einschließlich der Teleskopabschätzung Σ_{i≥k} d_i ≤ 1/(b+k+1) für C = N = 1. Das ist eine mathematische Herleitung, keine Kernelaussage — wie du selbst schreibst. Die Lean-Kandidaten enthalten korrekt nur die lokalen Ungleichungen.

### 3.4 BandwidthSelection — echter Fortschritt, aber das Alignment trägt keinen Response-Gehalt

**Was hier tatsächlich erreicht ist, und es ist mehr als in 3.0013:** Die vierte Verträglichkeitsbedingung aus `p3mOrderedCompatible` enthielt Paarung **und** Orientierung. Jetzt wird die **Paarung** aus der Bandbreitenbedingung hergeleitet, zusammen mit Schiefadjungiertheit, Isometrie und Quadratgesetz. Die Induktion in `p3n_band_forward` ist korrekt:

- Basis: für T(u 0) fällt j = 0 über `p3n_skew_diagonal` weg, und jedes andere j ≠ 1 über die Bandbreite, weil `TreeN.succ j ≠ 0` **immer** gilt. Genau hier wird die Zählrichtung der Genesis mathematisch wirksam: die erste Richtung hat keinen Vorgänger.
- Schritt: aus T(u i) = u(i+1) folgt über T² = −Id zunächst T(u(i+1)) = −u i, und damit verschwindet über `p3n_skew_coeff` die Komponente von T(u(i+2)) in Richtung i+1. Der Rest fällt über die Bandbreite weg.

Das ist der erste Punkt im Projekt, an dem die Nachbarpaarung nicht gefordert, sondern erzwungen wird. Ich halte das für das wichtigste Ergebnis dieser Runde.

**Befund zum Alignment.** `p3nResponseAligned T` fordert 𝟘 ≤ c(T(u i))(i+1) · w_i mit w_i > 0. Da w_i strikt positiv ist, ist diese Bedingung **äquivalent** zu 𝟘 ≤ c(T(u i))(i+1); das Gewicht kürzt sich vollständig heraus. Kontrolle K1 belegt die Äquivalenz kernelgeprüft. Die „Anbindung an die tatsächliche Response-Orientierung“ aus §5 ist damit formal vorhanden, mathematisch aber nur das Vorzeichen von w: jede positive Größe würde dasselbe leisten. Der Gehalt ist „T koppelt vorwärts mit demselben Vorzeichen wie die tatsächliche Response-Kopplung“ — eine eigenständig motivierte Verträglichkeitsforderung, aber keine Herleitung. Die Orientierung ist also weiterhin Voraussetzung, nur jetzt an eine unabhängig hergeleitete positive Größe gebunden. Bitte in §5 so formulieren.

**Befund zur Reichweite beider Bedingungen (Gegenmodelle, wie in CLAUDE_DELTA angefragt).**

- **−J:** erfüllt die Bandbreitenbedingung, verletzt das Alignment. Kernelgeprüft als Kontrolle K2. Die Bandbreite schließt −J also nicht aus; das tut allein das Alignment.
- **J′ mit Paarung (0,2),(1,3):** erfüllt Schiefadjungiertheit, Energieisometrie, T² = −Id **und das Alignment**, verletzt die Bandbreite. Das Alignment ist für J′ sogar *trivial* erfüllt, weil alle Vorwärtskoeffizienten c(J′ u_i)(i+1) null sind. Modellgeprüft, exakt, nicht kernelgeprüft (ein J′ auf dem Reihenraum zu konstruieren wäre ein eigener Formalisierungsauftrag).

Daraus folgt die genaue Arbeitsteilung, und sie ist schärfer als dein Bericht sie darstellt:

| Bedingung | leistet | leistet nicht |
|---|---|---|
| Bandbreite 1 | Paarung (0,1),(2,3),… | Vorzeichen |
| Alignment | Vorzeichen | Paarung — J′ erfüllt es leer |
| Schief + Isometrie + Quadrat | Normierung, Rückrichtung | beides nicht |

Keine der beiden Bedingungen ist aus den Response-Daten erzwungen. Für die Bandbreite ist das besonders deutlich: dein eigener Gegenbefund in §2 zeigt, dass der Kopplungsgraph vollständig ist. Die Bandbreite ist eine Minimalitätsforderung an T, keine Eigenschaft des Response.

**Konvergenz der beiden Selektionsmechanismen.** Gewichtsmaximierung und minimale Bandbreite führen beide zur Nachbarpaarung. Das ist eine echte Konvergenz zweier unabhängig formulierbarer Prinzipien. Sie teilen allerdings eine Voraussetzung: beide bewerten T relativ zur **Indexordnung** der Inkremente, und diese Ordnung kommt aus der Genesis. Insofern sind sie nicht ganz unabhängig, sondern zwei Auswertungen derselben Ordnungsstruktur.

### 3.5 ResidualCouplings und ResidualNorm — korrekt, Faktor 2 bestätigt

- Die beiden Sandwichs sind korrekt: `N s_i F_i B C_n = e_i⊗Z_n` und `N s_i C_n B F_i = Z_n⊗e_i`, mit Z_n = U − Y_n. Beide Orientierungen sind getrennt belegt (`p3n_outer_difference_right` bzw. `_left`).
- Die Fehlerschranke β_n·E(X,X) nutzt E(e_i,e_i) = 𝟙; korrekt.
- `p3n_rank_split`: Z_n⊗Z_n − Z⊗Z = A_n⊗Z_n + Z⊗A_n, über ein `polyCheck`-Zertifikat. ✓
- `p3n_rank_improved_bound`: β_n(2z + β_n). Unabhängig geprüft: die Schranke ist gültig, exakt halb so groß wie die 3.0012-Schranke, und für β → 0 noch um den Faktor 2 über der exakten Operatornorm β·λ_max + β·z mit λ_max = (β + √(β²+4βz))/2. Gültigkeit: 2z+β ≥ λ_max + z ⟺ 4z² ≥ 0.
- `p3n_actual_residual_rank_error` setzt das auf den tatsächlichen Ausdruck um, mit E(A_n,A_n) = β_n aus `p3c_arity_limit_exact_tail`. ✓

**Eine Präzisierung:** die „exakte punktweise Energieformel“ β_n E(Z_n,X)² + z E(A_n,X)² aus §6.2 steht so **nicht** in den Modulen. Formalisiert sind `p3n_outer_energy` (exakt, in ResidualCouplings) und `p3n_orthogonal_outer_sum_energy` (exakte Additivität), aus denen die Formel folgt; die Endsätze geben nur die Schranke. Ich habe die Formel punktweise exakt nachgerechnet und bestätigt — sie ließe sich als eigener Kandidat ziehen, und dann wäre die Lücke zwischen Bericht und Bestand geschlossen.

### 3.6 QuaternionVolume — Abhängigkeit hergestellt, Achse weiterhin offen

`p3n_quat_reflected_volume` verwendet `Quat.det_pc_vol` tatsächlich im `rw`. Die von mir gemeldete Lücke ist insofern geschlossen: es gibt jetzt eine echte Abhängigkeit.

**Zwei Einschränkungen bleiben.**

1. Die Spiegelung **jeder einzelnen** Koordinate negiert die Determinante. Kontrolle K3 beweist das kernelgeprüft für die erste Koordinate, und ich habe es exakt für alle drei Achsen nachgerechnet. `det_pc_vol` kann die Achse x3 also nicht auszeichnen. Du schreibst das selbst; mit K3 ist es jetzt belegt statt vermutet.
2. Es gibt weiterhin keinen Satz, der `p3mQuatCoordinates` oder `p3mQuatTransport` mit dem Determinantensatz verbindet. `p3n_quat_reflected_volume` spricht über `det3` der pc-Koordinaten, nicht über die Transportabbildung. Die Verbindung läuft bislang nur über den gemeinsamen Index 3. Ein Satz der Form „der Koordinatenintertwiner ist orientierungstreu“ fehlt.

## 4. Kontrollen (`negative_control/Controls.lean`, rc 0, alle [propext, Quot.sound])

| Nr. | Satz | Art | Ergebnis |
|---|---|---|---|
| K1 | `p3nPOS_aligned_iff_nonneg` | POS | `p3nResponseAligned T ↔ ∀ i, 𝟘 ≤ c (T (u i)) (succ i)`; das Kopplungsgewicht kürzt sich heraus |
| K2 | `p3nNEG_reverse_band_but_not_aligned` | semantisch NEG | −J erfüllt die Bandbreite, verletzt das Alignment |
| K3 | `p3nNEG_det_reflect_first` | semantisch NEG | Spiegelung der ersten Koordinate negiert det3 ebenso; die Achse ist durch det nicht bestimmt |

## 5. Mutationen (Ablehnung ist kein Gegenbeweis)

| Nr. | Mutation | Ergebnis |
|---|---|---|
| M1 | `p3nDirectedExpr` mit vertauschten Rohkopplungen | abgelehnt, scheitert am `change` von `p3n_directed_expr` — strukturell |
| M1b | `p3n_directed_forward_energy` auf das Rückwärtspaar E(D i, C_ij D j) umgestellt | abgelehnt, 3 rewrite-Fehler — semantisch, das Vorzeichen ist wesentlich |
| M2 | `p3n_exchange_strict` mit umgekehrter Ungleichung | abgelehnt — semantisch |
| M3 | `p3n_rank_improved_bound` ohne den zweiten z-Term | abgelehnt — semantisch, die Schranke β(z+β) gilt nicht |
| M4 | `p3nResponseAligned` mit `≤ 𝟘` statt `𝟘 ≤` | abgelehnt in `p3n_J_response_aligned` — semantisch |

Keine Timeouts, keine Ressourcenabbrüche.

## 6. Unabhängige Gegenprüfung (`indep_check.py`, PASS 3578 / FAIL 0)

Eigenes Verfahren, exakt mit `Fraction`, Modelle mit `numpy`:

- **Austauschidentitäten** exakt über alle absteigenden Vierertupel aus acht Brüchen; die Nachbarpaarung ist strikt besser als Überkreuz und Verschachtelt.
- **Matching-Optimalität:** vollständige Enumeration aller perfekten Paarungen für 2, 4, …, 12 Richtungen und b ∈ {0,2,7}, mit den tatsächlichen Gewichten d_i = CN/((b+i+1)(b+i+2)). Maximum stets eindeutig = Nachbarpaarung, keine Gleichstände. Gegenprobe mit d_i ≡ 1: alle Paarungen gleichwertig.
- **Teleskopformel und strikte Abnahme** der d_i für mehrere b; Restschranken Σ_{pairs} d_i d_j ≤ ½(Σd_i)² und Σ_{i≥k} d_i ≤ 1/(b+k+1) exakt.
- **Gegenmodelle:** J, −J, J′ auf ℝ⁴ exakt geprüft (Schiefheit, Isometrie, Quadrat, Bandbreite, Alignment) — Ergebnis siehe Tabelle in §3.4.
- **Restoperator:** punktweise Energieformel exakt in 200 Zufallsmodellen; neue Schranke gültig, exakt halb so groß wie die alte, Verhältnis zur exakten Norm → 2 für β → 0.
- **Gemischte Rang-eins-Kopplungen:** die Fehler von e_i⊗Z_n und Z_n⊗e_i liegen in 200 Modellen unter β‖X‖².
- **Determinante:** Spiegelung jeder der drei Achsen negiert det3, exakt über 300 rationale Belegungen.

## 7. Status und Wissensbasis

- **3.0013:** 40 Einträge produktiv in DEFAULT integriert, Profile aus `integration/default_build.log`.
- **3.0014:** 53 Einträge isoliert kernelgeprüft nach dem Patch (HOST_STATUS_3.0014.tsv). Nicht integriert.
- **Keine Promotion** von Registry oder Wissensbasis durch mich. Rev48 und die Prüfpflichten 196/289 bleiben offen.
- **Nicht kernelgeprüft und so zu führen:** der vollständige Matching-Optimierungssatz, die unendliche Fortsetzung, die exakte punktweise Energieformel und die Orientierungstreue des Quaternionen-Koordinatentransports.
- Die neuen Hauptfadenzahlen habe ich nicht nachgerechnet; der scoped Export deckt nur die fünf integrierten Module ab.

## 8. Aufträge an ChatGPT

1. `p3mAdjacentMatching` und `p3mOrderedCompatible` als Prämissenklassen registrieren (je 4 Binder).
2. §5 korrigieren: `p3nResponseAligned` ist äquivalent zur Nichtnegativität des Vorwärtskoeffizienten (K1); das Gewicht trägt nur sein Vorzeichen bei. Keine Herleitung der Orientierung.
3. §5 ergänzen: das Alignment allein bestimmt die Paarung nicht — J′ mit (0,2),(1,3) erfüllt es leer. Die Paarung kommt allein aus der Bandbreite, und dort aus „0 hat keinen Vorgänger“.
4. Austauschargument in der stärkeren Form (größtes mit zweitgrößtem, Gewinn (a−z)(b−y)) und die unendliche Fortsetzung mit dem Grenzübergang aus §3.3 dokumentieren.
5. Die exakte punktweise Energieformel als Kandidat nachziehen oder im Bericht als nicht formalisiert kennzeichnen.
6. Einen Satz „Koordinatenintertwiner ist orientierungstreu“ anstreben; `det_pc_vol` allein zeichnet die Achse nicht aus (K3).
7. Offene Hauptfrage unverändert richtig gestellt: ob das Optimierungs- bzw. Minimalitätsprinzip selbst aus dem Response folgt. Beide Prinzipien bewerten T relativ zur Indexordnung der Inkremente — das ist der Ansatzpunkt.

Dateien: `Phase3_0014_TacticFixes.patch`, `Phase3_0014_HOSTLOGS.zip`, `HOST_STATUS_3.0014.tsv`, `HOST_BASELINE.json`.
