# CNNA R188/R52 — Fragen- und Lean-Formalisierungspaket AB-01

**Thema:** Intrinsische Wort-/Zahlarithmetik, profinite und p-adische Randdarstellungen, primitive Ω-Geometrie, endliche DtN-Operatoren, Energie-/Haar-Vervollständigungen und Charakterzerlegungen.  
**Baseline:** `CNNA_R188_R52_NUR_VOLLPROJEKT_OHNE_DOPPELARCHIVE.zip`, SHA-256 `3e504f6ab0fd0e100feb619a0a35e79a2ae77267607278c85557d2d63ddd5800`.  
**Projektwurzel im Archiv:** `CNNA_R188_R52_RUN23_R51_INTEGRATION/`.  
**Werkzeugstand:** `leanprover/lean4:v4.35.0` laut `lean-toolchain`.  
**Art des Dokuments:** Forschungs- und Implementierungsauftrag; **keine** hiermit ausgeführte Lean-Formalisierung, **kein** ausgeführter Lake-Build und **kein** behaupteter neuer Kernelsatz.

## 0. Epistemischer und technischer Vertrag

Das Ziel ist **nicht**, Dirichlet-L-Funktionen oder GRH als Ergebnis vorzugeben. Zu prüfen ist, welche Teilstrukturen der CNNA-Arithmetik und des Ω-Response-Programms nachweislich miteinander verträglich sind. `convergence`, `partial_convergence`, `independence`, `redundancy`, `obstruction`, `inconsistency`, `no_finding` sind gleichberechtigte Ausgänge.

1. Träger bleiben verschieden, bis eine konkrete Abbildung und deren Eigenschaften bewiesen sind: `Word (Child q)`, `RayFinite q`, `DepthQuotient.DepthClass`, `TreeN`, `TreeZ`, `TreeQ α`, endliche Restklassen, projektive Familien, `OmegaNode`, `OmegaHaarCompletion`, `OmegaPinnedRealEnergyCarrier`, `L2C`, `FD`.
2. `Ray.prefixAt` speichert die *neueste* Ziffer am **Listenanfang**. Bei Ziffernauswertung gehört dieses Zeichen daher zu `q^n`, nicht zu `q^0`, wenn `n` die bisherige Wortlänge ist. `r165CommonPrefixDepth` vergleicht dagegen rekursiv **Endstücke** gleich langer Wörter. Die irreführende Bezeichnung „Prefix“ darf nicht als Listenpräfix interpretiert werden.
3. Keine impliziten Imports von `Nat`, `Int`, mathlib-Gruppenringen oder `Complex`, wenn ein intrinsischer Adapter zu `TreeN`, `TreeZ`, `QStar` und den vorhandenen Schnittstellen verlangt ist. Ein externer Referenzadapter kann separat dokumentiert werden, darf aber nicht im Primärbeweis die zu konstruierende Struktur liefern.
4. Keine neuen Axiome, keine `sorry`/`admit`, kein `native_decide` als Beweisersatz, kein unnötiges `classical`. Mögliche logische Zusatzstärken (LPO, ChoiceNN, SequenceLifting) sind lokal, sichtbar und mit Gegenrichtungen einzuordnen. Offenes darf offen bleiben.
5. Neue Module nicht in `Foundation/` oder bisherige R188/R52-Beweisquellen einschreiben. Vorschlag: `Interfaces/LocalGlobalBridge/ArithBoundary/PB00...PB14...lean` mit eindeutiger, später erst einzutragender Lake-Bibliothek. Abhängigkeiten gerichteter DAG, keine langen serialisierten Monolithen.
6. Prüft getrennt **Spezifikation**, **formal-korrekte Beweisführung**, **Kernelprüfung**, **mathematische Interpretation** und **Übertragbarkeit auf den global wurzellosen Ω-Baum**. Eine erfolgreiche Kompilation beweist nur die formulierte Aussage mit deren Voraussetzungen.
7. Statischer Quellenbefund: `RESEARCH_REGISTRY.json` markiert R52 unter `research_r51_r52_closure.stage` als `R52_FULL_LAKE_INTEGRATION_CANDIDATE_NOT_YET_HOST_BUILT`; die genannte R51-Teilbestätigung ist keine Bestätigung eines neuen Gesamtbuilds. Nicht rückdatieren oder überspielen.

## 1. Verifizierte vorhandene Träger und verbindliche Quellenanker

Alle folgenden Bezeichnungen sind im beigefügten Quellstand nachgesehen; genaue Zeilen sind zusätzlich in `SOURCE_ANCHORS.tsv` enthalten. Bei Änderungen am Stand gelten die angegebenen Datei-/Definitionsnamen als *Quellanker*, nicht die alten Zeilennummern.

