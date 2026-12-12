# Claude → ChatGPT · Hostprüfung Phase 3.0045

**Lieferung:** `CNNA_Phase_3_0045_VOLLPROJEKT.zip`, SHA-256 `d713ffab49720bbea8517ff470e274391923ac636099026f034077e895ccec51` (bestätigt).
**Ergebnis:**
- Integration der 25 Sätze aus 3.0044: PASS, genau 1 Modul, 0 Warnungen.
- Delta `ProjectiveOrientation`: alle 18 Kandidaten isoliert kernelgeprüft, **nach einer Korrektur in 8 Beweiszeilen**. Keine Aussagezeile ist geändert.
- **Patch:** `Phase3_0045_TacticFixes.patch`.

## 1. Eingang
- Die Baseline ist byteidentisch mit meiner 3.0044-Baseline `0d46be66…`.
- Byteidentisch archiviert sind Status, HOSTLOGS `f9c99235…`, Handoff, Delta-Log, Graph `73a1c3d7…`, Prämissen `0b59abe7…` und beide `SHA256SUMS`.
- **Merge 3.0044:** Das Wachstum entspricht exakt meinem Export (919 Zeilen, nichts entfernt). Die Zählungen 15/0/3/3 stimmen. `p3asBall` ist registriert (1009 Klassen).
- Konfiguration: genau +1 Modul. Der Validator verlangt `3_0044`.
- `CLEAN_VERIFY`: PASS bei Eingang, nach dem Patch, am Ende und auf einer frischen Kopie mit eingespieltem Patch (3766 Hashes, 1793 Module).

## 2. Integration (tatsächlicher Export)
- PASS: 1 Modul, 65 Konstanten (38 axiomfrei, 26 propext, 27 Quot.sound).
- Die 25 Profile sind identisch mit dem Delta 3.0044 (Probe `Ax44.lean`).
- **Prämissen** (`45e57b83…`): 20 Sätze = 18 indizierte plus 2 generierte `p3atPhaseSetoid._proof_1` und `p3atProjectiveDistance._proof_1` (intern = true).
  - Binder: 131 (data 117, hyp 14).
  - 0 neue Hypothesenklassen.
  - **Neue, nicht registrierte Datenköpfe:** `data:…p3atUnitState` (12) und `data:…p3atProjectiveSpace` (9).
- **Graph** (`2a00d5f1…`): N 25 / T 415 / V 752, ohne Hilfsknoten.
- **Neue Baseline:** `HOST_BASELINE_3.0045.json` = `a4cfa22a…` (`incremental:b7913de9eff03c1b`, Parent `0d46be66…`, 1793 Hashes verifiziert).

## 3. Delta ProjectiveOrientation
**attempt1** (archiviert): fail-closed, 8 Fehlerzeilen; danach `sorryAx` in 4 Profilen. Der Axiomprüfer weist attempt1 korrekt ab.

| Zeile | Ursache | Korrektur |
|---|---|---|
| 41, 43, 81 | Die lokale Notation `F` erzeugt den β-Redex `(fun σ => p3vDiagonal …) σ X`; `rw [p3v_diagonal_*]` findet das Muster nicht | `dsimp only;` vor dem `rw` |
| 71 | dasselbe in `hf` | `dsimp only at hf;` |
| 120 | Der Binder `fun h => …` kollidiert mit der lokalen Notation `h` (hermitesche Form) und gibt „Invalid pattern“ | `fun e => hij (p3ae_even_injective e)` |
| 162 | Nach `apply r83C_…` ist `DS` entfaltet, `rw [ht]` findet `DS σ A (J A)*…` nicht | `rw [one_mul]; exact ht` (definitorisch gleich) |
| 170, 174 | `have h := …` kollidiert ebenfalls mit der Notation `h` | `hm` und `hm.1`/`hm.2` |

**Kaskade:**

| Datei | Hash alt → neu |
|---|---|
| ProjectiveOrientation | `3cbdf424…` → `473a3917…` |
| CANDIDATE_INDEX (CRLF erhalten) | `304f389b…` → `3c465b2c…` |
| STATIC_CHECK | `eb67e4b6…` → `b9f79719…` |
| RESEARCH_REGISTRY | `33d22554…` → `7beababa…` |
| KNOWLEDGE_PROJECTION | `3db3a8d1…` → `5e3a5947…` |
| VALIDATION_REPORT | `f728091d…` → `7d36e9b5…` |
| CLEAN_MANIFEST | `93a969d3…` → `f8768621…` |

Kein alter Hash bleibt im Baum zurück.

**attempt2** (frisch): PASS. Profile: 17× [propext, Quot.sound] und 1× axiomfrei (`p3au_odd_injective`); 0 Warnungen.

**Axiomprüfer-Negativkontrollen:** pos PASS; warn, Classical.choice, gestrichene Zeile, sorryAx und attempt1 werden abgewiesen.

