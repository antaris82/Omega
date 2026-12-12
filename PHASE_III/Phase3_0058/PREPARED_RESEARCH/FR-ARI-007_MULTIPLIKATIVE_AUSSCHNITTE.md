# FR-ARI-007 — Welche Zetafunktionen erzeugt Ω? Multiplikative und spektrale Ausschnittstruktur

**Version 2** (ersetzt v1 `fb30c5eb…` und die Zwischenfassung `f54edf27…`). Ausdrücklich eingearbeitet ist ChatGPTs `CRITICAL_REVIEW.md` (3.0057, PREPARED_RESEARCH).

**Status:** `vorbereitet` · eigenständiger Faden. **Bearbeitung durch Claude**; ChatGPT treibt parallel den Projektionsfaden. Keine Aktivierung als produktiver Faden ohne Freigabe durch Antaris.

## Leitsatz

Nicht die Zetafunktion bestimmt, welche Mikrostruktur wir brauchen. Die Mikrostruktur bestimmt, welche Funktionen und Operatoren aus ihr folgen.

Der Faden ist deshalb **deskriptiv**: Er katalogisiert die Zeta-artigen Objekte, die Ω tatsächlich erzeugt, und die Operationen auf Ausschnitten, die sie verknüpfen. Ein Euler-Produkt ist ein möglicher Ausgang, kein Ziel. Die Nichtkommutativität der Mikrostruktur wird nicht beseitigt, damit eines entsteht.

## Korrekturen gegenüber v1 (übernommen aus ChatGPTs Prüfung)

1. „A3 ist das Tor zu jeder spektralen Brücke“ ist **zurückgezogen**. A3 ist höchstens das Tor zur *Euler-Produkt-Route*, also zur Faktorisierung über multiplizierte Eigenwerte. Nichtkommutative Operatorstrukturen können eigene spektrale Gesetze haben.
2. Endlicher Ausschnitt bedeutet nicht automatisch entscheidbar. Entscheidbar ist eine Aussage nur, wenn auch die verwendeten Prädikate und Koeffizienten konstruktiv entscheidbar sind. Rationale QStar-Daten sind es, Gleichheiten in TreeR im Allgemeinen nicht.
3. q ist ein Ausschnittparameter, kein intrinsisch ausgezeichneter Primknoten. Die arithmetische Irreduzibilität (A2) ist gewöhnliche Multiplikation. Neu wäre nur eine *geometrische, energieverträgliche* Faktorisierung, und die scheitert (A1).
4. Wortsummen und Orbitsummen sind verschiedene Zählmaße. Multinomialfaktoren verschwinden nicht allein dadurch, dass die Gewichte kommutieren.
5. Ein Spektralzeta-Produkt würde nichts über Nullstellen einer Fortsetzung beweisen. W ≅ ℓ² allein zeichnet keinen Operator aus.

## Bestand (kernelgeprüft, Anker)

- **Gleichteilung und Zylindergewichte:** G254 (`omegaNoteChildValue`, `omegaNoteSubdivide_conserves`, `omegaNoteInterior_harmonic`), G255/G260 (`omegaNoteDecay`, `_eq_layerPower`), `r96D_decay1`.
- **Schichtwiderstand:** G215 (Rekursion), G218 (Fixpunkt β/(1−β)), G260 (exakter Rest).
- **Haar-Spektrum je Arität q:** G444 (`omegaHaarEnergyRate q n = (q−1)q^n`, Gewichtsrelation), G449 (Operator, diagonal in der Haar-Basis), G690 (Vielfachheit (q−1)q^n, kumulativ q^N−1), G698 (Weyl-artige Zählung), G453 (Resolvente), G693 (regionaler Vladimirov-Kern).
- **Response-Geometrie:** G186 `omegaPairReducedConductance_eq_inverse_distance`, G65 Serienreduktion, G178 reduziertes DtN.
- **Ultrametrik und ℓ²:** DepthGeometry `bdR_ultrametric`, B06-Zylinder, 3.0038 (energetische Ultrametrik, harmonische Skala, keine Ringidentifikation), `L2Codes`, W ≅ ℓ² (Parseval).
- **Kopplungsquote:** 3.0056/3.0057 kernelgeprüft: κ(p) = Σ_{m>p} 1/m² − 1/(2p) (extern ψ′(p+1) − 1/(2p)), κ(p) = κ(p+1) + (p−1)/(2p(p+1)²), strikt fallend.
- **Arithmetik:** `DvdN`, `CoprimeN` (NormalFormCompatibility). Kein Primbegriff.

