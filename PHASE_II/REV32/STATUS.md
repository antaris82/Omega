# CNNA Phase II / Rev32 – Wahlprinzipien und Gegentest

**Referenz:** Rev31, nach Hostpatch: 1573 Jobs PASS; 18/18 neue Hauptsatzprofile, nur propext/Quot.sound; fünf G752-Auswahlsätze axiomfrei. G752 und G753 bleiben byteidentisch.

## Neue mathematische Hypothesen (G754; Lean-Hosttest offen)

1. `r32DecidedCountableChoice ↔ r29UniqueBinaryChoice` ohne LPO. Die Rückrichtung kodiert P(k) durch `isZeroB(n)=true ↔ P(k)`; die Existenz der Zeugen ist punktweise aus der Entscheidbarkeit gesichert.
2. Unter `TreeR.LPO`: `r32Pi1CountableChoice ↔ r29UniqueBinaryChoice`. Die Hinrichtung G752 ist bewiesen; die Rückrichtung spezialisiert Pi1-Wahl auf Aussagen ohne inneren Index.

**Geltungsgrenze:** Eine Äquivalenz zwischen Auswahlprinzipien zeigt keine Herleitung von UniqueBinaryChoice aus LPO. Pi1-Relationalauswahl benötigt punktweise Entscheidung der atomaren Relation.

## Drei parallel untersuchte offene Pflichten

- **Vergleichsschnittstelle / Zahlengrundlage:** `r31ComparisonChoice K → SequenceLifting K` ist hostbestätigt. `LPO → ComparisonChoice K` bleibt offen; bei einzelner reeller Zahl liefert `zeroOrApart_of_lpo` nur eine Entscheidung in Prop. Die Quotientenkonstruktion liefert nicht automatisch einen Bool-Funktionswert.
- **Global Ω / Haar:** G744/G753 charakterisieren die Repräsentierbarkeit relativ zu Namen, Supremumsdaten und TailTight. Die 808 Datenbinder mit Kopf `OmegaHaarNamedEnergyCompletion` im älteren Export sind *Trägerparameter*, keine 808 eigenständigen Existenzannahmen. Eine kanonische universelle Konstruktion ohne Auswahl ist nicht nachgewiesen.
- **Energie / Modulus:** G745–G753 verbinden Restenergie, Cauchy-Erschöpfungen und BMC. Rationale universelle Schwanzdichtheit ist exakt LPO. Bei reellen Potentialen ist die hinreichende Richtung ohne zusätzliches Wahlprinzip offen. `OmegaChainPrimitiveTailMod` und `OmegaPinnedRealEnergyCauchy` sind semantisch getrennt zu prüfen.

## Offene Bewertung der Kopfstatistik

Rev31-Registry hat 896 Klassen (378 relativ kanonisch, 38 explizit nichtkanonisch, 480 ungeklärt). Das ist *kein vollständiger frischer Hostexport*: die neuen Prämissenklassen nach Rev23 enthalten teilweise Nullvorkommen. Nicht pauschal hochstufen. Das Gesamtprojekt hat 1459 Lake-Module nach Aufnahme von G754.

## Tests

- Statische Integrität, Anker-, Layer- und Importprüfung: separat durchführen.
- Kernel-/Axiomprofil G754: **nicht lokal geprüft**, Hosttest benötigt.
- Kein `Classical.choice`, `sorry` oder `native_decide` im neuen Quellenmodul; diese lexikalische Prüfung ersetzt nicht den Kernel.
