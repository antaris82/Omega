# FR-LOG-003 — Eindeutige Bool-Auswahl aus LPO oder Σ₁-Komprehension?

**Status:** `offen_zurueckgestellt` · **Bereiche:** T01, T06, T26; P01, P03.  
**Genaue Prämisse:**

```lean
def r29UniqueBinaryChoice : Prop :=
  ∀ P : TreeN → Prop, (∀ n, P n ∨ ¬ P n) →
    ∃ b : TreeN → Bool, ∀ n, b n = true ↔ P n
```

## Getrennte, offene Forschungsfragen

**U1:** `TreeR.LPO → r29UniqueBinaryChoice`?  
**U2:** `r35SigmaOneComprehension → r29UniqueBinaryChoice`?

U2 ist nicht einfach U1: Σ₁-Komprehension impliziert bereits LPO, aber es ist **nicht** bewiesen, dass LPO und Σ₁-Komprehension gleich stark sind.

## Bewiesener Bestand

- G754: `r32DecidedCountableChoice ⇔ r29UniqueBinaryChoice`, **ohne LPO**, beide Richtungen axiomfrei. Es handelt sich um dieselbe logische Stärke in zwei Formen.
- G754: `r32Pi1CountableChoice ⇒ r29UniqueBinaryChoice` ohne LPO; die umgekehrte Richtung ist unter LPO bewiesen.
- G751: LPO + UniqueBinaryChoice ⇒ `SequenceApprox K` ⇒ `SequenceLifting K` ⇒ reelle Schwanzdichtheit (mit passendem Träger).
- G760: LPO + UniqueBinaryChoice ⇒ Σ₁-Komprehension (axiomfrei).
- G765: Unter *gegebener* Σ₁-Komprehension gilt `r29UniqueBinaryChoice ⇔ r36DecidedSigmaOnePresentability`.
- G765 liefert **keine** automatische Σ₁-Darstellung sämtlicher entschiedener `Prop`-Familien.

## Engstelle

Die Bool-Charakteristik einer bereits entschiedenen `Prop`-Familie ist punktweise eindeutig (G751). Daraus folgt in Lean nicht allein die Existenz einer Funktion dieses Typs. Das problematische Prinzip ist die gleichzeitige Bereitstellung von **Daten** aus einer Familie von Beweisen in `Prop`.

Auch der Satz „eindeutige Auswahl gilt im internen Kalkül eines Topos“ liefert ohne nachvollziehbare Übersetzung in den hier verwendeten Lean-Kern keinen Lean-Beweis. Umgekehrt belegt die fehlende Lean-Elimination noch keine mathematische Unabhängigkeit vom genauen Basissystem.

## Positive/negative Angriffswege

1. Aus LPO einen **uniformen** Characteristic-Function-Operator für entschiedene `P` konstruieren, ohne `Classical.choice`; genaue Prop-Eliminationsregel angeben.
2. U2 über G765 angreifen: Σ₁-Darstellbarkeit für bereits entschiedene `P` herstellen, ohne sie als versteckte Voraussetzung einzuschmuggeln.
3. Eine **spezielle** Darstellungsklasse für reelle Vergleiche beweisen; dies kann `ComparisonChoice` lokal verbessern, schließt U1/U2 aber nicht.
4. Modelltheoretischer Trennungstest unter der tatsächlichen Lean-Semantik einschließlich impredikativem `Prop` und Quotienten; einen Quellverweis auf Kripke-Schemata nicht als eigenes Gegenmodell behandeln.

## Bedeutung für andere Forschung

Wenn U2 positiv gelöst wäre, ergäbe sich aus `Σ₁ ⇒ LPO` und G751 zugleich `Σ₁ ⇒ SequenceLifting K`. Die Quotientenfrage wäre dann **bedingt über dieselbe arithmetische Voraussetzung** gelöst. Das wäre ein hoher inhaltlicher Gewinn. Eine negative Antwort ist nicht nachgewiesen.

**Erfolg:** axiomgeprüfter Lean-Satz für U1 bzw. U2 oder exaktes Gegenmodell. **Stopp:** keine Wiederholung der schon gesicherten Äquivalenz mit `DecidedCountableChoice`; kein Statusaufstieg allein aufgrund punktweiser Eindeutigkeit.
