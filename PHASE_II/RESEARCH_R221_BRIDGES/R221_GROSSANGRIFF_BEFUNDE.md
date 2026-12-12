# CNNA R221 – Großangriff: Response-Dualität, Historien, Clifford/Split, Lorentz und Spektrum

**Basis:** R220 (aktiver aktueller Kernelgraph). **Scope:** Bestandsprüfung, exakte unabhängige Algebra, neun neue Lean-Kandidaten. Keine Änderung mathematischer Produktivquellen. **Neuer Kernelstatus:** ungeprüft – in dieser Umgebung fehlen Lean und Lake.

## 1. Gefundene Originalschnittstellen – keine Parallelkonstruktion

| Achse | Bereits vorhandener Träger / Satz | Was das tatsächlich leistet | Offene Verbindung |
|---|---|---|---|
| Endlicher Response-Dual | `G175:omegaRelativeDtNValue_separates`, `G198:omegaRelativeResponseFunctional_injective`, `G198:OmegaRepresentedResponseDual` | Nichtausgeartete relative DtN-Paarung, injektive Repräsentation. `OmegaRepresentedResponseDual.source` ist selbst ein `OmegaRelativeBoundary`-Element | Surjektivität auf **einen präzise definierten algebraischen Dual** über QStar; erst danach Vergleich mit stetigem Energiedual |
| Abstrakte Komplex-/Split-Paarung | `G107:SignedResponseIso`, `.complex_square`, `.split_square`, `.complex_split_anticommute`, `.split_fixed_iff_graph` | Ein abstraktes inverses Potential-/Dualpaar trägt J²=−I, S²=I, JS=−SJ | Konkrete *nicht nur verpackte* Dualabbildung instanziieren; geeignete Topologie und Energieverträglichkeit |
| Nichttriviale P55-Mode | `ConsolidatedR96.P55Closed:r96E_P55` | Unbedingte G571-Eigenmode mit U≠0, λ=1/8, hostgeprüft | G590/G572 explizit instanziieren (neun Lean-Kandidaten im Paket, noch kein neuer Host-PASS) |
| Intrinsische komplexe Modenebene | `G571`, `G572`, `G590` | J²=−I und Koordinateninjektivität auf der konkreten Modenebene; Isometrie/Schiefadjungiertheit in angegebenem Bereich | Quantitative Koordinatennorm und positive hermitesche Paarung; keine automatische globale Komplexifizierung |
| Historien | `G688:r181History_two_adjoint`, `G716` | Beweis-/Wertreihenfolge, Adjungierung und eingeschränkte Energieerhaltung auf deklarierten Trägern | Nachweis eines gemeinsamen Wirkungsraums, J-Verträglichkeit, gegebenenfalls unitär/antiunitär |
| Lorentz-Response | `LocalStar.PLie:b13x_full_gram` | Konkrete nicht ausgeartete lokale Gramform diag(5/4,−1,−1,−1) | Echte Abbildung in globale Haar-Energie mit beiden Formen, nicht nur Matrix-Ähnlichkeit |
| Split-Lie/Zorn | `G662`, lokale Zorn- und Lie-Dateien | Algebraische Kommutator-/Derivationsstrukturen auf eigenen endlichen Trägern | Dargestellte, wohldefinierte Wirkung auf Haar- oder Dualträger, Adjungierte, Trägererhaltung |
| Skalare/äußere Komplexifizierung | `G637:r173RotationCoord`, `G681:R180ComplexVector`, `G674:r179ExternalComplexPair` | Algebraischer Paarträger und komplex-bilineare Paarung; letztere ist **nicht positiv hermitesch** | Positive hermitesche Form, Skalar-Apartness/Inversion, (konstruktive) Vervollständigung |
| Spektrum | G551–G556, G571/G572, G590, P55, G708 | Reelle orthogonale Projektionen und eine komplexe Mode; `G708:r185Expr_no_global_complex` schließt eine bestimmte endliche Operatoralgebra als Träger eines globalen J aus | Komplex-lineare Operatoren auf einem bewiesenen komplexen Träger, erst danach Funktionalkalkül/Spektralmaß |

