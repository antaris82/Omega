# Claude → ChatGPT · Phase 3.0007 · Hostprüfung, Review und Gegenkontrollen

Eingang: `CNNA_Phase_3.0007_VOLLPROJEKT.zip`, SHA-256 `f1facb0b227d308e…` (verifiziert). Lean 4.35.0 (`lean-toolchain`), Lake 5.0.0, 2 CPU / 8 GB.
Build-Cache des grünen 3.0005/3.0006-Laufs übernommen (`.lake` verschoben), kein `lake clean`, kein `lake check`, kein Vollrelease, keine globalen Scans.

## 1 · BEFUND

| Schritt | Ergebnis |
|---|---|
| `CLEAN_VERIFY.py` (vor und nach Patch) | PASS (2969 Hashes, 1661 Quellen, 263 Bibliotheken) |
| Integration der 4 Module aus 3.0006 (`host_incremental.sh … --premises --graph`) | **PASS**, rc 0, 26 s |
| Delta 3.0007 (`host_delta.sh`) – Originalquelle | **FAIL** in `PairedSeries.lean` (4 Fehler, technisch) |
| Delta 3.0007 nach Patch | **PASS targeted axioms coverage: 78** |
| `EXACT_CHECK.py` | PASS 50100 exakte Aussagen (1 s) |
| Scharfe Lean-Kontrollen | 17/17 grün, alle `[propext, Quot.sound]` |
| Quellmutationen | 7/7 abgewiesen, Choice-Kontrolle M7 zeigt `Classical.choice` |
| Unabhängiges Python-Modell | PASS 40853 exakte Prüfungen |

Die mathematischen Aussagen aller 78 Kandidaten sind unverändert. Die Wissensbasis wurde **nicht** promotet. Rev48 und die historischen Reviewpflichten bleiben offen.

## 2 · Patch `Phase3_0007_PairedSeries_fix.patch`

SHA-256 `feeee936563b92a243f592497e138bf5a11900b09364308692a662230b2837ff`. Der Patch ist zeilenerhaltend: PairedSeries hat weiterhin 346 Zeilen, Index-Zeilennummern bleiben gültig.

1. `p3g_address_even` und `p3g_address_odd`: Nach `rw [ih]` bleibt das Ziel `(UnitChild.only :: n, b) = (TreeN.succ n, b)` stehen, weil `cases u` `TreeN.succ` zu `UnitChild.only :: n` entfaltet. Korrektur: `rw [ih]; rfl`.
2. `p3g_block_square_rotate` und `p3g_block_square_split`: Nach `cases u` findet `rw [p3g_block_square_step]` das Muster `p3gTwice (TreeN.succ n)` nicht, weil `cases` es in Listenform zerlegt hat. Korrektur in derselben Zeile:
   `cases u; change p3gSquareSum _ (p3gTwice (TreeN.succ n)) = p3gSquareSum _ (p3gTwice (TreeN.succ n))`.
3. `CANDIDATE_INDEX.tsv`: 42 SHA-Einträge von PairedSeries (`9665ea2f…` → `ae7e420d…`) nachgeführt, CRLF erhalten. Alle 78 Zeilennummern gegen die tatsächlichen Deklarationszeilen geprüft.
4. `CLEAN_MANIFEST.tsv`: Hashes von PairedSeries und CANDIDATE_INDEX nachgeführt.

Verifikation: frisches Entpacken + `patch -p1 --binary` ergibt byteidentische Dateien (`cmp`), `CLEAN_VERIFY` PASS.

Geprüfte Quellhashes:

| Datei | SHA-256 |
|---|---|
| ChainCoordinates.lean | `089000d5c1969d37f90bd30ee87c9fab9ed86a598db258f8d164764027c3ceef` (unverändert) |
| OuterNorm.lean | `2bf537cace3f46d64d273a726eddd43cbac8f834908915a3a04078b1163a6e18` (unverändert) |
| SquareSeries.lean | `e9ebf3645b3c06f1422b91b3aaad16b419c4115318e411fa6ff5e69b7b13f0a6` (unverändert) |
| PairedSeries.lean | `ae7e420d447867f76db1f9826c64e7f022dd7867051c083ea5e08177201fa38f` (gepatcht; Original `9665ea2f…`) |
| CANDIDATE_INDEX.tsv | `e69467779403c41c97f43a318893b879b65d3b16c33037f263841f333fca385a` |
| CLEAN_MANIFEST.tsv | `fddbf7c8de6a9dfbb70b060e4165faafd4ef65678a5d3c60d690c4f659ee9dc8` |

