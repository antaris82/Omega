# R241 – Q-Stufenbrücke und exakte Schichtnormen (Übergabe an Claude)

## Hoststatus
R240 ZIP SHA-256 415a0c7f5068600a98fee94e6f6d5c9b9cda9a6147a12c4a530a1a36f4ab3bf3 bestätigt. Beide gelieferten Patches angewandt; R240_Checked.lean und ExpectedProfiles byteidentisch mit dem Host regeneriert; sieben SHA256SUMS und der originale Delta-Validator bestanden (39/39). 36 R240 und 3 R239C isoliert kernelgeprüft, nicht integriert. R241 enthält 13 neue Hilfssatzkandidaten, kein eigener Kerneltest. Keine produktive Änderung. Claude hat R228QFormTail bisher nicht begonnen; jetzt ausdrücklich sein nächster Angriff, nicht als laufender/erledigter Auftrag ausgeben.

## A. Parameter und Formschwanz (Claude)
`r228Q b = succ(succ(succ b))`, `omegaHaarStageForm (succ b)`, daher q4: b=TreeN.one, Stufenindex 2; q6: b=succ(succ TreeN.one), Stufenindex 4. Der R228-Formschwanz wird in beiden Fällen unskaliert bewiesen. Die spätere Senär-Projektion ist um 5/8 skaliert, nicht eine neue Reihe.

Setze t_n=2^(-n)/(4(q-1)). Die tatsächliche R228QTable ist ((q-2)t_n,(q-2)t_n,-2t_n,...,-2t_n). Quadratsumme S_n=2(q-2)^2 t_n²+4(q-2)t_n²=q(q-2)/(8(q-1)^2)*4^(-n). Für q4 S_n=1/9*4^(-n), q6 S_n=3/25*4^(-n). Mit 2^n reinen Binärwörtern, G449 WeightedPair_block_test/FiniteEnergyPair_block_test und EnergyRate_weight folgt die Schichtform

sq(L_n) = B_q*2^(-n)*(q^(-(n+1))+(q-1)/q), B_q=q(q-2)/(8(q-1)^2).

q4: B=1/9; q6: B=3/25. Dirichlet-Energie (ohne Zylinderanteil) pro Schicht q4 1/12*2^-n, q6 1/10*2^-n. Der Klammerterm ist <=1, weil n+1>=1. Orthogonalität über verschiedene Wortlängen (r96C_layer_cross + omegaHaarSeriesSpectral_vanish), daher bei i<=j die Formschranke 2 B_q*eps i: q4 2/9 eps i, q6 6/25 eps i, beide <= eps i. Exakte geschlossene Differenznorm, falls Orthogonalität übertragen: B_q*[2(q-1)/q*(2^-i-2^-j) + 2/(2q-1)*((2q)^-i-(2q)^-j)].

R241 liefert als Prüfkandidaten die generische Skalierung der tatsächlichen Tabelle, ihre Quadratsumme als eps(n)^2 mal die Nullschicht, konkrete q4/q6-Quadratsummen auf der erweiterten Amplitude (`r241_q4_amplitude_sq`, `r241_q6_amplitude_sq`), sowie `r241_q_layer_depth`, `_support`, `_coeff` als direkte Übertragung der R96C-Lemmata auf R228. Damit kann Claude ab der Formpaarung und Orthogonalität übernehmen, ohne diese Hilfslemmata erneut zu schreiben. Die neuen Hilfssätze sind NICHT kernelgeprüft. `r241_sectorStage_of_geometric` und `r241_sector_pinned_of_stage` bilden die generische Trace-/Pinning-Brücke (G551, R93). Noch kein R228QFormTail bewiesen.

## B. Lift und die beiden Projektionen (ChatGPT)
Für den binären Wurzelzeugen W auf d4=0: C=1/2. Für eta=W/4+W0/2 auf d6=00: der Zuwachs gegenüber dem Anker ist C(1-2^-m), C=1/16+1/4=5/16. m zählt die maximale reine binäre Anfangsfolge vor dem ersten Austritt (im tatsächlichen Lean-Wort ein Suffix, da neue Buchstaben vorne gespeichert sind). R228 ist auf C=1/2 normiert; somit ist die Skalierung für q6 2C=5/8. Nullschichtkonstante q4=1/6, q6 unskaliert=1/10, q6 skaliert=1/16. Skaliertes q6 B=3/64, Formschwanz <=3/32 eps i, Schicht-Dirichlet-Energie 5/128 eps n, Gesamt 5/64. Das stimmt mit lambda*E(eta)=(1/4)*(5/16) überein, beweist die Eigenmode allein aber nicht.

