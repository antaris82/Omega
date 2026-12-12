# FR-LOG-004 — Ist simultane reelle Vergleichsauswahl allein aus LPO ableitbar?

**Status:** `offen_zurueckgestellt` · **Bereiche:** T06, T26, T27, T30, T31.  
**Typklasse:** festes `K` mit `[TOField K]`, für Ω zunächst `K := QStar`.

## Originalaussage und Zerlegung

```lean
def r31ComparisonChoice (K : Type) [TOField K] : Prop :=
  ∀ (x : TreeN → TreeR K) (p : TreeN → K),
    ∃ b : TreeN → Bool,
      ∀ n, b n = true ↔ TreeR.ofQ (p n) < x n
```

Aus G760 ist bereits bewiesen:

```text
ComparisonChoice K ⇔ r35SigmaOneComprehension ∧ TreeR.SequenceLifting K
```

**Die eigentliche offene Frage** `TreeR.LPO ⇒ ComparisonChoice K` ist also äquivalent zur **Konjunktion** der beiden offenen Pfeile aus FR-LOG-001 und FR-LOG-002; das ist ein bedingungsfreies Ergebnis über die Relation der Aufgaben, kein Beweis einer der beiden Richtungen.

## Gesicherte Implikationen

- G758: `PositiveTraceChoice K ⇔ ComparisonChoice K` und `ComparisonChoice K ⇒ LPO`.
- G753: `ComparisonChoice K ⇒ LocatedChoice K ⇒ SequenceLifting K`.
- G760: `ComparisonChoice K ⇔ Σ₁-Komprehension ∧ SequenceLifting K`.
- G763: Unter gegebener Σ₁-Komprehension, `ComparisonChoice K ⇔ SequenceLifting K`.
- G765: Unter gegebener Σ₁-Komprehension, `ComparisonChoice K ⇔ r36ComparisonSigmaOnePresentability K`.
- G751: LPO ∧ UniqueBinaryChoice ⇒ ComparisonChoice K (durch G753).

## Warum die Problemzerlegung nicht schon eine Lösung ist

Das reine arithmetische `Σ₁`-Problem (Bool-Doppelfolgen) und die Quotientenwahl sind als **Angriffsziele** getrennt. Ihre **logische Unabhängigkeit** ist nicht nachgewiesen; beispielsweise könnte ein unbekannter Satz `Σ₁ ⇒ SequenceLifting K` beide Fragen enger verknüpfen.

Eine Behauptung über positive Einzelvergleiche ist kein Beweis einer simultanen Bool-Spur. Ein gegebenes `x : TreeN → TreeR K` enthält nicht automatisch ein gegebenes `TreeN → CSeq K`.

## Verwertbare relative Ergebnisse

Für **bereits benannte** reelle Werte, Energiefolgen oder Kantenbelegungen reichen teilweise LPO und explizite Approximationen aus (G745, G750, G763). Solche Resultate sind mathematisch nützlich, aber von der universellen Aussage logisch getrennt.

## Abschlusskriterium

Ein Lean-Beweis `LPO ⇒ ComparisonChoice QStar` bzw. für beliebiges `K` wäre ein Hauptabschluss, sofern keine ungenannte zusätzliche Wahl oder nicht erlaubte Axiome verwendet werden. Alternativ genügt zum negativen Abschluss ein Modell mit LPO und fehlender Vergleichsauswahl in **genau dem verwendeten formalen System**. Jede neue äquivalente Charakterisierung wird nur als Indexerweiterung verbucht, nicht als Statusänderung.

**Wiederaufnahme:** Wenn FR-LOG-001 oder FR-LOG-002 gelöst wird, eine neue gemeinsame konkrete Konstruktion existiert oder der Bereich der tatsächlich benötigten Vergleichsfamilien enger gefasst werden kann.
