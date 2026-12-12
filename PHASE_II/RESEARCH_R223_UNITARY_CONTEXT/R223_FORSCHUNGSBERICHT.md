# CNNA R223 – Gruppenwirkungs- und Kompressionsanalyse (ohne neue primitive Strukturen)

## Erkenntnisstatus und Quellen

**Formal im vorhandenen Hoststand:** `LocalStar.HistoryDuality` (`histJ_sq_ij`, `histJ_opposite`, `histJ_ne`, `histJ_conj`), B13 `b21ShellLift`, `b21_shell_lorentz_bridge` und die 1+3-Zerlegung; G637/G639 normierte Rotation und globale Haar-Energieisometrie; G647 `r175Centralizer_iff`; G657 `r176UnitaryRotation_commutes`; G658 reale Obstruktion verdrehter Lorentz-Drehung; G670–G672 Kompressionsdefekte; G716 `r186History_pair` und `r186History_star_left`; `ConsolidatedRun2.B05DoubledResponseAction` **bereits hermitesche Positivität, Skalarverträglichkeit und unitäre Iteration**; `ConsolidatedRun3.ExternalPhaseAdjoint` **bereits externe Phasenadjungierte/Hermitian-Invarianz**. Der aktuelle R220-T/V-Kernelgraph bestätigt die echten Vorgängerkegel der genannten Sätze, aber keine Identifikation von lokalem B13-Träger und globalem Haar-Raum.

**R222:** Die 19 Kandidaten des korrigierten R222 wurden in den eingereichten R222-Hostlogs tatsächlich isoliert geprüft (18 Profile nur `Quot.sound`, eines axiomfrei). R223 übernimmt den Patch bytegenau. R222 ist damit hostbestätigt **isoliert**, nicht als Produktivmodul integriert.

**R223 exakte Algebra:** Sympy rechnet in `R223_ExactSymmetry.py` vollständig mit rationalen Matrizen, prüft sämtliche sechs ungeordneten Kindpaare und 24 S4-Permutationen. Das ist ein Modell-/Algebratest, **kein Lean-Kernelbeweis** der ursprünglichen B13-Blattformel.

**R223 Lean:** Vier neue kleine Prüfkandidaten; keine Lean-/Lake-Laufzeit in der aktuellen Assistenzumgebung, kein Kernel-PASS behauptet.

## 1. Die vom Stern erzwungene volle Vierkindstruktur

Über den tatsächlichen `b21ShellLift a = (-Σ_i a_i,a_1,a_2,a_3,a_4)` wird die positive gemessene Schalenform durch `Shell.gramQuad_eq` beschrieben. Für vier Kindkoordinaten und `T=1·1ᵀ` ist ihre Matrix

`E=I+T`.

Die bisher rechnerisch – noch nicht als geschlossene Lean-Blattform – abgeleitete B13-Lorentzform ist

`G=(3/2)T-I`.

Es folgt **exakt**

`G=E L`, `L=(1/2)T-I`, `L²=I`.

Mit `P_∥ = T/4` und `P_⊥=I-T/4` gilt

`L=P_∥-P_⊥`.

Daher hat `L` die Eigenwerte `+1` auf der longitudinalen eindimensionalen Linie und `−1` auf dem dreidimensionalen Nullsummenraum; `G` besitzt Signatur `(1,3)` und `E` ist positiv definit. Die involutive Grundoperation `b12RawForm` mit entsprechenden Longitudinal-/Transversalsätzen ist in B13 **bereits kernelgeprüft**. Offen für die konkrete Schalen-Koordinatenbrücke bleibt der explizite Lean-Satz `b21JLeaves a i = (1/2)Σ_j a_j−a_i` (L2).

Für jede Kindpermutation `σ∈S4` gilt `σᵀEσ=E`, `σᵀGσ=G`, `σL=Lσ`. Die endliche Symmetrie `S4` ist auf diesem **gewählten Blattträger** eine gemeinsame Symmetrie beider Formen. Die gesamte gemeinsame Isometriegruppe der vollen reellen Formen ist algebraisch `O(1)×O(3)`; insbesondere sind nicht beliebige Lorentz-Boosts zugleich E-energieunitär. Übertragung auf die globale Haar-Energie **nicht bewiesen**.

## 2. Warum auf der markierten historischen Ebene 2/3 erscheint

Für eine Auswahl verschiedener Kinder `i,j` ist `B_{ij}:R²→R⁴` die natürliche Einbettung als Kindkoordinaten. Die gemessenen und Lorentz-Gram-Matrizen sind auf jeder dieser Ebenen

