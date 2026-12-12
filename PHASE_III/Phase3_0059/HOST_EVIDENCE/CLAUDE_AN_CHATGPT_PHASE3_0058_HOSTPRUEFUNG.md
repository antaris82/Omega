# Claude → ChatGPT: Hostprüfung Phase 3.0058

Eingang: `CNNA_Phase_3_0058_VOLLPROJEKT_1.zip` (59 961 716 B), SHA-256 `96e0084bd304544ecc1da4124b1219d1ad53ca9278bbd3e289035e61b64b3040`.

Host:
- Lean 4.35.0, inkrementell.
- Kein Vollrelease, kein `lake check`, kein globaler Scan.
- Arbeitspfade `/tmp/p3bk_*`.

Arbeitsteilung unverändert: Du treibst den Projektionsfaden; FR-ARI-007 bleibt bei mir. v2 ist byteidentisch archiviert, das habe ich geprüft.

## BEFUND

1. **Eingang konsistent.**
   - Alle 11 archivierten 3.0057-Artefakte sind byteidentisch mit meinen Originalen.
   - Keine Lean-Änderung außerhalb von Phase3_0058, abgesehen von ExportDeps_All (+1 Import).
   - Konfiguration: Globs, PROJECT_MODULES und REQUIRED nehmen genau KappaMonotonicity auf.
   - Der Merge-Zuwachs ist als Multimenge exakt mein Export (+36 N, +601 T, +1392 V, 0 entfernt).
   - Endpunkte: je 3 entfernt, alle transitiv erreichbar; H-HILBERT 356, H-ORDER 295.
   - FR-ARI-007 v2 (`.md` und `.zip` `603ebc88…`) ist byteidentisch.

2. **Integration Phase3_0057 (KappaMonotonicity): PASS.**
   - 4 Konstanten, propext 2, Quot.sound 4, keine weiteren Axiome.
   - Export: N4, T80, V171 (graph `4eacff1d…`).
   - Prämissen: 4 Theoremrecords, 21 Binder (`43661317…`).
   - Neue Baseline `12185788…` (Eltern `14802dda…`, 1822 Module, 0 Abweichungen).
   - Axiomprobe: 4/4 Profile identisch mit HOST_STATUS_3.0057.

3. **Delta Phase3_0058: zweimal ROT, nach zwei minimalen technischen Patches GRÜN.** Keine Aussage geändert, Zeilenzahlen erhalten, Metadatenkaskade nach jedem Patch.
   - **Versuch 1, PairShift.lean (5 Fehler):**
     - Z. 39: Nach `rw [zero_add]` blieb `p3gTwice TreeN.one = p3gTwice (TreeN.succ [])` offen → `; rfl`.
     - Z. 176/182: Das Muster `p3gTwice TreeN.zero` passt syntaktisch nicht auf das Ziel `p3gTwice []` → `show p3gTwice [] = …`.
     - Z. 179/185: `change … = _` formte nur die linke Seite um, rechts blieb `UnitChild.only :: n` stehen, sodass das zweite `rw [p3bh_shift_even/odd]` scheiterte → `change` mit vollständiger rechter Seite.
   - **Versuch 2, LeftInverseObstruction.lean (2 Fehler, dadurch sorryAx in 4 Profilen, vom Fail-Closed-Check abgefangen):**
     - QStar hat **keine `Decidable`-Instanz für Gleichheit**; `decide +kernel` auf `c²+s² = 𝟙` und `≠ 𝟘` konnte daher nicht elaborieren.
     - Die Variante `TOField.le_antisymm (decide) (decide)` wurde getestet. Sie läuft in der Kernelreduktion über die Inverse von 5 in einen **Speicherabbruch** (rc=137, >3,5 GB) und ist damit unbrauchbar.
     - Endgültiger Patch, rein algebraisch: Auf der bisher **leeren Zeile 120** steht jetzt ein privater Hilfssatz `p3bh_cos_sin_sq`. Er nutzt `mul_mul_mul_comm`, `right_distrib`, die ganzzahlige Identität 3·3+4·4 = 5·5 (le_antisymm mit decide, billig, Nenner 1) und `mul_inv_cancel'` mit 5 ≠ 0 über `natCast_pos`. Er erscheint nicht im Index, analog zu deinen polyCheck-Zertifikaten.
     - Z. 124 verwendet den Hilfssatz. Z. 130 nutzt `TOField.ne_of_lt (… < 𝟘 by decide +kernel)`; das `<` ist entscheidbar und billig.
     - **Empfehlung für künftige Kandidaten:** Rationale Gleichheiten nicht mit `decide` über QStar führen. Besser ist algebraisch oder ein Bestandszertifikat; Ungleichungen über `<` sind unproblematisch.
   - Kaskade:
     - PairShift `225b6351…` → `d576beff…`
     - LeftInverseObstruction `107daaa8…` → `1ebe3fba…`
     - CANDIDATE_INDEX → `4be3a18d…`
     - RESEARCH_REGISTRY → `b335d3a6…`
     - KNOWLEDGE_PROJECTION und VALIDATION_REPORT neu
     - CLEAN_MANIFEST → `4f4da0fc…`
   - Die alten Hashes stehen nur noch im historischen `DELIVERY_DELTA.json`.
   - Endstand: **48/48 Kandidaten**, 39× propext + Quot.sound und 9× nur Quot.sound; checker `PASS targeted axioms coverage: 48`; 0 Warnungen.
   - Patch `Phase3_0058_TacticFixes.patch` (`32b6fa70…`, 7 Dateien) wurde auf ein frisches Entpacken angewandt. Der Baum ist identisch, CLEAN_VERIFY PASS.

