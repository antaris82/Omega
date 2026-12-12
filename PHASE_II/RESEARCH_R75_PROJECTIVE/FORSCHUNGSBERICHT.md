# R75 – Nachprüfung und Projektivsystem der Haar-Projektionsbilder

## Bestätigte Hostevidenz

- R74: fünf isolierte Sätze; Inkrementallauf PASS, nur `[propext, Quot.sound]`.
- R75C: drei Sätze zur Separation durch alle Spuren; zweimal isoliert kernelgeprüft; nur `[propext, Quot.sound]`.
- R72 ist die letzte vollständige Releasebasis. R206 ist neu und noch nicht gemeinsam hostgeprüft.
- Acht Sätze sind in **einem** produktiven Modul enthalten: R75C-Original enthält die fünf R74-Sätze. Keine Duplikatimporte.

## R75D – sechs neue, ungeprüfte Beweiskandidaten

- `r75D_projectionRestrict_self`: Identität der Restriktion bei gleicher Stufe.
- `r75D_projectionRestrict_comp`: Komposition der Restriktion bei `OmegaHaarAnchorLE a d` und `OmegaHaarAnchorLE d s`.
- `r75D_globalProjection_compatible`: jeder globale Haar-Klassenwert bestimmt eine kompatible Familie der Projektionsbilder.
- `r75D_globalToProjective_injective`: die kanonische Abbildung zum inversen System ist injektiv (durch R75C).
- `r75D_trace_large_determines_small_projection`: Gleichheit von Traces einer größeren vergleichbaren Stufe erzwingt Gleichheit der kleineren Projektionswerte.
- `r75D_cofinal_traces_separate`: jede **ausdrücklich kofinale** Teilfamilie der lokalen Traces trennt globale Haar-Klassen.

**Unbewiesen:** Surjektivität der Abbildung in den inversen Limes, Energie-Isometrie, Gleichheit der einzelnen Traces von `A` und `P_a A`, Normvollständigkeit ohne Auswahl.

**Gegenprüfung:** Der verwendete Träger `r75D_projectionFiber p a` ist ein Fixpunktraum des konkreten Projektors in `OmegaHaarNamedEnergyCompletion p`. Er ist **nicht** die gesamte G425-Vervollständigung und darf nicht stillschweigend damit identifiziert werden. Der Stufenindex ist partiell geordnet, nicht linear.

**Abhängigkeiten:** G551 (Stufentrace), G552 (Idempotenz), G556 (verschachtelte Projektoren), G707 (gerichtete Approximation), R73 (Spurbild), R74/R75C (Trennung).

**Fadenkarte:** Bestandszuordnungen bleiben unverändert (70 Hauptfäden / 61 Unterfäden / 1481 historische Mitgliedschaften); Vorschlag Hauptfaden Hilbertraum mit T30, T33, T34 und T66 ist redaktionell ungeprüft. Ein neuer 1544-Modul-Export findet hier nicht statt.
