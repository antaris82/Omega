# Phase 3.0003 – konstruktiver Abschluss der Aritätskette

Status: neue Lean-Kandidaten, noch kein neuer Kerneltest. Grundlage: R253 produktiv, 57+36 isoliert kernelbestätigte Phase-III-Deklarationen nach Hostpatches. Beide Hostprüfungen liegen als unveränderte Evidenz im Projekt. Registry, Rev48 und T/V-Graph bleiben unverändert.

## Entscheidender Wechsel des Beweiswegs

Der in 3.0002 sondierte radiale Grenzprofilweg wird nicht als Voraussetzung benötigt. G551 (`omegaHaarNamedReminimize`) erzeugt aus **einem** gegebenen `OmegaHaarNamedEnergyCauchy`-Repräsentanten eine benannte Sektorstufe, für jeden tatsächlichen Anker. G547 (`omegaHaarNamedStage_constant`, `omegaHaarCompletion_includeNamed`) macht daraus einen Namen der Projektion. Die Klasse ist der ursprüngliche Projektionsoperator, über `r228_includeNamed_eq_union`. G548 (`omegaHaarNamedDiagonal`, `omegaHaarNamedDiagonal_strong`, `omegaHaarCompletion_complete_of_named`) liefert den Abschluss bei gegebenem äußeren Modulus. Keine Wahl einer Repräsentantenfolge aus beliebigen Quotienten.

`p3c_projection_sequence_complete` ist allgemeiner als die Aritätsfolge: für festes U, beliebige explizite Ankerfolge und bereits gegebenen Cauchy-Modulus ist ein eindeutiger Grenzwert (Eindeutigkeit G548) nachweisbar. Beweis im Prop-Ziel durch Quotienteninduktion über das **eine** U; keine Extraktion einer Type aus Nonempty. Die konkrete Aritätskette erhält zudem ein **definiertes** Grenzobjekt: `p3cEtaName` rekonstruiert den Namen von `r249Eta` aus der endlichen Wortrekursion, den tatsächlichen r228-Blocknamen, rationaler Skalierung und benannter Addition. `p3cArityNames`, `p3cArityLimitName`, `p3cArityLimit` folgen. Die alte Cauchy-Schätzung aus 3.0002 wird direkt wiederverwendet.

## Geometrische Konsequenzen

Setze p=b+2, q=p+n, N=E(U,U), A=N(p-1)/p², C=A(p-1), Y_n=Q_{p+n}U. Auf der tatsächlich konstruierten Familie gilt nach 3.0002 E(Y_m-Y_n)=NC[(p+n-1)^(-1)-(p+m-1)^(-1)] für m>=n. Die neue Kandidatenkette konstruiert L, zeigt starke Konvergenz und Eindeutigkeit.

Für festes n und m>=n: Q_{p+n}Y_m=Y_n. G73-Kontinuität und G548-Eindeutigkeit ergeben Q_{p+n}L=Y_n. Nicht nur Cauchy, sondern tatsächliche Rückprojektion auf sämtliche Stufen.

Exakte Restenergie: obere Schranke durch endliche Proben, edgewise convergence und LUB; untere durch Kontraktivität von Q_{p+m} und Rückprojektion. Damit E(L-Y_n)=NC/(p+n-1). Für die untere Schranke wird mit dem vorhandenen archBound-Modulus m>=n so gewählt, dass NC/(p+m-1)<=eps(k); dann B_n<=E(L-Y_n)+eps(k). `TreeR.le_of_forall_le_add_eps` schließt. Kein neuer Grenzwert- oder Vollständigkeitssatz vorausgesetzt. Weil Y_0=0, E(L)=NC/(p-1)=NA. Bei nichtleerem Pfad ist jedes Inkrement strikt positiv; L liegt nicht im Bild irgendeiner Projektion dieser **festen Aritätskette**. Keine Behauptung über alle anders platzierten Sektoren oder den gesamten endlichen Haar-Unionträger. Bei leerem Pfad L=0.

Die sieben lokalen Prämissenfronten werden verbunden: die beiden Cauchy-Verträge aus 3.0002, jetzt benannter und gepinnter Grenzwert, dazu die fünf konkreten Verträge `r62EnergyConverges`, `r26HaarRepresentable`, `r26EdgeNaming`, `OmegaHaarGlobalGaugeApprox`, `OmegaRealTailTight`. Universelle `r51GlobalPinnedStrongComplete`, `r68D_PinnedStrongComplete`, `r67C_HaarClassComplete` werden nicht behauptet. G67/R51/R69-Logikuntergrenzen bleiben gültig; eine explizit benannte Familie ist nicht eine beliebige Folge von Quotientenklassen. Die 44 früheren Vertragsinstanzen bleiben hostelaboriert, nicht produktiv promotet.

## Unabhängige Prüfung und Grenzen

EXACT_CHECK.py prüft mit Fraction die geschlossene Eigenwertformel gegen geometrische Normsummen, Teleskopierung, Restenergie, Archimedesschranken und leeren Pfad (27.104 Assertionen). Kein Modelltest der unendlichen Ω-Geometrie. Lean/Lake lokal nicht verfügbar. 28 neue öffentliche Deklarationen, davon Definitionen und Theoreme, statisch auf Importauflösung, Namenskollisionen, verbotene Tokens und vollständige #print-axioms-Abdeckung geprüft. Kein produktiver Import hinzugefügt. Das explizite radiale Profil F∞ aus 3.0002 ist weiterhin nicht mit L identifiziert; sein Vorzeichen, Skalierung und Seitenkanten sind eigenständige Beweispflichten. Nicht jeder beliebige Projektionsverlauf hat einen konstruktiven Modulus. Vollständige Lie-Erzeugung, Spin/Cover, globales J und physikalische Interpretationen bleiben offen. Die M2/M4-Negationen aus 3.0002 werden nicht erneut formalisiert; sie sind für die neue Existenzfront nicht tragend.
