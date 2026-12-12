# R252 – Allgemeiner Kommutatorträger und komplex/split-Geometrie

Basis R251 ohne Patch; Hostprüftext und Profilliste byteidentisch reproduziert. 30 R251-Profile und 92 R251C-Profile anhand der gelieferten Hostlogs geprüft. R251C byteidentisch übernommen. Neue 41 Satzkandidaten (kein eigener Lean-Lauf); Delta 133. Keine produktive Integration und keine neuen Kernelgraphdaten.

## Beweiskette

- `R252RankData` bündelt die bereits bewiesenen Voraussetzungen, insbesondere den Rang-eins-Mittelprojektor. Die kubische Gleichung allein reicht nicht. R252_PathSupport erzeugt diese Daten aus R249C und R240 für alle p<q und nichtleere ausgewählte Pfade, ohne zusätzliche mathematische Hypothese.
- R252_RankOneSupport generalisiert R230. Sei U=eta, V=J U, kappa=1/E(U,U), J=r[P,Q], r=1/sqrt(lambda(1-lambda)). Auf im P liegen die Endmoden im Kern J; mittlerer Projektor liefert J P X=kappa E(X,U)V. Aus Schiefadjungiertheit und P-Selbstadjungiertheit folgt P J X=-kappa E(X,V)U. J=PJ+JP liefert die globale Formel, damit Bild C=Bild J=span(U,V). Koordinateninjektivität kommt aus G572; orthogonaler Support S, J²=-S, J³=-J.
- Rebase: G550-Paarung ist polarisiert aus der Energie. G549 und G568 liefern die Invarianz; G551/G569 liefern Projektion/Kompression. R252_RebaseSupport überträgt sämtliche RankData-Felder auf beliebigen Pinningpunkt. Geordnete Kreuzung R251Cross reicht; bei umgekehrter Orientierung ist die Zuordnung der Sektoren zu vertauschen. Kein eigener allgemeiner Satz über den vertauschten Kommutator in dieser Runde.
- G572 liefert bereits die koordinatenweisen komplexen und split-Operationen: J(x,y)=(-y,x), L(x,y)=(x,-y), K=JL, K(x,y)=(y,x). G615 liefert die Gramform, G581 die getwistete Paarung g=E(.,L .), auf der Ebene e(xs-yt). Boost-Koordinaten erhalten g bei c²-s²=1, mit R237s vorhandener Polynomidentität. Dies ist eine paarbezogene (1,1)-Form, nicht die historische B13-(1,3)-Form und kein Zeitbegriff.
- Für nichtgekreuzte Paare ist C=0 bereits R251. Allgemeine kompatible Mehrpaarstruktur sowie globale komplexe Struktur auf dem reellen Raum folgen nicht.

## Hostprüfung

`bash PHASE_II/RESEARCH_R252_GENERAL_COMPLEX_SUPPORT/host_check_R252.sh /tmp/r252_delta`

133 Profile: 92 R251C + 41 neue. Kontrolliere besonders die Abkürzungen in `r252_J_on_P`, `r252_P_on_J`, `r252_J_pair_support`, `r252RebaseData.rankOne` und die zwei Rebase-Transportsätze. Bei späterer Modularisierung sind die privaten Hilfen `r230_sub_swap` und `r237_alg_boost_pair` zu exportieren oder in ein gemeinsames Rechenmodul zu ziehen. Keine neue Bibliothek.

Negativkontrollen: J²=-I global statt -S; weglassen von kappa in der Rangformel; Gleichsetzung der getwisteten und der positiven Gramform; J und L kommutierend statt antikommutierend. Ein Rang-vier-Matrixgegenbeispiel zur Kubik liegt im Modellskript. Positiv: konkrete P55-Instanz, beliebiger Pinningpunkt und beliebiger nichtleerer ausgewählter Pfad. Ressourcenabbrüche getrennt protokollieren. Modellskript: 100 exakte endliche Projektorpaarmodelle, kein Nachweis der universellen Haar-Klassifikation.

## Claudes paralleler Auftrag

1. Injektivität Ankerindex → Sektorprojektor bzw. Reflexion; Nichttrivialität jeder Reflexion. Prüfe zuerst G551/G558 und die expliziten Moden aus G560/R249: Bei verschiedenen ausgewählten Kantenmengen sollte ein Haarblock einen Projektor von dem anderen unterscheiden. Beachte gleiche Wurzel, verschiedene Aritäten, echte Schachtelung, disjunkte und gekreuzte Paare separat; keine Injektivität aus R251s Kommutativität folgern. Bei Nichttrivialität zusätzlich einen Vektor im Kern des Projektors konstruieren, nicht nur einen im Bild. Dann exakte Normalformen C2 (gleicher Index) bzw. Klein-Vierergruppe (verschiedene kommutierende Indizes) als eigenständige Sätze, falls möglich. Gegenbeispiele und notwendige Einschränkungen ausdrücklich melden.
2. Teilbarkeitskern von r251CRed über TreeZ: Red₅ j = Red₅ k genau dann, wenn j-k ein Vielfaches von 6 ist. Vorher NumberFoundation/RatNF und die vorhandene Division/Reste suchen. Keine parallele Arithmetik.

Nach gemeinsamer Prüfung sollten die seit R221 isolierten Ergebnisse produktiv konsolidiert und die tatsächlichen T/V-Kernelkanten exportiert werden. Mehrpaar-Fragen danach; keine alten Graphen oder Logs ins Vollprojekt kopieren.