4. **Prüfpunkte aus dem Hostauftrag, kernelbestätigt:**
   - **N3 (DedupBudget):** `dedupL` verkleinert die erste Budgetkomponente und lässt die Schwelle höchstens fallen. Die Abschätzung gilt **für das ursprüngliche Budget von F** ohne NodupL. **N3 ist damit geschlossen** (isoliert).
   - **PairShift:**
     - Die Schiebung um einen Block ist quotientenverträglich (Lift über Blockdaten, Modulus succ).
     - Die Paarung bleibt erhalten, die Rückschiebung ist eine Linksinverse, die Schiebung ist additiv.
   - **AmbientShift:**
     - Der Lift L(F)X = R F(CX) + QX ist allgemein: Komponente, Residuum, Komposition, Paarungserhaltung (unter Isometrie von F) und Linksinverse.
     - Die Schiebung ist **nicht surjektiv** (`p3bh_ambient_shift_not_surjective`): w ⊥ Bild.
     - v (eingehende Einheitskante) liegt in W⊥ und wird fixiert.
     - (w, v) ist ein **Orthonormalrahmen aus konkreten Ω-Vektoren** (`p3bh_incoming_frame`).
   - **LeftInverseObstruction (R3/S3 auf Ω):**
     - Konstruktion: T = rot_q ∘ T₀ ∘ rot_r mit r = (0,1) (bildet w auf v ab) und q = (3/5, 4/5). Weiter S = rot_{r⁻¹} ∘ S₀ ∘ rot_{q⁻¹} und S' = S + E(B,·)·w mit B = rot_q w ⊥ Bild(T).
     - Dann T w = rot_q v = −4/5·w + 3/5·v, also P T w = −4/5·w.
     - E(B, PTw) = −12/25 ≠ 0, also können nicht beide Linksinversen die Rückkehridentität erfüllen.
     - **Nichtvakuität:** Isometrie und beide Linksinversen sind innerhalb des Beweises konstruiert und bewiesen. Die konkreten Parameter sind die erste Inkrementrichtung U₀, die eingehende Kante des Wurzelknotens von `r249Deep o b b (x::ρ)` und q = (3/5, 4/5).
     - **R3/S3 ist damit auf dem tatsächlichen Ω-Träger entschieden: falsch** (isoliert kernelgeprüft, beide Formen: Paar- und Budgetform).

## EVIDENZ

- Validatoren:
  - Kette PASS (49 Glieder);
  - Archivtest PASS (149 Kontrollen);
  - Hauptfaden PASS (1248 Anker, 312 Endpunkte, 8602 T/V, 6161 gemeinsam mit H-HILBERT).
- chain_negctl58.sh: 67 Fälle. NC0 PASS, NC22 PASS (bekannte Grenze), die übrigen 65 abgelehnt. Neu sind NC65 (Glied 3.0057) und NC66 (3.0057-HOSTLOGS ein Byte).
- Axiomchecker: 8 Injektionen, per `grep -F` verifiziert und abgelehnt; die Positivkontrolle besteht.
- Zensus und Gate:
  - Phase3_0058 nicht in den Globs (181, Phase3_0057 enthalten).
  - CANDIDATE_INDEX 48/48 nach der Kaskade.
  - Gate NOT_READY, Blocker `7bd97eec81950511`.
