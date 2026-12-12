# R246 – Matrix des binären Ahnenraums bei beliebiger relativer Tiefe

## Hostbasis

R245: beide Patches angewandt, Delta-Prüftext und Profile exakt reproduziert; sieben archivierte Hashes und Originalvalidator 49/49 bestanden. R245C: Quelle unverändert übernommen, 58 öffentliche Theoreme. Beide SHA256SUMS-Einträge mit den tatsächlichen Dateien (im Archiv unter abweichendem Namen Combined_Checked statt full.lean) verglichen, kombinierter Prüftext byteidentisch aus R245_Checked + Zeilenumbruch + Originalquelle + Zeilenumbruch + 58 Axiomabfragen rekonstruiert; 58/58 Profile im kombinierten Log zulässig. Kein produktiver Import. R245C private Abhängigkeiten aus R229/R245 bleiben bei Verkettung unverändert. Hoststatus und spätere Modularisierung getrennt.

## 1. Herleitung der Matrix ohne Rangannahme

P am binären Anker o, Q am ausgewählten binären Nachkommen d in relativer Tiefe k≥1, größere Arität q=b+3. Auf dem tatsächlichen benannten Haar-Träger G546. Der Pfad v_0=o,…,v_k=d ist chronologisch geschrieben. Für i<k sei U_i die bei v_i rebasierte kanonische binäre Wurzelmode (Amplitude +1 für Kind 0, −1 für Kind 1); σ_i ist die Amplitude in Richtung v_{i+1}. Im Folgenden a_i=σ_i·2^{−(k−i)}. Orientiert man jede Mode in Richtung d positiv, entfallen die σ_i; dies ist eine Basiswahl, keine neue ausgezeichnete globale Orientierung.

Aus G420/r242BinaryMode folgt für ein beliebiges Fortsetzungswort w mit anfänglicher binärer Länge m(w):

  U_i(d w)−U_i(d)=a_i(1−2^{−m(w)}).

Begründung: vor Pinning lautet die Mode auf diesem Weg σ_i(1−2^{−(k−i+m)}), am Anker σ_i(1−2^{−(k−i)}). Subtraktion ergibt die Formel. Dies gilt auch nach dem ersten Austrittsbuchstaben. Die q-Liftformel von R242C liefert für den normierten Eingang ½(1−2^{−m}) die Stufe H_d(w)=½(1−2^{−m})+C_q q^{−|w|}, C_q=1/(2(q−1)), außen konstant C_q. Sei Z_d das gepinnte Bild dieser tatsächlichen Stufe in G546 (r246Profile). Aus der Linearität und der Spurauswertung folgt Q U_i=2a_i Z_d. Die Energie der Stufe ist wurzelunabhängig, denn r228QStage benutzt für den zugrunde liegenden Formwert nur b und dieselbe Cauchy-Folge r228QMC. R244C und G569 liefern E(Z_d,Z_d)=λ_{q,1}=(q−2)/(4(q−1)). Kein zusätzlicher unendlicher Grenzprozess erforderlich.

P-fixierte U_i,U_j erfüllen E(U_i,PQP U_j)=E(Q U_i,Q U_j), daher ist die tatsächliche gepaarte Kompressionsmatrix

  B_ij = 4 λ_{q,1} a_i a_j = (q−2)/(q−1) a_i a_j.

Die U_i haben Energie 1 (G549 rebasing, R230). Für i<j ist die binäre Spur von U_i im Kegel v_j konstant bis auf den Rest −a·2^{−n}; über r242_reminimize_of_offset_eventual wird die binäre Projektion an v_j von U_i null. Da U_j von ihr fixiert wird, folgt E(U_i,U_j)=0. Somit sind dies orthonormale Koordinaten. Das beweist die Matrix des auf den endlichen Ahnenraum nochmals orthogonal komprimierten Operators, unabhängig von der noch zu formalisierenden Invarianz des Ahnenraums unter A=PQP selbst.

Der endliche Operator B=(q−2)/(q−1) aa^T hat für k≥1 Rang eins, denn a≠0. B a=λ a mit λ=(q−2)/(q−1)·Σ a_i²=(q−2)/(3(q−1))·(1−4^{−k}), Bx=0 für a^Tx=0. Der normalisierte Rang-eins-Projektor aa^T/(a^Ta) ist q-unabhängig, hängt jedoch von k und den Pfadkoordinaten ab. Bei k=2, q=6, Nullpfad: B=[[1/20,1/10],[1/10,1/5]], a=(1/4,1/2), λ=1/4, Gegenrichtung (2,−1) im Kern. Beim Pfad (1,0) ändern sich die beiden Nebendiagonalen im kanonisch orientierten Rahmen; das Spektrum bleibt gleich. Die Matrix ist nicht diagonal in der einzelnen Ahnenmodenbasis für k>1.

## 2. Lean-Schnittstelle

`R246_AncestorMatrix.lean` enthält 21 öffentliche Satzkandidaten. Keine Standardzahlträger oder mathlib, keine eigenen Axiome. Reale Quellsignaturen geprüft, kein Lean/Lake verfügbar. `R246BinaryWord` verwendet Word (Child two), mit jüngsten Buchstaben vorne. `r246Anchor t c s b` hat als Wurzel omegaSelectedWordNode zero t (appL s [c]); c ist der chronologisch erste Buchstabe, s der restliche Pfad. `r246Coeff c s` ist der SIGNIERTE Faktor a_i, `r246Scale c s` sein Doppeltes. `r246Ancestor p t` ist die am Eichanker p dargestellte Wurzelmode bei t. Keine geometrische Translation wird durch Rebase ersetzt.

