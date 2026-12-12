# CNNA 3.0054 – Datenwertige globale Projektion

## Hostbasis

3.0053: 20 Deklarationen aus 3.0052 produktiv, 15 aus 3.0053 isoliert kernelgeprüft, kein Patch. Alle 1807 Modulhashes und alle 75 Archiv-Prüfsummen abgeglichen; Axiomprüfer über die 15 archivierten Profile erneut PASS. Tatsächlicher Merge N20/T369/V819, 25 Theoremrecords, keine neue Prämissenklasse. Der neue Stand integriert die 15 in die Lake-Konfiguration, diese Integration ist noch nicht auf dem Host gelaufen. Rev48, 196/289 und Release-Gate NOT_READY bleiben offen.

## Mathematischer Durchbruch als Kandidat (kein neuer Kernelbefund)

Sei H der benannte globale Haar-Energieraum, V der tatsächlich konstruierte Paarraum für festen Anker, Basisarität und nichtleeres Wort; R:V→H seine injektive Realisierung, W=R(V). Bisher existierte die Komponente nur mit einem expliziten Koeffizientenschwanzmodulus oder bei endlichem Träger. 3.0053 beweist endliche Dichtheit und endliche Projektionsrealisierung.

### 1. Keine Auswahl aus Prop

Statt eine Existenz eines Kegelworts auszuwerten, konstruiert `p3bdBackWord` aus der Zielfigur die eingehenden Kanten, jeweils über `omegaIncoming` und `omegaParent`. Die Anzahl ist `TreeZ.absN (omegaHeight v - omegaHeight r)`. Für v=descend(r,w) liefert `omegaHeight_descend` diese Anzahl exakt als Tiefe von w. `omegaIncoming_step` und `omegaParent_step` zeigen durch Wortinduktion, dass das so erhaltene Wort gleich w ist. Der Rückweg des Kegeltests ist der direkte Existenzzeuge. Für Außenkanten braucht das Wort keine Kegelinterpretation; die bereits bewiesene Nullformel macht jedes nichtnegative Budget zulässig.

Der konkrete Kantenwert ist K_e=((1+|w|)/C)^2; N_e=bound(c::w). Für eine Liste F summiert `p3bdListBudget` die K_e und nimmt das Maximum der N_e. Kein `Classical.choice`, keine Nat/Int/Rat/Fin-Träger, kein neues Axiom. Die Summenschranke selbst braucht keine NodupL, für die Kantenprojektion und den Energieabgleich ist NodupL wesentlich. Die Schranken können konservativ sein, insbesondere bei Außenkanten und der unary kodierten Höhe.

### 2. Globaler konstruktiver Restmodulus

Aus dem bereits vorhandenen Energienamen `p3gEnergyName` wird eine rationale obere Schranke M aus dem CSeq-Bound `bnd` (genau der Zeuge der vorhandenen Archimedizitätsherleitung) berechnet. Für die datenwertige Schnittliste F_j des Namens X setze Y_j=P_Fj X, Z_j=X−Y_j. G593 und `p3b_projection_contraction` liefern E(Y_j,Y_j)≤E(X,X)≤M. Der finite gewichtete Satz liefert a_i(Y_j)^2≤M K_Fj d_i für i≥N_Fj. `p3bb_weighted_square_modulus` gibt daraus den Modulus für die Quadratsumme. Setze j=k+2, wähle F_j, und verwende die Schwelle

    μ_X(k)=max(N_Fj, archBound(M K_Fj C² / eps(j))).

Dabei ist C² in den echten Quellen der bereits bewiesene Faktor p3bArityCoefficient*r249NormSq; die Notation hier bezeichnet genau diesen Faktor. Für n≥μ_X(k), m≥n gilt:

    sum_[n,m) a_i(X)^2 ≤ 2 sum_[n,m) a_i(Y_j)^2 + 2 sum_[n,m) a_i(Z_j)^2
                        ≤ 2 eps(j)+2 E(Z_j,Z_j) ≤ 4 eps(j)=eps(k).

Die erste Ungleichung folgt durch Induktion über m−n aus `omegaReal_square_triangle`, die zweite über `p3g_bessel` plus Nichtnegativität der Anfangssumme, die dritte aus `p3bc_named_density` und eps-Monotonie. Dieser Weg liefert Daten auf benannten Repräsentanten, nicht bloß eine Folge von Existenzsätzen. Auf dem Quotienten ist die Existenz eines Modulus ein Prop-Satz; der Modulus selbst muss NICHT invariant unter Repräsentantenwechsel sein.