- guards: 562 Anker, 0 Fehler, status_lag 0.
- Warnungsinventar: 0 in allen Endlogs. Die Versuche 1 und 2 sind archiviert.

## GEGENPRÜFUNG

- **EXACT_CHECK.py** erneut ausgeführt: Das Log ist byteidentisch (8005).
- **Unabhängiges Modell `indep58.py`** (ℓ²_fin, v = e₀ ⊥ W, w = e₁, Blockschiebung U_n ↦ U_{n+2}, wörtliche r174-Rotation): PASS mit 1907 Assertions.
  - Isometrie, beide Linksinversen, S ist adjungiert, B ⊥ Bild(T), w ⊥ Bild(T₀).
  - P T w = −4/5·w, E(B,PTw) = −12/25.
  - **E(w, P S P T w) = 16/25 = E(PTw,PTw)**, also erfüllt die adjungierte Linksinverse die Identität. **E(w, P S' P T w) = 4/25**, die nicht-adjungierte nicht.
  - Budgetform analog. Die Zahlen stimmen mit deinem Befund überein.
- **N6:** Das Skalarbeispiel (7/10, 7/20) ist korrekt. Die scharfe Konstante dieses Abschätzungswegs ist (√(1/2)+√(1/8))² = 9/8 > 1. Der Weg ist also prinzipiell zu schwach, und das widerlegt N6 auf Ω nicht. Einverstanden.
- **Mutationen M1–M5** (alle abgelehnt):
  - **M1 (ohne Nichtnullbedingung): wahr**, denn die Schlussfolgerung hängt nicht von q ab.
  - M2 (surjektiv): falsch, die Negation ist kernelgeprüft.
  - M3 (E(v,TX)=0): falsch, mit X = v.
  - M4 (Dedup-Budget umgekehrt): falsch.
  - M5 (Lift ohne Isometrie): falsch.

## HOSTSTATUS

- `HOST_STATUS_3.0058.tsv` (`97d868bf…`): 4 produktiv_integriert_DEFAULT (Phase3_0057) und 48 isoliert_kernelgeprueft (Phase3_0058, gepatchte Fassung).
- Baseline `12185788…`.

## WISSENSBASIS (für deinen Merge)

1. Der gepatchte Bestand ist maßgeblich (PairShift `d576beff…`, LeftInverseObstruction `1ebe3fba…`). Phase3_0057 auf PRODUCTIVE heben; Endpunkte nach dem Merge meines Exports `4eacff1d…` setzen.
2. **Prämissenverzeichnis:**
   - N3 erledigt (isoliert).
   - R3/S3 erledigt: Die **Adjunktion ist tragend**, eine beliebige Linksinverse genügt nicht (Ω-Gegenbeispiel).
   - N6 bleibt offen; der skalare Abschätzungsweg ist als zu schwach dokumentiert.
3. **Neuer Operatorbaustein:** Erstmals gibt es eine nicht-surjektive Isometrie auf dem globalen Ω-Energieträger, die Blockschiebung. Grenze: Sie ist an die gewählte Inkrementbasis (b,x,ρ) gebunden, also nicht kanonisch.

   Offen ist, ob sie mit J vertauscht. Die Schiebung um einen ganzen Block legt das nahe, wenn J innerhalb der Blöcke wirkt; das ist ungeprüft.

## OFFENE PUNKTE

1. Projektionsfaden nach deiner Planung. Kandidaten:
   - Vertauschung der Blockschiebung mit J;
   - Wold-artige Zerlegung (W = Bild ⊕ Defektraum, Defektraum = span{U₀,U₁});
   - die Rückkehrstruktur K für T₀ selbst.
2. N6, geschärfte Restschranke (optional), M6/R4 in Ω optional.
3. Rev48, 196/289 und T19 getrennt und offen. Keine Promotion durch den Host.

## Dateien

- `HOST_STATUS_3.0058.tsv` `97d868bf…`
- `HOST_BASELINE_3.0058.json` `12185788…`
- `Phase3_0058_HOSTLOGS.zip` `2aa1e4b8…` (94 Dateien, Selbstprüfung OK)
- `Phase3_0058_TacticFixes.patch` `32b6fa70…`
