# R56 – Kernelauftrag und Konsolidierungskontrolle

**Basis:** R55 hostgrün, 1519 Module, 235 Libraries. Die vollständigen bisherigen Lean-Quellen und der Exporter sind byteidentisch erhalten. Neue Quellen liegen ausschließlich unter `PHASE_II/RESEARCH_R56/STAGED/`.

**Host-Aufruf im entpackten Root:**

```bash
bash PHASE_II/RESEARCH_R56/check_host.sh /tmp/cnna_r56_host
```

Der Host prüft die zwei Dateien `R56HaarStrongClosedOfChoice.lean` und `R56FiniteDtNPolarizationBridge.lean` getrennt und validiert zehn transitive `#print axioms`-Abfragen. Zulässig `propext`, `Quot.sound`, keine `Classical.choice`, keine `sorryAx`, keine neuen Axiome. Bei FAIL ist der jeweilige Satz **nicht** formal bewiesen. Typ-/Kernelfehler lokal ursächlich korrigieren, dann neuer Hostlauf. Der R55-Log im Evidence-Ordner ist nur der Baseline-Beleg.

Bei vollständigem PASS: R57 als separate Version mit genau den bestätigten mathematischen Quellbytes produktiv integrieren; `lake build`, `lake check`, `lake build Audit ReleaseAudit LocalStarAudit ResearchAudit`, dann vollständigen typ- und abhängigkeitstreuen Environment-Export erzeugen. Kein neuer Typ im historischen Registry-Rev38-`satzindex` vor dem echten Export.

**Offene Geltungsgrenzen:** `r56_actualOmegaStar_offdiag` ist konditional auf einen konkreten Chart. Dass solch ein Sternchart in Ω mit der richtigen Terminalmenge existiert, bleibt die eigene Pflicht R56-D-02. `ChoiceNN` ist ausdrücklich vorausgesetzt, nicht hergeleitet. Starke Haar-Cauchy-Konvergenz bedeutet nur den vorhandenen expliziten modulierenden Konvergenzbegriff, keine Hilbert-Riesz-Spektraltheorie.