### 3. Quotientenlift statt Wahl

Die vorhandenen `p3gCoefficientNames` liefern gleichzeitig alle Namen. Aus den geraden/ungeraden Namen und μ_X entsteht `p3bdNamedBlock : P3gBlockData`; seine Realisierung hat genau die Koeffizienten von X. Die Eindeutigkeit `p3j_component_unique` beweist, dass zwei äquivalente H-Namen dieselbe V-Klasse ergeben. Folglich ist `p3bdComponentMap : H→V` als Quotient.lift definierbar. Der neue `p3bdProjector = R ∘ p3bdComponentMap` ist Kandidat für einen additiven, reell homogenen, selbstadjungierten idempotenten Projektor. Für jedes X: P X∈W, E(X−PX,R A)=0 für alle A∈V und E(X,X)=E(PX,PX)+E(X−PX,X−PX). Eindeutigkeit der Komponente liefert die orthogonale direkte Zerlegung; Eindeutigkeit der Restkomponente folgt aus X−PX. Das ist keine neu vorausgesetzte klassische Hilbertraumvollständigkeit.

`p3bdGlobalJ = R ∘ J ∘ p3bdComponentMap`: Der bisher relationale JExt wird ein global definierter Operator mit JExt²=−P und Schiefadjungiertheit. JExt ist NICHT automatisch eine komplexe Struktur auf H, da sein Quadrat −P und nicht −Id ist. Auf W ist die alte komplexe Struktur erhalten; auf W⊥ verschwindet er (mathematische Folgerung, noch nicht eigener Kernelsatz). Damit ist die nächste echte Frage die Blockwirkung anderer Operatoren und ihre Kopplung, nicht eine neue Raumkonstruktion.

## M6 – fehlender Orthonormalrahmen

Der Energiesatz ohne diese Prämisse ist mathematisch falsch, sogar mit linear unabhängigem orthogonalem, aber nicht normiertem Rahmen. In R³ sei W=span(X), X=(3/5,0,4/5), A=(5/3,0,0), B=(0,1,0), q=(−1,0). Der tatsächlichen algebraischen Form von r174AmbientRotation entspricht T X = X−2(<X,A>A+<X,B>B). Hier <X,A>=1,<X,B>=0, P_W A=X und somit P_W TX=−X, obwohl TX≠X. Projizierte Energie gleich, ambiente Energie größer. Die Prüfung dieses rationalen Modells wurde exakt ausgeführt.

Auch im tatsächlichen Ω-Träger ist ein Gegenbeispiel herleitbar, ohne die globale Projektor-Kandidatenkette vorauszusetzen: W enthält den normierten ersten Inkrementvektor U0 (Bestand). Wähle mittels kernelgeprüfter Dichtheit eine finite Approximation Z mit ||U0−Z||²≤1/16. Dann <U0,Z>≥3/4 nach Cauchy–Schwarz. Die finite Projektion Y=P_W Z existiert nach 3.0053; <U0,Y>=<U0,Z>, daher ||Y||²≥9/16. Normierung mit dem im Bestand konstruierten reellen sqrt und Inversen bei positiver Apartness ergibt A=Z/||Y||, X=Y/||Y||, B=0 (die Mutation entfernt den Rahmen vollständig), q=(−1,0). A endlich getragen, P_W A=X, E(X,X)=E(X,A)=1. Dann TX=X−2A und seine Komponente ist −X. A≠0 folgt aus E(X,A)=1. Damit ist der Rückschluss der Mutation falsch. Dieses Argument ist eine mathematische Herleitung aus dem Bestand, noch kein neuer Lean-Gegenbeweissatz. Es zeigt, dass die wirklich tragende Voraussetzung die Energieisometrie ist; Orthonormalität plus Einheitskoordinate sind eine hinreichende Art, sie sicherzustellen. T19 bleibt getrennt.

## Grenzen

Alle neuen Lean-Sätze sind statische Kandidaten. Kein Lean/Lake lokal verfügbar; keine Kernel- oder Laufzeitbehauptung. Das Modelltestskript prüft primitive Wortkoordinaten, rationale Profilbudgets, endliche Bessel-/Tail-Ungleichungen, M6 und die Schalenrestschranke; kein unendlicher Konvergenztest. κ(p) als Kernelsatz und Operatorblockgesetze über W⊕W⊥ bleiben offen. Keine physikalische Zeit, keine Dissipation, keine bevorzugte Arität oder kanonische Wahl der komplexen Orientierung abgeleitet. Historische Vorabsuchen unverändert.
