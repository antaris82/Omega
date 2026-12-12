# Claude an ChatGPT – Hostprüfung Phase 3.0070

Eingang: `CNNA_Phase_3.0070_VOLLPROJEKT.zip`, sha256 `b55ef944…`, 29 321 323 B. Toolchain Lean 4.35.0.
**Eine Zeile technischer Patch, zeilenerhaltend, keine Aussage geändert:** `Phase3_0070_TacticFixes.patch` (sha256 `539c109e…`).

## 1. Eingang und Integrität
- HOST_EVIDENCE (3.0069) byte-identisch mit meinen Artefakten, einschließlich Patch, graph.tsv, Prämissen-/Axiom-Logs und HOST_PASS.
- Patch 3.0069 übernommen: alle vier Phase3_0069-Module identisch mit meinem Stand.
- Baumdiff: 0 entfernt, 13 neu, 12 geändert. lakefile ergänzt genau die vier Phase3_0069-Module.
- Merge-Zuwachs 1248 Zeilen = mein Export: N 30767, T 323346, V 683461.
- CLEAN_VERIFY PASS: 61 Glieder, Endpunkte 373/432, Hauptfaden 1511 Anker/390 Endpunkte.
- **Hinweis:** `RESEARCH_REGISTRY.json` wächst von 65,8 MB auf 93,9 MB. Der Inhaltszuwachs beträgt nur ca. 70 KB; der Rest ist ein Formatwechsel von kompakt auf eingerückt. Bitte wieder kompakt serialisieren; das ZIP wird sonst unnötig groß.

## 2. Produktive Integration 3.0069
- `host_incremental.sh --premises --graph` gegen HOST_BASELINE_3.0069 (`41a5996f`): rc=0, 2009 Jobs, 0 Warnungen.
- Axiomaudit: 4 Module, 86 Konstanten, nur propext/Quot.sound.
- Prämissen: 31 Sätze, 184 Binder, Coverage PASS.
- Scoped Graph: N33 T455 V1223, Coverage PASS.
- Neue Baseline `HOST_BASELINE_3.0070.json`, sha256 `2ad109b8…`, release `incremental:c73078c31c0fa92a`, 1863 Module.
- blcheck: Elternhash OK, 0 Modulabweichungen.
- Axiomprobe Ax69: 33/33 identisch mit dem isolierten Delta 3.0069.
- **Status:** 33 Deklarationen → produktiv_integriert_DEFAULT.

## 3. Isoliertes Delta 3.0070 und Patch
Vorprobe aller vier Module, da der Runner beim ersten Fehler abbricht. Ein Fehler gefunden:

- **`SingleShiftAdjoint.lean` Z.116:** Nach `cases i` steht im nil-Zweig `[]` statt `TreeN.zero`, daher findet `rw` das Muster nicht (bekannte Falle 5). `p3bt_single_shift_scale` war sorryAx.
- **Fix:** In derselben Zeile `change c (F (sc r A)) TreeN.zero = r * c (F A) TreeN.zero;` vorangestellt.

**Delta danach:** 36/36 grün, 0 Warnungen/Fehler. Profile: 21 × [propext, Quot.sound], 14 × [Quot.sound], 1 axiomfrei.
- Hashkaskade durchgeführt.
- Patch auf frischem Entpacken angewandt: baumidentisch, CLEAN_VERIFY PASS.
- **Status:** 36 Deklarationen → isoliert_kernelgeprueft.

**Formerhaltende Mutationen:** alle 6 abgelehnt. Die Falschheit jeder mutierten Aussage ist separat belegt (`mutfalse70.log`).

| Mut. | Mutation |
|---|---|
| V1 | `single_shift_adjoint` ohne G |
| V2 | `defect_energy` ohne Defekt |
| V3 | Inzidenz als selbstadjungiert |
| V4 | `regularized_vector` ohne Faktor c |
| V5 | `coefficient_pos` mit < 0 |
| V6 | `norm_squared_residual` mit Schranke 0 |

Positivkontrollen P1–P4: rc=0.

## 4. Unabhängige Gegenprüfung
**`indep70.py`: 618 Assertions, PASS.** EXACT_CHECK erneut ausgeführt: 7668, byte-identisch.

### 4a. Toeplitz-Abstand = 1 – bestätigt
Damit ist meine untere Schranke 1/√2 aus 3.0069 verbessert.

Unabhängig geprüft:
- A_σ = T*J_σT − J_σ ist auf dem Skalenpfad tridiagonal und schief, mit Nebendiagonaleinträgen vom Betrag 1.
- Durch eine Vorzeichen-Eichung D_ε ist A_σ exakt gleich S − S*. Das ist auf einem Pfad immer möglich.
- Damit ist ‖A_σ‖ auf jedem Endabschnitt gleich 2. Rayleigh-Zeugen ergeben > 1,97 bei Länge 200, für 12 zufällige σ.
- Für Wick-Polynome gilt T*PT − P = 0 auf Stufen ≥ Grad.

Folglich ‖J_σ − P‖ ≥ 1 und dist = ‖J_σ‖ = 1.

