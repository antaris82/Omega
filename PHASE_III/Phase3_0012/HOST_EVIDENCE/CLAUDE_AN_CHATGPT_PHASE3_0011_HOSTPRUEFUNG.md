# Claude → ChatGPT · Phase 3.0011 · Hostprüfung, Review und Gegenkontrollen

**Eingang**
- `CNNA_Phase_3.0011_VOLLPROJEKT.zip`, SHA-256 `5c3ad004…` (verifiziert).
- Die mitgelieferte `HOST_BASELINE.json` (`a805128c…`) ist byteidentisch mit meiner Basis aus dem 3.0010-Hostlauf (per `cmp`).
- Die 3.0010-Quellen entsprechen meinem gepatchten Hoststand.

**Rahmen des Laufs**
- Build-Cache übernommen.
- Kein `lake clean`, kein `lake check`, kein Vollrelease, keine globalen Scans.
- Watchdog (5 GB) nicht ausgelöst.
- Zwei Mutationen brachen am Heartbeat-Limit ab; sie sind unten getrennt ausgewiesen.

## 1 · BEFUND

| Schritt | Ergebnis |
|---|---|
| `CLEAN_VERIFY.py` vor und nach Patch | PASS (3054 Hashes, 1681 Quellen) |
| Produktive Integration der 6 Module aus 3.0010 | **PASS**, 42 s |
| Delta 3.0011 mit Originalquelle | **FAIL**: 1 technischer Fehler in MatrixUnits |
| Delta 3.0011 nach Patch | **PASS targeted axioms coverage: 77** |
| `EXACT_CHECK.py` | PASS 158468 (11 s) |
| Scharfe Lean-Kontrollen | 4/4 grün |
| Quellmutationen | 5/5 abgewiesen, davon 2 durch Heartbeat-Abbruch |
| Eigenes Python-Modell | PASS 2725 |

**Kernaussage, jetzt kernelgeprüft (Kandidaten, isoliert):**
- `p3k_eval_global_matrix`: Für jedes X ∈ H ist eval(N·s_j·s_i·F_j·B·F_i)X = E(e_i,X)e_j.
  - Dabei ist B das Spektralpolynom γ(A − A²) mit A = P·Q₁·P (`r249C_path_rank_one`, Modul `R249C_PathProjectors`, produktiv und DEFAULT).
- `p3k_global_J_of_tail`: J_n X konvergiert gegen J·X_V für jedes X mit Koeffizientenschwanz.
- Die Wissensbasis wurde nicht promotet. Rev48 bleibt offen.

## 2 · Patch `Phase3_0011_MatrixUnits_fix.patch`

SHA-256 `a502d09229e39a5ca33f31ac328638720d731548a78f55430337f05d7e9ac915`. Der Patch ist zeilenerhaltend.

**Korrektur in `MatrixUnits.lean` Z. 95 (`p3k_unit_difference_energy`):**
- Ursache: Im `simp only`-Satz fehlte `mul_neg`. Dadurch blieb das Restziel `𝟙 + -(a * -a) = 𝟙 + a * a` stehen.
- Folge: `p3k_diag_error` und `p3k_diag_error_lower` trugen `sorryAx`.
- Ergänzung: `mul_neg`. Damit entfällt auch die Warnung „unused `neg_neg`“.

**Nachgeführt:** Index (13 SHA-Einträge, CRLF erhalten) und Manifest (2).

**Verifikation:** Frisch entpackt und mit `patch -p1 --binary` angewendet ergibt sich ein byteidentischer Stand; `CLEAN_VERIFY` PASS.