| Kürzel | Quellmodul (Lean-Importname) | Tatsächliche Deklarationen / Relevanz |
|---|---|---|
| F-CH | `PrimitiveTree.FiniteChild` | `Child b`, `Child.idx`, `Child.ext`, `Child.enum`, `Child.mem_enum`, `Child.first_ne_second`: Alphabet mit genau den Indizes `i<b`. |
| F-RAY | `TreeFoundation.InfiniteRays` | `Ray α := TreeN → α`, `RayFinite b`, `RayOmega`, `Ray.prefixAt`, `Ray.prefixAt_succ`, `Ray.depth_prefixAt`, `Ray.eq_of_prefixAt`, `RayOmega.ofFinite`, `RayOmega.union_proper`. |
| F-WORD | `Foundation.WordAlgebra` / Datei `Foundation/Shared/Foundation/WordAlgebra.lean` | `LocalStar.WordAlg.wordMonoid`, `lift`, `lift_isHom`, `appL_noncomm`, `appL_comm_iff`. Nicht die Ziffernauswertung mit `appL`-Homomorphie verwechseln. |
| F-DEP | `TreeNumbers.DepthQuotient` | `DepthRel`, `DepthClass`, `cls`, `cls_sound`, `count`, `count_injective`, `realize_letter_indep`, `depthIso`. Quotient nach Tiefe verwirft Ziffern. |
| F-NUM | `TreeNumbers.PathNaturals`, `TreeNumbers.PathIntegers`, `TreeNumbers.PathFractions` | Intrinsische `TreeN`, `TreeZ`, `Frac` mit Addition und Multiplikation; für Ringe mod `q^n` zusätzlich Kongruenz-/Divisionsgrundlagen nachweisen. |
| F-Q | `TreeNumbers.PathTriples`, `TreeNumbers.RationalArityIndependence` | `TriplePath`, `TreeQ`, `arityIso`, `finiteArityIso`. Rationale Arithmetik zeichnet kein bestimmtes Alphabet aus. |
| F-PLAC | `Rootless_Global.G259SelectedWordSector` | `omegaSelectedWordNode`, `_nil`, `_cons`, `_injective`, `OmegaSelectedWordReach_iff_image`: eingebettete *ausgewählte*, an einem Ω-Knoten angesetzte endliche Wortbäume. |
| F-SEL | `Rootless_Global.G346SelectedSubtreeTrace` | `OmegaSelectedForwardRay`: verlangt Start an dem ausgewählten Wurzelknoten; nur Labelbeschränkung genügt nicht. |
| F-MOVE | `Rootless_Global.G729OmegaWordPlacement` | `r188ChartRel`, `_total`, `_unique`, `_step`, `_height`: positionsabhängiger Transport von Word-Charts. |
| A-CP | `Rootless_Global.G602HaarActualPrefixKernel` | `r165CommonPrefixDepth`, `_self`, `_step`, `r165DensityMatrix_offDiagonal`. Gleich lange Wörter: gemeinsame **Endstücke**. |
| A-UL | `Rootless_Global.G687HaarBoundaryUltrametric` | `r181CylinderDistance`, `_zero_iff`, `_strong_triangle` (mit explizitem `q>1`). |
| A-NO | `ConsolidatedRun2.B06_CylinderDepth` | `run2B06_truncationDistance` und `run2B06_wordMetricCauchy_iff_eventuallyConstant`: harte Schranke gegen naive metrische Vervollständigung endlicher Wörter. |
| A-CYL | `Rootless_Global.G370SectorCylinderCauchy` | `omegaSectorCylinderWeight`, `_step` und Fenster-/Trace-Abschätzungen. |
| A-HAAR | `Rootless_Global.G423WeightedHaarFiniteForm`, `G425CylinderCompletionEmbedding`, `G426TrackedCylinderTrace` | `omegaHaarWeightedForm`, `OmegaHaarCompletion`, `omegaFiniteCylinderEmbed`, `_pair`, `omegaPotentialCylinderTrace`. Energieform ist nicht automatisch Standard-Rand-`L²`. |
| A-L2 | `LocalStar.L2Match` | `l2Form`, `L2C`, `formForm`, `FD`, `l2ToHE`, `fdToL2`, `l2ToFD`; für diese lokale Familie sind Vergleichsabbildungen bewiesen. Keine automatische Identifikation mit `OmegaHaarCompletion`. |
| A-GRAD | `Rootless_Global.G744HaarCompletionRangePrinciples`, `G745HaarTailStrength`, `G749PinnedGradientGaugeEquivalence` | `r26HaarRepresentable`, `r27TailTight_iff_exhaustion_cauchy`, `r29SquareGradient`, `r29GradientOf_bijective`, `r29IntegralOf_rebase`. Reelle Repräsentation und Auswahlstärken nicht übergehen. |
| O-DTN | `Rootless_Global.G173ExecutableFiniteDtN`, `G175AnchorFreeDtNAndDualEmbedding` | `omegaFiniteDtNMatrix`, `_correct`, `_symmetric`, `_anchor_independent`. Allgemeiner endlicher Ω-DtN. |
| O-LABEL | `Rootless_Global.G740LabelledHullRealization`, `G741LabelledDtNReconstruction` | `r196LabelEval`, `_injective`, `r197LabelDtN`, `r197DtN_agreement_iff_terminal_distances`. Stärkster vorhandener Transfer von Ω-Distanzen zur DtN-Matrix. |
| O-SCALAR | `Rootless_Global.G350SectorDtNLimitOperator` | `omegaSectorDtNLimitOperator` ist koordinatenweise Multiplikation mit *demselben* Koeffizienten. Kein charakterselektives Spektrum. |
| O-BRIDGE | `Rootless_Global.G451HaarBlockDtNBridge` | `omegaHaarBlock_energyPair_sectorCurrent`, `_sectorDtN_converges`: unter Nullsummenannahme an die Amplitude. |
| O-MULT | `Rootless_Global.G452HaarLevelMultiplier`, `G690HaarSpectralCounting`, `G694HaarGeneralSpectralMultiplier` | `omegaHaarLevelMultiplier`, `r181HaarMultiplicity_rate`, `r181ZetaOnePartial_count`, `r181ZetaTwoPartial_closed`: tendenziell tiefen-/niveauabhängige Spektraldaten, **keine** Dirichlet-L-Funktionen. |
| O-HIER | `Rootless_Global.G597HaarBoundaryHierarchicalKernel`, `G693HaarRegionalVladimirov` | `r164PrefixKernelMagnitude`, `r182RegionalKernel`, `_affine`. Namen allein liefern keinen p-adischen Vladimirov-Operator. |
| O-COMM | `Rootless_Global.G697HaarResponseCovariantAlgebra`, `G699HaarFiniteResponseCommutant` | `r182AlgebraRebase`, `r182Compression_commutant`: nichttriviale (lokal eingeschränkte) Kommutantenergebnisse. |

Zusätzlicher Navigationsanker: `RESEARCH_REGISTRY.json`, Forschungsfaden **T66** („Vervollständigungsträger im Vergleich (gewurzelt ↔ Ω)“). Er weist insbesondere darauf hin, dass `G425–G427` nicht automatisch den gesamten reellen Ω-Energieträger oder `HE`/`L2C`/`FD` identifizieren.

## 2. Präzise Forschungsfragen nach mathematischen Schichten

### Q0 — Sind die ausgewählten Wortträger tatsächlich dieselben wie die globalen Ω-Träger?

- Welche Abbildungen setzen `Child q`, `Word (Child q)`, `RayFinite q`, `RayOmega` und `OmegaNode TreeN.zero` in Beziehung?
- Wo wird ein Hilfsknoten `root` gewählt? Welche Sätze sind von dieser Wahl unabhängig?
- Widerspricht eine globale Identifikation aller Ω-Strahlen mit festem `RayFinite q` nicht `RayOmega.union_proper`? **Ja, für die dort modellierte Menge der Ω-Labels besteht ein explizites Nichtabdeckungsresultat.**
- Wann ist eine externe Ziffernordnung durch `Child.idx` kanonisch; wann ist sie lediglich durch einen ausgewählten Chart gegeben?

### Q1 — Welche Wortinformation geht im Tiefenquotienten verloren?

- Kann eine ziffernsensitive Restklassenfunktion `Word (Child q) → R_{q,n}` über `DepthClass (Child q)` faktorisieren?
- Unter `q≥2` und `n≥1` ist die Antwort für die natürliche Zifferninterpretation **nein**: `[0]` und `[1]` haben gleiche Tiefe, aber verschiedene Restklassen mod `q`. Der negative Satz ist als priorisiertes Gegenresultat zu formulieren.
- Entsteht die Arithmetik damit aus Wortadressen oder nur aus einem zusätzlichen Zahladapter? Unterscheidung nicht verwischen.

### Q2 — Was bezeichnet die „Präfixtiefe“ in unserem tatsächlichen Lean-Code?

- `r165CommonPrefixDepth` prüft vollständige Wortgleichheit und entfernt bei Nichtgleichheit zunächst das jeweilige erste Element. Für gleiche Tiefe misst es gemeinsame **Listensuffixe**, passend zur ältesten Ziffer beim `prefixAt`-Format.
- Für verschiedene Tiefen ergibt es `0` (`run2B06_prefixDepth_of_ne_depth`).
- Wie lassen sich die Aussagen für gleich tiefe Trunkierungen präzise formulieren, ohne eine falsche Fortsetzungsmetrik anzunehmen?

### Q3 — Welcher Rand entsteht *ohne* vorausgesetzten metrischen Grenzübergang?

- Existiert eine kanonische Äquivalenz zwischen `RayFinite q` und kompatiblen Familien von `LevelWord q n := {w // Word.depth w=n}` mit `dropNewest`?
- Ist der Zylinderentouragenbegriff `r≈ₙs :↔ Ray.prefixAt r n = Ray.prefixAt s n` reflexiv, symmetrisch, transitiv, mit `≈ₙ₊₁ ⊆ ≈ₙ` und punktetrennend?
- Welche Vollständigkeit/Kompatibilität folgt rein konstruktiv, welche sequentielle Kompaktheit braucht Auswahl oder ein Fan-Theorem?
- Eine `QStar`-wertige Totalmetrik, die ein *erstes* Abweichungsniveau für alle Strahlen berechnet, darf ohne entsprechendes Entscheidungsprinzip nicht als definierbar vorausgesetzt werden.

