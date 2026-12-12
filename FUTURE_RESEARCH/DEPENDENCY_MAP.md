# Beweis- und Problemgraph — Rev36

**Legende:** `⇒` formal bewiesen in Rev36; `⇔` formal bewiesene Äquivalenz im angegebenen Scope; `?⇒` offen. Implizite Typklassen (`TOField K`) und konkrete Träger bleiben erhalten.

## Grundlagen

`L := TreeR.LPO` — Omniszienzentscheidung für *jede einzelne gegebene* Bool-Folge `TreeN → Bool`.  
`S := r35SigmaOneComprehension` — simultane Bool-Charakteristik `n ↦ ∃ k, t n k = true`.  
`U := r29UniqueBinaryChoice` — simultane Bool-Charakteristik für *jede punktweise entschiedene* `Prop`-Familie.  
`Q(K) := TreeR.SequenceLifting K` — simultane `CSeq K`-Repräsentanten jeder `TreeN`-Folge in `TreeR K`.  
`C(K) := r31ComparisonChoice K` — simultane Bool-Charakteristik von `ofQ (p n) < x n`.  
`A(K) := r34PositiveTraceChoice K` — simultane Bool-Charakteristik von `0 < x n`.

## Bereits hergeleitete Pfeile (kein neuer Beweisanspruch)

| Aussage | Beleg |
|---|---|
| `S ⇒ L` | `r35LPO_of_sigmaOneComprehension`, G760 |
| `L ∧ U ⇒ S` | `r35SigmaOneComprehension_of_lpo_uniqueBinary`, G760 |
| `L ∧ U ⇒ Q(K)` | `r29SequenceLifting_of_lpo_uniqueBinary`, G751 |
| `U ⇔ r32DecidedCountableChoice` | G754, ohne LPO |
| `L ⇒ (U ⇔ r32Pi1CountableChoice)` | G754; nur eine Implikationsrichtung braucht LPO |
| `C(K) ⇔ A(K)` | G758 |
| `C(K) ⇒ L` | G758 |
| `C(K) ⇔ (S ∧ Q(K))` | G760 |
| `S ⇒ (C(K) ⇔ Q(K))` | G763 |
| `S ⇒ (U ⇔ r36DecidedSigmaOnePresentability)` | G765 |
| `S ⇒ (C(K) ⇔ r36ComparisonSigmaOnePresentability K)` | G765 |
| `S ⇒` Bool-Komprehension jeder *endlichen* `r36ArithFormula` | G764, keine beliebige `Prop`-Familie |
| Universelle rationale `TailTight` `⇔ L` | `r27RationalTailTight_iff_LPO`, G746 |
| Universelle reelle `TailTight ⇒ L` | `r27LPO_of_realTailTight`, G746 |
| `L ∧ Q(QStar) ⇒` universelle reelle `TailTight` | `r27TailTight_of_lpo_lifting`, G745 |
| `L ∧ U ⇒` universelle reelle `TailTight` | G751 |
| `L` + **konkrete** Namen/Approximation + beschränkte Energie `⇒ TailTight` | G763 |

## Offene Pfeile

```text
                  ?⇒ S = Σ₁-Komprehension
L = LPO  ─────────┤
                 └?⇒ Q(K) = SequenceLifting K

L = LPO ?⇒ U = UniqueBinaryChoice
S = Σ₁-Komprehension ?⇒ U

C(K) ⇔ S ∧ Q(K)  [BEWIESEN];  L ?⇒ C(K)  [OFFEN]
```

**Wichtige logische Warnung:** Zwei offene Pfeile sind **nicht nachgewiesen unabhängig**. Aus der Gleichwertigkeit `C(K) ⇔ S ∧ Q(K)` folgt nicht, dass `S` und `Q(K)` unabhängig sind. Eine positive Herleitung von `S ⇒ U` würde über `S ⇒ L` und `L ∧ U ⇒ Q(K)` eine Herleitung von `S ⇒ Q(K)` liefern; sie würde daher die Trennung der beiden Fragen verkleinern, nicht bereits widerlegen.

## Geltungsgrenzen

- `TreeN` ist der projektinterne Indextyp. Das Diagramm setzt weder `Nat` noch mathlib als mathematische Grundlage voraus.
- Bei `Q(K)` und `C(K)` ist `K` ein **fester** Träger mit `[TOField K]`. `∀ K` folgt nicht aus einer Instanz bei `QStar`.
- `S` betrifft nur **bereits gegebene Bool-Kodierungen**, nicht jede entscheidbare Proposition. `U` schließt den Übergang von `Prop` zu einer gemeinsamen Bool-Funktion ausdrücklich ein.
- `L` gewährt einen `Or`-Beweis in `Prop`, aber keinen automatisch extrahierbaren Funktionswert in `Bool`.
- Von einer globalen Bedingung darf auf konkrete benannte Folgen eingeschränkt werden; aus lokalen benannten Fällen darf ohne neuen Beweis nicht auf alle Quotientenfolgen geschlossen werden.
