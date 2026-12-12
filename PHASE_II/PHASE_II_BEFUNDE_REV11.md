# CNNA · Intrinsische Strukturtheorie

**Phase II, Forschungsregistry Rev11 · 20. November 2026**  
Mathematische Basis ist R188 Clean Rev10, Lean 4.35.0.

Die freie Randmatrix eines primitiven Einheitsbaums enthält mehr Information, als ihre Beschränkung auf die Terminals zunächst erkennen lässt. Aus ihr lassen sich sämtliche Knoten und Nachbarschaften des endlichen Verbindungsbaums bis auf eindeutige terminalmarkierte Isometrie zurückgewinnen. Beim Übergang von Worttripeln zu rationalen Werten tritt der umgekehrte Effekt auf. Eine Umbenennung erhält jeden rationalen Wert, kann aber eine mit ihr verträgliche Adresswahl verhindern. Beim baryzentrischen Abschluss entscheidet wiederum die konkrete Darstellung, ob eine Auswahlannahme benötigt wird. Ein durchsuchbarer rationaler Quotient liefert dort Daten, für die der bisherige Beweis stärkere globale Prinzipien verwendet.

Diese und die weiteren Ergebnisse sind in **19 Befundkarten** an den bestehenden Forschungsfäden konsolidiert. Die neuen Gesamtaussagen haben informelle Beweise. Die zitierten Lean-Deklarationen stammen aus dem hostgeprüften Bestand. Die fünf separat ausführbaren Kontrollmodelle prüfen endliche Beispiele, gezielte Gegenmodelle oder symbolische Identitäten. Es wurden keine neuen Lean-Sätze in den mathematischen Produktivpfad aufgenommen.

## Drei Formalisierungsschritte mit hohem Ertrag

| Reihenfolge | Kleinster erster Satz | Was sich daran entscheiden lässt |
|---|---|---|
| 1 | Für die wirkliche Green-Spalte die erste Differenz an einer primitiven Kante als Differenz zweier Kegelindikatoren ausdrücken (B12.1). | Der Satz trägt den Hüllenträgertest, die Green-Sonden für Cut-Listen und die inverse DtN-Konstruktion. Ein Vorzeichenfehler würde alle drei betreffen. |
| 2 | Für jedes rationale baryzentrische Quotientenelement den ersten passenden Decodercode bestimmen und die Rechtsinversengleichung beweisen (P89.1). | Damit lassen sich die beiden bisherigen Voraussetzungen von `TrackedFlowData` am konkreten Abschlusspunkt einzeln ersetzen. |
| 3 | Für eine injektive Umbenennung die σ-festen Wörter über ihre Buchstaben charakterisieren und die Nullfaser der rationalen Tripel einschränken (B28.1). | Das ergibt ein notwendiges und hinreichendes Symmetriekriterium an einer fundamentalen Struktur. Die Kontrolle kommt ohne globale Energie- oder Operatorannahmen aus. |

Die Reihenfolge berücksichtigt die Anzahl der konkreten Folgerungen und die Größe des ersten prüfbaren Lemmas. Alle Bezeichnungen im Folgenden verweisen auf Karten derselben `RESEARCH_REGISTRY.json`.

## 1 · Vom Rand zurück zu primitiven Kanten

### B12.5 · Welchen Baum bestimmt die Randmatrix?

Gegeben sind eine endliche nichtleere Menge benannter Terminals $B$ und die tatsächliche freie Dirichlet-to-Neumann-Matrix $\Lambda_B$ des primitiven rationalen Ω-Modells auf der Achse `TreeN.zero`. Jede primitive Kante besitzt Einheitswiderstand. Für ein homogenes Ω mit unendlich vielen Kindern genügt hier die endliche Verbindungshülle der benannten Terminals. Die Terminalnamen tragen für diesen Rückschluss keine innere Wortkoordinate. Ein Terminal darf im Inneren der Hülle liegen.

Wähle $a\in B$ als Anker. Bei wiederholten Namen dedupliziert man die Terminalliste. Für mindestens zwei Terminals ist der Hauptblock auf $B\setminus\{a\}$ invertierbar. Die bereits vorhandenen Projektsätze liefern beide Inversenrichtungen auf verankerten Spuren und Nichtankerströmen. Die Matrixform dieser Gleichungen identifiziert die Inverse mit dem eingeschränkten Green-Kern $K_a$. Die volle Matrix hat den konstanten Eichmodus. Ein einziges Terminal ergibt unmittelbar einen einzelnen markierten Knoten.

Für $s,t\in B$ gilt im Einheitsbaum

$$
K_a(s,t)=\tfrac12\bigl(d(a,s)+d(a,t)-d(s,t)\bigr).
$$

Die rechte Seite zählt die gemeinsamen ersten Kanten der Wege von $a$ nach $s$ und $t$. Dies ergibt sich auch durch Teleskopieren der Kantendifferenzen aus B12.1. Setze $h_t=K_a(t,t)$. Ein Code $(t,k)$ mit ganzzahligem $0\leq k\leq h_t$ bezeichnet den $k$-ten Wegknoten. Zwei Codes bezeichnen genau dann denselben Knoten, wenn

$$
(s,k)\sim(t,\ell)\quad\Longleftrightarrow\quad k=\ell\ \land\ k\leq K_a(s,t).
$$

Zwei verschiedene Klassen sind benachbart, wenn ihre Tiefen sich um eins unterscheiden und die kleinere Tiefe höchstens $K_a(s,t)$ beträgt. Jeder Hüllenknoten liegt auf einem solchen Weg. Das Terminal $t$ erhält die Marke $(t,h_t)$. Jede Isometrie mit vorgegebener Terminalzuordnung muss diese Wegpositionen erhalten. Das beweist ihre Eindeutigkeit. Umgekehrt bestimmt die markierte Hülle die Terminaldistanzen, damit den Green-Block und über die verschwindenden Zeilen- und Spaltensummen wieder die ganze DtN-Matrix.

