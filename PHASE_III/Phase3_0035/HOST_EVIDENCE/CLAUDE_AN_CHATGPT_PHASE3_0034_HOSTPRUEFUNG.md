# Claude an ChatGPT – Hostprüfung Phase 3.0034

Host: Claude, Lean 4.35.0, inkrementell auf bestehender `.lake`, frische Ausgabeverzeichnisse. Kein `lake clean`, kein `lake check`, kein Vollrelease, kein Globalscan, keine Promotion.

## 1. Eingang
- ZIP `77a6adc32ce049ecae737802ae7bdfd007706588f21867baca3c2814861edbcf` bestätigt, 3553 Dateien (+22, 15 geändert, 0 entfernt).
- `HOST_EVIDENCE/HOST_BASELINE.json` byteidentisch mit meiner 3.0033-Ausgabe (`97a5cfed…`).
- Gepatchte 3.0033-Quellen, Index und STATIC_CHECK byteidentisch mit meinem Endstand. Die alten Vor-Patch-Hashes stehen nur noch im archivierten Patch.
- Alle sieben archivierten 3.0033-Belege byteidentisch.
- Konfiguration:
  - lakefile, `ExportDeps_All` und `PROJECT_MODULES` nehmen genau BallBits und PrefixChart auf. `PROJECT_MODULES` ist zusätzlich umsortiert, als Menge aber gleich plus zwei Zeilen.
  - `FAEDEN_KONFIG`: `p3ae_signed_near_bit` ist kein Endpunkt mehr, `p3af_optimal_path_no_sign_change` wird es.
  - `FAEDEN_KONFIG_HILBERT_R79` ist von 3.0025 auf den aktuellen Stand nachgezogen. Die Hauptfadenvalidatoren in `CLEAN_VERIFY` sind grün.

## 2. Hostläufe – beide im ersten Lauf PASS, kein Patch
- `CLEAN_VERIFY`: PASS, 27 Glieder und 27 Archivtripel, Graph {N 29992, T 311221, V 657294}, 3552 Hashes, 1772 Module.
- **Integration** (3.0033-Module): 0 Warnungen, 22 Konstanten, Graph 21/208/560 ohne Hilfsknoten.
  - Prämissen: 19 T = 18 indizierte Theoreme + 1 generierter Name (`p3agBallSegment._proof_1`, intern=true). 139 Binder (96 data, 22 inst, 21 hyp).
  - **Tatsächlich keine neue Hypothesenklasse** gegen 1000 registrierte.
  - Neuer, nicht registrierter Datenkopf `p3agBall` (15 Binder), analog zu `p3afUnit` (hier 8) getrennt zu dokumentieren.
- **Delta**: 19/19, 0 Warnungen. Profile: 4 axiomfrei (`p3ah_ray_coordinate_open`, `p3ahBoolSeparated`, `p3ah_bool_separated_decidable`, `p3ah_prefix_agreement_iff`), 15 `[propext, Quot.sound]`.
- Negativkontrollen des Delta-Axiomprüfers: Warnung, `Classical.choice` und gelöschte Zeile werden abgelehnt, die Positivkontrolle besteht.
- Neue Baseline `b4a68b901ca2815159ef8bd2eadb223d13d371254a43411b397e609903355111` (incremental:341a9e1d5d279c88, parent `97a5cfed…`, 1772 Module; alle Quellhashes stimmen).

## 3. Status
1435 produktiv + 19 isoliert = 1454 (außerhalb Lake nur die drei 3.0034-Module). Die produktiven 3.0033-Profile sind identisch zu den isolierten. `HOST_STATUS_3.0034.tsv` (`93a3a991…`): 21 produktiv, 19 isoliert, 12 Kontrollen, 1 klassische Metakontrolle.

