# CNNA Rev40 – Fadenklassifikation und Kohärenz-Audit

**Keine mathematische Codeänderung.** Grundlage: vom Nutzer hostbestätigter Rev39-Hostpatch.

* Neu: 16 Disziplinen, 25 Komplexe, alle 70 Registry-Fäden mit überlappenden Haupt-/Nebenrollen, 60 Unterfadenkandidaten, 280 tatsächlich existierende Zielsatzkandidaten samt Quellzeile.
* Neue Modulzuordnungs-Sicht für alle 1.472 Module: 860 alte Registry-Zuordnungen, 136 technische Verification-Module, 17 quellengeprüfte fachliche Neu-Zuordnungen, 459 noch manuell zu prüfende. Kein verdecktes Vollständigkeitszertifikat.
* 73 registrierte Prämissendossiers als 26 unklassifizierte plus 47 nichtkanonische Kopfklassen; G768-Nonempty wird korrekt als lokal konstruiert, nicht als universelle nichttriviale Existenz geführt.
* Typisierte Beziehungs-Kandidaten mit Beleg, getrennt nach `teil_von`, `benutzt`, `kreuzt`, `analog_kandidat`. Kein unbelegter `transportiert`-Status.
* Beigefügte bisherige Rev39-Cluster und Methode von Claude; Graph und Binderexport werden wegen Speicherdruck nicht noch einmal im Vollprojekt archiviert, nur mit SHA256 referenziert.
* Neue reproduzierbare Offlineskripte ohne Lean und hostgestützte Exportskripte für das aktuelle Lean-Environment.
* `CLEAN_VERIFY.py` prüft Quellen-, Manifest-, Lake- und Architekturkonsistenz. Die lokale Taxonomiekontrolle ist nicht der Lean-Kernel.
* Astra bleibt explizit gesperrt, bis die redaktionelle Verifikation der Kandidaten abgeschlossen ist.
