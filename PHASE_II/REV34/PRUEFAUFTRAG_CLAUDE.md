# Unabhängige Gegenprüfung Rev34

1. G758: Typ und Richtung von `TreeR.pos_iff`, sowie die Umformung von `x < 0` in `0 < -x` exakt an `TreeR.RLt` und `RPos` kontrollieren.
2. Ist `r34PositiveTraceChoice K` wirklich ohne LPO zu `r31ComparisonChoice K` äquivalent? Prüfe `(x - ofQ p) > 0` definitorisch, nicht nur mathematisch.
3. Prüfe, ob `r34LPO_of_comparisonChoice` über `TreeR.lpo_of_zeroOrApart` vollständig ohne UniqueBinaryChoice auskommt und ob es eine versteckte eliminationsrelevante Auswahl gibt.
4. Kontrolliere die Aussage `ComparisonChoice ⇒ universelle reelle TailTightness` auf richtiges Verwendungsmuster der bestehenden `r27TailTight_of_lpo_lifting`-Signatur.
5. G759: Verlange getrennte Axiome für die beiden Richtungen der Gegenpräzisionsäquivalenz. Die Hinrichtung sollte keine neuen Prinzipien benötigen (transitive Projektaxiome können dennoch durch die Definitionen auftreten).
6. Kontrolliere `#print axioms` für jeden der 14 Sätze, keine `Classical.choice`, `sorryAx`, eigenen Axiome. Gib Hostlogs und Patch an, falls technische Korrektur nötig.
7. Prüfe ausdrücklich die Gegenhypothese: Könnte `PositiveTraceChoice` aus `SequenceLifting` oder `LPO` hergeleitet werden? Keine Unabhängigkeit ohne Modellbeweis behaupten.