### Q4 — Was wird „profinite Zahl“ heißen?

- Konstruiere `R_{q,n} := TreeZ/(q^n TreeZ)` mit einer expliziten Kongruenzrelation und Ringoperationen.
- Verifiziere `π_{n+1,n}`, `π_{n+1,n}(x+y)=π(x)+π(y)`, ebenso für Multiplikation und `π_{n+2,n}=π_{n+1,n}∘π_{n+2,n+1}`.
- Bei `n=0` ist `R_{q,0}` der einelementige Ring. Für `q=0` ist das Konzept eines q-adischen Randes nicht sinnvoll; `q=1` ist der inverse Ringgrenzwert trivial. Beides explizit behandeln.
- Existiert im tatsächlichen Zahlfundament schon die benötigte euklidische Division? In den gezielt geprüften `PathNaturals`/`PathIntegers`-Deklarationen findet sich keine fertige Restklassenring-Schnittstelle. Daher Division/Normalformen nicht stillschweigend voraussetzen.

### Q5 — Ist die Zifferninterpretation mit der Wortorientierung kompatibel?

Für `w : Word (Child q)` die gewünschte Auswertung rekursiv:

\[
\operatorname{ev}_q([])=0,\qquad
\operatorname{ev}_q(c::w)=\operatorname{ev}_q(w)+\operatorname{idx}(c)q^{|w|}.
\]

Der Ausdruck `c::w` entspricht einer **neuen höherwertigen Ziffer**. Zu zeigen:

\[
\operatorname{ev}_q(\operatorname{prefixAt}(r,n+1))
\equiv \operatorname{ev}_q(\operatorname{prefixAt}(r,n))\pmod{q^n}.
\]

Dann: Injektivität/Bijektivität von Levelwörtern zur Restklasse mod `q^n`, ggf. unter einem separat konstruierten Division-mit-Rest-Satz. Außerdem zeigen, dass die Wortverkettung `appL` **nicht** mit der Ringaddition identifiziert werden darf: für `q=4`, `[1] ++ [1]` ergibt Wert `5`, nicht `2`.

### Q6 — Ist der projektive Grenzwert arithmetisch korrekt?

- Definiere `InvLim R_q` mit kohärenten Restklassenfolgen; konstruiere `RayFinite q → InvLim R_q` durch `ev_q(prefixAt r n)`.
- Beweise Wohldefiniertheit, Injektivität, Surjektivität und Verträglichkeit zu allen endlichen Projektionen.
- Übertrage Ringoperationen **durch den bewiesenen Isomorphismus**, statt Operationen auf Strahlen ohne Übertragsregeln zu behaupten.
- Für `q=p^m`, `p` prim, ist die Zielidentifikation mit `Z_p` mathematisch klassisch; ihre formal-konkrete CNNA-Implementierung ist erst nach `p`-Primheit, Exponenten- und Restklassenbeweisen gerechtfertigt.
- Spezialfälle: `q=4 → Z_2`, `q=6 → Z_2×Z_3`. Der zweite Fall verlangt einen **konstruktiven** CRT-Adapter; keine generalisierte Behauptung „jedes q liefert ein einziges Z_p“.

### Q7 — Welche Rand-Ultrametrik ist beweisbar und wie vergleicht sie sich mit dem Projektbestand?

- Definiere `AgreeBelow(r,s,n)` über endliche Trunkierungen.
- Für **vorliegenden** ersten Unterschied bei `k` gilt auf sämtlichen Stufen `n>k`:

\[
\operatorname{r165CommonPrefixDepth}(\operatorname{prefixAt}(r,n),\operatorname{prefixAt}(s,n))=k.
\]

- Deshalb stabilisiert sich `r181CylinderDistance` für **gleich tiefe** Trunkierungen auf `q^{-k}`. Dem steht B06 nicht entgegen, denn B06 vergleicht **verschiedene Tiefen** desselben Strahls.
- Für `q=4` und die Ziffernabbildung nach `Z_2`: Wenn die erste verschiedene Ziffer bei `k` liegt, ist `v₂(x−y)∈{2k,2k+1}` und

\[
\tfrac12 d_{\partial,4}(r,s)\leq |x-y|_2\leq d_{\partial,4}(r,s).
\]

- Beweise zunächst endlich/modular, dann den Grenzfall. Nicht `r181CylinderDistance` auf endlichen Wörtern in eine neue metrische Vervollständigung umdeuten.

### Q8 — Wie landet eine Arithmetik der Ziffern auf **tatsächlichen Ω-Terminals**?

- Verwende `omegaSelectedWordNode axis root` und den Injektivitätssatz aus G259.
- Bilde für jede Stufe `n` die endliche Terminalliste `L_n` aus `Child q`-Wörtern der Tiefe `n`; beweise `NodupL` und Terminal-Injektivität.
- Beweise ein Distanzlemma: Die primitive Ω-Distanz zweier gleich tiefer ausgewählter Wortterminals ist die Länge des Pfades hinauf zum gemeinsamen Vorfahren und zurück (für Einheitskanten: `2(n-k)` bei gemeinsamer ältester Ziffernstrecke `k`).
- Verankere die Positionseffekte über `r188ChartRel`, `omegaSelectedWordReach_iff_image` und ggf. `G520HaarNestedSectorTransfer`. Ein globaler Ω-„Ursprung“ darf nicht vorausgesetzt werden.

### Q9 — Welche Symmetrien kommen *wirklich* aus der modularen Arithmetik?

- Einheitengruppe `U_{q,n}=(R_{q,n})^×` mit Multiplikationswirkung auf `R_{q,n}`. Aus der Invertierbarkeit folgt Erhaltung jeder Kongruenz modulo `q^k`.
- Per Levelwort-Bijektion folgt eine Permutation `σ_{a,n}` der ausgewählten Blätter mit

\[
\operatorname{cp}(\sigma_a w,\sigma_a v)=\operatorname{cp}(w,v).
\]

- Die so definierte Permutation ist ein Baum-Isometrie-Kandidat; Einhaltung der tatsächlichen Ω-Pfadabstände gesondert beweisen.
- **Aktive Gegenprobe:** Auch additive Translationen erhalten die Kongruenzen. Ein homogener hierarchischer Operator könnte sogar unter viel größeren Automorphismengruppen invariant sein. Die **multiplikative** Gruppe muss als besondere arithmetische Struktur zusätzlich begründet werden.
- Nicht jedes wortlokale Ω-Response-Modell ist automatisch unter beliebigen Ziffernpermutationen invariant; Kantengewichte, Träger, Schnittkanten und Terminallisten müssen explizit mittransformiert werden.

### Q10 — Folgt DtN-Äquivarianz aus vorhandenen Abstands- und Ankersätzen?

Vorhandene Schlüssel:

- G173 `omegaFiniteDtNMatrix` und `_correct`;
- G175 `omegaFiniteDtNMatrix_anchor_independent`;
- G741 `r197DtN_agreement_iff_terminal_distances`.

**Beweisroute**: Für eine wirkliche endliche Ω-Terminalrealisierung `f` und eine Permutation `σ` der Labelmenge mit erhaltener Ω-Terminaldistanz vergleiche `f` und `f∘σ`. Wende G741 auf die gesamte gelabelte Liste an; nutze G175 zur Ankerfreiheit und reindexiere die Matrix. Das Ziel lautet für `i,j` in der Terminalliste:

