# CNNA / LocalStar R60 — paralleler mathematischer Angriff und Fadenfronten

**Datum:** 22.11.2026. **Basis:** unveränderter produktiver R59-Quellstand (R58 extern kernelgeprüft). **Neue Lean-Kerneltests hier:** keine; `lean`/`lake` nicht installiert. Die Dateien unter `CANDIDATES/` sind **nicht** im Lake-Importgraphen; `#print axioms` darin sind bislang **nicht ausgeführt**. **Exportbasis:** R59_ENVIRONMENT_EXPORT.zip, vom Nutzer hosterzeugt; elf Manifesthashes separat verifiziert. **Freigabe:** `NOT_READY`.

## 1. Leitfrage: Was ist ein Fadenende?

Das verlinkte Originalskript von Thomas Piecha, *Einführung in die Logik*, Tübingen WS 2015/16, unterscheidet in **Definition 2.3, Seite 15**, den rekursiven **Strukturbaum einer Formel** und in **Definition 5.2, Seite 47**, den **Ableitungsbaum**. Der erste zerlegt syntaktische Formeln in unmittelbare Teilformeln, der zweite stellt Schlussregeln mit Voraussetzungen und Konklusion dar. Das CNNA-Abhängigkeitsnetz ist eher einem Ableitungsbaum ähnlich. Es ist jedoch typischerweise ein **DAG**: dieselbe Voraussetzung kann vielen Beweisen dienen; jedes mehrfach dargestellte Vorkommen muss dieselbe Deklarationsidentität behalten. Ein Baum ist seine *Auffaltung*, nicht die intrinsische Architektur.

**Definition des organisatorischen Modells (Vorschlag, keine Lean-Definition):** Ein versionierter Forschungsfaden `F` ist ein redaktionell bestätigter Anker-/Satzteilgraph eines nach Deklarationsidentität und Typ-/Beweiskanten strukturierten Projekt-DAG. Seine ältere Themenbezeichnung ist Metadatum, kein Gleichheitsaxiom. `F` darf Äste, Verschmelzungen und mehrere aktuelle Enden haben. Die Identität `F` wird nicht wegen einer neuen mathematischen Fragestellung aufgegeben; neue Fäden entstehen erst, wenn eine fachlich eigenständige Entwicklungslinie redaktionell identifiziert wird. Historische Einschränkungen und Supersessions bleiben versioniert, sodass „Verlängern“ keine ungeprüfte Monotonie aller früheren Aussagen meint.

Zwei Begriffe **strikt trennen**:

* **Graphische Front:** Maximale Knoten der derzeit zugeordneten Mitgliedermenge unter dem transitive-Beweisverwendungsgraph (V); zur diagnostischen Gegenprobe ebenso unter T∪V. Ein maximaler Knoten darf von keinem weiteren Mitglied transitiv benutzt werden. Es können viele Maxima existieren.
* **Fachliche Front:** Von Reviewern als mathematisch relevante End-/Brückensätze und offene Beweispflichten ausgewählte Ziele mit dokumentiertem Umfang, Prämissen, Nichtvakuität und Kanonizität. Diese Front folgt nicht allein aus Grad, Aktualität oder Dateinamen.

**Hauptfaden:** Ein Bündel redaktionell kuratierter Entwicklungslinien, dessen Träger eine Überlappungsvereinigung der Teilgraphen ist. Ein Hauptfaden ist keine mathematisch neue Wurzel und muss keine Partition erzeugen. `H-HILBERT-R60` ist vorläufige Anzeige-/Reviewgruppe über `T07,T27,T30,T34,T66` mit `T31,T32` als benachbarten Schnittstellen, **kein 71. freigegebener Faden**. Gleichnamige Träger benötigen beweisbare Abbildungen; T-Kanten allein zeigen nur gemeinsame Typen.

**Exactness:** `recompute_frontier.py` verarbeitet den unveränderten R59-Rohgraphen. Bei 26.231 Graphknoten, 260.499 T- und 544.507 V-**Datensätzen** und 187.023 verschiedenen externen Referenzpaaren ist der **induzierte Projekt-T/V-Graph** azyklisch. Externe Lean-/Kernreferenzen werden nicht als fehlende Projektknoten interpretiert. Die 70 alten Registerfäden haben 1.481 historische Modulmitgliedschaften. Daraus ergeben sich 6.760 *provisorische* Frontier-Einträge; keiner ist automatisch ein freigegebener Endsatz. Die 661 nicht zugeordneten Module werden durch den Frontier-Rechner **nicht** stillschweigend zugewiesen. Das Ergebnis ist ein Reviewer-Index, keine vollendete Erzählung.

