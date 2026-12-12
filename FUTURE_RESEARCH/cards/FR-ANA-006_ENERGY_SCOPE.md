# FR-ANA-006 — Minimale konstruktive Domäne globaler reeller Energie- und Haar-Repräsentierbarkeit

**Status:** `offen_zurueckgestellt` · **Bereiche:** T06, T26, T27, T30, T31, T66; P01, P03, P04, P37, P39.  
**Wichtig:** Dies ist ein **analytischer Strukturvergleich**, nicht die alte Frage „LPO aus Bool-Folgen?“ in neuem Gewand.

## Gesicherte Ausgangslage

1. G746: `∀ rationale Potentiale mit beschränkter Energie, TailTight` **genau dann**, wenn LPO.
2. G746: Universelle reelle `TailTight` impliziert LPO. Mit `SequenceLifting QStar` ist die Rückrichtung unter LPO bewiesen.
3. G747: Primitive Kantenintegration reeller Belegungen und gepinnte Energieträger sind konstruktiv hergeleitet. Das löst den topologischen Integrationsschritt, nicht die universelle analytische Konvergenz.
4. G748/G750: Die Restenergiebedingung wird auf Cauchy-/Approximationsdaten der endlichen Erschöpfungsenergien reduziert; keine Wahl ohne entsprechende Datenannahme.
5. G744/G745 und G763: Haar-Bildcharakterisierung trennt Kantennamen, Supremumsdaten und `TailTight`. Für einzelne **benannte** Energiefolgen, Per-Precision-Approximationen oder Kantenfunktionen genügt LPO statt Σ₁-Komprehension.
6. G760/G763: `ComparisonChoice K ⇔ Σ₁-Komprehension ∧ SequenceLifting K`, und unter Σ₁-Komprehension ist `SequenceLifting` allein die verbleibende Komponente.

## Offene eigenständige Aufgabe

Kann man für eine **intrinsisch definierte, in den Anwendungen tatsächlich benötigte Unterklasse** von Ω-Potentialen (etwa aus globalem freiem Response, bestimmten Randdaten oder kanonischer Energiekonstruktion) die benötigten Repräsentanten und Restenergie-Moduli **aus der Konstruktion selbst** gewinnen, statt allgemeines `SequenceLifting` oder `ChoiceNN` vorauszusetzen?

Diese Frage ist ausdrücklich **nicht**: „Sind alle beschränkt-energetischen reellen Potentiale ohne Prämissen Schwanzdicht?“ Der universelle Anspruch hätte mindestens LPO-Stärke. Hier wird eine begründete **spezielle Domäne** gesucht, deren Auswahlvertrag möglicherweise durch die ursprüngliche Konstruktion bereitgestellt wird.

## Der nötige mathematische Scope

Bei jeder Kandidatendomäne festhalten: Anker, endliche Erschöpfungsfolge, Kantenbezeichner, `OmegaRealBoundedEnergy`, konkrete Cauchy-Namen, Modul-/Restenergie-Merkmale, Randbedingungen des Responses und lokale versus globale Aussagen. Zeigen, ob `TailTight`, `SupData` und Haar-Repräsentierbarkeit jeweils wirklich folgen oder nur unter zusätzlichem Vertrag gelten. Insbesondere darf die globale Aussage nicht aus einer endlichen Chartberechnung abgeleitet werden.

## Denkbare Angriffe

- Globale freie Response-Konstruktion auf ihre bereits mitgelieferten Energie-Restmoduli prüfen; keine allgemeine Existenzaussage stillschweigend übernehmen.
- Vergleichen, ob benannte Energieprofile aus G763 für die tatsächlich konstruierten Response-Familien canonical erzeugt werden. Eine gegebene Namensfunktion ist nicht automatisch hergeleitet.
- Ankerunabhängigkeit der Gradienten (G749) strikt von Existenz der **simultanen** Namen und vom reellen Lifting unterscheiden.
- Vergleich der Räume `Comp(omegaHaarWeightedForm)`, `Comp(energyForm)`, globaler Ω-Energieträger und ausgewählten Haar-Bildes als **verschiedene** definierte Objekte; Gleichheiten oder strikte Inklusionen sind separate Beweispflichten (Registry T66).

## Falsifikationskontrollen

- Erst prüfen, ob die behauptete Klasse tatsächlich kleiner als „alle beschränkten reellen Potentiale“ ist; andernfalls liefe der Nachweis auf LPO hinaus.
- Keine Umdeutung `TailTight` als automatische Folge der Energieschranke.
- Keine universelle Aussage aus „für jedes einzelne Potential gibt es *irgendeine* benannte Darstellung“, ohne einen simultanen Selektor zu konstruieren.
- Kein `ChoiceNN` als verstecktes Argument in der Definition einer **angeblich kanonischen** Domäne.

## Abschlusskriterium

Ein neuer, wohldefinierter Träger mit nicht-zirkulär konstruierten Namens- und Modulusdaten; Lean-Satz, der die präzise Restenergiebeschränkung und/oder Haar-Repräsentierbarkeit daraus ableitet; Beweis der Verbindung zum **konkreten** globalen Response, nicht lediglich zu einer frei ausgewählten repräsentierbaren Klasse. Alternativ: nachgewiesener Obstruktionssatz für eine genau bezeichnete, vorteilhaft erscheinende Datendomäne. **Trigger:** neuer strukturtheoretischer Befund aus Ω, DtN, Green oder Haar; ansonsten keine weitere Auswahltheorie-Kaskade starten.
