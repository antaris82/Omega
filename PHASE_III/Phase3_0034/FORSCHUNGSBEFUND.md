# Phase 3.0034 – energetische Präfixtopologie und beobachtbare Chartobstruktion

## Befund und epistemischer Status

3.0033 hostbestätigt nach zwei technischen Korrekturen, deren Patch auf dem Originalarchiv angewandt und mit CLEAN_VERIFY geprüft wurde. Die 35 Deklarationen aus 3.0032 sind produktiv; 21 aus 3.0033 isoliert kernelgeprüft. In diesem Paket sind die beiden 3.0033-Module zur Integration vorbereitet. 19 neue öffentliche Deklarationen in drei Modulen bleiben außerhalb der Lake-Globs und sind **Quellkandidaten**, nicht lokal kernelgeprüft. Alle 1770 Quellen der Hostbaseline sind unverändert. Kein Lean/Lake lokal verfügbar.

## Bestand vor Neubau

Die Quell- und Typinventarsuche (`BESTANDSSUCHE.json`, `BESTANDSSUCHE_VOLLTEXT.json`) erfasst 1770 registrierte Module und 1887 tatsächliche Lean-Dateien vor den neuen Kandidaten. Lexikalische Treffer sind keine semantische Vollständigkeitsgarantie. Tatsächlich gelesen wurden insbesondere `BoundaryTopology.Cylinders`, `PrefixTopology`, `TopologicalObstructions`, `ManifoldConditions`, `Phase3_0024.SignCompleteness`, `Phase3_0025.SignGeometry`, `Phase3_0031.DiscretePaths`, `Phase3_0032.OptimalContinuity`, `Phase3_0033.BallBits`, `PrefixChart`, `ConsolidatedR73.HilbertBridges`, `G557HaarCompletionModuleLaws`, `PrimitiveTree.ListOps` und `Phase3_0007.ChainCoordinates`. Vorhandene `Ray.Agree`, `p3yPrefixAgreement`, `p3y_prefix_distance_bound`, `p3h_pair_prefix_converges`, `p3ae_signed_near_bit` und `p3af_unit_bit_constant` werden wiederverwendet. Keine neue Arithmetik, kein neuer Raumträger, keine Operatornorm. Wegintegral und Holonomie bleiben getrennt, kein unbegründeter Identifikationsschritt.

## 1. Präfixraum: Beobachtung statt universeller Gleichheitsentscheidung

`p3ah_ray_coordinate_open` entfernt die überflüssige Instanz vom lokalen Offenheitssatz. Die ursprüngliche Fassung bleibt unverändert, um die hostbestätigte Schnittstelle und deren Abhängigkeiten zu erhalten.

Sei g auf einer Menge U stetig in `Ray α`. Für jede in U enthaltene reelle Kugel B, jeden Index i und **jede gegebene** Bool-Beobachtung F : α → Bool ist F(g(a)_i)=F(g(b)_i) für a,b∈B. Denn Stetigkeit und offene Koordinatenfasern geben lokale Konstanz, und `p3ag_ball_bit_constant` schließt den Beweis. Keine Entscheidbarkeit von α nötig.

`p3ahBoolSeparated α` ist die explizite Eigenschaft, dass Gleichheit aller Bool-Beobachtungen Gleichheit der Elemente impliziert. `[DecidableEq α]` impliziert diese Eigenschaft, indem F(z)=decide(z=a) gewählt wird. Die umgekehrte Implikation wird nicht behauptet. Unter dieser Eigenschaft ist g auf jeder reellen Kugel konstant. Damit keine stetige Injektion von einer bewohnten offenen reellen Menge in den Präfixraum, insbesondere keine stetige Abbildung mit Linksinverser. Die linke Inverse wird nicht mehr als notwendige Prämisse des Injektionssatzes geführt. Alte Chart-Sätze bleiben unverändert und die neue Fassung verwendet nur die tatsächlich nötigen Daten. Allgemeines `IntervalsConnected` bleibt offen; Bool-Separation eines beliebigen Alphabets nicht hergeleitet.

## 2. Topologie der tatsächlichen Vorzeichenoperatoren

Für σ,τ : Ray Bool, Jσ aus 3.0022 und die Einheitszeugen u(2i), ist die quadrierte Energiedistanz 0 bei gleichem Bit und 4 bei verschiedenem Bit (`p3v_signed_forward`, `p3v_signed_reversal_gap`). Deshalb gilt `Ray.Agree r σ τ` genau dann, wenn sämtliche Zeugen u(2i), i<r, Distanz ≤1 haben. `p3yPrefixAgreement` ist äquivalent zu `Ray.Agree` durch `p3y_twice_lt_iff` und die bereits vorhandenen Präfixlemmata.

Für beliebiges A∈V und Genauigkeit eps(k) liefert `p3h_pair_prefix_converges` ein r mit δ(A,P_{2r} A)≤eps(k+2). `p3y_prefix_distance_bound` liefert δ(Jσ A,Jτ A)≤4 δ(A,P_{2r} A)≤eps(k), gleichmäßig für alle σ,τ mit Präfixübereinstimmung. Für endliche Listen L wird r durch endlich viele maxN kombiniert. Keine Auswahl aus unendlich vielen Prop-Existenzen.

