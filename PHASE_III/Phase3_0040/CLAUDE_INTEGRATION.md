# Hostauftrag 3.0040

Nur Integration der sieben bereits isoliert kernelgeprüften Deklarationen aus 3.0039. Keine neuen Lean-Kandidaten, keine Promotion der drei Kontrollen. Keine Vollrelease-Prüfung.

```bash
bash tools/host/host_incremental.sh /tmp/p3aq_integrated --baseline PHASE_III/Phase3_0040/HOST_EVIDENCE/HOST_BASELINE.json --premises --graph
```

Erwartet: genau Phase3_0039.UnitMetricBridge, tatsächlicher Graph-/Prämissenexport, sieben öffentliche Profile unverändert; Baseline, Status und HOSTLOGS. Keine Prognose neuer Hilfsknoten oder Klassen. Kontrolliere CLEAN_VERIFY. Optional rein inhaltliche kurze adversariale Prüfung der Synthese (insbesondere uniforme Präfixabschätzung, keine neue Formalisierung). Fokus: statisches Ω, Arity allgemein, kontinuierliche Response-Räume; bestehende p-adische Linie bleibt getrennt. Rev48/196/289 unverändert.
