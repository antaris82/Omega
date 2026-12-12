# Phase II / Rev34 – Spezialvergleich und negative Restenergie

**Basis:** Vom Benutzer hostbestätigter Rev33-Hostpatch; Mathematik G755–G757 byteidentisch; letzter grüner Stand bleibt Referenz.

## HYPOTHESE – G758 (9 Lean-Satzkandidaten)

Für jeden `TOField K` soll gelten:

1. `r34PositiveTraceChoice K ↔ r31ComparisonChoice K`. Ein Vergleich `ofQ p < x` ist das Vorzeichen von `x - ofQ p`; kein Name eines Reellen wird ausgewählt.
2. `r34PositiveTraceChoice K ⇒ TreeR.ZeroOrApart K ⇒ TreeR.LPO`. Um ein reelles `x` zu klassifizieren, genügen zwei Bool-Werte für `0<x` und `0<-x`. Sind beide falsch, folgt `x=0` aus `TreeR.eq_of_not_apart`.
3. Unter ausdrücklich angenommener `r29UniqueBinaryChoice` wird `ComparisonChoice K ↔ TreeR.LPO`.
4. `ComparisonChoice QStar` allein soll universelles `OmegaRealTailTight` und `r28SquareCauchyPrinciple` implizieren; hier wird die bereits bekannte `SequenceLifting` aus ComparisonChoice mit der neuen LPO-Hinrichtung kombiniert.

**Grenze:** Notwendigkeit `ComparisonChoice ⇒ LPO` ist kein Beweis der Umkehrung aus LPO. `UniqueBinaryChoice` wird nicht aus LPO hergeleitet. `r34PositiveTraceChoice` ist ein explizites Auswahlprinzip, kein berechneter Operator.

## HYPOTHESE – G759 (5 Lean-Satzkandidaten)

Das Gegenpräzisionszertifikat `∃k ∀i ∃n ¬(E_n ≤ E_i + eps k)` impliziert `¬TailTight` bereits intuitionistisch, ohne LPO und ohne zusätzliche Auswahl. Nur die umgekehrte Zeugenextraktion ist an `LPO ∧ UniqueBinaryChoice` gebunden (G757).

**Grenze:** Ein logischer Gegenpräzisionszeuge ist kein konstruierter Gegenbeispielpotentialträger. Insbesondere wird universelle Energie-Tightness dadurch nicht bewiesen.

## LEAN-STATUS UND ABHÄNGIGKEITEN

- G758 nutzt `G757`, `G753.r31ComparisonChoice`, `TreeR.pos_iff`, `TreeR.eq_of_not_apart`, `TreeR.lpo_of_zeroOrApart`, `G745`, `G747`.
- G759 nutzt G758, G757 und `r27TailTight_iff_exhaustion_near`.
- 14 Theoreme, 2 Definitionen. Der neue Code ist statisch gesichtet; **nicht kernelgeprüft**.
- Kein `sorry`, `native_decide`, `Classical` oder neues `axiom` in den beiden Dateien (lexikalische Prüfung).
- Ein vollständiger heutiger Prämissen-Environment-Export fehlt; die Registry enthält zwei neue Kopfklassen mit Null-Binder-Snapshot, keine fingierten neuen Abdeckungszahlen.

## NÄCHSTER SCHRITT

`bash PHASE_II/REV34/check_host.sh` ausführen. Für etwaige Elaborationsprobleme G758 zuerst prüfen, danach G759. Nach positivem Hostlauf die relative Stärke von `PositiveTraceChoice` und `UniqueBinaryChoice` weiter untersuchen und einen aktuellen Prämissenexport erzeugen.
