# FR-LOG-001 — Folgt Bool-Σ₁-Komprehension aus LPO?

**Status:** `offen_zurueckgestellt` · **Priorität bei begründetem Wiederaufgreifen:** hoch · **Bereiche:** T01, T06, T26; P01, P03.  
**Referenzstand:** Rev36 (G760, G761, G764, G765); kein offener Lean-Prozess.

## Exakte Frage

Aus der projektinternen Definition

```lean
def LPO : Prop :=
  ∀ p : TreeN → Bool, (∃ n, p n = true) ∨ (∀ n, p n = false)
```

soll ohne weitere Prämisse folgen:

```lean
def r35SigmaOneComprehension : Prop :=
  ∀ t : TreeN → TreeN → Bool,
    ∃ b : TreeN → Bool,
      ∀ n, b n = true ↔ ∃ k, t n k = true
```

**Offene Beweispflicht (nicht als Satz integriert):**

```lean
theorem future_LPO_implies_sigmaOne
    (h : TreeR.LPO) : LocalStar.Rootless.r35SigmaOneComprehension := by
  -- OFFEN: keine Implementierung, kein sorry in Projektquellen
```

Die Zielaussage fordert eine einzige Bool-Funktion `b` **gleichzeitig für alle n**. LPO liefert jeweils nur eine disjunktive Entscheidung in `Prop` für die Folge `t n`.

## Bereits bewiesen

- `r35LPO_of_sigmaOneComprehension`: Σ₁-Komprehension ⇒ LPO, **axiomfrei** (G760).
- `r35SigmaOneComprehension_of_lpo_uniqueBinary`: LPO ∧ UniqueBinaryChoice ⇒ Σ₁-Komprehension, **axiomfrei** (G760).
- `r36ArithFormula_comprehension`: Unter Σ₁-Komprehension besitzt jede *einzelne endliche* arithmetische Formel mit Bool-Atomen eine Bool-Charakteristik, G764, extern hostbestätigt.
- `r35ComparisonChoice_iff_sigmaOne_lifting`: `ComparisonChoice K ⇔ Σ₁-Komprehension ∧ SequenceLifting K`, G760.

## Fehlender Übergang

Für festes `n` ist mittels LPO `P n ∨ ¬ P n` mit `P n := ∃ k, t n k = true` bewiesen. Die Folgeentscheidung müsste allerdings über alle Indizes als Funktion `TreeN → Bool` vorliegen. Ein `Or`-Beweis in `Prop` darf in Leans allgemeiner Typentheorie nicht als frei nutzbare Bool-Eliminierung behandelt werden. Auch eine auf jedem Index *eindeutige* Charakteristik konstruiert nicht automatisch den globalen Funktionswert.

**Bisher geprüfte, aber nicht schließende Wege:** `UniqueBinaryChoice` als zusätzliche Voraussetzung; Umformulierung in `DecidedCountableChoice` (G754) oder in arithmetische Formelsyntax (G764); Darstellung beliebiger entschiedener Familien via `r36DecidedSigmaOnePresentability` (G765, nur relativ). Diese Wege liefern keine unbedingte Ableitung.

## Sinnvolle positive Angriffe

1. Datenproduzierenden **uniformen** Selektor `t ↦ b` rein aus den vorhandenen TreeN/Bool-Suchoperationen und LPO ableiten; dabei explizit zeigen, an welcher Stelle aus `Prop` in `Type` eliminiert wird und warum dies erlaubt wäre.
2. Prüfen, ob LPO über den *konkret vorhandenen* Bool-Folgentyp mehr ist als das allgemeine Prop-Schema; nur projektinterne Besonderheiten benutzen, nicht `Classical.choice` oder eine unbenannte Entscheidbarkeitsinstanz.
3. Statt des globalen Prinzips eine **gesonderte Klasse** von `t` mit bereits verfügbarer totaler Bool-Kodierung untersuchen. Ein solcher Satz schließt diese Akte nicht, kann aber für eine andere Forschungsakte wichtig sein.

## Stärkste Gegenprüfung

Für einen Modelltheorieversuch werden eine Interpretation des verwendeten Lean-Kerns (einschließlich impredikativem `Prop`, Quotienten und sonstigem Axiombudget) und ein Modell von LPO gesucht, in dem die geforderte Funktion `b` für irgendein `t` **nicht** existiert. Ein Modell allein der Heyting-Arithmetik oder ein Verweis auf eine arithmetische Hierarchie genügt nicht, ohne Übersetzung der tatsächlich verwendeten Typentheorie. Ein solcher Modellbeleg liegt **nicht vor**.

## Abschlusskriterien

**Positiv:** Ein unter Lean 4.35.0 kernelgeprüfter Satz mit exakt `TreeR.LPO → r35SigmaOneComprehension`, keine Zusatzaxiome jenseits freigegebener Basis; transitive `#print axioms`-Prüfung. **Negativ:** ein korrekt nachgewiesenes Gegenmodell für den exakt angegebenen formalen Kern, nicht bloß ein fehlgeschlagener Taktikversuch. **Teilabschluss:** explizite schwächere Domäne von Bool-Doppelfolgen mit Anwendungsbeispiel; globale Frage bleibt offen.

**Wiederaufnehmen bei:** neuem `Prop`→`Bool`-Selektor oder einer konkreten Modellkonstruktion; sonst zurückgestellt, keine erneute Formalisierung derselben Äquivalenzen. **Nicht behaupten:** LPO impliziere Σ₁-Komprehension; beide Prinzipien seien unabhängig; bloße punktweise LPO-Entscheidbarkeit liefere eine Bool-Gesamtfunktion.
