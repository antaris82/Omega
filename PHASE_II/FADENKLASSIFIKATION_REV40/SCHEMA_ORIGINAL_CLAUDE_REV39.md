# Fadenklassifikation – Schema (Kandidat, Rev39)

Status: **kandidat**. Dies ist Vorarbeit. Die Fadenkarte selbst und ein Astra-Lauf kommen erst danach.

## 0. Reihenfolge

1. Die offenen Voraussetzungen schließen oder als Future-ToDo markieren (läuft: 26 ungeklärt).
2. **Die Fäden klassifizieren (dieses Dokument).** Das ist redaktionelle Arbeit, die das Werkzeug unterstützt.
3. Erst danach den Fadenkarten-Lauf über die bestätigte Klassifikation machen.
4. Erst danach den Astra-Lauf: Konvergenzsuche zwischen den bestätigten Fäden.

Bis Schritt 2 abgeschlossen ist, hat der Lauf von `tools/fadenkarte` nur Infrastrukturcharakter. Seine 6 Hauptfäden stammen aus einer Probekonfiguration. Sie sind keine Klassifikation. Das Gate meldet folgerichtig `NOT_READY_FOR_UNQUALIFIED_CONVERGENCE`.

## 1. Ebenen

| Ebene | Gegenstand | Festlegung |
|---|---|---|
| S | Substrat: Listen/Wörter und Typentheorie | fest; kein Faden, sondern Ursprung |
| D | Disziplin, z. B. Ordnung/Zahlaufbau, konstruktive Analysis, konstruktive Logik/Wahlprinzipien, Algebra, Bilinear-/quadratische Formen, Kombinatorik der Bäume, Maß/Energie-Funktionale | redaktionell |
| K | Komplex: Bündel stark überlappender Themenfäden, innerhalb einer oder über mehrere Disziplinen | redaktionell, graphgestützt |
| F | Faden: festgelegt durch Zielsätze; der Träger ist die Abhängigkeitshülle | Zielsätze redaktionell, Träger automatisch |
| U | Unterfaden: Faden mit `teil_von` auf einen Faden; die Verschachtelung ist beliebig tief | redaktionell |

Beispiel für einen Komplex: **„Komplexe und Split-Strukturen“**. Darin liegen mögliche Fäden:

- Clifford-Algebren mit dem Unterfaden gerade Clifford-Klassifikation
- Quaternionen
- Lie-Klammern und Lie-Basen
- Zorn-Vektormatrixalgebra mit den Unterfäden G₂-Koordinaten/-Wurzeln und Derivationen
- split-komplexe Strukturen
- Bilinearformen der Signatur (1,3), also die B13-Kette, als quadratische Formen

Die Fäden überlappen sich. Darum ist der Komplex die Einheit und nicht ein einzelner Faden.

## 2. Mitgliedschaft (mehrfach erlaubt)

- Ein Faden hat eine Menge von Disziplinen. Er ist **intradisziplinär**, wenn diese Menge genau ein Element hat, sonst **interdisziplinär**. Das wird abgeleitet und nicht gesetzt.
- Ein Faden kann in mehreren Komplexen liegen. Seine Rolle wird **je Komplex** vergeben: `haupt` oder `neben`. Ein Faden kann also in K₁ Hauptfaden und in K₂ Nebenfaden sein.
- Ein Modul oder Satz kann mehreren Fäden angehören, jeweils mit dem Gewicht `primär` oder `sekundär`.
- Nebenfäden werden vollständig erfasst. Das Werkzeug liefert dazu alle Nutzer eines Trägers außerhalb der Träger; die Redaktion bestätigt oder verwirft jeden Kandidaten.

## 3. Typisierte Beziehungen

| Relation | Bedeutung | Beleg |
|---|---|---|
| `teil_von` | Verschachtelung U ⊂ F | redaktionell |
| `traegt` | Ein Zielsatz von A liegt im Träger von B | automatisch, Graph |
| `kreuzt` | gemeinsame Trägerknoten ohne Enthaltensein | automatisch, Graph |
| `transportiert` | dieselbe Struktur in zwei Fäden | **nur mit benanntem kernelgeprüftem Satz**, z. B. Isomorphie oder Transport |
| `obstruiert` | Ein No-go-Satz des einen Fadens begrenzt den anderen | benannter Satz |
| `analog_kandidat` | vermutete Strukturgleichheit ohne Satz | filterbar; kein Konvergenzbeleg |