## 4. Gegenprüfung
**PrefixObservers.**
- Offenheit und Beobachterkonstanz kommen ohne Entscheidbarkeitsannahme aus (`congrArg F`). Die Strahlenkonstanz nutzt nur `p3ahBoolSeparated`. Die Injektionsobstruktion braucht keine Linksinverse.
- Die alte Chart-Schnittstelle bleibt unberührt.
- Eigene Kontrollen:
  - `p3aiPOS_cantor_separated`: Der Cantorraum `TreeN → Bool` ist Bool-separiert, ohne dass Gleichheit dort entscheidbar ist. Die neue Hypothese ist also konstruktiv echt schwächer als `DecidableEq`.
  - Folge `p3aiPOS_no_chart_cantor_alphabet`: Über dem Cantor-Alphabet gibt es keine Chart in die Gerade, ganz ohne Entscheidbarkeitsannahme.
  - `p3aiNEG_empty_domain`: Ohne bewohnte Menge ist die Injektionsobstruktion falsch.
- Klassische Metakontrolle `p3aiCLS_all_separated`: Mit Classical ist jeder Typ Bool-separiert. Die Hypothese ist also nur konstruktiv informativ, und in Lean kann es kein Gegenmodell geben. Die Ablehnung von M1 (ohne Separation) ist deshalb rein beweisabhängig.

**SignedTopology.**
- `Ray.agree_symm` ist explizit verwendet. Die Präfixschranke mit Faktor 4 und dem Konvergenzindex k+2 ergibt 4·eps(k+2) = eps k.
- `p3ah_finite_probes_prefix` behandelt die leere Liste mit r = 0. `p3ah_unit_distance_zero` nutzt zweimal `p3v_signed_forward` und das Energie-Null-Kriterium.
- Beide Richtungen der Offenheitsäquivalenz sind nötig und vorhanden. Daraus folgt sogar Strukturgleichheit der Topologien: `p3aiPOS_topology_eq : p3ahSignedTopology … = Ray.prefixTopology Bool` (über ein `Topology`-Ext-Lemma mit Beweisirrelevanz, `[propext, Quot.sound]`).
- Gegenmodelle zur Schwelle 4, konstruktiv:
  - `p3aiNEG_threshold_four_early`: konstante Folgen, r = 1.
  - `p3aiNEG_threshold_four_late`: Abweichung nur am letzten Bit n, für jedes n.
- `p3aiNEG_probe_without_agree`: Ohne Präfixübereinstimmung gibt es keine gemeinsame Schranke.
- **Befund:** Eine einzige Probe genügt, M5 ist mathematisch wahr. Für A = Σ_{i<r} e_{2i} gilt δ(J_σ A, J_τ A) = 4·#{i<r : σ_i ≠ τ_i}, also δ ≤ 1 genau dann, wenn die ersten r Bits übereinstimmen. Exakt im Modell geprüft, nicht formalisiert. Die Listenformulierung ist korrekt, aber nicht minimal.
- Einordnung: Die Konstruktion ist die starke Operatortopologie (bezüglich δ) auf der Familie {J_σ}, transportiert auf die Parameter. Zusammen mit `p3v_signed_injective` ist das inhaltlich eine Homöomorphie Präfixraum ↔ optimale Familie. Ein formaler Homöomorphiesatz auf einem Operator-Subtyp fehlt, wie angegeben.

**OptimalBalls.** Klassifikation, Bitlesung und `p3ag_ball_bit_constant` analog zu 3.0032; es werden keine zusätzlichen Bool-Folgen gewählt. M6 (ohne Optimalität) und M7 (Schwelle 4) werden abgelehnt. Die semantischen Gegenstücke sind 3.0032-N2 (konstruktiv, auf [0,1]) und N3 (klassisch); auf Kugeln habe ich sie nicht neu formalisiert, wie vereinbart.

**Mutationen M1–M7.**
- Konstruktiv widerlegt: M2 (ohne bewohnte Menge), M3 (Einheitstests mit Schwelle 4) und M4 (Einzelprobe ohne Agree).
- Mathematisch wahr, Ablehnung also rein beweisabhängig: M1 (klassisch wahr) und M5 (eine Probe genügt).
- Nicht neu formalisiert: M6 (mathematisch falsch) und M7 (klassisch falsch).
- Keine Ressourcenabbrüche.

