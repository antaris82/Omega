# R244 – binär–q, relative Tiefe eins

## Hostbasis
R243 unverändert, SHA-256 des Eingangsarchivs bestätigt. Sieben interne Archivhashes, regenerierter Prüftext und ExpectedProfiles byteidentisch, Originalvalidator 61/61. R243C-Quellhash gegen separate SHA256SUMS bestätigt, vier zulässige Profile im separaten und kombinierten Log. Kombinierter C-Prüftext nicht geliefert, daher kein Bytevergleich desselben. Negativkontrollen teilweise Heartbeat-Abbruch, nicht als semantische Widerlegung gezählt. R243 und R243C isoliert hostgeprüft; keine Produktionsintegration. Senäre Gesamtordnung offen ohne Zielwert. R243C liefert Nichtkommutativität auf der konkreten Eigenmode und Ordnung drei auf der Winkelebene, nicht globale Periodizität.

## Gemeinsame Schnittstelle
`r244Index o b` = ⟨omegaStep TreeN.zero o TreeN.zero, TreeN.succ b⟩, q=b+3. `r244Lambda b` = h*(C*(q−2)) mit h=1/2, C=`r228QConstant b`=1/[2(q−1)]. Daher λ=(q−2)/[4(q−1)]. `r244Error o b` definiert den gepinnten Fehler Q_b W − λW − λ auf der binären Spur. Alle 21 neuen Sätze sind Prüfkandidaten (kein Lean/Lake hier). Keine parallele Stufen- oder Zahlkonstruktion.

- `r244_input_raw`, `r244_input`: die tatsächliche Eingabe ist h(1−2^(−scan w)). Der bereits bewiesene rohe q4-Eingang ist definitorisch unabhängig vom Aritätsfeld, weil `r241SectorInput` nur `.root` benutzt. Keine neue Ahnenmode notwendig.
- `r244_stage`, `r244_projection_pinned`: tatsächliche q-Projektion aus R241C/R242C.
- `r244_pure_pinned`, `r244_exterior_pinned`, `r244_error_pinned`: auf den rein binären Fortsetzungen ab dem tieferen Anker ist Q_b W = h(1−eps_j)+C·q^(−j)−C; außerhalb des Kegels 0. Der Fehler ist Q_b W − λ W − λ. Alle Formeln für jedes b.
- `r244_boundary_balance`: C+(λ+λ)=h. `r244_const_pos`, `r244_lambda_pos`, `r244_lambda_le_quarter`, `r244_lambda_factor_pos` liefern die benötigten Schranken; `r242_q_const_bounds` liefert C∈[0,1].

## Claudes verbleibende Aufgabe
Bitte hinter `R244_BinaryQ.lean` die q-parametrischen Fehlerdarstellungen und die MeanSquareNull-Abschätzung liefern. Benutze die bereits geprüften `r242_binary_mode_suffix`, `r242_binary_node_zero`, `r96E_node_out`, `r96E_word_last`, `r96E_depth_last`, `r243_weighted_bound`, `r243_diff_square`, `r243_neg_square`, `r243_real_square_ofQ`, `r243_depth_strip_one` etc. (private in verkettetem Prüftext verfügbar; spätere modulare Sichtbarkeit separat). Vermeide große Zahlzertifikate. Für j=depth s, e=eps_j:

- innerer Ast `appL s [r96D_c0b]`: `r244Error` = `TreeR.ofQ (-(r242HalfQ*(𝟙 + -r244Lambda b)*eps (K := QStar) (Word.depth s)) + r228QConstant b*omegaNoteDecay (TreeN.succ (TreeN.succ b)) (Word.depth s))`.
- äußerer Ast `appL s [c]`, c.idx ≠ zero: `r244Error` = `TreeR.ofQ (-(r244Lambda b*eps (K := QStar) (TreeN.succ (Word.depth s))))`.
- Konstanter Rest im inneren Ast h−C−2λ verschwindet wegen `r244_boundary_balance`. Die beiden Fehler ergeben sich algebraisch mit den tatsächlichen gepinnten Potentialen; kein gesetzter Winkelwert als Prämisse in den Schlussfolgerungen. Die schon vorhandene q4-Polynomidentität setzt C=λ voraus, für beliebiges q bitte C und λ getrennt lassen.
- G269 liefert q^(−j) ≤ eps_j. Für j≥k sind beide positiven Beiträge ≤ eps_k. Daher Fehlerquadrat ≤ eps_k, wie R243. Modulus k+2 wiederverwendbar (k+1 genügt mathematisch für Tiefe eins, aber keine unnötige Verschärfung).
- Ziel: `theorem r244C_meanSquareNull (o : OmegaNode TreeN.zero) (b : TreeN) : OmegaSelectedRealMeanSquareNull o (TreeN.succ TreeN.one) (r244Error o b)`.
- Anschließend `r244_angleMode_of_null o b (r244C_meanSquareNull o b)`, `r244_no_positive_period_of_mode` und `r244_noncommute_of_mode` entladen. Erst dann ist die gesamte Familie ohne Modehypothese klassifiziert hinsichtlich der Existenz dieser Eigenmode und der unendlichen Gesamtordnung. Keine vollständige Rangklassifikation.

## Arithmetische Brücke bereits als Kandidat
m=q−1; mλ=(q−2)/4. Damit m(4λ−2)=−q. `r244_trace_Q` und `r244_trace` heben die Spur in die vorhandene Einbettung von TreeZ. `r244_bezout` liefert (−1,−1), weil (−q)(−1)+(q−1)(−1)=1. m≥2 ist konstruktiv im Parameter `succ (succ b)` enthalten. `r244_lambda_factor_pos` liefert den Normalisierer aus R240. Keine allgemeine Bruchkürzung oder trigonometrische Theorie nötig. Bedingter Satz: jede der tatsächlichen Modegleichungen würde unendliche Ordnung auf dem gesamten Haar-Träger erzwingen. Die Modegleichung ist in R244 noch Hypothese bzw. wird auf MeanSquareNull reduziert.

## Prüfungen
R244_Exact.py: 4 aus den Lean-Quellen gelesene Polynomidentitäten, 30.660 exakte Wort-/Rückspurprüfungen (q=3..32, Tiefe 1..9), 3.000 ganzzahlige Spurrekursionsschritte. Endliche Modelltests, kein Kerneltest. Delta enthält 4 bereits hostgeprüfte R243C-Sätze und 21 neue R244-Sätze, insgesamt 25 Profile. 635 vorherige Profile nicht erneut ausgegeben. Keine produktive Änderung, kein Gesamtbuild. Senäre Gesamtordnung und allgemeine Rang-eins-Klassifikation ohne Zielwert offen. Keine physikalische Interpretation in diesem Forschungsstand.
