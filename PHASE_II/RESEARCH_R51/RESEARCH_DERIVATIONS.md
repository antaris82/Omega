# R51 — Mathematischer Angriff, abgeleitete Aussagen und Gegenmodelle

## A. Gegebener Clifford-Lift und erzeugte zyklische Gruppen

**Originaldaten:** `CliffordShell.lean` liefert in `LocalStar.Cliff` die konkreten Elemente `uS`, `upow`, `nupow` sowie `upow_five : u⁵=-1`, `upow_ten : u¹⁰=1`, `upow_ne_one` für die Exponenten eins bis neun und `nupow_five : (-u)⁵=1`. `ConsolidatedRun2.B03_CoxeterShell` liefert `coxeterFifth`, `coxeterChildOrbitOrderFive` (exakte Ordnung fünf auf einer benannten Spitze). `conj_phi` und `conj_neg` betreffen die Wirkung auf `phi a`.

**Abgeleitetes Gruppenkalkül (informell, unter den realen Assoziativitäts-/Einheitsgesetzen):** Die Elementpotenzen von u haben aufgrund `upow_ne_one` und `upow_ten` exakt zehn Restklassen. Die ausgewählte Coxeterwirkung hat fünf. Auf den tatsächlich erzeugten Untergruppen kann `f(uᵏ)=Cᵏ` definiert werden. Wegen der Ordnungen ist dies wohldefiniert und surjektiv. Kern: {1,u⁵}={1,-1}. Ein Schnitt ist `s(Cᵏ)=u^(6k)=(-u)^k`. Hier wird die Zahl sechs **abgeleitet** aus `u⁵=-1` und `(-1)u=-u` sowie der Restklasse 6≡1 mod5. Sie ist kein neuer physikalischer Parameter. Für einen abstrakten Modelltest bestätigt `TESTS/exact_models.py` die Gruppenidentitäten für alle 100 Paare von Restklassen.

**Kritische Lücke nach dem vorhandenen Quellstand:** Für die formalen erzeugten Untergruppen fehlen: ein Typ des konkreten Untergruppenträgers, Potenzgleichheit modulo zehn, Closure/Inverse, die wohldefinierte Quotientenabbildung und der Schnitt als Homomorphismus. `STAGED/CyclicCliffordActionFiber.lean` greift zunächst Potenzaddition und die Gleichheit der beiden Konjugationswirkungen an. Ein Kerneltest ist offen. Eine volle Spin-O(4)-Überlagerung folgt nicht.

**Gegenprüfung:** Derselbe `coxF` beruht auf einer ausdrücklich ausgewählten Beschriftungsordnung. Das Projekt kennt einen anderen Fünferzyklus außerhalb dieser zyklischen Untergruppe. Die Überlagerung ist daher nicht kanonisch für sämtliche Schalenisometrien.

## B. Halbphase ohne vorausgesetzte Wurzel

**Originaldaten:** `G283ConstructiveSqrtFive.lean` konstruiert `omegaSqrtFiveReal : TreeR QStar` durch eine explizite Newton-Cauchyfolge und beweist r²=5. `G317InfiniteTrackedExample.lean` beweist r≠0. `G637HaarRotationCoordinates.lean` enthält exakt die Multiplikation `(a,b)(c,d)=(ac-bd,bc+ad)`. `B03_RationalHalfAngle.lean` schließt einen rationalen normierten Halbphasenvektor der angegebenen rationalen Zielphase aus.

**Ableitung:** Sei s=r⁻¹, h=(2s,s). Aus r²=5 und r≠0 folgt konstruktiv `5s²=1`, damit `h\bar h=5s²=1`. Die vorhandene Multiplikationsdefinition ergibt `h²=(3s²,4s²)=(3/5,4/5)`. Die Gleichungen werden durch explizite Ringarithmetik gewonnen. `STAGED/ConstructiveHalfPhase.lean` stellt den realen Zeugen tatsächlich aus r her und versucht die Norm-/Quadratsätze gegen die projektinternen Definitionen zu prüfen.

**Positivität ist separat:** Das Quadrat r²=5 sagt allein nichts über das Vorzeichen. Um die *positive* Wahl von h zu belegen, ist die quantitative Untergrenze der Newton-Näherungen auf `TreeR` zu übertragen, etwa die bewiesene Invariante `OmegaSqrtFiveInv`. Alternativ konstruktiv `s=inv(abs r)` und `abs r>0` zeigen. Keine dieser Vorzeichenübertragungen ist mit dem aktuell neu formulierten Lean-Kandidaten als geprüft ausgewiesen. Die lokale Quadratik ist kein globaler Spin-Lift.

**Gegenprüfung:** Die rationale Nicht-Existenz und die reelle Existenz widersprechen sich nicht: s ist wegen √5 irrational. Keine allgemein gültige Halbierung für jedes Element des reellen Einheitskreises wurde gezeigt.

## C. Finite Coxeter-Geometrie versus globaler Haar-Operator

**Ausgangspunkt:** `G593HaarFiniteEdgeProjection` beweist, dass die verankerten Einheitskanten bezüglich der Energiepaarung orthonormal sind und endliche Kantensummen/Projektionen definiert werden können. Für fünf **verschiedene gewählte** Kanten e0,…,e4 setze `Eᵢ` für ihre Einheitsvektoren, `x(U)=(⟨U,E₀⟩,…,⟨U,E₄⟩)`, `P(U)=Σ xᵢ(U)Eᵢ`. Das erfordert nur endliche Auswahl und die bereits benannte Paarung, keine globale Wahl.

