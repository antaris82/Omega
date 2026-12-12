# R81: kontrollierte Quadratwurzel-Konstruktion (22.11.2026)

## Status und echte Quellen

* Host-Referenz: R72 vollständiger Release; R208 gezielter Hostbuild bestanden. R80 ist eine Metadatenintegration mit bestätigtem R78-Exporter.
* **R81C:** Originaldatei ohne Änderungen als `ConsolidatedR81.SqrtBracketHolder` in neuer Bibliothek R209; fünf Haupttheoreme sind *isoliert* unter Lean 4.35.0 kernelgeprüft (Axiomprofile ausschließlich `propext` und `Quot.sound`). Gemeinsamer R209-Build in dieser Umgebung **nicht ausführbar**.
* **R81D:** Neue separat gehaltene Lean-Kandidatendatei, noch **nicht** kompiliert. Enthält bereits vorhandene `Scalar.clampQ`/`abs_clampQ_sub` als entscheidende Hilfslemmata, eine totale rationale Näherungsfunktion und an G632 angelehnte Beweisversuche für den Cauchy-Modulus und `(sqrt r)^2=r` auch für `r=0`. Keine globale TreeR-Wurzelbehauptung.

## Schritt 1 — bereits im Bestand

Die Datei `LocalStars/NumberBridges/LocalStar/ScalarStrength.lean` beweist
`Scalar.abs_clampQ_sub`, `Scalar.clampSeq_resp` und `Scalar.clampR`.
`r81D_clamp01` ist daher **nur eine Spezialisierung**, keine neue Konstruktion.

## Schritt 2 — Hauptbeweispflicht zur vollständigen TreeR-Wurzel

G632 `r172RootBracket` und R81C `r81C_bracket_holder` liefern die rationale
1/2-Hölder-Schätzung. Die produktive Konstruktion verlangt eine Funktion
`TreeR QStar → TreeR QStar` durch Quotientenlift einer expliziten rationalen
Cauchy-Folge. Dazu sind folgende Schritte noch nicht kernelgeprüft:

1. `input : CSeq QStar` mit `TOField.reg input` regulieren. Das vorhandene
   `TOField.rho input.mod` aus `TreeAnalysis.CauchyData` ist **monoton**, siehe
   `rho_mono`; bei dem bloßen Index `input.mod (2n+2)` ist dies nicht garantiert.
2. Schnelle Abtastung der regulierten Folge, etwa an `2n+2`, dann
   `Scalar.clampQ 0 1` und rationale Bisektions-Untergrenze in Stufe `n`.
3. Die expliziten dyadischen Indexumrechnungen (`eps (2n+2)` gegen `(eps n)^2`)
   und das Summieren der Bisektions- und Hölderfehler als `IsModulus`/`IsRegular`
   kernelbeweisen. Hier sind nichttriviale Konstanten-/Indexkontrollen notwendig.
4. Für zwei `CSeq`-Vertreter mit gleichem Quotienten (`SeqEquiv` bzw. `mkR_sound`)
   die so konstruierten Näherungsfolgen als `SeqEquiv` nachweisen; dann
   `TreeR.lift1` benutzen. Erst dieser Schritt definiert die auswahlfreie
   Funktion auf Klassen.

**Wichtig:** Das Ziel „sqrt ist gleichmäßig stetig“ allein genügt nicht für
`TreeR.extendR` aus `CompletionCharacterization`, denn diese Abbildung erweitert
nur `K→K`, während die rationale Wurzel i. A. nicht rational ist.

## Schritt 3 — Quadratgleichung und Geltungsbereich

`r81D_root_squareError` zeigt als **Kandidat** die Bisektionsfehlerschranke
für `0≤r≤1`, einschließlich Null, ohne neue Voraussetzungen. Nach einem gültigen
Quotientenlift muss aus `r81D_sqrtApprox_squareError` die Gleichung
`(sqrt01 y)*(sqrt01 y)=y` für reelle `0≤y≤1` hergeleitet werden.
Die Skalierung auf beliebiges reelles `x≥0` ist **noch nicht** formalisiert.

## Eigenständige Validierungsgrenzen

* `r81D_rootUnit_square` im Kandidaten zeigt, **falls Lean ihn akzeptiert**, lediglich
  das Quadrat der **rationalen** Wurzel als `TreeR`-Grenzwert für `0≤r≤1`.
* Die Erweiterung auf `TreeR`-Eingaben und die Norm `sqrt(E(A))` sind OFFEN.
* Der Vollständigkeitsrahmen R78 mit expliziten Vertretern und Modulus bleibt unverändert.
* Keine `sorry`, `admit`, `Classical.choice`, neue Axiome oder Standardzahlträger in den neuen Dateien. Kein Kerneltest hier behauptet.