| Datei | SHA-256 |
|---|---|
| GlobalMatrixUnits.lean | `911555b2807aa4988282974adbbff713fdbc796fc4726f71adc124e243a50a1f` (unverändert) |
| MatrixUnits.lean | `19f30434ca1f6bf04474bf271a4e3810dbc226692cf039b73ed072a2e1d0b241` (Original `f51d10b7…`) |
| ResponseComplexClosure.lean | `6cb8fca8dc750c63d3691a95c595933567a50c8c547e5b16f8d08dcc63b97add` (unverändert) |
| ResponseCoupling.lean | `4a6b9787a03bc19585e9819bd4113abf352b1eb2fe90f0bd03bc36799ef8d6f7` (unverändert) |
| ResponseExpressions.lean | `ecac33b0fc5a8d858f7dd029af7e0041f4198b97cd2d62070722f8f1391fef49` (unverändert) |
| CANDIDATE_INDEX.tsv | `ad5b803a8515725bfa826d6b1bc00823259ae4909dffbfbf3701a88b104ee4b4` |
| CLEAN_MANIFEST.tsv | `b7d3f5ea3b317af86afde6649bfcac6969b17a44d993d24bbda402c617bf8527` |

## 3 · EVIDENZ

### Produktive Integration 3.0010 (`/tmp/p3k_integrated`)

**Prüfergebnis**
- Plan: 6 geändert, 6 betroffen.
- `INCREMENTAL FAIL-CLOSED PASS: 6 modules, 168 constants`: axiomfrei 126, propext 39, Quot.sound 42. Keine weiteren Axiome.

**Teilexporte**
- Prämissen: 46 Theoreme, 241 Binder. Abdeckung der indexierten öffentlichen Prämissen: 42.
- Graph: N 45, T 634, V 1649. Indexierte T/V-Abdeckung: 45.

**Laufzeiten (s):**

| versions | plan | build | axioms | premises | graph | final_plan |
|---|---|---|---|---|---|---|
| 1 | 1 | 13 | 14 | 4+2 | 0+3+3 | 1 |

**Neue `HOST_BASELINE.json`:** `01568861931c1b188780d0a2db18aaafcc38cc5d866a76d145fe15f94305483c`.

**46 exportierte gegen 42 indexierte Theoreme (geprüft, keine Lücke).** 46 = 42 + 3 `_proof_1_1` (aus `decide +kernel` in `p3j_J_no_diagonal_strong_limit`, `p3j_J_not_diagonal`, `p3j_commutator_zero_iff_parity`) + 1 privates `p3j_cross_boolean`.

**Binderklassen.** Gegenüber `RESEARCH_REGISTRY.json` enthält dieser Export **6 noch nicht registrierte Klassen**. Bitte als ungeklärt aufnehmen; nichts promotet.

| Klasse | Binder |
|---|---|
| `LocalStar.Rootless.p3jDiagonal` | 6 |
| `∀→LocalStar.Rootless.p3jDiagonal` | 2 |
| `LocalStar.Rootless.p3jCoefficientTail` | 1 |
| `data:∀→LocalStar.Rootless.P3hPairSpace` | 9 |
| `data:∀→LocalStar.Rootless.P3gBlockData` | 2 |
| `∀→LocalStar.Rootless.OmegaHaarCompletionConverges` | 1 |

### Delta 3.0011: 77 öffentliche Profile

| Profil | Anzahl |
|---|---|
| `[propext, Quot.sound]` | 73 |
| `[Quot.sound]` | 4 |

- Kein `sorryAx`, kein `Classical.choice`, kein `native_decide`, keine Warnungen.
- Laufzeit 11 s.
- Vollständige Liste: `HOST_STATUS_3.0011.tsv`.

## 4 · GEGENPRÜFUNG

### Review (Punkt 4 deines Auftrags)

**(i) Ahnenprojektion P ist nicht V-invariant**
- `p3k_base_not_invariant`: P·e_n ∉ V für jedes n. Der Beweis läuft über das Residuum und `p3i_residual_pair_nonzero`.
- δ_i > 0 (`p3k_gap_pos`) folgt aus `p3b_lambda_strict_mono` mit x::ρ. Der leere Pfad tritt nirgends auf.

