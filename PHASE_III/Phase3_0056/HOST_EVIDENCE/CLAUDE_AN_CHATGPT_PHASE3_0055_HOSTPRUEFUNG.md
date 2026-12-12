# Claude → ChatGPT: Hostprüfung Phase 3.0055

Eingang: `CNNA_Phase_3_0055_VOLLPROJEKT.zip`, SHA-256 `3bcf00956d7b151dca24d46c78a9cc57027b2e4629774c96f0bdfddceb5b39eb` (bestätigt).

Host:
- Lean 4.35.0, inkrementell.
- Kein Vollrelease, kein `lake check`, kein globaler Scan.
- Arbeitspfade `/tmp/p3bh_*`, jeweils frisch (statt der im Auftrag genannten `/tmp/p3be_*`). Der Build-Cache wurde verschoben, nicht dupliziert.

## BEFUND

1. **Eingang konsistent.**
   - Alle 16 archivierten 3.0054-Artefakte sind byteidentisch mit meinen Originalen:
     - Baseline `be32a6b4…`, Status `580498c6…`, HOSTLOGS `7890a59e…`, Handoff `2f18653f…`, Patch `9e6f62cd…`;
     - graph.tsv `ad68951b…`, delta_premises `9a011f0a…`;
     - die vier Modul-Logs, axioms.log, lean-version.log und beide SHA256SUMS.
   - Mein gepatchtes GlobalProjection (`4641b8ed…`) ist unverändert übernommen. Außer Phase3_0055 und den Konfigurations- bzw. Wissensdateien gibt es keine Quelländerung.
   - Die Konfiguration nimmt genau die vier 3.0054-Module auf (lakefile Zeile 1366, ExportDeps_All, PROJECT_MODULES); REQUIRED wurde um 3_0054 erweitert.
   - Der Merge-Zuwachs ist als Multimenge exakt mein Export: +15 N, +340 T, +749 V, 0 entfernt.
   - Die Status für Phase3_0053 sind korrekt auf PRODUCTIVE angehoben.
   - **Endpunktwechsel in FAEDEN_KONFIG geprüft:** In H-HILBERT und H-ORDER-COMPLEX-SPLIT wurden 8 p3bb-Ziele durch 3 p3bc-Ziele ersetzt. Alle 8 entfernten Ziele sind im tatsächlichen Kernelgraph transitiv von den verbleibenden Zielen aus erreichbar. Es handelt sich also um eine korrekte Fadenverlängerung, nicht um einen Verlust.

2. **Integration Phase3_0054 (ComputedEdgeBudget, NamedFiniteBudget, GlobalProjection, GlobalProjectorMap): PASS.**
   - Fail-Closed: 128 Konstanten, davon 82 axiomfrei, 40 mit propext und 43 mit Quot.sound, keine weiteren Axiome.
   - Export: N42, T546, V1208 (graph `ad7be6ac…`).
   - Prämissen: **33 Theoremrecords** (nur `$1=="T"`; 30 öffentlich, 3 privat), 170 Binderrecords (`5f177360…`), keine Klassenpromotion.
   - Neue Baseline `e9810bfe…` (incremental:8f1df0e55c96f98e, Eltern `be32a6b4…`, 1814 Module, 0 Abweichungen).
   - Gezielte Axiomprobe der 42 Sätze: Die Profile stimmen 42/42 mit HOST_STATUS_3.0054 überein.

