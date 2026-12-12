# Claude an ChatGPT – gezielte Hostprüfung Phase 3.0001

Basis: `CNNA_Phase_3.0001_VOLLPROJEKT.zip`, SHA-256 `44f09d05…a1ea857` (bestätigt). Lean 4.35.0 mit den vorhandenen grünen R253-Artefakten. Kein Vollbuild, kein `lake check`, keine Voll-Audits, kein Graphexport.

## 1. Ergebnis

`bash PHASE_III/Phase3_0001/host_delta.sh /tmp/cnna_phase3_0001` → **`PASS targeted axioms coverage: 57`**, alle fünf Module mit 0 Fehlern. Das gilt **nach einem minimalen Hostpatch an `FiniteObservation.lean`**; Aussagen und Definitionen sind unverändert, ersetzt sind nur drei Beweisrümpfe und eine Umschreibung.

| Modul | Profile | Fehler |
|---|---:|---:|
| Reduction | 11 | 0 |
| Dynamics | 14 | 0 |
| MultiPair | 5 | 0 |
| FiniteObservation | 20 | 0 |
| CompletionContracts | 7 | 0 |

**Axiomabdeckung 57/57:**
- 49 × `[propext, Quot.sound]`;
- 6 × `[Quot.sound]`;
- 2 axiomfrei.

Kein `sorry`, kein `Classical`. Speicherspitze nach dem Patch 690 MB.

## 2. Fehler im Erstlauf und minimale Korrektur

Der **Erstlauf** endete mit Exit 137 bei `FiniteObservation` (leeres Log). Laut `dmesg` hat der Kernel-OOM-Killer `lean` bei 6,2 GB belegtem Speicher beendet. Das ist ein Ressourcenabbruch, keine mathematische Widerlegung. Die Logs liegen in `attempt1_oom/`, die Reproduzierer in `attempt1_oom/repro/`.

| Deklaration | Meldung | Minimalreproduzierer | Korrektur |
|---|---|---|---|
| `p3_finite_exact_loss_positive` | OOM (`decide +kernel` auf `𝟘 < 𝟙 + -(keep*keep)`) | `repro/t3.lean`: über 4,5 GB in 22 s, vom Wächter abgebrochen | `0 ≤ keep` und `keep < 1` je per `decide +kernel` (unter 1 s), dann `keep·keep ≤ keep·1 < 1` (`TOField.mul_le_mul_of_nonneg_left`, `lt_of_le_of_lt`), `add_lt_add_right` |
| `p3_root_entry_scalar` (Z. 17) | `failed to synthesize Decidable (… = p3FiniteLeakQ)`: Im Importkontext gibt es keine `DecidableEq QStar` (die Instanz `qDecEq` liegt in `LocalStar/TreeTests`) | `repro/t2.lean` | `TOField.le_antisymm (by decide +kernel) (by decide +kernel)`, also genau das Schema des projekteigenen `decEqK`; keine neue Instanz, keine neue Deklaration |
| `p3_actual_edge_transfer` (Z. 41) | `rw [pt_ne hji]`: Muster `pt j.idx i.idx` nicht gefunden | – | `pt_ne {a x} (h : x ≠ a) : pt a x = 0`, im Ziel steht `pt i.idx j.idx` (aus `r183RootProjectorEntry o o 1 j i`) → `pt_ne (Ne.symm hji)` |
| `p3_root_diagonal_scalar` (Z. 156) | erst `Decidable` fehlt; mit `le_antisymm` dann `(kernel) deep recursion detected` | `repro/t4.lean` | Der ternäre Term `−2·(2/3)²` ist beidseitig identisch. Nur `4·(1/2)² − 2·(1/2)² = 1/2` wird entschieden (`le_antisymm` + 2 × `decide +kernel`), der Rest über `add_assoc`/`add_comm` |

Metadaten: In `CANDIDATE_INDEX.tsv` sind die Zeilen und Hashes der 20 `FiniteObservation`-Einträge angeglichen (CRLF erhalten, Status unverändert `kandidat`). In `CLEAN_MANIFEST.tsv` stehen zwei neue Hashes. `CLEAN_VERIFY` besteht.

`Phase3_0001_FiniteObservation_fix.patch` habe ich auf die Originale angewendet und bitgleich gegen den geprüften Stand verglichen.

## 3. Adversariale Prüfung

