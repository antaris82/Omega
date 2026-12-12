# Hostprüfungen Rev39 (kein fingierter PASS)

1. `python3 -B CLEAN_VERIFY.py`
2. Bisherigen Rev38-Buildstand verwenden. Den Kandidaten separat prüfen:
   `lake env lean -DmaxHeartbeats=0 PHASE_II/CONVERGENCE_AUDIT_REV39/G768NonvacuityCandidates.lean`
3. Axiomprofile der zwei neuen Sätze durch temporäre Lean-Datei mit Importen und `#print axioms LocalStar.TransverseAlternating.r39AlternatingZero_app` sowie `#print axioms LocalStar.Rootless.r39TrackedHaarZero_nonempty` und `#print axioms LocalStar.Rootless.r39TrackedHaarZero_pinned` prüfen; kein `Classical.choice` oder `sorryAx`.
4. Neuen Fadenexport an **Ort außerhalb des Projektbaums** schreiben: `bash tools/fadenkarte/run.sh /tmp/cnna_faden_rev39 tools/fadenkarte/FAEDEN_KONFIG_ASTRA_KANDIDAT.json`.
5. Rohgraph und Binderexport archivieren; dann `python3 tools/fadenkarte/convergence_gate.py . /tmp/cnna_faden_rev39/fadenkarte /tmp/cnna_faden_rev39/quality`.
6. Für finale Freigabe die Endsätze manuell bestätigen, Lücken nachtragen und Lauf erneut erzeugen; Gate vor einer Astra-Anfrage erneut prüfen.

G768 ist eine **Nicht-Modul-Testdatei**, nicht in `lakefile.toml` oder PROJECT_MODULES.tsv. Bis zur Hostbestätigung keine mathematische Schließung beanspruchen.
