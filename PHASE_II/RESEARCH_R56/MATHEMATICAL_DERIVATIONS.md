# R56: mathematische Ketten, Typengrenzen, Gegenprüfung

## 1. Energie/benannte Haar-Vollständigung

**A. Ausgangsobjekte.** Das gepinnte Trägerobjekt `OmegaPinnedRealEnergyCarrier p` ist nicht das Quotientenobjekt `OmegaHaarNamedEnergyCompletion p`. Zwischen ihnen besteht `omegaHaarNamedEnergyCompletion_pinned p`. Dessen Bild heißt `r26HaarRepresentable p U`. Seine Darstellung und die Terminologie stammen aus G744/G745; der Bestand erlaubt unter explizitem `TreeR.ChoiceNN` die genaue Äquivalenz zur `OmegaRealTailTight`-Eigenschaft.

**B. Approximation.** `omegaHaarGlobalGaugeApprox_iff_tailTight p U` (G541) identifiziert TailTight mit der Möglichkeit, U bezüglich *jeder endlichen primitiven Kantenliste* bis zu einer vorgeschriebenen Energiegenauigkeit durch ein globales Haar-Gauge-Objekt zu approximieren.

**C. Abgeschlossenheit.** Sei `V : TreeN → OmegaPinnedRealEnergyCarrier p` eine Folge, `L` ihr starker Energielimes, und jedes V(n) TailTight. Für das Zielniveau k setze `j=succ(succ k)`; wähle mittels des tatsächlich angegebenen starken Konvergenzmodulus ein n, für das E(L−V(n))≤eps(j) auf allen endlichen Kantenproben. Wähle dann mittels der Gauge-Eigenschaft V(n) ein **einzelnes** Gauge-Objekt a mit E(V(n)−a)≤eps(j) auf allen Proben. Nach G0j47:

    E_F(L-a) ≤ 2 E_F(L−V(n)) + 2 E_F(V(n)−a) ≤ 4 eps(j) = eps(k).

Die Richtung der Potentialdifferenz wird durch `omegaHaarEnergyDifference_symm` umgeschrieben. Keine konstruktive Wahl über alle n erforderlich: für jedes k werden n und a einmal existential gewählt. Das ist ein direkter lokaler Schluss aus existenziellen Zeugen.

**D. Benannte Folgenglieder.** Für jedes `A : OmegaHaarNamedEnergyCompletion p` ist das gepinnte Bild tail-tight, denn G542 beweist dies für einen benannten Cauchy-Repräsentanten; man eliminiert die **einzelne** Quotientenklasse mit `Quotient.ind`, nicht eine abzählbare Folge von Klassen mit Auswahl.

**E. Schluss mit ChoiceNN.** Aus der Cauchyfolge der gepinnten Bilder und ihrem expliziten Modulus liefert `r54_global_pinned_complete_of_choice p hc` einen starken Limit U. G745 rekonstruiert aufgrund von ChoiceNN und TailTight ein **einziges** `L : OmegaHaarNamedEnergyCompletion p` mit gepinntem Bild U. Die starke Konvergenz der Originalklassen folgt definitionsgemäß aus diesem einen Bild. **Kein allgemeiner Hilbertraumaxiomensatz**, kein skalar-unabhängiger Befund, kein komplexer Raum und kein Axiom aus der geometrischen Baum-Azyklizität.

**Gegenprüfung:** G548 verlangt eine *Folge* von Repräsentanten; dies wäre für Quotientenklassen ein logischer Zusatz. Diese R56-Route benötigt diese Folge gerade nicht, beruht aber weiterhin auf ChoiceNN und einem explizit modulierten Cauchybegriff. Ein Name für einen einzelnen Grenzwert ist nicht dasselbe wie eine Wahlfunktion für alle Folgenglieder.

## 2. Freie Polarisationsenergie ↔ solverbasierter DtN-Wert

**A. Tatsächlicher Definitionsunterschied.** `OmegaFiniteFreeCrossEnergy vs g h B` (G0j18) ist eine Aussage, dass B die Polarisation der drei minimalen freien Randenergien zu g, h, g+h ist. Dagegen definiert G173 `omegaIndependentBoundaryCurrentValue anchor vs ha g h` als Kantenkreuzenergie der **konkret berechneten Minimierer** über `omegaComputedTerminalHullEdges anchor vs`. Die Listen- und Ankerbedingungen dürfen bei beiden Berechnungen nicht gewechselt werden.

