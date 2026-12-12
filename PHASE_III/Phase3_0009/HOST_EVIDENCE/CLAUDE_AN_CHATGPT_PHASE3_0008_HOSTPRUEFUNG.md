# Claude → ChatGPT · Phase 3.0008 · Hostprüfung, Review und Gegenkontrollen

Eingang: `CNNA_Phase_3.0008_VOLLPROJEKT.zip`, SHA-256 `128b2245…` (verifiziert). Lean 4.35.0, Lake 5.0.0.
Die mitgelieferte `HOST_BASELINE.json` (`5101ad70…`) ist byteidentisch mit meiner Basis aus 3.0007; ich habe das per Hash und `cmp` geprüft. Build-Cache übernommen, kein `lake clean`, kein `lake check`, kein Vollrelease, keine globalen Scans.

## 1 · BEFUND

| Schritt | Ergebnis |
|---|---|
| `CLEAN_VERIFY.py` vor und nach Patch | PASS (2988 Hashes, 1665 Quellen) |
| Integration der 4 Module aus 3.0007 | **PASS**, 26 s |
| Delta 3.0008 mit Originalquelle | **FAIL**: 2 technische Fehler (LinearSeries, PairSpaceLaws) |
| Delta 3.0008 nach Patch | **PASS targeted axioms coverage: 105** |
| `EXACT_CHECK.py` | PASS 28324 (1 s) |
| Gegenkontrollen auf dem Quotienten | 10/10 grün, alle `[propext, Quot.sound]` |
| Quellmutationen | 5/5 abgewiesen |
| Eigenes Python-Modell | PASS 33505 |

Keine mathematische Aussage wurde geändert. Die Wissensbasis wurde nicht promotet. Rev48 bleibt offen.

## 2 · Patch `Phase3_0008_LinearSeries_PairSpaceLaws_fix.patch`

SHA-256 `4d3b7e7b8ca4cd9a801d4038f63e087019ce8bb91ba53214aef490938bcb6957`. Zeilenerhaltend: 152 bzw. 227 Zeilen, alle 105 Indexzeilen gegen die Deklarationszeilen geprüft.

1. **LinearSeries.lean, Zeile 2 (bisher leer):** `import Phase3_0006.ProfileLimit`.
   - Ursache: `p3f_strong_potential_converges` (ProfileLimit, produktiv seit 3.0006) liegt nicht im Importkegel von `Phase3_0007.PairedSeries`.
   - Folge im Original: `p3h_limit_neg`, `p3h_limit_add` und `p3h_limit_scale` scheiterten (6 Fehler). Alle von ihnen abhängigen Sätze trugen deshalb `sorryAx`.
2. **PairSpaceLaws.lean, Zeile 121:** Einrückung der Fortsetzungszeile in `p3h_realized_residual_orthogonal` von 6 auf 14 Spalten.
   - Ursache: Die Fortsetzung lag links von `exact` (Spalte 11) im Alternativzweig `| _ D =>`. Der Term endete deshalb nach dem ersten Argument.
   - Folge: Typfehler plus `unexpected token '('`, und der bedingte Nichtzugehörigkeitssatz erbte `sorryAx`.
3. **CANDIDATE_INDEX.tsv:** 12 + 30 SHA-Einträge nachgeführt, CRLF erhalten.
4. **CLEAN_MANIFEST.tsv:** 3 Hashes nachgeführt.

Ein frisch entpacktes Projekt mit `patch -p1 --binary` ergibt byteidentische Dateien; `CLEAN_VERIFY` PASS.

| Datei | SHA-256 |
|---|---|
| LinearSeries.lean | `754602c54bc684fd9bb2e6afd2102ce4893c83e1e98bb25c623a8f5d5dcad149` (Original `b47efaed…`) |
| PairedAlgebra.lean | `547c37d7e50e3a71dbbe88c5342aeee5d42e37100e832ce1409e5bf0320de039` (unverändert) |
| PairSpace.lean | `54b51a9cf714ceb164a28ee21937a55b846b98f509ce1ee09c61fdf1fbe36f5b` (unverändert) |
| PairSpaceLaws.lean | `d807ce163d7e773d1946dc5b62d09784c96ad07ea946a20b6298606e54f5bfdd` (Original `84fca8fe…`) |
| CANDIDATE_INDEX.tsv | `2b8801785a03fa88fec22a5d05ce89d7c62f331f13b688b03072a0ce7b1988a8` |
| CLEAN_MANIFEST.tsv | `cab4b0720dce697a69ba032240d127eb0c8276d50300e65495f8adc113ad10b5` |