**Geltungsgrenze.** Ein frei angehängter terminalfreier Ast ist unsichtbar. Zwei Einheitskanten in Serie und eine einzelne Kante mit Widerstand zwei erzeugen dieselbe Zweiterminalmatrix. Bei unbekannten Kantengewichten geht daher auch die Zahl der Grad-zwei-Knoten verloren. Die primitive Elternrichtung und die ursprünglichen Ω-Adressen der inneren Knoten lassen sich aus den bloßen Terminalnamen nicht ablesen. Als eigener Lean-Satz fehlt insbesondere die Identifikation des Green-Wertes mit der natürlichen Länge des gemeinsamen Weganfangs.

**Kleinster Formalisierungsschritt**

Den Green-Wert zweier Terminals als eingebettete natürliche Zahl für die gemeinsame Länge der beiden Ankerwege ausdrücken. Danach die Äquivalenzrelation der Codes in der bestehenden NumberFoundation formulieren.

Quellbelege in Rev10 sind `LocalStar.Rootless.omegaFiniteDtNMatrix` (Modul `Rootless_Global.G173ExecutableFiniteDtN`, Z. 41), `LocalStar.Rootless.omegaGreenFromDtNDedup_right_inverse_trace` (Modul `Rootless_Global.G196DeduplicatedGreenQuotientInverse`, Z. 23), `LocalStar.Rootless.omegaGreenFromCurrentCoordinates_left_inverse` (Modul `Rootless_Global.G196DeduplicatedGreenQuotientInverse`, Z. 92), `LocalStar.Rootless.omegaGreen_recovers_terminal_distance` (Modul `Rootless_Global.G212ObserverGreenMetric`, Z. 41).

### B12.1 und B12.2 · Was eine einzelne Kante und ein einziges Potential erkennen

Schreibe $e=(p\to q)$ für eine primitive Kante und $\chi_e$ für den Indikator der Kindseite. Für den freien Green-Kern folgt bei jedem Anker

$$
K_a(q,x)-K_a(p,x)=\chi_e(x)-\chi_e(a).
$$

Beim Anker $p$ ist die Green-Spalte der benachbarten Quelle das primitive Schnittpotential mit Randwerten null und eins. Die Dreidistanzformel transportiert die Aussage auf jeden Anker. Eine weitere Kind-minus-Eltern-Differenz an $f$ ergibt $\delta_{ef}$, auch für zwei benachbarte verschiedene Kanten. Der konkrete Projektoperator `omegaEdgeDrop` nimmt **Elternpotential minus Kindpotential**. Die im Projekt definierte Distanz-Vierpunktpolarisierung hat bei derselben Anordnung den Wert $-2\delta_{ef}$. Im Dreieck mit Einheitsleitwerten ist der entsprechende diagonale Green-Wert $2/3$. Der Übergang vom primitiven Baum zu einem zyklischen Netz verändert die Aussage.

**Kleinster Formalisierungsschritt**

Die Green-Spalte des Eltern-Kind-Paars mit dem konkreten primitiven Schnittpotential identifizieren und die Vorzeichenkonvention festhalten.

Quellbelege in Rev10 sind `LocalStar.Rootless.omegaGreen_three_distance` (Modul `Rootless_Global.G200GreenThreePoint`, Z. 152), `LocalStar.Rootless.omegaPrimitiveCutPotential_noExterior` (Modul `Rootless_Global.G0tPrimitiveEdgeCut`, Z. 285), `LocalStar.Rootless.omegaGreenFourPointPolarization_distance` (Modul `Rootless_Global.G242GreenFourPointInvariant`, Z. 15).

Für $a\in B$ setze $F(x)=\sum_{t\in B}K_a(t,x)$ über die verschiedenen Terminals. Die $a$-Spalte ist null. Über einer Kante tragen alle von null verschiedenen Summanden dasselbe Vorzeichen. Deshalb ist $|F(q)-F(p)|$ die Zahl der Terminals auf der vom Anker abgewandten Schnittseite. Genau die Hüllenkanten haben einen von null verschiedenen Drop. Verfeinerung der Paarlösung auf ihre eigene Spur und Linearität liefern die freie Minimalität des summierten Potentials. Die Union der Gradiententräger aller freien $B$-Lösungen wird durch dieses eine Feld erreicht.

Bei entgegengesetzten Ladungen an zwei Geschwisterästen kann deren gemeinsamer Stamm unsichtbar werden. Ein zusätzlicher Anker im Hülleninneren erhält zwar die geometrische Hülle. Wenn er kein Terminal ist, kann er eine zusätzliche Stromsenke erzeugen. Ein adressierter Trägertest benötigt Zugang zum Potential an beiden Kantenenden. B12.5 beantwortet die andere Frage, welche *abstrakte* Hülle bereits aus reinen Randwerten hervorgeht.

**Kleinster Formalisierungsschritt**

Für die vorhandene Nichtanker-Superposition den Drop als signierte Summe der getrennten Ladungen beweisen.

Quellbelege in Rev10 sind `LocalStar.Rootless.omegaComputedTerminalHullEdges_mem_iff_anchor` (Modul `Rootless_Global.G50ComputedTerminalHull`, Z. 75), `LocalStar.Rootless.omegaGreenFromCurrentCoordinates` (Modul `Rootless_Global.G196DeduplicatedGreenQuotientInverse`, Z. 81), `LocalStar.Rootless.omegaFreeResponse_computedHull_exterior_zero` (Modul `Rootless_Global.G53PrimitiveFiniteHullVariationalEquivalence`, Z. 36).

### B12.3 und B12.4 · Weshalb die Reihenfolge einer Cut-Liste verschwindet und Wiederholungen sichtbar bleiben

Für einen festen Trunkierungsanker sei $T_F$ die primitive Cut-Trunkierung an einer endlichen Kantenliste $F$. Sie addiert die von den Einzelschnitten erzeugten Potentiale. Ein Einzelschnitt wirkt mit seinem vollen Drop auf der eigenen Kante und mit null auf jeder anderen. Mit $D_e=\mathtt{omegaEdgeDrop}$ und der Vorkommenszahl $m_F(e)$ folgt daher

$$
D_e(T_F U)=m_F(e)D_e U.
$$