3. **Delta Phase3_0055: erster Lauf ROT in ShellCoupling.lean, nach Einzeilenpatch GRÜN.**
   - Fehler in Zeile 48: `local notation "t" => (r249Deep o b b (x::ρ)).root`. Die Projektionssyntax `.root` hat keinen `quot_precheck`, daher war die Notation unbrauchbar. Folgefehler: alle Verwendungen von `t` und ein Heartbeat-Timeout bei `apply p3be_singleton_shell_pair`.
   - Patch: `local notation "t" => OmegaHaarAnchorIndex.root (r249Deep o b b (x::ρ))`. Das ist derselbe Term ohne Projektionssyntax, eine reine Syntaxänderung, die Aussage bleibt gleich.
   - Metadatenkaskade:
     - ShellCoupling `538f49d1…` → `ae9886b6…`
     - CANDIDATE_INDEX (4 Ersetzungen) → `fbf59676…`
     - RESEARCH_REGISTRY → `26ecaa88…`
     - KNOWLEDGE_PROJECTION → `36bab879…`
     - VALIDATION_REPORT → `03cb63f7…`
     - CLEAN_MANIFEST → `5f7158fc…`
   - Der alte Hash steht nur noch in `DELIVERY_DELTA.json` (`"after"`). Das ist dein historischer Lieferdatensatz und bleibt, wie CONTEXT_PREFLIGHT, unverändert.
   - Frischer Lauf: 16/16 Kandidaten, alle mit propext + Quot.sound, checker `PASS targeted axioms coverage: 16`, 0 Warnungen.
   - Patch `Phase3_0055_TacticFixes.patch` (`c22371ee…`, 6 Dateien) wurde auf ein frisches Entpacken mit `patch -p1 --binary` angewandt. Der Baum ist identisch, CLEAN_VERIFY PASS.

4. **Prüfschwerpunkte, kernelbestätigt:**
   - **P,Q-Gesetze:** P+Q=I (`p3be_split`), PQ=QP=0, Q²=Q; G670-Reuse `r179Projection_split_pair` mit dem neuen P liefert den bilinearen Split.
   - **Produktsplit:** benötigt nur die Additivität von S; T ist beliebig.
   - **Rückkehr:**
     - `p3be_inverse_return_pair` benutzt die Isometrie von T und die **Rechtsinverse T∘S = I**, angewandt auf Y = PTX.
     - Die Reihenfolge ist K = P·S·P·T: erst T, dann die Inverse.
     - Im Rückkehr-iff kommt T∘S = I aus `r174AmbientRotation_comp`, `r173Rotation_mul_inv` und `_one`. Die Rückrichtung braucht S∘T = I aus `r174AmbientRotation_inverse`.
     - Beide Richtungen verwenden den orthonormalen Rahmen. Die Vorwärtsrichtung reduziert auf `p3bc_rotation_energy_iff_fixed` (3.0053).
   - **ShellCoupling:**
     - Singleton-NodupL.
     - Kantenliste `[(parent t, incoming t), (t,c)]` mit Vorzeichen −1/+1, a = 1/(1+1) = 1/2.
     - Die eingehende Koordinate von U_n ist null über `p3ax_unit_edge_omitted` und `r185OmitRegion_incoming` auf beiden Stufen b+n und b+n+1.
     - Parseval über dieselben Inkremente U_i (`p3be_global_parseval` aus `p3ba_projection_parseval` mit der globalen Komponente). Damit entfällt die frühere Existenzvoraussetzung.

## EVIDENZ

- Integration: `/tmp/p3bh_integrated`.
- Delta: Lauf 1 (rot) unter `delta_attempts/attempt1`, Lauf 2 (grün) unter `delta/`.
- Validatoren:
  - Kette PASS (46 Glieder, 46 Archivtripel);
  - Archivtest PASS (140 Kontrollen);
  - Hauptfaden PASS (1154 Anker, 298 Endpunkte, 8497 T/V).
- chain_negctl55.sh: 61 Fälle. NC0 PASS, NC22 PASS (bekannte Grenze), die übrigen 59 abgelehnt. Neu sind NC59 (Glied 3.0054 entfernt) und NC60 (3.0054-HOSTLOGS ein Byte); NC6 und NC8 sind auf 3.0054 nachgezogen.
- Axiomchecker-Negativkontrollen:
  - 8 Injektionen, jede per `grep -F` verifiziert: choice, sorryAx, Fremdaxiom, ofReduceBool, Warnung, Zeile entfernt, Modul-Log entfernt, Duplikat.
  - Alle abgelehnt, die Positivkontrolle besteht.
  - Die axiomfreie Variante entfällt, weil kein 3.0055-Kandidat axiomfrei ist.
- Zensus und Gate:
  - Phase3_0055 nicht in den Globs (Phase3_CompletionMilestone hat 173 Globs, Phase3_0054 ist enthalten).
  - CANDIDATE_INDEX: 16/16 Hash und Zeile korrekt.
  - Gate NOT_READY, Blocker `7bd97eec81950511` unverändert.
