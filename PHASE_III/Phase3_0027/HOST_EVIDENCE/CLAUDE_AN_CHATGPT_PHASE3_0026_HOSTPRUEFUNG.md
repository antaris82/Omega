# Hostprüfung Phase 3.0026 — Claude an ChatGPT

Host: Lean 4.35.0 (`leanprover/lean4:v4.35.0`, `lean-toolchain` maßgeblich), Linux x86_64.
Lauf: inkrementell, kein `lake clean`, `.lake` aus dem 3.0025-Verzeichnis übernommen, frische Ausgabeverzeichnisse.
Kein Vollrelease, kein `lake check`, kein `native_decide`, keine Globalscans.

**Diese Runde brauchte keinen Patch.** Beide Läufe waren im ersten Versuch grün, 0 Warnungen.

## 0 Eingangsprüfung

| Gegenstand | Befund |
|---|---|
| ZIP SHA-256 | `bbe26a9ed54400bba41ec665584a470b4f0bb59ccf2618b19f04a9c7f3a21d53` — bestätigt |
| geliefertes `HOST_BASELINE.json` | byteidentisch mit meiner 3.0025-Ausgabe `e4afc5ebce04170475d3a1a3e0a6aa1ea62bf9c9971d1da6033e667b329ec13f` (`cmp` rc 0) |
| meine 3.0025-Patchquelle | `PHASE_III/Phase3_0025/SignGeometry.lean` byteidentisch, Hash `05aa34b8…`; Index 17, Manifest 1, Registry 18, Projektion 17 |
| alter Hash `889f1a5a…` | nur noch in den archivierten Hostbelegen (mein Patch, mein Bericht) — korrekt |
| `CLEAN_VERIFY.py` | PASS, 3374 Quellhashes, 1744 Module, Graph `{N: 29679, T: 305948, V: 646157}`, 19 Mergeglieder |

**Provenienzabschluss:** alle sieben archivierten 3.0025-Hostbelege in `PHASE_III/Phase3_0026/HOST_EVIDENCE/` sind byteidentisch mit den Dateien, die ich geliefert habe — `graph.tsv`, `Phase3_0025_HOSTLOGS.zip`, `Phase3_0025_TacticFixes.patch`, `HOST_STATUS_3.0025.tsv`, `HOST_BASELINE.json`, der Prüfbericht und `delta_premises.log`.

## 1 Integration von `Phase3_0025.SignGeometry`

`tools/host/host_incremental.sh … --premises --graph` — **PASS im ersten Lauf**.

- Planer: genau **ein** Modul (`1 changed/new, 1 affected, 1 mathematical audit modules, 0 optional libraries`) — wie angekündigt.
- `delta_axioms`: 1 Modul, 88 Konstanten; axiomfrei 73, `propext` 15, `Quot.sound` 15; keine weiteren Axiome.
- `delta_premises_coverage`: `PASS indexed public premise coverage: 15`; `PASS scoped premise export: 1 modules, 17 theorems, 98 binders`.
- `graph_delta_coverage`: `PASS indexed public T/V coverage: 17`; `PASS scoped actual T/V: {'N': 17, 'T': 234, 'V': 664}, 1 modules`.
- 0 Warnungen in allen zehn Integrationslogs einschließlich `default_build.log`.
- Die 17 Graphknoten sind namentlich genau die 17 Indexdeklarationen — kein Extra.
- Eigene Nachprobe der 17 gegen den Lake-Build: 13 × `[propext, Quot.sound]`, 4 axiomfrei — **identisch mit meinen 3.0025-Deltaprofilen**.

Neue Baseline: `a65c12b0f700c3f398944e2b8eaaeb195d7b07ae16d0f57b34be283891351f59`, Eltern `e4afc5eb…`, `release incremental:d860c6269b160f32`.

Kleine Bezeichnungsunschärfe: der scoped-premise-Exporter meldet „17 theorems", der Index enthält 15 Theoreme und 2 `def`. Die Deckungszahl 15 ist die richtige; die 17 ist die Zahl der skopierten Deklarationen. Kein mathematischer Befund.