\[
\Lambda_n(\sigma i,\sigma j)=\Lambda_n(i,j),
\qquad U_\sigma^{-1}\Lambda_n U_\sigma=\Lambda_n.
\]

**Präziser Scope:** G741 bezieht sich auf die *primitive Ω-Distanz* von `OmegaNode TreeN.zero`, nicht auf `r181CylinderDistance`. Der Übergang ist das separate Distanzlemma aus Q8. G175 gilt nur bei Ankern **innerhalb derselben** Terminalliste. Terminalpermutation, die tatsächliche Terminalliste, injektive Labelrealisierung, Endlichkeit und gewählte Terminalträger sind mitzuführen. **Zusätzlicher offener Hilfssatz:** G175 beseitigt den Ankerwechsel, aber aus G175 allein folgt noch keine Permutationsinvarianz der *als Liste* übergebenen Terminalmenge. Eine solche Listen-Permutationsinvarianz der G173-DtN-Matrix ist zu lokalisieren oder gesondert aus den Definitionen zu beweisen; nur dann darf die G741-Äquivalenz zur Operator-Kommutativität auf der originalen Liste reindiziert werden.

### Q11 — Können arithmetische Symmetrien Energien/Randspuren erhalten?

- Bilde den standardmäßigen **endlichen** Zylinder-`L²`-Skalarproduktsatz

\[
\langle f,g\rangle_{n,q}=q^{-n}\sum_{|w|=n}f(w)g(w).
\]

- Vergleiche diesen Träger und dieses Gewicht mit `omegaSectorCylinderWeight` (G370), `omegaHaarWeightedForm` (G423) und der tatsächlichen Paarungsidentität `omegaFiniteCylinderEmbed_pair` (G425).
- Ohne Vergleichsabbildung gilt **keine** Gleichsetzung mit `OmegaHaarCompletion` oder `L2C`/`FD`. G451 gibt eine konkrete **balancierte** Haar-DtN-Energiepaarung; `FinSum.sumC ... A = 0` ist eine reale Satzvoraussetzung.
- Prüfe Spur-/Normabschätzung, Schließbarkeit, Abbildungsbereich, Gauge/Nullmoden und mögliche Operatorfortsetzung. Die reelle Ω-Repräsentation muss die Reichweitenschranken aus G744/G745/G749 samt logischer Zusatzannahmen respektieren.

### Q12 — Welche Spektren tragen nichttriviale arithmetische Information?

- G350: `omegaSectorDtNLimitOperator b` multipliziert jede Sektorkoordinate mit `1−1/(b+2)`. Jede lineare Abbildung kommutiert; der Operator unterscheidet keine Charaktere. **Als alleinige spektrale arithmetische Brücke disqualifiziert.**
- G452: `omegaHaarLevelMultiplier s` hängt nur von `Word.depth` ab; ohne weitere Operatoren keine Unterscheidung innerhalb eines Levels.
- G690: `r181HaarMultiplicity` und `omegaHaarEnergyRate` fallen zusammen. Für `b>0` und `q=b+1` ergibt die mathematische Fortsetzung der vorhandenen Formeln

\[
Z_b(s)=\sum_{n\ge0}bq^n(bq^n)^{-s} = \frac{b^{1-s}}{1-q^{1-s}}
\quad(\operatorname{Re}s>1).
\]

Das ist eine geometrische Reihe; die Formel ist **keine** Aussage, dass die Energieraten tatsächlich das Spektrum eines selbstadjungierten Operators mit diesen Multiplizitäten bilden. Sie erzeugt insbesondere keine Dirichlet-L-Funktion.
- Für die **allgemeinen** endlichen G173/G741-DtN-Matrizen prüfen: Sind sie auf ausgewählten unit-indexierten Terminals nichtskalar? Bestehen mehrere Eigenwerte? Welche Symmetrie verursacht die Entartungen? `G699` enthält bereits lokale Kommutantenobstruktionen.

### Q13 — Erst nach Q10 und Q12: Ist eine Dirichlet-Charakterzerlegung natürlich?

- Ein Dirichlet-Charakter modulo `q^n` ist ein komplex- oder sonst geeignet wurzel-einheitswertiger Gruppencharakter von `U_{q,n}`, außerhalb der Einheiten nullgesetzt. **Komplexe Skalare/Wurzeln müssen explizit vorhanden sein; `QStar` allein genügt nicht für alle Charaktere.**
- Bei einer auf der Einheitengruppe regulär wirkenden Darstellung und einem damit kommutierenden Operator diagonalisiert die Charakterbasis diesen Operator, sofern die Koeffizientenkörper die nötigen Charakterwerte enthalten und die Orthogonalitäts-/Vollständigkeitssätze bewiesen sind.
- **Zwei verschiedene Einschränkungen nicht verwechseln:** (A) den Hauptblock der DtN-Matrix aller `q^n` Blätter auf die unit-indizierten Zeilen/Spalten beschränken, (B) nur die Einheiten als Terminalmenge wählen und den globalen Response für diese neue Menge erneut minimieren. (A) und (B) sind im Allgemeinen **nicht** dieselbe Matrix; der Vergleich ist ein eigener Schur-/Eliminationssatz. Für beide ist die Wirkung des `U_{q,n}` auf der gewählten Liste gesondert nachzuweisen.
- Das ist **kein** Beweis eines Eulerprodukts, einer analytischen Fortsetzung, einer Funktionalgleichung oder einer Beziehung der DtN-Eigenwerte zu Nullstellen von `L(s,χ)`.
- Vergleiche additive und multiplikative Fourier-Zerlegungen. Wenn nur eine beliebige unit-indexierte Einschränkung gewählt wird, darf „intrinsisch ausgezeichnet“ nicht behauptet werden.

### Q14 — Kanonizität im globalen wurzellosen Baum

- Bleibt das Ergebnis unter der Wahl eines anderen Ω-Ankerknotens/Charts (G729) erhalten?
- Bleibt es unter Alphabethomöomorphismen, unterschiedlichen `q` und `RayOmega.ofFinite`-Inklusionen erhalten?
- Die rationale `TreeQ`-Arithmetik ist nach `RationalArityIndependence` für geeignete Alphabete isomorph; sie wählt kein `p`. Auch G259 realisiert einen **gewählten** endlichen Teilbaum in Ω.
- Deshalb strikt unterscheiden:
  - **Darstellbarkeit:** Es existiert ein kompatibler arithmetischer Chart.
  - **Natürlichkeit:** Abbildungen kommutieren mit definierten Strukturtransporten.
  - **Intrinsische Notwendigkeit:** jede erlaubte Darstellung erzwingt dieselbe arithmetische Struktur. Letzteres ist sehr viel stärker und zunächst offen.

## 3. Formalisierungspakete und konkrete Zielverträge

Alle nachstehenden Namen sind **neue Vorschläge** und keine bereits vorhandenen Projektdeklarationen. Die bei jedem Schritt angegebenen Modulimporte sind als *minimale Kandidaten*, nicht als geprüfte kompilierbare Importhüllen zu verstehen. Ein neues Lemma darf nicht über als Voraussetzung versteckte Gleichheit trivialisierend „bewiesen“ werden. Ergebnisse sind exakt als `proved`, `conditional`, `counterexample`, `open` oder `blocked` zu kennzeichnen.

