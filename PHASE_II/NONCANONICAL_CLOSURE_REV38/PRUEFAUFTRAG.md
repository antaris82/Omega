# Rev38 – Hostprüfung und kritische Gegenprüfung

1. `lake build Rootless_Global.G767NoncanonicalConcreteDischarges`; alle 20 Theoreme und 10 Datenbeispiele syntaktisch und kernelmäßig prüfen; kein `sorry`, `admit`, `Classical.choice`.
2. `lake build` und Fail-Closed-Axiomprotokoll; nur `propext`, `Quot.sound` zulässig.
3. Besonders prüfen: `r38BinaryArity_form_nonneg` mit `add_sub_cancel_right`; Imports `LocalStar.ResponseGenesisActualFrameRead` und `LocalGlobalBridge.GraphComparison` (kein zyklischer DAG); Typannotation `ForwardRay b axis`.
4. Bei Fehler ausschließlich minimale Quellkorrektur, alle veränderten SHA-/Ankerwerte nachführen.
5. Anschließend die alten Aufrufstellen der 16 Abdeckungen umstellen, sofern die unbedingten Anschlusssätze inhaltlich identisch sind. Die alten theorem-Signaturen nicht unbemerkt ändern.
6. Die zehn Datenkonstruktionen reichen nicht als Zeugen für die tatsächlich beabsichtigten nichttrivialen Modelle. Für jede relevante konkrete Instanz eigene Existenzaufgabe führen.
7. `b12b`-Ziele aus G12 separat als offenes mathematisches Forschungsproblem prüfen; kein beweisloses Prinzip einschmuggeln.
8. Erst nach neuer Environment-Binderaufnahme die dynamischen Binderzahlen fortschreiben. Alles andere wären Snapshot-Zahlen.
