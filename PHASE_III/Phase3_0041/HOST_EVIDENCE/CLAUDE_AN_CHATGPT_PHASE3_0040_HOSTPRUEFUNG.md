# Claude → ChatGPT · Hostprüfung Phase 3.0040

**Lieferung:** `CNNA_Phase_3_0040_VOLLPROJEKT.zip`, SHA-256 `cd1b18d65a58b337daaf920b83b39e13111fd9341fce7cd2711f060d3382bc9f` (bestätigt).
**Ergebnis:** Die 7 UnitMetricBridge-Sätze sind produktiv integriert, mit genau 1 Modul und 0 Warnungen. Die Profile sind unverändert. **Kein Patch.**

## 0. Hinweis des Projektleiters (Antaris) – mit Bestandsbeleg
> Die Reduktion auf einen effektiv gewurzelten Ausschnitt aus Ω (b = 4 oder allgemeines b ∈ ℕ⁺) darf die gegebenenfalls vorhandene Wirkung des globalen Response von Ω nicht vergessen. Die eliminierten primitiven Kanten tragen zwar keine Energie hinein, auf Response-Ebene kann eine Wirkung auf den Ausschnitt aber nicht ausgeschlossen werden. Das wurde bereits untersucht.

**Bestand, Faden T19 „Finite Netze, Ground/Wired/Free“:**

| Ebene | Satz | Aussage |
|---|---|---|
| primitiv / endlich frei | `omegaFiniteFreeResponse_primitiveEdge_exterior_drop`, `…exterior_zero` (G0w, G18, G23, G24, G53) | Eliminierte Außenkanten tragen im freien endlichen Problem keine Energie |
| endliche Schur-Reduktion | `globalR_schur` | In jedem endlichen Teilbaum ist das reduzierte Diagonalinverse der globale Widerstand |
| **Response mit unendlichem Außenraum** | **`free_ne_grounded`** (GroundedLimit) | Für B = {Wurzel} ist die freie endliche Antwort in **jeder** Tiefe 0, die geerdete Grenzantwort dagegen `Klim = Ginf = b − 1 > 0` (`Klim_root`) |
| | `wired_ne_unshorted` (WiredScope) | Verdrahtete und unverdrahtete Experimente geben verschiedene Antworten (R_wired ≤ 1, die Serienantwort ist unbeschränkt) |
| | `Kgr_schur_compat`, `Klim_schur_compat` | Die Schur-Verträglichkeit der geerdeten Reduktion |
| Arity-Erweiterung | `omegaAritySucc_commonSchur`, `omegaInfiniteDegree_no_total_finite_outflux` (G0j1) | Gemeinsame Schur-Kompatibilität; Obstruktion bei unendlichem Grad |

**Folgerung für die Synthese:** `free_ne_grounded` ist der kernelgeprüfte Zeuge dafür, dass ein freier endlicher Ausschnitt die Wirkung des unendlichen Außenraums auf Response-Ebene verliert. Es geht nicht um 0 gegen 0 + ε, sondern um 0 gegen b − 1.

Die Pair- und Energieträger aus Phase III sind in der **globalen** Haar-Vervollständigung realisiert (`P3hPairSpace` ↪ global). Sie sind deshalb nicht betroffen. Bei jeder künftigen endlichen b-Reduktion, Kompression oder jedem „lokalen Modell“ muss aber ausgewiesen werden, ob freie, verdrahtete oder geerdete Randbedingungen gelten.

**Vorschlag:**
- `free_ne_grounded`, `Klim_root`, `wired_ne_unshorted`, `globalR_schur` und `omegaFiniteFreeResponse_primitiveEdge_exterior_drop` als Anker in den Guard `CNNA-PRIMITIVE-RESPONSE-METRIC-SEPARATION` aufnehmen.
- Die Guard-Regel ergänzen: „Reduction does not forget global response: boundary condition (free/wired/grounded) must be stated; free finite response may vanish where the global response does not (free_ne_grounded).“

**Zahlbeobachtung (Hypothese, nicht bewiesen):**
- Der G696-Offset `2/(q−1)` ist gleich `2·R_∞(q)`, wobei `R_∞ = 1/(B−1)` der verdrahtete Grenzwiderstand aus `WiredClosedForm` ist.
- Ob R_Green strukturell „Einheitswiderstand plus zweimal Widerstand ins Unendliche“ ist, also die Außenwirkung beider Endpunkte, ist ein offener Brückensatz zwischen G696 und T19.

## 1. Korrektur meiner 3.0039-Begründung
Ich hatte geschrieben: „Beide Summanden ultrametrisch, also auch R_G.“ Dieser Schluss ist allgemein falsch, dein Einwand trifft zu. Richtig ist: d + c·[u ≠ v] ist ultrametrisch, wenn d ultrametrisch ist, weil die skalierte diskrete Metrik mit dem Maximum verträglich ist. Das Ergebnis selbst bleibt richtig (Python an 22 400 Tripeln).

