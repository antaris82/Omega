# CNNA R220 – ein aktueller Kernelgraph, keine redundanten Historienexports

## Mathematischer Stand
- Der R218-P55-Hauptsatz `LocalStar.Rootless.r96E_P55` ist durch den eingereichten Hostlauf (633 Jobs, 41 zulässige Axiomprofile) bestätigt.
- Der aktuelle deklarationsgenaue T/V-Graph wurde vom Host mit gezieltem Build der zehn jüngeren Bibliotheken (762 Jobs) geliefert. Seine SHA256SUMS und der mit R78 zusammengeführte Graph wurden verifiziert.
- 26.743 Lean-Deklarationsknoten, 266.397 Typ-T und 556.121 Wert-V-Kanten. P55 hat 3.238 erreichbare Namen, davon 3.016 im exportierten Deklarationsgraphen und 222 externe Bezugnamen.
- V-Ableitungspfade (aus **echten** Kernel-Referenzen) führen von P55 über `r96C_formTailBound` und die Schichtbeweise zu `omegaHaarSeriesSpectral_vanish` (G464), `omegaHaarWeightedPair_block_test` und `omegaHaarFiniteEnergyPair_block_test` (G449); `omegaHaarBinarySpectralVector_nonzero` (G575) ist ebenfalls als V-Vorfahre erreichbar.

## Nur noch ein aktiver Graph
- Primärgraph: `PHASE_II/HAUPTFADEN_HILBERT_R79/CURRENT_KERNEL/graph.tsv`.
- Provenienz: `CURRENT_KERNEL/PROVENANCE.json`, einschließlich Hash des originalen Hostexport-ZIPs und seiner internen Dateien.
- Kompakte Nachweiswege: `CURRENT_KERNEL/P55_V_PROOF_WITNESSES.json`; sie werden aus dem Graphen verifiziert, keine zweite vollständige Kantenliste.
- Aktueller Import-/Quellindex: `R218_SOURCE_CURRENT/`; alle zehn Konsolidierungen ab R81 erfasst.
- Die vorherige R78-Kernelkopie, R72-/R78-Derivate, veraltete Fadenkarten und der R80-Kernel-Teilexport wurden **entfernt**, statt den neuen Graphen zusätzlich zu speichern. Ältere Forschungsquellen und die von aktuellen Tools verwendeten Registry-Metadaten wurden nicht pauschal gelöscht.

## Unabhängige Validierungen
- Host SHA256SUMS (10 Dateien): PASS, vollständiger neuer Graph: SHA256 PASS.
- Aktuelle Source-Module und Importhülle: 1.556 Module; Validator PASS.
- P55-Kegel und eindeutige V-Pfade zu G464/G449/G575: PASS.
- Negativproben: manipulierte Graph-Prüfsumme, verfälschter G464-V-Pfad und fehlender H-B19-Abhängigkeitseintrag werden jeweils abgewiesen; rückgesetzter Bestand besteht.
- Knowledge-Projektion und Rev44-Regressionen: PASS.
- Kein neues Lean kompiliert; die Host-Prüfungen stammen aus den eingereichten Protokollen.
- Release-Kernelprüfung `lake check`/vollständige Audits: weiterhin nicht durchgeführt.

## Grenzen
Ein Kernel-T/V-Deklarationsgraph liefert syntaktisch überprüfbare Beweisabhängigkeiten. Er beweist nicht die semantische Neuheit einer Theorie oder eine global unbedingte Vollständigkeit aller Klassenfolgen. Der R218-Stand ist hostgezielt gebaut, kein vollständig neu bestätigter Release. Ältere R72-/R78-Snapshot-Verifikatoren wurden durch einen aktuellen Fail-Closed-Validator ersetzt.