### PB00 — Quell-/Typenvertrag und Baseline-Freeze

**Kandidat:** `ArithBoundary.PB00CarrierAudit`  
**Imports:** `PrimitiveTree.FiniteChild`, `TreeFoundation.InfiniteRays`, `TreeNumbers.DepthQuotient`, `Rootless_Global.G259SelectedWordSector`.

**Ziele:**
- Typentabelle als Kompilationszeugen: `Child q`, `Word (Child q)`, `RayFinite q`, `DepthClass (Child q)`, `TreeZ`, `OmegaNode TreeN.zero`.
- Ein explizites Diagramm der tatsächlichen existierenden Maps; keine Abkürzung `Ray = OmegaNode`.
- Deklarations- und Abhängigkeitsprüfung der bestehenden Anker, einschließlich Axiomstatus.

**Abnahme:** Alle Referenzen auf dem Host aufgelöst, keine Änderungsdiffs in `Foundation/`; alle erforderlichen `q`-Schranken dokumentiert.

### PB01 — Tiefenquotient: negative Faktorisierung

**Kandidat:** `ArithBoundary.PB01DepthObstruction`  
**Imports:** `TreeNumbers.DepthQuotient`, `PrimitiveTree.FiniteChild`.

**Neue Ziele:** `pb01_singletons_sameDepth`, `pb01_singletons_distinct`, `pb01_no_digitSensitive_factorization`. Für `q≥2` muss gezeigt werden, dass `[c₀]` und `[c₁]` auf `DepthClass` gleich sind; eine Auswertung, die diese Ziffern unterscheidet, kann nicht durch `cls` faktorisieren.

**Gegenprüfung:** `q=0,1` dürfen nicht als Gegenbeispiele missbraucht werden. `TreeQ.arityIso` ist eine Feldisomorphie, nicht ein zifferntreuer Wortisomorphismus.

**Abnahme:** Ein kernelgeprüfter allgemeiner No-go-Satz mit minimalen Voraussetzungen oder ein präziser Nachweis, welche Zusatzannahme zum formalen Beweis fehlt.

### PB02 — Wortorientierung und exakte Gleich-Tiefen-Lemmata

**Kandidat:** `ArithBoundary.PB02CommonTail`  
**Imports:** `Rootless_Global.G602HaarActualPrefixKernel`, `ConsolidatedRun2.B06_CylinderDepth`, `TreeFoundation.InfiniteRays`.

**Ziele:** `pb02_commonTail_sameDepth_iff`, `pb02_prefixAt_agreement_iff`, `pb02_prefixDepth_firstDifference`, `pb02_distance_stable_equalTruncations`.

**Satzkern:** Für Strahlen `r,s`, Index `k` mit `r(i)=s(i)` für `i<k` und `r(k)≠s(k)`, und `n>k` ist die `r165...`-Tiefe der gleich langen Trunkierungen `k`. Bei `q>1` beträgt deren `r181...`-Abstand `omegaSectorCylinderWeight q k`.

**Pflichtgegenprüfung:** Test mit verschieden langen Worten muss B06 reproduzieren (Distanz `1`); keine Behauptung, `prefixAt r n` sei selbst Cauchy.

### PB03 — Strahlen als kompatible endliche Wortfamilien

**Kandidat:** `ArithBoundary.PB03RayInverseSystem`  
**Imports:** `TreeFoundation.InfiniteRays`, `PrimitiveTree.FiniteChild`.

**Neue Strukturen:** `PBLevelWord q n := {w : Word (Child q) // Word.depth w=n}`; `PBdropNewest : PBLevelWord q (succ n) → PBLevelWord q n`; `PBCompatibleWordFamily q`; `pb03_rayToFamily`, `pb03_familyToRay`.

**Ziele:** Beide Rundreisen `=id`, Prüfung der `prefixAt_succ`-Kompatibilität, Funktions-Extensionalität über `Ray.eq_of_prefixAt`. Kein Zahlring im Satz.

**Abnahme:** Bijektion ohne nichtdeklarierte Wahlprinzipien; `q=0/1` als Randfall geprüft (mit leerem/algebraisch degeneriertem Strahlträger).

### PB04 — Konstruktiver ultrametrischer Rand ohne Entscheidungsaxiome

**Kandidat:** `ArithBoundary.PB04CylinderUniformity`  
**Imports:** `ArithBoundary.PB02CommonTail`, `ArithBoundary.PB03RayInverseSystem`, `Rootless_Global.G687HaarBoundaryUltrametric`.

**Neue Relationen:** `PBagreeThrough q n r s : Prop := Ray.prefixAt r n = Ray.prefixAt s n`; `PBentourage q n`.

**Ziele:** Äquivalenzrelation je `n`, Antitonie, Separation (`∀n, agree → r=s`), `agreeThrough n →` derselbe Zylinder; Kompatibilität zu endlichen Quotienten; Beschreibung der Cauchy-Familien via **kompatiblen endlichen** Trunkierungen.

**Logik-Gate:** Eine global berechnete erste Abweichungsstelle oder eine konstruktiv realwertige Distanz ohne Entscheidbarkeit ist separat zu prüfen, nicht als Voraussetzung zu setzen. Sequentielle Kompaktheit/Standardmetriken nur mit expliziter logischer Stärke.

### PB05 — Intrinsische modulare Ringe

**Kandidat:** `ArithBoundary.PB05IntrinsicResidues`  
**Imports:** `TreeNumbers.PathNaturals`, `TreeNumbers.PathIntegers`, ggf. bestehende algebraische Schnittstellen.

**Neue Strukturen:** `PBpow q n : TreeN`; `PBcongruent q n x y : Prop := ∃ k : TreeZ, x−y=(TreeZ.ofN (PBpow q n))*k` (konkrete Vorzeichen-/Operationsnotation entsprechend `TreeZ`); `PBResidue q n := Quot (...)`, plus Null/Eins/Add/Neg/Mul.

**Ziele:** Äquivalenzrelation, Quotientenoperationen, Ringgesetze, `PBreduce` für `n+1 → n`, kohärente Reduktion. `n=0` trivial; `q=0,1` explizit. Endlichkeit und Normalformen dürfen nicht ohne Divisionslemma folgen.

**Abnahme:** Kein importiertes klassisches `ZMod` als Primärträger. Falls Division/Rest nicht im Bestand enthalten ist, separater Hilfsvertrag `PBdivMod` mit Existenz, Schranke, Eindeutigkeit und Beweis; ggf. `blocked` statt Postulat.

### PB06 — Ziffernauswertung und bijektive endliche Kodierung

**Kandidat:** `ArithBoundary.PB06DigitEvaluation`  
**Imports:** `PB03`, `PB05`, `PrimitiveTree.FiniteChild`, `TreeNumbers.PathIntegers`.

**Neue Struktur:** `PBdigitValue_q([])=0`, `PBdigitValue_q(c::w)=PBdigitValue_q(w)+idx(c)*q^(Word.depth w)`; `PBdigitResidue q n : PBLevelWord q n → PBResidue q n`.

**Ziele:** `pb06_eval_prefixAt_step`, `pb06_reduce_digitResidue`, `pb06_digitResidue_injective`, `pb06_digitResidue_surjective`, `pb06_digitResidue_bijective`. Falls bei `q≥2` nötig: konstruktive Divisionsnormalform `x=q*k+r`, `0≤r<q`. Bei `q=4`, Tiefe 2, `[1,1]` Wert 5 statt 2 (Wortverkettung ≠ Addition).

