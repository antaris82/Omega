# R92 P55: einziger Kandidaten-Hostlauf

```bash
bash PHASE_II/RESEARCH_R92_P55_EXPLICIT/host_check_P55_R92.sh /tmp/cnna_p55_r92
```

Der Befehl führt `CLEAN_VERIFY.py`, den exakten rationalen Wortmodelltest und **genau einen** `lake env lean`-Aufruf mit sechs `#print axioms` durch. Keine alte Auditbibliothek, kein Gesamtbuild, kein Lake-Check oder Environmentexport. Ein Lean-Elaborationsfehler ist FAIL; die Kandidaten sind vor Ausführung **nicht** kernelgeprüft.

**Ziel der aktuellen Datei:** formal prüfen, dass geometrisch gedämpfte punktweise Residuen zu echten Haar-Traces werden, dass die explizite binäre Stage gültig ist und dass zwei offen deklarierte Beweisobliegenheiten via G575 P55 ergeben. P55 selbst ist ausdrücklich NICHT voraussetzungslos gezeigt. Das ist kein verschleiertes `sorry` und keine Integration unbewiesener Theoreme.

Stand der Basis R91: R215-Inkrementalbuild auf dem Host mit 745 Jobs und sechs zulässigen Axiomprofilen bestätigt; Checksummentreue des eingereichten Logs geprüft.
