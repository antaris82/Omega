# R234 – Spektrum des konkreten reversiblen Response-Schritts

Basis R233 (Genesis-Hauptfaden), produktive Lean-Quellen unverändert. R231 Host: 209/209 und 256/256, regenerierte Prüftexte byteidentisch. R231C: sechs zusätzliche hostgeprüfte Profile, Quelle unverändert übernommen. Zwei zeitlich abgebrochene semantische Negativkontrollen sind unvollständig, nicht PASS. R234: 44 reelle und 34 komplexe öffentliche Lean-Sätze, nach zwei Host-Beweispatches isoliert kernelgeprüft (262/306/340 Profile); 12 private Polynomzertifikate mit 12 skalaren Hilfsidentitäten. Keine produktive Integration.

## Mathematik

P=P_a, Q=P_d, T=(2P-I)(2Q-I), J=(8/sqrt(7))[P,Q], S=-J². R230/R230C liefern den vollständigen Kommutatorträger und die reduzierende Zerlegung. G564 liefert T^{-1} und T-T^{-1}=4[P,Q]. Auf ker J gilt daher T²=I. Auf der orthonormalen P55-Ebene (W,V=JW) liefert QW=λW-dV, QV=-dW+(1-λ)V, λ=1/8, d=sqrt(7)/8. Aus dem vorhandenen Reflexionsprodukt folgt T=aI+bJ mit a=2λ-1=-3/4 und b=2d=sqrt(7)/4. R234 formuliert die globale Annihilatoridentität (T²-I)(T²-2aT+I)=0 und den Übergang auf den vorhandenen komplexifizierten Träger.

E_{1,-1}=(I±T)(I-S)/2; die beiden nichtreellen Projektoren sind die bestehenden R231Ep/Em. Kandidaten: orthogonale Resolution, Hermitesch-Selbstadjungiertheit, Eigenwirkung und Rekonstruktion, vier nichtverschwindende Eigenvektoren, komplexe Linearität und Energieerhaltung von T. Keine allgemeine Resolvententheorie, kein Satz über sämtliche Sektorpaare. Die vier Eigenwerte sind 1,-1,(-3±i sqrt(7))/4; ihre vollständige direkte Eigenraumäquivalenz ist nicht als eigener Satz formuliert. R234 nutzt den konstruktiv verfügbaren Kehrwert des Normalisierers. Die explizite Wurzeldarstellung ist ein gesonderter Kandidat.

## Ordnung und Orientierung

Aritätsordnung (Indexparameter 0<1 entspricht 2<3), relative Ankerlage und Unvergleichbarkeit des P55-Paares als Lean-Ziele. G558 plus G562 schließt beide AnchorLE-Richtungen aus. Unvergleichbarkeit allein genügt nicht für Nichtkommutation (disjunkte Paare). Sortierung nach Arität ist kanonisch relativ zur Ordnung, erzwingt aber nicht ohne zusätzliche Kompatibilitätsforderung das einzig zulässige Vorzeichen. T=R_a∘R_d hat binären Index zuerst; auf den Vektor wirkt R_d zuerst. Indexreihenfolge und physikalische Chronologie nicht verwechseln. Kein neuer Zeitparameter.

## Nichtperiodizität – mathematische Folgerung, kein Lean-Satz

Für z=(-3+i sqrt(7))/4 gilt z+z^{-1}=-3/2. Setze s_n=2^n(z^n+z^{-n}). Dann s_0=2, s_1=-3, s_{n+1}=-3s_n-4s_{n-1}. Alle s_n für n≥1 sind durch Induktion ungerade ganze Zahlen. Wäre z^n=1, wäre s_n=2^{n+1} gerade. Widerspruch. Somit ist z keine Einheitswurzel. Unter der Response-Eigenwertklassifikation folgt die unendliche Ordnung von T in der üblichen komplexen Interpretation. Das ist keine physikalische Zeit, sondern eine nichtperiodische reversible Iteration. Für die eigene Zahl- und Iterationsstruktur bleibt der Lean-Beweis offen.

## Vergleichsliteratur

P. R. Halmos, Two Subspaces, Transactions of the American Mathematical Society 144 (1969), 381–389, DOI 10.1090/S0002-9947-1969-0251519-5, insbesondere Theorem 2. Die Zweiprojektor-Blockdarstellung ist klassische Mathematik. Kein Halmos-Satz wird in der Lean-Beweiskette als externe Voraussetzung importiert. Die konkrete Ω-Geometrie und ihre Multiplizität müssen unabhängig konstruiert werden.

## Prüfungen

R234_Exact.py prüft zwölf aus den Lean-Aussagen gelesene skalare Identitäten symbolisch sowie unabhängige exakte endliche Reflexionsmatrizen mit allen vier Eigenwerten, Projektorgesetzen und zwei Modell-Negativkontrollen. Die Rekursionsstichprobe n=1..100 ersetzt nicht den obigen Induktionsbeweis. Axiomvalidator mit synthetischen Profilen getestet (kein Lean-Lauf). Hostmodi: base 262, core 306, spectrum 340. Positive Laufgrenze 1800 s und maxHeartbeats=10000000; Abbruch ist unvollständig. Für falsche Kandidaten getrennt set_option maxHeartbeats 200000 und externe Zeitgrenze verwenden. R228QFormTail bleibt unverändert Claudes parallele Aufgabe.
