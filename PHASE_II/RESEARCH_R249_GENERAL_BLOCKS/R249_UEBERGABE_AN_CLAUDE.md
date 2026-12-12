# R249 – allgemeine Blockpaarung und Ahneninvarianz

Basis R248 (beide Hostpatches angewandt), R248C unverändert übernommen. R248: 87 Profile; R248C: 77 Profile (56 beide erlaubten Axiome, 14 nur Quot.sound, 7 axiomfrei). Kombinierter C-Prüftext und Quelle mit Hostarchiv abgeglichen. Keine Produktionsintegration.

## Mathematische Schnittstelle
p=b+2, q=d+2, b≤d. Nichtleerer ausgewählter p-Pfad π vom kleineren Sektoranker zum größeren. Alle Aussagen betreffen den benannten Haar-Energieträger G546, keine neue Vervollständigung.

- Balancierte Blöcke: E(A,B)=(p−1)/p Σ A_j B_j; verschiedene Blockwurzeln sind orthogonal. G449/G457/G543 liefern die Paarung durch Polarisation der endlichen Energie.
- V_c(c)=1, V_c(j≠c)=−1/(p−1): balanciert, E(V_c,V_c)=1, E(A,V_c)=A_c.
- Für einen echten Vorfahren w und Restpfad s nach der durchlaufenen Kindrichtung c: Q B_w(A)=t Z, t=A_c p^(−|s|). Z ist R248C-Profil mit Eingangsnormierung 1/p. e=E(Z)=(p−1)(q−p)/(p²(q−1)).
- η([])=0, η(c::π)=p⁻¹η(π)+V_c am Knoten π (Listenrichtung beachten). Norm Λ=Σ_{j=0}^{k−1}p^(−2j). Diese η ist p-mal der in R248 skizzierten η.
- E(B_w(A),η)=t bei echten Vorfahren, sonst 0. Q fixiert die Blöcke am/unter dem tieferen Anker, annulliert disjunkte Blöcke. Daraus und aus der Blockdichte folgt PZ=eη. Kompressionswirkung auf den Ahnenblock: PQP B_w(A)=e t η.
- λ=eΛ; (p²−1)Λ=p²(1−p^(−2k)). Mathematisch folgt λ=(q−p)/((p+1)(q−1))·(1−p^(−2k)). Die separate Gleichheit der rationalen Ausdrücke ist noch nicht Lean-formalisiert.
- Globaler kubischer Kandidat A(A−I)(A−λI)=0, A=PQP. p=q ist ausdrücklich zugelassen: e=λ=0; kein nichttrivialer mittlerer Eigenwert. Für p<q ist η≠0 und λ>0 mathematisch.

## Neue Kandidaten (52 Theoreme)
- R249_BlockPairing.lean (14): r249_block_pair_same, r249_block_pair_distinct, r249_eval_pair, r249_eval_unit, r249_eval_fixed.
- R249_BlockDensity.lean (2): r249_zero_of_block_orth, r249_trichotomy.
- R249_AncestorMatrix.lean (11): r249_Q_ancestor, r249_profile_ancestor_pair, r249_ancestor_matrix_entry, r249_block_below_fixed, r249_block_disjoint_zero.
- R249_AncestorInvariance.lean (14): r249_eta_pair_anc, r249_eta_pair_off, r249_profile_projection, r249_ancestor_action.
- R249_AncestorSpectrum.lean (11): r249_eta_norm, r249_eta_nonzero, r249_eta_angleMode, r249_norm_closed, r249_annihilating_polynomial.

## Hostlauf
`bash PHASE_II/RESEARCH_R249_GENERAL_BLOCKS/host_check_R249.sh /tmp/r249_delta`
129 Axiomprofile (77 R248C + 52 R249), 978 frühere Profile nicht wieder ausgegeben. Kein eigener Lean-Lauf. Abbreviations- und Polarisationstaktiken besonders prüfen. Nur propext, Quot.sound zulässig. Export privater Hilfen bei späterer Modularisierung erforderlich; hier Verkettung wie bisher.

## Folgeauftrag nach grünem Lauf
1. Positivität, obere Schranke und Normierung für p<q aus der tatsächlichen rationalen Arithmetik herleiten; geschlossene λ-Form als Satz. p=q separat (verschwindendes Mittel).
2. R247/R247C-Projektoralgebra für λ und Λ wiederverwenden; mittleren Projektor E_mid X=Λ⁻¹ E(X,η)η über Blockwirkung/Dichte beweisen. Endprojektoren nichtnull und q-unabhängig bei festem p/Pfad und q>p. Keine q-Unabhängigkeit des mittleren Projektors über den entarteten Fall p=q behaupten.
3. Periodenarithmetik und Gruppenisomorphismen noch offen. Nicht aus dem kubischen Polynom allein Rang eins folgern. Für alle gekreuzten Paare ist außerdem die geometrische Reduktion auf die hier betrachtete Pfadkonstellation zu prüfen.

## Gegenprüfungen
R249_Exact.py: 24603 balancierte Auswertungsfälle, 2184 Norm-/Eigenwertfälle, vier unabhängige endliche volle Kompressionsmatrizen (darunter p=q mit Ahnenrang 0). Endliche Eigenwerte sind nicht die unendlichen Grenzwerte. Neue Lean-Negativproben am Host empfohlen: falsches Vorzeichen in r249_eval_pair; Orthogonalität bei identischen Blockwurzeln behaupten; λ>0 auch bei p=q; falsche Normrekursion. Keine Host-Negativprobe hier ausgeführt.