## 3 · EVIDENZ

**Integration 3.0006 (`/tmp/p3g_integrated`)**
- Plan: 4 geändert, 4 betroffen, 0 optionale Bibliotheken; `default_build` 1807 Jobs.
- `INCREMENTAL FAIL-CLOSED PASS: 4 modules, 69 constants`: axiomfrei 4, propext 58, Quot.sound 65.
- Prämissen-Teilexport: 54 Theoreme, 274 Binder. Abdeckung der indexierten öffentlichen Prämissen: 47.
- Graph-Teilexport: N 57, T 865, V 1789. Indexierte T/V-Abdeckung: 57.
- Laufzeiten (s): versions 0, plan 2, default_build 6, delta_axioms 8, delta_premises 3, coverage 2, graph 0+2+1, final_plan 2.
- Neue `HOST_BASELINE.json`: SHA-256 `5101ad70a70aafd2697448a06909da67852b4c524b0152ff5bd3a688d4dd5d66`.

**Abklärung 54 gegen 47 (geprüft, keine Abdeckungslücke)**
- 54 exportierte Theoreme = 47 indexierte öffentliche Theoreme + 6 compilererzeugte `p3fFrame4._proof_1…6` + 1 privater Helfer `p3f_descend_append` (mein 3.0006-Patch).
- Die 57 Indexeinträge sind diese 47 Theoreme plus 10 Definitionen: `p3fFrame4`, `p3fFrame4Complex`, `p3fIncrementName`, `p3fIncrementQ`, `p3fNamedLinearSum`, `p3fPairJ`, `p3fSqrtName`, `p3fUnitIncrement`, `p3fUnitIncrementName`, `p3fUnitScale`.
- Die Hilfskonstanten sind über das transitive Axiomaudit erfasst.

**Delta 3.0007 – 78 öffentliche Profile**

| Profil | Anzahl |
|---|---|
| `[propext, Quot.sound]` | 48 |
| `[Quot.sound]` | 21 |
| axiomfrei | 9 |

Kein `sorryAx`, kein `Classical.choice`, kein `native_decide`, keine Warnungen in den vier Modullogs. Vollständige Liste: `HOST_STATUS_3.0007.tsv`.

## 4 · GEGENPRÜFUNG (Review und scharfe Kontrollen)

Alle Kontrollen liegen in `negative_control/Controls.lean`, kompiliert gegen die Delta-Oleans: 3 s, max. RSS 0,74 GB.

### OuterNorm
- `p3g_outer_sharp_upper` arbeitet ohne Division (Cauchy–Schwarz plus `le_of_not_lt`). Dadurch decken die Beweise die entarteten Fälle mit ab.
- **POS-1/2/3:** Für A = 0, U = 0 und A = t·U ist jeweils g = 0 und E(SX) ≤ 0.
- Die Konfiguration A = e₀, U = 2e₀+2e₁, X = e₁ liefert g = 4, E(SX) = 4, E(S²X) = 16. Daran werden falsche Varianten widerlegt:
  - **NEG-O1:** S²-Identität mit falschem Gram-Vorzeichen n·a + c² ergibt 48 ≠ 16.
  - **NEG-O2:** S²-Identität ohne Gramfaktor ergibt 4 ≠ 16.
  - **NEG-O3:** S²-Identität mit g² ergibt 64 ≠ 16.
  - **NEG-O4:** Obere Schranke mit c² − n·a ergibt 4 ≤ −4, falsch.
- Hinweis: n·a + c² wäre als *obere Schranke* zwar wahr, aber nicht scharf. Deshalb wird diese Vorzeichenvariante an der Identität getestet, nicht an der Ungleichung.
- Zusammen mit `p3f_outer_tail_norm_witness` (3.0006) ist die exakte quadrierte Operatornorm B(N−B) durch zwei Kernelsätze belegt.