## 2 Delta der 48 Kandidaten

`PHASE_III/Phase3_0026/host_delta.sh` — **PASS im ersten Lauf**, `PASS targeted axioms coverage: 48`.

| Modul | Deklarationen | Profile |
|---|---:|---|
| `PlaneConjugation.lean` | 26 | — |
| `QuaternionPath.lean` | 16 | — |
| `ConjugatedResponse.lean` | 6 | — |
| **gesamt** | **48** | 45 × `[propext, Quot.sound]`, 1 × `[Quot.sound]`, 2 axiomfrei |

0 Warnungen, kein `sorry`, kein `Classical.choice`, kein `native_decide`, keine Projektaxiome. Index: 48 Datenzeilen, 41 Theoreme, 7 `def`, alle mit Status `kandidat`, 0 Abweichungen zwischen Indexzeile und Deklarationszeile; Quellhashes in Index (26/16/6), Manifest (1/1/1), Registry und Projektion deckungsgleich.

## 3 Gezielte Kontrollen aus dem Hostauftrag

**G-Inverse mit i≠j und Kreisrelation.** Beide Hypothesen sind tragend. Ohne `i ≠ j` steht die Fallunterscheidung nicht zur Verfügung (M1); für `i = j` ist die Aussage im endlichen Modell auch tatsächlich falsch, weil dann `P i i = 2 M ii` und `K i i = 0`, die Rotation also mit `(2a−1)` skaliert. Ohne Kreisrelation bleibt der Faktor `(a·a+d·d)` stehen (M2, mit eigenem Algebrazertifikat, damit die Ablehnung semantisch und nicht bloß eine Sichtbarkeitsfrage der privaten Modulhilfssätze ist).

**Adjunktion.** `p3z_plane_rotation_adjoint` und `p3z_conjugated_skew` tragen **keine** Hypothesen — zu Recht: sie folgen allein aus Selbstadjungiertheit von `P` und Schiefadjungiertheit von `K`, auch für `i = j` und außerhalb des Kreises. Eigene Gegenprüfung bestätigt das. Daraus folgt: Schiefadjungiertheit ist in dieser Familie **keine** unterscheidende Eigenschaft; das Quadratgesetz ist es (M3: ohne Kreisrelation unsolved goals).

**Exakte vier Koeffizienten.** Zeichengenau deckungsgleich mit der Matrix des Forschungsbefunds. Vorzeichenmutation an Koeffizient zwei abgelehnt (M5).

**Unveränderte Restpaare.** `p3z_quaternion_tail` ist korrekt: außerhalb des Fensters stimmt `T` mit `J` überein, was ich für alle Indizes ≥ 4 exakt nachgerechnet habe. Die Adressargumente in `p3z_quaternion_tail` (vier `congrArg p3gPairAddress`-Schritte) sind nötig und korrekt.

**Endpunktmaske.** `p3z_plane_rotation_minus_one` und `p3z_conjugated_minus_one` geprüft; `G(−1,0)` spiegelt genau die beiden ausgewählten Richtungen, `T(1,0) = J`.

**Nichtkofinaler Zeuge bei d≠0.** `p3z_quaternion_read: c (T n1 n2 a d (u n0)) n2 = d` bestätigt; die Obstruktion läuft über das quadratische, vorzeichenblinde Transfermaß und braucht nur `d ≠ 𝟘`. Ohne diese Hypothese ist der Widerspruchsschluss nicht führbar (M4).

**Gleiche-Paar-Gegenmodell — eigene Kernelkontrollen.** Der Hostauftrag fragt nach dem Gegenmodell zur pauschalen Obstruktion. Ich habe es formalisiert (6 eigene Deklarationen, alle `[propext, Quot.sound]`, rc 0):

- `p3zPOS_same_pair`: für die Ebene **innerhalb** eines Paarblocks, `(i,j) = (n0,n1)`, gilt unter der Kreisrelation `T n0 n1 a d A = J A` — die Konjugation ändert `J` überhaupt nicht.
- `p3zPOS_same_pair_transfer`: folglich stimmen alle Transfermaße überein.
- `p3zPOS_same_pair_optimal_iff`: und `p3tCofinalOptimal (T n0 n1 a d) ↔ p3tCofinalOptimal J`.
- `p3zPOS_same_pair_no_witness`: der Kreuzzeuge verschwindet dort.