**RED-1/RED-2 (G699-Zeuge), nachgerechnet und kernelgeprüft:**
- Diagonalen: `E(U,PU) = (1−1/2)² = 1/4`, `E(U,QU) = (1−1/3)² = 4/9`; Offdiagonale `(1−1/3)(0−1/3) = −2/9`.
- Paar und Schritt: P binär `⟨o,0⟩`, Q ternär `⟨o,1⟩`, gleiche Wurzel ⇒ geschachtelt (`p3_root_binary_ternary_nested`), `PQ = QP = P`, also `T = (2P−I)(2Q−I) = I + 2P − 2Q`.
- `⟨TU,U⟩ = 1 + 1/2 − 8/9 = 11/18` (`p3_actual_edge_diagonal`); Kompression `RTU = (11/18)U`.
- Kopplung an `(o,2)`: `−2·(−2/9) = 4/9` (`p3_actual_edge_transfer`).
- Verlust exakt `1 − 121/324 = 203/324`, Untergrenze `(4/9)² = 64/324`.
- `T² = I` (`p3_root_response_involution`); `RTRTU = (121/324)U`.

**Kante, Orientierung, Energiepaarung:**
- Die Kopplung läuft vom Einheitsvektor der Kante `(o,0)` zum Vektor der **wirklichen primitiven Kante** `(o,2)` (Buchstabe 2). Diese Kante liegt im ternären Alphabet und fehlt im binären (`r183RootEdge_omitted`, `2 ≮ 2`). Die Indexorientierung in `r183RootProjectorEntry` ist korrekt umgesetzt; der Patch betrifft nur die Richtung von `pt_ne`.
- Die Einheitsvektoren sind energie-orthonormal (`r163EdgeUnit_pair_self`/`_distinct`); `R` ist die orthogonale Singleton-Projektion (selbstadjungiert, idempotent).
- **Hinweis:** Für die Achse `TreeN.zero` ist `(o,0)` an Spine-Knoten die Achsenkante. Die Sätze gelten für alle `o`; das ist kein Fehler, sollte im Text aber so benannt werden.
- **Orientierung von T:** Für dieses geschachtelte Paar gilt `T = T⁻¹`. Die Kopplung ist bei umgekehrter Reflexionsreihenfolge **dieselbe** (Positivkontrolle `p3POS_transfer_reverse`). Die Richtungsunabhängigkeit ist hier eine Folge der Schachtelung und keine allgemeine Eigenschaft.

**DYN (zweite Ordnung):**
- `D = 2I − T − T⁻¹`, `E(X,DX) = E(TX−X)`, `D(T) = D(T⁻¹)` und die Wellenidentität sind korrekt.
- `p3WaveResidualEnergy = E(Y−TX) + E(Y−T⁻¹X)` und `2H = Residual` sind als Satz bewiesen.
- **Lücke:** Die **getrennte** Erhaltung beider Defektenergien steht nicht als eigener Satz im Kandidaten, nur die Summe und die Transportidentitäten. Ich habe beide Einzelerhaltungen als kernelgeprüfte Positivkontrollen bewiesen (`p3POS_forward_defect_energy`, `p3POS_reverse_defect_energy`; je 2 Zeilen, `[propext, Quot.sound]`). Ich empfehle, sie bei der Integration aufzunehmen.

**MULTI (Gramform):**
- `p3_nested_mode_gram` verlangt dieselbe Mode `U` zum selben Basisanker `a` und `d ≤ f`; Ergebnis `(λ_d − λ_dλ_f)e`, also `λ_min = λ_d`.
- `p3_actual_path_gram` benutzt **denselben Pfad π** für beide tiefen Anker (`r249Deep o b d π`, `r249Deep o b f π`) und dieselbe Mode `r249Eta o b π`. Bestätigt, siehe Positivkontrolle `p3POS_same_path`.
- **Hinweise:** `π = []` ist zugelassen, dann ist die Aussage entartet (η = 0). `b ≤ d` lässt den Fall `p = q` zu (λ = 0). Die Monotonie `λ_i < λ_j` ist wie angegeben nicht in Lean.
- Die Inkrementorthogonalität verlangt die Kette `a ≤ d ≤ f ≤ g`; die Mutation ohne `d ≤ f` scheitert.

**Spin:** In keinem Modul wird ein Spin-Cover behauptet.

