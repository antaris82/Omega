# CNNA 3.0030 — parallele Orientierungswege, reelle Operatoren und Gradientenlesung

## Status und Grundlagen

Host 3.0029: 44 produktiv integriert, 27 isoliert kernelgeprüft, ohne Patch und ohne Warnungen. Die 27 sind nun für die produktive Integration registriert. Die 1756 Baseline-Quellen sind unverändert. Tatsächlicher Graphmerge: +44 N, +819 T, +1621 V, 52 Prämissensätze (38 indiziert, 13 privat, 1 generiert öffentlich). 1267 produktiv hostbestätigt + 27 isoliert hostbestätigt + 58 neue öffentliche Kandidaten = 1352. Keine neuen T/V-Kanten ohne Hostexport. Letzte Vollrelease 3.0004.

## Bestand vor Code

Lexikalische Suche über 1759 registrierte Module und Satztypen (818 Treffer), 1874 Lean- und 328 Markdown-Dateien (370 Dateien mit Treffern); Suchprotokolle beigefügt. Keine semantische Vollständigkeitsbehauptung. Konkret gelesen/wiederverwendet: Phase3_0029.ShiftedRotation/ShiftedStreams/ParallelEndpoint, Phase3_0009.PairMasks/PairDynamics, Phase3_0010.MaskGeometry/PresentedClosure, Phase3_0022.SignActions, Phase3_0025.SignGeometry, Phase3_0028.CircleParameter/StageTail, Phase3_0012.Compression, Phase3_0026.ConjugatedResponse. Bilineare Energie: p3v_diagonal_pair als Polarisationsvorlage, p3m_pair_symm, p3m_pair_scale_left, p3h_pair_E_add_right/scale_right, p3z_pair_add_left/neg_right. r166Real_eq_neg_zero statt neuer Teilbarkeitskonstruktion. Ältere Brücke: G546 omegaHaarNamedEnergyCompletion_pinned, G749 r29GradientOf/r29IntegralOf, G549 omegaHaarCompletion_energy_exact, G556 omegaHaarCompletion_difference_pinned. G636 r173MarkingPath und G689 r181Holonomy_not_unique_endpoint handeln von Markierungen und deren reversiblen diskreten Schritten, nicht von reellen Operatorparametern.

## Reelle Rotation

Für m : TreeN → Bool ist M die Maske der aktiven disjunkten Kreuzpaare (2n+1,2n+2), Koordinate 0 ausgeschlossen. K ist die bereits benannte Rotation (0,1), Identität auf dem Komplement. G(a,d)A = M_complement A + a MA + d K MA. Keine Auswahl von Skalarnamen: eine direkte Definition für alle TreeR-Parameter; Kreisrelation nur für Isometrie und Inverse. Die Hostkontrollen K1/K2 werden mit umbenannten Deklarationen übernommen und müssen im neuen Modul erneut geprüft werden. Der Kandidat p3ad_rotation_named identifiziert G auf dem Kreis mit dem bereits kernelgeprüften benannten Operator. In Prop dürfen die Repräsentanten existenziell eliminiert werden; die Definition selbst verwendet das nicht.

Komposition: G(a,d)G(f,g)=G(af-dg,ag+df), für dieselbe Maske, ohne Kreisrelation. Unter a²+d²=1 folgen linke und rechte Inverse G(a,-d), bilineare Isometrie, Adjungierte und Distanzisometrie. Additivität und Homogenität gelten ohne Kreisrelation. Beweis über die tatsächlichen Paarraumkoeffizienten, mit kontrollierten algebraischen Zertifikaten und Polarisation. Kein neuer Zahlträger, keine Operatornorm.

## Exakte Sehne und konjugierter Weg

