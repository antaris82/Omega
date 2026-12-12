# Rev35 – gezielter Host- und Gegenprüfauftrag

1. Prüfe zuerst G760 byteidentisch (SHA256 764155e88e2c0d16a89c21836b05119e24786f5b05bc7d44f413a5fa0b8dce7f). Der externe Kerneltest hat zehn Sätze akzeptiert. Die integrierte Auditprüfung soll transitive Axiome kontrollieren.
2. G761: Prüfe besonders die `rw [r31PairDecode_index ...]` Schritte, `r35PiOne_comprehension`, Bool-Entscheidbarkeitsnachweise und den Umgang mit dem Prop-Beweis in `omegaBooleanSearch_first`. Falls Elaborationsfehler auftreten: minimal korrigieren, keine neuen Axiome, und kein `Classical`.
3. G762: Prüfe `mkR_reg`-Richtung, `r35pos_iff_posGap` und den Namenstyp `CSeq K`. Die drei Varianten der Restenergieannahme müssen explizit bleiben.
4. Kontrolliere auf verdeckte stärkere Voraussetzungen in den Typen. Insbesondere dürfen im Schluss `SigmaOneComprehension → Σ2/Π2-Komprehension` nur schon gegebene Bool-Atome auftreten.
5. `lake build` mit allen R87-Globs und Fail-Closed-Audit für G760/G761/G762. Axiomobergrenze `{propext, Quot.sound}`, `sorryAx`/`Classical.choice` verboten.
6. Falls die neue arithmetische Closure bewiesen wird: Gegenbeispielsuche, ob dadurch `UniqueBinaryChoice` für **beliebige entschiedene Propositionen** folgen müsste. Diese Verallgemeinerung nicht aus atomaren Bool-Relationaldaten erschleichen.
7. Rückgabe: Logs, Änderungsliste, hostkorrigiertes Vollprojekt, SHA-256, Axiomsprofil; nur tatsächlich geprüfte Schritte als PASS melden.
