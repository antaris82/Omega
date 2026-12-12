# Rev35 – Bool-Komprehension und lokale Energievervollständigung

## Status, Geltungsbereich und Abhängigkeiten
- Rev34 ist laut eingereichtem Hostprotokoll grün (`lake build`: 1579 Jobs, G758/G759: 14 theorem profiles; kein Mathematikpatch).
- G760 wurde **extern** unter Lean 4.35.0, Axiomen `propext` und `Quot.sound`, ohne `Classical`/`sorry`, geprüft. Die integrierte Version ist byteidentisch.
- G761/G762 sind **neue, noch nicht kernelgeprüfte Kandidaten**. Nur tatsächliche Host-PASS gelten als Bestätigung.
- Die alte Phase-II-Mathematik wurde nicht verändert.

## I. G760: nachgewiesener Befund
`r31ComparisonChoice K ↔ r35SigmaOneComprehension ∧ TreeR.SequenceLifting K`.
Dies ist eine Konjunktionszerlegung, KEIN Beweis der logischen Unabhängigkeit beider Konjunkte.
Offen: `LPO → SigmaOneComprehension` und `LPO → SequenceLifting K`.

## II. G761: neue Hypothese (9 Satzkandidaten)
Σ1-Komprehension auf bereits **Bool-kodierten** Atomen erzeugt durch Komplement und konstruktive Paarindizierung Π1- und Σ2/Π2-Komprehension. Zusammen mit der im Projekt bewiesenen zertifizierten Suche ermöglicht dies die Auswahl von äußeren Zeugen für Σ2/Π2-Boolrelationen.
Die Aussagen verlangen keine zusätzliche `UniqueBinaryChoice`-Prämisse und kein `SequenceLifting`. Die Bool-Atomisierung ist jedoch ein **Datenvertrag**: beliebige punktweise entschiedene `Prop`-Familien dürfen nicht ohne eine simultane Bool-Funktion eingesetzt werden.

## III. G762: neue Hypothese (5 Satzkandidaten)
- Eine **konkret mit Repräsentanten versehene** reelle Folge erlaubt simultane positive Vergleichsbits aus Σ1-Komprehension, ohne globale `SequenceLifting`-Annahme.
- Für konkret benannte Vergleichsdifferenzen `x n + -TreeR.ofQ (p n)` erhält man die entsprechende exakte Vergleichsspur.
- Für die Restenergie eines einzelnen Potentials genügen unter Σ1-Komprehension alternativ explizite Namen seiner Erschöpfungsenergiefolge, ein konstruktives Per-Precision-Approximationprofil oder vorhandene Namen seiner Kantengradienten.
Die Namen werden nicht aus rein beschränkter Energie hergeleitet: sie stehen ausdrücklich als Voraussetzungen in den jeweiligen Sätzen.

## Gegenprüfung und offene Beweispflichten
1. Könnte Bool-Σ1-Komprehension ohne zusätzliche Prinzipien eine `Prop`-familienweite Bool-Funktion erzeugen? Bisher nicht bewiesen; niemals heimlich annehmen.
2. Bei G761 Paarindizierung genau auf `Scalar.pairDec` und `r31PairDecode_index` prüfen. Inversen nur auf der tatsächlich bewiesenen Seite verwenden.
3. Bei G762 `CSeq`/`TreeR.mkR` und die vorhandene Brücke `mkR_reg` sorgfältig kontrollieren.
4. Kein Schluss von lokal vorhandenen Namen auf allgemeines `SequenceLifting`.
5. Vollständiger aktueller Environment-Export/Binderanalyse weiterhin offen; die Registry-Kopfzahlen werden NICHT künstlich hochgestuft.