Für ein q-Wort der Länge N mit initialem Binärstück m gilt für den Kandidatenlift

H(w)=C(1-2^-m)+C/(q-1)*q^-N.

Endliche Blocksumme bis mindestens N ist bereits gleich H(w). Herleitung: c0=C/(q-1); alpha_j=C(q-2)/(2(q-1))*2^-j; beta_j=-C/(q-1)*2^-j. Summiere c0 + sum_{j<m} alpha_j (1-q^(-(N-j))) und, falls m<N, addiere beta_m (1-q^(-(N-m))). Die geometrischen Summen ergeben die angegebene Formel; kein Wert von lambda wird in die Schichtkonstruktion eingesetzt. Für m=N entfällt der Austrittsterm. Außerhalb des ausgewählten q-Sektors gilt die konstante Fortsetzung entlang des tatsächlichen Scans; insbesondere außerhalb des Ankerkegels ist der Wert c0. Die erste Trace-Differenz auf allen ausgewählten q-Wörtern ist exakt -C/(q-1)*q^-N, also ausreichend für p55C_stageTrace_of_geometricSquareBound. Zu formalisieren: q-parametrische Lift-Summe/word split, eventual konstante Trunkierung und Grenzübergang mit dem Formschwanz. Für q6 kann alternativ erst die Projektion von W und W0 einzeln über Linearität aufgebaut werden; keine zusätzliche Stufenfamilie nötig.

Rücktrace auf binären Wörtern der Länge n, e=2^-n. Für q4 target=(W+1)/6, Fehler im 0-Kegel -5/6 e+1/6*4^(-(n-1)), sonst -e/6, inkl. Wurzel. Für q6 target=(eta+1/4)/4, Fehler im 00-Kegel -15/16 e+1/16*6^(-(n-2)); im 01-Kegel und am Wort 0 -3/16 e; im 1-Kegel und an der Wurzel -e/16. Alle Fehlerbeträge <=e. Hieraus folgt nach Konstruktion der beiden tatsächlichen Rücktrace-Zielstufen und Nachweis ihrer gepinnten Skalierung über G575 die gesuchte Modegleichung. q4 nutzt einen Wurzelblock, q6 zwei Ahnenblöcke (R228_FiniteBlocks), keine neue Arithmetik. Die q4/q6-Eigenmode bleibt unbewiesen; der Formschwanz allein schließt sie nicht.

## C. Korrektur der Periodizitäts-Einordnung
Die Behauptung 'jede noch so kleine Abweichung von 1/4 ergibt unendliche Ordnung' gilt in einem hinreichend kleinen Intervall NUR für rationale Winkelwerte (und mit entsprechenden Bézout-Zeugen im internen Lean-Satz). Irrationale Einheitswurzelwinkel sind dicht: cos(2πr) für rationale r ist dicht im Cosinusbereich, auch in der Nähe von -1/2. Endliche Ausschnitte können eine Grenzhypothese stützen, nicht die exakte Ordnung drei nachweisen. Die allgemeine Ausnahme (2,6,2) gilt innerhalb der rationalen Modellformel; keine globale Periodizitätsaussage. Die Beweislast für Ordnung 3 ist besonders streng. Nichtperiodische und periodische Moden noch keine Zeitstruktur.

## D. Prüfstatus
R241_Exact.py: 42 Schichtwerte, 396 finite Schwanzsummen (je q 12 i mit j=i..21), 5.461 + 55.987 ausgewählte Wörter bis Tiefe 6 (Lift aus tatsächlich vorgegebenen Amplituden), 16.382 binäre Rücktrace-Prüfungen (Tiefe 0..12, beide q), 2 skalare Polynomidentitäten. Tests sind Modellprüfungen, keine Kernelbeweise. 13 neue öffentliche Kandidaten; ein Delta-Hostlauf, nur 13 Axiomprofile; 488 vorherige Profile nicht erneut abgefragt. Keine Lean/Lake-Installation in der Umgebung. Keine Produktivintegration, kein neuer T/V-Graph. Für die beiden Paare und die Ausnahme bleiben die exakten Modegleichungen offen.

Hostnachtrag: R241 13/13 nach Patches; R241C 14/14, q-Formschwanz für alle b geschlossen. Nicht produktiv integriert.