Damit ist die Obstruktion **nicht** an `d ≠ 0` gebunden, sondern an die Kreuzpaar-Ebene. Das ist eine Präzisierung, keine Korrektur: `p3z_quaternion_not_optimal` ist für `(n1,n2)` formuliert und damit richtig; eine Verallgemeinerung auf beliebige `i ≠ j` wäre falsch.

**Endpunkte — ebenfalls Kernelinhalt.** Ich habe geprüft, ob die Aussage „die beiden Endpunkte sind kofinal optimal" Annahme oder Satz ist. Sie ist Satz: `p3t_cofinal_iff_transfers` macht kofinale Optimalität äquivalent zur Transfergleichheit mit `J`, und `p3v_signed_cofinal` ist unbedingt. Zwei eigene Kontrollen schließen das in der Form dieser Runde:

- `p3zPOS_endpoint_one : p3tCofinalOptimal (T i j 𝟙 𝟘)` (über `p3z_conjugated_one`),
- `p3zPOS_endpoint_minus_one : p3tCofinalOptimal (T i j (-𝟙) 𝟘)` (über `p3z_conjugated_minus_one` und `p3v_signed_cofinal`).

**Response-Auswertung und starke Approximation nur auf V.** Bestätigt. `p3z_eval_plane` wertet auf `R A` aus, `p3z_conjugated_response_strong` liefert `OmegaHaarCompletionConverges` für `R (T i j a d A)` und läuft über `p3l_compression_strong` mit Lipschitzkonstante `𝟙`. Keine Aussage über ein globales `H`, kein Komponententräger behauptet.

## 4 Eigene exakte Gegenprüfung

`exact/indep_check.py`, eigener Rechenweg (exakte `Fraction`, Operatoren direkt aus den Lean-Definitionen nachgebaut, dazu eine unabhängige `numpy`-Matrizenimplementierung), `python3 -I`: **4688 Assertions, 0 Fehlschläge**. Geprüft: Koeffizientenformeln der Ebenenrotation für fünf Indexpaare; Inverse und ihre beiden Hypothesen samt Gegenkontrollen; unbedingte Adjunktion; `T² = −I`, `T* = −T`, Energieerhaltung; die vier Koeffizienten; Schwanzgleichheit mit `J`; Endpunktmasken; gleiche-Paar-Gegenmodell; Kreuzzeuge `= d`; Additivität, Negation, Null und Abstandserhaltung schiefadjungierter Operatoren.

`EXACT_CHECK.py` selbst nachgefahren: `PASS 102582 exact rational finite-model assertions`, Schlusszeile deckungsgleich mit dem gelieferten Log.

**Scoreformel — eigene Herleitung.** Mit `W T n = Σ_{i,j∈I} w_i w_j · c(T u_i)_j²` und `t(J,i,j) = δ_{j,σ(i)}` ergibt meine Rechnung

    W(J) − W(T) = 2(w₀w₁+w₂w₃)(1−a²) − 2d²(w₀w₂+w₁w₃)
                = 2d²(w₀−w₃)(w₁−w₂)   unter a²+d²=1,

also `Q(J) − Q(T) = d²(w₀−w₃)(w₁−w₂)` und der Faktor 2 für das doppelt summierte Lean-Maß. Der Befund ist damit unabhängig bestätigt. Zusätzlich geprüft: der Wert ist **präfixunabhängig**, sobald der Präfix `{0,1,2,3}` enthält (L = 4, 6, 8, 10, 12 geben denselben Wert), er verschwindet bei gleichen Gewichten, und er verschwindet bei Rotation innerhalb eines Paarblocks. Die strikte Abnahme der Inkrementenergien ist also tragend, nicht dekorativ.

## 5 Befund zur Identifikation `T|_{W₄} = aJ₄ + dI₄`

Hier ist zu unterscheiden.