- `r246_scan_append`, `r246_first_path`, `r246_mode_path`, `r246_ancestor_input`: beliebiger nichtleerer ausgewählter binärer Pfad, auch nichtbinäre Fortsetzungen. Keine Annahme der Nullpfad-Symmetrie.
- `r246_project_ancestor`: tatsächliche Q-Projektion ist die skalierte gemeinsame Stufe, via R242C und r242_q_projection_scaled. `r246_profile_energy`: exakte Norm dieser Stufe, via R244C/G569 und Formwert-Wurzelunabhängigkeit.
- `r246_ancestor_unit`, `r246_ancestor_fixed`, `r246_ancestor_descendant_zero`, `r246_ancestor_orthogonal`: Norm, P-Fixierung bei nachgewiesener Ankerinklusion, Projektion auf einen echten binären Nachkommen null, Orthogonalität. Die letzte Beweiskette benutzt die abfallende Spur und R242, nicht eine neue Vollständigkeitsannahme.
- `r246_ancestor_matrix_entry`: für zwei echte Ahnen, mit expliziten Pfadzeugen zu demselben d und Inklusionsbelegen ihrer binären Stufen in P, die konkrete Eintragsgleichung E(U_i,A U_j)=ofQ(2a_i)·(ofQ(2a_j)·ofQ λ_{q,1}). Diese Belege sind kombinatorisch, keine Spektralannahmen. Noch kein eigener endlicher Matrixträger und kein pauschaler Rank-Begriff in Lean; die Eintragsform ist der konkrete Schnittstellenbeweis.
- `r246_depth_one_compression_difference`: die von Claude genannte Differenz A_b−A_d=(λ_b−λ_d)E_λ aus R245C als eigener Kandidat.

## 3. Auftrag an Claude: Blockwirkung und Dichtheit

Bitte zunächst die R246-Kandidaten hostprüfen. Anschließend beliebige binäre Haar-Blöcke relativ zum ausgewählten Pfad klassifizieren (tatsächliche Wortzerlegung mit umgekehrter Listendarstellung): (i) Wurzel des Blocks am oder unter d: P- und Q-fixiert via r228_block_fixed_in_ancestor; (ii) außerhalb dieses Kegels und nicht echter Vorfahr von d: disjunkte ausgewählte Kanten, Q-Projektion null (G558); (iii) echter Vorfahr von d: Block ist skalare Wurzelmode am jeweiligen Ahnen, r228_block_reanchor plus r228_binary_root_scale oder deren rebasierte Fassung. Keine Verwechslung von Wurzel eines Blocks und einem Blatt. P-Fixierung durch bestehende Ankerordnung beweisen; r246_ancestor_matrix_entry braucht nur diese und die tatsächliche Gleichheit der Endknoten. Orthogonalität der nicht-Ahnenblöcke zum Ahnenraum muss mit den tatsächlichen Paarungsgesetzen nachgewiesen werden; bei verschachtelten Blockwurzeln r246_ancestor_descendant_zero/r246_ancestor_orthogonal nutzen, bei disjunkten Kegeln G558.

Ziel: für jeden Ahnen U_j die tatsächliche A-Wirkung als endliche Summe Σ_i B_ij U_i identifizieren, indem das Residuum P-fixiert und zu allen balancierten binären Blöcken orthogonal ist. Bei (i) nutzt man A X=X und Selbstadjungiertheit, bei (ii) A X=0, bei (iii) r246_ancestor_matrix_entry und die orthonormalen Ahnen. R245C_zero_of_block_orth schließt den Residuumbeweis. Dann erst aus der endlichen Summe das Eigenpaar, die k−1 Kernrichtungen, die vollständige Blockklassifikation und über r228_anglePoly_of_finite das globale kubische Polynom gewinnen. Kein vorausgesetzter Rang. Generalisiere R245C-Projektoralgebra danach. Die Liste der k echten Ahnen kann direkt aus dem Wort abgebaut werden (kein standard Fin). Die volle senäre Gesamtordnung bleibt bis zum Beweis der globalen Klassifikation und entsprechender Endmoden offen, ohne vorgegebenen Zielwert. Keine Aussage über p>2 aus dieser binären Matrix.

## 4. Selbstprüfungen

R246_Exact.py: 87.978 exakt berechnete vorzeichenbehaftete Wortprofile, 30 Schichtenergien und explizite geometrische Reste aus den tatsächlichen q-Profilen, 9 unabhängig eliminierte endliche Dirichlet-Grammatrizen bei gemischten Pfaden, exakte senäre Matrix und Gegenprobe zum Weglassen der Vorzeichen. 3 skalare Lean-Satzidentitäten separat aus Quelltext symbolisch geprüft. Endliche Dirichlet-Matrizen sind nicht gleich der unendlichen Matrix und kein Grenzwertbeweis. Der Beweisweg für die globale Invarianz ist noch nicht in Lean umgesetzt. Keine Interpretation über physikalische Zeit.

Hostlauf: `bash PHASE_II/RESEARCH_R246_ANCESTOR_MATRIX/host_check_R246.sh /tmp/r246_delta` – 79 Profile (58 bereits hostgeprüfte R245C und 21 neue R246). 709 frühere Profile werden nicht erneut ausgegeben. Keine Produktionsintegration, kein neuer Kernelgraph. Negativkontrolle: r246_ancestor_input ohne Vorzeichen (Pfad beginnt Kind 1), oder r246_ancestor_matrix_entry mit λ_{q,1} ohne beide Skalenfaktoren. Ein fehlgeschlagener Beweis ist kein allgemeines Gegenmodell, Ressourcenabbruch kein semantischer Test.