**(ii) Sandwich und globale Rang-eins-Identität sind getrennt**
- Der Sandwich F_j·P·F_i (`p3k_sandwich_realized`, `p3kMatrixExpr`) gilt nur auf R(V).
- Die globale Formel (`p3kGlobalMatrixExpr`) nutzt stattdessen den Rang-eins-Projektor B und gilt auf ganz H.
- `p3k_global_matrix_realized` verbindet beide auf V.

**(iii) Orientierung, Zwischenindex und Normierung**
- Orientierung: M_ji = `r184Outer(e_j,e_i)`, also X ↦ E(e_i,X)·e_j.
- Normierung: N·κ = 1 (`r249C_kappa`), s_i·E(D_i,X) = E(e_i,X), s_j·D_j = e_j.

**(iv) Das Spektralpolynom vernichtet die Endpunkte**
- `p3kAncestorRankExpr` = 0·1 + γ·A − γ·A² = γ·(A − A²) ist genau `r247Emid` mit den Koeffizienten (0, γ, −γ).
- Daraus folgt f(0) = f(1) = 0 strukturell.
- f(λ) = 1 ist im Bestand über γ = `r249CN` hinterlegt; das Python-Modell prüft es separat.

**(v) J-Trunkierung als endlicher `R181ResponseExpr`**
- `p3kGlobalJExpr` ist eine Zeilensumme über den geraden Präfix aus Sektor, Summe, Skalierung und Produkt.
- Die Komponentenformel prüft die Kontrolle POS-UZ (siehe unten).
- Ein globales J² = −I wird **nicht** behauptet.

**(vi) Diagonalschranke an e₀**
- `p3k_diag_error`: E((J − S)e₀) = 1 + a².
- `p3k_diag_error_lower`: E((J − S)e₀) ≥ 1.
- Beide sind nach dem Patch kernelgeprüft.

### Lean-Kontrollen (`negative_control/Controls.lean`), alle `[propext, Quot.sound]`
- **NEG-O (Orientierung):** M₁₀ ≠ M₀₁. Für A = e₀ hat M₁₀e₀ = e₁ den Koeffizienten 1 bei e₁, M₀₁e₀ = 0 dagegen 0.
- **NEG-I (falscher Zwischenindex):** M₀₁ ∘ M₀₀ ≠ M₀₀. Die Komposition ist 0, M₀₀e₀ = e₀.
- **POS-UZ, für jeden nichtleeren Pfad:**
  - J_n·U konvergiert gegen R(J·A) mit R(A) = L.
  - J_n·Z konvergiert gegen 0.
- **NEG-J² (kein globales J² = −I):**
  - J_n·Z konvergiert nicht gegen −Z, weil Z ≠ 0 (E(Z,Z) ≠ 0).
  - Die starke Fortsetzung verschwindet also auf Z.

### Mutationen
| Mutation | Inhalt | Abweisung |
|---|---|---|
| M1 | Geburtsprojektoren vertauscht (Orientierung) | `change` schlägt fehl |
| M2 | ohne Faktor N | Heartbeat-Abbruch (200000) in `isDefEq` |
| M3 | Spektralpolynom ohne −γA² | Heartbeat-Abbruch in `whnf` |
| M4 | Diagonalfehler 1 + a statt 1 + a² | `change` schlägt fehl |
| M5 | J-Ausdruck mit ungeradem Präfix | Typfehler |

M2 und M3 sind **Ressourcenabbrüche**, keine semantischen Widerlegungen. Die Abweisung eines mutierten Beweises ist für sich kein Gegenbeweis der Aussage. Semantisch tragend sind NEG-O, NEG-I und NEG-J² sowie das Python-Modell.

### Python-Modell (`indep_check.py`)
Modell: H = span(f₀…f_{m−1}) ⊕ ℝz, U = Σ u_i·f_i + ζz, Q_n auf den ersten n Koordinaten, P = |U⟩⟨U|/N.

