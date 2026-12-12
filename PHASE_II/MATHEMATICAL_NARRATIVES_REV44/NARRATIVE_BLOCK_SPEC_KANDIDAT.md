# Mathematische Prosabausteine – Spezifikation (Kandidat, Claude, Rev43)

Diese Spezifikation ist ein Vorschlag für die Ebene „Mathematical Narratives“ in Rev44. Ziel ist, dass die Prosa um einen Lean-Satz **mechanisch gegen den Satz geprüft** werden kann, soweit das überhaupt geht. Nur die verbleibende semantische Treue bleibt redaktionelle Prüfung.

## 1. Datensatz eines Prosabausteins

| Feld | Inhalt |
|---|---|
| `id` | stabile ID, z. B. `N-T43-HALFMIX-RADICAL` |
| `declarations` | vollqualifizierte Lean-Namen, je mit Quellhash und Zeile |
| `objects` | Liste der Datenbinder (Position, Name, Rolle in Worten) |
| `hypotheses` | **je Hypothesenbinder genau ein Eintrag**: Position, Binder, Wortlaut |
| `claim` | Prosa der Konklusion |
| `quantifier_pattern` | maschinell aus dem Typ abgeleitet, z. B. `∀p P Q (hP hQ hp hq) ∀U: Radikal(U) ↔ ∃A B …` |
| `scope_limits` | Gegenfälle und Grenzen, z. B. „nur t = ½“ |
| `axioms` | aus `#print axioms`, nicht von Hand |
| `status` | `entwurf` / `geprueft` / `veraltet` |
| `reviewer`, `review_date` | wer die semantische Treue bestätigt hat |

## 2. Mechanische Prüfungen (fail closed)

1. **Hypothesenabdeckung:** Jeder Binder mit `art = hyp` aus dem Binderexport muss genau einmal in `hypotheses` stehen. Eine fehlende Bedingung ist dann kein Redaktionsfehler mehr, sondern ein Build-Fehler.
2. **Datenabdeckung:** Jeder Datenbinder erscheint in `objects`. Datenbinder, deren Typ eine Struktur mit Beweisfeldern ist (zum Beispiel `R175Frame`), werden als eigene Bedingung markiert.
3. **Quantorenmuster:** `quantifier_pattern` wird aus dem Typ erzeugt und nicht geschrieben. Ändert sich der Typ, ist der Baustein `veraltet`.
4. **Quellbindung:** Ändert sich der Quellhash oder die Axiomliste, wird der Baustein automatisch `veraltet`, bis jemand ihn neu prüft.
5. **Kompositionsregel:** Ein Generator darf zwei Bausteine nur durch einen Übergangssatz verbinden, der eine geprüfte Fadenbeziehung mit Zeugensatz zitiert. Andernfalls steht dort ausdrücklich `Interpretation` oder `offene Frage`.

Was sich **nicht** mechanisch prüfen lässt: ob die Prosa der Konklusion den Inhalt trifft, etwa ob ↔ als „genau dann“ und nicht als „folgt“ wiedergegeben ist. Das bleibt die redaktionelle Prüfung, die sich `reviewer` und `status` merken.

## 3. Beispiel aus dem Bestand

`LocalStar.Rootless.r180HalfMix_radical_decomposition`, Datei `G680HaarBinaryMixtureRadical.lean`, Axiome propext und Quot.sound.

- **objects:** `p` Ω-Ecke; `P`, `Q` Endomorphismen der benannten Energievervollständigung; `U` Vektor.
- **hypotheses:**
  - 4 `hP`: P selbstadjungiert
  - 5 `hQ`: Q selbstadjungiert
  - 6 `hp`: P idempotent
  - 7 `hq`: Q idempotent
- **claim:** U liegt genau dann im Radikal der Reflexionsform der Halbmischung von P und Q, wenn U = A + B mit A ∈ im P ∩ ker Q, B ∈ im Q ∩ ker P und A ⊥ B.
- **scope_limits:** Nur der Mischparameter ½. Für alle anderen Parameter ist das Radikal null (`r180Binary_offHalf_radical_zero`). Dass das Radikal nichttrivial ist, ist nur für markierte Schalen mit |ds| ≠ 1 belegt (`r179Marked_mix_null`).

Prüfung 1 erzwingt, dass alle vier Hypothesen genannt sind. Eine Prosafassung, die „orthogonale Projektoren“ sagt, deckt `hP` bis `hq` gemeinsam ab, wenn sie im Feld auf die vier Positionen verweist.

## 4. Rolle der Fäden

Bausteine beschreiben **einen** Satz oder eine kleine Satzgruppe. Fäden ordnen Bausteine und tragen die übergreifende Semantik, also Ziel, Zusammenhang und Grenzen. Die Fadenprosa darf nur Beziehungen behaupten, die als typisierte Kante mit Zeugensatz gespeichert sind. Das ist dieselbe Regel wie die Kompositionsregel, eine Ebene höher.
