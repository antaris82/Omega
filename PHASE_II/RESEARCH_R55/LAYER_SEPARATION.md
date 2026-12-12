# R55 – Geometrische Ebenentrennung, kein Begriffswechsel

**P (primitiv):** `OmegaNode axis`, primitive Kanten, eindeutige Wege, `omega_no_primitive_cycle`. Die Wörter und `RayFinite q` sind ein *gewähltes Chart* des primitiven Ω, nicht der globale Ω-Träger selbst.

**R (Response):** `omegaFiniteDtNMatrix` kommt aus einer endlichen freien Response/Lösung und Energieelimination (G173). Ein *effektiver Kopplungsgraph* aus den nichtverschwindenden Nebendiagonaleinträgen von DtN ist eine abgeleitete Darstellung der bilinearen Randform; seine Kanten sind keine primitiven Ω-Kanten. Der finite `FTree.starTree` hat den **bereits kernelgeprüften** Satz `LocalStar.FTree.starTree_center_elim`: die Eliminierung erzeugt für verschiedene Blätter den DtN-Eintrag `-inv (natCast b)`. Bei `b=3` ist das ein vollständiges Dreieck; `LocalStar.FTree.twoStar_clique` und `LocalStar.K3_eq_freeResp` verknüpfen diese Rechnung auch mit der bestehenden freien FTree-Response. Die Übertragung auf die globale `omegaFiniteDtNMatrix` aus G173 ist ein **anderer, noch nicht geschlossener Satz**.

**O (Operator auf Response):** `ambientSignedCycle M` erfüllt auf dem benannten Haar-Träger für eine vorgegebene Fünfkantenmarkierung `T_M^5 = id` und Energie-Isometrie, seine Nichttrivialität ist in R54 extern kernelgeprüft. Das ist eine periodische lineare Wirkung, *kein primitiver Zyklus*, keine automatisch vorhandene Transportholonomie. Ein Phasen-/Operatorgruppenzyklus ist nicht derselbe mathematische Graph wie der effektive DtN-Kopplungsgraph.

**C (Koordinaten):** `Child q`, endliche Wörter, DepthClass, profinite Restklassen, eventuell p-adische Zahlen. Wörter sind nicht intrinsische Ω-Knoten. Der Tiefenquotient vergisst die Ziffern; `DepthClass` ist nicht der Restklassenquotient. `RayOmega.union_proper` blockiert die globale Darstellung aller Ω-Strahlen durch ein festes q. Die 4-adischen/2-adischen Schranken gelten nur nach einer bewiesenen Digit-Auswertungsabbildung auf ausgewählten Charts.

## Erlaubte, tatsächlich quellverankerte Richtungen

1. `G259` definiert `omegaSelectedWordNode` und beweist seine Injektivität – nur relativ zu axis/root/q.
2. `G45` definiert die **primitive** `omegaComputedDistance`.
3. `G173` definiert `omegaFiniteDtNMatrix` aus einer endlichen Response.
4. `G741` beweist eine **Äquivalenz** zwischen Übereinstimmung gelabelter DtN-Daten und primitiver Terminaldistanzen unter Injektivität/NoDup und tatsächlich derselben Labeldomäne. Es beweist keine Gleichheit der metrischen und analytischen Strukturen.
5. `G548` konstruiert den Haar-Diagonal-Limes bei gegebener Folge **benannter** Quotientenrepräsentanten; die beliebige Quotientenfolge benötigt zusätzlich eine simultane Vertreterfolge.
6. `G744` charakterisiert die Bildmenge des benannten Haar-Trägers; `ChoiceNN`, `SequenceLifting`, `TailTight` und gegebenenfalls `LPO` sind **verschiedene** zusätzliche Annahmen. `ChoiceNN` wählt laut Definition nur TreeN-Werte, nicht beliebige komplexe Quotientenrepräsentanten.

## Exakte Gegenprüfung im rationalen Dreistern

Seien g_i>0 die primitiven Kantenleitwerte von innen o zu den Blättern u_i, G=Σ_i g_i. Dann folgt aus der tatsächlichen Minimierungsbedingung o=(Σg_i u_i)/G:

    E_eff(u) = Σ_{i<j} (g_i g_j/G)(u_i-u_j)²
    Λ_ij = -g_i g_j/G  für i≠j.

Alle drei effektiven Paar-Kopplungen sind ungleich 0. Der primitive Graph enthält **keinen** Graphzyklus; der effektive Kopplungsgraph ist ein Dreieck. Diese Aussage ist exact-berechnet, und der entsprechende **gleichgewichtete finite FTree-Spezialfall ist in `starTree_center_elim` bereits kernelbewiesen**. Die Übertragung zur konkreten globalen Ω-Funktion `omegaFiniteDtNMatrix` ist jedoch weiterhin offen.

Für g_i=1 hat der Hauptblock der dreiblättrigen DtN auf a,b die Nebendiagonale -1/3, die **neu minimierte** DtN mit Terminals nur a,b hat dagegen -1/2. Das unterscheidet eine bloße Matrixbeschränkung von einer Änderung der Randbedingungen.

## Trennvertrag in jeder neuen Formalisierung

Jeder Satz trägt eine eindeutige Eingabe-/Zielschicht, eine explizite Trägerabbildung und die jeweilige Bindung von anker, terminalmenge, randbedingung, leitwert, planarem/markiertem Rahmen und auswählbaren Vertretern. Die Statusklasse `formal_kernel_checked`, `exact_model_test`, `lean_candidate`, `open` oder `blocked` muss pro tatsächlicher Signatur vergeben werden; numerische/exakte Testmodelle ersetzen keinen Beweis im Ω-Graphen.