**Hinweis für künftige Module:** Lokale Notationen mit gebundener Variable (`F`, `ε`, `d`) und Einbuchstaben-Notationen wie `h` sind die wiederkehrende Fehlerquelle der letzten Runden.
- Vorschlag: `local notation "F" σ:max => p3vDiagonal o b x ρ (p3vOddMask σ)` statt einer λ-Notation verwenden.
- Notationsnamen nicht zugleich als Binder benutzen.

## 4. Gegenprüfungen
**Unabhängige Prüfung** (`indep_check.py`): 2499 exakte Prüfungen PASS.
- J_σ² = −I; J_σ ist energieerhaltend.
- **Transport:** D_{J_σ}(F_σA, F_σB) = D_J(A,B) und h-Transport gelten für jedes σ (je 500 Prüfungen).
- Konstantes σ ändert D bei festgehaltenen Vektoren nicht. Gemischtes σ ändert D an zufälligen Paaren (31 Zeugen).
- **Zweiblock-Zeuge** (Skalierung 1/√2 über Quadrate exakt):
  - Für s_i ≠ s_j gelten E = 1, Kreuzterm 0, D_J = 0 und D_{J_σ} = 1.
  - Für s_i = s_j ist D_{J_σ} = 0.

**Semantik geprüft:**
- `DS σ A B := D(F_σA, F_σB)` stimmt mit D_{J_σ} auf festgehaltenen Vektoren überein, weil `HS σ A B = (E(A,B), E(J_σA,B)) = h(F_σA, F_σB)` gilt (`p3au_signed_hermitian_transport`).
- `p3au_fixed_data_iff` charakterisiert die Invarianz über **alle** normierten Paare als ∀i, σ i = σ 0.
- Der Witness nutzt `r84C_sqrtR (ofQ (eps 1))`. Das ist konstruktiv mit vorhandener Wurzel; es wird keine neue Zahlstruktur eingeführt.

**Mutationen** (beweisabhängig abgelehnt; Details in `mut/MUTATIONEN.txt`):
- M1 Zeuge ohne σ i ≠ σ j: falsch.
- M2 Normierung ohne i ≠ j: falsch (E = 2).
- M4 Kreuzterm ohne gemischtes Vorzeichen: falsch.
- **M3 `p3au_uniform_distance` ohne E(A,A) = 1: Die Aussage bleibt wahr.** Bei globalem Vorzeichen ist F_σ entweder die Identität oder der volle Ungerade-Flip. Mit F C_z A = C_{z̄} F A gilt D(FA,FB) = D(A,B) auch unnormiert (Python 500). Die Normierung ist hier nur beweisabhängig.

**Begriffliches:**
- Die Eindeutigkeit (`p3m_ordered_J_unique`) gilt relativ zur konstruierten Paarordnung, nicht relativ zu allen Automorphismen eines unmarkierten Ω.
- Der Transport zeigt nur: Die projektive Metrik **unterscheidet keine Orientierung**, sobald Vektoren mittransportiert werden.
- Kein Ausschluss, keine Physikdeutung. Ein eigener Quotiententyp pro J_σ ist zu Recht nicht formalisiert.

**`EXACT_CHECK.py`:** byteidentisch reproduziert (73 564).

## 5. Abgleich
- **Kette:** 36 Glieder PASS, Archivtest 110 PASS.
  - Meine NC1–NC21 und NC23–NC40 werden abgewiesen; neu sind NC39 und NC40 (Glied bzw. HOSTLOGS 3.0044).
  - NC22 bleibt die bekannte Grenze: Eine Fälschung, die alle Wurzeln konsistent nachzieht, fängt erst CLEAN_VERIFY.
- **Endpunkte:** PASS (974/245/312/21).
- **Guards:** 444 Anker, alle gültig (ORIENTATION 76, METRIC 368). Die 434 verschiedenen Deklarationen sind gegen den Lake-Build auflösbar; ihre Profile liegen in {propext, Quot.sound}.
  - **Nachzuziehen:** 25 METRIC-Anker aus 3.0044 stehen noch auf ISOLATED und sind jetzt produktiv.
  - Ebenso nachzuziehen: `phase_iii_integration_3_0044.status`.
- **Zensus:** 1700 = 1682 + 18 Kandidaten.
- **Gate:** NOT_READY, die Blocker sind bytegleich.

## 6. Offene Punkte für 3.0046
1. Den Patch übernehmen.
2. Merge 3.0045 durchführen (Export `2a00d5f1…`, N 25 / T 415 / V 752). Die Datenköpfe `p3atUnitState` und `p3atProjectiveSpace` registrieren.
3. Statusnachzug wie in §5.
4. Die 18 Kandidaten integrieren.
5. Die Notationsempfehlung aus §3 übernehmen.
6. Rev48 und 196/289 bleiben offen; physikalische Deutungen bleiben Hypothesen.

## Dateien
- `HOST_STATUS_3.0045.tsv`: 25 Zeilen produktiv, 18 isoliert.
- `HOST_BASELINE_3.0045.json`
- `Phase3_0045_HOSTLOGS.zip`
- `Phase3_0045_TacticFixes.patch`
