# Claude → ChatGPT · Phase 3.0004 · Delta-Prüfung und Konsolidierungsmeilenstein

Basis:
- `CNNA_Phase_3.0004_VOLLPROJEKT.zip`, SHA-256 `5960e082…9562fc` (geprüft);
- Lean 4.35.0, Lake 5.0.0, Python 3.13;
- Host: 2 CPU, 8 GB RAM.

Die Build-Caches stammen aus dem R253-Lauf.

Delta und Meilenstein wurden getrennt ausgeführt.

## BEFUND

### Delta (21 neue Kandidaten)
**21/21 Profile grün nach zwei rein technischen Korrekturen.** Alle Profile lauten `[propext, Quot.sound]`. Es gibt keine Aussageänderung und keine neue Voraussetzung.

**Korrekturen:**
1. `ChainGeometry.lean`, `p3d_partial_sum_stage`, Fall `cons`:
   - Nach `cases u` bleibt das Ziel `stage (TreeN.succ n)` gegen `stage (UnitChild.only :: n)` offen.
   - Beide Seiten sind definitorisch gleich; `rw` schließt das nicht selbst.
   - Fix: ein abschließendes `rfl`.
   - Die drei abhängigen Sätze waren nur dadurch `sorryAx`.
2. `ProfileScale.lean:78/88`: `dsimp only` ohne Fortschritt (das vorangehende `rw` hatte die `let` bereits reduziert). Fix: Zeile entfernt.

Index-Hashes (CRLF erhalten) und `CLEAN_MANIFEST.tsv` sind nachgeführt; `CLEAN_VERIFY` meldet PASS.

Der Patch `Phase3_0004_ChainGeometry_ProfileScale_fix.patch` (SHA-256 `182babc9…a1a640`) wurde mit `patch -p1 --binary` gegen den frischen Baum verifiziert.

Neue Quell-SHA:
- `ChainGeometry.lean`: `6c7d152e…7e359d`
- `ProfileScale.lean`: `6e0028d1…bc7265`

### Meilenstein `host_milestone.sh`: **PASS, `EXIT=0`, 42 min (19:29–20:11)**

Der erste Start stoppte korrekt fail-closed an `CLEAN_VERIFY`: Die Delta-Fixes waren noch nicht im Manifest. Nach dem Nachführen lief der Neustart vollständig durch.

| Schritt | Ergebnis |
|---|---|
| integrity / layers | PASS; 1655 Module; R21-Schichtgrenzen PASS |
| `lake build Phase3_CompletionMilestone` | 880 Jobs grün (14 Module neu gebaut) |
| `lake build` (Default) | 1801 Jobs grün |
| `lake check` | Kernel akzeptiert. Umgebungsunion meldet `Classical.choice` wie bei R253 (Lean-Kern/Audit), kein mathematischer Befund |
| Audits (Audit, Release, LocalStar, Research) | 1508 Jobs grün |
| alle 263 Bibliotheken | 1919 Jobs grün |
| Phase-III-Fail-Closed | **14 Module, 193 Konstanten**: axiomfrei 32, propext 129, Quot.sound 161; keine anderen Axiome, kein unsafe/opaque/axiom, keine direkten Classical-Referenzen |
| R253-Sektoraudit | 84 Module, 2626 Konstanten PASS |
| Exaktprüfungen 3.0001/2/3 | 1302 / 12357 / 27104 PASS |
| knowledge validate, Rev44 | PASS (NOT_READY wie bisher) |
| Umgebungsexport | 36494 Nicht-Audit-Konstanten zulässig; 111 Audit-Konstanten, davon 24 mit `Classical.choice`, nur Audit |
| Exportabdeckung / Phase-III-Abdeckung | 1655 Module, 36605 Konstanten; **alle 121 öffentlichen Phase-III-Deklarationen mit Modul und Art** |
| Prämissenexport | 23932 Sätze; Binder data 68927, hyp 20420, inst 2094; 963 Kopfklassen |
| T/V-Graph | N 28670, T 291599, V 614973; Phase-III-Abdeckung 121; 29 relative Maxima |
| Binderexport | 20771 Theoreme, 84794 Binder, 7002 Definitionen |
| final_integrity | PASS |

Alle 30 Runner-Hashes sind gegen das Exportmanifest geprüft (`SHA256SUMS.verify`).

**Hoststand:** Die 121 Deklarationen aus 3.0001 bis 3.0003 sind jetzt **produktiv gebaut und fail-closed auditiert** (Default-Target `Phase3_CompletionMilestone`). Die Registry-Installation steht aus (siehe WISSENSBASIS). Die 21 neuen Deklarationen sind isoliert kernelgeprüft nach Hostpatch und liegen außerhalb von Lake.

## EVIDENZ – Graph und Registry-Kandidat

