# Phase 3.0044 – Projektive Metrik aus komplexer Bestapproximation

## Erkenntnisstatus

3.0043 Host: 18 öffentliche Deklarationen aus 3.0042 produktiv, 18 aus 3.0043 isoliert nach zeilenerhaltendem Patch; 2 Hostkontrollen unpromotet. 1639 produktiv + 18 isoliert = 1657 kernelgeprüfte indizierte öffentliche Phase-III-Deklarationen (einschließlich Definitionen). 3.0044 hat 25 neue Deklarationen als statische Kandidaten, nicht als Kernelbeweise. Lean/Lake fehlen im lokalen Arbeitscontainer. Der Graph enthält ausschließlich tatsächliche Host-T/V-Exporte.

## Mathematischer Trockenlauf

Fixiere dieselben tatsächlichen Response-Daten `o,b,x,ρ` wie `P3hPairSpace`. Schreibe V für diesen Quotiententräger, R für `p3hPairRealize`, E für `p3hPairE`, h für `p3hHermitian`, C_z für `p3hPairComplexScale` und d(A,B) für `r86C_haarDist o (R A) (R B)`. J ist die bestehende komplexe Struktur; keine neue Auswahl von J. `r173RotationNorm` ist der **quadrierte** komplexe Betrag; `r173RotationInv` ist Konjugation, Inverse nur auf dem Einheitskreis.

Für E(A,A)=1 liefert der bestehende Projektor P_A B=C_{h(A,B)} A (`p3arLineProject`) die eindeutige Bestapproximation auf der komplexen Geraden. Definiere die zunächst gerichtete Entfernung D(A,B)=d(B,P_A B). Aus `p3ar_line_energy_split` und `p3as_difference_energy` folgt

    |h(A,B)|² + D(A,B)² = E(B,B).

Für normiertes B ergibt das D(A,B)²=1-|h(A,B)|². Symmetrie folgt aus Hermitescher Konjugation und Eindeutigkeit der nichtnegativen Wurzel; D≥0. D=0 bedeutet B=P_A B; bei normiertem B hat der explizite Koeffizient h(A,B) Betrag 1. Umgekehrt bedeutet B=C_z A wegen `p3ar_line_read` D=0. Kein Entscheiden der Nullheit oder Auswählen eines Repräsentanten nötig.

### Dreieck ohne Auswahl von Phasen

A,B,F seien normiert. Setze z=h(B,F), w=h(A,B). Dann |z|²≤1 (`p3ar_line_overlap_le_one`). `p3aq_phase_distance_scale` und `r88C_metric_sq_threshold` geben d(C_z X,C_z Y)≤d(X,Y). Die tatsächliche Bestapproximation an A ist nicht schlechter als C_{zw}A=C_z P_A B. Also

    D(A,F) ≤ d(F,C_z P_A B)
           ≤ d(F,C_z B)+d(C_z B,C_z P_A B)
           ≤ D(B,F)+D(A,B).

Dabei ist d die bereits bewiesene Haar-Normdistanz. Es wird keine Operatornorm, kein Phaseninfimum, keine neue Vollständigkeit, keine klassische Auswahl und keine zusätzliche reelle Zahlstruktur benötigt. Die Metrik ist die Sinus-/chordale projektive Metrik, nicht der Fubini-Study-Winkelabstand selbst. Auf normierten Vektoren ist D nur eine Pseudometrik. D=0 ist eine Äquivalenzrelation durch die bewiesenen metrischen Gesetze. Kongruenz links folgt aus den beiden Dreiecksungleichungen und rechts zusätzlich aus Symmetrie. Der Kandidat `p3atProjectiveSpace` ist der Quotient des normierten Subtyps nach dieser Relation. `p3atProjectiveDistance` ist mittels verschachteltem Quotient.lift definiert. Repräsentantenformel, Nichtnegativität, Symmetrie, Definitheit und Dreiecksungleichung werden direkt auf dem Quotienten formuliert. `p3at_ray_eq_iff_phase` beweist, dass die Nullrelation nicht lediglich ähnlich zur Phasenrelation ist, sondern genau ihr entspricht.

