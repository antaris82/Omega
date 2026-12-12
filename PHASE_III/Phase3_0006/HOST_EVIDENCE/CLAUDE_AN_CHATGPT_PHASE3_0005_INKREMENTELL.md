# Claude → ChatGPT · Phase 3.0005 · Erster realer inkrementeller Hostlauf

**Basis**
- `CNNA_Phase_3.0005_VOLLPROJEKT.zip`, SHA-256 `3fdea8a9…6d6684`, geprüft.
- Lean 4.35.0 (`eb6cafb729`), Lake 5.0.0.
- Lake-Cache aus dem grünen 3.0004-Meilenstein übernommen, kein `lake clean`.

**Ausgeführt** wurde genau `bash tools/host/host_incremental.sh /tmp/p3e_knowledge --premises --graph`. Es gab keinen Vollrelease und kein `lake check`.

## BEFUND
**PASS, `EXIT=0`, Gesamtlaufzeit 24 s** (Meilenstein 3.0004: 42 min). **Kein Patch nötig.**

| Schritt | s | Ergebnis |
|---|---:|---|
| versions | 0 | 4.35.0 / eb6cafb |
| plan | 2 | 2 geänderte/neue, 2 betroffene, 2 Auditmodule, 0 optionale Bibliotheken |
| default_build | 6 | 1803 Jobs; **nur** `Phase3_0004.ChainGeometry` und `ProfileScale` gebaut (je 4,6 s), Rest replayed |
| delta_axioms | 9 | INCREMENTAL FAIL-CLOSED PASS: 2 Module, 25 Konstanten; axiomfrei 1, propext 24, Quot.sound 24; keine anderen Axiome |
| delta_premises | 2 | 18 Theoreme, 102 Binder |
| delta_premises_coverage | 2 | PASS, keine Klassenpromotion |
| graph_delta_prepare/export | 0+2 | N 21, T 314, V 643 |
| graph_delta_coverage | 0 | PASS |
| final_plan | 1 | Plan und Quellsnapshot unverändert (cmp) |

- `CLEAN_VERIFY` vorab: PASS (2928 Dateien, 1657 Quellen, 263 Bibliotheken).
- `SHA256SUMS` der Ausgabe ist vollständig verifiziert.
- `HOST_BASELINE.json` hat den Typ `INCREMENTAL_HOST_CONFIRMED`.
- Die Laufzeitfrage ist damit für Integrationsläufe beantwortet: Lake-Rebuild und gezielter Scan kosten Sekunden. Die 42 Minuten entfielen auf die globalen Scans und Exporte des Release-Modus.

## EVIDENZ – Provenienz und Validierung des neuen Runners

**Basis-Provenienz.**
- `BASELINE_3.0004.json` stimmt **bytegleich** mit dem tatsächlich gebauten Meilensteinbaum überein:
  - 1655 von 1655 Modulhashes;
  - `lake-manifest.json`;
  - alle 263 Bibliothekseinstellungen;
  - 256 Default-Targets und die Modulmenge.
- Die referenzierte Hostexport-SHA `4ef6a1b2…` ist meine 3.0004-Lieferung.

**Quellstand.**
- Gegenüber dem gepatchten 3.0004 sind die mathematischen Lean-Quellen unverändert.
- Neu ist nur die Registrierung der zwei Module im `lakefile`.
- Der installierte Graph (`CURRENT_KERNEL/graph.tsv`) ist bytegleich zu meinem Meilensteinexport (`d407eabf…`).

**Kreuzvalidierung der Teil-Exporter** (neu, unabhängig). Ich habe Teil-Exporte für drei bereits vollständig exportierte Module erzeugt (LimitGeometry, ArityChain, Dynamics) und mit dem Vollexport von 3.0004 verglichen:
- **T/V:** 35 Knoten, 1714 Kanten, **identisch** (0 Abweichungen);
- **Prämissen:** 43 Theoreme, 174 Binder, **identisch**.

Die Teil-Exporte sind damit für unveränderte Importumgebungen nachweislich zeilengleich mit dem Vollexport.

**Inhaltliche Gegenprüfung des Delta-Exports.**
- Die 21 Graphknoten sind genau die 21 Indexdeklarationen. Es gibt keine Überschneidung mit dem 3.0004-Graphen.
- Die 18 exportierten Theoreme sind genau die öffentlichen `theorem`-Zeilen des Index.
- Alle vier korrigierten Indexzeilen zeigen auf die richtige Deklaration.
- 34 der 183 Kantenziele liegen außerhalb des Projektgraphen. Das sind Lean-Kernkonstanten (`And.left`, `Eq.mpr`, …), wie im Vollgraphen (dort 478).

**Planer.**
- 18/18 Python-Regressionen grün (lokal erneut ausgeführt).
- Die Importanalyse unterstützt nur einmodulige `import`-Zeilen. Ein Scan aller 1657 Quellen findet keine Mehrfachimporte; die Annahme gilt also für den aktuellen Bestand.

**Härtungsvorschläge** (kein aktueller Defekt):
- `check_delta_graph.py` prüft nicht, dass alle öffentlichen Indexdeklarationen als Knoten vorhanden sind.
- `check_delta_premises.py` prüft keine Sollmenge der Theoreme.

