# Rev31 – Forschungsangriff auf Vergleichsauswahl und offengebliebene Verbindungen

Basis: Rev30, 1456 Lean-Module. Unverändert übernommen: 1456/1456 Lean-Quellen; zwei Kandidatenmodule G752, G753 neu. Rev30 integrierter Hostlauf wurde nicht vorgelegt. G751 ist separat extern kernelgeprüft.

## Vorläufige mathematische Ergebnisse – UNGEPRÜFT IN LEAN

* Unter `r29UniqueBinaryChoice` liefert die zertifizierte first-true-Suche countable Choice für **punktweise entschiedene** zweistellige Relationen, aber nicht für beliebige Relationen (`ChoiceNN`).

* Unter `TreeR.LPO` + `r29UniqueBinaryChoice` sind auch `∀j`-Verträge über einzelne entscheidbare Tests als Aussagen entschiedenen Typs klassifizierbar. Daraus werden konstruktive Cauchy-Moduli für alle `RCauchy`-Folgen gewonnen; zusammen mit `r29SequenceLifting_of_lpo_uniqueBinary` folgt `TreeR.ModulusFreeCompleteness K` für `[TOField K]`.

* Die engere Forderung `r31ComparisonChoice` für exakte reelle Schwellenbits impliziert `Scalar.LocatedChoice` und damit `TreeR.SequenceLifting`. Unter LPO folgt sie aus `r29UniqueBinaryChoice`; weder `r31ComparisonChoice` noch `r29UniqueBinaryChoice` sind aus LPO allein hergeleitet.

* Für globalen Ω-Response sollen durch dieselbe Pi1-Suche simultane endliche Restenergie-Cuts und unter den expliziten Prinzipien universelle Haar-Repräsentierbarkeit und `SupData` ohne allgemeines `ChoiceNN` folgen. Diese Sätze sind NEUE KERNELKANDIDATEN.

* Unter denselben Prinzipien wird bounded monotone convergence für QStar als Konsequenz von modulusfreier reeller Vollständigkeit und G745 getestet.

## Abhängigkeiten und Grenzen

Formal vorausgesetzt: LPO und/oder UniqueBinaryChoice. Strikte Implikationseigenschaften, konstruktive Unabhängigkeit, und Gültigkeit ohne diese Voraussetzungen sind NICHT bewiesen. Finite Beispielläufe sind keine Universalbeweise.

## Host

`bash PHASE_II/REV31/check_host.sh` führt targeted Builds für G752 und G753, `lake build`, Fail-Closed-Audit und #print axioms für alle neuen Theoreme aus. Vor dem erfolgreichen Hostlauf gelten alle Ergebnisse ausschließlich als Prüfkandidaten.