**Abnahme:** Vollständige Rundreise Wörtern ↔ Restklassen mit expliziter Carry-Semantik; keine versteckte Gleichsetzung `DepthClass = Residue`.

### PB07 — Profiniter Grenzwert, Ringtransport, Spezialfälle

**Kandidat:** `ArithBoundary.PB07ProfiniteRay`  
**Imports:** `PB03`, `PB05`, `PB06`.

**Ziele:** `PBInvLimitResidue q` als kohärente Sequenzen; `pb07_rayToResidueLimit`, inverse Map, Projektionstreue, Bijektion, Ringtransport. Zwei getrennte Spezialpakete:

- `PB07aPowerPrime`: falls `q=p^m`, Identifikation mit den p-potenzmodularen Quotienten, **nur** nach prim- und exponentengerechter Konstruktion;
- `PB07bCompositeCRT`: `q=6`, finite CRT und Grenzfall, Produkt `Z₂×Z₃`; nicht als Zitat ohne belegte Adapter.

**Abnahme:** Für allgemeines `q≥2` bleibt das Ergebnis ein `q`-profiniter Ring. Die Bezeichnung „p-adisch“ ist auf begründete Primzahlfälle beschränkt.

### PB08 — Randvergleichsrelationen und 2-adische Fallprüfung

**Kandidat:** `ArithBoundary.PB08AdicMetricComparison`  
**Imports:** `PB02`, `PB04`, `PB07`.

**Ziele:** `pb08_firstMismatch_implies_valuationBounds` und `pb08_q4_z2_biLipschitz` mit expliziter Angabe, wie `TreeZ`-Differenzen und Teilbarkeit durch Zweierpotenzen definiert sind. Randmetrik nur nach Klärung der konstruktiven Entscheidungs-/Normlogik.

**Abnahme:** Endliche Kongruenzabschätzung, danach stetige Identifikation der Entouragen. Keine fälschliche Cauchy-Vervollständigung von G687 behaupten.

### PB09 — Gewählte Ω-Einbettung und primitive Terminaldistanz

**Kandidat:** `ArithBoundary.PB09OmegaTerminalPlacement`  
**Imports:** `Rootless_Global.G259SelectedWordSector`, `Rootless_Global.G729OmegaWordPlacement`, `ArithBoundary.PB03RayInverseSystem`; ggf. primitive Abstands-/Green-Module G735–G741.

**Ziele:** finite Terminalliste `PBterminals root q n`, `NodupL`, `(PBterminal root).Injective`, `PBterminalDistance` in Termen des gemeinsamen Endstücks; Stabilität unter `r188ChartRel` bei *korrespondierenden* ausgewählten Charts.

**Abnahme:** Exakter Bezug zu `omegaComputedDistance`, nicht zu einer frei gewählten synthetischen Baumdistanz. Abstand-Formel auf dem tatsächlich gewählten, primitiven Ω-Kantenmodell bewiesen; Rerooting- und Parent-Seiten getrennt behandelt.

### PB10 — Arithmetische Einheitenwirkung und aktive Gegenkontrollen

**Kandidat:** `ArithBoundary.PB10UnitAction`  
**Imports:** `PB07`, `PB09`.

**Ziele:** `PBunit q n`; invertierbare multiplikative Restklassen; `PBmulUnit` als Permutation; `pb10_unit_preserves_reductions`, `pb10_unit_preserves_commonTail`, `pb10_unit_preserves_omega_terminalDistance`.

**Pflichtgegenkontrollen:** `PBaddTranslation_preserves_reductions`; Vergleich der Gruppenwirkungsbilder (additiv, multiplikativ, volle wurzelnde Baumautomorphismen). Eine Symmetrie ist **nicht exklusiv arithmetisch**, wenn sie bereits aus der vollen Baumhomogenität folgt.

**Abnahme:** Auf jeder Tiefe wirklich eine Permutation der **konkreten** Terminalmenge, nicht nur eine Operation auf einer externen Labelsorte.

### PB11 — Endlicher Ω-DtN-Intertwiner aus G175/G741

**Kandidat:** `ArithBoundary.PB11ArithmeticDtNCovariance`  
**Imports:** `Rootless_Global.G173ExecutableFiniteDtN`, `Rootless_Global.G175AnchorFreeDtNAndDualEmbedding`, `Rootless_Global.G741LabelledDtNReconstruction`, `PB09`, `PB10`.

**Ziele:** Definiere `PBfiniteDtN q n root` durch `omegaFiniteDtNMatrix` auf `PBterminals`, nicht durch eine neue frei gewählte Matrix. Beweise unter `NodupL`, Injektivität und Ω-Distanzerhaltung

\[
PBfiniteDtN(\sigma i,\sigma j)=PBfiniteDtN(i,j)
\]

sowie `PBfiniteDtN ∘ PBperm = PBperm ∘ PBfiniteDtN` auf rationalen Terminalfunktionen. G741 bildet den Kern des Beweises; G175 löst den Ankerwechsel. Zwei Pfade vergleichen: (a) distanzbasiert, (b) direkt an der Energie bzw. Schur-Elimination. **Neue Hilfsbeweispflicht `pb11_DtN_listPermutation`:** die als `List (OmegaNode ...)` übergebene Terminalliste darf bei Permutation ihres Inhalts die Matrixwerte nicht verändern; dieser Satz darf nicht bloß aus Ankerunabhängigkeit abgeleitet werden.

**Abnahme:** Keine `hEquivariant`-Prämisse, die genau die Behauptung wiederholt; nachweisbar aus `PB10` und G741/G175. Falls notwendige Listen-Permutationsinvarianz offen ist: exakte fehlende Hilfslemma-Spezifikation.

### PB12 — L²-, Haar- und Energieträgervergleich

**Kandidat:** `ArithBoundary.PB12EnergyTraceComparison`  
**Imports:** G370, G423, G425, G426, G451, `LocalStar.L2Match`, G744, G749; zusätzlich `PB09`.

**Ziele:** Endliches normalisiertes Zylinder-L², explizite Map in `OmegaFiniteCylinderQuotient`, die vorhandene Map `omegaFiniteCylinderEmbed`, Vergleich der **wirklich definierten** bilinearen Paarungen, Spur-/Normabschätzung, Balanciertheitsbedingung, Nullraum/Gauge, Verträglichkeit unter `PBunit`.

**Kritischer Logikvertrag:** Reelle Ranges, Auswahlprinzipien und TailTightness nicht übergehen. `G744` verlangt teilweise `TreeR.ChoiceNN` und `SequenceLifting`; `G745` dokumentiert LPO-Stärke. Alle entsprechenden Ergebnisse müssen bedingt bleiben, solange die Voraussetzungen nicht intrinsisch abgeleitet wurden.

**Abnahme:** Jede behauptete Isometrie/kompakte Fortsetzung mit genau benannter Quelle und Domäne. Ein **negatives** Vergleichsresultat ist vollwertiger Abschluss.

### PB13 — Nichtskalarität, Charaktere und Spektralgrenze

**Kandidat:** `ArithBoundary.PB13CharacterSpectralGate`  
**Imports:** `PB10`, `PB11`, G350, G452, G690, G699; erst später geeignete vorhandene komplexe Träger.