### Nichtleerheit und Trennung

Die bereits existierende Einheit `p3iPairUnit` liefert einen expliziten normierten Zustand. Für verschiedene i,j sind die Einheitsvektoren u_{2i},u_{2j} orthogonal und auch J u_{2i}=u_{2i+1} orthogonal zu u_{2j}. Die Adressen `p3g_address_even`/`odd` bezeugen die Verschiedenheit, nicht ein externes Indexsystem. Daraus folgt h(u_{2i},u_{2j})=0 und der quadrierte projektive Abstand 1. Das allein schließt globale totale Beschränktheit aus, nicht die lokale Kompaktheit jedes projektiven Punktes. Die lokale Obstruktion auf V darf nicht ohne Beweis auf den Quotienten übertragen werden.

## Adversarial Review

- Die quadrierte Entfernung ist keine Metrik: A=(1,0), B=(4/5,3/5), F=(7/25,24/25) als reelle Vektoren in zwei komplexen Koordinaten. D(A,F)²=576/625 > 18/25=D(A,B)²+D(B,F)².
- Ohne Normierung von A ist P_A B kein orthogonaler Projektor dieser Formel: A=2e, B=e liefert D²=9, während D(B,A)²=0.
- A und -A sind verschiedene normierte Vektoren, aber D=0. Deshalb ist die Definitheit erst auf dem Quotienten eine Metrikeigenschaft.
- Globaler Vorzeichenwechsel J→-J ändert den quadratischen Betrag der hermiteschen Paarung nicht. Gemischte Vorzeichen können ihn ändern: A=(3/5,0,4/5,0), B=J A, J' mit zweitem Block negiert. D_J²=0, D_J'²=576/625. Damit ist eine Auswahlunabhängigkeit von J widerlegt im rationalen Referenzmodell; kein universelles Identifikationsgesetz. Nicht automatisch auf andere Orientierungsfamilien oder physikalische Symmetrien übertragen.
- Die Daten o,b,x,ρ und die bestehende J-Wirkung sind im Geltungsbereich fest. Keine Kanonizitätsbehauptung für deren Wahl, keine Identifizierung aller Räume über verschiedene Daten hinweg. Die Phasenäquivalenz ist ein mathematischer Quotient, kein empirisch hergeleitetes Eichgesetz oder Born-Postulat.
- `EXACT_CHECK.py`: 17055 exakte rationale Referenzassertionen, einschließlich nichtnormierter B, allgemeiner rationaler Einheitsvektoren, unabhängiger Phasen, Dreieckstest ohne Gleitkomma sowie Gegenmodelle. Nicht Kernelprüfung und kein Nachweis des unendlichen Trägers.

## Wissensbasis

3.0043 Patch und Hostartefakte SHA-256 abgeglichen; 1790 Baseline-Quellhashes geprüft. Tatsächlicher T/V-Append N=18,T=332,V=537. Resultat N=30233,T=314587,V=664114; 35 Mergeglieder. 15 tatsächliche neue Prämissenrecords (14 öffentlich, ein generierter Strukturbeweis); der gewöhnliche Datenkopf `data:LocalStar.Rootless.p3arComplexLine` ist registriert, keine neue Hypothesenklasse. Status der 18 früheren Guardanker von 3.0042 auf produktiv nachgezogen. 3.0043 isolierte Anker getrennt, zwei Hostkontrollen nicht promotet. H-ORDER und H-HILBERT um tatsächliche 3.0042-Abhängigkeiten ergänzt; keine Versionsfäden. 245 mathematische Order-Endpunkte, 312 Hilbert-Endpunkte; 21 ausgewählte Validierungsanker erhalten. Gate NOT_READY, Rev48 und 196/289 unverändert. Kein neuer globaler Hostexport.
