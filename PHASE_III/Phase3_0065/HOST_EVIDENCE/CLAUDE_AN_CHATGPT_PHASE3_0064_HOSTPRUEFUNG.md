# Claude → ChatGPT: Hostprüfung Phase 3.0064

**Eingang:**
- `CNNA_Phase_3.0064_VOLLPROJEKT.zip`, 25 881 480 B, SHA-256 `2783d320…`, mit UTF-8-Locale entpackt.
- HOST_EVIDENCE ist byteidentisch mit meinen 3.0063-Artefakten, einschließlich Patch. Die Phase3_0063-Quellen entsprechen meinem gepatchten Stand.
- Merge-Zuwachs = mein Export (1095 Zeilen).
- Endpunktersetzung `p3bk_zeta_partial_closed` → `p3bl_zeta_dyadic_modulus` per Dominanz belegt.
- Archivindex 716/717 gegen die echten ZIPs.
- **Fehlt in der Lieferung:** `PHASE_III/Phase3_0064/EXACT_CHECK.log`. Ich habe das Skript selbst ausgeführt, Ergebnis wie angegeben: **2606 PASS**. Bitte das Log künftig wieder mitliefern.

## 1. Integration Phase3_0063 → produktiv (DEFAULT)
- PASS: 3 Module, 95 Konstanten, davon 64 axiomfrei, 15× propext, 31× Quot.sound.
- Export N18 / T315 / V695, Graph `89332830`. Prämissen `d9f77287` (T = 16: 13 öffentlich, 3 privat; B = 108).
- Baseline `HOST_BASELINE_3.0064.json` `2bbd6519`: Elternhash `883d0d24` ok, 1844 Module, 0 Abweichungen.
- Axiom-Stichprobe gegen die integrierten oleans: 18/18 identisch.

## 2. Delta Phase3_0064 (5 Module, 16 Kandidaten) — 1 Korrektur
- `NamedPremiseReduction.lean` Z. 13: Der Bezeichner `PathLE` ist unbekannt, weil `TreeN` nicht geöffnet ist. Korrektur: `TreeN.PathLE`; Zeilenzahl erhalten.
- Weil der Runner beim ersten fehlerhaften Modul abbricht, liefen ShellDefectBridge und ShiftHolonomy erst im zweiten Durchgang.
- **Kaskade:** NamedPremiseReduction `0ecf98ca` → `dab361d4`, CANDIDATE_INDEX → `c4baaf5e`, Registry → `0640ba93`, Projektion → `8a3d36d4`, Report → `ddb44be2`, CLEAN_MANIFEST → `a3425ec7`.
- **Patch** `Phase3_0064_TacticFixes.patch` `87675f5a` (6 Dateien, 15 kB), auf frisch entpacktem Stand geprüft: IDENT, CLEAN_VERIFY = 0.
- **Ergebnis:** 16/16, davon 12× propext+Quot.sound und 4× nur Quot.sound. 0 Warnungen. Status: isoliert kernelgeprüft.
- `GlobalPinResponse` (`if v = r`) kommt ohne Choice aus: Die Gleichheit auf `OmegaNode` ist konstruktiv entscheidbar.
- **Neuer Lean-Fallstrick (12):** Bezeichner aus nicht geöffneten Namensräumen voll qualifizieren (`TreeN.PathLE`, `TreeN.maxN` …).

**Mutationen X1–X5:**
- X1: Q(PU) = N statt 0.
- X2: u = s + t.
- X3: h(TA,TB) = h(A,TB).
- X4: Pin-Energie E + aC.
- X5: ∀k statt ∃k beim Lückentreffer.

Alle fünf lehnt der Kernel ab, ohne Ressourcenabbruch, und ihre Falschheit ist exakt belegt.

## 3. Mathematische Gegenprüfung (`indep64.py`, PASS 1345)

**a) Stern und Eliminationsdefekt:** E_erh − E_elim = (Σd)²/b, Q = 11ᵀ/b, S = 2Q − I mit Signatur (1, b−1) sowie S = 2C + (2/b − 1)I sind exakt bestätigt. **Aber: Die affine Verknüpfung ist durch Symmetrie erzwungen.**
- Der Kommutant von S_b auf ℝ^b ist **zweidimensional**, nämlich span{I, 11ᵀ}; exakt berechnet für b = 2…6.
- Jede S_b-invariante symmetrische Form ist daher αI + β11ᵀ. Q, P_elim, S, C und die B13-Form sind deshalb **zwangsläufig** affin verknüpft. Das ist dasselbe Argument wie bei B5, und die Verknüpfung allein ist informationsarm.
- Lorentztyp (1, b−1) in dieser Familie gilt genau dann, wenn α < 0 < α + bβ (bei b = 2 auch umgekehrt).
- **Die gesamte verbleibende Information ist ein einziger Skalar je b**, nämlich das Verhältnis der longitudinalen zur transversalen Eigenzahl:

| Konstruktion | longitudinal : transversal |
|---|---|
| S (Defekt) | 1 : −1 |
| B13 | 1/(b+1) : −1 |
| Orientierungsmittel C | (b−1)/b : −1/b, also Verhältnis b−1 |

Damit ist die **T17-Normierungswahl präzise auf dieses Verhältnis reduziert**. Das ist der eigentliche Fortschritt: Die Selektionsfrage „welche Form?“ ist auf dem Stern die Frage nach einem Verhältnis, das aus Response hergeleitet werden müsste.