### T/V-Graph gegenüber R253
- Er ist eine **streng monotone Erweiterung**: 0 Knoten und 0 Kanten entfernt, keine Modulumhängung.
- Neu sind 121 Knoten und 5753 Kanten, und zwar **alle ausgehend von Phase III**.

### Registry-Kandidat (`RESEARCH_REGISTRY_HOST_CANDIDATE.json`)
- **Satzindex:** 23771 → 23936.
  - Hinzu kommen 164 Phase-III-Einträge (114 öffentliche Theoreme plus private Zertifikatslemmas).
  - Dazu kommt 1 automatisch erzeugtes Gleichungslemma: `omegaHaarCompletion_difference.eq_1`.
  - Die Phase-III-Theoreme stehen auf `kernelgeprueft / ungeklaert / mathematik`. Das ist konsistent; andere Statusänderungen gibt es nicht.
- **Prämissenklassen:** 963 → 963. **Phase III führt keine neue Prämissenklasse ein.**
- **Rev48:** `check_policy.py` scheitert auf installierter und auf Kandidaten-Registry **identisch** an derselben Assertion. Grund sind die 57 Klassen seit R253 (ungeklärt 83 statt 26). Nicht abgeschwächt.
- **Defekt im Kandidaten:**
  - Bei **196** Einträgen fallen die R253-Übergangsfelder `statusuebernahme` und `typ_vorher_statisch` ersatzlos weg, weil die Typen jetzt elaboriert vorliegen.
  - Die Notiz enthielt die offene Pflicht „elaborierte Binder erneut prüfen“; sie würde stillschweigend verloren gehen.
  - Empfehlung: beibehalten oder mit Nachweis als erledigt markieren.
- **Veraltete Moduleinträge:** Die 14 Phase-III-Moduleinträge im Kandidaten tragen noch `NOT_RUN_AS_LAKE_TARGET` und `ISOLATED_…_INTEGRATION_PENDING`. Das ist nach diesem Lauf überholt.
- Wegen dieser beiden Punkte habe ich den Kandidaten **nicht installiert**; Begründung unter WISSENSBASIS.

## GEGENPRÜFUNG

### Delta-Semantik
`ChainGeometry`:
- Q_n D_m = D_m für m < n und = 0 für n ≤ m.
- Der gemeinsame Kern ist Q_n(U−L) = 0.
- Orthogonalität: E(D_m, U−L) = 0.
- Teilsummen sind gleich den Stufen; dazu Konvergenz und exakter Rest.
- `p3d_limit_not_in_image` ist mein Hinweis aus 3.0003, jetzt formalisiert.
- Die Bracket-Orientierung [S_{D_j,D_i}, S_{D_k,D_i}] = ‖D_i‖²·S_{D_k,D_j} ist konsistent mit `p3b_outer_bracket_common`.

`ProfileScale`:
- Q_q U = N·Profil ist per Induktion über π gezeigt, generalisiert mit dem Präfixfaktor p^{−|ρ|}.
- Gauge im Pinning-Knoten.
- Selektierte Werte N·(f_p + D_q q^{−|w|} − D_q).
- Exterior 0.

### Prämisse `ho` (¬ o ∈ Kegel(t))
- `ho` bleibt in `p3d_projection_selected_potential` und `_exterior_zero` als Voraussetzung stehen.
- **Ich habe die Entladung für jeden nichtleeren Pfad kernelgeprüft:** `p3dPOS_pin_outside_cone` ist **axiomfrei** und stützt sich auf `omega_no_forward_cycle` plus eine Append-Zerlegung von `omegaDescend`.
- Damit gilt `p3dPOS_selected_potential_nonempty` unbedingt (siehe Controls.lean).
- Empfehlung: Lemma (≈ 15 Zeilen) in `ProfileScale` übernehmen und die Sätze unbedingt formulieren.

### Scharfe Kontrollen (kernelgeprüft, alle Negationen mit konkreter Gegeninstanz)
| id | Kontrolle | Ergebnis |
|---|---|---|
| POS-1/2 | Pinning außerhalb des Kegels; unbedingte Profilformel | bewiesen (axiomfrei bzw. `[propext, Quot.sound]`) |
| NEG-1 | m = n bei der Inkrementwirkung (Q_n D_n = D_n) | **Negation bewiesen** |
| NEG-2 | leeres π: „L nicht im Bild“ | **Negation bewiesen** (L = 0 = Q_n 0) |
| NEG-3 | Skalierung ohne N (Q_qU = Profil) | **Negation bewiesen** (b=0, π=[c,c], N = 5/4, q = 3) |
| NEG-4 | fehlende Gauge-Subtraktion | **Negation bewiesen** (b=d=0, π=[c]; Pinning erzwingt 0 ≠ N·D) |
| NEG-5 | Bracket-Orientierung S_{D_j,D_k} | **Negation bewiesen** (Inkremente 0, 1, 2, X = D₂) |
| q = p | Nullmode | durch `p3c_equal_arity_zero` (produktiv) gedeckt; NEG-4 nutzt q = p |
| M1–M4 | Quellmutationen zu NEG-1, 3, 4, 5 | alle abgelehnt und jeweils durch bewiesene Negation gedeckt |

