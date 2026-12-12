# 3.0049 – Trägerlage, Aritätsprofile und Abschlusshypothese

Stand: 3.0048 hostbestätigt (1796 Module); 8 EdgeCarrierBridge-Deklarationen isoliert geprüft und zur Integration vorgesehen. Keine Änderung an früheren Lean-Quellen. Neue sieben Sätze sind statische Kandidaten, kein Lean/Lake im Container.

## Mathematische Herleitung (noch kein Kernel-Gesamtsatz)

Festes nichtleeres Wort π=x::ρ, p=b+2 tatsächliche Arität, q_j=p+j, t gewählter Sektoranker. Y_j=p3dStage, Y_0=0, L=p3cArityLimit. N=r249NormSq b (Word.depth π)>0 und C=N(p−1)/p>0. u_j=λ_j(Y_{j+1}−Y_j) mit λ_j=p3fUnitScale. E ist die globale Haar-Paarung. R=p3hPairRealize. Die Kanteneinheiten sind die vorhandenen r163EdgeUnit. Alle Formeln gelten unter den vorhandenen Koordinaten- und Einbettungsbedingungen; keine neue Randbedingung gewählt.

Aus p3d_projection_pinned_profile, r248C_liftFormula, r248Input und r248Constant folgt bis auf den für Kantendifferenzen irrelevanten Eichterm die Potentialformel N/p*(1−p^(−scan))+C/(q−1)*q^(−k) am ausgewählten Wort der Länge k. An der ersten aus dem Basisalphabet ausgeschlossenen Kindkante c≥p am Sektoranker ist der Kantendrop (Eltern minus Kind) C/q für c<q, sonst 0 (Auslassung). An der k-ten Kante eines festen reinen Basispfads ist er C(q^(−k)−p^(−k)), k≥1. Für L folgen die entsprechenden Grenzkoordinaten 0 bzw. −Cp^(−k) aus starker Energie-Konvergenz und stetiger Paarung. Diese Koordinatenformeln sind mathematische Ableitungen, noch keine neuen Kernelsätze.

Setze Z_n=e_(p+n)−e_(p+n+1). Dann E(Z_n,Y_j)=C/(p+n+1) genau für j=n+1, sonst 0. Für u_j hat E(Z_n,u_j) nur die beiden Beiträge Cλ_n/(p+n+1) und −Cλ_(n+1)/(p+n+1). Für X=R A, a_j=E(u_j,X) folgt mittels Dichte der dargestellten Partialsummen bzw. p3ax_pair_orthogonal_of_units:

E(Z_n,X)=C/(p+n+1)*(λ_n a_n−λ_(n+1) a_(n+1)).

Bei endlichem Kantenträger verschwinden diese Werte ab einem endlichen Index n0 (verschiedene Kindkanten; endliche Liste erlaubt eine endliche Schranke). Also ist λ_n a_n=c für n≥n0. Mit ℓ_j=E(u_j,L) gilt λ_jℓ_j=1 (p3j_limit_increment_coefficient, p3f_unit_scale_certificate). Somit a_j=cℓ_j auf dem Schwanz. p3h_pair_coefficient_ext und Masken liefern X=P_n0 X+c(L−Y_n0); p3j_limit_prefix_stage. Die endliche Prefixprojektion ist eine endliche Summe von u_j und damit von Y_j. X ist also eine endliche Kombination der Y_1,...,Y_n0 und L.

Auf dem reinen Basispfad verschwinden die Koordinaten von X ab K, da die Kanten verschieden sind. Die endliche Kombination liefert dort für k≥K eine Summe ∑_i d_i r_i^k=0 mit paarweise verschiedenen positiven rationalen Basen r_i aus {1/p,1/(p+1),...,1/(p+n0)}. Multiplikation der endlich vielen Gleichungen bei k=K,...,K+m−1 mit den Koeffizienten von ∏_{j≠i}(T−r_j) ergibt d_i r_i^K∏_{j≠i}(r_i−r_j)=0. Der Faktor ist eine nachweislich von null verschiedene rationale Zahl. Deshalb d_i=0, alle Stage-Koeffizienten und anschließend c=0. Ergebnis mathematisch: Jeder endlich kantengestützte realisierte X ist null. Keine klassische Projektorvollständigkeit oder unendliche Auswahl nötig. Konstruktive endliche Schranken und exakte Probeformeln müssen noch in Lean ausgebaut werden; der Rechencheck prüft nur endliche rationale Modelle.

B ist nach Hostbefund endlich getragen und nicht null (positive rechte Markierung). Daher wäre B nicht in R(V); ebenso ist der Schnitt der historischen markierten Ebene mit R(V) trivial, da beide Schalenvektoren endlich getragen sind. Diese Folgerung betrifft realisierte Pair-Vektoren; keine unqualifizierte Identifikation mit klassischem Abschluss. Kein Beweis über die Wirkung eines fortgesetzten H auf dem Pair-Raum: disjunkte Unterräume sind nicht notwendig orthogonal. Keine ontische Wurzel, keine Änderung von Ω, keine physikalische Deutung. G706/r185OmitRegion und p3_same_path_anchor_nested schließen M5. T19 bleibt eine gesonderte Vergleichspflicht für Variationsklassen und Randdaten.

## Transportkorrektur

Isom_J(V) ist unter Komposition ein Monoid. F_sigma Isom_J(V) ist die Klasse der Intertwiner von J nach J_sigma, nicht im Allgemeinen eine Halbgruppe bei festem sigma: F_sigma^2=I und I gehört nicht dazu, falls J_sigma≠J. Surjektivität liefert unitäre Isomorphismen; Komposition typgerechter Intertwiner liefert eine Kategorie bzw. bei Invertibilität eine Gruppoidstruktur. Keine neue Gruppe postuliert.

## Kandidaten

CarrierTail: Monotonie, unskalierter Träger, Probeagreement, Zweiprobeformel bei gegebener dünner Paarung, endlich gestützter Fixpunkt, Schwanzzerlegung bei gegebener Koeffizientengleichheit. Die konkreten Probe-Koeffizienten, Schranken für endliche Kantenlisten, Vandermonde-Elimination und der endgültige Trägersatz bleiben nächste Lean-Pflichten. Rev48 und 196/289 offen.