Die lokale Schalenabbildung ist `J(a)=(Σa,a1,a2,a3,a4)` mit Gramform `Σaᵢbᵢ + (Σa)(Σb)`; `D=diag(-1,1,1,1,1)`, `C(x0,x1,x2,x3,x4)=(x4,x0,x1,x2,x3)`. **Die korrekte Koordinatenwirkung** ist `R=D C D`:

    R(x0,x1,x2,x3,x4)=(-x4,-x0,x1,x2,x3).

Sie erfüllt R⁵=I und `R(J(a))=J(coxF(a))`. R ist bezüglich des Standardprodukts auf fünf Koordinaten isometrisch. Alle Aussagen wurden zusätzlich exakt auf rationalen Basisvektoren getestet. `STAGED/SignedFiveCycle.lean` enthält das erste finite Lean-Stadium.

**Globale Definition (informeller Konstruktionsvorschlag):**

    \mathcal R(U) = (U-P(U)) + \sum_i (R x(U))_i E_i.

Orthogonalität ergibt `⟨\mathcal R U,\mathcal R V⟩=⟨U,V⟩`; `R⁵=I` ergibt `\mathcal R⁵=I`, und `\mathcal R(E₀)≠E₀` liefert exakte Ordnung fünf. **Noch nicht Lean-bewiesen** sind: dieses komplette globale `H_p`-Operatorobjekt, das Intertwining mit der tatsächlich markierten Ω-Schale und die 5. Potenz als Gleichheit auf dem Gesamtraum. Der Koordinatenbeweis gilt nicht automatisch für beliebige Markierungen; sie müssen fünf verschiedene primitive Kanten auswählen.

**Wesentliche Obstruktion:** Der ausgewählte Fünferzyklus bewegt die Elternposition. `Shell.cyc5_not_rooted` und `Shell.rooted_order5_trivial` verhindern, dass dieselbe Wirkung ein wurzelerhaltender Baumautomorphismus ist. Ein linearer Operator auf H_p und ein Baumautomorphismus sind verschiedene Kategorien. Einen natürlichen, markierungsunabhängigen Lift haben wir nicht bewiesen.

## D. Hilbertraumvollständigkeit: notwendige Stärke statt stillschweigender Wahl

**Typunterschied:** `OmegaPinnedRealEnergyCarrier p` enthält gepinnte energiebeschränkte Potentiale, während `OmegaHaarNamedEnergyCompletion p` ein Quotient explizit benannter Haar-Stufen ist. `G744HaarCompletionRangePrinciples` charakterisiert das *Bild* des letzteren durch `r26EdgeNaming` und `Nonempty SupData`. Ein kanonischer Vergleich/injektive Abbildung ist keine Surjektivität; ein isometrischer Einbau ist noch keine Vollständigkeit.

**Scharfe Rückrichtung I:** `G743ScalarEnergyCompleteness` beweist `r201OneEdgeComplete_iff_scalar` und `r201FiniteSupportComplete_iff_scalar` für **modulierte** Energie-Cauchyfolgen. Jede behauptete globale starke Vollständigkeit des gepinnten Trägers muss die Ein-Kanten-/endliche-Stütze-Klasse enthalten und impliziert deshalb `TreeR.UnrestrictedCompleteness QStar`. `STAGED/PinnedCompletenessNecessary.lean` kodiert diese notwendige Implikation. Wichtig: Der Rückschluss betrifft den dort exakt definierten Konvergenzbegriff, nicht ein beliebiges, unbenanntes Hilbertraumaxiom.

**Scharfe Rückrichtung II:** `G747UnrestrictedRealGradientIntegration` beweist `r28AllHaarRepresentable_implies_lpo` **ohne ChoiceNN** und unter ChoiceNN die Äquivalenz `r28AllHaarRepresentable_iff_lpo_of_choice`. Das ist ein Obstruktions-/Kalibrierungssatz für globale Bildsurjektivität, nicht schon eine Unabhängigkeit von LPO. Die neue Kandidatendatei liefert auch hier einen erkennbar expliziten Beweisanker.

**Nicht geschlossene Frage:** Aus dem Vorliegen einer globalen modulierten Cauchyfolge von *Quotientenklassen* folgt im konstruktiven `Prop`/`Type`-Rahmen nicht automatisch eine gemeinsame Vertreterfolge für die diagonale Grenzkonstruktion. `G548` hat dafür eine gesonderte Eingangsannahme. Um allgemeine Vollständigkeit von H_p zu beweisen, muss diese repräsentantenbezogene Lücke entweder aus bereits gerechtfertigten Daten geschlossen oder die Behauptung mit offen genannten stärkeren Voraussetzungen neu formuliert werden. Aus fehlender Herleitung folgt keine logische Unabhängigkeit.

## E. Weiterer getesteter No-go: implizite Euler-Parameter

Für einen gemeinsamen Ersatzparameter u nach zwei positiven Schritten t=1 muss bei λ=1 `1/(1+u)=1/4` gelten, also u=3, und bei λ=2 `1/(1+2u)=1/9`, also u=4. Die Unverträglichkeit ist rational exakt getestet. Ein projektinterner Lean-Satz für **beide tatsächlichen nichtverschwindenden Moden am selben FinPot-Träger** bleibt offen; der vorhandene `ConsolidatedRun2.B05ImplicitComposition` beweist bereits das speziell additive Gegenbeispiel.

## Statusdisziplin

Die eingetragenen R50-Hostprotokolle bestätigen die bisherigen produktiven 1.508 Module und die 81 Axiomabfragen. Kein hier neu geschriebener R51-Quelltext wurde durch Lean elaboriert. Die exakten Python-Tests sind von allen neuen Lean-Prüfkandidaten unabhängig; sie prüfen endliche Modelle und Algebra, nicht deren Implementierung in der Lean-Umgebung. Nach positivem Hosttest müssen Deklarationsidentität, tatsächlicher `#print axioms` und produktiver Lake-Build getrennt erfasst werden. 