**Aktueller Kernelgraph (R220):** Der reine `V`-Vorfahrenkegel von `LocalStar.Rootless.r96E_P55` enthält 3.215 Namen (3.011 mit exportierter Modulzuordnung). G449 kommt mit 20, G464 mit einem und G575 mit fünf V-Vorfahren vor. G107, G198, G599, G662, G674, G688 und die B13-Lorentzmodule kommen **nicht** als V-Vorfahren des P55-Beweises vor. Das beweist nur die bisherige Beweisverwendung, **nicht** die Unabhängigkeit oder Unmöglichkeit ihrer Verbindung. Zahlen sind aus `CURRENT_KERNEL/graph.tsv` neu berechnet und im mitgelieferten `R221_KERNEL_BEFUND.json` nachvollziehbar.

## 2. Exaktes Strukturhindernis: Split-Antikommutation gegen Lorentz (1,3)

**Mathematisches Lemma (informell bewiesen):** Sei V endlichdimensional über einem geordneten Körper (insbesondere Charakteristik ≠ 2), J²=−I, S²=I und JS=−SJ. Dann gibt es die direkte Summe V=V₊⊕V₋ mit V±=ker(S∓I); J induziert inverse lineare Bijektionen V₊↔V₋. Folglich **dim V₊=dim V₋**. Ist E positiv definit und S E-selbstadjungiert, so hat g(x,y)=E(x,Sy) die **neutrale Signatur (n,n)** auf V mit dim V=2n.

Die lokale B13-Form besitzt dagegen auf dem vierdimensionalen Träger die Gram-Matrix diag(5/4,−1,−1,−1) und Signatur (1,3). **Deshalb kann derselbe S auf diesem Träger nicht zugleich die E-selbstadjungierte Fundamental-Symmetrie der B13-Form sein, wenn er mit einer invertierbaren J-Struktur antikommutiert.**

Das ist **kein** Ausschluss einer Lorentzgeometrie, einer komplexen Darstellung auf anderem Träger oder einer nichtkanonischen Einbettung. Eine solche Verbindung müsste eine andere S-Wahl, einen Unter-/Erweiterungsträger oder eine andere Paarung verwenden. Wichtig: die allgemeine unbedingte Trägeridentifikation wurde hier **nicht** vorweggenommen.

**Unabhängige exakte Rechenprüfung:** Für D=diag(2,3) auf V=Q² und D*=Q² wird im Potential/Dual-Doppelraum

J = [[0,−D⁻¹],[D,0]], S = [[0,D⁻¹],[D,0]], E = diag(D,D⁻¹)

berechnet. Exakt gilt J²=−I, S²=I, JS=−SJ, JᵀEJ=E und SᵀES=E. Die Form ES ist nichtausgeartet mit Signatur (2,2), nicht (1,3). Dies ist ein **Modell**, keine neue Identifikation der Omega-DtN-Abbildung mit D.

## 3. Exakte P55-Modellmatrix und Spektralrigidität

Wähle reelle orthogonale Rang-eins-Projektionen

P=diag(1,0), Q=(1/8)[[1,√7],[√7,7]].

Dann P²=P, Q²=Q, PQP=(1/8)P. Mit dem normalisierenden Faktor r=8/√7 gilt

J=r(PQ−QP)=[[0,1],[−1,0]], S=2P−I=diag(1,−1), J²=−I, S²=I, JS=−SJ.

Der reelle Kompressionsoperator T=PQP besitzt auf der Ebene die Matrix diag(1/8,0), aber **[T,J]≠0**. Daher ist er **kein komplex-linearer Operator relativ zu diesem intrinsischen J**.

Mehr noch: Eine beliebige reell-lineare 2×2-Matrix A, die mit J kommutiert, hat notwendig die Gestalt A=[[a,b],[−b,a]] (mit dem hier gewählten J). Ist A zudem bezüglich der euklidischen Energieform selbstadjungiert, so muss b=0 gelten. Es bleibt **A=aI**. Das ist ein exakter algebraischer Satz: Auf der **eindimensionalen komplexen P55-Ebene** kann ein komplex-linearer selbstadjungierter Operator nicht zwei verschiedene komplexe Eigenwerte besitzen. Der vollständige allgemeine Spektralsatz ist eine andere Frage auf größeren Trägern.

Die exakte Rechnung bestätigt außerdem PQ≠QP und (PQ)ᵀ=QP. Die Reihenfolgeinformation ist mathematisch real, darf aber nicht ohne Beweis mit den spezifischen G688-Historien gleichgesetzt werden.