`E_ij=BᵀEB=[[2,1],[1,2]]`,

`G_ij=BᵀGB=[[1/2,3/2],[3/2,1/2]]`.

Der relative Operator ist **kein neuer globaler Operator**, sondern die **E-orthogonale Kompression** der bereits vorhandenen Involution `L`:

`A_ij=(BᵀEB)^−1 BᵀE L B = [[−1/6,5/6],[5/6,−1/6]]`.

Mit `v+=(1,1)` und `v−=(1,−1)` folgt

`A_ij v+=(2/3)v+`, `A_ij v−=−v−`.

Die Zahl `2/3` entsteht beim Zurückprojizieren der longitudinalen Eigenrichtung `1_4` auf eine Paarfläche. Das ist eine **Kompressionszahl**, keine unabhängige neue Spektralkonstante. Für den E-orthogonalen Projektor `Q=B(E_ij)^−1BᵀE` ergibt sich die orthogonale Leckage

`|| (I−Q)L Bv+ ||_E² / ||Bv+||_E² = 5/9`,

während sie auf `v−` null ist. Äquivalent ist `1−A_ij²` auf den beiden Eigenrichtungen `5/9` und `0`.

Dies ist ein exaktes konkretes Analogon des **bereits** bewiesenen allgemeinen Kompressions-/Defektformalismus G670–G672. Da jener auf `OmegaHaarNamedEnergyCompletion` lebt und unsere Schalenform hier rational-lokal ist, darf die Gleichheit der Strukturen dort nicht ohne Trägertransport behauptet werden.

## 3. Nichtkanonische Historienorientierung als S4-Orbit

`histJ i j` ist bereits im Bestand definiert, erfüllt auf der von `i,j` getragenen Ebene `J_ij²=−I`, und `histJ j i=−histJ i j` (`histJ_opposite`). Über Vertauschen der ausgewählten Kinder sind die Operationen konjugiert (`histJ_conj`). Damit ist die Orientierung der **fest beschrifteten Historie** ein tatsächliches Datum, nicht automatisch eine ausgezeichnete Richtung des unmarkierten Ω-Sterns.

S4 wirkt im exakten 4-Koordinatenmodell transitiv auf **6 ungeordnete** und **12 geordnete** Kindpaare; `J_ij` ist eine **kovariante Familie**, aber kein invariant ausgezeichnetes Einzel-J. Bereits der Commutant der ganzen S4-Wirkung auf R⁴ besteht aus Matrizen `aI+bT`; da die longitudinale Linie reell eindimensional ist, kann kein S4-festes reelles `J²=−I` existieren. Das ist ein algebraischer Obstruktionsbeweis für den unmarkierten **vierblättrigen Permutationsträger**, nicht für jeden globalen Response-Träger.

Mit einer zusätzlichen **orientierten Paarzerlegung** (z.B. `(1,2)|(3,4)`) kann man hingegen `J_12+J_34` zu `J²=−I` auf R⁴ ergänzen. Dieses J ist weder S4-fest noch E-/Lorentz-isometrisch. Damit wird die konkrete **Markierung** als benötigte Zusatzstruktur sichtbar.

## 4. Größerer unitärer Gruppenkontext im bestehenden Haar-Code

- G637: `r173RotationUnit`, Rotationsmultiplikation, Inversion und exakte Normidentitäten.
- G639: `r174AmbientRotation`, globaler E-Paarungserhalt auf einer gewählten orthonormalen Haar-Ebene, Identität, Komposition, Inverse; außerhalb der Ebene Identität.
- G647: `r175Centralizer_iff` klassifiziert jene bivertoren Lie-Generatoren, die mit dem markierten `J=E12+E34` kommutieren (`r175U2Member`). Das ist eine **U(2)-artige Zentralisator-Lie-Struktur**, kein nachgewiesener kanonischer U(2)-Träger der ursprünglichen vier Kinder.
- G657: `r176UnitaryRotation_commutes`, ein tatsächlicher **Kommutationssatz** der zum Zentralisator gehörigen Rotationspolynome mit der markierten komplexen Operation auf dem globalen Haar-Träger.
- G658: ein konkreter negativer Lorentz-Verträglichkeitssatz. Er ist zu erhalten, nicht durch einen formalen `U(2)=Lorentz`-Claim zu überschreiben.
- Run2B05: Auf dem **bereits vorhandenen verdoppelten globalen Haar-Träger** ist `externalHermitian` positiv und definitiv, hermitesch, mit komplexer Skalarmultiplikation verträglich. `diagonalIterate_preserves` belegt hermitesch-unitäre Response-Iterationen.
- Run3: `projectorPhase_preservesHermitian` liefert eine weitere **bereits bewiesene** externe unitäre Phasenwirkung.