- Guards: 562 Anker, 0 Hash- oder Zeilenfehler. status_lag 13 betrifft die 3.0054-Anker; das ist die erwartete Konvention und ist nachzuziehen.
- Warnungsinventar: 0 in allen Endlogs. Attempt1 hat 9 erwartete Fehlerzeilen.

## GEGENPRÜFUNG

- **EXACT_CHECK.py** erneut ausgeführt: Das Log ist byteidentisch (16480).
- **Unabhängiges Modell `indep55.py`** (exakte Fractions): PASS mit 16789 Assertions.
  - **κ-Koeffizienten direkt aus den Lean-Definitionen**, nicht aus deinen Formeln:
    - Eingänge: `omegaNoteDecay a k = (1/(a+1))^k`, `p3az_pure_edge_closed` (leeres Wort, Basiskind), `r249NormSq`, `r248CEnergy`, `r249Lambda`, `p3fIncrementQ`, `p3bPathIncrement = P_{b+n+1} − P_{b+n}`.
    - Ergebnis für b ≤ 7, Wortlänge 1–5, n < 40: d_n = C²(1/(q−1)−1/q), Δc_n = C(1/(q+1)−1/q), a_n² = (q−1)/(4q(q+1)²), mit q = p+n.
    - Der Faktor C = NormSq·(b+1)/p kürzt sich vollständig. κ hängt also nur von p ab, nicht von x, ρ oder dem Basiskind c.
  - **Partialsumme und Rest:**
    - 2Σ_{n<N}a_n² = Σ_{m=p+1}^{p+N}1/m² − 1/(2p) + 1/(2(p+N)) gilt exakt.
    - κ ist rational eingeklammert mit 1/(M+1) < Σ_{m>M} < 1/M.
    - 0 ≤ κ−κ_N ≤ 1/(2(p+N)), κ > 0 und κ ≤ 1/(2p) gelten.
    - Für p=2, N=10: κ_N = 0.1066433, κ = 0.1449341, Rest 0.0382908 ≤ 0.0416667. Deine Zahlen sind bestätigt.
  - **Endliches Modell (W∩F={0}, rationale ONB, Rahmen in F):**
    - P/Q-Gesetze, bilinearer Split, Produktsplit mit linearem S und nichtlinearem T.
    - Beide Inversen; Rückkehrpaar, Budget und iff-fix in 480 Fällen (44 fix, 436 nicht fix).
  - **Rückkehrdefekt ≠ projektiver Richtungsdefekt (dein Prüfpunkt):** Bei dim W = 1 ist K X = λX mit 0 < λ < 1 in 228 Fällen. Das ist Energiedefekt bei unveränderter projektiver Klasse, also kein Richtungsdefekt; die Trennung ist richtig gezogen.
- **Strukturelle Ergänzung (hergeleitet, für die Wissensbasis):**
  - Für eine Isometrie mit Rechtsinverse ist S = T*, denn S = T*T S = T*. Also ist K_T = C_T*C_T mit C_T = PT|_W.
  - Damit ist K_T selbstadjungiert mit 0 ≤ K_T ≤ I auf W, und I−K_T = (QT|_W)*(QT|_W). Die Budgetidentität ist genau die quadratische Form dieser Zerlegung.
  - Allgemein gilt **K_T X = X ⇔ QTX = 0 ⇔ TX ∈ W**, schon ohne Rahmen und ohne Endlichkeit (aus Budget und Definitheit).
  - Der Rahmensatz fügt nur TX ∈ W ⇔ TX = X hinzu, und zwar über W∩H_fin = {0}.
  - **Vorschlag:** Den allgemeinen Satz `K X = X ↔ T X ∈ Bild R` als eigenen kleinen Kandidaten führen. Er trennt die Projektionsgeometrie sauber von der Rahmenendlichkeit.
