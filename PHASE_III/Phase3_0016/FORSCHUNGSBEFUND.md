# Phase 3.0016 – Präfixrigidität und Energieverlust

Status: 740 bisher produktiv hostbestätigt, 52 isoliert bestätigt und jetzt in der Quellenregistrierung, 57 neue ungetestete Lean-Kandidaten. Keine neue lokale Kernelprüfung. Hostpatch 3.0015 übernommen, tatsächlicher scoped Export 3.0014 eingearbeitet.

## Korrekturen zur vorherigen Runde

Die bisherige Score-API zählt beide gerichteten Einträge. Neue Halbscore-Wrapper erhalten die alte API und benennen Q = 1/2 Score. Skalarverträglichkeit auf H war Voraussetzung; auf V folgt sie aus Schiefadjungiertheit und Koeffizientenextensionalität. A4 ist die spezielle Summe normierter Generatoren mit rohen Gewichten, nicht die unnormierte Kopplung selbst. Das rationale lineare Gegenbeispiel verwendet 0<t<B/A, etwa t=B/(2A), alpha=(1-t²)/(1+t²), beta=2t/(1+t²); Gewinn 2t(B-tA)/(1+t²)>0. Das reelle Optimum ist im Allgemeinen irrational. Die Antisymmetrisierungsreihenfolge bleibt eine globale, an die Genesisordnung gebundene Konvention. Keine physikalische Deutung.

## Gerichtete Rigidiät

Schiefadjungiertheit und gerade Schnittverträglichkeit liefern die Paarblockstruktur. Die zusätzliche Übereinstimmung auf den geraden Einheiten mit dem tatsächlichen normierten gerichteten Response-Ausdruck liefert die positive Vorwärtswirkung, Schiefadjungiertheit dann die negative Rückwärtswirkung. Koeffizientenextensionalität liefert T=J ohne Isometrie- oder Quadratgesetz-Annahme. Diese Übereinstimmung ist weiterhin eine Kompatibilitätsforderung, keine Notwendigkeit aus der Response-Algebra.

## Verlustidentität

Für endliche duplikatfreie Indexlisten I sei t_ij=E(e_j,T e_i)^2, d_i=E(D_i,D_i), m_i=sum_{j in I}t_ij. Schiefheit impliziert Symmetrie t_ij=t_ji. Bessel und Kontraktivität liefern 0<=m_i<=1. Definiere G=sum_{i,j in I}(d_i-d_j)^2 t_ij, L=sum_{i in I}d_i²(1-m_i), Q=1/2 sum_{i,j in I}d_i d_j t_ij. Aus punktweiser Polynomidentität und Summenvertauschung folgt exakt G+4Q+2L=2 sum_i d_i². L>=0. Auf einem invarianten isometrischen Präfix ist L=0. Die Kandidaten formulieren die Identität mit dem bisherigen doppelt gezählten Score und separat dessen Halbierung. Die tatsächliche endliche Energiediagonale D_I=sum d_i M_ii ist ein Response-Ausdruck; ihr Kommutator hat Einträge (d_j-d_i)E(e_j,T e_i). Seine quadrierte komprimierte Frobeniusnorm ist G. Für nichtinvariante Schnitte darf L nicht entfallen. Im üblichen reellen Hilbertraumsinn gilt bei isometrischem T und vollständiger Orthonormalbasis auf V die entsprechende unendliche Identität ohne L, mittels Parseval und absoluter Konvergenz. Diese unendliche Aussage ist hier nicht formalisiert.

## Sättigung, Optimierung und quantitative Stabilität

Für H_rs=sum_{i<r,j<s}t_ij gilt <=min(r,s), auch bei Kontraktion. Kandidaten: rechteckige Bounds, exaktes Defizit, Sättigung eines quadratischen Präfixes erzwingt verschwindende äußere Koeffizienten (Bessel auf j::I); mit Schiefheit folgt tatsächliche Schnittverträglichkeit. Vollständige Schiefmatrix-Rangtheorie ist nicht formalisiert. SVD-freier mathematischer Beweis der ungeraden Schranke: A=P_r T P_r ist schief und singulär bei ungeradem r (det A=det(-A)=-det A). Wähle Einheitskernvektor v; A e_i=A(e_i-v_i v). Kontraktivität ergibt sum||Ae_i||²<=sum(1-v_i²)=r-1. Konstruktiver Ansatz ohne entscheidbare reelle Gleichheit: rationale schiefe Approximation B und rationaler Nullvektor aus endlicher Elimination; normierter v hat ||Av||<=epsilon. Identität sum||Ae_i||²=sum||A(e_i-v_i v)||²+||Av||² liefert r-1+epsilon². Grenzübergang benötigt eigene Beweiskette. Keine dieser Rangargumente wird als Lean-Satz ausgegeben.

J erreicht alle H-Schranken gleichzeitig. Für gerades m, g_r=d_{r-1}-d_r (r<m), g_m=d_{m-1}>0, gilt durch endliche Summenvertauschung Q(J)-Q(T)=1/2 sum g_r g_s (H_rs(J)-H_rs(T)). Alle Differenzen nichtnegativ. Für jeden geraden r<=m folgt Delta>=1/2 g_r²(r-H_rr(T)). Bei Isometrie auf V und Schiefheit gilt r-H_rr=sum_{i<r}||(I-P_r)Te_i||²=1/2||[P_r,T]||_HS². Damit Delta>=g_r²/4||[P_r,T]||_HS². Das gilt auch im unendlichen Grenzfall für festes r, m>r, da positive summierbare Gewichte und beschränkte Einträge vorliegen. Gleichheit erzwingt alle geraden Schnittsättigungen und daher die benachbarte Blockstruktur mit unabhängigen Vorzeichen. Umgekehrt erreicht jede solche Vorzeichenvariante das Maximum. Ein allgemeines ungerades invariantes Präfix ist unmöglich; die geraden Schnitte sind die größte kompatible Familie, nicht nur eine maximal kompatible. Diese Gesamtresultate sind mathematische Herleitungen; die Kandidaten enthalten nur die Teilidentitäten, Bounds, Sättigung und generische Schichtvergleichslemmas. Es fehlt die vollständige Teleskop-/Schichtformalisation sowie die ungerade Schranke im allgemeinen Fall.

## Quaternionen

Eine diagonale reelle Koordinatenkarte mit fixierter skalarer Komponente muss unter positiver Auslesung von e1, e2 und ihrem historischen Produkt die Faktoren (1,1,-1) besitzen. Die Vorzeichenkarte wird nicht vorgegeben; die Schlussfolgerung gilt nur unter den genannten Generatoranforderungen und diagonalem Ansatz.

## Derived-only-Grenze

Maximierung von Q entspricht unter den genannten Vollständigkeits-/Isometriebedingungen der Minimierung der Energie des Kommutators mit der hergeleiteten Energiediagonale. Das ist eine neue Äquivalenz, keine Herleitung des Optimierungszwangs. Variationsprinzipien für Potentiale (G53/G54, G419) variieren nicht automatisch Operatoren. Keine bewiesene Brücke, keine Orientierungswahl aus Q. Rev48 und 196/289 historische Prüfpflichten bleiben offen. Preflight lexikalisch, keine semantische Vollständigkeitsgarantie.
