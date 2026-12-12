# Phase 3.0005 – Prüfarchitektur und produktive Vorbereitung

## Tatsächlich geprüfter Hoststand

3.0004: 121 öffentliche Phase-III-Deklarationen, 14 Phase-III-Module / 193 Konstanten produktiv gebaut und auditiert, 1655 Lake-Module / 263 Bibliotheken. 21 weitere Deklarationen isoliert geprüft nach zwei technischen Korrekturen. Hostlog-Archiv: 38 interne SHA-256, Meilensteinexport: 54 interne SHA-256, jeweils geprüft. Kein neuer mathematischer Kernelbeweis durch 3.0005.

Die tatsächliche Registry und der T/V-Graph wurden übernommen. 196 Übergangsnotizen unverändert erhalten; Exportmerge korrigiert, tatsächlicher Hostexport replayt, 196/196 Notizen nachweislich erhalten. 14 produktive Module korrekt markiert. H-HILBERT: 8 semantische neue Ziele; 149 der bisherigen 406 Ziele sind in deren Abhängigkeitskegeln enthalten; neue Zielzahl 265, interner Kegel 3994. Alle alten Ziele bleiben erreichbar. H-ORDER-Endpunkte unverändert, gemeinsamer Kegel 3351. Keine neue Prämissenklasse, keine Klassenpromotion. 44 Instanziierungen als einzeln entladbar dokumentiert. Rev48 offen.

Die 21 isoliert kernelgeprüften Deklarationen in ChainGeometry/ProfileScale werden in der Quellkonfiguration produktiv vorbereitet (1657 Module). Ihre gepatchten mathematischen Quellen bleiben bytegleich. Vier Kandidatenindex-Zeilen waren trotz korrekter Quellhashes veraltet, nun anhand der wirklichen Deklarationszeilen korrigiert. Host-Deltabuild und neuer scoped Export stehen aus. Der globale Graph bleibt der bestätigte vollständige Stand 3.0004; keine neuen Kanten erfunden.

## Neue Prüfmodi

Siehe tools/host/README.md. Standard inkrementell: Lake-Cache erhalten, Quellhashvergleich, Rückwärtsimportclosure, Default-Build + betroffene optionale Bibliotheken, betroffener Axiomscan. Optional: Prämissen und T/V nur ausgewählter Module (kanonische Importreihenfolge). Vollständiger alter Meilenstein bleibt Release-/Aktualisierungslauf, jetzt mit dynamischer Phase-III-Abdeckung und Schrittzeiten. Keine automatische globale Promotion eines Teil-Exports. Release-Snapshot bzw. neuer inkrementeller Quellsnapshot nur nach bestandenem Runner.

Laufzeitursache der 42 Minuten nicht isoliert gemessen: Archivtimestamps sind einheitlich, Logs haben keine Schrittzeiten. Prämissenexport plausibler Kostenfaktor; lake check, collectAxioms, weitere Voll-Exporte ebenfalls. TIMINGS.tsv liefert künftig tatsächliche Daten.

## Prüfungen in dieser Arbeitsumgebung

Python-Planer: 18 Regressionen (Quelländerung, Rückwärtsclosure, optionale Bibliothek, Neuaufnahme, Entfernen, Toolchain, Dependency-Manifest, veraltete Hashes, Templategenerierung). Tatsächlicher 3.0005-Plan: genau zwei neue/betroffene Module, keine optionale Bibliothek. Scoped Parser mit aus tatsächlichen 3.0004-Exporten isolierten Teilmengen geprüft (keine neue Lean-Ausführung). Shellsyntax, CLEAN_VERIFY, Layer, Wissensbasis, Rev44, H-HILBERT und R253-Quellvalidator geprüft. Keine Laufzeitmessung mit Lean/Lake lokal möglich. Claude soll nur den neuen inkrementellen Lauf mit --premises --graph ausführen, nicht den Vollrelease.

## Nächste Mathematik

`ho`-Entladung aus den bereits hostgeprüften Kontrollen übernehmen, vollständige Grenzprofilidentifikation, scharfe Operatornorm, volle endliche Lie-Erzeugung. Diese Revision konzentriert sich bewusst auf die Prüfarchitektur; keine neuen mathematischen Sätze als erledigt ausgegeben.
