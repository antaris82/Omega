# Wiederaufnahmebrief — ohne Zugriff auf den ursprünglichen Chat verwendbar

**Projekt:** CNNA/LocalStar, Lean 4.35.0; mathematische Genesis aus Leans Typentheorie, Listen/Wörtern und NumberFoundation; kein mathlib und keine Standardzahlträger in produktiven mathematischen Quellen. Primitive globale Ω-Struktur und analytische Response-/Energieebene strikt trennen.

**Freigegebener Ausgangsstand:** Rev36 ist nach externer Hostprüfung bestätigt. Die mitgelieferten Rev36-Quellen sind unverändert. Hostlog `HOSTLOGS_REV36_STEP.zip`: `Build completed successfully (1585 jobs)` und `PHASE II REV36 FAIL-CLOSED PASS: 3 modules, 70 constants`. Die 14 neuen Sätze aus G763–G765 benötigen höchstens `propext`, `Quot.sound`. Auditprotokoll und aktuelle Quellen sind für spätere Tests zu wiederholen, wenn mathematische Quellen geändert werden.

## Minimaler Kontext, den man nicht vergessen darf

1. `TreeR.LPO` ist die Prop-Entscheidung für **jede vorgegebene** Bool-Folge, kein aus der Entscheidung extrahierter Algorithmus zur Bildung einer Bool-Funktion über eine andere Indexfamilie.
2. `r35SigmaOneComprehension` verlangt für jede Bool-Doppelfolge `t n k` **eine einzige** Bool-Funktion der äußeren `n`, die `∃ k` kodiert; `Σ₁ ⇒ LPO`, aber `LPO ⇒ Σ₁` offen.
3. `TreeR.SequenceLifting K` verlangt simultane `CSeq K`-Repräsentanten für **jede** Folge von Quotientenklassen. `LPO ⇒ SequenceLifting K` ist offen; unbedingt `K := QStar` und ein beliebiges `[TOField K]` unterscheiden.
4. `r29UniqueBinaryChoice` verlangt simultane Bool-Kodierung **beliebiger entschiedener** Prop-Familien. Es ist mit `DecidedCountableChoice` äquivalent (G754). Unter LPO impliziert es Σ₁-Komprehension und SequenceLifting (G751/G760). Aus LPO allein nicht hergeleitet.
5. G760: `ComparisonChoice K ⇔ Σ₁-Komprehension ∧ SequenceLifting K` kernelgeprüft. **Keine** logische Unabhängigkeit der beiden rechten Bedingungen bewiesen.
6. G764: Σ₁-Komprehension erlaubt Bool-Komprehension beliebiger **endlicher Syntaxbäume** arithmetischer Formeln über **bereits vorhandenen Bool-Atomen**; keine globale Prop-Kodierung und kein Prinzip für unendliche Quantorentiefe.
7. G765: Die Äquivalenzen zu Σ₁-Darstellbarkeit sind **unter bereits gegebener** Σ₁-Komprehension bewiesen. Die universelle Darstellbarkeit wird nicht konstruiert.
8. Globales Ω: Rationale `TailTight` aller Potentiale beschränkter Energie ⇔ LPO (G746); für reelle Potentiale ist die universelle Aussage mindestens LPO-stark. Für **gegebene** Namen/Approximationen existieren schwächere relative Sätze (G763). Eine Energiebeschränkung allein darf nicht unmarkiert zur vollständigen Haar-Repräsentierbarkeit befördert werden.

## Zu lesende Dateien in Reihenfolge

1. `FUTURE_RESEARCH/README.md` (Navigationsstrategie) und `DEPENDENCY_MAP.md` (bewiesene vs offene Pfeile).
2. `FUTURE_RESEARCH/FUTURE_TASKS.json` (verknüpfte IDs, Status, Trigger) plus die betroffene ausführliche Karte.
3. `FUTURE_RESEARCH/SOURCE_ANCHORS.tsv` (SHA-256 und Quellzeilen).
4. Reale Lean-Definitionen, insbesondere `G751`, `G754`, `G760`, `G763`, `G764`, `G765`, sowie `TreeAnalysis/ApartnessStrength.lean`, `CompletenessScope.lean`, `LocalStar/ScalarApprox.lean`.
5. `RESEARCH_REGISTRY.json` für T-/P-Verbindungen und bereits dokumentierte historische Pflichten.

## Erlaubte Resultattypen

**Kernelbeweis:** vollständige Quelle, exakte Signatur, konkrete Importe, `lake build`, `#print axioms`, kein `sorryAx`/`Classical.choice`. **Metatheoretischer Beleg:** tatsächlich beschriebenes Modell des verwendeten Kerns einschließlich Quotienten und Funktionsräume; ein Lean-interner Modellsatz allein ist nicht automatisch die Unabhängigkeit des Leankerns. **Partieller Sachfortschritt:** gezielt schwächerer Geltungsbereich / lokaler benannter Träger mit klarem Nutzen. **Offen:** kein Erfolg, Status unverändert.

## No-go-Liste für Fehlschlüsse

- Kein `Or` in `Prop` stillschweigend als Wert vom Typ `Bool` behandeln.
- Kein `∀ n, ∃ x` ohne Beweis zu `∃ f, ∀ n` umordnen.
- Keine Äquivalenz eines Zusatzprinzips mit einem anderen als Herleitung der Prinzipien bewerten.
- Keine Trennungsmodelle aus fremder arithmetischer Logik ohne getreue Lean-Interpretation übernehmen.
- Keine lokalen Stern- oder Kantenresultate ohne Beweis auf den globalen Ω-Response übertragen.
- Keine Schlussfolgerung „TailTight ist falsch“ aus der bewiesenen LPO-Untergrenze ziehen.

## Konkreter Wiederaufnahmeauftrag

> Wähle genau eine FR-Akte. Lies die Originaldefinitionen und bestehenden projektspezifischen Hilfssätze aus `SOURCE_ANCHORS.tsv`. Prüfe die stärkste Gegenhypothese **vor** dem Schreiben von Lean. Formuliere nur dann ein neues Modul, wenn eine noch fehlende explizite Abhängigkeit geschlossen oder ein neuer Geltungsbereich mit eigenständiger Aussage erreicht wird. Berichte getrennt: Hypothese, Beweiskette, Kernelstatus, Axiome, Grenzen und neue offene Pflichten. Pflege die Akte und die Registry erst nach tatsächlicher Prüfung.
