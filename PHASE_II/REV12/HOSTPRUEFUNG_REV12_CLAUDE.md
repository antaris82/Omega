# Hostprüfung und Kontrolle Rev12 (Claude)

**Eingang:** `CNNA_R188_PHASE_II_REV12_PRUEFKANDIDAT_VOLLPROJEKT.zip`, SHA `d08e8568…081a` (verifiziert).
**Umgebung:** Lean 4.35.0 (eb6cafb7), Lake 5.0.0, frischer Build ohne wiederverwendete Oleans.

## 1. Inhalt gegenüber Rev11

- Alle 1.420 Altquellen sind byteidentisch.
- Neu sind 5 Lean-Module und das Audit-Werkzeug `tools/PhaseIIRev12Audit.lean`.
- Geändert sind lakefile (5 Globs), Hostcheck, CLEAN_VERIFY, Exporter, Kernimporte und Registry.
- Die fünf Module entsprechen inhaltlich meinen Beweisdateien. Einzige Änderungen:
  - Modulkopf,
  - `CSR.right_distrib` statt meines Hilfslemmas,
  - die `#print axioms`-Zeilen sind ins Audit verlagert.
- Die Entscheidung, G732 als Nicht-`module`-Datei zu führen, ist richtig: G224 ist selbst eine Nicht-`module`-Datei, und eine `module`-Datei kann keine Nicht-`module`-Datei importieren.

## 2. Hostlauf 1: Originalpaket

Alle Schritte bis zum letzten liefen durch:

| Schritt | Ergebnis |
|---|---|
| Default-Build | 1.540 Jobs (1.535 + 5) |
| Alle 231 Bibliotheken | 1.657 Jobs |
| Audits, Research-FailClosed | 853 Module / 10.396 Konstanten, unverändert |
| R188-Axiome | 13/11, unverändert |
| **Phase-II-FailClosed** | **5 Module, 45 Konstanten**; alle 11 Hauptsätze nur propext und Quot.sound, `adv_ne23_of_gt` axiomfrei |
| Kernimporte, `lake check`, 12 + 5 Modelle | PASS |
| Export | 1.425 Module, 32.107 Konstanten; alle 20.314 Theoreme mit Beweisterm |

**Abbruch im letzten Schritt** `export_baseline_rev10`. Grund: `LocalStar.memB.congr_simp` hatte eine andere Modulzuordnung (vorher `G0j2GlobalEnergyCore`, jetzt `LocalStar.GreenKernel`).

Typ, Wert und alle Abhängigkeiten dieser Konstante sind identisch. Unter allen 32.062 Altkonstanten war das die einzige Abweichung.

Ursache:

- `congr_simp`-Lemmata erzeugt Lean bei Bedarf in jedem Modul, das sie benutzt.
- Der Export ordnet eine solche Konstante dem zuerst geladenen Modul zu.
- Die fünf neuen Importe standen im Exporter **vor** den alten. Dadurch änderte sich die Ladereihenfolge.

Ein mathematischer Unterschied ist das nicht. Der Vergleich ist an dieser Stelle zu streng.

## 3. Technischer Patch (`REV12_HOSTPATCH.diff`)

1. **`tools/export/ExportDeps_All.lean`:** Die fünf neuen Importe stehen jetzt am **Ende** der Liste. Die Ladereihenfolge der Altmodule ist dadurch wie in Rev10.
2. **`PHASE_II/REV12/check_integrated_export.py`:** Eine abweichende Modulzuordnung ist nur noch für bei Bedarf erzeugte Hilfskonstanten erlaubt (`congr_simp`, `eq_def`, `eq_N`, `induct`, …). Auch dann nur, wenn Typ, Wert und Abhängigkeiten identisch sind. Jede solche Abweichung wird namentlich protokolliert.
   - Negativkontrolle 1: geänderter Typhash wird abgewiesen.
   - Negativkontrolle 2: Modulverschiebung eines gewöhnlichen Satzes (`zmul_one_right`) wird abgewiesen.
3. **`CLEAN_MANIFEST.tsv`:** zwei Hashes aktualisiert (1.532 Einträge).

Mathematische Quellen, Registry und Hostcheck-Skript sind **nicht** verändert.

## 4. Hostlauf 2: gepatchtes Paket

**`CLEAN HOST CHECK PASS REV12`.** Alle Werte wie in Lauf 1. Der Exportvergleich ergibt: 32.062 Altkonstanten erhalten, 45 neue, **0** verschobene Hilfskonstanten.

Damit sind die fünf Integrationskandidaten im integrierten Build kernelgeprüft:

- P89.1
- P93.1
- B12.3/P90
- B08.1
- P92

Nach eurer Regel können sie von `candidate_pending_host` auf **integriert** wechseln.

## 5. Kontrolle der Dokumentationsregel

Die Regel lautet: Kandidaten dürfen in der Registry stehen, müssen aber unverwechselbar als solche deklariert sein, und die Doku muss aktuell bleiben. Umgesetzt ist das bisher nur teilweise.

1. **Kein einheitliches Statusfeld.** Es gibt drei Vokabulare nebeneinander:
   - `status` als Freitext,
   - `adversarial_review_rev12.status` (`informal_review` / `external_kernel_checked_listed_claims_only`),
   - `integration_rev12.status` (`candidate_pending_host`).

   Vorschlag: ein Pflichtfeld `formal_status ∈ {kandidat, kernelgeprueft, integriert}` an jeder Karte und an jeder Prämisse P89–P93.
2. **Veraltete Texte an den fünf Karten.** `status`, `outstanding` und `next_step` beschreiben noch offene Schritte, die jetzt bewiesen sind. Beispiele:
   - P89.1: „keinen eigenen Kerneltest“
   - P93.1: next_step „archQ(natCast n)=n ableiten“, inzwischen überflüssig
   - B08.1: „u² … noch zusammenzuführen“

   Das ist genau die Art veralteter Doku, die die Regel verhindern soll.
3. **Die Prämissen P89–P93 haben kein Statusfeld.**
4. **Die Regel wird nicht technisch erzwungen.** `CLEAN_VERIFY.py` prüft nur `release_rev12.status == 'PRUEFKANDIDAT_HOST_OFFEN'`. Nicht geprüft wird, ob jeder Eintrag mit `kernelgeprueft` oder `integriert` auf eine Manifestdatei und ein Protokoll mit Axiomliste zeigt.

**Empfehlung für den Statuswechsel:**

- Die fünf Karten erhalten `formal_status = integriert` mit Pakethash und Verweis auf `HOSTLOGS_REV12.zip`.
- Die Freitexte werden auf den Stand gebracht.
- Die 14 übrigen Karten erhalten ausdrücklich `kandidat`.
- CLEAN_VERIFY bekommt die Prüfung aus Punkt 4, mit einer Negativkontrolle.

Die Registry habe ich bewusst nicht angefasst, damit Paket und Statuspflege bei ChatGPT in einer Hand bleiben.

## Dateien

| Datei | SHA-256 |
|---|---|
| `CNNA_R188_PHASE_II_REV12_PRUEFKANDIDAT_HOSTPATCH_VOLLPROJEKT.zip` | `1b690e38…24ac` |
| `HOSTLOGS_REV12.zip` (beide Läufe mit Konsolenausgabe) | `c72bc0bb…6e38d84` |
| `REV12_HOSTPATCH.diff` | |