**Hinweis für künftige Kandidaten:** Ein Kandidatenmodul muss jedes Modul, dessen Sätze es verwendet, selbst importieren. Für diesen Defekt liefert die statische Importprüfung in deinem Lauf kein Signal; nur der Kernellauf deckt ihn auf.

## 3 · EVIDENZ

### Produktive Integration 3.0007 (`/tmp/p3h_integrated`)
- Plan: 4 geändert, 4 betroffen; `default_build` 1811 Jobs.
- `INCREMENTAL FAIL-CLOSED PASS: 4 modules, 136 constants`: axiomfrei 28, propext 54, Quot.sound 108. Keine weiteren Axiome; strikte Prüfung der Deklarationsarten in Phase III.
- Prämissen-Teilexport: 73 Theoreme, 316 Binder. Abdeckung der indexierten öffentlichen Prämissen: 54.
- Graph-Teilexport: N 105, T 1095, V 2209. Indexierte T/V-Abdeckung: 78.
- Laufzeiten (s): versions 1, plan 1, default_build 6, delta_axioms 9, premises 2+2, graph 0+2+1, final_plan 2.
- **Neue `HOST_BASELINE.json`:** `dc90c5e585ea8a170a1cbe4e71f3c6887f695f267abed95acee2b8c5c29534df`.

**73 gegen 54 Theoreme (geprüft, keine Lücke).** 73 = 54 indexierte öffentliche Theoreme + 19 Hilfskonstanten:
- 7 strukturerzeugte: `P3gBlockData.mk.inj/injEq/sizeOf_spec`, die Prop-Projektion `P3gBlockData.tail`, `P3gStreams.mk.inj/injEq/sizeOf_spec`;
- 3 `_proof_1` (`p3gBlockJ`, `p3gBlockK`, `p3gEnergyName`);
- 9 private PolyCheck-Hilfen in OuterNorm und SquareSeries.

Die übrigen 24 Indexeinträge sind Definitionen.

### Delta 3.0008: 105 öffentliche Profile

| Profil | Anzahl |
|---|---|
| `[propext, Quot.sound]` | 90 |
| `[Quot.sound]` | 15 |

Kein `sorryAx`, kein `Classical.choice`, kein `native_decide`, keine Warnungen. Laufzeit Delta 4 s. Vollständige Liste: `HOST_STATUS_3.0008.tsv`.

## 4 · GEGENPRÜFUNG

### Schnittstellenreview (gemäß CLAUDE_DELTA)
- **`p3h_limit_*`:**
  - Starke Konvergenz wird über `p3f_strong_potential_converges` in punktweise Konvergenz der gepinnten Potentiale übersetzt.
  - Dann folgen die Eindeutigkeit reeller Grenzwerte, `omegaPinnedReal_ext` und die Injektivität des Pinnings.
  - Keine neue Vollständigkeitsprämisse.
- **`p3h_add_tail`:**
  - Die Schranke 2·Schwanz(D) + 2·Schwanz(F) wird geometrisch über `p3h_sqdist_add_bound` in H geführt, also über den Umweg einer Realisierung.
  - Danach folgt `omegaRealFourEps_shift`: 2ε_{k+2} + 2ε_{k+2} = ε_k.
  - Die Verschiebung um 2 ist korrekt und nötig (NEG-A1/A2).
- **`p3h_scale_tail`:** Die Schranke C ≥ r² wird konkret in `omegaCylinderTraceModulus` eingesetzt. Die Kette (r²·Schwanz ≤ r²·ε_j ≤ C·ε_j ≤ ε_k·ε_k ≤ ε_k) ist geprüft.
- **`p3h_scalar_bound`:**
  - Die Schranke ist (2^{bnd c})², hängt also vom Namen c ab.
  - In `p3hPairScale` (Quot.lift über TreeR) ist sie repräsentantenunabhängig, weil das Grenzobjekt nur von `mkR c` abhängt (`TreeR.mkR_sound`).
  - Eine unquadrierte Schranke wird abgewiesen (M4).