**Konkreter Fadenbruch:** G396 (`omegaRealTailTight_add`), G553 (`omegaRealExterior_sum_scale`) und R58 (`r56_haarNamed_complete_of_choice`, `r57C_starOmega_G173_offdiag`) haben gegenwärtig keine Mitgliedschaft in den 70 Alt-Registern. G548 `omegaHaarCompletion_complete_of_named` ist dagegen T27/T33/T66, G550 `omegaHaarCompletion_pair` T34 und G745 `r27HaarRepresentable_iff_tail_of_choice` T23/T26 zugeordnet. Diese Diskrepanz ist ein **redaktionelles Fortsetzungsproblem**, kein Nachweis von fehlenden Beweiskanten. R58 `r56_haarNamed_complete_of_choice` verwendet G745s `r27HaarRepresentable_iff_tail_of_choice` transitiv über `r56_haarImage_strongClosed_of_choice`, jedoch **nicht** G548s `omegaHaarCompletion_complete_of_named` als V-Abhängigkeit. R58 G173 nutzt dagegen `r56_actualOmegaStar_offdiag` direkt. Das sind unabhängig aus `graph.tsv` geprüfte Beispiele.

## 2. Parallelangriff A — tail-tight Skalarabschluss

**HYPOTHESE:** `OmegaRealTailTight U → OmegaRealTailTight (omegaRealScale r U)` für jedes `r : TreeR QStar`, ohne `ChoiceNN`, `SequenceLifting` und allgemeine reelle Inverse.

**EVIDENZ:** `Rootless_Global.G396RealExteriorAlgebra:8` Definition; `:83 omegaRealTailTight_add`, `:106 omegaRealTailTight_neg`. `Rootless_Global.G553HaarCompletionRealScaling:17 omegaHaarNamedScalarBound_le`, `:28 omegaRealExterior_sum_scale`, `:40 omegaHaarNamedScaleIndex`, `:43 omegaHaarNamedScaleCut_tail`.

**MATHEMATISCHE ABLEITUNG:** Wähle für das feste `r` einen `CSeq`-Repräsentanten `c`. Es existiert im Projekt ein expliziter rationaler Majorant `C ≥ r²`. Für jede Zielpräzision `eps(k)` liefert `omegaCylinderTraceModulus C k` eine Quellpräzision `eps(j)` mit `C eps(j) ≤ eps(k)` (via `epsq_le_eps`). Eine endliche Outside-Cut-Liste für `U` mit Schwelle `eps(j)` ist durch TailTight gegeben. Die G553-Skalierungsformel und Nichtnegativität der Quadratsummen machen diese Cut-Liste zu einem Zeugen für `rU`. Dass der Beweis einen benannten Repräsentanten *eines festen* `r` durch Quotienteninduktion einführt, ist keine Wahl einer unendlichen Folge. **Auswahlfreie mathematische Ableitung für den existierenden TreeR-Konstruktionstyp plausibel geschlossen**; tatsächliche Lean-Syntax/Taktikübergänge bleiben zu prüfen.

**LEAN-STATUS:** `CANDIDATES/TailTightScale.lean` ungebaut. Der dortige Beweis ist ein Hostprüfkandidat, kein kernelbestätigter Satz.

**FOLGE:** G396 liefert additive Gruppe für TailTight; mit Skalarabschluss sollte dieser Bereich ein `TreeR QStar`-Untermodul auf dem Funktionsträger werden. Für eine definierte `Module`-Instanz müssen Null, alle Gesetze und projektinterne Typklassen getrennt nachgewiesen werden; keine neue `mathlib`-Instanz importieren.

## 3. Parallelangriff B — Cauchy–Schwarz ohne Inverse

**HYPOTHESE:** Für `A,B : OmegaHaarNamedEnergyCompletion p` gilt

`pair p A B * pair p A B ≤ pair p A A * pair p B B`.

**EVIDENZ:** `G550:37 omegaHaarCompletion_pair`, `:41 omegaHaarCompletion_pair_converges`, `:79 omegaHaarCompletion_pair_self`; `G554:19 omegaHaarCompletion_pair_scale_right`; `G557:84 omegaHaarCompletion_pair_definite` (Zeile bei Integration prüfen); G566 Parallelogramm.