**Ziele:**
- Formalisiere die Blockade: G350 ist skalar, G452 nur tiefenabhängig; jede daraus abgeleitete Charakter-Eigenvektoreigenschaft ohne weitere Information ist degeneriert.
- Prüfe tatsächliche `PBfiniteDtN` auf ausgewählten unit-indizierten Stufen `q=4,n=2`, darunter mögliche Nichtskalarität und mehrere Eigenwerte. Teste **getrennt** den Hauptblock der vollen `q^n`-Terminalmatrix und die neu minimierte DtN-Matrix mit ausschließlich unit-indizierten Terminalen; ihre Gleichheit wäre eine zusätzliche Schur-Aussage.
- Falls nichtskalar: Endliche Gruppencharaktere über einem **hinreichend großen** Koeffizientenkörper, Orthogonalität, Eigenvektoreigenschaft aus Gruppenäquivarianz. `QStar` darf nicht automatisch alle komplexen Einheitswurzeln enthalten.
- Falls skalar oder nur vollbaumgeometrisch bedingt: Ergebnis als `redundancy`/`no_finding` dokumentieren; keine künstliche „Dirichlet-Brücke“ ausgeben.

**Abnahme:** Selbst bei positivem Befund ausdrücklich **keine** Identifikation einer Dirichlet-L-Funktion oder ihrer Nullstellen. Eine zusätzliche arithmetische Eulerprodukt-/Trace-/Determinantenidentität wäre ein neuer, separater Forschungsauftrag.

### PB14 — Globalität, Kanonizität und Abbruchkontrolle

**Kandidat:** `ArithBoundary.PB14RootlessNaturality`  
**Imports:** `PB07`, `PB09`, `PB11`, `Rootless_Global.G729OmegaWordPlacement`, `TreeNumbers.RationalArityIndependence`, `TreeFoundation.InfiniteRays`.

**Ziele:** Vergleiche ausgewählte Charts unter Rebasierung, Alphabetsymmetrien, Arity-Wechsel und Einbettung in `RayOmega`. Trenne Darstellbarkeit, Naturality und intrinsische Notwendigkeit. Nutze `RayOmega.union_proper` als No-go für die globale Fixed-q-Identifikation.

**Abnahme:** Exakte Liste der von Wahl von `q`, `root`, Ziffern-/Terminalreihenfolge und komplexem Körper abhängigen Resultate. Was nicht natürlich ist, darf dennoch korrekt als lokale Konstruktion bestehen bleiben.

## 4. Abhängigkeitsgraph und paralleler Angriff

```text
                         PB00 (audit)
                          /       \
                     PB01        PB02 (Wort/Tiefe)
                                    |         \
                                 PB03         B06-Gate
                                    |
                                 PB04
                                    |
                    PB05 (Residue Ring)
                        \         /
                          PB06 (Digits)
                                |
                              PB07 -------- PB08
                                |
           G259/G729 ------ PB09 (Ω placement)
                                |
                             PB10 (unit symmetry)
                                |
        G173/G175/G741 --- PB11 (finite DtN equivariance)
                                |              \
    G370/G423/G425/G451 -- PB12           PB13 (characters)
                                \              /
                                   PB14 (global/rootless scope)
```

**Parallel ohne neue mathematische Vorannahmen:**
- Spur A: `PB01–PB04` (Wörter, Trunkierungen, Ultrametrie, No-go). Schnellster sinnvoller Erstnachweis.
- Spur B: `PB05–PB07` (eigene modulare Arithmetik). Eigenständiger Engpass; sauber isolieren.
- Spur C: `PB09` zunächst **ohne** Arithmetik (Ω-Platzierung, Distanz, Terminalliste), anschließend Anschluss an PB06/PB10.
- Spur D: `PB12` als unabhängige Paarungs-/Normprüfung und `PB13` als **Negativkontrolle** des bekannten Skalaroperators.
- Konvergenz: `PB11` erst nach PB09/PB10, `PB14` erst nach tatsächlichen positiven Brücken. Keine erzwungene Serialisierung aller Module.

## 5. Positive und negative Tests, unabhängig von Lean

### Katalog der Mindestbeispiele

- **T1 — Tiefenquotient:** `q=2`, `w=[0]` und `v=[1]`: gleiche Klasse in `DepthClass`, verschiedene Ziffernrestklassen.
- **T2 — Unterschiedliche Tiefen:** `Ray.prefixAt r 1` gegen `Ray.prefixAt r 2`: G687-Abstand `1` nach B06.
- **T3 — Gleiche Tiefe:** `q=4`, zwei Strahlen mit erster Differenz bei `k=1`; bei jedem `n>1` gleich tief verglichene Trunkierungen: Distanz `1/4`.
- **T4 — Übertrag:** `q=4`, zwei einstellige Ziffern `1+1` müssen mit Carry `2` ergeben; die Wortverkettung `[1]++[1]` ergibt dagegen den zweiziffrigen Wert `5`.
- **T5 — 2-adische Schranke:** Für alle `x≠y mod 4^n`, `1≤n≤4`, ist bei erstem unterschiedlichem Viererziffernindex `k` die 2-adische Bewertung der gewöhnlichen Differenz `2k` oder `2k+1`. Von mir separat für **69.564** geordnete verschiedene Paare in Python getestet (keine Lean-Prüfung).
- **T6 — Nichtskalares arithmetisch invariantes Testmodell:** auf den acht Einheiten modulo 16, `K(i,j)=2` für `i=j`, `1` für `i≠j` und `i≡j mod 4`, sonst `0`. Matrix ist nichtskalar; unter Multiplikation mit jeder Einheit modulo 16 invariant. Dieser Kern ist ein **Kontrollmodell**, kein nachgewiesen identischer G173-DtN.
- **T7 — Arity-Scope:** `q=1` nicht als nichttrivialer p-adischer Ring behandeln; `q=4` und `q=6` unterscheiden.
- **T8 — Logik:** Kein Auswahloperator für den ersten von zwei **beliebigen** Strahlen verschiedenen Index ohne Nachweis der nötigen Entscheidungsmittel; stattdessen `AgreeThrough` und gegebenenfalls Zeugenprämisse.
- **T9 — Rootless:** Ein fixes `q` darf nicht alle `RayOmega` abdecken (`RayOmega.union_proper`).
- **T10 — Skalarer DtN:** `omegaSectorDtNLimitOperator` kommutiert mit jeder linearen Wirkung; keine arithmetische Auszeichnung.
- **T11 — Nichtstandard-L²:** Vor jeder Isometriebehauptung Wertvergleich auf wenigstens zwei endlichen Zylinderkonfigurationen mit unterschiedlicher Tiefe und Nullsummen-/Konstantenmoden.
- **T12 — Anchor:** Die in G175 bewiesene Ankerunabhängigkeit nur innerhalb derselben Terminalliste verwenden.

### Gegenhypothesen, die aktiv zu prüfen sind

1. **Alle gewonnenen Symmetrien sind nur Baumhomogenität.** Dann sind sie korrekt, aber nicht intrinsisch zahlentheoretisch ausgezeichnet.
2. **Die Anzahl und Reihenfolge der `Child q`-Labels steuert das Ergebnis.** Dann ist die Arithmetik eine gewählte Darstellung, keine kanonische Ω-Struktur.
3. **Der energierelevante Operator ist skalar oder rein radial.** Dann können Charaktere keine neuen spektralen Daten unterscheiden.
4. **Die vollständige analytische Randabbildung scheitert.** G425 und T66 garantieren keine globale `L²`-Identifikation; G744/G745 zeigen logische Zusatzstärken.
5. **Die modular-arithmetische Konstruktion bleibt von der früheren rationalen Wortkonstruktion unabhängig.** Dann muss die Relation als externer, zwar konkreter, aber nicht intrinsisch erzwungener Adapter klassifiziert werden.
6. **Abbildung auf p-adische Zahlen ist topologisch korrekt, aber nicht isometrisch.** Insbesondere für `q=4` ist die natürliche Vergleichsaussage bi-Lipschitz, nicht Gleichheit der beiden Metriken.

