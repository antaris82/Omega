# Rev30 – Integration von G751 und logische Stärke der Auswahl

Basis: Original der vom Nutzer hochgeladenen `CNNA_R188_PHASE_II_REV29_HOSTPATCH_VOLLPROJEKT.zip`; Rev29 Host mit 1570 lake-build-Jobs PASS; Korrektur G750 ist bereits enthalten. Alte 1455 mathematische Lean-Quellen wurden nicht geändert. G751 ist byteidentisch mit Claudes extern kernelgeprüfter Datei (SHA-256 `8a07b32f8cd9d2050f90a63fed1aca4d0879a8f9f559894ddabfa7adc350031b`).

## Ergebnisse

* `r29UniqueBinaryChoice` ist das zusätzliche **Prop-Prinzip**: alle `TreeN`-indizierten Familien punktweise entschiedener Propositionen besitzen eine Bool-Charakteristik.
* Die Charakteristik ist eindeutig (`r29UniqueBinaryChoice_unique`). Existenz ist nicht nachgewiesen ohne Zusatzannahme.
* `Scalar.BinaryChoice` und `TreeR.ChoiceNN` implizieren `r29UniqueBinaryChoice`; weder Umkehrung noch strikte logische Trennung sind hier bewiesen.
* `LPO` liefert eine punktweise **Prop-Entscheidung** der Ordnung; mit `r29UniqueBinaryChoice` erhält man `LocatedChoice`, `SequenceApprox`, `SequenceLifting`, `TailTight` für beschränkte Energie und die angegebenen relativen Äquivalenzen.
* Es ist nicht bewiesen, dass `LPO ⇒ r29UniqueBinaryChoice`, oder dass LPO allein universelle reelle `TailTight` impliziert. Ein Unabhängigkeitsnachweis liegt nicht vor.

## Nachweisstatus

G751: **extern kernelgeprüft** gegen gebauten Rev29-HOSTPATCH (10 Theoreme; ausschließlich `propext`, `Quot.sound`; 0 `sorry`, 0 `Classical`). Rev30-Integration: **Hostcheck offen**. Die 15 bereits hostgeprüften Rev29-Hauptsätze sind nun in der Registry als `integriert` geführt. Statische/Integritätschecks sind kein neuer Kerneltest.

## Gegenprüfung und Forschungsauftrag

1. `BinaryChoice` verlangt eine Auswahl zwischen `P n` und `Q n`, auch wenn keine Entscheidung `P n ∨ ¬P n` gegeben ist. `r29UniqueBinaryChoice` hat eine solche Entscheidung explizit als Voraussetzung. Daraus folgt **nur** die bisher bewiesene Richtung `BinaryChoice ⇒ UniqueBinaryChoice`.
2. Prüfen, ob für die **speziellen Energievergleiche** statt allgemeinem `r29UniqueBinaryChoice` eine deutlich engere, aus LPO konstruierbare Entscheidungsschicht genügt. Allgemeine Eindeutigkeit einer Bool-Charakteristik liefert in Lean keinen Term der Funktion.
3. Bei eventueller Metatheorie Lean-Typentheorie und interne Toposlogik nicht ohne Argument identifizieren.

Die Registry-Klasse wurde als zusätzliche, nichtkanonische Prämisse angelegt. Ihr aktueller Binderzählwert ist **nicht** ein vollständig neu erzeugter Lean-Export; der reguläre Prämissenindex muss nach dem Hostlauf fortgeschrieben werden.
