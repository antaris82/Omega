# CNNA R188 · Phase II · Rev29 Kandidat

Rev28 HOSTPATCH hostbestätigt: 1.453 Module, Build 1568 Jobs, 32 Hauptsätze, propext/Quot.sound. Rev29 erweitert auf 1.455 Module; acht Hauptsätze G749 (Gradient/Gauge) und sieben Hauptsätze G750 (LPO+präzisionsweise gleichzeitige Approximation). Beide NEUEN Module sind ungetestete Lean-Kandidaten. Letzter voller Konsolidierungscheck Rev23, kein Vollbuild dieser Runde.

Hostprüfung: `bash PHASE_II/REV29/check_host.sh`

Prämissenstatus: vier neue datenbezogene Kopfentscheidungen im ausdrücklich relativen Geltungsbereich; kein Schluss über Existenz beliebiger Instanzen. Ungeklärte Klassen verbleiben. Neue Module bleiben Kandidat bis zum Lean-Kerneltest. Keine Hostlogs im ZIP.

# CNNA R188 · Phase II · Rev27 (Prämissenforschung, Kandidat)

Rev26-Hostpatch ist die bestätigte Basis: 1449 Module, Rev23 letzter Vollcheck. Rev27 ergänzt G745 mit 17 Hauptsatzkandidaten zur Restenergie, Vollständigkeit und Prämissenstärke.

## Eine Registry, drei Status

`RESEARCH_REGISTRY.json`: `kandidat`, `kernelgeprueft`, `integriert`. Letzteres verlangt bestätigten produktiven Build und genügend intrinsisch gerechtfertigte Voraussetzungen im genauen Satzgeltungsbereich. `kanonizitaet` separat. Relative Typverträge und beliebige Parameter sind kein Nachweis ihrer kanonischen Verfügbarkeit für einen beliebigen Träger. Ein bedingter Satz bleibt mathematisch korrekt; ein grüner Build reicht nicht zur positiven Kanonizität. Technischer/Historienindex ohne mathematischen Anspruch ist nicht anwendbar. Die 96 P-Einträge bleiben kommentierte Forschungsfragen, die 39 B-Einträge und 70 T-Einträge bleiben Navigation. `formal_scope` grenzt die integrierten Teile der 19 Karten ab; die übrige Beweispflicht bleibt Kandidat.

## Prämissenindex

`satzindex` und `praemissen_klassen` liegen in derselben JSON. Grundlage ist Claudes Rev15-Snapshot: 18180 gescannte öffentliche/nichtinterne Sätze ohne Audit-Namespaces; 19108 Prop-/Instanzbinder an 9268 Sätzen; 553 Kopfklassen. 510 Typtexte wurden im alten Scanner gekürzt; Datenargumente, interne Theoreme und explizite Satzzeilen bei null Hypothesen fehlten. Ergänzend ist das genaue Rev12-Satznameninventar und der neue öffentlich benannte Quellbestand erfasst. Die Abdeckungskennzeichnung jedes Satzes unterscheidet die Fälle; fehlende Binderzeilen sind **kein** Beweis für Voraussetzungslosigkeit. Die erste Klassentriage benennt globale Zusatzprinzipien, relative Träger-/Typbedingungen sowie kontextabhängige Köpfe und weitere Forschungsfamilien. Nicht jede konkrete Verwendung ist semantisch geprüft. Kein automatischer Aufstieg zu integriert aus einer Kopfkonstante. P94 bezeichnet beispielsweise konkret den Binder `hCard`, nicht alle Gleichheiten.

```bash
python3 tools/filter_registry.py --bereich klassen --offen
python3 tools/filter_registry.py --bereich saetze --status kernelgeprueft --kanonizitaet nicht_kanonisch
python3 tools/filter_registry.py --bereich saetze --art TreeR.ChoiceNN --details
python3 tools/filter_registry.py --bereich saetze --familie frame_spektral_transport
python3 tools/filter_registry.py --satz b23y_effective_general --details
python3 tools/filter_registry.py --bereich saetze --binder-suche hCard --details
python3 tools/filter_registry.py --bereich saetze --konstante TreeR.SequenceLifting --details
python3 tools/filter_registry.py --faden T37 --details
```

## Neuer mechanischer Export (gegen bereits gebauten Bestand)

```bash
bash tools/refresh_premises.sh
```

