# Rev21 – Wort-, Quotienten- und Randstruktur

Rev20-Hostschritt bestätigt (1556 Default-Jobs; 14 Hauptsätze / 31 Konstanten). Alle bisherigen 1441 Lake-Quellen bleiben unverändert. B27.1, B11.2/B28.2 (allgemeine Aussagen) und P39.1 sind integriert im dokumentierten Umfang. P39 selbst bleibt Zusatzannahme; keine unbedingte skalare Vollständigkeit.

Vier neue Produktivmodule, 23 öffentliche Hauptsatzkandidaten:

- `LocalStar.SymmetryThreeLetterSeparation`: Claudes extern kernelgeprüfte dreistufige Trennung (Fin 3) in die bestehende NumberFoundation übertragen, mit `Child three`, `t3a/t3b/t3c` und `three_cases`. Die Fin-Fassung wird wegen der Projektgrundlagen nicht eingebaut; der Übertrag ist noch nicht kernelgeprüft. Allgemeine Kriterien bleiben integriert, die konkrete Projektinstanz ist Kandidat. Sie behauptet ausdrücklich keine kanonische Positivmarkierung.
- `LocalStar.UnaryFractionImage` (B11.1): exaktes Rohbruchbild auf UnitChild, Ausschlüsse 0 und −1, Stabilität des Bildkriteriums unter `Frac.Eqv`. Konstruktive Zeugen mit Tiefen (p+D,q+D,q) aus normalisierter TreeZ-Darstellung. Keine Behauptung einer allgemeinen Körperstruktur des unären Quotienten.
- `LocalStar.PrefixCompactnessCriterion` (P31.1): Kompaktheit iff Existenz einer endlichen erschöpfenden Alphabetliste und Fan-Prinzip, einschließlich leerem Alphabet. Das Fan-Prinzip erzwingt die Beschränktheit aller Funktionen α → TreeN; für α=TreeN wird es daher ausgeschlossen. Kein unbedingter Fan-Satz für endliche Arität ≥2.
- `TreeAnalysis.RayFiniteStageCriterion` (B02.1): endliche Alphabetstufe iff gemeinsame strikte Schranke, beide Arten von Fortsetzung in jedem Zylinder, Nichtinvarianz unter LevelPerm und exaktes Kriterium der Vorwärtserhaltung. Keine Übertragung auf wurzellose Ends oder Response-Automorphismen behauptet.

Finite Modellproben `model.py` prüfen unäre Rohbrüche, Skalierung, Zylinderfortsetzungen und Positivbuchstaben. Sie sind keine Prüfung des allgemeinen Fan-Prinzips. Keine eigenen Lean-Builds. Alle 23 neuen Hauptsätze bleiben Kandidaten. Host: `bash PHASE_II/REV21/check_host.sh` (inkrementell und gezielte Axiomprüfung). Kein lake check, keine eingebetteten Hostlogs. Erweiterter mechanischer Prämissenexport separat hostzuprüfen.
