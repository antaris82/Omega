# P55: Fehlendes Eichglied — geprüfte Gegenhypothese

Der vorschnell vorgeschlagene Null-Trace `P_d U - λU` bei **direkt** an `o` gepinnten Potentialen ist im Modell falsch.

Beim Grenzübergang auf dem linken binären Ast ist `(P_d U)_{pinned} → 1/4`, `(λU)_{pinned} → 1/8`; rechts sind die Werte `0` und `-1/8`. Somit strebt die Differenz auf **beiden** Hälften gegen **1/8**, nicht gegen null.

Korrekte Stufe aus G560: Amplituden `(+1/8,-1/8)` und Konstante **`+1/8`**. Diese Stufe hat Randwerte `(1/4,0)` und repräsentiert global dieselbe gepinnte Klasse wie `λU`; ein direkter Null-Trace gegen die auf `o` gepinnte Klasse wäre dagegen nicht gerechtfertigt.

Die korrigierte P55F-Schnittstelle verlangt nur den geometrisch kleinen Unterschied **gegen diese explizite Stage**, und den getrennten Nachweis `P55BinaryStageScale`. Der entfernte `P55D_REJECTED_ZERO_GAUGE.lean`-Versuch gehört nicht zum geprüften Kandidatenprogramm.
