# Prüfauftrag: Konsolidierung R50

1. Alle 30 neuen Module im gemeinsamen Importkontext kompilieren; besonders neue Modulsyntax von B01, Namenskollisionen, `Run2C` gegenüber zwei historischen Teilkopien und `ExternalPhaseAdjoint` in seiner **korrigierten** C-Fassung prüfen.
2. Sämtliche extern geprüften Sätze mit `#print axioms` transitiv gegen `propext`, `Quot.sound` prüfen, keine `Classical.choice`, `sorryAx`, Benutzeraxiome. Das Kernelergebnis darf nicht durch bloße Textsuche ersetzt werden.
3. Gesamtes Produkt mit `lake build`, `lake check`, `lake build Audit ReleaseAudit LocalStarAudit ResearchAudit` prüfen. Die genaue Hosttoolchain und die Exitcodes dokumentieren; `lake check` allein ist kein Einzelaxiomnachweis.
4. Nach Integration den aktuellen Environment-Export (R-ENV) erzeugen und den historischen `satzindex` nur durch einen **tatsächlichen** hostverifizierten Export ersetzen oder klar als Snapshot gekennzeichnet lassen.
5. `RESULT_STATUS.tsv` befundweise auf die tatsächlichen Lean-Signaturen und ihre Quantoren prüfen; B05-3 (strikte Apartheit vs Ne), B05-2 (nur ein Ersatzparameter), B04-1 (kein Transport-Naturality) und G687 (wortlängendependente Metrik) explizit gegentesten.
6. Die offen gebliebenen Beweisobliegenheiten aus `OPEN_PROOF_OBLIGATIONS.tsv` getrennt bearbeiten. Noch keine Gesamtsätze oder Auswahlprinzipien als Prämissen einschleusen. Scheitert eine Formalisierung, soll sie offen bleiben.

Mitgeliefert sind originale hostgeprüfte Quellhashes; weder der externe Einzelcheck noch die statische Artefaktprüfung ist ein neuer Hostrelease.