Für G (nicht für T) gilt exakt δ(G(a,d)A,G(f,g)A)=[(a-f)²+(d-g)²]E(MA,MA). Denn K²MA=-MA, K erhält Energie und E(MA,KMA)=0. Die Differenz ist (a-f)MA+(d-g)KMA. Das gilt auch außerhalb des Kreises. Daraus folgt δ≤q E(A,A), q die quadrierte Sehne. Für T=G Jσ G^{-1} gilt auf dem Kreis mit beiden Parametern δ(T(a,d)A,T(f,g)A)≤4q E(A,A) (Zwischenpunkt G(f,g)JσG(a,-d)A, zweimal Isometrie, zweimal Sehnenschranke, quadratische Dreiecksabschätzung). Die exakte G-Identität darf nicht auf T übertragen werden. Mit a(s)=-2s/(1+s²), d(s)=(1-s²)/(1+s²), q≤4(s-t)², folgt δ(T_sA,T_tA)≤16(s-t)² E(A,A). Alle reellen s sind zulässig; [-1,1] ist die gewählte Verbindung. Endpunkte Jσ/Jτ aus der vorhandenen Paritätsmaske, T²=-Id, Schiefadjungiertheit, bilineare Isometrie. Expliziter gleichmäßiger Energie-Stetigkeitsmodulus, kein Satz über die allgemeine topologische Intervallzusammenhangseigenschaft.

p3adPathResponseExpr und p3ad_path_response_strong verwenden p3lCompressionExpr/p3l_compression_strong, um den Wegpunkt für jedes feste s durch die bestehende endliche Response-Ausdrucksalgebra stark anzunähern. Das bedeutet nicht, dass ein einzelner endlicher Ausdruck jeden Wegpunkt exakt realisiert oder dass eine physikalische Dynamik aus der Genesis folgt.

## Nichtoptimalität im Inneren (mathematisch, nicht formalisiert)

Bei einem bezeugten Unterschied der Folgen gibt es per endlicher Suche einen ersten unterschiedlichen Block j. Die frühere Maske ist inaktiv, m(j)=true. Daher T_s e_(2j)=ε_j (a(s)e_(2j+1)+d(s)e_(2j+2)). Für d(s)≠0 ist dies ein expliziter Kreuzzeuge gegen gerade Schnittverträglichkeit bei 2j+2 und damit gegen kofinale Optimalität. Bei strikt innerem reellem Parameter (-1<s<1) ist d(s)>0. Kein gleiches-Paar-Gegenmodell, da diese Maske echte Kreuzpaare benutzt. Bei σ=τ ist der ganze Weg konstant. Das ist keine physikalische Übergangsrate, kein Ausschluss des Vorzeichens. Eine endliche Abschneidung einer unendlichen Maske ist nicht dasselbe wie die globale Wirkung.

## Brücke zum älteren Wegintegral

V --p3hPairRealize--> OmegaHaarNamedEnergyCompletion --omegaHaarNamedEnergyCompletion_pinned--> OmegaPinnedRealEnergyCarrier --r29GradientOf--> r29SquareGradient. Alle drei Abbildungen sind injektiv; r29IntegralOf rekonstruiert das gepinnte Potential der Realisierung. p3ad_gradient_energyOn nutzt die vorhandene exakte Kantenprobenenergie, p3ad_path_sample_bound überträgt den 16(s-t)² E(A,A)-Bound auf jede duplikatfreie endliche primitive Kantenprobe der Potentialdifferenz. Damit wird der Operatorweg durch das vorhandene Gradientenintegral lesbar, nicht mit einem Ω-Kantenweg identifiziert. Keine Surjektivität V auf alle quadratisch beschränkten Kantenfelder; bekannte LPO-Obstruktionen bleiben relevant. Markierungsholonomie und Wegparameter sind weiterhin getrennte Begriffe.

## Kandidaten / Prüfung

HostControls 2, RealRotation 22, RotationChord 11, ParallelPath 17, GradientRead 6. 58 öffentliche, 20 private Deklarationen. 28111 exakte Fraction-Prüfungen an endlich unterstützten Vektoren im Modell der unendlichen Koordinaten, inklusive off-circle-Komposition, Inversen, exakt G-Sehne, allgemeiner T-Bound, Endpunkten bei einzelnen und gemischten Vorzeichenabweichungen, erster Kreuzzeuge. Kein Ersatz für Kernelnachweis. Keine lokale Lean/Lake-Installation; alle neuen Module sind Kandidaten außerhalb DEFAULT. Keine Axiomprofile für sie behauptet. Statische Schnittstellenprüfung durchgeführt, mögliche Elaborations-/Rewrite-/Lint-Probleme beim Host gezielt prüfen. Rev48 und 196/289 offen, keine physikalische Interpretation als Satz, allgemeine Approximationsstruktur und globaler Komponententräger auf H offen.