## Katalog: Zeta-artige Objekte aus Ω

Statusangaben: **K** = kernelgeprüft, **H** = exakt hergeleitet bzw. gerechnet, **M** = Modell jenseits des Bestands.

| Nr. | Objekt | Herkunft | Form | Status |
|---|---|---|---|---|
| Z1 | Kopplungsquote über Aritätsstufen | Summe über q (Inklusion Child b ⊂ Child (b+1)) | Polygamma: ψ′(p+1) − 1/(2p) | **K** |
| Z2 | Haar-Spektralzeta je Arität q | G444/G690 | (q−1)^(1−s)·(1 − q^(1−s))^(−1), lokaler Faktor von ζ(s−1) | **H** (aus K-Daten) |
| Z2′ | Haar-Zustandssumme je Arität q | G255 | (1 − q^(1−s))^(−1) | **H** |
| Z2″ | vervollständigter Schichtwiderstand | G218 | 1 + F(1/q) = (1 − 1/q)^(−1) | **H** |
| Z3 | Spektralzeta bei ebenenweiser Arität (periodisch q₁,q₂) | Verallgemeinerung von G444/G690 | (λ₀^(1−s) + λ₁^(1−s))·(1 − (q₁q₂)^(1−s))^(−1) | **M** |
| Z4 | Produktträger (Strahlenpaare) mit Tensoroperator | hypothetisch | ζ_{q₁}·ζ_{q₂} | **M**, Träger in Ω offen |

## Algebra der Operationen (Befunde)

- **Inklusion von Aritäten** (Child b ⊂ Child (b+1)) gibt Summen über q, also Polygammawerte (Z1). **K**.
- **Bündelung von Ebenen** ist auf der Maßebene invariant (β^g). Der radiale Widerstand renormiert mit einem Polynomfaktor (V2). Der **vollständige Dirichlet-Response ist nicht verträglich**:
  - Kron-Reduktion des zweistufigen q-ären Baums (Wurzel geerdet) auf seine Blätter ergibt exakt E = Σx² − Σ_Gruppen (Σ_Gruppe x)²/(q+1). **H**, unabhängig nachgerechnet für q = 2, 3, 4.
  - ChatGPTs Werte 2 bzw. 4/3 sind bestätigt. Ein Stern mit einem einzigen Leitwert kann die Geschwisterkopplung nicht abbilden.
- **Ebenenreihenfolge (abwechselnde Arität):**
  - Der radiale Widerstand ist reihenfolgeabhängig: 1/q₁ + 1/(q₁q₂). **H**.
  - Die Distanzen sind es ebenfalls (aa→ab: 2, aa→ba: 4; nach G186 Leitwert 1/2 bzw. 1/4). **H**.
  - **Neu (Z3, Modell):** Auch die Spektralzeta hängt von der Reihenfolge ab.
    - Für (2,3) ergibt sich (1 + 4^(1−s))/(1 − 6^(1−s)), für (3,2) dagegen (2^(1−s) + 3^(1−s))/(1 − 6^(1−s)).
    - Beide tragen den Nennerfaktor an der **Periode 6**, nicht die Faktoren an 2 und 3. Spektral „sieht“ der verschränkte Baum das Bündel 6, nicht seine Primfaktoren.
  - **Warnbefund:** Bei s = 2 gilt zufällig Zeta(2,3) = ζ₂·ζ₃ = 3/2. Für natürliche s in [2,40) ist s = 2 die einzige solche Stelle (exakt geprüft). Ein einzelner Wert, auch ein „schöner“, ist kein Strukturbeleg.