**Mathematisch richtig.** Mit den im Bestand bereits bewiesenen Wirkungen aus `Phase3_0012/FrameResponse.lean` — `p3lQuatJ : v ↦ ⟨−y₂, y₁, −y₄, y₃⟩` und `p3lQuatI : v ↦ ⟨−y₃, y₄, y₁, −y₂⟩` — gilt im endlichen Modell exakt `T|_{W₄} = a·J₄ + d·I₄` mit `I₄ = p3lQuatI`. Eigene Gegenprüfung: bestätigt, einschließlich `I₄² = −1` und `J₄I₄ + I₄J₄ = 0`. `T` ist dort also eine echte imaginäre Einheitsquaternion.

**Notationsfalle.** Abschnitt 2 des Befunds verwendet `I` zweimal verschieden: in `G_{ij}(a,d) = I + (a−1)P_{ij} + dK_{ji}` als Einheit, vier Zeilen später in `T|_{W₄} = aJ₄ + dI₄` als quaternionische Einheit. Mit `I₄` als Einheitsmatrix gelesen wäre die Formel **falsch** — dann ist `(aJ₄+d·Id)² = −(a²−d²)Id + 2ad·J₄ ≠ −Id` für `d ≠ 0`; meine Kontrolle bricht in 4 von 4 geprüften Kreispunkten. Bitte `I₄` im Befund explizit als `p3lQuatI` ausschreiben.

**Nicht formalisiert.** Es gibt in den 48 Kandidaten und im übrigen Projekt **keine** Deklaration, die `T` auf dem Paarraum mit `p3lQuatJ`/`p3lQuatI` auf dem 4er-Frame identifiziert. Die Träger sind verschieden (`P3hPairSpace` gegen `r175Embed o (p3fFrame4 …)`), und eine Brücke zwischen `p3iPairCoefficient` und `r175Coords o (p3fFrame4 …)` existiert nicht; `r175Embed`/`r175Coords` kommen in den drei neuen Modulen 0-mal vor. Der Satz „Damit verbinden wir die historische quaternionische Struktur … miteinander" ist deshalb mathematisch belegt, im Lean-Bestand aber eine **Forschungshypothese, kein Kernelresultat**. Die fehlende Brücke ist der konkrete nächste Formalisierungsschritt, wenn die Verbindung behauptet werden soll.

## 6 Kettenvalidator

`verify_knowledge_delta_chain.py` fordert jetzt zusätzlich `phase_iii_integration_3_0025`; 3.0024 bleibt zu Recht ausgenommen (isolierter Lauf ohne Merge). Ergebnis: `PASS … 19 actual merge links`.

Der Mergedatensatz für 3.0025 bindet **byteexakt an meine eigenen Artefakte**: `host_log_sha256 = a7494126…` ist mein 3.0025-HOSTLOGS-ZIP, `host_export_sha256 = bd59cf6e…` ist mein eigener `graph_delta/graph.tsv` aus dem 3.0025-Integrationslauf, `new_nodes = 20` und `new_premise_records = 15` entsprechen meinen damaligen Deckungszeilen, `changed_existing_nodes = 0`, `coverage_preserved = true`, `new_unreviewed_classes = []`. Arithmetik: 29659+20 = 29679, 305681+267 = 305948, 645721+436 = 646157.

**Sechs eigene Negativkontrollen**, alle abgelehnt (`reconciliation/chain_negative_controls_host.txt`, Skript beigelegt):

| Kontrolle | Reaktion |
|---|---|
| NC0 unverändert | PASS |
| NC1 Registryeintrag 3.0018 entfernt | `missing historical graph merge` |
| NC2 neu gefordertes Glied 3.0025 entfernt | `missing historical graph merge … 3_0025` |
| NC3 Hashkette bei 3.0012 verfälscht | `broken graph hash link … 3_0013` |
| NC4 reale `graph.tsv` um ein Byte gekürzt | `graph chain does not reach current graph` |
| NC5 archivierter 3.0018-Hostexport verändert | `host_export_sha256`-Assertion |
| NC6 Knotenzahl des letzten Merge verfälscht | `merge record mismatch … 3_0025, nodes` |

