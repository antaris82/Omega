# CNNA Phase 3.0018 — Reelle ungerade Schranke und bedingungsfreie Entladung

## Status und Bestandskorrektur

3.0016: 57 öffentliche Deklarationen produktiv integriert (3.0017 Hostlauf).
3.0017: 75 öffentliche Deklarationen nach Patch isoliert kernelgeprüft, in 3.0018 zur Lake-Integration registriert. Insbesondere rationale Kernexistenz, Zweierpivot, J-Rechteckidentitäten und Schichtzerlegung sind nun bestätigt. 3.0018: 35 neue Kandidaten, kein lokaler Lean-/Lake-Lauf.

Die Wurzelmodule `ConsolidatedR82.SqrtOnTreeR`, `ConsolidatedR84.SqrtTotal`, `ConsolidatedR85.HaarEnergyNorm`, `ConsolidatedR87.MetricComplexRoot` liegen im aktuellen hostbestätigten DEFAULT-Bestand. Frühere Integrations-pending-Angaben in den Moduldatensätzen wurden korrigiert, historische Metadaten bleiben erhalten. `r84C_sqrtR_square`, `r85D_energyNorm_square`, `r87C_upper_root`, `r87C_lower_root` sind im tatsächlichen Kernelgraphen vorhanden. Die letzten beiden verlangen die jeweilige Vorzeichenbedingung auf dem Imaginärteil; daraus wird keine totale komplexe Hauptwurzel behauptet. `r87C_idNegSub` wird im neuen Fehlerlemma wiederverwendet.

## Mathematischer Beweis (Kandidaten in Lean)

Sei A die übliche Zeile-Spalte-Matrix A_ij = E(e_i,T e_j) auf einem ungeraden, duplikatfreien Präfix I der Länge r. t_ij = A_ji². Wegen Schiefheit ist A schief; wegen Bessel und Kontraktivität von T ist A kontraktiv. Keine Parseval-Annahme.

Für η = eps l gibt es aus p3q_skew_matrix_rat_approx eine rationale schiefe B mit RClose(A_ij,ofQ B_ij,η), und aus p3q_odd_prefix_rational_kernel einen rationalen w mit Bw=0 und mindestens einem Nichtnulleintrag im Träger. s=Σ w_i² >0 folgt aus LocalStar.sumL_pos und LocalStar.mul_self_nonneg. Setze α=r84C_sqrtR(ofQ(inv s)), v_i=α ofQ(w_i). Aus dem produktiven Quadratwurzelgesetz folgt α²=ofQ(inv s), damit Σ v_i²=1 und Bv=0. Keine reelle Division, keine Auswahl aus einer unendlichen Familie. Der Fall w=0 wird nicht normiert.

Für C=A−B liefert r67C_sq_le_of_abs_le aus RClose die Schranke C_ij²≤η². Der vorhandene p3q_matrix_action_bound gibt ||Av||²=||Cv||²≤r²η². Für P=Id−vvᵀ gilt Σ_i ||P e_i||²=r−1, und zeilenweise Σ_j (A_ij−v_j(Av)_i)²+(Av)_i²=Σ_j A_ij². Also ||AP||_F²+||Av||²=||A||_F². Kontraktivität liefert ||AP||_F²≤r−1. Folglich H_rr≤r−1+r²η². `p3r_precision` wählt l so, dass η<eps k/(r²+1), also r²η²≤eps k. `TreeR.le_of_forall_le_add_eps` liefert H_rr≤r−1. Die gesamte Beweiskette ist als Kandidat bis `p3r_odd_bound` formuliert. `p3r_score_optimal` und `p3r_score_equal_even_cut` entladen p3qOddBound über diesen Satz. Unbedingt bedeutet hier: keine zusätzliche OddBound-Annahme; Schiefheit und Kontraktivität bleiben explizit.

Die ungerade Dimension ist wesentlich (Hostkontrolle K1 3.0017). r=1 ergibt Schranke 0; r=0 liegt außerhalb der ungeraden Behauptung. Das Matrixkonventionslemma p3r_transfer_matrix und der Summenwechsel p3r_frobenius_rectangle trennen T_ij von A_ij; keine Symmetrie für die Summenvertauschung selbst benötigt.

## Unendliche Fortsetzung: konstruktive Anschlussidee, noch nicht Lean

Für d_i>0 mit explizitem Summenschwanz B_n=Σ_{i≥n} d_i und S=Σ_i d_i (aus der Inkrement-Teleskopie) gilt für jedes kontraktive T mit 0≤t_ij≤1:

0≤Q_m(T)−Q_n(T)≤S B_n für m≥n, da die neu hinzukommenden Terme in den beiden Streifen i≥n oder j≥n liegen und der Faktor 1/2 die doppelte Überdeckung kompensiert. Damit erhalten die Score-Präfixe einen expliziten Cauchy-Modulus aus dem bereits hergeleiteten Inkrement-Tail. Dies vermeidet einen unbegründeten Rückgriff auf allgemeine monotone reelle Vollständigkeit. Der Grenzvergleich folgt über Ordnungsstetigkeit. Für die Gleichheitsrigidität muss ein positiver Verlust an einem festen geraden Schnitt unabhängig von der äußeren Trunkierung nach unten abgeschätzt werden; für m>r ist der zugehörige Gap d_(r−1)−d_r konstant. Diese Anschlussbeweise sind mathematisch, nicht neue Kernelsätze.

## Grenzen

Die Wahl eines quadratischen Operatortransfers als Optimierungsproblem ist weiterhin nicht aus den Potentialvariationen hergeleitet. Das Maß ist vorzeichenblind; die gerichtete Response-Antisymmetrisierung trägt die Orientierung. Die Verlustidentität bilanziert komprimierte Größen; p3pEnergyCommutator ist eine Komposition, kein eigener Response-Ausdruck. Rev48 und 196/289 historische Reviewpflichten bleiben offen. Die neuen Quellen enthalten keine neuen Axiome, kein mathlib, keine Standardzahlträger. Das ist eine statische Quellprüfung, kein Kernel-Axiomaudit.
