# R250 – allgemeine Periodenklassifikation

Basis R249 nach beiden Hostpatches; R249C unverändert übernommen (42 Profile). 46 neue öffentliche Satzkandidaten, insgesamt 88 Delta-Profile. Kein eigener Lean-Lauf; keine Produktionsintegration.

Für b<d, p=b+2, q=d+2 und einen nichtleeren ausgewählten p-Pfad der Tiefe k liefert R249C die rationale Winkelformel lambda=(q-p)(1-p^(-2k))/((p+1)(q-1)), die nichttriviale Mode und die globale kubische Identität. R250_PeriodArithmetic leitet (p+1)lambda<1 und -2<4lambda-2<0 ab. Eine ganzzahlige Spur ist dann genau -1, entsprechend lambda=1/4.

R250_Bezout: RatNF.canonQ_coprime -> Bezout-Zeugen in TreeZ per beschränkter Induktion über a+d, Subtraktion, Erhaltung der Teilerfremdheit und Rücktransport der Zeugen; Vorzeichen separat. Kein neuer Zahlträger. Existenzsatz, kein als ausführbar nachgewiesener Datenalgorithmus. R240 wird mit dem kanonischen Nenner und seinen Zeugen angewandt.

R250_ExceptionArithmetic: Für p>=3 folgt 4lambda<1. Für p=2 schreibe d=q-2 und z=2^(-k). lambda=1/4 impliziert d-3=4dz². Positivität erzwingt d>=4. k=1 widerspricht der Gleichung, k=2 erzwingt d=4, k>=3 liefert 4dz²<=d/16<d/4<=d-3. Die Gegenrichtung wird separat gerechnet. Somit genau p=2,q=6,k=2.

R250_QuarterResponse: R247_period_six_of_cubic liefert globale Periode sechs; auf der Winkelebene exakt Ordnung drei. Der Nachbarpfad mit anderem letztem Kind liefert eine P-fixierte, Q-annullierte Einheitsmode; T wirkt als -I. Zusammen werden die Perioden 1 bis 5 ausgeschlossen. Kein kanonischer Nullpfad erforderlich.

R250_Classification verbindet die Resultate. Die geometrische Reduktion beliebiger Sektorpaare und Gruppenisomorphismen bleiben offen.

## Hostprüfung

`bash PHASE_II/RESEARCH_R250_PERIOD_CLASSIFICATION/host_check_R250.sh /tmp/r250_delta`

88 Profile (42 R249C + 46 neue). Bei Modularisierung private Hilfen der Altquellen exportieren, insbesondere r243_senary_normalizes und r248C_cert_qmp2. LocalStar.NormalFormCompatibility ist ein vorhandenes produktives Modul.

Negativkontrollen: nichtganzzahlige Spur ohne lambda≠1/4, d=3 statt d=4 in der Ausnahme, falsches Bezout-Ziel oder Weglassen der Teilerfremdheit, Gesamtperiode drei statt sechs. Positive Fälle (2,6,2) mit unterschiedlichen Ankerpfaden. Ressourcenabbrüche getrennt protokollieren.

## Modellprüfung

R250_Exact.py: 2205 teilerfremde Argumentpaare, 2860 Parametertripel, 57180 Spurrekursionsschritte, zwei exakte Ordnungsmodelle, fünf tatsächliche polynomielle Quellzertifikate. Keine Lean-Ausführung; die Tests beweisen weder universelle Sätze noch die Elaboration der Zertifikate.
