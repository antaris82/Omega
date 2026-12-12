# Noch nicht kernelgeschlossene Run-2-/Run-3-Hauptaussagen: präzise Herleitungen

**Status:** mathematische Ableitungsprotokolle, **keine neuen kernelgeprüften Lean-Sätze**. Die genannten Archivbausteine sind in ihrer exakten Signatur nachzulesen. Insbesondere sind keine resultatsgleichen Voraussetzungen zulässig.

## B03-1 · Zyklische Zweifachabbildung, nicht globale Spin-Überlagerung

Im konkreten rationalen Schalenmodell stehen die Quellsätze `LocalStar.Cliff.upow_five` (`u^5=-1`), `LocalStar.Cliff.upow_ten` (`u^10=1`) und `upow_ne_one` (genauerer Ordnungsnachweis) zur Verfügung. `LocalStar.Run2B03.coxeterFifth` und `coxeterChildOrbitOrderFive` beweisen für den ausgewählten Coxeteroperator C die Ordnung fünf. `LocalStar.Cliff.conj_phi` zeigt die Konjugationswirkung von u auf Schalenvektoren. `LocalStar.Cliff.nupow_five` zeigt `(-u)^5=1`.

**Gruppentheoretischer Schluss im erzeugten Bereich:** Definiere die beiden tatsächlich erzeugten Untergruppen `U=⟨u⟩` und `C=⟨coxF⟩`; bei gesichertem `ord(u)=10`, `ord(coxF)=5` ist die Zuordnung `u^k ↦ coxF^k` wohldefiniert und surjektiv. Ihr Kern sind die beiden Potenzen `u^0=1` und `u^5=-1`. Da `(-u)^5=1` und das Bild von `-u` ebenfalls `coxF` ist, erzeugt `-u` einen Schnitt von der fünfzyklischen Zielgruppe in die zehnerzyklische Quelle. **Formal offen:** Konstruktion der tatsächlichen intrinsischen Untergruppen und der Homomorphie-/Kern-/Schnittbeweise in Lean; das Staged-Lemma bündelt nur die vorhandenen konkreten Identitäten. Keine Schlussfolgerung über Spin(1,3), eine vollständige O(4)-Überlagerung oder kanonisches b.

## B03-3 · Halbphase nach wirklicher Skalarerweiterung

Der archivierte Satz `Rootless_Global.G283ConstructiveSqrtFive` (im Namespace `LocalStar.Rootless`) enthält die **explizit konstruierte** reelle Zahl `omegaSqrtFiveReal` mit `omegaSqrtFiveReal_square`: `r²=5`. Definiere `s:=r/5` über die vorhandene Einbettung von `QStar` nach `TreeR QStar`; der Nenner ist rational und von null verschieden. Dann gilt aus **dem bereits konstruierten r** algebraisch `s²=1/5` – es wird kein beliebiger Wurzelzeuge angenommen. Für `h=(2s,s)` gilt

`h·h = (4s²−s², 4s²) = (3/5,4/5)`

in den Projektkoordinaten mit `r173RotationMul`; zugleich `r173RotationNorm h=5s²=1`. Das ist ein **konkreter mathematischer Existenzweg** für eine Halbphase im projektinternen `TreeR QStar` und erklärt, warum die rationale Nicht-Existenz aus `B03_RationalHalfAngle` nicht widerspricht. Für einen *positiven* Halbphasenwinkel muss zusätzlich die Positivität der konstruierten Wurzel nachgewiesen oder ein geeigneter Vorzeichenzeuge gewählt werden. **Lean offen:** `TreeR.ofQ`-Verträglichkeit mit den algebraischen Schritten, Benennung von `h` als `r173RotationCoord`, die beiden Gleichungen und der etwaige Positivitätsnachweis. Besonders relevant: `omegaSqrtFiveReal_square` beweist nur die Quadratgleichung, nicht schon das Vorzeichen.

## B05-2 · Kein gemeinsamer Ersatzparameter für zwei implizite Schritte

Unter tatsächlich positiven Nennern wirkt die implizite Rate λ zur Schrittweite t als `F(t,λ)=1/(1+tλ)` (`G721`). Zweimal der Parameter `t=1` ergibt bei λ=1 den Faktor `1/4`, bei λ=2 den Faktor `1/9`. Angenommen, ein beliebiges u könnte beide als **einen** Schritt mit derselben Rateparameterregel darstellen. Dann muss

`1/(1+u)=1/4  ⇒  u=3`

und zugleich

`1/(1+2u)=1/9  ⇒  u=4`

gelden. Dies ist unvereinbar. Die bisherige Lean-Datei `B05ImplicitComposition.lean` behandelt den konkreten Ersatz `u=2`, nicht bereits den Quantor `∀u`. **Lean offen:** beide Raten innerhalb desselben tatsächlich konstruierten `FinPot`-Raums mit nachweislich nichtverschwindenden Moden und zulässigen Nennerbedingungen verwenden, die QStar-Cancel-Lemmas anwenden, `3≠4` aus eigener Arithmetik zeigen. Sonst ist die Aussage nur eine skalare Modellrechnung und noch kein Satz über den tatsächlichen Operator.

## B06-3 · Vermutete Klammerobstruktion

`B06_CartanNormalizer` liefert einen realen kernelgeprüften Normalisator- und einen singulären Spezialfall. Der weitergehende Ausschluss der gesamten Summe der zwölf Wurzelräume als negative Hälfte eines symmetrischen Paars benötigt einen **berechneten** Bracketzeugen in der vollständigen projektinternen Lie-Algebra. Der Run-2-Bericht nennt die Kombination `[E12,V2]` mit einer nichtverschwindenden `V1`-Komponente. Der konkrete Lean-Quellterm und seine direkte Signatur müssen vor einem neuen Satz rekonstruiert werden. Nicht aus dem Normalisatorsatz ableiten.

## Run3 Q3-C · Coxeter-Lift zum benannten Haar-Träger

Aus einem auf der lokalen Schale definierten Coxeter-Koordinatenoperator folgt **nicht** automatisch ein globaler energieerhaltender Operator. Notwendig sind: tatsächlicher isometrischer Einbau der Schale in `H_p`, bewiesene Paarungsorthogonalität der Projektion, korrektes Konjugations-/Vorzeichengesetz, fünfte Potenz auf dem gesamten Raum (einschließlich des Komplements), Nichttrivialität und verschränkte Wirkung auf dem markierten Träger. Die vorhandene Projektor- und Rahmeninfrastruktur bietet Ansatzpunkte, aber der konkrete globale Lift bleibt informell.

## Präzise Grenzziehung

Keine dieser Herleitungen belegt die allgemeine Vollständigkeit von `H_p`, die Existenz eines stetigen unitären Zeitflusses, eine globale innere Komplexstruktur aus der endlichen Responsealgebra oder eine allgemeine Spektralauflösung. Fehlender Beweis bedeutet nicht Widerlegung. Jeder künftige Erfolg benötigt die exakte Lean-Signatur und einen neuen Hostkernellauf.