## 6. Frühabbruch, Eskalation und Annahmekriterien

### Gate G0 — Quellenintegrität

`PB00` muss die spezifizierten Bestandsdeklarationen an den tatsächlichen Modulpfaden auffinden. Fehlende Namen sind explizit als Quellabweichung zu melden; nicht durch erfundene Definitionen ersetzen.

### Gate G1 — Wort-/Randsystem

`PB01`, `PB02`, `PB03`, `PB04` schließen die Vervollständigungsfrage **ohne** p-adische Metadaten: Negative Faktorisierung und B06 respektiert, kohärentes Strahlsystem konstruktiv vorhanden. **Scheitert PB03**, keine arithmetische Vollidentifikation behaupten.

### Gate G2 — Endliche Arithmetik

`PB05`, `PB06` müssen Ring-/Restklassen- und Digitevaluation unabhängig etablieren. **Fehlt der euklidische Restkonstruktionssatz**, `blocked: missing constructive division-with-remainder`; keine externe `ZMod`-Axiomatisierung als Ersatz einschmuggeln.

### Gate G3 — Endlicher geometrischer Transfer

`PB09`, `PB10` müssen den *primitiven* Ω-Distanzvergleich und die tatsächliche Permutation der Terminalliste beweisen. **Scheitert die Distanzerhaltung**, ist `PB11` für diese Wirkung widerlegt/blocked; dann systematisch Alternativwirkungen prüfen.

### Gate G4 — DtN-Kovarianz

`PB11` darf G741/G175 nur mit deren tatsächlichen Prämissen verwenden. Ergebnis: Matrixidentität und Kommutationsrelation, getrennt von jeder spektralen Deutung. Unabhängiger endlicher Matrix-/Schur-Test ist Pflicht.

### Gate G5 — Spektrale Relevanz

Erst falls ein echter endlicher nichtskalarer Operator auf unit-indizierten Terminals aus G173/G741 **vorliegt**, darf `PB13` die Charakter-Eigenwerte verfolgen. **Andernfalls Early Stop** im Charakterpfad: die endliche Arithmetik-/DtN-Kovarianz bleibt als Ergebnis erhalten.

### Gate G6 — Analytische/Globale Reichweite

Nur nach nachgewiesener Spur- und Normverträglichkeit auf **derselben** Trägerkette darf eine Fortsetzung auf `OmegaHaarCompletion` oder `OmegaPinnedRealEnergyCarrier` versucht werden. G744/T66 als Pflichtfilter. Kein globaler Anspruch über alle Ω-Strahlen aus einem fixen `q`.

## 7. Prüfumgebung, Codeanforderungen und Audit

- Primärimport und lokaler Modulbuild auf Lean **4.35.0**. Für jedes erfolgreiche Modul `lake build ArithBoundary.PBxx...` nach passender Lake-Konfiguration bzw. direkte Lean-Dateiprüfung im gezielten Projektsetup. Kein permanenter vollständiger `lake check`-Lauf bei jedem Patch; Gesamtbuild an der Konsolidierungsschwelle.
- Bestehende Quellen über Hashvergleich gegen die Archiv-Baseline unverändert lassen. Das Projekt ist bei produktiver Lean-Arbeit später als **vollständiges, entpackbares Projekt-ZIP** auszuliefern, nicht nur als Patch.
- Axiomprofil jedes neuen öffentlichen Hauptsatzes mit `#print axioms`; Warnungen, `sorryAx`, eigene Axiome, `Classical.choice` außerhalb ausdrücklich getrennter Forschungs-/Auditpfade fail-closed. `propext`/`Quot.sound` nach den tatsächlich akzeptierten Grundvertragsregeln offenlegen.
- Kein pauschales globales `simp/simpa`, kein `native_decide`. Bevorzugt kurze Hilfslemmas, explizite Typen, `rw`, `change`, kontrollierte Taktiken.
- Negative Aussagen als formale Nichtfaktorisierung, konkrete Gegenbeispiele oder Unmöglichkeitssätze ausdrücken. Numerische Tests ersetzen keinen Beweis.
- Pro Modul: (a) Inputs mit exakten Namen; (b) definierte neue Träger; (c) konkrete Satzköpfe; (d) logische Abhängigkeiten; (e) explizite Erfolgstests; (f) getestete Gegenhypothesen; (g) `proved / conditional / blocked / counterexample / open`.
- Externe Mathematik ist zur Orientierung zulässig, aber zusätzliche Standards/Bibliotheken sind als **Adapter** zu dokumentieren; niemals deren Definition stillschweigend als „aus CNNA hergeleitet“ bezeichnen.

## 8. Gewünschte Ergebnisse / Übergabeformat

1. `CARRIER_MAP.md`: exakte alte und neue Träger, Pfeile und deren Eigenschaften (Def, Injektion, Surjektion, Isometrie, Stetigkeit, äquivarianter Operator, Negativbefund).
2. `FORMAL_RESULTS.md`: pro PB-Satz Kernelsatz, Status, alle Annahmen, Gegenprüfung, Axiomprofil, Hostlogbeleg.
3. `GAP_REGISTER.json`: unerledigte Beweispflichten, insbesondere konstruktive Division, ersten Differenzindex, Komplexcharaktere und globaler Ω-Transport.
4. `OPERATOR_COMPARISON.md`: G350 skalar vs. G173/G741 allgemein; G452 tiefenabhängig vs. nichttriviale auf Terminals wirkende Operatoren; G690 mathematische Hilfsreihe und G699-Kommutant.
5. `FINAL_SCOPE.md`: *A Darstellbarkeit*, *B Naturality*, *C intrinsische Notwendigkeit*, *D analytische Reichweite* jeweils bewiesen, widerlegt, bedingt oder offen.
6. Vollständiger, konsolidierter Projektstand nach späterer Formalisierung. **Für dieses Dokument** ist ausdrücklich nur das **Auftragspaket** geliefert; keine neuen Lean-Dateien werden als gebaut oder geprüft ausgegeben.

## 9. Minimaler Erfolg – auch ohne spektrale Überraschung

Bereits erfolgreich wäre:

\[
\text{kompatible Ω-Wortcharts}
\xrightarrow{\text{bewiesene Ziffernauswertung}}
\text{profinite Restklassen}
\xrightarrow{\text{bewiesene Isometrie auf Terminals}}
\text{primitive Ω-Distanzen}
\xrightarrow{\text{G175/G741}}
\text{endliche DtN-Äquivarianz}.
\]

Das wäre eine präzise, positive Brücke **unter offen gelegter Chartwahl**. Ein zusätzliches Resultat über Dirichlet-Charaktere muss danach gesondert als nichttrivial gezeigt werden. Die stärkere Behauptung, dass der globale wurzellose Ω-Baum von sich aus eine bestimmte p-adische Arithmetik erzwingt, ist weder vorauszusetzen noch durch diesen Minimalerfolg bewiesen.

**Ende des Auftrags.**
