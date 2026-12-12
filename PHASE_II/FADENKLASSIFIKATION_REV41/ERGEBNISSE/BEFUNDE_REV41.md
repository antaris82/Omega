# CNNA Rev41 – semantische Fadenprüfung und Übergabe vor Astra

**Status:** NOT_READY. Rev40-Hostpatch unverändert als mathematische Basis; **keine neue Lake-Mathematik**. Die G769-Datei wurde extern in der Rev40-Buildumgebung kernelgeprüft, ist aber noch **nicht** in ein Lake-Modul integriert.

## Korrektur der Methode

Die 280 automatisch durch Namen wie `iff`, `canonical` oder `unique` ausgewählten Ziele sind **als mathematische Endziele entwertet**. Darunter befinden sich nur 213 verschiedene Sätze. Für weitere Komplexe gibt es deshalb **keine automatische Aufwertung** mehr: Nur überprüfte Originaltypen, Abhängigkeiten und redaktionelle fachliche Argumente können einen Zielstatus begründen. `VOLLSTAENDIGE_ZIELPRUEFQUEUE_70.tsv` enthält 19749 vollständig nach Thread/Modul geordnete Satzvorkommen **ohne Namensscore**, nicht als bestätigte Endziele.

## Tranche 1 – belastbare Ergebnisse

- **45** Originalentscheidungen sind gegen vorhandene Satznamen, den Registermodulbezug und die Originalquellzeilen geprüft. Die Auswahlentscheidung stammt von Claudes Review; die Quellenexistenz wurde hier erneut überprüft.
- **158** ältere Mitgliedschaftsentscheidungen aus T16/T17/T18 liegen mit direktem T-/V-Befund vor; **1481** ältere Registry-Mitgliedschaftskanten sind in der Gesamtprüfung aufgeführt. Nicht geprüfte Kanten bleiben als solche markiert.
- **14 B13-Module im alten T18** haben in der vorliegenden Kernwahl keinen direkten T-/V-Bezug zu Zorn. Entfernung aus T18 ist *vorgeschlagen*, nicht automatisch vollzogen: Ein fehlender direkter Graphbezug ist kein Unmöglichkeitsbeweis.
- T16: Genesis-Kette und eigentlicher Clifford-/Quaternion-/Lie-Kern werden getrennt zur redaktionellen Entscheidung vorgelegt. `U-16-BIRTH` besteht bereits, die Überarbeitung nutzt es gezielt.
- T42: `U-42-SPLIT` ist als fachlicher Unterfadenkandidat für G662 und G664 ergänzt; Netzwerk-`Split`-Module werden nicht mehr allein über dieses Wort zugewiesen.
- G769: Lie-verträgliche Zorn-Derivation aus dem P-Träger als extern kernelgeprüfte Quelle; Import in die volle Lake-Umgebung steht noch aus. Die durch ihn gestützte Kante wird nicht als bereits integriert ausgewiesen.
- K-PHYS wird als mathematischer Positivitäts-/Skalen-/Dualitätskomplex umbenannt; K-META ist Infrastruktur und kein mathematischer Komplex.

## Nachgewiesene Grenzen

- `kein direkter T-/V-Bezug` ist weder mathematische Disjunktheit noch automatisch eine falsche Fachzuordnung.
- Eine Zieldeklaration, die im Kernel existiert, ist nicht deshalb der Endsatz eines Fadens.
- Gleiches Signaturpaar (1,3) von Quaternionen-Norm und B13-Form ist **keine** nachgewiesene Isometrie; der Faktor 5 begründet keine Konstruktion.
- Die 47 **nichtkanonischen** Köpfe sind zusätzliche, bereits klassifizierte Verträge. Nur die 26 **ungeklärten** Köpfe sind noch nicht klassifiziert. Es sind nicht „73 offene ToDos“.
- Fachliche Mehrfachzugehörigkeit bleibt erlaubt; vorhandene Altzuordnungen sind nur ein Revieweingang.

## Verbindliche Folgeprüfung

1. Tranche 2 mit K-HOL (T39–T41) und T43; anschließend sämtliche verbleibenden Komplexe anhand von Typen, mathematischen Endzielen, Gegenbeispielen und gegenseitigen Abhängigkeiten.
2. Alle alten und neuen Modulzuordnungen einschließlich Nebenfäden prüfen. Kein Freigabegate durch pauschales Future-ToDo umgehen.
3. Nach neuen produktiven Lean-Modulen frischen Graph-/Binderexport erstellen; keinen Rev39-Graphen als aktuellen Graphen ausgeben.
4. Erst nach bestätigten Zielmengen, Trägern und prämissenbezogenen Geltungsbereichen die Fadenkarte neu berechnen und Astra freigeben.