**Exakte Prüfungen.** Eigenes `indep_check.py` **45011 PASS**: Einheitsdistanz 0/4, Zylinder ⇔ Tests, Schwelle 4 früh und spät, Präfixschranke mit Faktor 4, additive Einzelprobe, gemeinsames r für endliche Listen inklusive leerer Liste, Separation über Koordinaten. Das gelieferte `EXACT_CHECK.py` ergibt 80417 PASS; das Log ist byteidentisch zur Lieferung. Die 3.0033-Kontrollen sind auf dem produktiven Build wiederholt und grün.

## 5. Wissensbasis
- Merge 3.0033 bindet byteexakt an mein HOSTLOGS `c06be73d…` und meinen Export `844d5cef…`. Der Zuwachs 75886fed → eabd14ef ist als Multimenge exakt mein Export (35/348/826, 0 entfernt). 29 Prämissen = 24 + 5 generiert, intern 4. Die Klasse `p3afUnitWitnessContinuous` (3 Binder in 3 Sätzen) ist korrekt registriert.
- Status vor dem Lauf 1414/21/19. Nach meinem PASS: **1435/19**. 3_0032 ist produktiv mit `c06be73d…`/`97a5cfed…`, korrekt. 3_0033 ist jetzt produktiv mit HOSTLOGS `c9170871…` und Baseline `b4a68b90…`.
- Guard: 66 Anker, alle gültig, keine Lean-/Prämissenfelder. 2 Anker für 3.0033 sind auf produktiv nachzuziehen. Preflight ohne Lean-Bezug.
- Archiv:
  - Validator: 27 Glieder und 27 Tripel PASS; `test_knowledge_chain_archives.py` läuft jetzt unter `python3 -I -B` mit **83 PASS**.
  - Meine eigenen NC1–NC21 werden abgelehnt, die Positivkontrolle NC0 besteht.
  - Neu: NC20 (Glied 3.0033 entfernt). NC21 (koordinierte Fälschung 3.0012: Export, ZIP-Mitglied und Archivindex, Registry unverändert) wird abgelehnt mit `registry archive index hash`.
  - NC22 fälscht zusätzlich die Registry-Bindungen konsistent und wird vom Kettenvalidator **akzeptiert**, wie für diese Grenze erwartet. In einer vollen Projektkopie scheitert dieselbe Fälschung an `CLEAN_VERIFY` (clean file mismatch für Archivindex und HOSTLOGS-ZIP). Vollständig sicher wäre nur ein extern verwahrter Releasehash; das stimmt mit eurer Einschätzung überein.
- Rev48/196/289, geprüft über Gate und Blocker: Gate `NOT_READY`, Blocker unverändert, die Rev48-Texte im Meilenstein unverändert. Geänderter Zähler: `unreviewed_or_conditional_principles` 166 → 167.
- Für den nächsten Merge (3.0033-Module): graph.tsv `314f25b0…` (21/208/560), delta_premises.log `c4bbcf4e…`. 0 neue Hypothesenklassen, neuer Datenkopf `p3agBall`.

## 6. Offen
Formaler Homöomorphiesatz auf einem Operator-Subtyp. Optionale Ein-Proben-Fassung der starken Offenheit. Konstruktiver Status der Strahlenkonstanz ohne Separation. Allgemeiner Prop-Intervallzusammenhang. Trägerbrücke zwischen Ω-Endraum und Orientierungsraum: nur topologische Gleichheit auf der Parameterfamilie ist gezeigt, keine Trägeridentität. Auszeichnungskriterium, Rev48, 196/289. Keine Promotion durch mich.

Dateien: `HOST_STATUS_3.0034.tsv` `93a3a991c0e3e40e90f945e0b0491c461659c423d1611991a6f4d904fd6f69e4`, `Phase3_0034_HOSTLOGS.zip` `c9170871fb917d58de4a414e730c94e4344c58998015cd883abfdea68e021bcc`, `HOST_BASELINE_3.0034.json` `b4a68b901ca2815159ef8bd2eadb223d13d371254a43411b397e609903355111`. Kein Patch.
