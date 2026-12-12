# 3.0025 – Graphkette und Geometrie der Vorzeichenfamilie

## Hoststatus und Datenkorrektur

3.0024: 20 Deklarationen isoliert kernelgeprüft, kein Patch, keine neue Baseline, kein T/V-Export. 15 Profile propext + Quot.sound, 3 Quot.sound, 2 axiomfrei. 1083 produktive + 20 isolierte öffentliche Indexeinträge. Die zwei Module sind für DEFAULT und Export registriert; Produktivstatus erst nach Hostlauf. 17 weitere neue Kandidaten außerhalb Lake. 1120 öffentliche Indexeinträge insgesamt. Alle 1741 Quellen der letzten tatsächlichen Baseline unverändert. Das klassische Vergleichslemma des Hosts bleibt ausdrücklich außerhalb der mathematischen Quellen.

Die fehlende `phase_iii_integration_3_0018.knowledge_delta` ist aus dem erhaltenen Originalmerge der Lieferung 3.0019 ergänzt. Die archivierten Vollprojektgraphen der Lieferungen 3.0018, 3.0019 und 3.0020 wurden auf SHA-256 und N/T/V ausgezählt. Die exakte Mengendifferenz der ersten beiden Graphen stimmt mit dem ursprünglichen scoped Hostexport von 3.0018 überein: +75 N, +1003 T, +2249 V, keine Löschungen. Der nächste Hostlauf 3.0019 fügte 35 N, 531 T, 1044 V hinzu. Der neue Validator `PHASE_II/verify_knowledge_delta_chain.py` überprüft alle 18 tatsächlichen Merge-Verbindungen bis 3.0023 und den aktuellen Graphendpunkt, inklusive Originalhashes verfügbarer referenzierter Merge-Dateien. Die drei Negativkontrollen (fehlender 3.0018-Knoten, falscher alter Hash, falscher Graphendpunkt) werden abgelehnt. Kein fingierter Merge für 3.0024. Historische Quellarchive werden über ihre Hashes referenziert, nicht redundant erneut eingebettet. Nachweis: `HOST_EVIDENCE/KNOWLEDGE_CHAIN_REPAIR.json`.

## Klassifikation

`p3x_cofinal_classification_exists` ist nun isoliert kernelgeprüft. Jede schiefadjungierte, energiekontraktive und kofinal optimale Wirkung auf V besitzt eine eindeutig bestimmte Bool-Folge. Kofinale Optimalität bleibt vorausgesetzt; keine allgemeine Entscheidung auf TreeR. Keine zusätzliche ApproxData für die Bool-Extraktion. Die allgemeine Score-Vervollständigung ist davon getrennt. Der Interpretationsguard bleibt außerhalb der Beweisstruktur.

## Neue Kandidaten: SignGeometry

Mit M_{sigma,tau} als Maske derjenigen vollständigen Paarblöcke, deren Bits verschieden sind, folgt aus der komponentenweisen signed-J-Wirkung:

(J_sigma - J_tau) X = 2 J_sigma M_{sigma,tau} X.

Mit der bereits kernelgeprüften Energieisometrie ergibt sich die exakte quadrierte Energiedistanz 4 E(MX,MX). Die Normschranke folgt aus der Maskenkontraktion. Ist ein fester Block verschieden, erreicht sein normierter Einheitsvektor die Schranke 4. In der üblichen Operatornorm also Abstand 2 für verschiedene Folgen; keine Supremums- oder Normvollständigkeitsannahme für die Lean-Aussage, die nur die obere Schranke und den existierenden Einheitszeugen benutzt.

Bei Übereinstimmung auf den ersten r Blöcken ist die Differenzmaske unterhalb des Komplementes des geraden Schnittes P_{2r}. Damit ist die quadrierte Energiedistanz höchstens 4 δ(X,P_{2r}X). Die bekannte starke Präfixkonvergenz und die dyadische Abschätzung `omegaRealFourEps_shift` liefern starke Konvergenz aus schließlicher Übereinstimmung auf jedem endlichen Präfix. Aus punktweise schließlicher Übereinstimmung aller Bits folgt die Präfixbedingung mittels endlicher Induktion und Maximalindex, ohne abzählbare Auswahl. Umgekehrt liefert der Test auf e_{2i} bei jedem festen i wegen des Abstandes 4 schließliche Bitgleichheit. `p3y_signed_strong_iff` ist der entsprechende sequenzielle Satz auf dem wirklichen V, nicht auf einem endlichen Ersatzträger.

Mathematische Konsequenz: in der starken Operatortopologie ist die Familie bei üblicher Topologiedefinition mit dem Produktraum der Bits identifizierbar. In Operatornorm ist sie diskret. Eine explizite Topologie-Bibliothek, allgemeine Netze und eine formale Homeomorphie sind nicht Gegenstand dieses Deltas. Die gerichtete Referenz und die Nichtinvarianz festgehaltener Genesisdaten bleiben getrennt von der Zulässigkeit der Vorzeichenfamilie.

## Quaternionischer Anschluss und Grenze

Der in 3.0024 hergeleitete Weg auf V mit vierdimensionalem aktivem Teilträger und unveränderter J-Wirkung auf dem Komplement bleibt mathematisch, nicht kernelgeprüft. Er kippt genau zwei Blöcke und verlässt an allen inneren Punkten die optimalen Paarblöcke. Die allgemeine Fortsetzung, insbesondere auf beliebige Quartette und beliebige Vorzeichenfolgen, wurde nicht als neuer Lean-Satz geliefert. Kein Zeitparameter mit physikalischer Bedeutung. Rev48 und 196/289 bleiben offen.

## Evidenz

14.493 exakte rationale Assertions im endlichen Referenzmodell; kein universeller oder Lean-Beweis. Lokale statische Prüfung der 17 neuen Deklarationen. Lean/Lake lokal nicht verfügbar. Die tatsächliche Kernelprüfung und die Integration sind Hostaufgaben.