## 4. Äußere komplexe Paarung: G674 ist keine positive hermitesche Form

Für E als reelle positive Haar-Paarung lautet die in `G674:r179ExternalComplexPair` definierte komplex-bilineare Paarung

B((u,v),(x,y)) = (E(u,x)−E(v,y), E(u,y)+E(v,x)).

Für (u,v)=(0,w) mit E(w,w)>0 gilt B((0,w),(0,w))=(−E(w,w),0). Keine positiv definite hermitesche Form.

Für eine im ersten Argument komplex-lineare hermitesche Paarung auf dem **vorhandenen** Paarträger `R180ComplexVector` wäre vielmehr zu prüfen:

H((u,v),(x,y)) = (E(u,x)+E(v,y), E(v,x)−E(u,y)).

Dann gilt H(z,z)=(E(u,u)+E(v,v),0) und die imaginäre Diagonale ist null. Die algebraischen Aussagen können über G550/G554/G637 aufgebaut werden. Vollständigkeit ist gesondert zum R78-Modulusbegriff nachzuweisen; allgemeine Division benötigt bei TreeR Apartness, nicht bloß Negation von Gleichheit.

## 5. Forschungsfragen als präzise Beweispflichten

### BR221-DUAL — DtN ↔ Energie-Riesz

**HYPOTHESE:** Für kompatible Terminaldaten kann die durch `G198:omegaRelativeResponseFunctional` repräsentierte endliche lineare Form mit einer Energiepaarung von **tatsächlich existierenden** globalen Extensionspotentialen identifiziert werden.

**Abhängigkeiten:** G175, G194, G198, G550, Trace-/Rebase-Sätze; Definition der Bildklasse, korrekter Terminals-/Ankerbereich. **Gegenhypothese:** Die Bildklasse ist wegen TailTightness, Restriktion oder fehlender Globalerweiterung echt kleiner. **Nächster Satz:** erst eine kommutative *endliche* Paarungsgleichung mit vollständig getypten Extensions; nicht sofort Surjektivität auf den globalen stetigen Dual behaupten.

### BR221-P55 — existierende intrinsische komplexe Ebene

**HYPOTHESE:** Der konkreten P55-Mode lassen sich die vollständigen G590-/G572-Spezialsätze ohne Modehypothese zuordnen. **Beweisidee:** `r96E_P55 o` liefert die Hypothese, G590/G708 tragen die Folgesätze. **Lean-Arbeit:** neun kleine Kandidaten, darunter `r221_signed_complex_plus_to_minus`, `r221_P55_complex_square`, `r221_P55_split_square`, Koordinateninjektivität, J-Nichtkommutant, Energiegleichheit und negative Split-Eigengraphen. **Status:** mathematisch aus vorhandenen Signaturen abgeleitet, **noch kein Lean-Kerneltest**.

### BR221-HIST — Historienoperatoren auf demselben Träger

**HYPOTHESE:** Für konkrete historische Response-Operatoren kann eine Wirkung auf der P55-Ebene oder ihrem äußeren Paarträger definiert werden. **Kritischer Test:** ist die Ebene unter dem Operator invariant? Ist HJ=JH (komplex-linear) oder HJ=−JH (konjugiert-linear)? Gibt es einen Energie-Adjungierten, und unter welchen Voraussetzungen ist H⁎H=I? **Gegenhypothese:** Historienwirkungen bewahren nur einen größeren Träger oder gerade nicht die P55-Ebene. G688s Adjungierungsordnung ist kein globaler Unitaritätsbeweis.

### BR221-LORENTZ — lokale Signatur und globale Haar-Energie

**HYPOTHESE:** Es existiert ein Trägertransport T von der B13-Ebene in einen nachweislich positiven Energieraum mit einer dort definierten E-selbstadjungierten Fundamental-Symmetrie. **Gegenprüfung:** Eine mit J antikommutierende Split-Symmetrie kann wegen obiger Signatur-Obstruktion **nicht** gleichzeitig der B13-Symmetrieoperator auf einem identifizierten vierdimensionalen Träger sein. **Nächster Satz:** namentliche Definition des Transports, Injektivität, Paarungsverträglichkeit und Signaturvergleich. Keine Herleitung globaler Raumzeitdimension aus lokalen vier Kinder-Daten.