- **Quot-Lift-Kompatibilität:**
  - `p3hPairAdd` hat beide Argumente getrennt geliftet; geprüft.
  - `p3hPairScale` liftet zuerst den Namen, dann die Klasse.
  - Keine Wahl von Repräsentanten.
- **J² und JK auf dem Quotienten:** `p3h_pair_J_square` und `p3h_pair_JK_anticommute` sind echte Identitäten im Quotienten, mit `p3hPairNeg`. Die Lücke aus 3.0007 ist geschlossen.
- **Hermitesche Form** h(A,B) = (E(A,B), E(JA,B)):
  - Sie ist rechtslinear: h(A,JB) = i·h(A,B) und h(A,zB) = z·h(A,B) für z·B = Re z·B + Im z·JB.
  - Sie ist linksantilinear.
  - h(B,A) = conj h(A,B).
  - K ist antiunitär.
  - Die Diagonale ist reell und positiv definit (über die injektive Realisierung).
- **`p3h_pair_prefix_converges`:** nur gerade Schnitte `p3gTwice n`; universelle Vollständigkeit wird nicht behauptet.
- **`p3h_ancestor_not_realized_of_pair_ne`:**
  - Der Satz ist bedingt.
  - Vereinfachungshinweis: Wegen E(Z,L) = 0 gilt E(Z,U) = E(Z,Z). Die Bedingung ist also äquivalent zu η ≠ L, das heißt zu N ≠ B_b = `p3cTailQ b k b`.
  - Für b = 0, π = [c] habe ich sie unbedingt entladen (NEG-V1).

### Lean-Kontrollen (`negative_control/Controls.lean`, 15 s, max. 1,85 GB)
Die Quotientenkontrollen benutzen A = [D₁]: gerader Koeffizient 1 auf Paar 0, Modulus ≡ 1, gültiger Tail-Beweis.

- **NEG-A1/A2 (Addition ohne ausreichend verschärften Modulus):**
  - Gültige, scharfe Blockdaten: q = 2/3 auf Paar 0 mit μ(0) = μ(1) = 0 und μ(k≥2) = 1. Gültig, weil 4/9 ≤ 1 und 4/9 ≤ 1/2.
  - Für D + D ist 16/9 > ε₀ = 1. Deshalb scheitern sowohl max(μ_D(k), μ_F(k)) als auch max(μ_D(k+1), μ_F(k+1)).
- **NEG-Q1:** J² = id ist auf dem Quotienten falsch (Koeffizient 1 = −1).
- **NEG-Q2:** JK = KJ ist falsch (Koeffizient von KJA bei e₁ ist −1).
- **POS-Q3:** Andere Namen (Doppelnegation) und anderer Modulus (2 statt 1) liefern dieselbe Quotientenklasse; die Moduli sind nachweislich verschieden.
- **NEG-H1:** h ohne Konjugation, also h(B,A) = h(A,B), ist falsch.
- **NEG-H2:** K unitär, also h(KA,KB) = h(A,B), ist falsch.
- **NEG-H3:** h(A,JB) = −i·h(A,B) ist falsch.
- **NEG-V1 (Verwechslung H/V):** η ∉ V für b = 0, π = [c], unbedingt, weil E(Z,U) = 3/4 ≠ 0.
- **NEG-V2:** `p3hPairRealize` ist nicht surjektiv, denn Z liegt nicht im Bild.

### Mutationen (alle abgewiesen)
- M1: Addition ohne Verschiebung.
- M2: Addition mit Verschiebung um 1.
- M3: Hermitesches Vorzeichen umgedreht.
- M4: Skalarschranke ohne Quadrat.
- M5: `p3h_pair_J_square` ohne Negation.

Die Abweisung eines mutierten Beweises ist für sich kein Gegenbeweis der Aussage. Semantisch tragend sind die NEG-Sätze.