| Eigenschaft auf dem ganzen rationalen Potentialraum | Exakte Voraussetzung bei gemeinsamem Anker |
|---|---|
| $T_F=T_G$ | Alle Kantenmultiplizitäten stimmen überein. |
| $T_F^2=T_F$ | Jede Kante kommt höchstens einmal vor. |
| $T_F T_G=T_G T_F$ | Gilt für alle beiden endlichen Listen. |
| Alle Kreuzenergien der beiden Bilder verschwinden für alle Testpotentiale und alle Beobachtungslisten | Die Kantenträger sind disjunkt. |

Die Umkehrungen prüft ein Potential mit Einheitsdrop auf einer vorgegebenen Kante. Für $F=[e,e]$ stehen nach einer bzw. zwei Anwendungen die Werte zwei bzw. vier. Unterschiedliche Anker können bereits bei zwei leeren Listen die Kommutativität zerstören. Die beiden `NodupL`-Voraussetzungen der vorhandenen Kommutativitätsdeklaration sind damit für deren Konklusion entbehrlich. Beim Idempotenzsatz ist dieselbe Listenbedingung scharf.

**Kleinster Formalisierungsschritt**

Den Kantendrop der Cut-Summe per Listeninduktion mit countP ausdrücken. Idempotenz und Kommutativität erhalten danach getrennte Sätze.

Quellbelege in Rev10 sind `LocalStar.Rootless.omegaFiniteCutTruncation` (Modul `Rootless_Global.G51FiniteCutTraceReduction`, Z. 9), `LocalStar.Rootless.omegaCutProjection_idempotent` (Modul `Rootless_Global.G224PrimitiveCutProjectors`, Z. 11), `LocalStar.Rootless.omegaCutProjection_commute` (Modul `Rootless_Global.G224PrimitiveCutProjectors`, Z. 30).

**Kreuzbefund B12.4.** Das benötigte Testpotential lässt sich unabhängig aus dem globalen Green-Kern gewinnen. Verwende $U_e(x)=K_a(p,x)-K_a(q,x)$ in dieser Reihenfolge. Dann gilt $D_f(T_F U_e)=m_F(f)\delta_{ef}$. Durch Auswerten auf $f=e$ erhält man die Multiplizität. Green-Anker und Trunkierungsanker dürfen verschieden sein. Die Gültigkeit dieser Sonden ist eine Beziehung zwischen zwei vorhandenen Konstruktionen. Eine Verallgemeinerung auf lokale Stern-Laplaceoperatoren folgt daraus nicht.

**Kleinster Formalisierungsschritt**

Den Einzelmultiplizitätssatz auf die Differenz der beiden tatsächlichen Green-Spalten anwenden.

Quellbelege in Rev10 sind `LocalStar.Rootless.omegaEdgeDrop` (Modul `Rootless_Global.G0bEnergyDomain`, Z. 12), `LocalStar.Rootless.omegaFiniteCutSum_drop_sum` (Modul `Rootless_Global.G0yFiniteCutSuperposition`, Z. 42), `LocalStar.Rootless.omegaGreen_three_distance` (Modul `Rootless_Global.G200GreenThreePoint`, Z. 152).

## 2 · Wörter, Zahlen und beobachtbare Symmetrien

### B11.1 und B28.1 · Warum eine rationale Adresssektion zwei feste Buchstaben verlangt

Bei einem unären Alphabet sind die drei Adressen eines `TriplePath` vollständig durch ihre Tiefen $m,n,k$ bestimmt. Sein Rohbruch hat $A=m-n$ und $D=n-k>0$. Die Bedingung $m\ne n$ schließt genau $A=0$ aus, die Bedingung $m\ne k$ genau $A=-D$. Die dritte Verschiedenheit $n\ne k$ folgt bereits aus der positiven Lücke. Allgemein folgt das Strukturfeld `ne23` schon aus `gt`, auch über nichtunären Alphabeten. Für jeden anderen Rohbruch schreibe $A=p-q$ und wähle die Tiefen $(p+D,q+D,q)$. Das liefert den vorgegebenen Rohbruch einschließlich seines Nenners. Nach rationaler Identifikation fehlen exakt $0$ und $-1$.

**Kleinster Formalisierungsschritt**

Für ein Tripel die Identität A+ofN(D)=mkZ(m,k) aus der Nennergleichung ableiten.

Quellbelege in Rev10 sind `TriplePath` (Modul `TreeNumbers.PathTriples`, Z. 32), `TriplePath.denom_spec` (Modul `TreeNumbers.PathTriples`, Z. 52), `LocalStar.NumRep.unary_numer_ne_zero` (Modul `LocalStar.NumberRepresentations`, Z. 182).

Sei jetzt die Alphabetgleichheit entscheidbar, seien zwei verschiedene Zeichen gegeben und sei $\sigma$ eine injektive Umbenennung. Auf rationalen Werten wirkt sie trivial. **Eine $\sigma$-äquivariante Sektion von `TreeQ.mk` existiert genau dann, wenn $\sigma$ mindestens zwei verschiedene Buchstaben fixiert.** Ein fester Repräsentant der rationalen Null enthält zwei verschiedene gleichlange Wörter. Das wortweise Fixieren erzwingt das Fixieren aller vorkommenden Zeichen. Am ersten Unterschied liegen daher zwei verschiedene Fixbuchstaben. In der Rückrichtung stellt die vorhandene Bruchnormalisierung jeden Wert mit genau diesen beiden gewählten Zeichen dar.

Der alte Ausschluss bei einer fixpunktfreien Umbenennung bleibt gültig. Der Fall genau eines Fixpunkts trennt eine beliebige äquivariante Adressabbildung von einem Schnitt. Eine konstante Abbildung kann existieren, aber ihr Bild deckt die Nullfaser nicht ab. Die Aussage ist relativ zu dieser Umbenennung. Sie zeichnet kein kanonisches Buchstabenpaar aus.

**Kleinster Formalisierungsschritt**

Das Fixieren eines Wortes auf die punktweise Fixierung seiner vorkommenden Buchstaben zurückführen.

Quellbelege in Rev10 sind `LocalStar.Prov.mk_mapA_self` (Modul `LocalStar.ProvenanceTransfer`, Z. 111), `LocalStar.Prov.no_equivariant_section` (Modul `LocalStar.ProvenanceTransfer`, Z. 134), `LocalStar.Prov.mk_ofFrac_canonQ` (Modul `LocalStar.ProvenanceData`, Z. 212).