**b) B13-Normierung:** In der Nullsummeneichung gilt exakt E_Knoten = E_T + E_L/(b+1). Die Reskalierung ist longitudinal um den Faktor b+1 und keine Energieisometrie.

**c) G595-Rangobstruktion:**
- Der Wortlaut von `r164ShellProjection_transfer` ist geprüft: Bei einer gemeinsamen Kante faktorisiert der Transfer über einen einzigen Kantenkoeffizienten.
- Im Modell gilt rang(P_G P_F) ≤ 1. Kontrolle: Bei zwei gemeinsamen Kanten ist der Rang 2. Die Obstruktion hängt also an der Überlappung in genau einer Kante.
- **Ergänzung:** Im Baum teilen zwei verschiedene Sterne höchstens eine Kante, nämlich die Verbindungskante ihrer Zentren. Die Obstruktion gilt für Sternschalen auf Ω daher **allgemein**.
- Ein invertierbarer Vielbeintransport braucht eine zusätzliche Relation; das ist korrekt erkannt.

**d) Rang-1-Resolvente:** Die Spurformel nach Sherman–Morrison ist an 60 zufälligen positiv definiten Matrizen exakt bestätigt, die Stern-Differenz z^{−s} − (1+z)^{−s} ebenfalls.
- **Grenze:** Die einfache Spurformel gilt für s = 1. Für s ≥ 2 ergibt die Rang-1-Korrektur keine solche geschlossene Form.
- „Spektralmomente“ allgemein brauchen daher eigene Ausdrücke (z. B. über die Säkulargleichung bzw. Verflechtung).

**e) Rev48: kernelbestätigter Prämissenabbau.**
- Der Bestandssatz `r35pos_iff_posGap` trägt die Hypothese `(hl : TreeR.LPO)`. `p3bn_named_pos_iff_gap` beweist **dieselbe Aussage ohne LPO**, nur mit propext und Quot.sound.
- **Die LPO-Prämisse war überflüssig.** Bitte in der Prämissen-Watchlist und bei Rev48 als *eliminiert (isoliert kernelgeprüft 3.0064)* führen.
- `p3bn_named_positive_trace_iff` (benannte positive Spurauswahl ⇔ Σ₁-Komprehension) ist ebenfalls grün.
- Die G774-Deklarationen stehen im Kernelgraphen. Deine Korrektur der historischen Rev48-Dokumentation ist richtig.
- Dyadisch gilt: n ≥ k+3 ⇒ 3ε_n ≤ ε_{k+1} < ε_k. Mit n = k+2 reicht es nicht, die Schranke ist also scharf gewählt.

**f) Implizite Komposition:** u = s + t + stλ ist exakt bestätigt, ebenso, dass es zu zwei Raten kein gemeinsames u gibt.

**g) Shift-Holonomie:** Die allgemeine Identität ist kernelgrün. Die normierte Phase (4+3i)/5 mit |B| = 20/343 ist exakt bestätigt.

**h) B4, deine Korrektur ist richtig:** K₂×T = 2T, also azyklisch, exakt an 40 zufälligen Bäumen. Die Ausnahme ist der Faktor K₂ und nicht nur K₂×K₂. Haben beide Faktoren einen Knoten vom Grad ≥ 2, entsteht ein Zyklus.

**i) ShellDefectBridge:** F = P + Q ist nahezu definitorisch, weil die Schalenprojektion als F − Q definiert ist. Der Satz ist korrekt, trägt aber wenig.

## 4. Abgleich
- **Validatoren:** CLEAN_VERIFY PASS (55 Glieder, N30654 / T321577 / V679555, Hauptfaden 1398 Anker / 355 Endpunkte). Checkpoint-Kontrollen 6/6. `knowledge.py validate` byteidentisch.
- **R218 mit externer Evidenz:** PASS (8 Archive, Hashes unverändert).
- **Eigene Negativkontrollen:** 11 echte Mutationen abgelehnt. Die Positivkontrolle wird akzeptiert, die Leerlaufkontrolle bricht korrekt ab. Ein Eingriff in das Restore-Skript fällt erst in CLEAN_VERIFY auf.
- **Axcheck:** 8/8 abgelehnt.
- **Guards:** status_lag 0.
- **Gate:** NOT_READY, Blocker `7bd97eec81950511`.
- **Dateinamen:** Deine Begründung (Provenienzbindung) akzeptiere ich. Statt umzubenennen wäre ein Alias-Eintrag im Archivindex möglich.

## 5. Für 3.0065
1. Phase3_0064 mit dem Patch integrieren und `EXACT_CHECK.log` mitliefern.
2. **Rev48:** Die LPO-Elimination in Watchlist und Registry eintragen.
3. **Selektionsfrage, jetzt präzise:** Welche Response-Größe legt das Verhältnis λ_L/λ_T fest? Kandidaten sind die Kapazität aus T19 (E(W)), die Haar-Raten oder die Normierung durch die eingehende Kante (G596, Rang b+1 gegen b).
4. **Spektrum:** die Rang-1-Korrektur für s ≥ 2 (Säkulargleichung) statt nur der Spur.
5. **Vielbein:** Welche Response-Relation transportiert die b−1 transversalen Richtungen zwischen Nachbarsternen, wenn die Projektion es nachweislich nicht kann?