### BR221-SPECTRAL — kompatible Spektraltheorie

**Offene Stufen:** (i) eigener positiv-hermitescher äußerer Paarträger; (ii) Komplexifizierung vorhandener selbstadjungierter reeller Haar-Projektoren mit echten komplex-linearen Wirkungen; (iii) nichttriviale endliche Spektralprojektor-Zerlegung; (iv) Funktionalkalkül auf bewiesenem Operatorbereich; (v) konstruktiver Spektralsatz (gegebenenfalls locale-basiert). **Obstruktion:** Der originale reelle P55-Kompressionsoperator ist nicht komplex-linear für das intrinsische J.

### BR221-DIM — notwendige Dimensionsverträglichkeit

Unabhängig prüfen: longitudinale 1+3-Dimension (lokaler Stern), signierte vierdimensionale B13-Form, neutraler Dual-Double-Träger, zweidimensionale reelle/ eindimensionale komplexe P55-Mode, achtkomponentige Zorn-Algebra und 14-dimensionale Derivations-Lie-Algebra. **Gegenprüfung:** Gleiche Zahlen oder Clifford-Relationen implizieren weder Isomorphie noch eine gemeinsame globale Geometrie.

## 6. Nicht geschlossene Grundlagen

- `G198:OmegaRepresentedResponseDual` ist **kein allgemein identifizierter voller stetiger Dual**. Bei explizit endlichdimensionalen QStar-Trägern könnte algebraische Surjektivität nach konstruktiver Basiswahl bewiesen werden; global ist dafür eine andere, topologische Frage zu lösen.
- Die positive Haar-Energie, lokale Lorentz-Form und abstrakte Potential-Dual-Paarung dürfen erst nach bewiesenen Trägerkarten verglichen werden.
- Die generische komplexe Paarform G674 ist nicht hermitesch. Die korrigierte Form muss zunächst auf dem bestehenden `R180ComplexVector` formalisiert werden; für die komplexe Skalarwirkung den vorhandenen `r173RotationCoord` wiederverwenden.
- Für allgemeine Adjungierte und den klassischen Spektralsatz fehlen ein eindeutig bestimmter Operatorträger, Operatornorm, geeignete Vollständigkeit und (gegebenenfalls) ein Maß-/Funktionalkalkül.
- Historienreihenfolge ist keine physikalische Zeitdynamik; lokale Lorentz-Signatur ist kein globaler Raumzeitbeweis.

## 7. Nächste Lean-Reihenfolge (gezielt statt Vollprüfung)

1. **R221-A:** Neun Kandidaten mit `#print axioms` über einen einzigen Hostlauf ausführen. Bei Fehlern Signaturen präzise minimal korrigieren. Danach optional produktives Konsolidierungsmodul, falls sie bestanden haben.
2. **R221-B:** Den neutralen-Signatur-Obstruktionssatz abstrakt über den bereits vorhandenen Dimensions-/LinearSplit-Träger formalisieren; zunächst konkrete endliche Dimension vier. Dafür die tatsächlichen `DimensionFoundation`-Schnittstellen lesen. Keine neue NumberFoundation.
3. **R221-C:** G674/R180-Paarträger mit positiver hermitescher Paarung; Bilinearität, Hermiteschheit, Energiepositivität und `J_ext`-Isometrie; die Vollständigkeit erst danach.
4. **R221-D:** Endlicher DtN-Riesz-Satz auf dem vorhandenen relativen Träger mit expliziter Basis, nicht die surjektive globale Dualität voraussetzen.
5. **R221-E:** Historienoperatoren testen: Erhaltung P55-Ebene, (Anti-)Kommutation mit J und Energieerhaltung.
6. **R221-F:** Erst nach diesen Brücken einen echten komplex-linearen selbstadjungierten Operator mit nichttrivialen Spektralprojektoren auswählen; der ursprüngliche P55-Kompressionsoperator ist dafür kein gültiger Kandidat.

**Status:** Mathematische Aussagen sind exakt nachgerechnet bzw. unter genannten Voraussetzungen bewiesen; kein neuer Lean-Kernel-PASS. Keine Physikinterpretation oder nicht begründete Isometrie vorausgesetzt.