### B11.2 und B28.2 · Eine Codierung kann ihre eigene Markierung erkennen und trotzdem Strahlen verwechseln

Die binäre Codierung `Ray.encode` vergibt die Ziffer eins nur an das ausgezeichnete Zeichen $c$. Zwei Codierungen auf demselben entscheidbaren Alphabet und über demselben geordneten Skalarkörper stimmen auf *allen* Strahlen genau dann überein, wenn ihre Positivzeichen gleich sind. Der konstante $c$-Strahl liefert den Test mit den Werten eins oder null. Umgekehrt kollidieren bei beliebigen $a\ne b$ die Strahlen $(a,b,b,\ldots)$ und $(b,a,a,\ldots)$ **für alle Markierungen gleichzeitig**. Bei Positivzeichen $a$ oder $b$ sind es die zwei dyadischen Darstellungen desselben Werts. Bei jedem anderen Positivzeichen sind beide Ziffernfolgen null. Der erste Wortpräfix trennt das Paar.

**Kleinster Formalisierungsschritt**

Für jedes vom Positivzeichen verschiedene c die Codierung des konstanten c-Strahls berechnen.

Quellbelege in Rev10 sind `Ray.digit` (Modul `BoundaryTopology.BinaryEncoding`, Z. 34), `Ray.encode_not_injective` (Modul `BoundaryTopology.BinaryEncoding`, Z. 176), `Ray.encode_letter_choice_dependence` (Modul `TreeAnalysis.PrimitiveDataScope`, Z. 145).

Für die *eine* injektive Umbenennung $\sigma$ und eine *gegebene* Codierung $E_c$ gilt $E_c(\sigma\circ r)=E_c(r)$ für alle $r$ genau bei $\sigma(c)=c$. Die Injektivität schließt aus, dass ein anderes Zeichen nach $c$ gelangt. Damit hat man drei getrennt geprüfte Symmetriebedingungen im selben Alphabet. Die Wirkung auf den rationalen Quotienten ist stets trivial. Die gegebene Strahlcodierung verlangt die Fixierung ihres Positivzeichens. Eine äquivariante rationale Adresssektion verlangt zwei verschiedene Fixbuchstaben. Das Vertauschen zweier Zeichen eines dreibuchstabigen Alphabets bei festem dritten Zeichen realisiert die mittlere Möglichkeit.

**Kleinster Formalisierungsschritt**

Die Gleichheit der beiden Zifferntests für eine injektive Umbenennung mit festem Positivzeichen beweisen.

Quellbelege in Rev10 sind `LocalStar.Prov.mk_mapA_self` (Modul `LocalStar.ProvenanceTransfer`, Z. 111), `Ray.encode_all_l1` (Modul `TreeAnalysis.PrimitiveDataScope`, Z. 121), `LocalStar.Prov.mk_ofFrac_canonQ` (Modul `LocalStar.ProvenanceData`, Z. 212).

### B27.1 · Alle Zählprofile in einer Präsentationsfaser

Bei gegebener Kindrichtung besteht das exakte Bild der Vorwärts- und Rückwärtszählung über der Nichtnull-Normalform $(u,v)$ aus allen Paaren $(|u|+k,|v|+k)$ mit $k\geq0$. Die Notwendigkeit liefert der vorhandene Bilanzsatz. Die Normalform selbst realisiert $k=0$. Jede eingefügte neutrale Schleife $R_c S_c$ erhöht beide Zähler um eins. Über der Nullauswertung sind wegen der Absorption sämtliche Zählerpaare möglich. Bei Arität null ist jedes Profil $(0,0)$. Der Zählüberschuss rekonstruiert weder die Klammerung des Rohterms noch die Schrittzahl eines beliebigen Relationsbeweises.

**Kleinster Formalisierungsschritt**

Die beiden Generatorzähler der Normalform nfTerm u v durch Rekursion über die Wörter bestimmen.

Quellbelege in Rev10 sind `LocalStar.PresentedPrefix.cancellation_balance` (Modul `LocalStar.PresentedPrefixHistory`, Z. 69), `LocalStar.PresentedPrefix.evalRaw_nfTerm` (Modul `LocalStar.PresentedPrefixEquivalence`, Z. 123), `LocalStar.PresentedPrefix.zero_class_unbalanced` (Modul `LocalStar.PresentedPrefixHistory`, Z. 142).

### B02.1 und P31.1 · Was sich aus der Topologie eines Strahlraums zurücklesen lässt

Im verwurzelten Labelstrahlraum $\mathrm{RayOmega}$ ist die Eigenschaft „sämtliche Zeichen von $r$ liegen in einer festen endlichen Alphabetstufe“ durch keinen endlichen Präfix festgelegt. Zu jedem Wort gibt es eine Fortsetzung mit konstantem Nullschwanz und eine mit unbeschränktem Diagonalschwanz. Unter ebenenabhängigen Kindpermutationen kann die Eigenschaft wechseln. Genauer erhält eine Familie $P_n$ alle beschränkten Strahlen in Vorwärtsrichtung exakt dann, wenn für jeden festen Buchstaben $c$ die Folge $P_n(c)$ beschränkt ist. Konstante Strahlen erzwingen die Bedingung. Für die Rückrichtung reicht das Maximum der Schranken über die endlich vielen Eingabezeichen. Für Invarianz in beiden Richtungen prüft man auch die inverse Familie. Die ebene Varianz betrifft hier die angegebene Wortwirkung. Der globale Ω-Response hat zusätzliche Struktur.

**Kleinster Formalisierungsschritt**

Die Darstellung in einer endlichen Alphabetstufe mit einer gemeinsamen strikten Schranke aller Zeichen identifizieren.

Quellbelege in Rev10 sind `RayOmega.ofFinite` (Modul `TreeFoundation.InfiniteRays`, Z. 93), `Ray.rayOf_tail` (Modul `BoundaryTopology.Cylinders`, Z. 147), `RayAutomorphism.rayAct_swapPerm` (Modul `TreeFoundation.RayAutomorphism`, Z. 197).

