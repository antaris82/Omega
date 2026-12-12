# R253 – Hostprüfung der produktiven Konsolidierung

**Auftrag:** unabhängige Prüfung und Wissenspflege, keine neue umfangreiche Lean-Formalisierung.

## Provenienz und Umfang

Basis: R252/R252C hostbestätigt (133 bzw. 38 Profile; 17 archivierte Hashes). R222 und R223 sind separat isoliert bestätigt. Die 82 Quellfiles sind auf 84 mathematische Lake-Module verteilt, mit einer zusätzlichen Auditdatei. R221 (9 Brückenkandidaten) besitzt keinen belastbaren Kernelnachweis in der verfügbaren Basis und bleibt separat außerhalb des Default-Targets. R232/R233 enthalten keine zusätzlichen zu migrierenden Lean-Quellen in dieser Basis. Kein neuer mathematischer Satz. Keine neue Zahlfoundation. Zwei generische Teilauslagerungen: R229-Skalarzertifikate und R251C-Normalformen zweier Involutionen. 49 gezielte Sichtbarkeitswechsel; 394 private Theoreme verbleiben privat. 2.163 erkannte Deklarationssegmente gegenüber der Ausgangsbasis normalisiert unverändert. 1.471 explizit öffentliche Theoreme, davon 49 bisher private Hilfstheoreme. Diese Zahlen sind Quellzählungen, keine Anzahl aller Lean-Konstanten.

`MIGRATION.json`, `DECLARATIONS.tsv`, `PRIVATE_EXPORTS.tsv` und `SOURCE_REFERENCES.tsv` dokumentieren die Umstellung, `EXPECTED_PUBLIC_THEOREMS.txt` die öffentliche Satzabdeckung. Quellenreferenzen sind keine Kernel-T/V-Kanten. Die neuen Modulgrenzen und generischen Imports müssen neu elaboriert werden. Frühere isolierte Runner sind ab R253 nicht mehr gültig; ihre ursprünglichen Fassungen liegen im jeweiligen Originalarchiv. Historische Übergaben bleiben Herkunftsdokumente.

## Ein Hostlauf

```bash
bash PHASE_II/CONSOLIDATION_R253/host_check_R253.sh /tmp/r253_host
```

Alternativ `bash CLEAN_HOST_CHECK.sh /tmp/r253_host`. Der Lauf bricht bei der ersten gescheiterten Phase ab. Er baut zunächst die neue Bibliothek, dann Default-Targets, `lake check`, die vier Audit-Targets und alle registrierten Bibliotheken (inkrementell). Eigenständiger neuer Fail-Closed-Audit erfasst alle Konstanten der 84 neuen mathematischen Module, einschließlich privater und generierter Deklarationen. Der bestehende vollständige Export prüft alle Projektmodule und transitiven Axiome. Historische technische Auditmodule behalten ihre bestehende Ausnahme für `Classical.choice`; mathematische Module erlauben ausschließlich `propext` und `Quot.sound`.

Der Lauf verwendet die vorhandenen exakten Modellregressionen R250/R251/R252 und Rev44, exportiert die tatsächlich elaborierten Satzprämissen sowie die T/V-Graphansicht. Die Rohdaten der tatsächlichen Konstantenreferenzen und die bisher verwendete Hilfskonstanten-auflösende Graphansicht sind zu unterscheiden. Neue Quellen- und Kernelabhängigkeiten nicht vermischen. Der Export erfasst neue öffentliche Sätze mit Modulbesitz und tatsächlichen Typen. Keine bloßen `#print axioms`-Stichproben als Ersatz für den All-Konstanten-Audit.

Falls ein Import, privater Name, lokales Attribut, `open` oder Modulkontext fehlt: minimal reparieren, keine mathematische Änderung stillschweigend. Bitte zuerst die fehlerhaften Stellen gezielt prüfen und nur die betroffenen Module erneut bauen. Statische Generatorchecks sind auf der Kandidatenfassung bereits ausgeführt; ein Kernelbuild war hier nicht möglich.

R221 optional getrennt prüfen (`lake env lean PHASE_II/RESEARCH_R221_BRIDGES/R221_Bruecken_Lean_Kandidaten.lean` nach erfolgreichem Grundbuild). Nicht mit dem grünen R253-Bestand vermengen. Bei Fehlern genügt ein präziser Bericht; ChatGPT übernimmt die Formalisierung.

## Wissensbasis nach dem Hostlauf

Erst `HOST_PASS.txt` plus tatsächliche Logs rechtfertigen den neuen Hoststatus. Der Runner erzeugt außerhalb der Quellen `RESEARCH_REGISTRY_REFRESH.json`, `FAEDEN_KONFIG_REFRESH.json`, `HOST_GRAPH_REFRESH.json` und eine neue Fadenkarte. Diese Dateien sind ein vorbereiteter Übernahmeentwurf, kein automatisch installierter Stand. Der aktuelle eingecheckte Kernelgraph bleibt R218/R220, bis der neue Export geprüft und übernommen ist. Bei Hostpatches zuerst `MIGRATION.json`, Deklarationszeilen, `PROJECT_MODULES.tsv`, Registry-Quellhashes und Manifest an den tatsächlich gebauten Stand angleichen; normalisierte Abweichungen zur Basis explizit dokumentieren. Nicht die Kandidatenhashes als Hosthashes fortschreiben.

Überprüfe danach den neuen Graphen auf aktuelle P55-V-Beweispfade, aktuelle H-HILBERT-Ziele und Ordnungsfaden-Endpunkte. Übernimm den neuen Graphen anstelle des alten, aktualisiere Provenienz, Hilbert-Grenzen, Prämissen, Hauptfadenvalidatoren und Knowledge-Projektion. Die vorhandenen H-HILBERT-Validatoren enthalten historische R218-Invarianten; diese nicht als Sollzahlen des neuen Exports behandeln. Trenne unveränderte historische Evidenz von neuen aktuellen Kennzahlen. Keine künstlichen Versionsfäden, keine redundanten Graphkopien. Kandidaten und offene Mehrpaar-Verträglichkeit bleiben offen. Die automatisch erfassten Binder sind noch keine semantische Kanonizitätsprüfung.

Wenn der Wissensabgleich Änderungen an der Beweisarchitektur benötigt, an ChatGPT zurückgeben. Keine neue große Formalisierungsaufgabe. Rückgabe bevorzugt: minimale Quellen-/Metadatenpatches, kompakte Build-/Auditlogs, aktueller Hostexport und Hashes. Kein zweiter Vollprojekt-Export nur für die Logs.
