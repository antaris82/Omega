# Rev14 – produktive Integration und Rekonstruktionskandidat

Basis: Rev12-Freigabe. Alle 1425 Lake-Quellen der Basis sind unverändert. G733 übernimmt die 16 extern kernelgeprüften Sätze (Rev13, Quellen-/Protokollhash verifiziert); nur abschließende Axiomabfragen wurden in das Audit verschoben. G734 ergänzt neun öffentliche Kandidatensätze. Kein neuer lokaler Kerneltest. Beide Module folgen dem Legacy-Importsystem ihrer Provider. Beide stehen direkt in der bestehenden Default-Bibliothek R87_GaugeAndGreen.

## B12.5 – erster Rekonstruktionsschritt

Der Green-Wert wird mittels G733 und Teleskopieren auf der linken/rechten primitiven Wegstrecke als natürliche Anzahl gemeinsamer Kanten der beiden zertifizierten Ankerwege ausgedrückt. Beide Weglisten sind nach G35 duplikatfrei. Die Formulierung zählt Schnittkanten, sie konstruiert noch keinen geordneten gemeinsamen Weganfang. Die Diagonale ist die natürliche Ankerdistanz, Symmetrie folgt aus der vorhandenen Green-Symmetrie.

G173, G193 und G191 liefern den konkreten Matrixadapter: Summation der tatsächlichen DtN-Einträge gegen eine Spur ist der berechnete Strom. Die tatsächliche Green-Spalte löst die geerdete Matrixgleichung, und jede andere Lösung mit Nullankerwert stimmt auf den Terminals überein. Der explizite Nullankerblock des erweiterten Inversen ist Gauge-Koordinate, keine physische Erdung. Die daraus ablesbaren Distanzen werden über G212 identifiziert. NodupL ist eine Listenrepräsentationsbedingung. DedupL steht im Bestand bereit; der explizite Adapter für beliebig bezeichnete, deduplizierte Terminalmengen und der Wegknotenquotient folgen separat.

Das wieder ausgeführte, unveränderte exakte Modell `PHASE_II/modelle/dtn.py` prüft die vollständige abstrakte Rekonstruktion auf endlichen Vergleichsbäumen. Die Ergebnisse belegen nicht die Kompilierbarkeit von G734. Offene formale Kernpflicht: Codes (Terminal, Wegposition), gemeinsame Präfixlänge, Gleichheit, Nachbarschaft und eindeutige terminalmarkierte Isometrie. Nicht rekonstruierbar: terminalfreie Äste, originale Ω-Adressen und ursprüngliche Elternrichtung. Gewichtete Kanten erfordern zusätzliche Information.

## Host

`bash PHASE_II/REV14/check_host.sh` – ein inkrementeller Default-Build und Axiome der zwei neuen Module. Kein `lake check`, kein Voll-Export, kein alter Vollaudit. Die Statusänderung zu integriert erfolgt erst nach diesem grünen Lauf und ggf. Patchübernahme. `CLEAN_HOST_CHECK.sh` ist der größere Konsolidierungslauf.

Historischer Kandidatenbericht. Aktueller Hoststatus: Rev14 integriert, Rohlogs extern; siehe Registry release_rev14.