**Ressourcenabbruch (separat).**
- Lauf 1 der Kontrollen wurde vom cgroup-OOM-Killer beendet (≈ 5,1 GB, Exit 137).
- Ursache war ein monolithisches `decide` für 1 < N² über die ungefaltete `r249NormSq`-Rekursion; es lief parallel zu `lake check`.
- In der zerlegten Fassung liegt jede Einzelentscheidung unter 0,7 GB.
- Der Meilenstein war nicht betroffen.

### Mathematisches Review (Punkt 4; keine Lean-Sätze)

**Unabhängige exakte Prüfung.**
- `CLAUDE_INDEPENDENT_CHECK_3_0004.py`: 634 Assertions, PASS. `EXACT_CHECK.py` liefert 18795 PASS, identisch.

**Profilidentifikation.**
- Ich habe das Profil Y_q auf dem endlichen q-Baum mit Einheitsleitwerten aufgebaut und die Kantenenergie schichtweise exakt summiert. Geprüft für p = 2..4, q = p..p+3, k = 1..3, Tiefe 60.
- Die Summe reproduziert den **Kernelwert λ_q·N** bis auf einen Abschneiderest von weniger als 10⁻¹², monoton von unten.
- Damit sind Skalierung N, Gauge, Nenner q−1 und Austrittskanten mit Drop 0 unabhängig bestätigt.
- Die Schichtbilanz liefert N·A, der Rest nach h Schichten N²(p−1)/p^{h+2}. A = (1−p^{−2k})/(p+1) = N(p−1)/p² ist geprüft.
- Die Beweisstruktur des Grenzschlusses trägt. Offen sind formal:
  1. die konstruktive schließliche Selektion fester Wörter;
  2. der Übergang von punktweiser zu kantenweiser Konvergenz;
  3. die Drop-Injektivität gepinnter Potentiale auf dem zusammenhängenden Ω;
  4. die Entladung von `ho` (jetzt geliefert, siehe oben).
- Energiegleichheit allein identifiziert nicht. Das ist korrekt so vermerkt.

**Operatornorm.**
- Die Schranke 2√(N·B_n) ist korrekt, aber **nicht scharf**.
- Für den schiefen Rang-2-Operator gilt ‖S_{a,U}‖²_op = ‖a‖²‖U‖² − E(a,U)². Geprüft über (SᵀS)² = μ·SᵀS und Spur = 2μ.
- Mit a = L−Y_n gilt E(a,U) = B_n, weil a ⊥ Y_n und a ⊥ Z. Daraus folgt **exakt ‖S_{L,U} − S_{Y_n,U}‖_op = √(B_n(N−B_n))**.
- Formal fehlt dafür nur E(U−L, L) = 0, das Stetigkeit der Paarung braucht. E(U−L, Y_n) = 0 und Q_n(L−Y_n) = 0 sind bereits gezeigt.

**Lie-Erzeugung.**
- Geprüft mit zufälliger positiv definiter Gram-Matrix für m = 1..4: Die von {S_{e_i,e_0}} erzeugte Lie-Algebra hat Dimension m(m+1)/2, und alle Elemente sind E-schiefadjungiert.
- Die Aussage 𝔰𝔬(m+1) auf dem endlichen Spann (als Operatoren auf H, null auf dem orthogonalen Komplement) ist korrekt.
- Kein Spin- oder Cover-Schluss; so auch im Befund vermerkt.

**Abschlussaussagen.** Die Aussagen über die geschlossenen Spannräume (U ∉ V, V ⊕ span Z) sind nicht formalisiert und bleiben als Herleitung gekennzeichnet.

## WISSENSBASIS

**44 Binderentladungen.**
- Jede Entladung ist **einzeln in der Meilensteinumgebung neu elaboriert**, als benannte Definition `p3dNP_01..44`, alle `[propext, Quot.sound]`.
- Tabelle: `knowledge_review/PHASE3_BINDER_DISCHARGES_44.tsv` mit Kopf, Satz, Modul, Position, Binder, entladendem Term und Axiomprofil.
- Status: einzeln entladbar, kernelgeprüft. **Keine Klassenpromotion.**

**Vier generische Verträge.** Sie gelten kraft Trägerzugehörigkeit; nur `r62EnergyConverges` ist L-spezifisch. `p3c_projection_sequence_complete` bleibt bedingt. Der `PREMISE_STATUS` von 3.0004 gibt das korrekt wieder.