Verwendet die Imports und exakte Modul-Allowlist des bestehenden Environment-Exporters, also kein manuell zu pflegendes zweites Importinventar. Erwartet T-Zeilen zu allen Theoremen inklusive interner sowie B-Zeilen zu sämtlichen äußeren Bindern (Prop, Instanz, Daten); keine künstliche Längenkürzung. Die Typen werden durch Lean pretty-geprintet; die vollständigen direkt verwendeten Konstanten werden mitgeführt. Versteckte in Definitionen/Strukturen enthaltene Voraussetzungen und die Semantik der Parameter sind auch danach nicht automatisch entschieden. Werkzeug im vollständigen Rev23-Hostlauf bestätigt; Exporter-Merge in Rev25 für Erhalt der Reviewfelder überarbeitet. Der Lauf braucht weder lake check noch einen neuen mathematischen Build.

Die ausgegebene Datei `CLEAN_HOST_LOGS/PREMISEN_AKTUELL/premises.tsv` ist der **aktuelle abgeleitete Forschungsindex**, nicht historisches Hostlog. Sie kann zur nächsten mathematischen Runde übergeben werden. Die bestehende Registry wird auf dem Host nicht überschrieben. Optional lässt sich mit `python3 tools/premise_index.py --export CLEAN_HOST_LOGS/PREMISEN_AKTUELL/premises.tsv --output /tmp/registry_entwurf.json` eine aktualisierte Registry vorbereiten; keine automatische Freigabe neuer Sätze. Neue Köpfe bleiben ungeklärt, bisherige Klasseneinordnungen werden wiederverwendet. Eine solche Ausgabedatei ist ein Entwurf, kein zweites Register.

## Prüfablauf

`python3 -B CLEAN_VERIFY.py` prüft Datei-/Quellinventar wie bisher. Normale mathematische Iterationen: produktiv implementieren, inkrementelles `lake build`, gezielte Axiomprüfung; den neuen Prämissenindex nach bestätigtem Build aktualisieren. `bash CLEAN_HOST_CHECK.sh` einschließlich lake check erst bei größeren mathematischen Abschlüssen. Hostlogs nicht in das Projekt-ZIP; nur letzte vollständige Buildbestätigung extern aufbewahren. Kein Einzelhash-/Axiomprofilregister und keine zusätzlichen technischen Statusaudits. Frühe Berichte sind historische Arbeitsstände. Bekannte Warnungen G704 und Deprecations G735 bleiben unverändert; sie sind keine neuen mathematischen Befunde.

## Historischer Konsolidierungsstand Rev24

Rev23 ist vollständig hostgeprüft. Rev24 ändert keine Lean-Quelle und benötigt keinen neuen Build. Alle 19 Phase-II-Kernbefunde sind im jeweiligen Geltungsbereich integriert. Der vollständige aktuelle Binderindex ist in RESEARCH_REGISTRY.json enthalten. Kanonizität bleibt eine mathematische Einzelfallprüfung. Siehe PHASE_II/REV24/STATUS.md und ASTRA_ZWEITER_FORSCHUNGSANGRIFF.md.

Der nächste Prämissenexport kann nach einem erfolgreichen Hostlauf mit `python3 tools/premise_index.py --export CLEAN_HOST_LOGS/PREMISEN_AKTUELL/premises.tsv --host-confirmed --output /tmp/registry_entwurf.json` zusammengeführt werden. Keine automatische mathematische Integration. Der vollständige Environment-Export bleibt künftig in seiner eigenen Datei, ohne stdout-Duplikat. Keine eingebetteten Hostlogs.

## Aktueller Hostschritt Rev25

`bash PHASE_II/REV25/check_host.sh` — kein `lake check`. 84 Kopfentscheidungen, 171 weitere Vorschläge, 6542 konkrete Reviewbefunde bleiben getrennt von Satzfreigaben. `--binder-kanonizitaet` filtert nur explizite Einzelfallbewertungen (sonst ungeklärt); `--kopf-kanonizitaet` filtert unabhängig davon die Kopftriage. `--review-rolle` durchsucht die Rev25-Reviewrollen. Ein erneuter Export erhält die Einzelfallbefunde bei unverändertem elaboriertem Satz- und Bindertyp. Änderungen abhängiger Definitionen erfordern weiterhin erneute fachliche Prüfung.

## Aktueller Hostschritt Rev26

`bash PHASE_II/REV26/check_host.sh` — Rev25 bestätigt, G744 neuer Kandidat. Details in PHASE_II/REV26/STATUS.md. Rev26-Kopfentscheidungen und konkrete Trägervertragsprofile siehe `rev26_review` in derselben Registry. Kein Vollcheck erforderlich.