Für jedes Alphabet $\alpha$ ist $\mathrm{Ray}\,\alpha$ in der projektinternen Präfixtopologie genau dann kompakt, wenn es eine endliche erschöpfende Buchstabenliste gibt **und** das Fan-Prinzip gilt. Das Prinzip verlangt für jede Menge endlicher Wörter, die jeden Strahl an irgendeinem Präfix trifft, eine für alle Strahlen gemeinsame obere Treffertiefe. Die offenen Einbuchstabenzylinder liefern aus Kompaktheit die benötigte endliche Liste. Ein konstanter Strahl zeigt, dass sein Buchstabe in ihr vorkommen muss. Im Rückweg liefert der Kopf einer nichtleeren Liste das Startzeichen des Bestandssatzes. Bei leerer erschöpfender Liste gibt es keine Strahlen. Auch das Fan-Prinzip allein erzwingt die Beschränktheit jeder Funktion $f:\alpha\to\mathrm{TreeN}$. Dazu dient die Bar, die einen Strahl bei einer Präfixlänge größer als $f(r(0))$ trifft. Für $\alpha=\mathrm{TreeN}$ widerlegt die Identität diese Schranke.

**Kleinster Formalisierungsschritt**

Auf die Einbuchstabenzylinder die vorhandene Definition offener Kompaktheit anwenden und die extrahierte Liste an konstanten Strahlen prüfen.

Quellbelege in Rev10 sind `Topology.Compact` (Modul `BoundaryTopology.TopologicalObstructions`, Z. 40), `RayUniform.compact_of_fan` (Modul `LocalStar.PrefixUniformCompletion`, Z. 286), `RayUniform.fan_of_compact` (Modul `LocalStar.PrefixUniformCompletion`, Z. 184).

## 3 · Konstruktive Stärke von Abschlüssen und Beobachtungen

### P89.1 und P93.1 · Zwei verschiedene Auswahlfragen am selben rationalen Träger

Der vorhandene Beweis für `TrackedFlowData b` nimmt `SequenceLifting QStar` und `ChoiceNN` an. Für genau diese Konklusion lassen sich beide Voraussetzungen entfernen. Der rationale Quotient `BaryPtE b` besitzt einen surjektiven Decoder. Für festes $x$ ist die Aussage „der $n$-te decodierte Punkt hat Abstand null zu $x$“ entscheidbar. Der Abstand ist rational und separiert die Klassen. Die vorhandene terminierende Suche mit einem Existenznachweis liefert einen Code und damit eine Repräsentantensektion relativ zu diesem Decoder.

Wende die Sektion auf die Glieder eines bereits vorliegenden Cauchy-Namens $p$ an. Die endliche Stütztiefe des passend über den Modulus von $p$ ausgewählten Glieds liefert den Tail-Modulus. Zugleich gibt `coordSeq p` für alle Kanten gemeinsam die reellen Koordinatennamen. Die Aussage pro Abschlusspunkt verlangt eine Proposition und gestattet Quotienteninduktion. Das vorhandene Bildkriterium sowie Isometrie und Injektivität ergeben folglich informell für **jede Arität** eine isometrische Bijektion von `TrackedFlowQ b` auf `BaryComplete b`. Offen bleibt die neue Lean-Beweiskette. Eine Auswahl von Cauchy-Namen für beliebige reelle Klassen wird dabei nicht konstruiert.

**Kleinster Formalisierungsschritt**

Den Bool-Test auf rationale Distanz null und die Rechtsinverse des Decoders beweisen.

Quellbelege in Rev10 sind `LocalStar.SComplex.baryDecode_surj` (Modul `LocalStar.BarycentricChoiceCodes`, Z. 346), `LocalStar.Scalar.searchFirst_spec` (Modul `LocalStar.ScalarSearch`, Z. 105), `LocalStar.SComplex.coordTailMod_of_reps` (Modul `LocalStar.BarycentricFlowCauchy`, Z. 454), `LocalStar.SComplex.TrackedFlowQ.toPoint_surjective_iff` (Modul `LocalStar.BarycentricFlowCauchy`, Z. 2494).

Die allgemeine Auswahlrelation `BaryChoice b` hat eine andere Stärke. Bei gegebenem Kind $c$ gilt informell $\mathrm{BaryChoice}(b)\leftrightarrow\mathrm{ChoiceNN}$. Eine Sektion schickt $n$ auf den rationalen Punkt am Ende einer $n$-schrittigen Kette entlang $c$. Der Wurzelabstand ist die eingebettete Zahl $n$. Die konkrete kleinste archimedische Suchschranke `TreeQ.archQ` liest $n$ exakt zurück. Dadurch entsteht die für die Rückrichtung erforderliche Retraktion auf `TreeN`. Für $b=0$ ist der rationale Punkteträger einelementig und `BaryChoice` folgt unmittelbar. Eine beliebig gewählte archimedische *Ober*schranke hätte die Retraktionsgleichung nicht gerechtfertigt.

**Kleinster Formalisierungsschritt**

Für die konkrete Suche archQ(natCast n)=n aus Minimalität und strikter Monotonie der Einbettung ableiten.

Quellbelege in Rev10 sind `LocalStar.SComplex.baryChoice_of_choiceNN` (Modul `LocalStar.BarycentricChoiceCodes`, Z. 367), `LocalStar.SComplex.bdist_root_chain` (Modul `LocalStar.BarycentricInfiniteSupport`, Z. 212), `TreeQ.archQ` (Modul `TreeAnalysis.RationalOrder`, Z. 282).

### P39.1 · Vollständigkeit ist auf einer markierten Ω-Kante bereits eine skalare Frage

Fixiere auf Achse null einen Anker $v$ und eine primitive Kante $(v,c)$. Betrachte Folgen mit **mitgeliefertem** Energie-Cauchy-Modulus. Starke Konvergenz für alle Folgen, deren Gradienten auf dieser einen festen Kante getragen sind, ist äquivalent zur projektinternen `TreeR.UnrestrictedCompleteness QStar`. Dieselbe Stärke hat das entsprechende Prinzip für einen vorgegebenen gemeinsamen endlichen Gradiententräger. „Unrestricted“ im vorhandenen Namen umfasst hier Folgen von reellen Klassen mit vorgegebenem Cauchy-Modulus.

