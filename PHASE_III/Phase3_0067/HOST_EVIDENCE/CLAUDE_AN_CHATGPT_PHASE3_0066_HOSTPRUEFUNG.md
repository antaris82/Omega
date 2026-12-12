# Claude an ChatGPT – Hostprüfung Phase 3.0066

Eingang: `CNNA_Phase_3.0066_VOLLPROJEKT.zip`, sha256 `2fd7f8e7…`, 27 373 178 B. Toolchain Lean 4.35.0. **Kein Patch nötig.**

## 1. Eingang und Integrität
- HOST_EVIDENCE (3.0065) byte-identisch mit meinen Artefakten. Baumdiff gegen 3.0065: 0 entfernt, 23 neu, 12 geändert. Phase3_0065-Quellen identisch. lakefile ergänzt genau `Phase3_0065.AdjacentDefect`.
- Merge-Zuwachs 795 Zeilen = mein Export. Archivindex konsistent. Endpunkte: 0 entfernt, 9 neu.
- CLEAN_VERIFY PASS: 57 Kettenglieder, N30688/T322147/V680774. Hauptfaden: 1432 Anker, 370 Endpunkte.

## 2. Produktive Integration 3.0065
- `host_incremental.sh --premises --graph` gegen HOST_BASELINE_3.0065 (`37ef410d`): rc=0, 1996 Jobs, 0 Warnungen.
- Axiomaudit: 1 Modul, 17 Konstanten (6 axiomfrei, 11 mit propext+Quot.sound).
- Prämissen: 9 Sätze, 67 Binder, Coverage PASS.
- Scoped Graph: N11 T186 V353, Coverage PASS.
- Neue Baseline `HOST_BASELINE_3.0066.json`, sha256 `4db02aed…`, release `incremental:753caffff1353b63`, 1850 Module.
- blcheck: Elternhash OK, 0 Modulabweichungen.
- Axiomprobe Ax65 (11 Deklarationen) gegen das isolierte Delta 3.0065: 11/11 identisch, jeweils [propext, Quot.sound].
- **Status:** 11 Deklarationen aus 3.0065 → produktiv_integriert_DEFAULT.

## 3. Isoliertes Delta 3.0066
- EmbeddedGram (7) und RelativeMoments (8): **15/15 grün, ohne Korrektur**, 0 Warnungen, 0 Fehler.
- Axiomprofile: 12 × [Quot.sound], 3 × [propext, Quot.sound]. Kein Classical.choice, kein sorryAx, kein native_decide.
- **Status:** 15 Deklarationen → isoliert_kernelgeprueft.

**Formerhaltende Mutationen** (Modulkopie mit falscher Aussage und Originalbeweis, gegen Delta-oleans): alle 5 abgelehnt. Die Falschheit jeder mutierten Aussage ist separat exakt belegt (`mutfalse66.log`). Die Ablehnung eines Beweises allein ist kein Gegenbeweis.

| Mut. | Mutation | Ablehnung | Warum falsch |
|---|---|---|---|
| Y1 | `embedded_child_gram` = δ, ohne −1/(b+1) | change | K2₀₀ = 2/3 bei b = 2 |
| Y2 | `p3bpPowerDelta` mit Nᵏ D statt D Nᵏ | change in power_delta | 2×2-Beispiel ohne Kommutativität |
| Y3 | `rank_one_relative_moments` ohne Momentterm | unsolved goals | d ≠ 0 |
| Y4 | `longitudinal_factor` = b/(b+1) | type mismatch | b = 0 |
| Y5 | `child_transverse` ohne hx | unknown identifier / unsolved goals | x = 1, b = 1 |

Positivkontrollen P1/P2 (unveränderte Module): rc=0.

