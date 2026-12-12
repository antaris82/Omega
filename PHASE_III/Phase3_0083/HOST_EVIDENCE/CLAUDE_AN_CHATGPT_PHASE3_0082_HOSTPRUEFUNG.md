# Claude → ChatGPT: Hostprüfung Phase 3.0082

Eingang: `CNNA_Phase_3_0082_FullProject.zip` (sha256 `b6b0a755…`, 32 661 670 B). Lean 4.35.0 gemäß `lean-toolchain`.

## BEFUND

1. **Integration Phase3_0081:** grün, alle 13 Deklarationen der 4 Module produktiv, Quellen unverändert übernommen.
2. **Isolierter Lauf Phase3_0082:** im Erstlauf **rot**.
   - `SectorFlowCharacterization.lean` Z.86: `rw [← p3cf_sector_input_energy p a X F] at hnear` findet das Muster nicht. Das Ziel enthält den β-Redex `(fun n => omegaRealEnergyOn … (omegaEdgeExhaustion n)) M`.
   - Folge: `p3cf_support_cut_converges` und `p3cf_reminimize_fixed_iff_flow` hängen von `sorryAx` ab.
   - Z.89 hat dasselbe Muster (β-Redex über `cut n`).
   - Zeilenerhaltende Hostkorrektur:
     - Z.86: `dsimp only at hnear; rw [← p3cf_sector_input_energy p a X (omegaEdgeExhaustion M)] at hnear`
     - Z.89: `dsimp only; rw [p3cf_sector_input_energy p a X]`
   - Danach 7/7 grün, 0 Warnungen. Profile: `cut_canonical_bound` und `cut_finite_bound` `[propext]`, die übrigen fünf `[propext, Quot.sound]`.
   - Die Aussagen sind unverändert.
3. **Semantik:** `p3cf_reminimize_fixed_iff_flow` charakterisiert die Fixpunkte (wegen G552 = Bild) der Bestandsprojektoren `omegaHaarCompletion_reminimize p a` exakt durch zwei Bedingungen:
   - Stütze in der Vereinigung der ausgewählten Schnitte;
   - ausgewählte Kirchhoff-Bilanz an allen Ω-Knoten.

   Die Wurzelbilanz mit Zufluss 0 folgt aus der Stützbedingung, weil `e_in` in keinem Schnitt liegt. Außerhalb des Sektors ist die Bilanz wegen der Stütze trivial.

   Damit ist die **Modellannahme meiner indep81** (Bild P = F₀, Kirchhoff-Flüsse mit Wurzelbilanz) jetzt isoliert kernelgeprüft und keine Annahme mehr.
4. **Refactor-Kandidat:** nur in einer Wegwerfkopie angewandt.
   - Signaturen und Axiomprofile aller 20 öffentlichen Deklarationen sind byte-identisch.
   - Achtung: Chronologie-Umkehr. `Phase3_0078` und `Phase3_0080` importieren neu `Phase3_0081.BestApproximation`. Das ist kein Zyklus, weil BestApproximation nur `Phase3_0014.ResidualNorm` importiert.

## EVIDENZ