Rev27: Rev26-Hostpatch bestätigt, 1449 unveränderte Altmodule; G745 neuer Produktivkandidat. Aktueller gezielter Hostschritt: `bash PHASE_II/REV27/check_host.sh`. Siehe PHASE_II/REV27/STATUS.md.

## Aktueller Hostschritt Rev28

Rev27 bestätigt. G746 byteidentisch aus Claudes extern geprüfter Quelle; G747/G748 neue Kandidaten. `bash PHASE_II/REV28/check_host.sh` — kein lake check. Siehe PHASE_II/REV28/STATUS.md.

## R50 research consolidation (not host-released)

See `PHASE_II/CONSOLIDATION_R50/README.md`. The 30 individually hostchecked Run-2/Run-3 candidate sources are included as one new default Lake library. Combined imports, release audits and a new current theorem/environment export remain subject to independent host checks. The registry Rev38 theorem index is a historical snapshot; see `research_run2_run3_consolidation` instead of treating the old index as current.


## R55 – Layer-separated research and R54-Cover integration

Host-approved base R54: full combined kernel build/check success. The 3 R54 hostchecked theorem files (including the complete 2-element kernel proof) are now entered as the R55 *combined* Lake build candidate; old mathematical sources remain untouched. Three new Lean research files remain *staged and untested*. The new `PHASE_II/RESEARCH_R55/LAYER_SEPARATION.md` distinguishes primitive Ω paths/acyclicity, chart arithmetic, finite DtN response couplings, and effective operator periods. Exact finite Schur-star countermodels are provided but not incorrectly promoted to global Ω formal theorems. Registry+knowledge base reference all 15 PB00–PB14 tasks, gaps and sources. The historical Rev38 theorem index must be regenerated after host release.

## R56 research candidates (not integrated)

See `PHASE_II/RESEARCH_R56/README.md`. Two standalone Lean candidates study strong closure of the named Haar image under ChoiceNN and a bridge from the G0j18 free-energy polarization to the actual G173 finite Ω-DtN response. Ten new theorem queries are **not kernelchecked**. No productive mathematical source, Lake inventory or historic thread membership is changed. R55 remains the last host confirmed base until a subsequent kernel/release.


## R57 – Non-vacuous finite Ω-star research correction (STAGED, not hostchecked)

The source-exact R56 host-review input remains unchanged. `r56_actualOmegaStar_offdiag` presupposes both globally `C.terminals.memB = FTree.dropB v` and that all finite terminals live inside `FTree.starTree v`. For every positive b this is contradictory: a grandchild is outside the star but is selected by the global predicate. The new staged R57 module explicitly refutes that premise combination, constructs a genuine finite leaf terminal family and chart, proves *local* agreement of terminal membership with `dropB` on star vertices, and derives the intrinsic Ω finite DtN-entry coefficient using existing `G0j19` and `FTree` results. The actual `G173 omegaFiniteDtNMatrix` identification remains separately conditional on the R56 flux/polarization candidate. Current productive Lake inventory remains 1519 modules. Registry and deterministic knowledge projection record 6 R57 findings, 7 obligations and one supersession edge; no new kernel PASS is asserted. See `PHASE_II/RESEARCH_R57/README.md` and `HOST_HANDOFF.md`.

## R58 – R56/R57C konsolidierter Prüfstand

Die produktive Bibliothek `R193_R56R57Closure` enthält die beiden extern standalone-geprüften Quellen zur bedingten benannten Haar-Vollständigkeit und zum konkreten G173-Ω-Stern-DtN. Die originale widersprüchliche R56-Auswahl bleibt byteidentisch archiviert; die gepatchte lokale Sternauswahl ist formal getrennt. **R58 als Gesamtprojekt noch nicht kernelgeprüft**; R55 bleibt bis zum gemeinsamen Build die grüne Referenz. Registry und Wissensbasis zeigen alle getrennten Status, auch `ChoiceNN` und die feste Terminal-/Ankerwahl. Nach R58-Host-PASS aktuellen Export für 1521 Module erzeugen.


## Verbindlicher Forschungs-Preflight ab 3.0013

Vor neuen Beweisen Registry, Hauptfäden und tatsächliche Quellen abgleichen. `tools/knowledge_preflight.py` ergänzt die kuratierte Suche um das registrierte Quellinventar und Satztypen. Siehe `PHASE_III/Phase3_0013/GENESIS_CORRECTION.md`.
