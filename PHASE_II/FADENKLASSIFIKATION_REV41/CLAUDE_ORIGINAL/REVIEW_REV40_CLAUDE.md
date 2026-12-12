# Rev40 – Hostprüfung und Review Tranche 1 (K-CPLX, K-ZORN, K-B13)

Status aller Inhalte: **kandidat**. Astra bleibt gesperrt.

## A. Hostprüfung

| Prüfung | Ergebnis |
|---|---|
| ZIP-SHA256 `5867517c…` | stimmt |
| Lean-Quellen gegenüber Rev39 | bytegleich; keine Kernelprüfung des Bestands nötig |
| `CLEAN_VERIFY.py` | PASS (vor und nach dem Patch) |
| `run_offline.sh` mit dem Rev39-Hostexport | PASS |
| `test_fail_closed.py` | PASS |
| **Reproduzierbarkeit** | **Fehler, gepatcht.** Die Ausgaben hingen von `PYTHONHASHSEED` ab: Mengenreihenfolge und Gleichstände bei `most_common`. Bei Seed 1 gegenüber Seed 2 unterschieden sich 18 Zeilen in MODULE_ZUORDNUNG, 325 in BEZIEHUNGEN und 13 in PRIORISIERTE. Die ausgelieferten Dateien ließen sich nicht reproduzieren. |

**Patch:** In `generate_classification.py` sind drei Stellen jetzt deterministisch sortiert. Die fünf betroffenen Ausgaben wurden neu erzeugt, die Hashes in `CLEAN_MANIFEST.tsv` und `DIFFERENZ_ZU_REV39.tsv` nachgezogen. Danach sind alle Ausgaben unter den Seeds 1, 2 und 3 identisch, und ein Neulauf gibt die Projektdateien bytegleich wieder.

**Hinweis:** Der Schlüssel `quellen_sha256.rev39_registry` in `FADEN_TAXONOMIE_SUMMARY.json` hasht die *aktuelle* Registry, also die von Rev40. Der Name sollte entsprechend lauten, zum Beispiel `registry_eingabe`.

## B. Methodische Befunde (gelten für alle 25 Komplexe)

1. **Die Zielsätze werden nach Namen bewertet.** `goals_of_modules` vergibt Punkte für Wörter wie `iff`, `unique`, `canonical` im Namen und für fehlende Nutzer. Nur 213 der 280 Zielsätze sind verschieden. Beispiele:
   - `r31BMC_iff_lpo_of_uniqueBinary` ist Ziel von 6 Fäden, darunter T01 „Typentheorie“.
   - `omegaHaarLocalPlaneMap_intertwines` ist Ziel von 5 Fäden, darunter T18 „Zorn“.
   - Der Endsatz der G₂-Einfachheit heißt `phaseD_gate`. Nach Namen ist er nicht auffindbar.
   
   Die Existenzprüfung ist in Ordnung. Die Auswahl der Endziele trägt sie aber nicht.
2. **Die 860 alten Registermitgliedschaften sind ungeprüft.** T18 (Zorn) enthält 14 B13-Module, die in **keiner** Richtung einen direkten T- oder V-Bezug auf ein Zorn-Modul haben (`TRANCHE1_MITGLIEDSCHAFT_T16_T17_T18.tsv`). Das Review darf sich deshalb nicht auf die 476 neuen Zuordnungen beschränken.
3. **T16 ist heterogen.** 54 Module stützen sich direkt auf den Clifford-, Quaternion- und Lie-Kern. 21 Module der Genesis-Kette haben keinen direkten Kernbezug. Empfehlung: die Genesis-Kette zu U-16-BIRTH zusammenfassen oder als eigenen Faden führen.
4. **Homonyme.** „split“ bedeutet an verschiedenen Stellen Verschiedenes:
   - `omegaRepresentedResponse_split_fixed_iff_current` (Ziel von T24, T42, T43) meint die Aufspaltung einer Dualisierung.
   - Das Muster `Split` in U-42-TWIST erfasst 11 Netzwerkmodule über Verzweigungssplits (G69, G80, G81, G89, G92, G96, G97, G99, G170, G171, LinearSplitBridge).
   - Echte Split-Strukturen finden sich in G662 und G664 sowie in der Zorn-Algebra selbst (isotrope Norm).
   
   Empfehlung: einen neuen Unterfaden U-42-SPLIT mit expliziter Modulliste anlegen; Muster nur noch als Vorschlag verwenden.
5. **Lücken in den Unterfadenmustern:**
   - U-16-CLIFF verfehlt CliffordShell und CliffordSpinCerts.
   - U-18-ZORN verfehlt 10 Zorn-Module, darunter Carrier, Perm, History, Obstruction und Transport.
   - U-16-LIE verfehlt PLieBasis, PLieTransport, FullLieBasis und ResponseLie.