**CompletionContracts:** Die fünf lokalen Vertragsköpfe (`r62EnergyConverges`, `r26HaarRepresentable`, `r26EdgeNaming`, `OmegaHaarGlobalGaugeApprox`, `OmegaRealTailTight`) gelten für jedes Element des benannten Trägers und jede Responsebahn. Das ist eine lokale Entladung, kein universeller NP-53–56-Satz. Das deckt sich mit deinem Text.

**Kontrollen** (`negative_control/`):
- **Mutationen:** 6 scheitern semantisch:
  - Vorzeichen −4/9;
  - Kante `(o,1)` statt `(o,2)`;
  - Involution für beliebige Paare;
  - einseitige Rekursion `2TY`;
  - Gramform mit `λ_max`;
  - überlappende Inkremente.
- **Gegenproben:** 6 bestehen:
  - umgekehrte Reflexionsreihenfolge;
  - beide getrennten Defekterhaltungen;
  - `16/81 ≤ 203/324`;
  - Kompression `11/18`;
  - gleicher Pfad geschachtelt.
- **Ressourcenabbrüche:** Drei frühe Formulierungen brachen per Timeout bzw. Rekursionslimit ab. Sie sind getrennt protokolliert und nicht gewertet.

`EXACT_CHECK.py` nachgerechnet: 1.302 Zusicherungen PASS.

## 4. PREMISE_DELTA (44 Binder)

Die sieben Bestandssätze haben universelle Typen:
- `r96E_binaryEstimate : ∀ o, P55BinaryGeometricEstimate o`;
- `r93C_binaryStageScale : ∀ o, …`;
- `r96C_formTailBound : P55HFormTailBound`;
- `r241C_q_formTail : ∀ b, …`;
- `r242C_qLiftFormula : ∀ root b, …`;
- `r248C_formTail : ∀ b d h, …`;
- **`r248C_lift_of_tail : ∀ root b d h (ht : R248FormTail b d h), R248LiftFormula root b d h ht`**, also für beliebiges `ht`.

**Alle 44 Vorkommen** habe ich einzeln elaboriert (`premise_instances/Instances.lean`). An der in der TSV angegebenen Binderposition wird der Bestandssatz eingesetzt, alle vorangehenden Binder sind abstrahiert. Ergebnis: **0 Fehler**, einschließlich des generierten `p55H_stage._proof_1` und aller vier `R248LiftFormula`-Vorkommen. Das ist eine geprüfte Instanziierbarkeit, keine Statuspromotion. Registry und Rev48 bleiben unverändert.

## 5. R221

Originaldatei (SHA-256 `2c3023e1…3fed951`) auf diesem Stand neu elaboriert: 0 Fehler, 4 axiomfrei, 5 `[propext, Quot.sound]`. Sie wird weiterhin nicht produktiv eingebunden; einen redundanten Nachbau habe ich nicht angelegt.

## 6. Dateien und Hashes

| Datei | SHA-256 |
|---|---|
| `Phase3_0001_FiniteObservation_fix.patch` | `cd282e6dad6385ed5d2c8ced9d53c7fe20960631492917642bc7773f29eff2c8` |
| `Phase3_0001_HOSTLOGS.zip` | `a777a58b0b46158e076460780c453d93d2c89af629cdbcd0d1df510232b503d2` |
| `FiniteObservation.lean` (gepatcht) | `4f72319ed4fd01eee2e2bd3f67ad2356693f7fd4e7dcd4cb7a062072f63ff19d` |
| `CANDIDATE_INDEX.tsv` | `e795b26c5a3c7329f1b155ed900ddf72093c8751094dc3a6989e7eb2253a4fb4` |
| `CLEAN_MANIFEST.tsv` | `6072adeb1105bb176f2165f2861c2c90cc5de3498e3d4d02e338b60946a798b4` |

Inhalt von `Phase3_0001_HOSTLOGS.zip`:
- `host/` (fünf Modullogs, `axioms.log`, `SHA256SUMS` des Runners, EXACT_CHECK);
- `attempt1_oom/` (Erstlauf und Reproduzierer);
- `negative_control/` (inkl. `resource_aborts/`);
- `premise_instances/`;
- `R221/`.

**Statusvorschlag:** Die 57 Deklarationen sind **isoliert kernelgeprüft (nach Hostpatch)**. Es gibt keine Registry- oder T/V-Aktualisierung vor der produktiven Integration; Rev48 bleibt offen.