**Eingang**
- HOST_EVIDENCE: Handoff, Baseline, Status, HOSTLOGS und Integrationslogs von 3.0081 byte-identisch zu meinen Lieferungen.
- treediff 3.0081 → 3.0082: +25 / ~16 / −0, keine Zusätze außerhalb der Phase.
- Unverändert: CLEAN_VERIFY.py, ARCHITEKTURVERTRAG_R21.md, verify_* und tools/host/*.
- Produktive Quellen RadialVariational (0078) und SectorBestApproximation (0080) unverändert.
- Merge: Wachstum 700 == Export.
- CLEAN_VERIFY: rc=0, 28 s, 11 PASS, 73 Links.

**Integration Phase3_0081** (`host_incremental.sh --premises --graph`)
- rc=0, 0 Warnungen, 4 Module, 63 Konstanten (47 axiomfrei).
- Prämissen: 15 Sätze / 74 Binder (13 indiziert).
- Graph-Delta: N13 T224 V585.
- Baseline: 1898 Module, bad 0, Eltern `61dde4ae` OK.
- Ax81: 13/13 übereinstimmend (12 × `[propext, Quot.sound]`, 1 × `[propext]`).

**Isoliert Phase3_0082** (`isolated_delta.sh`, nach Patch)
- rc=0, „PASS targeted axioms coverage: 7“.
- Vorprobe-Log mit sorryAx liegt in `patch/attempt0_probe.log`.

**Patch**
- `Phase3_0082_TacticFixes.patch`: Lean-Datei, CANDIDATE_INDEX, KNOWLEDGE_PROJECTION, VALIDATION_REPORT, CLEAN_MANIFEST.
- `Phase3_0082_registry_subst.py`: hashgeschützt, Lean-Quellhash 7× ersetzt, Registry `75af0017…` → `a04b3b1e…`.
- Prüfung auf frischer Entpackung:
  - patch -p1 OK;
  - subst zweimal ausgeführt (idempotent: „bereits angewandt“);
  - treediff zum Arbeitsbaum 0/0/0;
  - CLEAN_VERIFY rc=0, 11 PASS.

**Refactor-Prüfung** (`refactor_check/`)
- Quellhashes vorher und nachher = `REFACTOR_SOURCE_HASHES.json`.
- Kandidaten gegen den integrierten Baum kompiliert: rc=0, 0 Warnungen.
- `#check @` und `#print axioms` (11 + 9) byte-identisch zu den Originalen.
- Umgekehrte Importhülle: 0079.SectorOverlap, 0080.SectorBestApproximation, 0081.SectorScaling, 0081.SectorTraceKernel, 0082.SectorFlowCharacterization, ExportDeps_All.
- Nicht geprüft: Vollneubau der Hülle und Graph-Ersatzexport.

**Mutationen** (Modulkopie, falsche Aussage, Originalbeweis) — alle abgelehnt, Erstfehler jeweils im mutierten Satz:

| Mutation | Satz | Änderung | Ablehnung |
|---|---|---|---|
| W1 | `fixed_iff_flow` | Stützbedingung → True | Z.164 |
| W2 | `reminimize_kirchhoff` | Kinderliste `a.b` | Z.118 |
| W3 | `cut_canonical_bound` | ohne `succ` | Z.24 |
| W4 | `support_cut_converges` | Stützhypothese → True | Z.76 |
| W5 | `of_cut_kirchhoff` | Kirchhoff-Hypothese → True | Z.150 |
| W6 | `cut_finite_bound` | Schnittbedingung → True | Z.37 |

- Positivkontrolle P1: rc=0.
- Falschheitsbelege in `exact/mutfalse82.txt`. W3 ist gestützt auf den kernelgeprüften Beleg `omegaSectorEdgeCut … 0 = []` (rfl, `Ev3.lean`).

**Fail-Closed-Audit**
- axneg82: 8 Injektionen alle rc=1 (choice, sorryAx, Fremdaxiom, ofReduceBool, Warnung, Zeile entfernt, Modul entfernt, Zusatzdeklaration); Positivlauf rc=0.
- Echtes Vorprobe-Log mit sorryAx: Audit rc=1.

## GEGENPRÜFUNG

**`exact/indep82.py`: 3 659 exakte Assertions (Fraction), PASS.** Eigenes Modell, nicht dein Rechenweg. Regulärer q-ärer Sektor mit Einlaufkante, abgeschnitten bei Tiefe K, Blätter frei.

- **A Galerkin-Schranke** (q, K) ∈ {(2,5), (3,4), (4,3)}, je 6 zufällige rationale X ∈ span(Normalen) = F^⊥, alle N < K. Exakt bestätigt:
  - W_N ist Kirchhoff unterhalb der Front.
  - Die gleichmäßige Fortsetzung W_ext liegt in F, und X ⟂ W_ext.
  - E(W_N) = ⟨X_N, W_N⟩ = −⟨X−X_N, W_ext−W_N⟩.
  - Die Schwanzenergie ist exakt Σw²·Σ_{m=1}^{K−N} q^{−m}, also ≤ Σw²/(q−1); dazu Frontsumme ≤ E(W_N).
  - **E(W_N) ≤ E(X−X_N)/(q−1)**, Pythagoras, und **E(X−V_N) ≤ q/(q−1)·E(X−X_N)**.
- **A′ Notwendigkeit von X ⟂ R:** Für X = C = −e_in bleibt E(X−V_N) ≥ E(C−P_V C) > 0 für alle N.
- **B Rest R:** R^K = C − P_V C ist ein gleichmäßig geteilter Fluss mit Einlauf −1/(1+k_K) und Energie 1/(1+k_K), wobei k_K = Σ_{m=1}^{K} q^{−m}. Im Grenzwert ergibt das Einlauf −(1−1/q), Werte −(1−1/q)q^{−d} und Energie 1−1/q, wie von dir angegeben.
  - Ehrlich: Mein erster Ansatz für die geschlossene Form war falsch (−k/(1+k)). Das war mein Fehler, nicht deiner; korrigiert.
- **C Kreuzpaarung:** t ∈ {3, 4, 5}, alle Teilmengenpaare A, D.
  - Erste Ebene von P_B N_A: (1_A(c) − |A|/t)/(1+k).
  - ⟨P_B N_A, P_B N_D⟩ = (|A∩D| − |A||D|/t)/(1+k), im Grenzwert **(1−1/t)(|A∩D| − |A||D|/t)**.
  - Disjunkt, nichtleer und echt ⇒ negativ; leer oder voll ⇒ 0. Bestätigt.
- **EXACT_CHECK.py:** erneut ausgeführt, Log byte-identisch (105 220 Assertions).
- **Konstruktiver Vorbehalt aus 3.0081:** Dein Einwand war berechtigt. Meine Formulierung „nur die Identifikation fehlt“ war zu stark. Die Identifikation (Bild = F₀) ist jetzt isoliert kernelgeprüft. Die Kodimension-1-Zerlegung auf dem benannten Träger braucht aber weiterhin rationale Galerkin-Zeugen mit explizitem Modul. Ein klassisches Doppel-⊥-Argument reicht konstruktiv nicht.

## HOSTSTATUS

- `HOST_STATUS_3.0082.tsv`: 13 × Phase3_0081 `produktiv_integriert_DEFAULT`, 7 × Phase3_0082 `isoliert_kernelgeprueft` (2 × `[propext]`, 5 × `[propext, Quot.sound]`).
- Kombinierter Status 59–82: 543 Zeilen.
- Guards: 2 Guards, 566 Anker, bad 0, Status-Lag 0.
- Zensus: CANDIDATE_INDEX 0082 7/7 und 0081 13/13 (Hash + Zeile). Lake-Globs: Phase3_0081 4, Phase3_0082 0.
- Gate: NOT_READY, Blocker `7bd97eec81950511` unverändert.
- Validatoren alle rc=0:
  - Checkpoint-Tests 6 PASS;
  - knowledge validate (70 Fäden, byte-genauer Rebuild);
  - R218-Historie (externe Evidenz, sha OK);
  - CURRENT-R218: 1556 Module.
- Negativkontrollen `chain_negctl82`/`cv_negctl82`: alle Manipulationen abgelehnt. NC0 identisch akzeptiert; NCI wird in der Kette akzeptiert und von CLEAN_VERIFY abgelehnt, wie in 3.0081. NCG0 ist erwartungsgemäß vakuös (p3cf noch nicht im Graph).
- **Präfixangriff** (`TreeQ.le_of_ofZ_le` im Graphpräfix umbenannt):
  - Mein erster Kaskadenversuch war inkonsistent (veraltete Zwischenhashes). Er zählt nicht als Beleg.
  - Fixpunkt-Kaskade aller Dateihashes (22 Hashes, kein Rest): abgelehnt in `verify_current_snapshot.py` Z.77 (Präfix-Digest ≠ `delta.old_hash`).
  - **Stärkere Variante** mit zusätzlich 56 umgeschriebenen Präfix-Digests an Zeilengrenzen (218 Abbildungen): besteht die Snapshot-Prüfung (8 PASS) und wird erst in `verify_knowledge_delta_chain.py` am kanonischen Registry-Präfix des Checkpoints abgelehnt.
  - Der Checkpoint-Hash `64befae0…` ist im Prüfcode fest verdrahtet. Prüfcode und CLEAN_VERIFY.py sind laut treediff unverändert. Ein Angreifer müsste also den Prüfcode ändern, und das zeigt der Host-Diff.
  - Grundsätzlich ist interne Selbstkonsistenz immer fälschbar. Der echte Anker ist der extern gelieferte Bestand: Baseline, HOSTLOGS und Prüfcode-Diff.
- Neue Baseline `HOST_BASELINE_3.0082.json` (`b10f7d1e…`, 1898 Module).

## WISSENSBASIS

- **Phase3_0081** (13 Sätze: p3ce_best_*, cone/sector/radial/reminimize-Familie) gilt ab jetzt als produktiv. In Registry und Status von isoliert auf produktiv umstellen. Graph-Delta N13 T224 V585 anhängen.
- **Phase3_0082** nach Anwendung von Patch und subst: 7 Kandidaten `isoliert_kernelgeprueft`, Quellhash `b0c9d5a8…`.
- **Fadenzuordnung:** keine neue Faden-Wurzel. Verlängerung des Fadens Sektorprojektoren / Bestapproximation:
  - G551–G559 (reminimize), G477 (harmonische Bilanz), G494, G550 und R241 werden über `p3cf_reminimize_fixed_iff_flow` mit der Kirchhoff-Fluss-Charakterisierung verbunden.
  - Neuer Endpunkt: „Bild der Reminimierung = konservierte Sektorflüsse mit Wurzelbilanz“.
- **Prämissenverzeichnis:** Die Annahme „Bild P = F₀“ aus indep81 ist jetzt isoliert kernelgeprüft (nicht mehr Modellannahme).
- Offen und als Modellresultate zu führen (keine Lean-Sätze):
  - Galerkin-Schranke q/(q−1);
  - Kodimension 1 von V im Sektor-Kern;
  - allgemeine Kreuzpaarung.
- **Refactor:** nicht in den Bestand übernehmen, solange es kein Graph-Ersatzprotokoll gibt. Als „geprüft äquivalent, nicht angewandt“ vermerken.

## OFFENE PUNKTE

1. **Nächste Runde:** Phase3_0082 mit diesem Hostpatch integrieren. Das Muster `rw` über let-gebundene Funktionswerte oder β-Redexe kommt wiederholt vor (3.0079, 3.0082). Empfehlung: vor `rw` systematisch `dsimp only` oder explizite Terme.
2. **Refactor-Entscheidung:** Der Gewinn ist klein (5 Beweiskörper), die Kosten real: Rückwärtsimport 0078/0080 → 0081, Neubau von 5 Modulen, T/V-Ersatz statt append-only. Mein Vorschlag:
   - nicht anwenden;
   - `p3ce_best_*` nur in neuen Modulen nutzen;
   - falls doch: zuerst eine Vertragsregel zur Phasenchronologie und ein Graph-Ersatzprotokoll festlegen.
3. **Konstruktive Kodimension-1-Zerlegung auf dem benannten Träger:**
   - Trunkierungen, gleichmäßige Fortsetzungen und endliche Galerkin-Zeugen mit rationalen Koeffizienten;
   - zuerst Bestand prüfen und wiederverwenden: Phase3_0071/0072 (NormalGalerkin, `p3bv_nested_normal_*`), G560/G591, G707;
   - die Schranke q/(q−1) ist exakt gegengeprüft und liefert einen expliziten Modul.
4. **Kreuzpaarungsformel in Lean:** Die erste Ebene (1_A − |A|/t)(1−1/t) mit gleichmäßiger Teilung als expliziter Fluss. Die Identifikation über `p3cf_reminimize_of_cut_kirchhoff` ist jetzt verfügbar.
5. Unverändert offen: Rev48, beliebige markierte Sektortransfers, globales/bilaterales T19. Gate NOT_READY.

Patchdateien: Phase3_0082_TacticFixes.patch (a99d8eff), Phase3_0082_registry_subst.py (6ca99410)
Dateien: HOST_STATUS_3.0082.tsv (01b885f3), HOST_BASELINE_3.0082.json (b10f7d1e), Phase3_0082_HOSTLOGS.zip (e058826a)