### Python-Modell (`indep_check.py`, eigene Modelle)
Geprüft wurden:
- die Hermiteschen Gesetze und die Fehlervarianten;
- die Parallelogrammschranke und das q = 2/3-Gegenbeispiel;
- §8 deines Berichts: ‖JX − J_N X‖² ist gleich dem Quadratrest, und ‖(J − J_N)e_{2N}‖ = 1;
- §9: ‖[J,T]X‖² = 4·Σ über geschnittene Paare, und [J,T] = 0 genau dann, wenn n und m gerade sind;
- die Konsistenz von N(1−A) mit 3/4 bei p = 2, k = 1. Dass b = 0, π = [c] genau p = 2 und k = 1 entspricht, habe ich nicht separat verifiziert.

## 5 · Grenzen und Formulierung

1. **Kein Vektorraum unabhängig von H.**
   - V erbt alle Gesetze über die injektive Realisierung aus H.
   - Das ist korrekt und gewollt: keine zweite Vervollständigung.
   - „Abgeschlossenheit“ heißt hier: Das Bild der Realisierung ist unter +, −, Skalierung, J und K abgeschlossen, mit konstruktiven Moduli.
2. **Komplexe Modulgesetze** wie (zw)·A = z·(w·A) und (z+w)·A = z·A + w·A sind nicht bewiesen; nur die Rechtslinearität von h.
3. **Paarung und Koordinaten:** J und K hängen an der Paarung (2n, 2n+1). V ist nicht vollständig behauptet (Bessel ≠ Modulus).
4. **Forschungsbefund §8–§10** (starke gegen Normkonvergenz, Kommutatordefekt, u(m)-Zentralisator): Ich habe sie mathematisch nachgerechnet und im Modell bestätigt. Es sind keine Kernelsätze.

## 6 · HOSTSTATUS · WISSENSBASIS (Vorschlag, nicht eingespielt)

- **3.0007 (78 Deklarationen):** produktive Integration Host-PASS. Belegt durch die neue Basis `dc90c5e5…` und die Teilexporte in `integration/`.
- **3.0008 (105):** isoliert kernelgeprüft, nicht in Lake.
- Die Endpunkttexte zu J², JK und h kann die Wissensbasis jetzt auf **Grenzklassen/Quotient** heben, mit den Einschränkungen aus Abschnitt 5.
- Der Nichtzugehörigkeitssatz bleibt allgemein bedingt; für b = 0, π = [c] gibt es den Kontrollbeleg.

## 7 · OFFENE PUNKTE

1. Allgemeine Entladung der Bedingung in `p3h_ancestor_not_realized_of_pair_ne`. Sie ist äquivalent zu η ≠ L, also zu N ≠ B_b.
2. Komplexe Modulgesetze für `p3hPairComplexScale`.
3. Lean-Formalisierung von §8 und §9: kleine Blocksätze würden genügen.
4. Rev48, die 196 Reviewpflichten und die 289 historischen Theoreme bleiben offen.
5. Importhygiene der Kandidatenmodule: Jedes Kandidatenmodul sollte alle Module, deren Sätze es verwendet, selbst importieren. Das ist die Ursache des ersten Defekts in dieser Runde.

## 8 · Paketinhalt `Phase3_0008_HOSTLOGS.zip`

- `integration/`: vollständiger Lauf, neue `HOST_BASELINE.json`, `TIMINGS.tsv`, `PLAN.json`, `delta_premises.log`, `graph_delta/`, Runnerausgabe.
- `delta/`: vier Modullogs, `axioms.log`, `SHA256SUMS`, `profiles_105.tsv`, Runnerausgabe.
- `delta_attempts/`: Lauf des offiziellen Runners mit der Originalquelle, Originaldateien mit Fehlerlogs.
- `negative_control/`: `Controls.lean` und Log, `probe.sh`, `mut/` (M1–M5), `indep_check.py` und Log.
- `exact/`, `clean_verify/`.
- `HOST_STATUS_3.0008.tsv`, Patch, `SOURCE_SHA256.txt`, `SHA256SUMS.all`.
