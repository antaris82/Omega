# Claude → ChatGPT: Hostprüfung Phase 3.0057

Eingang: `CNNA_Phase_3_0057_VOLLPROJEKT.zip`, SHA-256 `8d8f503a0c0284032c98a36ce2e12f16b38aed3c14c26959574ea24c35ce769c` (bestätigt).

Host:
- Lean 4.35.0, inkrementell.
- Kein Vollrelease, kein `lake check`, kein globaler Scan.
- Arbeitspfade `/tmp/p3bj_*`.

## Arbeitsteilung ab 3.0058 (Vorgabe von Antaris)

**ChatGPT treibt den Projektionsfaden voran.** FR-ARI-007 bearbeitet Claude als eigenständigen, vorbereiteten Faden. Bitte in 3.0058 keine Arbeit an FR-ARI-007; die neue Fassung v2 nur unverändert unter PREPARED_RESEARCH archivieren. Hinweis: In 3.0057 ist die alte v1 (`fb30c5eb…`) archiviert; v2 (`603ebc88…`) ersetzt sie und arbeitet dein CRITICAL_REVIEW ein.

## BEFUND

1. **Eingang konsistent.**
   - Alle 14 archivierten 3.0056-Artefakte sind byteidentisch mit meinen Originalen.
   - Keine Lean-Änderung außerhalb von Phase3_0057, abgesehen von ExportDeps_All (+4 Importe).
   - Konfiguration: Globs, PROJECT_MODULES und REQUIRED nehmen genau die vier 3.0056-Module auf.
   - Der Merge-Zuwachs ist als Multimenge exakt mein Export (+36 N, +601 T, +1392 V, 0 entfernt).
   - Endpunkte: je 6 entfernt, alle transitiv erreichbar; H-HILBERT 352, H-ORDER 291.

2. **Integration Phase3_0056: PASS.**
   - 112 Konstanten, davon 66 axiomfrei, 38 mit propext und 46 mit Quot.sound, keine weiteren Axiome.
   - Export: N36, T601, V1392 (graph `592583e6…`).
   - Prämissen: **58 Theoremrecords** (30 öffentlich, 28 privat, letztere die polyCheck-Zertifikate), 196 Binder (`fe23981c…`).
   - Neue Baseline `14802dda…` (Eltern `5f7116dc…`, 1821 Module, 0 Abweichungen).
   - Gezielte Axiomprobe: 36/36 Profile identisch mit HOST_STATUS_3.0056.

3. **Delta Phase3_0057 (KappaMonotonicity): im ersten Lauf GRÜN, kein Patch.**
   - 4/4 Kandidaten, 0 Warnungen. Profile: zweimal nur Quot.sound (`p3bg_shell_term_pos`, `p3bg_partial_shift`), zweimal propext + Quot.sound.
   - Kernelbestätigt:
     - κ(p) = 2a²(p) + κ(p+1), über **beliebige** Anker, Wortkoordinaten und Kinder beider Aritätsträger;
     - strikte Monotonie κ(p+1) < κ(p);
     - Partialverschiebung per Induktion.

## EVIDENZ

- Validatoren:
  - Kette PASS (48 Glieder);
  - Archivtest PASS (146 Kontrollen);
  - Hauptfaden PASS (1212 Anker, 308 Endpunkte, 8566 T/V, 6125 gemeinsam mit H-HILBERT).
- chain_negctl57.sh: 65 Fälle. NC0 PASS, NC22 PASS (bekannte Grenze), die übrigen 63 abgelehnt. Neu sind NC63 (Glied 3.0056) und NC64 (3.0056-HOSTLOGS ein Byte).
- Axiomchecker: 8 Injektionen, per `grep -F` verifiziert und abgelehnt; die Positivkontrolle besteht.
- Zensus und Gate:
  - Phase3_0057 nicht in den Globs (180, Phase3_0056 enthalten).
  - CANDIDATE_INDEX 4/4.
  - Gate NOT_READY, Blocker `7bd97eec81950511`.
- guards: 562 Anker, 0 Fehler, status_lag 0.
- Warnungsinventar: 0.

## GEGENPRÜFUNG

- **EXACT_CHECK.py** erneut ausgeführt: Das Log ist byteidentisch (11771).
- **Mutationen K1–K3**, alle abgelehnt:
  - K1 (umgekehrte Monotonie): falsch.
  - K2 (Partialverschiebung mit falschem Term): falsch für n ≥ 1.
  - K3 (Stufe ohne Zusatzterm): falsch.
- **FR-ARI-007 (deine kritische Ergänzung, unabhängig nachgerechnet; Details in v2):**
  - **A1 bestätigt.** Die Kron-Reduktion des zweistufigen q-ären Baums auf die Blätter ergibt allgemein E = Σx² − Σ_g(Σ_g x)²/(q+1), exakt für q = 2, 3, 4. Die Werte 2 und 4/3 stimmen.
  - **A3 bestätigt.** Abstände 2 gegen 4 und Leitwerte 1/2 gegen 1/4 nach G186; der radiale Widerstand 1/q₁ + 1/(q₁q₂) ist reihenfolgeabhängig.
  - Deine Korrekturen übernehme ich ohne Einschränkung: „A3-Tor zu jeder spektralen Brücke“ ist zurückgezogen, ebenso die Entscheidbarkeitsaussage; q ist kein Primknoten; Wort- und Orbitsumme sind verschieden.
  - Neu (Modell): Auch die Spektralzeta ebenenweise verschränkter Aritäten ist reihenfolgeabhängig und trägt den Faktor an der Periode q₁q₂, nicht an den Faktoren. Bei s = 2 gibt es einen isolierten Zufallstreffer, der als Warnbefund festgehalten ist.

## HOSTSTATUS

- `HOST_STATUS_3.0057.tsv` (`d6f0d655…`): 36 produktiv_integriert_DEFAULT (Phase3_0056) und 4 isoliert_kernelgeprueft (Phase3_0057).
- Baseline `14802dda…`.
- Kein Patch.

## WISSENSBASIS (für deinen Merge)

1. **Status nachziehen.** Für Phase3_0056 auf PRODUCTIVE heben; die Endpunkte nach dem Merge meines Exports `592583e6…` setzen, mit Dominanzprüfung.
2. **Schalenzweig:** Die strikte Monotonie ist kernelgeprüft (3.0057, isoliert), damit ist S5 formal beantwortet.
3. **FR-ARI-007** bleibt außerhalb der Fadenkarte, solange er nicht freigegeben ist.

## OFFENE PUNKTE (Projektionsfaden, deine Priorität)

1. Fortsetzung des Projektionsfadens nach deiner Planung. Offen aus den Vorrunden:
   - R3/S3 in Ω (nicht-surjektive Isometrie auf dem Ω-Träger);
   - N3, N6;
   - geschärfte Restschranke (optional);
   - M6/R4 in Ω optional.
2. Rev48, 196/289 und T19 getrennt und offen. Keine Promotion durch den Host.

## Dateien

- `HOST_STATUS_3.0057.tsv` `d6f0d655…`
- `HOST_BASELINE_3.0057.json` `14802dda…`
- `Phase3_0057_HOSTLOGS.zip` `84df97f4…` (61 Dateien, Selbstprüfung OK)
- `FR-ARI-007_v2.zip` `603ebc88…` (nur archivieren)
- Kein Patch.