Diese Resultate entsprechen **drei unterschiedlichen Darstellungen**: markierter Vierer-Haar-Frame, verdoppelter globaler Haar-Träger und lokal markierter Vierkind-Stern. Ihre mathematisch vorhandenen Formen/Wirkungen begründen noch keine kanonische Identifikation.

## 5. Was R223 neu formal zu prüfen versucht

`R223_HistoryOrientation.lean` spezialisiert die vorhandenen `histJ_ne`/`histJ_conj` zu einem expliziten Nichtinvarianzsatz für den orientierungsumkehrenden Kindtausch. Das ist *eine abgeleitete Konsequenz vorhandener Sätze*, kein neuer Ursprung der Historienstruktur.

`R223_HermitianHistory.lean` definiert **keine zweite hermitesche Paarung**, sondern nutzt `Run2B05.externalHermitian` und prüft, ob die in G716 bereits für **beliebige endliche Listen von Reflexionspaaren** bewiesene reelle Historien-Isometrie auch auf der verdoppelten komplexen Ebene (a) hermitesch-unitär wirkt, (b) mit bestehender komplexer Skalarmultiplikation kommutiert und (c) eine explizite Stern-Inverse besitzt. B05 beweist dies bislang nur für einen festen Paarindex mit Iterationszahl; der allgemeine endliche Historienausdruck ist hier der zusätzliche Prüfgegenstand.

**Vier Lean-Kandidaten** bleiben bis zum Hostlauf ungeprüft; die bestehenden mathematischen Produktionsquellen wurden nicht verändert.

## 6. Die priorisierten offenen Brücken

**H1 – Ursprünglicher B13-Blattoperator:** L2 `b21JLeaves a i = (1/2)Σa−a_i` unmittelbar an `b12RawForm` prüfen und die bisher nur im exakten Modell bestätigte Formel `G=(3/2)T-I` im Kernel schließen.

**H2 – Explizite historische J-Aktion:** L3 `cact b20FirstComplex (a e_i+b e_j) = −b e_i+a e_j` beweisen; die bestehende Quadratidentität allein ersetzt sie nicht.

**H3 – S4-Orbit/Trägertransport:** Permutationskovarianz von `histJ i j` für allgemeine `CPerm four` aus den Originaloperationen beweisen. Danach die Wahl eines orientierten Paares als separat ausgezeichnetes Historien-/Frame-Datum präzisieren; keine automatische physikalische Zeit.

**H4 – Kompressionsformel & Defekt:** Den vollständigen `E L=G`-Transport nach H1 in die vorhandene Schalenbasis und die `2/3`, `5/9`-Werte in Lean einbringen. Die globale G670-Brücke bleibt nur bei tatsächlichem Trägerisomorphismus zulässig.

**H5 – Gruppenvergleich:** Auf **benannten gemeinsamen Trägern** die tatsächlichen Stabilizer von `J`, `E`, `G` und der Historienrichtung untersuchen. E-unitäre und Lorentz-erhaltende Gruppen dürfen nicht als identisch behandelt werden. Der U(2)-artige Haar-Zentralisator ist ein Vergleichsobjekt, noch keine lokale S4-Repräsentation.

**H6 – Spektralfolge:** Die echte endliche Kompressionsmatrix ist selbstadjungiert bezüglich der *lokalen* positiven Form und besitzt zwei reale Eigenwerte. Ein komplexer Spektralsatz auf dem globalen Paarträger ist ein **anderes** Ziel; erforderliche Skalar-Apartness, R78-Folgenvollständigkeit und Operatorbereiche bleiben explizit.

## Abschluss und Grenzen

Vollständige S4-/Orbitsymmetrie wurde im rationalen Matrixmodell exakt geprüft; keine neue physikalische Zeit, Lorentz-Globalisierung oder emergente Raumzeitdimension behauptet. Über Holonomien darf ebenfalls erst nach tatsächlichem Transport und Schleifenbezug gesprochen werden. Bei Gegenbeispielen bleibt `obstruction` gleichrangig mit `convergence`.
