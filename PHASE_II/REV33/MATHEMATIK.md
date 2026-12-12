# Rev33 – Mathematische Forschungsbefunde und Gegenprüfung

## Ausgangspunkt

G752 beweist LPO+UniqueBinaryChoice ⇒ Π₁-Zeugenwahl. G754 beweist die Stärke der entscheidbaren Wahl. G755–G757 untersuchen andere quantifizierte Relationen ohne zusätzlichen allgemeinen Auswahlvertrag.

## Befund A: Endliche arithmetische Quantorenwechsel

Jede punktweise auf Prop-Ebene entschiedene atomare Relation erlaubt unter LPO+UniqueBinaryChoice die Entscheidung ihrer abzählbaren Existenz- und Allquantoren. Die Ketten sind induktiv iterierbar: zuerst `r31ExistsOrNone_of_lpo_uniqueBinary` und `r31ForallOrNot_of_lpo_uniqueBinary`, danach auf die so entschiedenen Prädikate erneut anwenden. G755 macht die Stufen Sigma2/Pi2/Sigma3/Pi3 explizit. Die Begrenzung auf Pi1 im bisherigen Bericht war somit zu eng.

Wichtig: Ein logischer Entscheidungsbeweis in Prop ist keine auswertbare Bool-Funktion. Erst die ausdrücklich angenommene UniqueBinaryChoice macht daraus eine gemeinsame Spur. Die Funktion, die jeweils die äußeren Existenzzeugen auswählt, benötigt die schon bewiesene `r31DecidedCountableChoice`.

## Befund B: Exakte relative Wahlstärke

G756 untersucht, ob Pi2- und Sigma2-Wahl zusätzliche Auswahlprinzipien voraussetzen. Unter LPO entsprechen beide UniqueBinaryChoice, indem die Rückrichtung eine atomare Relation konstant in den inneren Variablen verwendet. Die Rückrichtung (Pi2/Sigma2-Auswahl ⇒ UniqueBinaryChoice) benötigt überhaupt kein LPO. Ohne LPO ist die andere Richtung nicht erwiesen.

## Befund C: Negativ-Zertifikate für TailTight

Für beliebiges reelles Potential U werden die Näherungssummen E_n(U) auf den vorgegebenen endlichen Kantenschnitten betrachtet. TailTight U ist laut G745 exakt `∀k ∃i ∀n E_n ≤ E_i + eps(k)`. Die elementaren reellen Vergleiche sind unter LPO auf Prop-Ebene entscheidbar. G755/G757 führen die Entscheidung der höheren Quantorform unter den expliziten Annahmen aus.

Insbesondere ist der Satzkandidat für das Scheitern der Restenergiebedingung:

    ¬ TailTight(U) ⇒ ∃k ∀i ∃n ¬(E_n(U) ≤ E_i(U) + eps(k)).

**Kritische Einschränkung:** Das liefert keine konkrete nicht-TailTight Energiebelegung und auch keinen konstruktiven Beweis universeller TailTightness. Es ist eine konditionale Zeugenextraktion relativ zu LPO und UniqueBinaryChoice. Die Frage LPO ⇒ ComparisonChoice bleibt offen.

## Quell- und Prüfstatus

Originalquellen G745 (`r27TailTight_iff_exhaustion_near`), G751 (`UniqueBinaryChoice`), G752 (boolesche Suche, Π₁-Auswahl), G754 (relative Wahläquivalenz) und G748 (`r28NearRange`) direkt kontrolliert. Ausgeschlossene `Classical.choice`, `sorryAx` und eigene Axiome in neuen Modulen durch statische Prüfung kontrollierbar, **nicht** kernelgeprüft. Nach Hostprüfung ist das Axiomprofil gesondert zu kontrollieren.

Offene Vergleichsfrage bleibt bestehen. Kein metatheoretischer Unabhängigkeitsbeweis.