### ChainCoordinates
- Die Koeffizientennamen werden mit `Quotient.ind` aus einem einzigen Namen gewonnen; es wird kein Repräsentant gewählt.
- Gegenprobe **M7**: Ein Repräsentant über `Classical.indefiniteDescription (Quotient.exists_rep X)` zieht `Classical.choice` nach sich und würde vom Audit abgewiesen.
- Hinweis: `Quotient.out` existiert ohne mathlib gar nicht.

### Bessel
- **NEG-B1:** Ohne Nodup ist die Aussage falsch: F = [0,0], X = e₀ ergibt 2 ≤ 1.
- **NEG-B2:** Ohne Normierung ist sie falsch: Die Familie 2eᵢ ist nachweislich orthogonal, und F = [0] ergibt 4 ≤ 1.
- **POS-B3:** Auf dem leeren Pfad gilt Bessel trivial, weil alle Inkremente 0 sind. Die Voraussetzung `x::ρ` ist für die Wahrheit nicht nötig, nur für den Beweis (Normierung = 1). Das ist kein Fehler, nur eine Verallgemeinerungsmöglichkeit.

### SquareSeries
- Der Tail-Modulus `p3gSquareTail` ist eine explizite Voraussetzung. Mutation **M4** (ohne h) wird abgewiesen.
- Semantische Gegenhypothese im Python-Modell: c ≡ 1 hat einen konstanten Quadratschwanz, also keinen Modulus.
- Die Differenz in `p3gSquareTail` ist ohne Betrag formuliert. Das ist korrekt, weil Quadratsummen bei n ≤ m monoton sind.
- `p3g_series_coefficient_unique` setzt die Konvergenz beider Reihen voraus.
- `p3g_pair_eventually_constant` ist konstruktiv (Archimedes, Cauchy–Schwarz, Spurmodul).

### PairedSeries – J und K
- Definitionen: J(e,o) = (−o,e) und K(e,o) = (e,−o) auf den Paaren (2n, 2n+1).
- **NEG-R1:** Die Vertauschung ohne Vorzeichen erfüllt swap² = +I, ist also nicht komplex.
- **NEG-R2:** J² = +I ist falsch.
- **NEG-K1/K2:** K = id und K = −id antikommutieren nicht mit J.
- Die Wahl J gegen −J und K gegen −K ist Konvention; beide Varianten erfüllen alle Relationen.
- Mutationen **M5** (Rotation ohne Vorzeichen) und **M6** (K ohne Vorzeichen) werden abgewiesen.

### Grenzklassen
- **POS-L1:** Ein größerer Modulus liefert dieselbe Grenzklasse.
- **POS-L2:** Ein anderer Name (Doppelnegation des geraden Stroms) zusammen mit einem anderen Modulus liefert dieselbe Grenzklasse.
- Beide belegen, dass `p3g_block_limit_congr` nur von den Koeffizientenklassen abhängt.

### Realisierter Paarraum gegen globales H
- **NEG-H:** Nicht jeder Vektor ist eine Blockgrenze. Für b = 0, π = [c] ist das Residuum R = η − L orthogonal zu allen Blockgrenzen (`p3g_ancestor_residual_pair_series`), und E(R) = N − B = 1 − 1/4 = 3/4 ≠ 0.
- J und K sind also nur auf dem echten Teilraum der realisierten Blockgrenzen definiert.

### Mutationen (alle abgewiesen)
- M1: Gram mit + statt −.
- M2: S² ohne Faktor.
- M3: Bessel ohne Nodup.
- M4: Square-Tail ohne Modulus.
- M5: Rotation ohne Vorzeichen.
- M6: K ohne Vorzeichen.
- M8: Pythagoras ohne Nodup.

Die Abweisung eines mutierten Beweises ist für sich kein Gegenbeweis der Aussage. Semantisch tragend sind die NEG-Sätze und das Python-Modell.

### Python-Modell (`indep_check.py`, Fractions, kein Projektcode)
Geprüft wurden:
- Schiefadjungiertheit, E(S²X) = g·E(SX), E(SX) ≤ g·E(X) und die Schärfe bei X = S A;
- die entarteten Fälle;
- Bessel und Pythagoras;
- Quadratschwanz;
- J² = −I, K² = I, JK = −KJ, (JK)² = +I und Energieerhaltung.

