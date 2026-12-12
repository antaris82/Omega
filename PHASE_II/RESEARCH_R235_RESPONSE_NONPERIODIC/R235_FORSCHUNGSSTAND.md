# R235 – Nichtperiodizität des konkreten Response-Schritts

Basis: R234 auf R233-Genesis. Alle drei Hostpatches übernommen. Alle drei Host-Prüftexte sowie ExpectedProfiles regeneriert und byteweise bestätigt; interne SHA256SUMS und Axiomvalidatoren für 262/306/340 Profile bestätigt. Keine eigene Lean-Ausführung. Produktive Quellen unverändert, keine Integration. R235: 21 isoliert hostgeprüfte Sätze, 6 private Polynomzertifikate. Der q-Formschwanzauftrag bleibt unverändert.

## Mathematik

T auf der P55-Ebene hat Rotationskoordinaten a=-3/4, b=sqrt(7)/4, a²+b²=1 (R234 hostbestätigt). G565 definiert Iteration durch UnaryPath.iterate; G637 liefert die Rotationsmultiplikation. Schreibe c_n als Realteil der n-ten Potenz von (a,b). Daraus folgt c_(n+2)=2a c_(n+1)-c_n. Setze D_n=2^(n+1) und s_n=D_n c_n. Dann s_0=2, s_1=-3, s_(n+2)=-3 s_(n+1)-4 s_n. Falls s_(n+1)=2j+1, ist s_(n+2)=2(-3j-2s_n-2)+1. Für jedes n≥1 ist s_n ungerade. c_n=1 würde s_n=D_n gerade erzwingen. Widerspruch. Keine Trigonometrie, keine allgemeine reelle Inversion, keine zusätzliche Auswahl. Die vorhandenen `FiveSq.z_even_ne_odd`, `TreeR.ofZRα_*` und `twoPow` werden wiederverwendet. Endziel `r235_response_no_positive_period` quantifiziert über alle nichtleeren unären Iterationspfade; der stärkere Zeugen-Satz schließt Wiederkehr des Startvektors aus. Nicht jeder Vektor ist nichtperiodisch: die ±1-Eigenräume von R234 sind Gegenbeispiele.

Die nichtperiodische reversible Iteration ist kein physikalischer Zeitbeweis und keine Behauptung über die übrigen Sektorpaare. Die direkten vier Eigenraum-Äquivalenzen von T, Injektivität der gesamten Zeugenbahn und mögliche Topologie ihres Abschlusses bleiben separate Aufgaben. Keine Aussage über die Herkunft von Nichtkommutativität allein aus Parität.

## Prüfung

R235_Exact.py: sechs aus den Lean-Quellen gelesene Polynome unabhängig symbolisch geprüft; 101 exakte Potenzen in Q[sqrt(-7)] gegen die Spurrekursion verglichen. Endliche Tests sind kein universeller Beweis. Hostprüfung nach Minimalpatch: 340/361 Profile PASS; beide Prüftexte byteidentisch regeneriert, Archivhashes und Axiomvalidatoren bestätigt. Keine eigene Lean-Ausführung. Hostlauf base 340, nonperiodic 361. Rechenlimit wie R234.