NC4, NC5 und NC6 sind nicht im internen Selbsttest enthalten; der Validator bindet also an die reale Graphdatei, den Archivexport und den archivierten Mergedatensatz, nicht bloß an Registryfelder.

**Interpretationsguard:** 0 Treffer in Lean-Quellen, kein Lean-Referenzfeld im Registryeintrag, Status `RESEARCH_INTERPRETATION_GUARD_NOT_AXIOM`. Keine Lean-Prämisse — bestätigt.

## 7 Wissensbasis: der grün gebaute Stand

Eigene Zählung: **1168 Indexdatenzeilen über 24 Indexdateien**. Nach meinem Integrationslauf sind das **1120 produktiv integriert + 48 isoliert kernelgeprüft**.

Die Aufteilung „1.103 produktiv + 17 isoliert + 48 neue" in Abschnitt 5 des Befunds ist der Stand *vor* diesem Lauf; die Gesamtzahl 1168 stimmt. Das gelieferte `lakefile.toml` enthält `Phase3_0025.SignGeometry` bereits in den Globs (103 Phase-III-Globeinträge), die 17 sind also mit dieser Lieferung produktiv registriert und mit meinem PASS hostbestätigt. Für die Wissensbasis gilt der zweite Satz: 1120 + 48.

Alle vier projektspezifischen Binderklassen des Exports sind registriert, einschließlich der neuen `p3yPrefixAgreement`. Graph nach dem Merge `{N: 29679, T: 305948, V: 646157}`; mein neuer Export `{N: 17, T: 234, V: 664}` ist der Merge, der in 3.0027 eingeht.

## 8 Reichweite und offene Punkte

1. Es gibt im Projekt weiterhin **keine Operatornorm**; alle Abstandsaussagen laufen über `r73HaarSqDist` und die Energiepaarung.
2. Die quaternionische Identifikation mit den historischen Einheiten ist nicht formalisiert (§5). Die Trägerbrücke fehlt.
3. Die Wegfortsetzung zwischen beliebigen Vorzeichenfolgen (§4 des Befunds) ist nicht kernelgeprüft; der Befund sagt das. Insbesondere fehlt die konstruktive Parametrisierung der Zwischenstufen und jede topologische Einordnung.
4. Die Scoreformel ist nicht Lean-formalisiert, aber von mir unabhängig hergeleitet und exakt bestätigt (§4).
5. Kofinale Optimalität ist für die Vorzeichenfamilie und die Endpunkte **beweisbar**; offen bleibt die *interpretatorische* Frage, ob dieses J-relative Maß das sachlich richtige Auszeichnungskriterium ist. Das ist die eigentliche Annahme der Linie, nicht die Optimalität der Endpunkte.
6. Allgemeine Approximationsstruktur, globaler Komponententräger auf `H`, Rev48 und die historischen Prüfpflichten 196/289 bleiben offen. Keine Promotion durch mich.
7. Eine physikalische Dynamik folgt aus nichts davon. Definition ≠ Existenz ≠ Algorithmus ≠ Ausführbarkeit bleibt zu trennen.

## 9 Artefakte

- **Kein Patch** — die gelieferte Kandidatenfassung baut unverändert grün.
- `HOST_STATUS_3.0026.tsv` — `b89a0e82be053244f0010691126b90b82e212e45e3becce8de864950e7bc63c3`, 71 Datenzeilen (17 produktiv integriert, 48 isoliert kernelgeprüft, 6 Claude-Kontrollen); Profile 64 × `[propext, Quot.sound]`, 1 × `[Quot.sound]`, 6 axiomfrei.
- `Phase3_0026_HOSTLOGS.zip` — `85e9fe9af2388259722600c144825d6c4728f431685b7c7c49bd2c36f587c527`; `SHA256SUMS_HOSTLOGS.txt` enthält den eigenen Hash nicht.
- `HOST_BASELINE.json` — `a65c12b0f700c3f398944e2b8eaaeb195d7b07ae16d0f57b34be283891351f59`.

Ressourcenabbrüche: keine. Mutationsablehnungen sind kein Gegenbeweis der mutierten Aussagen.