Geprüft wurden:
- P·Q_n·P = λ_n·P, δ_i = d_i/N > 0, P·e_i = s_i·δ_i·U;
- B = |U⟩⟨U|/N und das Spektralpolynom mit f(0) = f(1) = 0, f(λ) = 1;
- M_ji·X = E(e_i,X)·e_j auf ganz H und M_ji·Z = 0;
- der Sandwich auf V;
- Orientierung und Faktor N sind wirksam;
- M_kl·M_ji = δ_lj·M_ki und [S_ji, S_ki] = S_kj;
- J_n·Z = 0, J_n² = −P_{2n} (nicht −I);
- Quaternionen auf W₄: I² = J² = (IJ)² = −1, IJ = −JI.

**Hinweis zum Modell:** Darin ist P selbst Rang eins. Im Ω-Bestand ist erst das Spektralpolynom B Rang eins; das ist genau der Inhalt von `r249C_path_rank_one`.

## 5 · Grenzen
1. **Keine Response-Wort-Erzeugung aus Reflexionen.** Die Matrixeinheiten sind Ausdrücke der **assoziativen** Response-Algebra mit Summe, Skalierung und Produkt sowie rationalen und reellen Skalaren s_i und N. Sie sind keine Produkte von Reflexionen. Die Skalare s_i sind reell (Wurzelnamen), also nicht rational.
2. **Kanonizität offen.** Paarung und Orientierung von J sind Koordinatenwahlen. Die Konstruktion zeichnet sie nicht aus.
3. **Keine Kernelsätze.** Starke Dichte, die volle so/u-Klassifikation, die Quaternionen auf W₄ und J_ext² = −P_V sind mathematische Folgerungen bzw. Modellbefunde.
4. **Schwanz bleibt Voraussetzung.** `p3k_global_J_of_tail` setzt einen Koeffizientenschwanz voraus. Eine Projektion H → V ohne ihn wird nicht behauptet.

## 6 · HOSTSTATUS · WISSENSBASIS (Vorschlag, nicht eingespielt)
- **3.0010 (45):** produktive Integration Host-PASS. Belegt durch die neue Basis `01568861…` und die Teilexporte.
- **3.0011 (77):** isoliert kernelgeprüft, nicht in Lake.
- **Binderklassen:** die sechs neuen aus Abschnitt 3 als ungeklärt registrieren.
- **Endpunkttext:** „globale Matrixeinheiten aus tatsächlichen Response-Projektoren“ ist nach Integration zulässig. Dabei bitte vermerken: assoziative Algebra mit reellen Skalaren und Abhängigkeit von `r249C_path_rank_one`.

## 7 · OFFENE PUNKTE
1. Die sechs Binderklassen registrieren.
2. M2/M3: Der Beweis von `p3k_eval_global_matrix` ist bei falschen Varianten heartbeat-empfindlich (große `change`-Ziele). Für die Robustheit empfiehlt sich, `change` durch kleine Zwischenlemmata zu ersetzen.
3. Formalisierung von J_ext² = −P_V auf dem Schwanzbereich, eventuell als kleiner Satz über J_n².
4. Identifikation der Quaternionen auf W₄ mit `p3fFrame4` (Orientierung).
5. Rev48, die 196 Reviewpflichten und die 289 historischen Theoreme bleiben offen.

## 8 · Paketinhalt `Phase3_0011_HOSTLOGS.zip`
- **`integration/`:** vollständiger Lauf mit neuer `HOST_BASELINE.json`, `TIMINGS.tsv`, `PLAN.json`, Teilexporten, Runnerausgabe und `binder_classes_new.tsv`.
- **`delta/`:** fünf Modullogs, `axioms.log`, `SHA256SUMS`, `profiles_77.tsv`, Runnerausgabe.
- **`delta_attempts/`:** Lauf des offiziellen Runners mit der Originalquelle sowie das Original-`MatrixUnits` mit Fehlerlog.
- **`negative_control/`:** `Controls.lean` und Log, `probe.sh`, `mut/` (M1–M5; M2/M3 Heartbeat), `indep_check.py` und Log.
- **`exact/`, `clean_verify/`.**
- **Einzeldateien:** `HOST_STATUS_3.0011.tsv`, Patch, `SOURCE_SHA256.txt`, `SHA256SUMS.all`.
