# Dokumentationsnachtrag FR-01 zum hostbestätigten Rev36

**Datum:** 2026-11-21. **Änderungstyp:** ausschließlich Forschungsdokumentation und Registry-Verweis. **Keine neuen mathematischen Lean-Deklarationen; keine umgedeuteten bestehenden Theoremstatus.** `meta.revision` bleibt daher 36.

**Ausgangsarchiv:** `CNNA_R188_PHASE_II_REV36_KANDIDAT_VOLLPROJEKT.zip`  
SHA-256: `148909b66548869d98e45e87f7fffc46e6efbb16a5134823b28a22efca670bbe`.

**Prüfnachweis der Ausgangsbasis:** `HOSTLOGS_REV36_STEP.zip` aus dem Benutzer-Hostlauf; `lake build` 1585 Jobs erfolgreich, Audit G763–G765: 3 Module/70 Konstanten, 14 Hauptsätze höchstens `propext` und `Quot.sound`.

**Dateidifferenz:**

- Neu: `FUTURE_RESEARCH/` mit sechs ausführlichen Forschungsakten, maschinenlesbarem Index, 26 überprüfbaren Deklarationsankern, Abhängigkeitskarte, Vorlage, Übergabe-/Wiederaufnahmebrief und Dokumentationsvalidator.
- Verändert: `RESEARCH_REGISTRY.json` erhält ausschließlich den top-level Schlüssel `future_research` für dauerhafte Auffindbarkeit. Historische Metadaten werden nicht umgedeutet.
- Angepasst: `CLEAN_MANIFEST.tsv` wegen neuer Dokumentationsdateien und des Registry-Verweises.
- **Unverändert:** sämtliche 1494 vorhandenen `.lean`-Dateien (darunter 1470 Lake-Module), `lakefile.toml`, `lean-toolchain`, Audits und andere Bestandsdateien.

**Prüfart:** Bytevergleich aller `.lean`-Dateien zur Ausgangs-ZIP, `FUTURE_RESEARCH/validate_future.py`, `CLEAN_VERIFY.py` und ZIP-CRC-Test; diese Tests sind **keine neue Lean-Kernelprüfung**. Das ganze ZIP ist somit nicht als neue mathematische Revision zu behandeln.

**Wiederherstellung:** Archiv entpacken, `python3 -B FUTURE_RESEARCH/validate_future.py` und `python3 -B CLEAN_VERIFY.py` ausführen. Ein bereits grüner Lean-Build des ursprünglichen Rev36 wird durch diese Dokumentationsänderung nicht mathematisch verändert.