**MATHEMATISCHER BEWEIS, endlich:** Für jede endliche Indexliste mit `x_i,y_i` gilt über einem kommutativen Ring

`(Σx_i²)(Σy_i²) − (Σx_iy_i)² = Σ_{i<j}(x_iy_j−x_jy_i)²`.

Dies folgt durch Ausmultiplizieren der Diagonalterme (die sich aufheben) und paarweises Zusammenfassen der `(i,j),(j,i)`-Terme. Alle Summanden rechts sind im vorhandenen geordneten TreeR-Träger ≥0. **Weder Division noch Wurzel noch Fallunterscheidung nach positiver Norm** sind erforderlich. Die Identität gilt auch bei wiederholten Listenpositionen (anders als die primitive Kantenenergie, für die `NodupL` erforderlich sein kann).

**GRENZÜBERGANG:** G550 liefert für beide Selbstenergien und die gemischte Summe konkrete `TreeR.ConvergesTo`. Es genügt ein Quelllemma, dass Multiplikation konvergenter Folgen konvergiert, und ein Ordnungsabschlusslemma (Grenzwerte von `a_n≤b_n` erfüllen `a≤b`). Beide sind bereits im Bestand vorhanden: `TreeR.converges_mul` (genutzt etwa in `G0j33:49`) und `omegaConverges_le_of_pointwise` (`Rootless_Global.G0j33LimitGradientEnergyBound:22`). Damit ist der **Grenzübergang als separates Lean-Kandidatenlemma** in `CANDIDATES/HaarCauchySchwarzTransfer.lean` formuliert; sein expliziter endlicher Cauchy–Schwarz-Parameter bleibt als wirklich offene Beweispflicht erhalten. **Noch keine neue Kernel-Formalisierung.**

**OFFENE PFLICHT:** Endliche Lagrange-Identität auf `SComplex.sumRL` ohne Einführung klassischer `Fin`-Indizes, Ordnungsabschluss und Quell-`TreeR`-Leibniz/Grenz-Lemmas. `test_finite_identities.py` prüft 121 exakte Stichproben; diese Tests sind **kein** Allquantorbeweis.

## 4. Parallelangriff C — Norm/Complete/Isometrie

`Rootless_Global.G747UnrestrictedRealGradientIntegration:45 r28GradientIntegral_energyOn` beweist **für jede endliche Kantenliste** die Gleichheit der Energie der Gradientenintegration mit der Quadratsumme des gegebenen Kantenfelds. `:65 r28SquareBound`, `:82 r28PinnedIntegral`, `:98 r28PinnedIntegral_inverse`, `:104 r28PinnedGradient_existsUnique` etablieren den gepinnten beschränkten Energieträger ohne Auswahl. Damit ist die **endliche Energie-Isometrie** bewiesen. Ein globaler **reellwertiger** Normbegriff folgt daraus allein nicht.

G745 `:121 r27TailTight_iff_exhaustion_cauchy` trennt Tail-tight von bloßer Bound; ein `TreeR.RCauchy`-Prädikat liefert noch keinen `TreeR`-Grenzwert. G550 `:15 omegaHaarCompletion_exhaustion_converges` liefert dagegen für benannte Haar-Klassen einen konstruierten Energiewert. R58 `r56_haarNamed_complete_of_choice` verlangt explizit `TreeR.ChoiceNN` und `μ`, während G548 `omegaHaarCompletion_complete_of_named` eine benannte Vertreterfolge und `μ` verlangt. Diese beiden Beweise nicht zu einem bedingungslosen Satz verschmelzen.

Unter `ChoiceNN` identifiziert G745 `:135 r27HaarRepresentable_iff_tail_of_choice` das Bild des Haar-Pinnings mit Tail-tight gepinnten Trägern, **nicht** das image ohne Zusatzannahmen als neue globale Komplettierung. Die Injektion ist vorhanden; eine effektive inverse Datenfunktion aus einer `Prop`-Existenz nicht automatisch extrahierbar.

**Gegenbeispielschema Knoten-ℓ² ↔ Energie:** Ein Sprungpotential über einer primitiven Cut-Kante hat Energie an einer einzigen Kante. Trägt eine der beiden Komponenten unendlich viele Knoten mit konstantem Nichtnullwert, divergiert die Knotenquadratsumme. Die Unendlichkeit der betreffenden Komponente muss als Ω-Satz gesichert sein, bevor daraus ein projektinterner Gegenbeweis gemacht wird. Dies begrenzt globale Poincaré-/Hardy-Behauptungen ohne Zusatzbedingungen.