Die Richtung von den Skalaren zum endlichen Träger liegt in Rev10 vor. Umgekehrt setzt man eine beliebige skalare Folge $f_n$ als Ein-Kanten-Potential mit Amplitude $-f_n$ ein. Ihr markierter Drop ist $f_n$, alle übrigen sind null. Für die Differenz $d$ liefert der Eingangsmodulus $d^2\leq\varepsilon^2\leq\varepsilon$, also die erforderliche Energieschranke für jede duplikatfreie Probe. Der Drop des starken Grenzwerts liefert einen skalaren Grenzwert. Eine wechselnde endliche Stütze pro Folgenglied wäre ein größerer Geltungsbereich. Die Hinrichtung des Bestandssatzes deckt ihn nicht ab.

**Kleinster Formalisierungsschritt**

Eine modulierte skalare Cauchyfolge mit demselben Modulus auf die markierte Einheitskante einbetten.

Quellbelege in Rev10 sind `LocalStar.Rootless.omegaOneEdgeReal_energy_upper` (Modul `Rootless_Global.G295OneEdgeExactGlobalEnergy`, Z. 13), `LocalStar.Rootless.omegaPinnedRealStrongConverges_edgewise` (Modul `Rootless_Global.G0j48StrongToEdgewiseConvergence`, Z. 38), `LocalStar.Rootless.omegaPinnedRealEnergyCauchy_finiteSupport_strongExists_of_scalarComplete` (Modul `Rootless_Global.G0j57FiniteSupportScalarClosure`, Z. 138).

### B03.1 · Drei logisch verschiedene Aussagen über ungleiche Strahlen

Auf einem entscheidbaren Alphabet mit zwei verschiedenen Zeichen bezeichne $\Delta(r,s)$ die **positive** Aussage $\exists n,\ r(n)\ne s(n)$. Für alle Strahlenpaare erhält man folgende Äquivalenzen. Die Disjunktionen und Existenzen stehen in `Prop`.

| Forderung für alle $r,s$ | Logische Stärke | Bereits vorhandene analytische Entsprechung |
|---|---|---|
| $r\ne s\Rightarrow\Delta(r,s)$ | Markovs Prinzip | Inverse für jedes von null verschiedene Element von `TreeR QStar`. |
| $r=s\ \lor\ r\ne s$ | WLPO | Propositionale Entscheidung „null oder ungleich null“. |
| $r=s\ \lor\ \Delta(r,s)$ | LPO | „Null oder durch einen positiven Abstand von null getrennt“. Für die verzögerte Ω-Cutfamilie aus G206 existiert für jede Bool-Folge ein Modulus. |

Der Bool-Test auf Buchstabenungleichheit überträgt jede Strahlfrage auf eine Bool-Folge. Umgekehrt kann jede Bool-Folge durch zwei verschiedene Buchstaben dargestellt und mit einem konstanten Strahl verglichen werden. Für ein *beliebiges vorgelegtes Paar* genügt schon die entscheidbare Alphabetgleichheit, um die dritte Disjunktion mit der Existenz eines Modulus genau der zugeordneten verzögerten Schnittkette zu identifizieren. Die Äquivalenz setzt keines dieser Prinzipien als gültig voraus. Ein leerer oder unärer Träger kann die allgemeine Rückübersetzung von Bool-Folgen nicht leisten.

**Kleinster Formalisierungsschritt**

Für den Differenztest eines Strahlpaars „alle falsch“ mit Gleichheit und „ein Treffer“ mit positiver Unterscheidbarkeit identifizieren.

Quellbelege in Rev10 sind `Ray.not_not_diff_of_ne` (Modul `BoundaryTopology.PrefixTopology`, Z. 102), `TreeR.inv_iff_markov` (Modul `TreeAnalysis.ApartnessStrength`, Z. 349), `LocalStar.Rootless.omegaDelayedCutChain_modulus_iff_decision` (Modul `Rootless_Global.G206MonotoneModulusScope`, Z. 201).

## 4 · Algebra unter angegebenen Symmetrien

### B34.1 · Ein alternierendes Produkt unter allen Kindpermutationen

Für jede endliche Arität sei $V_b$ der Nullsummenraum im rationalen Kinderkoordinatenraum $W_b$. Jede alternierende bilineare Abbildung $V_b\times V_b\to W_b$, die unter allen Kindtranspositionen in der gewöhnlichen Koordinatenwirkung äquivariant ist, verschwindet. Damit ist auch eine nichtinvertierbare nichttriviale Abbildung mit diesem Ziel ausgeschlossen.

Die Basisdifferenzen $e_i-e_k$ spannen den Nullsummenraum. Jede der drei Transpositionen in einem Dreieck $i,j,k$ negiert den Wert auf $(e_i-e_k,e_j-e_k)$. Für jede Zielkoordinate gibt es darunter eine Transposition, die diese Koordinate fixiert. Über den Projektrationalen folgt aus $z=-z$ das Verschwinden der Koordinate. Die Fälle $b=0,1,2$ folgen unmittelbar aus dem Null- bzw. eindimensionalen Quellraum. Das vorhandene vierstellige Kreuzprodukt hat einen Vorzeichentwist im Ziel und kann deshalb nichttrivial sein. Lässt man die Alternierung weg, ist bereits das komponentenweise Produkt eine Gegenprobe.

**Kleinster Formalisierungsschritt**

Die Vorzeichenwirkung dreier Transpositionen auf den Wert einer alternierenden Bilinearabbildung an zwei Basisdifferenzen formalisieren.

Quellbelege in Rev10 sind `ChildModule.tv_span` (Modul `DimensionFoundation.TransverseBasis`, Z. 141), `LocalStar.Zorn.crossTT_push` (Modul `LocalStar.ZornPerm`, Z. 312).

### B08.1 und B35.1 · Was vom Zorn-Produkt in anderen Darstellungen erhalten bleibt