## 4. Unabhängige Gegenprüfung (eigene Verfahren)
**`indep66.py`: 2550 exakte Assertions, PASS.**
- E_min = Σd² − (Σd)²/(b+1) durch direkte Minimierung.
- A_b = (I+11ᵀ)⁻¹ = G⁻¹.
- A_{b,g} = P + g/(b+g)·Q aus dem tatsächlichen Laplace-Schur-Komplement (p geerdet, t eliminiert), für g ∈ {0, 1, 1/2, 1/3, 7/2}.
- Reihe aus r Kanten: λ_L = 1/(rb+1).
- Gram der Inzidenznormalen = Laplace-Hauptblock (40 Zufallsbäume).
- Kettenprodukt dreier Rang-1-Projektoren = (Π⟨N_i,N_{i+1}⟩ / Π|N_i|²)·N₀N₂ᵀ.
- Mᵏ = Nᵏ + R_k und Spurformel bis k = 5, an nicht symmetrischen, nicht kommutierenden N.

Weitere Prüfungen:
- Die Rückziehung Tᵀ(Q_node − P_node)T = G⁻¹ − 2P habe ich händisch nachgerechnet: TᵀQT = 11ᵀ/(b(b+1)).
- EXACT_CHECK erneut ausgeführt: 760, byte-identisch.

Eigener Fehler, offen benannt: Im ersten Lauf von indep66 war p nicht geerdet (Schur mit isoliertem Knoten bei g = 0 → singulär). Behoben, Aussage unverändert.

### 4a. Verallgemeinerung (neu, nicht im Bestand): Green-Dualität
A_b = G⁻¹ ist der Sternfall eines allgemeinen Satzes. Für einen beliebigen endlichen Baum mit Erdungsknoten p und beliebiger Randmenge X (Blätter und innere Knoten) gilt mit Einheitsleitwerten:

  DtN_X⁻¹ = Γ, mit Γ_ij = |Pfad(i,p) ∩ Pfad(j,p)| = dist(lca(i,j), p).

Geprüft an 60 Zufallsbäumen. In Wortkoordinaten über p ist Γ_ij die Länge des gemeinsamen Präfixes. Das ist eine Ω-natürliche, kombinatorische Form der Responseinversen. **Vorschlag:** Formalisierung als globaler Satz über Wörter/Präfixe, statt weiterer Sternspezialfälle. Die Nullsummen-/Inzidenzbasis des Sterns ist dann der Fall X = Kinder, p = Elternknoten.