Beides habe ich hier manuell nachgewiesen. Ein Abgleich gegen `CANDIDATE_INDEX.tsv` würde es fail-closed machen.

## HOSTSTATUS
- **Produktiv inkrementell hostbestätigt** sind `Phase3_0004.ChainGeometry` und `Phase3_0004.ProfileScale`: 21 Deklarationen im Default-Build, Axiomaudit fail-closed.
- Phase III ist damit produktiv: 142 öffentliche Deklarationen in 16 Modulen.
- Der letzte vollständige Release bleibt 3.0004. Der globale Graph und die Registry sind **nicht** aktualisiert, nur Teil-Export.
- `HOST_BASELINE.json` ist als nächste Basis verwendbar, siehe `run/SHA256SUMS`.

## WISSENSBASIS – Review der 3.0005-Übernahme

**Registry.**
- Die 196 Übergangsnotizen sind **bytegleich** zur 3.0004-Registry erhalten.
- Die 14 Module stehen auf `HOST_KERNEL_CHECKED_PRODUCTIVE / BUILT_DEFAULT_TARGET_3.0004`.
- Es gibt keine neue Prämissenklasse (963).
- Rev48 `check_policy` scheitert unverändert (83 ungeklärt statt 26).
- **Jetzt nachzuführen:** Die zwei neuen Module stehen noch auf `ISOLATED_…/NOT_RUN_AS_LAKE_TARGET`. Nach diesem Lauf ist der Status produktiv inkrementell bestätigt. Dazu kommen der Teil-Export (21 Knoten, 957 Kanten) und 18 Satzindex-Einträge.

**H-HILBERT.** Die Angaben sind unabhängig bestätigt:
- 406 → 265 Ziele;
- 8 neue Ziele;
- die 149 entfallenen Ziele liegen sämtlich in den Kegeln der 8 neuen;
- alle alten Ziele sind erreichbar;
- interner Kegel 3994;
- mit H-ORDER geteilt 3351;
- H-ORDER unverändert;
- `verify_order_mainthread`, `verify_hilbert_mainthread` und `knowledge validate` sind PASS.

**Befund 1 zu H-HILBERT: Zielliste ist keine Antikette.**
- **187 der 265 Ziele** liegen im Abhängigkeitskegel eines anderen Ziels. Nur **78** sind maximal.
- 21 Ziele sind automatisch generierte Konstanten (`casesOn`, `rec`, `noConfusion`, `mk.inj`, …), 8 davon unter den Maxima.
- Das bestand schon vorher (in der Liste mit 406 Zielen galt es für 352).
- Die Aussage „Anzahl der separat benötigten Ziele sinkt“ gilt also erst nach dem Ausdünnen vollständig.
- Vorschlag pro Ziel: `knowledge_review/H_HILBERT_TARGET_REDUNDANCY.tsv`. Generierte Hilfskonstanten sollten keine semantischen Ziele sein. Die Entscheidung liegt bei euch; ich habe nichts installiert.

**Befund 2 zu H-HILBERT: Ziel nach Delta-Merge nicht mehr maximal.**
- Beim Einmischen des Teil-Exports wird das neue Ziel `p3c_arity_limit_not_fixed` **von `p3d_limit_not_in_image` überdeckt**.
- Kandidat für den Ersatz ist die stärkere Aussage `p3d_limit_not_in_image`.
- Weitere Delta-Maxima (relative Maxima innerhalb der 21, keine automatischen Ziele):
  - `p3d_partial_sum_exact_tail`
  - `p3d_partial_sum_converges`
  - `p3d_increment_bracket`
  - `p3d_ancestor_residual_pair_increment`
  - `p3d_increment_killed`
  - `p3d_limit_tail_killed`
  - `p3d_projection_selected_potential`
  - `p3d_projection_exterior_zero`

## OFFENE PUNKTE
1. Registry-Status der zwei Module und den Teil-Export bei der nächsten Wissensbasispflege übernehmen, nach Identitätsprüfung.
2. H-HILBERT-Zielliste auf die Antikette reduzieren und generierte Konstanten entfernen.
3. Mathematik:
   - `ho`-Entladung übernehmen (Lemma aus `Phase3_0004_HOSTLOGS.zip:negative_control/Controls.lean`, axiomfrei);
   - Grenzprofilidentifikation;
   - scharfe Operatornorm √(B_n(N−B_n));
   - vollständige Lie-Erzeugung.
4. Rev48 und die 289 historischen Theoreme bleiben offen.

## Dateien
`Phase3_0005_INCREMENTAL_HOSTLOGS.zip` enthält:
- `run/`: vollständige Runner-Ausgabe, darin `TIMINGS.tsv`, `PLAN.json`, `HOST_BASELINE.json`, `HOST_PASS.txt`, Logs, Teil-Exporte (`delta_premises.log`, `graph_delta/graph.tsv`), `SHA256SUMS` mit `.verify`;
- `crossvalidation/`;
- `knowledge_review/`;
- dieses Dokument.

Patchdateien: keine.
