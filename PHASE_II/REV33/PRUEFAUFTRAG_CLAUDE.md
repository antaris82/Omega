# Rev33 – Kritischer Kernel- und Mathematikreview

Basis: Rev32 HOSTPATCH (Hash im STATUS.md), hostbestätigt. G754 und alle älteren Quellen sind byteidentisch. Neu: G755, G756, G757. **26 Beweiskandidaten, noch kein Kerneltest.**

## Vorrangige Prüfstellen

1. G755: Die Anwendungen von `r31ExistsOrNone_of_lpo_uniqueBinary` und `r31ForallOrNot_of_lpo_uniqueBinary` in Sigma2/Pi2/Sigma3/Pi3 prüfen. Keine Wahl aus nicht entschiedenen Atomen unterstellen. `r33Sigma2_markov` benutzt nur den realen Entscheidungsbeweis in `Prop`.
2. G756: Die Rückrichtungen `Pi2Choice ⇒ DecidedCountableChoice` und `Sigma2Choice ⇒ DecidedCountableChoice` benutzen in den inneren Variablen konstante Relationen. Bei der gesamten Pi2/Sigma2-Äquivalenz ist LPO nur für UniqueBinaryChoice ⇒ höhere Auswahl nötig; bei der Rückrichtung nicht.
3. G757: `r28NearRange` ist definitionsgleich mit der in G745 bewiesenen Erschöpfungsbedingung für `OmegaRealTailTight`. `r33NearRange_decided` ist eine Prop-Entscheidung, kein globaler TailTight-Beweis. `r33NotTailTight_counterprecision` arbeitet ohne Energieobergrenze, aber unter beiden expliziten Prinzipien. Bei Fehlern zuerst Delta-Reduktion/Unifikation in `r33Pi3_decided` und bei den beiden `r27TailTight_iff_exhaustion_near`-Anwendungen prüfen.
4. Vollständigkeit des Fail-Closed-Audits: alle drei Module, `#print axioms` aller 26 Hauptsätze, keine unbekannten Axiome, keine `sorry`/`admit`/`native_decide`/`Classical`-Referenzen. Bau zunächst jedes Modul einzeln; danach inkrementelles `lake build`.
5. Die bestätigte Basis nicht bei einem Versuch neu schreiben. Korrekturen minimal und sämtliche geänderten Hashes (Manifest, ModuleTSV, Registry, Diff) aktualisieren. Keine pauschale Klasse `ungeklaert` aufgrund dieser bedingten Resultate hochstufen.

## Inhaltliche Gegenprüfung

- Prüfe den naheliegenden Gegenfehler `LPO ⇒ UniqueBinaryChoice`: Das wäre eine Typ-/Prop-Eliminierung ohne Rechtfertigung. Die neuen Sätze setzen beide Prinzipien voraus.
- Prüfe, ob die Formulierungen der Sigma3/Pi3-Wahl tatsächlich `∀k ∃n` als Vorbedingung enthalten. Kein globaler Zeuge für eine nichtleere Menge wird aus dem Nichts konstruiert.
- Für G757 einen möglichen Widerspruch verwerfen: `TailTight U ∨ ¬ TailTight U` gilt hier relativ zu den logischen Prämissen, auch wenn `TailTight U` selbst für unbeschränkte Energie nicht gilt. Dass eine Eigenschaft entscheidbar ist, beweist sie nicht.
- Was weiterhin fehlt: LPO allein ⇒ `ComparisonChoice`; oder ein Gegenmodell in den tatsächlichen Lean-Grundlagen. Nicht durch generische arithmetische Entscheidbarkeit ersetzen.