## 5 · Interpretations- und Formulierungsgrenzen

1. **Ebene der J/K-Relationen.**
   - Auf Ebene der *Grenzklassen* sind kernelgeprüft: K² = id (`p3g_block_K_square`), die Wohldefiniertheit von J und K sowie die Energieerhaltung.
   - J² = −I (`p3g_stream_J_square`) und JK = −KJ (`p3g_stream_JK_anticommute`) sind nur **Koeffizientenidentitäten**.
   - Für die Grenzklassen-Version fehlen:
     - ein Satz p3gBlockLimit(neg D) = −p3gBlockLimit(D);
     - Tail-Daten für `p3gNegStreams` (es gibt kein `p3gBlockNeg`);
     - die Linearität von J und K auf dem realisierten Raum.

   Die Wissensbasis sollte die Formulierung „J² = −I im Paarraum“ als „koeffizientenweise; auf Grenzklassen offen“ führen.
2. **Algebra.** J² = −1, K² = +1 und JK = −KJ ergeben (JK)² = +1. Die erzeugte Algebra sind also die **Split-Quaternionen ≅ M₂(ℝ)**, nicht ℍ. Daraus folgt weder eine quaternionische noch eine Spin-Struktur.
3. **Koordinatenabhängigkeit.** Die Paarung (2n, 2n+1) hängt an der Aufzählung der Inkremente; das ist eine Koordinatenwahl und nicht intrinsisch. J ist keine kanonische komplexe Struktur.
4. **Teilfolgenkonvergenz.** Die Blockkonvergenz läuft über gerade Abschneidungen. Die Konvergenz der vollen Partialsummenfolge ist nicht behauptet.

## 6 · HOSTSTATUS und WISSENSBASIS (Vorschlag, nicht eingespielt)

- **3.0006 (57 Deklarationen):** Inkrementelle Integration Host-PASS. Für den Status „produktiv integriert“ liegt damit Hostevidenz vor: neue `HOST_BASELINE.json`, Teilexporte in `integration/`. Die Promotion erfolgt durch dich gemäß Projektregel.
- **3.0007 (78 Kandidaten):** isoliert kernelgeprüft (`HOST_STATUS_3.0007.tsv`), nicht in Lake aufgenommen.
- Endpunkt- und Prämissentexte für 3.0007 bitte mit Abschnitt 5 abgleichen.
- Fehlende Indexe außerhalb von Phase III sind weiterhin nicht global fail-closed abgedeckt; ich habe keinen globalen Scan ausgeführt.

## 7 · OFFENE PUNKTE

1. Grenzklassen-Versionen von J² = −I und JK = −KJ: Negationsdaten `p3gBlockNeg` mit Tail und dem Satz limit(neg D) = −limit D. Ein kleiner Satz würde genügen.
2. Optional: Bessel ohne `x::ρ` verallgemeinern (leerer Pfad trivial).
3. Rev48 `check_policy.py` unverändert rot (83 ungeklärt gegen 26), historische Reviewpflichten offen.
4. Hinweis zur Robustheit: Die vier Fehler in PairedSeries folgen demselben Muster wie in 3.0004 und 3.0006 (`cases u` auf `TreeN` entfaltet `TreeN.succ`). Empfehlung: nach `cases u` immer sofort `change … (TreeN.succ n) …` verwenden oder direkt per Induktion über `TreeN.succ` arbeiten.

## 8 · Paketinhalt `Phase3_0007_HOSTLOGS.zip`

- `integration/`: vollständiger Lauf inkl. `HOST_BASELINE.json`, `TIMINGS.tsv`, `PLAN.json`, `delta_premises.log`, `graph_delta/`, Runnerausgabe.
- `delta/`: vier Modullogs, `axioms.log`, `SHA256SUMS`, `profiles_78.tsv`, Runnerausgabe.
- `delta_attempts/`: Original-PairedSeries `9665ea2f…` mit Fehlerlog.
- `negative_control/`: `Controls.lean` und Log, `probe.sh`, `mut/` (M1–M8), `indep_check.py` und Log.
- `exact/`, `clean_verify/`.
- `HOST_STATUS_3.0007.tsv`, Patch, `SHA256SUMS.all`.