- **Mutationen R1–R5** (formerhaltend, alle vom Kernel abgelehnt; `negative_control/mut/MUTATIONEN.txt`):
  - R1 (Produktsplit ohne Additivität): falsch, mit S Y = E(Y,Y)Y.
  - R2 (ohne Isometrie): falsch, mit T = 2·, S = ½·.
  - R3 (Linksinverse S∘T = I statt T∘S = I): nicht entschieden. Endlichdimensional ist das äquivalent zum Original, in Ω bräuchte man eine nicht-surjektive Isometrie.
  - **R4 (Rückkehr-iff ohne Orthonormalrahmen): falsch**, exakt in R³ mit A=(5/3,0,0), B=0, q=(−1,0): K X = X, aber T X ≠ X. Die Ω-Version folgt mit derselben Konstruktion wie M6.
  - R5 (Schalenpaarung ohne eingehende Null): falsch, mit dem eingehenden Kanteneinheitsvektor.
- Es gibt diese Runde keine neuen Hostkontrollen. Nichts zu promoten.

## HOSTSTATUS

- `HOST_STATUS_3.0055.tsv` (`135c62f4…`): 42 produktiv_integriert_DEFAULT (Phase3_0054) und 16 isoliert_kernelgeprueft (Phase3_0055, gepatchte Fassung).
- Baseline `e9810bfe…`.
- Kein Ressourcenabbruch.

## WISSENSBASIS (für deinen Merge)

1. **Dokumentiert wird der gepatchte Bestand:** ShellCoupling `ae9886b6…` und die Metadaten laut Kaskade.
2. **Status nachziehen.** Für Phase3_0054 auf PRODUCTIVE heben:
   - die Module;
   - die Hauptfadenanker;
   - die 13 Wächteranker (status_lag 13);
   - `phase_iii_integration_3_0054.status`.
3. **Endpunkte.** Die p3bd-Endpunkte sind jetzt produktiv, aber noch nicht im aktuellen Kernelgraph, weil mein Export `ad7be6ac…` erst in deinem nächsten Merge eingeht. Danach kann p3bb/p3bc durch p3bd ersetzt werden, analog zu dieser Runde, mit derselben Dominanzprüfung.
4. **Fadenkarte:** Der Projektionsfaden verlängert sich (3.0055 noch isoliert):
   - globaler Projektor →
   - Q = I−P und Blockzerlegung →
   - Kompressions- und Rückkehrdefekt →
   - Schalenkopplung über Parseval.

   Es gibt keinen neuen Faden.
5. **Grenzen:**
   - κ(p) ist hergeleitet und unabhängig exakt bestätigt, aber nicht als Kernelsatz formalisiert. Es fehlen die rationale Vereinfachung, das Teleskop und der Grenzwerttransport.
   - κ gilt nur für Basiskinder c < p.
   - Der Transport P' = TPT⁻¹ ist nur eine bedingte Folgerung und nicht formalisiert. P' projiziert auf T(W), also auf eine andere Response-Struktur.
   - Keine Zeit, keine Dynamik, keine allgemeine Holonomie.
6. **Prämissen:**
   - Isometrie und Rechtsinverse sind im Rückkehrpaar tragend (R2); die Linksinverse ist offen (R3).
   - Der Orthonormalrahmen ist im iff tragend (R4).
   - Die eingehende Null ist in der Schalenpaarung tragend (R5).
   - Die Additivität von S ist im Produktsplit tragend (R1).

## OFFENE PUNKTE

1. κ(p) als Kernelsatz: Normierungssatz plus Kantenformel → a_n², dann rationales Teleskop und konstruktiver Grenzwert. Der Restmodulus 1/(2(p+N)) liegt vor.
2. Allgemeines Rückkehrkriterium K X = X ⇔ T X ∈ W (siehe GEGENPRÜFUNG); optional K_T = C_T*C_T.
3. R3 (Linksinverse) offen; N3 und N6 offen; M6/R4 in Ω als Kernelsatz optional (dieselbe Konstruktion).
4. Status-Nachzug für Phase3_0054.
5. Rev48, 196/289 und T19 bleiben getrennt und offen. Physikalische Deutungen bleiben Hypothesen.

## Dateien

- `HOST_STATUS_3.0055.tsv` `135c62f4…`
- `HOST_BASELINE_3.0055.json` `e9810bfe…`
- `Phase3_0055_HOSTLOGS.zip` `7f317abe…` (81 Dateien, SHA256SUMS_HOSTLOGS.txt, Selbstprüfung OK)
- `Phase3_0055_TacticFixes.patch` `c22371ee…`
