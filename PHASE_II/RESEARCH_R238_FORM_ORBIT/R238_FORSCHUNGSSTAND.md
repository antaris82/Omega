# R238 – Response-Orbit der indefiniten Formen und geometrische Halbwirkung

## Status
R237, 49 neue Sätze, nach zwei technischen Hostkorrekturen isoliert kernelgeprüft. Sechs Host-Prüftexte und ExpectedProfiles byteidentisch regeneriert; SHA256SUMS und Originalvalidatoren bestätigt (365/377/384/387/395/414). Negativlog zeigt tatsächlichen Typfehler. Keine produktive Integration. R238: 19 neue öffentliche Prüfkandidaten, 13 FormOrbit, 6 HalfGeometry. Kein Lean/Lake hier verfügbar; kein neuer Kerneltest. R228QFormTail bleibt unverändert parallel.

## Form-Orbit
T=L L′ aus G564, L=2P−I und L′=2Q−I. L T=T⁻¹ L durch Involution (G563), daher L Tⁿ=T⁻ⁿ L per Listenschritt (G565). Definiere die zurückgezogene Form g_n(X,Y)=g(TⁿX,TⁿY); die zugehörige Spiegelung M_n=T⁻ⁿ L Tⁿ ist involutiv. Die Form ist nichtausgeartet durch G581 und G565. Auf der P55-Ebene hat sie Signatur (1,1), da der invertierbare Tⁿ-Transport eine g_n-orthonormale Vorzeichenbasis T⁻ⁿ W,T⁻ⁿ V liefert; Signaturbegriff nicht als neuer Lean-Satz formalisiert. Auf dem ganzen Haar-Raum wird keine endliche Signatur behauptet.

Ist g_n=g_0 punktweise, folgt mittels Paarungsextensionalität M_n W=L W=W. Mit L Tⁿ=T⁻ⁿ L folgt T⁻²ⁿ W=W und damit T²ⁿ W=W. R235 schließt dies für n>0 aus. G565 und R236-artige Prefix-Cancellation geben Injektivität der ganzen Formenbahn. Zusätzlich beweist der Kandidat r238_form_witness_double_cos g_n(W,W)=c_(2n), wodurch schon die Einschränkung auf die P55-Ebene für jeden positiven Schritt von g_0 verschieden ist. Die ganze Formenbahn auf der Ebene ist mathematisch ebenfalls injektiv, durch dieselbe Verschiebungsargumentation und die Ebeneninvarianz; Lean-Formulierung hier global. Die Formen sind isometrisch äquivalent und keine unterschiedlichen Signaturen; keine physikalische Metrikdynamik. Die Nichtperiodizität allein reicht nicht ohne die Reflexionsrelation und die konkrete Fixmode W. Gegenmodell Rotation um π/2: Formperiode 2 bei Operatorperiode 4.

## Halbwirkung
A=√λ, B=√(1−λ), AB=D, A²+B²=1 (R237). Q auf der Ebene ist Projektor auf die Gerade (A,−B): Q(x,y)=(A,−B)(Ax−By). H=(A,B) als Rotation überführt diese Gerade auf die P-Gerade, H(A r,−B r)=(r,0), H Q=P H. Die positive Halbwirkung ist damit geometrisch ausgezeichnet relativ zur gewählten Reihenfolge und W,V; −H hat dieselbe Quadrat- und Geradenrelation, nicht dieselbe Vektorwirkung. Kein globaler Halbschritt auf dem −1-Anteil. Das Skalarzeichen und eine physikalische Richtung sind weiterhin zu unterscheiden.

## Grenzen und nächste Pflichten
Mittelpunktgleichung nur auf P55-Ebene; global existiert aber auch die exakt eindeutige erste Ordnung T=E_+−E_-+c S+s J. Die zentrale Differenz allein bestimmt T nicht. Die transformierte Form ist Pullback/Koordinatenwechsel; eine autonome Entwicklung der Metrik oder Kopplung an die longitudinale Koordinate ist nicht hergeleitet. Die lokale Signatur (1,3), globale Translation und nichtkommutierende allgemeine gekreuzte Paare bleiben eigene offene Brücken. R237-Kreuzpaarung ist noch keine allgemeine globale Energieidentität; R228QFormTail bleibt separat. Weiter: allgemeine Kreuzpaarung, globale Transportkovarianz und gemeinsame lokale/globalen Trägerabbildungen. Keine Zeitvariable eingeführt.

## Prüfung
R238_Exact.py bestätigt unabhängig Matrixidentitäten und 101 endliche exakte rational codierte Potenzen/verschiedene Formkoeffizienten. Vier zusätzliche skalare Zertifikatsidentitäten symbolisch geprüft. Das ist keine universelle Kernelprüfung. Hostmodi base 414, forms 427, all 433; fail-closed Axiomvalidator mit endlicher Heartbeat- und Zeitgrenze. Neue Quellen keine Standardzahlträger, keine zusätzlichen Axiome, keine Produktionsimporte.

## Hostnachtrag R239
R238 isoliert hostgeprüft (414/427/433), Patches übernommen. R238C drei weitere Profile hostgeprüft (436 gemeinsam), unverändert übernommen. Keine produktive Integration.