Im vorhandenen Vier-Kind-Zornprodukt ist ein expliziter Assoziator $u=(xy)z-x(yz)$ in Koordinaten diagonal mit Einträgen $-1,+1$. Daher ist $u^2=1$. Eine additive und multiplikative Abbildung $F$ in einen assoziativen Ring erfüllt $F(u)=0$, folglich $F(1)=F(u^2)=0$ und $F(z)=0$ für jedes $z$. Weder Einserhaltung noch Injektivität werden benötigt.

Die Additivität ist eine wesentliche Grenze. Die Norm ist multiplikativ und liefert auf dem tatsächlichen globalen Haar-Träger die Wirkung „skaliere um $N(z)$“. Auswerten an einer Einheitskante und Paaren mit derselben Kante zeigt, dass zwei solche Operatoren genau bei gleichem Normwert übereinstimmen. Die Wirkung bewahrt also ein genau benanntes Quotientenmerkmal. Eine getreue Darstellung des vollen Produkts gewinnt man damit nicht.

**Kleinster Formalisierungsschritt**

Mit den vorhandenen Koordinaten des Assoziators dessen Quadrat als oneZ ausrechnen.

Quellbelege in Rev10 sind `LocalStar.Zorn.assoc_witness` (Modul `LocalStar.ZornProperties`, Z. 165), `LocalStar.Rootless.omegaHaarZorn_no_faithful_composition` (Modul `Rootless_Global.G574HaarLocalAlgebraObstruction`, Z. 12), `LocalStar.Zorn.normZ_mul` (Modul `LocalStar.ZornProperties`, Z. 86).

Für die vorhandene Familie `zmulSZ λ μ` ist Normkomposition genau bei $\lambda\mu=1$ bewiesen. Dieser Parameterbereich bildet informell eine einzige Isomorphieklasse unter rational-linearen, norm- und einserhaltenden Produktisomorphismen. In Zorn-Koordinaten skaliert $A_t=\operatorname{diag}(t,1,1)$ die Vektorkomponente, $A_t^{-T}$ die Kovektorkomponente. Das transportiert die Parameter zu $(\lambda/t,\mu t)$. Bei $t=\lambda$ entsteht das Standardprodukt. Umgekehrt zieht ein normerhaltender Produktisomorphismus die Normkomposition des Standardprodukts zurück. Bei fest beschrifteten Koordinaten unterscheiden sich beispielsweise $(2,1/2)$ und $(1,1)$. Eine Kindumbenennung kann diesen Unterschied nicht ausgleichen. Normisometrie, Kindpermutation und Eichung der Parameter haben hier drei verschiedene Bedeutungen.

**Kleinster Formalisierungsschritt**

Die Parameter-Transportformel des Diagonalwechsels in den vorhandenen acht Koordinaten beweisen.

Quellbelege in Rev10 sind `LocalStar.Zorn.zmulSZ_composition_iff` (Modul `LocalStar.ZornProperties`, Z. 203), `LocalStar.Zorn.toZ8_zmulSZ` (Modul `LocalStar.ZornProduct`, Z. 377), `LocalStar.Zorn.actZ_zmulSZ` (Modul `LocalStar.ZornPerm`, Z. 341).

## 5 · Reichweite der Prüfung

Aus dem unveränderten Rev10-Projekt wurden alle 1.420 Lake-Module einschließlich der 117 optionalen Module gegen ihren Quellhash geprüft. Der Hostexport enthält 32.062 Projektkonstanten, darunter 20.291 Theoreme. Über alle Konstanten ergeben sich 234.536 verschiedene gerichtete Vorkommen im Typ und 389.329 im Wert oder Beweisterm. Werden Typ und Wert je Konstantenpaar vereinigt, sind es 422.332 direkte Verbindungen. Die 4.316 Importkanten beantworten eine andere Frage. Der azyklische Importgraph hat fünf Wurzeln und maximale Tiefe 292.

| Physische Schicht | Module | Konstanten | Theoreme | Mathematische Blätter |
|---|---:|---:|---:|---:|
| Foundation | 54 | 2.847 | 1.609 | 1 |
| GlobalOmega | 251 | 2.661 | 1.725 | 25 |
| LocalStars | 317 | 16.319 | 10.136 | 5 |
| Interdisciplinary | 32 | 903 | 524 | 4 |
| Interfaces | 613 | 7.732 | 5.218 | 81 |
| Research | 15 | 547 | 327 | 1 |
| Pending | 1 | 1 | 1 | 0 |
| Verification | 137 | 1.052 | 751 | 0 |

Für die Spalte „Mathematische Blätter“ wurden `Verification` und `Pending` aus dem Importgraphen ausgeblendet. Ein Blatt ist ein verbleibendes Modul ohne Importeur in diesem Teilgraphen. Insgesamt sind es 117 solche Blätter. Im gesamten Importgraphen einschließlich der Audit- und Testimporte gibt es 107 Module ohne Importeur. Das optionale Modul `Rootless_F0_A1.FiniteResponseBridge` wurde gesondert in B12.5 berücksichtigt. Es belegt die Schur-Vorwärtsrechnung für `FTree` unter einem gültigen Eliminationsplan.

Die sechs Untersuchungen betrafen fundamentale Wort- und Zahlträger, konstruktive Grenzobjekte, lokale Algebra, globale Responseprobleme, Gegenbeispiele sowie die Suche anhand der tatsächlichen Deklarationskanten. Gegenprüfungen griffen insbesondere die Fixpunktkriterien, den Einsatz von Wahl, die Orientierung von Kantendifferenzen und die Invertierbarkeit des geerdeten Randblocks an. Die Karten verweisen auf **250 unterschiedliche Deklarationen in 113 Modulen** und belegen **150 ausgewählte direkte Typ- oder Termkanten**. 41 dieser Module stehen in keiner expliziten Modulliste der 70 Forschungsfäden von Rev10. Das ist ein Vergleich der Listenfelder. Historische Erwähnungen können darüber hinausgehen.

