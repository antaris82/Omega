# CNNA 3.0075 – konstruktive Dichte und G432

## Evidenz

Host 3.0074: 24 produktive Deklarationen aus 3.0073, 2025 Jobs, 36 auditierte Konstanten, 22 Theoreme mit 109 Bindern. 23 isolierte Kandidaten nach hostseitigem Patch (19 propext/Quot.sound, 4 axiomfrei). Erstlauf Choice/sorryAx abgelehnt; keine mathematische Aussage geändert. Hostpatch und Registry-Substitution übernommen. 1879 Baseline-Modulhashes, 110 Hostlog-Hashes und 23 Axiomprofile lokal abgeglichen. Der neue Graph ist ein exakter Append N24/T441/V803. Lokaler Lean-Kernel nicht verfügbar.

## Wurzellosigkeit und Markierungen

Wurzellosigkeit allein genügt nicht: auf dem regulären q-ären Baum (q>=2) mit nur der jeweiligen Vollmarkierung gibt es einen nichtnull Kirchhoff-Gradienten: zwei Kinderzweige mit +/-1, auf jeder weiteren Ebene gleichmäßig durch q teilen, sonst 0. Energie 2q/(q-1). Für mindestens q+1 zulässige Kinder und sämtliche q-Markierungen folgt durch Austausch eines Kindes die Gleichheit aller Kindkoordinaten, die eingehende Koordinate ist q mal jede Kindkoordinate. Vorfahreniteration ergibt X(e_-n)=q^n X(e_0). Distinkte Vorfahrenkanten und endliche Energie schließen einen nichtnull Wert aus, auch bei q=1 (konstante Werte).

Mit A einer q+1-Kindermenge und N_d=-e_in+sum_{i in A\{d}}e_i gilt q e_c-e_in=sum_d N_d-q N_c. Daher liegen für q>=2 e_0-q^-n e_-n im algebraischen Normalenspann, Residualenergie q^-2n; bei q=1 mitteln über M distinkte Vorfahren (1/M). Diese finite Konstruktion ist eine alternative Dichtheitsbegründung, nicht der klassische Annihilatorschluss. Vollständige Formalisierung der Spannidentität und des iterierten Approximanten offen; neue Kandidaten betreffen Austauschpaarung und Koordinatenrekursion. Voraussetzungen an Markierungen explizit; keine ontische Wahl.

Auf dem vollständigen endlich getragenen Kantenraum mit allen Markierungen fester Größe q und einer globalen relativen Höhe ist der Normalenspann sogar gleich dem Kern von L(X)=sum q^-h(e) X(e): die lokale Identität macht die normierten Kantenklassen modulo dem Spann entlang aller Eltern-Kind-Schritte gleich, und die Kantenadjazenz ist zusammenhängend. L ist nicht stetig im Energieabschluss. Algebraischer Kodimensionssatz nur informell bewiesen, nicht Lean-kernelgeprüft.

## G432: tatsächliche Cauchy-Folge

G348 charakterisiert die finite selected variation intrinsisch (Außen-Null, Seitenkonstanz, finite selected Unterstützung); Mittelwert bleibt zulässig. G410 liefert globale rationale Kapazitätsuntergrenze L=1-1/q, G432 liefert E(C-V_H)=L+r^(H+2), r=1/q. Für A=C-V_H, B=C-V_K, W=(V_H+V_K)/2 gilt E(A-B)+4E(C-W)=2E(A)+2E(B), somit E(V_H-V_K)<=2r^(H+2)+2r^(K+2). Für q>=2, H,K>=k folgt <=2^-k. Energiemodulus Identität, Normmodulus k+k. Keine allgemeine Auswahl und keine zusätzliche Cauchy-Annahme erforderlich. Gemeinsamer endlicher Träger dedup(appL(radialCarrier H,radialCarrier K)); alle relevanten Drops verschwinden außerhalb. Transfer über p3bx_radial_named_cauchy auf bestehenden benannten Energieträger. Die neue Satzaussage entfernt die frühere Cauchy-Hypothese; tatsächliche Lean-Elaboration und Kerneltest offen. Die schärfere exakte Differenzformel bleibt unformalisiert; allgemeine Vervollständigung und T19 bilateral/global nicht geschlossen.

## Status und Prüfungen

8 neue öffentliche Kandidaten in zwei isolierten Modulen; zwei private Rechenhilfen in RadialCauchy. 2410 exakte rationale Assertions auf endlichen Modellidentitäten; keine universellen Kernelbeweise dadurch ersetzt. Vorige EXACT_CHECK.log byteidentisch reproduziert. Weitere Pflichten: Rev48 allgemein, N6 literal k=0, B4, Sigma1, SequenceLifting, Fan, T19 bilateral/global. Kommutant und globale Operatoralgebra bleiben mathematische Modellbefunde. Kein neuer physikalischer Anspruch.
