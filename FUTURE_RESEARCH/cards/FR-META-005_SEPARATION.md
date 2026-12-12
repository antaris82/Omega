# FR-META-005 — Metatheoretische Trennung der Omniszienz- und Auswahlprinzipien

**Status:** `offen_zurueckgestellt` · **Disziplin:** Metatheorie / konstruktive Modelltheorie, **nicht** gewöhnliche nächste Lean-Moduliteration.  
**Verknüpft:** FR-LOG-001 bis FR-LOG-004; T01, T06.

## Exakte Fragestellung

Kann man in einem **klar definierten Modell der tatsächlich verwendeten mathematischen Grundlagen** belegen, dass eine der folgenden Implikationen nicht herleitbar ist?

1. `TreeR.LPO ⇒ r35SigmaOneComprehension`.
2. `TreeR.LPO ⇒ TreeR.SequenceLifting QStar` (ggf. jedes feste `[TOField K]` gesondert).
3. `TreeR.LPO ⇒ r29UniqueBinaryChoice`.
4. `r35SigmaOneComprehension ⇒ r29UniqueBinaryChoice`.

**Keiner dieser Unabhängigkeitsansprüche ist bereits nachgewiesen.** Insbesondere ist auch nicht nachgewiesen, dass die beiden G760-Komponenten logisch unabhängig voneinander sind.

## Erforderliche Modelltreue

Vor jedem behaupteten Gegenmodell müssen mindestens Typentheorie/Funktionsräume, impredikatives `Prop`, `Quot.sound`, der verwendete `propext`-Status, `TreeN`, `Bool`, `CSeq`, `TreeR` und die Typeclass-Verträge für `QStar` eindeutig interpretiert werden. Eine bloße Aussage über Heyting-Arithmetik oder einen beliebigen Topos beweist noch nichts über **Leans konkreten Kern**.

Auch wenn ein Topos in seiner internen Logik eindeutige Auswahl unterstützt, darf man diese Tatsache nicht als Lean-Theorem `r29UniqueBinaryChoice` behandeln. Umgekehrt zeigt die Typentheorie-Trennung von `Prop` und `Type` allein keine semantische Nichtableitbarkeit.

## Prüfbare Modellanforderungen

- Formale Signatur und zulässige Grundaxiome unabhängig vom Zielprinzip definieren.
- Ein konkretes Modell mit Begründung der Konsistenz bzw. relativen Konsistenz angeben.
- Die jeweilige **positive** Prämisse im Modell nachweisen, die **negative** Aussage im exakt bezeichneten Träger falsifizieren.
- Dekodierung der projektspezifischen NumberFoundation nachweisen, nicht durch gewöhnliche `Nat`/`Rat`-Standards stillschweigend ersetzen.
- Belegen, ob es um Interpretierbarkeit, konservative Erweiterung, Kripke-/Realizability-Modell oder ein stärkeres Metatheorem geht.

## Nicht akzeptable Abkürzungen

- Fehlgeschlagene Lean-Taktiken, kein `Classical.choice` im Quelltext oder „es scheint unabhängig“ sind kein Gegenmodell.
- Σ₁-LEM/Σ₂-LEM-Trennungen in schwächerer Aussagenlogik übertragen sich nicht automatisch auf den hier verwendeten impredikativen Quotientenkalkül.
- **Eindeutige Auswahl** im Sinne der inneren Logik eines Topos ist zunächst ein anderer formaler Rahmen; dessen Beziehung zu Leans Prop-Eliminationsrestriktionen müsste separat gezeigt werden.
- Kripkes Schema darf nur mit der richtigen Quantifikation angegeben werden; G765 verwendet ausdrücklich die **eingeschränkte** Darstellbarkeit entschiedener `Prop`-Familien, nicht das volle Schema.

## Wiederaufnahme- und Abschlussregel

Aktivieren nur, wenn eine konkret dokumentierte Modellreferenz samt überprüfbarer Übersetzung vorliegt oder wenn der Projektfortschritt die negative Entscheidung zwingend benötigt. Abschluss nur als exakt spezifizierter metatheoretischer Satz; ein internes Lean-Theorem über ein **definiertes Modell** ist nicht automatisch ein Unabhängigkeitsbeweis über den Lean-Kern. Ohne solchen Ansatz bleibt die Akte offen.
