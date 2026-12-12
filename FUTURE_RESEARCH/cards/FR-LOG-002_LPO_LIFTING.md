# FR-LOG-002 — Folgt simultanes SequenceLifting aus LPO?

**Status:** `offen_zurueckgestellt` · **Bereiche:** T01, T06, T27, T66; P01, P39, P89.  
**Träger:** zunächst `K := QStar`; verallgemeinert nur für feste `K` mit `[TOField K]`. **Die Quantoren über K dürfen nicht stillschweigend erweitert werden.**

## Exakte offene Aussage

```lean
def SequenceLifting (K : Type) [TOField K] : Prop :=
  ∀ f : TreeN → TreeR K,
    ∃ g : TreeN → CSeq K, ∀ i, mkR (g i) = f i
```

**Frage A (kleinster für Ω nötiger Scope):** `TreeR.LPO → TreeR.SequenceLifting QStar`?  
**Frage B (größerer Scope):** Für jedes fest vorgegebene `K` mit `[TOField K]`, `TreeR.LPO → TreeR.SequenceLifting K`?

Diese Aufgaben sind **nicht gleichgesetzt**: Ein Beweis für `QStar` garantiert nicht automatisch die allgemeine Typklasseninstanz.

## Schon gesichert

- G751: `r29SequenceLifting_of_lpo_uniqueBinary`, also LPO + `r29UniqueBinaryChoice` ⇒ `SequenceLifting K`.
- G753: `r31SequenceLifting_of_comparisonChoice`: `ComparisonChoice K` ⇒ `SequenceLifting K`.
- G760: `ComparisonChoice K ⇔ Σ₁-Komprehension ∧ SequenceLifting K`.
- In `LocalStar.ScalarApprox`: `seqApprox_of_locatedChoice`, `seqLifting_of_seqApprox` (vorhandene Brücke).
- G745/G746: LPO + `SequenceLifting QStar` ⇒ universelle reelle Schwanzdichtheit; universelle reelle Schwanzdichtheit ⇒ LPO. Die rationale universelle Restenergiebedingung ist bereits **genau LPO**.
- G763: Unter LPO und *konkret übergebenen* Namen/Approximationen folgt `TailTight` lokal, ohne globales SequenceLifting.

## Warum einzelne Repräsentanten nicht genügen

Ein Quotient `TreeR K` hat als Klasse einen `CSeq K`-Repräsentanten in der Konstruktionsumgebung. Das ist nicht dasselbe wie ein aus einer *beliebigen Folge von Klassen* extrahierbares `g : TreeN → CSeq K`. Die gewünschte Funktion verlangt simultane Vertreter. Die Existenz eines Repräsentanten für jeden Index auf Propositionsebene ist kein konstruktives globales Auswahlverfahren.

`Quot.ind` ist für geeignete Prop-Ziele nutzbar; die daraus abgeleitete Elimination zu einer beliebigen Datenfunktion `TreeN → CSeq K` ist gerade nicht belegt. Ein kanonisches Regularisierungsverfahren `reg` setzt bereits einen **gegebenen** Repräsentanten voraus und schließt die Lücke nicht.

## Mögliche Angriffe

1. Einen definitorisch repräsentantenunabhängigen kanonischen Auswahlwert für jede Klasse `TreeR K` liefern; zusätzlich *Uniformität* für Folgen beweisen.
2. Das konkrete `K := QStar` prüfen: Könnte eine projektinterne Normalform ohne `UniqueBinaryChoice` und ohne globale Quotientenauswahl existieren? Erforderlich wären ein Typwert und die Identität `mkR (chosen x) = x`.
3. Nur für die in der Ω-Response tatsächlich auftretenden **expliziten Datenklassen** Auswahl vermeiden und die universelle Aussage als ToDo belassen. Dies ist eine legitime Domänenverbesserung, kein Beweis der allgemeinen Behauptung.
4. Ein Gegenmodell der benannten Typentheorie suchen, in dem LPO gilt und kein solcher simultaner Liftingoperator existiert; zu prüfen sind die Quotienteninterpretation und die Funktionsraumsemantik.

## Fehlschlüsse und Stop-Regel

- `∀ i, ∃ g_i, mkR g_i = f i` ist nicht ohne Beweis `∃ g, ∀ i, ...`.
- `Classical.choice` liefert in klassischen Erweiterungen Auswahl, ist in diesem mathematischen Produktivpfad ausgeschlossen und sagt nichts über eine konstruktive Herleitung.
- Eine reelle Funktion auf **einer** Kante oder ein **benannter** Response ist keine universelle Klasse aller Folgen.
- Gleichwertigkeit mit einem anderen globalen Auswahlprinzip ohne Eliminierung der Prämisse ist ein relativer Satz, kein Abschluss dieser Akte.

## Abschluss-/Wiederaufnahmekriterien

**Positiv:** tatsächlicher Lean-Satz mit `hl : TreeR.LPO` als einziger neuer logischer Voraussetzung und Ergebnis `TreeR.SequenceLifting QStar` bzw. `K`; Original-`TOField`-Kontext und Axiome exakt dokumentieren. **Negativ:** interpretierbares konstruktives Gegenmodell des betreffenden Quotienten. **Teilabschluss:** konkrete benannte Unterklasse und Nachweis, welche späteren Response-Sätze davon profitieren. **Trigger:** neuer projektinterner `TreeR`-Decoder, Quotienten-Normalform, relevantes Modell oder ein anderer Faden braucht genau dieses universelle Lifting. Sonst zurückgestellt.
