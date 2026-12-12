# R231 – Globale komplexe Spektralprojektoren des konkreten P55-Kommutators

## Basis und Status
R230 (ZIP SHA-256 229f191168370d4e089ed2e13bc79d1e8a51d377a410b6127ad0142f0b9a1ad1): base 120, support 151, rotations 162. Alle drei aus unveränderten Quellen regenerierten Prüftexte und Profillisten stimmen byteweise mit den Hostlogs überein; die jeweiligen SHA256SUMS und Axiomvalidatoren bestehen. R230C: der gelieferte Quelltext ist im Hostprüftext enthalten, der mit der rotations-Fassung beginnt; acht explizite Axiomprofile nur propext und Quot.sound. R230C wird unverändert als separate Forschungsdatei aufgenommen. R229C besitzt vier explizite Profile im R230-base-Lauf. Kein Produktivbuild, kein neuer produktiver T/V-Graph. Kein Löschen auf dem Host. R228QFormTail bleibt offen und unverändert.

## Konstruktion statt neuer Polynomalgebra
Auf R180ComplexVector o seien Jc=r225P55Jdiag und Sc=r231S. r231Coords liest für beide Komponenten die vorhandenen R229/R230-Koeffizienten aus. `r231_support_lift` ist die definitorische Identifikation Sc X = r225P55Lift o (r231Coords o X). Aus der Fixpunkteigenschaft von S auf der Ebene und der R225-Injektivität folgt `r231_coords_lift`. Damit sind die R226-Gesetze direkt wiederverwendbar. Kein beliebiger Vertreter, keine Normierungsannahme, keine zusätzliche komplexe Struktur auf dem reellen Gesamtträger.

E0 = (I-S) komponentenweise; E± = r225P55Lift nach r225Pplus/minusCoords nach r231Coords. Das ist mathematisch E0=I-Sc, E±=(Sc∓iJc)/2. Diese letzte explizite Polynomidentifikation ist unabhängig exakt geprüft, aber nicht als eigener Lean-Satz formuliert. Der Ersatz von I durch Sc ist notwendig. R226s lokale Projektoren werden nicht dupliziert.

47 öffentliche neue Lean-Kandidaten (zusätzlich vier private Hilfssätze). Ziel: Koordinatenretraktion; Residualprojektion; Nullraum iff; drei Idempotenzgesetze, alle sechs geordneten Nullprodukte, Summe I; Eigenwirkung 0,+i,-i; Jc-Rekonstruktion; Hermitesch-Selbstadjungiertheit und paarweise Orthogonalität; Additivität und Verträglichkeit mit externalScalar; nichtverschwindende Bilder; beide nichtreellen Projektorbilder genau die extern komplexen Vielfachen von W∓iV. Die Iff-Liniensätze betreffen Fixpunkte der Projektoren; direkte Eigenraum-iff für beliebige Eigenwerte sowie Resolventenklassifikation sind nicht als neue Lean-Sätze enthalten. Für Nullraum wird die direkte Eigenraum-iff formuliert. Die Polynomalgebra ist schon in R226 enthalten. Die zentralen Quellen sind R225/R226, R229/R230/R230C, Run2B05, G598 und G653. Die neue Datei wird isoliert in einem kombinierten Prüftext geprüft; kein Lean oder Lake in dieser Umgebung. Kein Kernel-PASS für die 47 Kandidaten.

## Größerer Kontext: konkreter Response-Schritt, kein frei gewählter Rotor
G564 definiert T=(2P-I)(2Q-I) in dieser Reihenfolge; G563 definiert die beiden Reflexionen. G564 `omegaHaarCompletion_responseStep_antisym` beweist bereits T−T⁻¹=4C. Auf dem durch R230/R230C reduzierten Paar W,V=JW gilt P=diag(1,0). Aus A W=λ W, C W=−(I−P)QW und J=r C folgt QW=λW−r⁻¹V. Aus der Selbstadjungiertheit und Idempotenz von Q (r⁻¹≠0) folgt QV=−r⁻¹W+(1−λ)V. Daher T|plane=(2λ−1)I+2r⁻¹J=−3/4 I+√7/4 J. Auf ker J kommutieren P,Q (R230C); deshalb T²=I dort. R227 common branch liefert T=+I, other branch T=−I. Damit ergibt sich mathematisch für die äußere Komplexifizierung die Vier-Werte-Zerlegung {1,−1, (−3+i√7)/4,(−3−i√7)/4}, und (T²−I)(T²+3/2 T+I)=0. Die beiden nichtreellen Linien werden durch die R231-Ziele explizit. Für die Endwerte ist der Nullraum weiter durch (I±T)/2 zu zerlegen. Diese Aussage ist eine informelle algebraische Ableitung aus dem hostbestätigten Bestand (nicht neuer Lean-Satz); das exakte endliche Modell prüft die Vorzeichen, alle vier Werte und das Polynom. Der tatsächliche globale Spektraltransfer auf T ist die nächste Beweispflicht. Das ist ein konkreterer Bezug zur Response-Historie als die beliebige Rotationsgruppe. Nicht automatisch Aussage über andere Sektorpaare oder lokale B13-Lorentzform.

## Prüfungen
R231_Exact.py: symbolische reell/imag-Koordinaten, Modell mit rational orthogonal gemischten Richtungen, Identität der Formeln, komplexe Linien, drei hermitesche Projektoren, Nullraum, falscher I-basierter Projektor als Negativkontrolle; außerdem geordnetes Reflexionsprodukt. Endliche Modelltests, kein Kerneltest. Axiomvalidator mit synthetischen Daten getestet (fehlendes Profil, sorryAx müssen fehlschlagen). R230C und alle bisherigen Lean-Dateien bleiben byteidentisch; nur R230C neu aufgenommen und R231 neu. Bestehende Produktivquellen unverändert. Forschungsregister/Hauptfaden aktualisiert, Wissensprojektion neu erzeugt; keine zusätzlichen historischen Hostlogarchive.

## Host
```
bash PHASE_II/RESEARCH_R231_GLOBAL_COMPLEX_SPECTRUM/host_check_R231.sh /tmp/r231_base base
bash PHASE_II/RESEARCH_R231_GLOBAL_COMPLEX_SPECTRUM/host_check_R231.sh /tmp/r231_spectrum spectrum
```
209 bereits einzeln hostgeprüfte Profile in neuer kombinierter Basis, 256 im Vollmodus (47 neue). Kombinationslauf noch offen. Kein Neubau erforderlich, sofern der produktive R218-Hoststand unverändert vorhanden ist. Erst bei echtem PASS neue Axiomprofile als hostbestätigt führen.

## Statusnachtrag R234

R231 209/209 und 256/256 hostbestätigt, R231C 6/6. Isoliert, nicht produktiv integriert. Zwei semantische Negativkontrollen endeten durch Zeitgrenze: unvollständig.