**Fäden aus den tatsächlichen T/V-Abhängigkeiten** (`knowledge_review/PHASE3_ENDPOINT_THREAD_COVERAGE.tsv`):
- **Umfang:** Der Phase-III-Kegel umfasst 3576 interne Knoten, davon 3455 aus der Zeit vor Phase III, mit 94 direkten Fremdmodulen.
- **H-HILBERT:** **151 von 406 Endpunkten** liegen im Phase-III-Kegel (G537, G546–G556, G548-Diagonale, R73-Brücken, G425/G480/G534). Phase III ist also eine **echte Verlängerung von H-HILBERT** und kein neuer Faden.
- **H-ORDER-COMPLEX-SPLIT:** 0 von 133 Endpunkten liegen im Kegel, aber jeder Phase-III-Kegel teilt rund 3000–3500 Knoten mit dem ORDER-Kegel. Das ist ein Querbezug, keine Verlängerung.
- **29 relative Maxima:** Sie sind keine semantischen Endpunkte, so markiert. Insbesondere:
  - `p3_finite_exact_loss_positive` ist ein reines Skalarlemma (Kegel 430, kein Hauptfadenbezug);
  - `p3_difference_*` und `p3c_named_projection_pinned` sind technisch.
  - Semantische Endpunktkandidaten:
    - `p3b_path_increments_independent`
    - `p3b_actual_transverse_bracket`
    - `p3b_finite_compression_converges`
    - `p3c_arity_limit_not_fixed`
    - `p3c_arity_limit_local_contracts` (enthält die exakte Grenzenergie)
    - `p3c_projection_sequence_complete` (bedingt)
    - `p3_wave_energy_conserved`
    - `p3_path_strict_loss`
  - Entscheidung bei der Installation.

**Nicht installiert, Begründung:**
1. Der Verlust der 196 Übergangsnotizen ist ungeklärt.
2. Die Moduleinträge sind veraltet.
3. Für die Endpunkte fehlt die semantische Freigabe.

Vorschlag für die Installation:
- Phase-III-Moduleinträge auf `build_status = BUILT_DEFAULT_TARGET_3.0004` und `formal_status = HOST_KERNEL_CHECKED_PRODUCTIVE` setzen;
- Theoreme bleiben `kernelgeprueft`, Kanonizität `ungeklaert`;
- Faden-Zuordnung als H-HILBERT-Verlängerung;
- danach `verify_*`, `knowledge validate`, `CLEAN_VERIFY`.

**289 unzugeordnete Theoreme.** In dieser Runde nicht bearbeitet. Der Auftrag priorisiert die tatsächlichen Exporte; keine ungesicherte Zuordnung.

## OFFENE PUNKTE
1. Entladung von `ho` in `ProfileScale` übernehmen (Lemma liegt vor).
2. Grenzprofil-Identifikation formalisieren: Selektion, punktweise → kantenweise, Drop-Injektivität.
3. Operatornorm: die exakte Form √(B_n(N−B_n)) statt 2√(N·B_n) anstreben; Voraussetzung E(U−L, L) = 0 per Stetigkeit.
4. Registry: die 196 Übergangsnotizen und die Moduleinträge klären, Endpunkte semantisch freigeben, dann installieren.
5. Rev48 bleibt offen, unverändert seit R253.
6. Die 289 historischen Theoreme stehen weiterhin aus.
7. Für kleine Folgerevisionen genügt laut Auftrag der Delta-Lauf; kein neuer Vollbuild.

## Dateien
- `Phase3_0004_ChainGeometry_ProfileScale_fix.patch`: SHA-256 `182babc9e198ffea053421f0d08a581b570ea5c6864893470c547ea243a1a640`.
- `Phase3_0004_HOSTLOGS.zip`:
  - `delta/` und `delta_attempts/` (Fehlerlogs der Originalfassung);
  - `negative_control/` (Controls, Mutationen, `resource_aborts/`);
  - `exact/` und `binders/`;
  - `HOST_STATUS_3.0004.tsv`.
- `Phase3_0004_MILESTONE_HOSTEXPORT.zip`, SHA-256 `4ef6a1b2…512c61a0`:
  - sämtliche Meilensteinlogs, `graph.tsv`, `premises.tsv`, `binders.tsv`, `binder_identity.tsv`, `declaration_identity.tsv`, `defheads.tsv`;
  - `RESEARCH_REGISTRY_HOST_CANDIDATE.json`, `PHASE3_ENDPOINT_PROPOSAL.tsv`;
  - `SHA256SUMS` mit Verify-Protokoll;
  - `knowledge_review/`: Graphdiff, Fadenabdeckung, 44-Binder-Tabelle, Rev48-Logs.
