# Rev38 – Konkrete Prämissenabbau-Schicht (Kandidat)

**Ausgangsbasis:** Rev37, von Nutzer hostbestätigt; 1.471 alte Lake-Module unverändert. Die nachfolgende Lean-Datei ist NICHT kernelgeprüft.

## Trennung der Arbeitsergebnisse

- **455** der **481** alten ungeklärten Kopfklassen sind nach der aktualisierten Binderabhängigkeitsanalyse als `kanonisch_im_geltungsbereich` eingetragen. Das ist eine **relative Statusklassifikation**, keine Beweisentlastung eines Satzes.
- **26** Kopfklassen bleiben `ungeklaert` (19 strukturelle Datenverträge und sieben Kopfklassen mit einigen geschlossenen Fällen).
- **5** vorher nicht registrierte Prinzipköpfe sind als `nicht_kanonisch` aufgenommen: die Zahl wächst von 42 auf 47. Dies sind keine fünf neu eingeführten Axiome.
- **28** auffällige Vorkommen wurden sachlich geprüft: **26** sind nur die zwei konkreten rationalen Zahlfakten für die festgelegte Arität `TreeN.succ TreeN.one`. **Zwei** sind im alten Bestand bereits vollständig entlastbar (`b22_actual_response_biv`, `omegaFiniteFreeResponse_exists_independent`).
- **16** neue Lean-Wrapper-Kandidaten decken die **26** festen elementaren Arithmetikhypothesen ab. **Die alten Sätze behalten ihre alten Signaturen**; praktisch gibt es bei erfolgreicher Kernelprüfung neue, aufrufbare Fassungen ohne diese Hypothesen.
- **10** Datenkonstruktionen zeigen Nichtleerheit an bewusst eingeschränkten Parametern bzw. in trivialen Beispielen. Sie beweisen weder globale Inhabitation noch Nichttrivialität. Die anderen 9 Datenverträge sind weiterhin offen.

## Grundlagen für die 26 Arithmetik-Vorkommen

Es genügt, zwei Satzkandidaten zu prüfen:

```
(0 : QStar) < natCast (TreeN.succ TreeN.one)
(0 : QStar) ≤ natCast (TreeN.succ TreeN.one) + -1
```

Die Originalquellen enthalten bereits `TOField.natCast_pos`, `TOField.natCast_one` und die Ringrechnung `add_sub_cancel_right` (Beweisschema in G464). Die Anschlusslemmata G767 spezialisieren diese auf den **tatsächlichen b=2 Fall**. Sie sind **keine** Beweise für beliebige Arität oder andere Skalare.

## Inhabitation und Vakuität

`INHABITATION_19.tsv` benennt jeden Vertrag, eine konkrete mögliche Konstruktion und die Einschränkung. Beispiele: `ReversibleGraphMap` ist am selben Graphen durch die Identität vorhanden, nicht automatisch zwischen LocalStar und Ω; `OmegaT4CarrierEquivalence` ist für V=CV four durch die Identität besetzt, nicht für den globalen Response-Träger; `OmegaCoMovingMove` existiert mit Betrag null, ohne dass eine echte Variation gezeigt wird. Bei `RPosW 0` und `WEdge b 0` ist universelle Inhabitation sogar nicht zu erwarten.

## Was nicht als geschlossen zählt

- Die 455 Kopfklassifikationen entfernen keine Satzvoraussetzungen.
- Die 16 Wrapper sind vor Hostprüfung **Kandidaten**. Nach Hostprüfung bleibt der alte bedingte Satz bestehen, bis seine Anwendungen konkret migriert sind.
- Die 10 konstruierten Datenbeispiele sind nicht gleichbedeutend mit Nichtleerheit beliebiger Instanzen der 19 Typfamilien.
- Die fünf weiteren Prinzipien bleiben ausdrücklich nichtkanonisch.
- Die zwei b12b-Formelziele werden ohne exakten Lean-Beweis als offene Future-ToDos markiert.

**Kontrollauftrag:** `PHASE_II/NONCANONICAL_CLOSURE_REV38/check_host.sh`; volle alte Module vor Integration weiter byteidentisch.
