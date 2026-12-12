# R251 – geometrische Vollständigkeit und Transport der Perioden

Basis R250 nach beiden Hostpatches. R250 88/88 Profile, regenerierter Prüftext und Profilliste byteidentisch, 12 archivierte Prüfsummen korrekt. R251: 30 neue Satzkandidaten, keine produktive Integration, kein eigener Lean-Lauf.

## Geometrie

`R251EdgeDisjoint`: pro primitiver orientierter Kante eine der beiden Ausschlussalternativen für alle endlichen Cuts, genau der G568-Geltungsbereich. `R251Overlap`: eine konkrete gemeinsame Kante in zwei endlichen Cuts. `R251Cross a d`: a = r249Base o b, d = r249Deep o b f (x::ρ), b<f. Physikalische Aritäten p=b+2 und q=f+2. Pfad nichtleer, keine Einschränkung auf Nullpfade.

`r251_word_image_or_not` entscheidet die Existenz eines ausgewählten Wortbilds als Prop-Disjunktion durch Listeninduktion. `r251_reach_or_not` verwendet `omegaConeDecidable` und `omegaDescend_word_injective`, nicht ausgeschlossenen Mittelwert per Klassik. Eine gemeinsame Kante impliziert ausgewählte Erreichbarkeit eines Ankers vom anderen (R237); umgekehrt genügt die erste gemeinsame Kindkante am tieferen Anker. `r251_sector_cases` liefert Vergleichbarkeit in einer Richtung, Kantendisjunktheit oder eine der beiden Orientierungen von R251Cross. Bei Überlappung und Unvergleichbarkeit liefert R237 die richtige strikte Aritätsrichtung; der leere Pfad würde Vergleichbarkeit erzwingen. `r251_cross_iff_overlap_incomparable` schließt auch die Gegenrichtung, mit R250s Nichtkommutativität.

## Operatoren und Geltungsbereich

`r251_period_rebase_iff` transportiert jede globale Periode über G546/G568; `r251_period_swap_iff` benutzt G565 Inversen. `r251_all_pair_period_cases`: beliebige zwei OmegaHaarAnchorIndex auf beliebig gepinntem R174Vector: T²=I, oder geometrischer Ausnahmefall und exakt sechs, oder keine positive Periode. `r251_exact_six_iff_exceptional`, `r251_cross_finite_iff_exceptional`, `r251_commute_iff_not_cross`. `r251_self_period` liefert T=I bei gleichen Indizes. Exakte Ordnung zwei für sämtliche verschiedenen kommutierenden Indizes ist nicht als Satz beansprucht. Keine Aussage über beliebige andere Projektoren oder beliebige Teilräume.

## Auftrag Claude: Diedergruppe unabhängig von R251 auf R250-Basis

Nutze vorhandene G563/G564/G565, R239 und R250. Für beliebige Involutionen L,R mit T=LR und LTL=T^-1: Normalformen T^j und T^j L, j in TreeZ bzw. Restklassen mod 6; Produkt (j,e)*(k,f) = (j+(-1)^e k,e xor f). Existenz aller Normalformen und Injektivität getrennt. Vermeide reine Relationen als Isomorphienachweis. Falls L=T^j, folgt T=T^-1, also T²=I; R250 schließt das im gekreuzten Fall aus. Damit Rotation und Reflexionskoset disjunkt, in der Ausnahme 6+6 Elemente, sonst zwei Kopien von TreeZ. Konstruktion der Gruppe mit vorhandenen Trägern oder präziser bijektiver Normalform; kein mathlib, keine Standardzahlträger oder Classical.choice. Die endliche Isomorphie verlangt zusätzlich eine vollständige Restklassennormalisierung und die genaue Beschreibung der erzeugten Operatorgruppe. Falls nur Relationen/Normalform-Injektivität geschlossen sind, ausdrücklich als Teilergebnis melden. Kommutierende Fälle getrennt (Ordnung des Produkts höchstens zwei; daraus folgt nicht automatisch Gruppenordnung vier).

## Hostlauf

`bash PHASE_II/RESEARCH_R251_GEOMETRIC_CLASSIFICATION/host_check_R251.sh /tmp/r251_delta`

30 Profile. Negativkontrollen: R251Cross mit leerem Pfad; gleichwurzelige unterschiedliche Aritäten als crossed; ausgewählter Pfad mit unzulässigem Kindbuchstaben; sechs statt zwei bei disjunktem Paar. Positiv: vertauschte Ausnahme-Anker, beliebiger Pinningpunkt, gleicher Index. Semantische Fehler von Ressourcenabbrüchen trennen. Der ExactGeometry-Test zählt nur endliche Modellprüfungen, keinen Lean- oder Unendlichkeitsbeweis.