6. **D-PHYS / K-PHYS** widerspricht der Vorgabe: Die Dokumentation erzählt nur mathematische Geschichten. Empfehlung: T57, T58 und T65 nach ihrem mathematischen Inhalt benennen und den passenden Komplexen zuordnen, oder sie als ausgeschlossene Schicht markieren. Mögliche Benennungen:
   - T57: positive Paarungen, Kovarianz, Reflexionspositivität
   - T58: Höhen- und Skalenrelationen
   - T65: regionale Dualitätsobstruktion
   
   Ebenso ist K-META Infrastruktur und kein Faden.
7. **Zählung der Prämissen:** `praemissen_als_Future_ToDo_dokumentiert: 73` vermischt zwei Arten von Köpfen.
   - Die 47 nichtkanonischen Köpfe sind bereits klassifizierte Prinzipien wie LPO, UBC und Σ₁-CA. Sie sind keine Future-ToDos.
   - Offen sind nur die 26 ungeklärten Köpfe.
8. **Satzindex:** 6.858 Sätze stehen auf `ungeklaert`, haben aber keine offenen Binderklassen (zum Beispiel `composition_algebra`). Ihr Status ließe sich aus der Kopfklassifikation mechanisch ableiten. Das ist Buchführung und keine Beseitigung von Voraussetzungen.
9. **Die 17 „quellgeprüften“ Neuzuordnungen** prüfen im Code nur, ob Deklarationsnamen in der Quelle vorkommen (`CURATED`). Sachlich sind sie plausibel, sollten aber nicht „fachlich geprüft“ heißen.

## C. Tranche 1: Ergebnisse

- **`TRANCHE1_ZIELSAETZE_ALGEBRA.tsv`:** 45 Entscheidungen zu T16, T17, T18, T42 und ihren Unterfäden, im verlangten Ergebnisformat und jeweils mit Quellort.
  - 11 bisherige Zielsätze verworfen oder umzuordnen, darunter `b20_canonical_zorn_orientation` (eine Normierungskonstante) und `omegaHaarLocalPlaneMap_intertwines` für T18.
  - Die neuen Endziele bilden drei Geschichten:
    - **Zorn:** Split-Kompositionsalgebra (`composition_algebra`) → Derivationen ≅ C14 → Cartan-Algebra vom Rang 2, Serre-Relation mit Eintrag −3, einfach (`phaseD_gate`), also Typ G₂.
    - **B13:** invariante Form bis auf Skalar eindeutig (`b12h_target`) → Gram-Matrix diag(5/4, −1, −1, −1) → Vorzeichen nicht kanonisch (`b13a`, `b13v`) → Historienverträglichkeit legt die Normierung fest (`b18`) und folgt nicht aus der Zulässigkeit (`b19`).
    - **Clifford/Quaternion:** gerade Unteralgebra ≅ Hamilton-Quaternionen über K mit Zentrum K (ω² = 5); Bivektoren ≅ schiefe Endomorphismen.
  - Alle 45 Sätze sind axiomgeprüft: nur propext und Quot.sound.
- **`TRANCHE1_BEZIEHUNGEN.tsv`:** 5 `transportiert`- oder `obstruiert`-Kanten mit benannten, kernelgeprüften Zeugensätzen, 2 kernelbelegte `kreuzt`-Kanten und 2 `analog_kandidat`. Darunter:
  - Quaternionen → gerade Clifford-Algebra (Lie-Einbettung)
  - Quaternionen → Der(Zorn)
  - P-Lie ≅ gl₃
  - Zorn ⟂ jede assoziative Darstellung (`zorn_assoc_collision`)
- **`G769PCarrierZornDerivations.lean` (neu, kandidat):** `LocalStar.PLie.r40PCarrier_zornDerivation`. Für P-Träger gilt: Derivation der Zorn-Algebra ⇔ spurfrei; die Abbildung ist Lie-verträglich und injektiv. Der Satz setzt `linT_iso` und `derivZ_lie_hom` zusammen. Er ist der fehlende Zeugensatz, damit die Kante U-16-LIE → U-18-DER als `transportiert` gelten kann. Hostgeprüft mit propext und Quot.sound, nicht integriert, lose Datei.
- **Nicht abgedeckt:** K-HOL (T39 bis T41) und T43 bleiben für Tranche 2.

## D. Offene Punkte für die Integration

- Die Statuswerte `neu_quellbestaetigt` und `quellbestaetigt` sind Reviewurteile. `redaktionell_bestaetigt` bleibt der redaktionellen Freigabe vorbehalten.
- Für T16 eine Aufteilung entscheiden: Kern (Clifford, Quaternion, Lie) gegenüber Genesis-Kette.
- Für T18 die B13-Module ohne Zorn-Bezug aus der Mitgliedschaft nehmen.
