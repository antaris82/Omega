# R236 – Zeugenbahn und relative Iterationsabstände

R235 nach beiden gelieferten Patches exakt reproduziert. Hostarchiv: beide SHA256SUMS geprüft, beide Checked-Dateien byteidentisch regeneriert, Originalvalidatoren 340/361 PASS. Negativlog enthält Fehler im falschen Nullschritt-Satz und seinem Folgesatz; kein eigener Lean-Lauf. R235 isoliert kernelgeprüft, keine produktive Integration. Alle anderen bisherigen Lean-Dateien unverändert. R228QFormTail bleibt separat.

## Mathematik und neue Prüfkandidaten

G565 `omegaHaarCompletion_responseIterate_inverse` liefert eine linke Inverse für jede Iteration (vertauschte Sektorindizes). Daher ist jede Iterationsabbildung injektiv. Bei T^m W = T^(m+k) W folgt durch `responseIterate_add` und Injektivität W = T^k W. R235 schließt jedes nichtleere k aus. `TreeN.le_total` und `TreeN.exists_of_le` liefern konstruktiv die vergleichbaren Fälle m≤n oder n≤m und die additive Differenz. Folglich ist die gesamte Zeugenbahn injektiv. Keine importierte Zahl, keine neue Iterationsdefinition. Zusätzlich gilt über G565: E(T^m X,T^(m+k)Y)=E(X,T^k Y) für beliebige X,Y. Das ist eine Invarianz unter gemeinsamem Iterationsversatz, keine neue physikalische Dynamik.

Die Injektivität erlaubt eine Ordnung auf der markierten Zeugenbahn durch Transport der TreeN-Ordnung, beweist aber keine unabhängig vom Index oder von der Orientierung ausgezeichnete Zeitordnung. Die inverse Wirkung existiert bereits; das Umdrehen der Iterationsrichtung bleibt möglich. Energieerhaltung kann keine strikt monotone Uhr aus der Energie allein liefern. Auch ist die Energiepaarung im Allgemeinen keine injektive Kodierung des Lag (für symmetrische Paarungen und reversible Isometrien sind Vorwärts- und Rückwärts-Autokorrelation gleich). Kein globaler Zeitparameter, keine Kausalität, keine physikalische Zeit. Direkte Eigenraumäquivalenzen von T und die anderen lokalen/globalen Aritätsübergänge bleiben offen.

## Infrastruktur

Vier neue Prüfkandidaten in R236_ResponseOrbit.lean; die Quellbasis wird in einer temporären kombinierten Datei wiederverwendet. Hostmodus base 361, orbit 365. Kein Lean/Lake in der lokalen Umgebung; keine Aussage über Kernelakzeptanz der vier neuen Sätze. Der produktive Kernelgraph bleibt unverändert. Der Ordnungs-Hauptfaden validiert Quelle + Dateihash + eindeutig passenden Deklarationskurznamen; Zeilenangaben sind nur Navigationshinweise. Bei abweichendem Hinweis wird die tatsächliche Zeile gemeldet. Das ist eine lexikalische Quellprüfung, keine neue Kernelidentitätsprüfung. Source-Hash-Änderungen bleiben prüfpflichtig. Keine zusätzlichen historischen Datenarchive.

## Hostnachtrag

R236 ohne Patches 361/365 hostbestätigt; beide Prüftexte und Archivhashes reproduziert, Originalvalidatoren bestanden. Nicht produktiv integriert.
