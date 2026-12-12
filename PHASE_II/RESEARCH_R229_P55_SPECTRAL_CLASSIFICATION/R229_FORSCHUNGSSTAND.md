# R229 – Spektralprojektoren und mittlerer Eigenraum des konkreten P55-Paars

## Gültiger Stand
R228 ist nach vier Minimalpatches isoliert hostgeprüft: q 10, density 11, classification 58 (inklusive 17 R227). Alle vier Quellhashes stimmen mit Claudes Übergabe. Die drei aus dem gepatchten Projekt neu erzeugten Lean-Prüfdateien und erwarteten Profilnamen sind byteidentisch mit den drei gepatchten Hostläufen. Die originalen Validatoren wurden auf die Hostlogs angewandt und bestanden. Kein neuer Lean-Lauf hier. Kein Hostlogarchiv oder zusätzlicher Kernelgraph im Projekt. `r228_P55_annihilating_polynomial` gilt ohne Zusatzhypothese für den ganzen benannten Haar-Träger. Alle drei Eigenwerte 0, 1/8, 1 realisiert. Keine Aussage über beliebige Sektorpaare.

## R229: zwei getrennte Hostprüfungen
`R229_SpectralProjectors.lean`: 41 öffentliche Sätze. `r229A` ist exakt G569 am konkreten P55-Paar. `r229L` ist der konkrete G575-Eigenwert. `r229N` ist das Quadrat des bereits konstruierten G587-Normalisierers; G590 liefert `n*((1-l)*l)=1`. Keine neue Inversionsoperation. `r229Quad` implementiert c0 I + c1 A + c2 A² auf G546. Koeffizienten:

- E0 = I − (1+l)n(1−l) A + n(1−l) A²;
- Em = n A − n A²;
- E1 = −n l² A + n l A².

Diese sind die Lagrange-Polynome an 0,l,1; kein allgemeiner Spektralsatz als Voraussetzung. R228 liefert A³ = (1+l)A²−l A. Quad-Shift reduziert die Multiplikation mit A auf Grad 2, Koeffizientenidentitäten über 26 PolyId-Zertifikate. Die Beweiskette soll Eigenwirkung auf jedem Bild, Verhalten auf jedem der drei Eigenräume, Idempotenz, Selbstadjungiertheit, alle sechs Nullprodukte, Orthogonalität, Komplementarität, Rekonstruktion und nichtverschwindende Projektorbilder zeigen. Paarungsextensionalität G556 vermeidet neue Operatoralgebra. Der Eigenwert-0-Projektor enthält auch ker(P_a); der Träger wird nicht auf im(P_a) eingeschränkt.

`R229_MiddleRank.lean`: 17 öffentliche Sätze. G420 `omegaShiftedHaarMode_global_energy_exact` und R228 `r228_binary_witness_pinned` liefern für W = G575-Vektor U den exakten rationalen Ausdruck eQ für seine Energie. LUB-Eindeutigkeit G549/SupremumScope. Keine Annahme E(W)=1. Aus Nichttrivialität von W und Definitheit folgt eQ ≠ 0; rationale Inversion in vorhandener QStar, kein reelles Markov-Prinzip. Definiere c(X)=ofQ(inv eQ)*pair(X,W). Ziel `r229_middle_rank_one`: Em X = c(X) W für alle X; `r229_middle_image_iff`: Fixraum von Em genau die reellen Vielfachen von W, Koeffizient eindeutig über `r229_middle_scalar_injective`.

Beweisidee: T = Em X − c(Em X)W ist Em-fix und orthogonal zu W. Auf einem binären Block unter Kind 0 oder 1 wirkt Em als 0 (R228, R229-Projektorgesetze), der Wurzelblock ist ein Vielfaches W (R228). Über Selbstadjungiertheit von Em ist T orthogonal zu jedem dieser Blöcke und damit zu jeder endlichen balancierten Stufe. Konstante Potentiale verschwinden gepinnt. G446-Blockzerlegung und R228 `r228_fixed_orthogonal_finite_zero` geben T=0. Keine Auswahl einer Folge, keine vorausgesetzte Abgeschlossenheit eines Spanns. Selbstadjungiertheit und Em W=W geben c(Em X)=c(X).

## Prüfstatus
R229: 58 öffentliche Sätze nach zwei Beweisskriptpatches hostbestätigt (99/99 spectral, 116/116 rank, isoliert, nicht integriert). R229C ergänzt vier Sätze; drei direkte Host-Axiomprofile, das vierte ist transitiv im Geradensatz enthalten und wird im R230-Basislauf ausdrücklich geprüft. Statische Namens-/Importsichtung, symbolische Quellzertifikatsprüfung 26/26, explizite Negativkontrolle, algebraische Modulo-Kubik-Prüfung der Projektoren und Axiomvalidator-Negativkontrollen bestanden. Letztere sind keine neue Hostprüfung. Der vorhandene produktive Kernelgraph bleibt unverändert; isolierte Forschung ist nicht darin exportiert. Kein allgemeines Resolventenspektrum, keine Klassifikation anderer Sektorpaare, kein neues komplexes oder globales J behauptet. Die reelle Spektralzerlegung des konkreten A einschließlich eindimensionalem mittlerem Eigenraum ist hostgeprüft.

## Host
```
bash PHASE_II/RESEARCH_R229_P55_SPECTRAL_CLASSIFICATION/host_check_R229.sh /tmp/r229_spectral spectral
bash PHASE_II/RESEARCH_R229_P55_SPECTRAL_CLASSIFICATION/host_check_R229.sh /tmp/r229_rank rank
```
99 bzw. 116 öffentliche Profile, einschließlich der 58 R227/R228-Profile. Zweiter Lauf enthält den ersten, kann nach erfolgreicher statischer Vorbereitung direkt gewählt werden. Keine Integration oder Gesamtbuild. Das gepatchte q-Modul bleibt unverändert und steht Claude für R228QFormTail zur Verfügung. Keine allgemeine q-Eigenmode beansprucht.