Definition: `p3ahSignedStrongOpen U` genau dann, wenn zu jeder σ∈U eine endliche Liste L von **tatsächlichen Vektoren des Trägers V** und eine dyadische Schranke eps(k) existieren, sodass alle τ mit δ(Jσ A,Jτ A)≤eps(k) für jedes A∈L ebenfalls in U liegen. Das verwendet geschlossene dyadische Tests; als Umgebungsdefinition ist es äquivalent zur üblichen strikten Variante, da man eine kleinere positive dyadische Toleranz wählen kann. Der Lean-Satz betrifft ausdrücklich diese Definition.

Richtung stark→Präfix: endliche gemeinsame Präfixlänge für L. Richtung Präfix→stark: Liste `mapL (fun i => u(2i)) (p3gPrefix r)`, Toleranz eps(0)=1. Daher genau dieselben offenen Prädikate wie `Ray.prefixTopology Bool`. `p3ahSignedTopology` erhält die Topologiegesetze aus der vorhandenen Präfixtopologie.

Dies ist eine Gleichheit der offenen Prädikate auf der **parametrisierten** Vorzeichenfamilie; über `p3x_cofinal_classification_exists` existiert die eindeutige mathematische Identifikation mit der optimalen schiefadjungierten Kontraktionsklasse. Ein eigener Topologieträger als Subtyp der Operatorfunktionen und ein Homöomorphiesatz für diesen Subtyp sind noch nicht formalisiert. Keine Identifikation mit dem gesamten Ω-Endraum, keinem b−1-Simplex, keiner physikalischen Raumzeit, keiner Operatornorm. Die Topologie ist nicht diskret: ein späterer Einzelwechsel lässt alle vorgegebenen endlichen Präfixe unverändert, die energetische punktweise Lücke bleibt auf dem entsprechenden (späteren) Einheitszeugen 4. Die bisherige Folgencharakterisierung ist also keine bloße Analogie mehr, sondern die Grundlage eines konkreten Umgebungsvergleichs.

## 3. Optimale Operatorfamilien über reellen Kugeln

`p3ah_optimal_ball_constant` überträgt die bestehende konstruktive Bitklassifikation und Einheitszeugenstetigkeit auf jede reelle Kugel in QStar-Vervollständigung. Kein globaler Intervallzusammenhang erforderlich. Unter Schiefadjungiertheit, Energiekontraktion, kofinaler Optimalität und lokaler Zeugenstetigkeit ist die Operatorabbildung auf der Kugel konstant. Die Injektionsobstruktion folgt anhand der expliziten Punkte z und z+eps(k+1). Diese Aussage gilt **nur innerhalb der optimalen Klasse**. Der bereits hostgeprüfte Weg durch größere Klassen zeigt gerade, dass die Orientierung nicht verboten ist. Das quadratische Auszeichnungskriterium bleibt eine Konstruktionsentscheidung, kein Naturgesetz. Die Auszeichnung ist relativ zur Referenzordnung und zu den Daten; nicht notwendig Existenz- oder Übergangsverbot.

## 4. Wissensbasis und Archiv

Der 3.0033-Hostexport enthält 35/348/826 N/T/V und 29 Prämissensätze (24 öffentliche indizierte + 5 generierte, davon vier `intern=true`). Ergebnis N=29992, T=311221, V=657294. Kein Kandidatenknoten. Neue Hypothesenklasse `LocalStar.Rootless.p3afUnitWitnessContinuous` (3 Binder); 1000 registrierte Klassen. Neun Datenbinder mit Kopf `data:LocalStar.Rootless.p3afUnit` sind im tatsächlichen Binderindex enthalten, aber keine neuen Hypothesenklassen; gesondert dokumentiert. Aktueller kumulierter Satzindex neu gezählt, nicht als Vollscan bezeichnet. 4 Guard-Anker 3.0032 produktiv nachgeführt, weitere 2 isoliert bestätigte Topologieanker aufgenommen. Die Guard-Regel bleibt eine Interpretationsregel, kein Lean-Bezug oder Beweisaxiom.

Alle 27 Archivtripel sind jetzt auch mit den tatsächlichen Hashes in der Registry gebunden, nicht nur im veränderbaren Archivindex. 83 Negativkontrollen: 81 Einzelmutationen, NC13 und koordinierte Fälschung eines älteren Export/ZIP/Index-Tripels; `python3 -I` funktioniert durch expliziten Pfad zum Geschwistermodul. Das schützt gegen solche Inkonsistenzen, nicht gegen einen Angreifer, der gleichzeitig sämtliche Bindungen einschließlich Registry und Manifest ersetzen kann; externer authentischer Releasehash bleibt Vertrauenswurzel. Rev48 und 196/289 unverändert offen, Gate NOT_READY. Keine fingierten historischen Statusfeldzählungen.

## 5. Prüfungen und Grenzen

EXACT_CHECK: 80417 exakte rationale endliche Modellassertionen, einschließlich erschöpfender Bitpaare bis 6 Blöcke, Null/4-Lücke, Präfixäquivalenz, endliche Probe-Schwanzschranke, leerer Probeliste, späterem Wechsel und Beobachtertrennung endlicher Alphabete. Das ist keine Ausführung der Lean-Operatoren und kein unendlicher Topologiebeweis. Die Kernelaussagen der 19 Kandidaten sind ausstehend. Die allgemeinen Prop-wertigen Zusammenhangsaussagen, allgemeine Approximationsstruktur, globaler Komponententräger auf H, Beziehungen zur Ω-Holonomie und sachliche Herleitung eines Auszeichnungskriteriums sind weiter offen. Keine Physikpromotion.