**Forschungsstatus:** Norm- und Cauchy-Begriffsidentifikation noch offen; keine „Hilbert“-/unbeschränkte Komplettheitsbehauptung.

## 5. Parallelangriff D — effektives Response-Dreieck

G173-R58 `ConsolidatedR58.StarOmegaG173:281 r57C_starOmega_G173_offdiag` gilt für `b>0`, konkrete `r57StarChart`-Terminals, ersten Blattanker und zwei verschiedene Kinder. Dreimalige Instanziierung für drei paarweise verschiedene Kinder ergibt **bedingt** drei gleiche Offdiagonalwerte `−inv(natCast b)` am selben ausführbaren Ω-DtN-Operator. `CANDIDATES/StarTriangle.lean` enthält die kombinierte Kandidatensignatur; `b=3` und Nichtnullheit bleiben separate Pflichten.

**Unabhängige endliche Rechnung:** Für einen Stern mit drei Einheitsleitwerten lautet die Schur-Elimination des Zentrums `Λ = I₃ − (1/3)11ᵀ`, also diagonal `2/3`, außerhalb der Diagonalen `−1/3`, Zeilensummen 0. Die drei effektiven Blattkopplungen bilden ein Dreieck; **es entsteht keine primitive Ω-Schleife**. Exakte Bruchrechnung ist in `test_finite_identities.py` ausgeführt; die R58-Chartübertragung stammt aus der vorhandenen kernelgeprüften Basis, nicht aus diesem Test.

## 6. Parallelangriff E — Charakter/Spektrum/L-Funktionen

Die formalisierten Operatorträger des markierten `T⁵=id`-Lifts sind vor jeder projektinternen komplexen Zerlegung separat zu prüfen. Ein abstrakter algebraischer `P_k=(1/5)Σ_j ζ₅^{-kj} T^j`-Ansatz benötigt einen Skalarkörper mit `1/5` und primitiver fünfter Einheitswurzel, Linearität von `T` sowie für Orthogonalität eine kompatible unitäre Wirkung. `omegaSqrtFiveReal` allein liefert das nicht. **Keine R60-Charakterprojektion bewiesen**.

Wort-Eulerprodukte/Lyndon-Zerlegung sind ein **eigenständiger** arithmetischer Strang. Die Trivialität einer ungewichteten, mit nichttrivialem Gruppencharakter verdrehten **freien Monoid-Gesamtsumme** setzt voraus, dass das Alphabet genau alle Gruppenelemente (oder einen äquivalent vollständig gewichteten Orbit) enthält. Im allgemeinen gewichteten freien Monoid folgt `Σχ(c)=0` nicht. Nichttriviale freie Monoid-Reihen benötigen daher nicht notwendig Zyklen. Eine Dirichlet-L-Funktionsidentität, ein Eulerprodukt aus Ω-DtN oder eine Ihara-Zeta des effektiven gewichteten Dreiecks ist **nicht nachgewiesen**.

## 7. Prüfung und Grenzen

- `R59_ENVIRONMENT_EXPORT.zip` ist hosterstellt; R60 prüft die gelieferten TSVs und die 11 Hashes, **nicht** Lean auf diesem System. Das Projektinduzierte T/V-DAG wurde auf Zyklen untersucht und bestanden.
- Der Rohgraph (`graph.tsv`) ist in der separaten R59-Exportlieferung vorhanden; R60 enthält **eine deterministische Projektion** und ein Reproduktionsskript, nicht eine fingierte neue Kernelumgebung. Der Rev38-Satzindex bleibt historisch und unverändert.
- Die Fadenzuordnungen aus Registry und die beiden Demo-Hauptfäden sind redaktionell unfertig. Alt-Mitgliedschaften sind nicht automatisch bewiesen; neue mathematische Folgen erweitern einen Faden nur nach Review.
- Die Kandidaten-`.lean`-Dateien stehen außerhalb der produktiven Lake-Module. Vor jeder Integration `host_check_candidates.sh` auf dem gebauten Host ausführen, Beweisfehler reparieren, `#print axioms` genau prüfen; erst dann modulweise übernehmen. Nach Integration Gesamtbuild, `lake check`, Audits, Manifest und erneut echten Export durchführen.