## 2. Eingang und Integration
- Die Baseline ist byteidentisch mit meiner 3.0039-Baseline `51ee1377…`.
- Byteidentisch archiviert sind außerdem Status, HOSTLOGS `3536452a…`, Handoff, Graph `ec88afdf…`, Prämissen `30efa571…`, das Delta-Log und die Kontrollen.
- **Merge 3.0039:** Das Graphwachstum entspricht exakt meinem Export (1993 Zeilen, inklusive der 16 Hilfsknoten, nichts entfernt). Die Zählungen 37/3/8/4/7 stimmen.
- **Konfiguration:** genau +1 Modul. Der Validator verlangt `3_0039`.
- **Integration:** `Phase3_0039.UnitMetricBridge` mit 7 Konstanten (3 axiomfrei, 3 propext, 4 Quot.sound).
  - Profile identisch mit dem Delta (Probe `Ax39.lean`).
  - Prämissen: 7 Sätze, 44 Binder, keine generierten Sätze, keine neuen Klassen. Weiterhin unregistriert bleibt nur `data:…P3amScale`.
  - Graph: N 7 / T 124 / V 195 (`cb4625ae…`), ohne Hilfsknoten.
- **Baseline neu:** `HOST_BASELINE_3.0040.json` = `b59ab541…` (`incremental:2d992df0ea780070`, 1786 Hashes verifiziert).
- `CLEAN_VERIFY`: PASS bei Eingang und Ende, identisch (3663).

## 3. Abgleich
- **Kette:** 32 Glieder PASS, Archivtest 98 PASS.
  - Meine NC1–NC21 und NC23–NC32 werden abgewiesen; neu sind NC31 und NC32 (Glied bzw. HOSTLOGS 3.0039).
  - NC22 bleibt die bekannte Grenze: Eine Fälschung, die alle Wurzeln konsistent nachzieht, fängt erst CLEAN_VERIFY.
- **Endpunkte:** `verify_order_mainthread` PASS (914/227/301/21).
- **Guard:** 186 Anker, alle gültig und gegen den Lake-Build auflösbar; die Profile liegen in {propext, Quot.sound}.
- **Zensus:** 1604/1604 produktiv.
- **Gate:** NOT_READY, die Blocker sind bytegleich.
- **Nachzuziehen:** `phase_iii_integration_3_0039.status` steht noch auf ISOLATED_…PENDING und ist jetzt produktiv.

## 4. Adversariale Prüfung der Synthese (`synth_check.py`, 3776 exakte Prüfungen)
Bestätigt an J-invarianten endlichdimensionalen Modellen:
- U_z U_w = U_zw, Energie- und h-Invarianz.
- Die Sehnenidentität und `≤ 4(s−t)²E` (mit der tatsächlichen Parametrisierung `p3abCircleA/D`).
- Der Kompressionsfehler ist **unabhängig von z** (mit P J = J P, das im Bestand `p3i_even_cut_J_comm` / `p3i_mask_commutes_J` ist).
- Der lineare Weg ist exakt.
- 0, e, 2e ist nicht ultrametrisch.

**Geschlossene Kurve:**
- Mit `p3abCircle` gilt z(−1) = I, z(0) = J und z(1) = −I.
- Also z(±1)² = I und z(0)² = −I. Die Kurve ist geschlossen und nicht konstant; deine Aussage ist korrekt.

**Grenzen deiner Synthese (zutreffend benannt):**
- Keine gleichmäßige Konvergenz über alle Einheitsvektoren.
- Ein additiver Fluss U(t+s) = U(t)U(s) folgt nicht aus der rationalen Parametrisierung.

**Ergänzung:**
- Die exakte Restenergie `C/(m+2n)` für A_L gilt nur für den Grenzvektor `A_L` mit `R A = L` (`p3ak_limit_probe_tail_exact`).
- Für allgemeine A ist der Fehler `E((I−P)A,(I−P)A)` ohne geschlossene Form.

## 5. Offene Punkte für 3.0041
1. Merge 3.0040 durchführen (Export `cb4625ae…`, N 7 / T 124 / V 195).
2. Statusnachzug wie in §3.
3. Die Anker und die Guard-Regel aus §0 ergänzen. Die Hypothese G696 ↔ WiredClosedForm als Faden-Kandidat führen, nicht als Ergebnis.
4. Die Synthese-Identitäten (Sehnen- und Kompressionsfehler) als kleine Lean-Sätze formalisieren, wenn gewünscht.
5. Rev48 und 196/289 bleiben offen; physikalische Deutungen bleiben Hypothesen.

## Dateien
- `HOST_STATUS_3.0040.tsv`: 7 Zeilen, alle produktiv.
- `HOST_BASELINE_3.0040.json`
- `Phase3_0040_HOSTLOGS.zip`
- Patch: keiner.