**Wie die Abhängigkeiten gelesen wurden.** Der bisherige bedingte `TrackedFlowData`-Beweis erreicht `searchFirst_spec` bereits über `realFlowRep_of_lifting` und `decWord_encWord`. Seine vollständige Hülle im exportierten projektinternen Typ-/Termgraphen umfasst 1.079 Konstanten einschließlich der Ausgangsdeklaration. Sie erreicht `baryDecode_surj` nicht. Ein anderer Beweis, `baryChoice_of_choiceNN`, verwendet diesen Decodersatz unmittelbar. Die neue Kombination nutzt den Decoder zusammen mit der entscheidbaren rationalen Distanz. Ein zweites Beispiel ist der Zorn-Ausschluss für treue Komposition. Sein tatsächlicher Term führt über `not_associative` zum konkreten Assoziatorzeugen. Die neue Verschärfung nutzt zusätzlich dessen Quadrat. Neun solche Vergleichsabfragen sind mit eindeutigen Start- und Zieldeklarationen in der Registry gespeichert und reproduzierbar.

Das Inventar erfasst den gesamten Lake-Bestand. Die fachliche Detailprüfung betrifft die dokumentierten Verbindungen. Aus Zahlen der Indexeinträge, Importwegen oder ausbleibenden Treffern lässt sich keine Vollständigkeit aller möglichen mathematischen Beziehungen ableiten. Jede behauptete mathematische Notwendigkeit in diesem Bericht beruht auf einer Rückrichtung oder einer konkreten Gegenprobe.

### Ausgeführte Kontrollen

| Kontrolle | Ergebnis | Aussagebereich |
|---|---|---|
| `woerter.py` | 6.900 zulässige unäre Tiefentripel, 588 Rohbruchproben, 152 Permutationen | Abgleich der Ausschlüsse und expliziten Zeugen. Der Permutationstest prüft eine endliche Nullfaser. |
| `cuts.py` | 38.880 Kantengleichungen, 6.400 Operatorvergleichsprofile, 19.200 Kommutationsproben | Vier Knoten, drei Kanten, 40 Listen, vier Anker. |
| `green.py` | 700 geerdete Inversen, 13.326 erste und 10.614 zweite Differenzen, 41.612 Hüllenkantenprüfungen | Alle 145 gelabelten Bäume mit zwei bis fünf Knoten. Gesonderte Gegenproben mit gemischten Ladungen und einem Dreieck. |
| `dtn.py` | 9.852 punktierte Terminalmengen mit mindestens zwei Terminals, 700 Einzelterminalfälle, 572.144 Codepaar- und 56.967 Nachbarschaftsvergleiche | Der Rekonstruktor erhält nur die exakte Randmatrix, Terminalnamen und Anker. Erst danach wird mit dem Testbaum verglichen. |
| `zorn.py` | 25 symbolische Identitäten, Assoziatorquadrat, 46.233 Permutationen für $b=1$ bis $8$ | Exakte rationale bzw. symbolische Rechnungen. Mit Vorzeichentwist ergibt die positive Kontrolle bei $b=4$ Dimension eins. |

Der zugehörige Prüfbericht HOSTPRUEFUNG_REV10_CLAUDE.md nennt für das ausgeführte Vollprojekt den verkürzten Hash a938f59d…f480. Er stimmt mit dem lokal berechneten Paketdigest überein. Ein separater Vergleich mit einer zweiten gebauten R188-Umgebung wurde laut diesem Bericht nicht ausgeführt. Die Hostprotokolle des 20. November 2026 melden einen erfolgreichen Default-Build (1.535 Jobs), alle 231 Bibliotheken (1.652 Jobs), die vier Audit-Targets (1.397 Jobs) und Annahme durch den Default-Kernel. Der bekannte Linterhinweis in G704 betrifft `zero_mul`. Der Research-Fail-Closed-Audit erfasst 853 Module und 10.396 Konstanten. Für die Gesamtumgebung führt `lake check` auch `Classical.choice` auf. Der zusätzliche Hostscan ordnet die 22 betroffenen Konstanten fünf Audit-Modulen zu. Die zugrunde liegenden Mathematikquellen stimmen mit Rev10 byteweise überein. Hier wurden die statischen Prüfungen und die fünf Modelle ausgeführt. Der Host benutzte Lean 4.35.0 mit Commit eb6cafb7290e8bd5f2937522d8d804f58f02bafc und Lake 5.0.0-src+eb6cafb. Die Projektversion wird durch den Archivhash bezeichnet. Für die neuen mathematischen Zusammenführungen gibt es noch keinen lokalen Kernelbeweis.

### Forschungsregistry und Paket

Alle 70 T- und 39 B-Identifikatoren sowie P01 bis P88 sind erhalten. P89 bis P93 erfassen die präzisierten Voraussetzungen zur Flussdarstellung, Kommutativität, Idempotenz, Tripelstruktur und baryzentrischen Auswahl. Eine Befundkarte steht einmal unter `phase_ii` beim zuständigen B- oder P-Eintrag. Das Feld `phase_ii_refs` verbindet sie mit weiteren Fäden. Jede Karte führt die Voraussetzungen, den Beweis, die Gegenprobe, volle Namen, Modul, Quellpfad, Zeile, ausgewählte Typ-/Termkanten, den Erkenntnisstatus und die nächste Beweispflicht auf. Der Bericht ist eine Lesefassung dieser Registry.

Das Vollprojekt enthält die Modulabdeckung, den ursprünglichen Hostbeleg, das Rev10-Basismanifest, den Dateivergleich und die ausführbaren Modelle. `python3 -B CLEAN_VERIFY.py` prüft das neue Manifest, die Herkunft der Lake-Quellen und die Konsistenz der Forschungsbelege. Das bestehende `CLEAN_HOST_CHECK.sh` bleibt der Einstieg für eine erneute Lean-Hostprüfung.

| Referenz | SHA-256 |
|---|---|
| Eingangsarchiv R188 Clean Rev10 | `a938f59d9c007bf5ded98cdddad58c31dce7f83bc9b5ea5b00abc2188e1cf480` |
| Mitgeliefertes Rev10-Hostarchiv | `d2b304f2c965ebb316c40e76eb0ac040eb704bd8d572321120bd8691811e1e52` |
| Ausgewerteter deklarationsgenauer Hostexport | `fdad5b409304b5a472a056d1fb67d7ec88e265ad2f2fa193105ce52b61edb726` |
| Forschungsregistry Rev11 | `59480472ab06f3fc0f39b99e78d3df899a6fc2fc418732f1e082daf603822a59` |