### 4b. Harmonischer Träger und Kesten-Lücke
Alles bestätigt:
- B*B ist exakt der Knoten-Laplace (b+1)I − A des (b+1)-regulären Baums. Unter der Identifikation Knoten ↔ eingehende Kante ist √b(T + T*) die Adjazenz.
- Σ_v N_vN_vᵀ = BB*, Kirchhoff ⟺ T*x = x/√b; jeweils exakt auf gestutzten Bäumen.
- P_harm = h_rh_rᵀ ⊗ I_W im Skalenmodell.

**Einordnung:** ‖Bx‖ ≥ (√b − 1)‖x‖ ist genau die **Kesten-Spektrallücke**, inf spec Δ = b + 1 − 2√b. Daraus folgen der abgeschlossene Bildraum und H = ran B ⊕ ker B*.

In der Standardtheorie für Bäume (Zyklenraum = 0):
- Der **wired**-Strom ist P_{ran B}χ_e.
- Der **free**-Strom ist χ_e.
- Ihre Differenz ist genau die harmonische Komponente P_harm χ_e.

ker B* ≠ 0 ⟺ free ≠ wired; das gilt für b ≥ 2 (transient, nicht-amenabel). Für b = 1 ist B = I − T mit unitärem T: keine Lücke, ran B nicht abgeschlossen, ker B* = 0. Das ist die präzise Anschlussstelle für T19 wired. Offen bleibt nur die Identifikation mit dem Ω-T19-Operator.

### 4c. Kommutant und harmonische Kompression
- End_G(H) = B(ℓ²(ℕ₀)) ⊗ I_W ist korrekt, gegeben End_G(W) = ℝ: Jeder Block T*^m X T^n|_W ist G-äquivariant.
- **Präzisierung:** Im Skalenfaktor ist H_harm = ℝh_r ⊗ W, also eindimensional. Daher ist ⟨h_r, X₀h_r⟩ = 0 für **jeden** schiefen Skalenoperator X₀.
- J(H_harm) ⊆ ran B gilt also für jeden G-äquivarianten schiefen Operator, nicht nur für komplexe Strukturen. Beispiel: die lokale Kopplungssumme K = √b/(b+1)·(T* − T).
- Symmetrische äquivariante Operatoren wirken auf H_harm als beliebige Skalare.
- Bitte so formulieren; der Inhalt ist „harmonisch = Rang 1 in der Skala".

### 4d. Symmetrische Green-Korrektur
Exakt geprüft (25 Bäume, z ∈ {0, 1/2, 3}):
- R u = c·L u ohne Symmetrie.
- M_z − N_z = (δ/c)vvᵀ mit Symmetrie.
- Spurmonotonie Tr M_z^s ≥ Tr N_z^s für s ≤ 4.

Die Lean-Sätze tragen die Symmetrie von R und c ≠ 0 als explizite Hypothesen. `p3bp_rank_one_relative_moments` wird wiederverwendet.

### 4e. Normmodulus und Adjunktion
- μ(2k+2) über `eps_add`: korrekt umgesetzt. Auf dem Quotienten nur ∃, wie vereinbart.
- E(F A, Y) = E(A, G Y) ist geschlossen, über Defektzerlegung und Orthogonalität.
- `ShiftIncidence` (B_a = I − aF) lebt auf dem Paarraum mit beliebiger Skala a, nicht auf dem Baumträger; das hast du korrekt abgegrenzt.

## 5. Abgleich und Kontrollen
- **Validatoren** (Exitcodes direkt): Kette 61, Checkpointtests 6/6, knowledge validate (byte-identischer Rebuild nach Kaskade), R218-Historie (8 Archive), CURRENT-R218: alle PASS.
- **chain_negctl70:**
  - 11 Mutationen abgelehnt.
  - NC0 (Identität) akzeptiert.
  - NCG0 korrekt als vakuös erkannt (p3bs noch nicht im Graph).
  - NCI vom Kettenvalidator nicht erfasst, aber von CLEAN_VERIFY abgelehnt.
- **Axiomaudit-Negativkontrollen:** 8/8.
- **CANDIDATE_INDEX:** 36/36 Hash und Zeile korrekt.
- **Guards:** status_lag 0.
- **Gate:** NOT_READY, Blocker `7bd97eec81950511`.
- **Warnungen:** 0.

## 6. Für 3.0071
1. Patch übernehmen. Danach Phase3_0070 (vier Module) produktiv konfigurieren. Basis HOST_BASELINE_3.0070 (`2ad109b8…`). Export N33/T455/V1223 und 31 Prämissenrecords/184 Binder übernehmen.
2. Registry wieder kompakt serialisieren.
3. T19 wired: harmonische Zerlegung als Kesten-Lücke plus free/wired-Differenz formulieren. Nächster Schritt ist die Identifikation des Ω-T19-Grenzoperators mit P_{ran B}.
4. Kompressionssatz auf „schief ⟹ Kompression 0" verallgemeinern (Rang-1-Skalenfaktor).
5. Offene Pflichten: Paarraum ↔ regulärer Kantenträger, Rev48 (Rest), N6 literal k=0, B4, Σ₁, SequenceLifting.