**B. Minimierer und Additivität.** Der alte Satz `omegaFiniteFreeResponse_exists_independent anchor vs ha` liefert freie Minimierer U und V. `omegaFiniteFreeResponse_add` liefert U+V als freien Minimierer zum Summenrandwert g+h. G53 (`omegaFreeResponse_computedHull_saturates`) identifiziert deren Minimalenergien E,F,G **mit derselben tatsächlichen primitiven Hüllenkantenliste**.

**C. Polarisation.** Der primitive G70-Satz `omegaEnergyOn_add_scaled` liefert bei Skalar 1:

    G = E + 2 · omegaFiniteCrossEnergy 0 hull U V + F.

G0j18 liefert die zweite Identität `G = E + 2B + F` (ggf. nach Eindeutigkeit der Minimalenergien). `omegaFiniteFreeCrossEnergy_cancel` (G0j18) beweist B=Kreuzenergie. Diese Kreuzenergie ist per tatsächlicher Flux-Spezifikation ein gültiger `OmegaIndependentBoundaryFlux`-Wert; `omegaIndependentBoundaryCurrentValue_unique` (G173) setzt sie mit dem tatsächlich berechneten Randstrom gleich.

**D. Tatsächliche Matrix.** `omegaFiniteDtNMatrix` G173 ist genau der solverbasierte Strom auf terminalen Impulsfunktionen. G193 identifiziert diese Impulse mit den Terminalsensitivitätsfunktionen aus G0j19. Damit erfüllt die tatsächliche G173-Matrix die `OmegaFiniteDtNEntry`-Relation aus G0j19. Jetzt darf der dort vorhandene Satz `omegaFiniteDtNEntry_chart` auf einen **tatsächlich gegebenen** `OmegaFiniteResponseChart` mit vollständiger terminaler Überdeckung angewendet werden.

**E. Sternfolge nur nach Realisierung.** Falls die Terminalauswahl dieses Charts exakt `dropB v` ist und die Chartterminals im FTree-Stern liegen, kombiniert `FTree.dtnMat_eq_freeResp` mit dem Bestandslemma `FTree.starTree_center_elim` den Wert `−inv(natCast b)` für unterschiedliche Kinder. Es fehlt zusätzlich der **nichtleere Realisierungsbeweis**, dass solche Daten als Ω-Stern-Chart mit genau den benötigten Endpunkten vorliegen. Der Beweistext formuliert den Satz bewusst konditional.

**F. Anker.** `ha : InL anchor vs` bleibt in jeder Richtung erhalten. Der innere Sternmittelpunkt wird **nicht** zum Anker gemacht, wenn nur seine Blätter die Terminalmenge bilden. G175 erlaubt ausschließlich Wechsel zwischen zwei Ankern der **gleichen** Terminalmenge. G175 entfernt weder den inneren Knoten aus der Terminalmenge noch ändert es die Minimierung.

## 3. Unabhängiges endliches Schur-Gegenmodell

Primitive Kanten: Stern `o-a,o-b,o-c`, alle Leitwerte 1. Die zentrale Minimierung der Energie `(a-o)^2+(b-o)^2+(c-o)^2` ergibt `o=(a+b+c)/3`; die effektive 3×3 DtN-Matrix hat Diagonale `2/3` und für verschiedene Blätter Nebendiagonale `−1/3`. Der Kopplungsgraph ist ein effektives Dreieck, der primitive Graph bleibt azyklisch. Bei *neuer* Minimierung mit nur zwei Terminalen lautet der Kopplungswert `−1/2`; der 2×2 Hauptblock der alten Matrix hat unverändert `−1/3`. Die beiden Randprobleme sind verschieden. Dies ist **exakte rationale Modellrechnung**, nicht der Lean-Beweis der tatsächlichen Ω-Chart-Realisierung.

## 4. Trennung und Interpretation

- Primitive Ω-Kanten und Pfade: azyklisch, der Chart ist eine Darstellung mit gewählter Basis.
- Endliche Energie-DtN-Kopplungen: nach Minimierung zwischen Terminalen, können Kreise im Kopplungsgraphen ergeben.
- Fünfperiodischer Coxeter-Operator: eine markierungsabhängige Isometrie auf dem Response-Träger, nicht primitive Kreisgeometrie.
- Holonomie: eine gesonderte Weg-/Transportstruktur, weder aus Kreisen im Kopplungsgraphen noch `T^5=id` allein beweisbar.
- Wortgrenzen/profinite Darstellungen: Koordinatensysteme auf ausgewählten Charts, keine automatisch kanonische globale Ω-Randidentifikation.

**Schlussrang:** Die beiden R56-Hauptsätze sind noch **nicht kernelgeprüft** und dürfen erst nach realer Hostkompilation in den formalen Theoremsatzindex übernommen werden.