`analog_kandidat` ist der Rohstoff für Astra. `transportiert` ist das, was Astra liefern soll. Eine Analogie ohne Satz wird nie als Konvergenz gezählt.

## 4. Konfigurationsformat (Erweiterung von FAEDEN_KONFIG)

```json
{
  "disziplinen": [{"id": "D-ALG", "name": "Algebra"}],
  "komplexe":    [{"id": "K-CPX", "name": "Komplexe und Split-Strukturen", "disziplinen": ["D-ALG", "D-FORM"]}],
  "faeden": [{
    "id": "F-ZORN", "name": "Zorn-Vektormatrixalgebra",
    "ziele": ["LocalStar....ZornG2Simple..."],
    "komplexe": {"K-CPX": "haupt"},
    "teil_von": null,
    "status": "kandidat"
  }],
  "relationen": [{"typ": "transportiert", "von": "F-A", "nach": "F-B", "beleg": "<Satzname>"}]
}
```

Die Disziplinen eines Fadens werden über seine Komplexe abgeleitet. Eine direkte Angabe ist nur als Ergänzung erlaubt.

## 5. Vollständigkeitskriterium (Gate vor der Fadenkarte)

1. Jedes Nicht-Verifikations-Modul hat mindestens eine Fadenmitgliedschaft oder eine explizite Marke `Infrastruktur` oder `Future-ToDo`. Derzeit sind 612 Module nicht zugeordnet, davon 476 außerhalb der Verifikation.
2. Jeder Hauptfaden hat redaktionell bestätigte Zielsätze.
3. Jede `transportiert`- und jede `obstruiert`-Kante nennt einen existierenden Satz.
4. Die Prämissenauflage enthält keinen Status `ungeklaert` im Träger eines Hauptfadens, sondern höchstens Future-ToDo.

## 6. Hilfsbefund: Graphcluster gegen Verzeichnisvorschläge

Die Themenkandidaten in `FADENZUORDNUNG_476_VORSCHLAEGE.tsv` sind verzeichnisbasiert. So erhält etwa ganz `LocalStars/Algebra` dieselben Kandidaten T16;T17;T18. Damit lassen sich Fäden innerhalb eines Komplexes nicht trennen.

Als Gegenprobe wurde eine Louvain-Gemeinschaftszerlegung des Modulgraphen erstellt. Die Kanten sind gewichtet nach der Zahl der T/V-Kanten zwischen den Konstanten zweier Module. Grundlage sind 1357 Module ohne Audit, mit Seed 1. Ergebnis: `GRAPHCLUSTER_R1.tsv` (7 Cluster) und `GRAPHCLUSTER_R3.tsv` (Auflösung 3, 36 Cluster).

Beobachtungen bei Auflösung 3:

- Die Algebra zerfällt nicht entlang von Verzeichnis oder Dateipräfix:
  - Lorentz-B13 und die Lie-Module liegen zusammen mit der History/Genesis-Kette in K001.
  - Clifford, der größere Teil von Zorn und ein Teil von Lie liegen in K008.
  - Ein Zorn-Rest bildet K014.
  - Das spiegelt reale gemeinsame Träger wider, also genau die Überlappung, die der Komplexbegriff abbilden soll.
- `Interfaces/LocalGlobalBridge` verteilt sich auf rund zehn Cluster. Die G-Kette ist also kein einzelner Faden, sondern ein Bündel.

Grenze dieses Befunds:

- Graphcluster sind syntaktische Abhängigkeitsgemeinschaften. Sie sind weder Disziplinen noch Fäden.
- Sie dienen nur als Vorschlag für die redaktionelle Komplexbildung.
- Die Zerlegung hängt von der Auflösung und vom Seed ab.

Reproduktion: `python3 cluster.py <graph.tsv> <out.tsv> <aufloesung>`