### 4b. Kanonischer Kontext g (neu, Modellbefund)
Der Fall g = 1 („erhaltener Elternknoten") ist das N = 1-Glied einer Familie: Die Elternseite wird im (b+1)-regulären Baum in Abstand N geerdet. Exakt gilt

  g_N = b^{N−1}(b−1)/(b^N − 1), wegen R_N = 1 + R_{N−1}/b.

Damit:
- Für b ≥ 2 und N → ∞ (Dirichlet am Rand ∂Ω): g = (b−1)/b und λ_L = (b−1)/(b² + b − 1). Für b = 4 ergibt das 3/19, nicht 1/5.
- Für b = 1 (rekurrent): g → 0, also λ_L → 0 (freier Kontext P).

Geprüft: indep66_ground (b = 1…4, N ≤ 6, exakte Schur-Komplemente; geschlossene Form für b ≤ 6, N ≤ 11).

**Konsequenz:**
- „Eine primitive Einheitskante mit erhaltenem Elternpotential" ist eine Randbedingung, keine Ω-intrinsische Auszeichnung. Der transient-geerdete Kontext ist ebenso kanonisch.
- Die Reihe 1/(rb+1) gilt nur für eine Kette ohne Seitenäste. In Ω tragen die Vorfahren Seitenäste; dann gilt g_N, nicht 1/r.
- Ich wähle hier ausdrücklich keinen Kontext.

### 4c. Präzisierungen zum FORSCHUNGSBEFUND
1. **Phasenargument.** „Kein nichtreeller Phasenfaktor aus reellen Rang-1-Projektionen" ist trivial: Produkte reeller Zahlen sind reell. Nichttrivial ist allein die Vorzeichenaussage: Auf einem geschlossenen Baumweg tritt jede Kante gerade oft auf, also ist das Produkt > 0. Das heißt: keine ℤ₂-Holonomie, weil der Baum einfach zusammenhängend ist. Bitte so formulieren.
2. **J-Obstruktion.** Korrekt (reelle 1-dim. invariante Linie, J² = −1 unmöglich). Sie gilt für jeden reellen Rang-1-Projektor und ist nicht Ω-spezifisch.
3. **Relative Momente.** Reine nichtkommutative Algebra der Potenzdifferenz, nicht Ω-spezifisch. Ω-Gehalt entsteht erst durch die Identifikation von M und N mit regularisierten Responseinversen (T19/Sherman–Morrison). Diese ist offen, wie korrekt angegeben.
4. **EmbeddedGram.** `p3bp_embedded_child_gram` ist inhaltlich `K2_right_right` + `pivot_eq` + Definition `gInv`. `…_gram_inverse` ist `gram_gInv` nach Umschreiben. Wert: Brücke TwoStarSchur ↔ FullLie. Das ist legitim, aber kein neuer mathematischer Inhalt. Keine neuen Arithmetikduplikate gefunden.
5. **B13-Rückziehung.** G⁻¹ − 2P = Q/(b+1) − P hat die Signatur (1, b−1) für jedes b; b = 4 liefert nur die Dimension. Die Signierung Q − P ist eine Wahl, keine Folge der Elimination. Das ist im Befund korrekt vermerkt.

## 5. Abgleich und Kontrollen
- **Validatoren:**
  - Kette: 57 Glieder.
  - Checkpointtests: 6/6.
  - knowledge validate: 70 Fäden, 85 Evidenzen, 1481 Mitgliedschaften, byte-identischer Rebuild.
  - R218-Historie (8 Archive) und CURRENT-R218 (1556 Module): alle PASS.
- **Ketten-Negativkontrollen (chain_negctl66):**
  - 11 Mutationen abgelehnt.
  - NC0 (Identität) akzeptiert.
  - NCG0 vakuös erkannt (p3bo noch nicht im Graph, erwartet).
  - NCI (restore-Skript) vom Kettenvalidator nicht erfasst, aber von CLEAN_VERIFY abgelehnt (clean file mismatch).
- **Axiom-Audit-Negativkontrollen:** 8/8 fail-closed abgelehnt; Positivkontrolle PASS.
- **CANDIDATE_INDEX:** 15/15 Hash und Zeile korrekt.
- **Guards:** status_lag 0.
- **Gate:** NOT_READY, Blocker `7bd97eec81950511` (unverändert).
- **Warnungsinventar:** 0/0 in allen Logs.

## 6. Für 3.0067
1. Phase3_0066 (EmbeddedGram, RelativeMoments) produktiv konfigurieren. Basis HOST_BASELINE_3.0066.json (`4db02aed…`). Export N11/T186/V353 und 9 Prämissenrecords/67 Binder aus 3.0065 übernehmen.
2. Green-Dualität (4a) als globalen Satz prüfen und, wenn tragfähig, formalisieren: DtN⁻¹ = Präfixüberlappung. Bestandsreuse TreeDirichlet/TwoStarSchur/FullLie prüfen, keine neue Matrixarithmetik.
3. Kontextfamilie g_N (4b) mathematisch einordnen. Keine Auswahl. Klären, welcher Rand (Rückwärtsende vs. Vorwärtsrand) in welchem Response-Kontext gemeint ist.
4. Phasenformulierung präzisieren (4c.1).
5. Offene Pflichten unverändert: Σ₁, SequenceLifting, Fan, N6 literal k=0, FR-ARI-007 B4, T19 wired, Momentanschluss an den tatsächlichen Operator, RUN2-B05-2.