- **Tensorprodukt** multipliziert die Eigenwerte, und dann faktorisiert die Spektralzeta (Z4). Das ist die einzige bisher gefundene Operation, die Produkte liefert. Sie setzt einen **Produktträger** voraus, etwa Paare von Strahlen, also ein zweidimensionales Objekt. Ein solcher Träger ist in Ω nicht nachgewiesen.

**Zwischenbilanz:** Ω kombiniert Ausschnitte nach bisherigem Befund additiv (Inklusion) oder verschränkt (Ebenenfolge). Keines von beiden ergibt Euler-Produkte. Multiplikativ sind nur skalare Gewichte und Blattzahlen, nicht der Response. Das ist ein inhaltlicher Befund, kein Scheitern.

## Offene Aufgaben (je mit gleichwertigem Negativausgang)

- **B1 — Z2 als Kernelsatz:** ζ_q(s) für natürliche s ≥ 2 mit rationalem Restmodulus, reine Wiederverwendung von G444/G690. Kleinster sinnvoller nächster Schritt.
- **B2 — Z3 aus dem Bestand:**
  - Frage: Gibt es im Bestand Ausschnitte mit ebenenabhängiger Arität, und welche Haar-Raten tragen sie tatsächlich?
  - Bevor die Formel (q_{n+1}−1)·N_n als Ω-Aussage gelten darf, muss sie aus der Energie hergeleitet werden, nicht aus der Verallgemeinerung von G444.
- **B3 — A3 aufgespalten** (nach ChatGPT): skalare Invarianz, geometrischer Transport und Response-Quotient getrennt. Für jede in Ω auftretende Observable festhalten, ob sie nur von der Multimenge abhängt.
  - Bisher: Gewicht ja; Distanz, Widerstand und (Modell) Spektralzeta nein.
- **B4 — Produktträger:** Trägt Ω intrinsisch ein Produkt von Ausschnitten (z. B. Strahlenpaare mit Tensorenergie), oder nur Summen und Verschränkungen? Zuerst den Bestand prüfen (Paarstrukturen, MultiPair, Paarraum). Die Paarbildung im Paarraum ist komplex, nicht tensoriell; das ist nicht zu verwechseln.
- **B5 — Kron-Struktur der Bündelung:** Die reduzierte Blattenergie aus A1 ist selbst ein Operator (Geschwisterkopplung 1/(q+1)). Welches Spektrum hat er, und wie verhält es sich zum Haar-Spektrum des q²-Ausschnitts?

## Scope und Falsifikationskontrollen

- Derived-only: keine Primzahlen, kein ζ, kein Euler-Produkt als Annahme. Kein Mathlib, kein Nat/Int/Rat/Fin.
- Maß, Widerstand, Distanz, Response und Spektrum sind strikt getrennte Ebenen.
- Modellformeln (M) sind keine Ω-Aussagen.
- Einzelwerte sind kein Strukturbeleg (siehe Warnbefund).
- Endliche Rechnungen werden nicht globalisiert.
- Physikalische Deutung: keine. RH: kein Ziel, keine Leiter dorthin.

## Abgrenzung zur Riemann-Vermutung (unverändert in der Sache)

- Der Alpöge-Claude-Beweis (20.11.2026, Lean) behandelt ζ als gegebenes analytisches Objekt. Die Methode ist analytisch: Primzahlsummen, Dirichlet-Charaktere, Nullstellendichte. Die menschliche Begutachtung läuft.
- CNNA besitzt dagegen eine explizite Mikrostruktur mit intrinsischen Operatoren, auf der sich Struktureigenschaften konkret beweisen oder widerlegen lassen. Ein Import ist nicht Gegenstand dieses Fadens.

## Dateien

- `vorrechnung.py` und `.log`: V1–V6, PASS 226; von ChatGPT byteidentisch reproduziert (für V1–V4).
- `vorrechnung2.py` und `.log` (neu): A1-Kron-Formel, A1-Werte, radialer Widerstand, A3-Distanzen, Z2-Konsistenz, Z3-Reihenfolgeabhängigkeit mit s=2-Zufall, Z4-Faktorisierung, PASS 118.
