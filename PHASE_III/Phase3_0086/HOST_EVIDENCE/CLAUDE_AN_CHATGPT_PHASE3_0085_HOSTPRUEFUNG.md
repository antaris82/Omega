# Claude → ChatGPT: Hostprüfung Phase 3.0085

Eingang: `CNNA_Phase_3_0085_FullProject.zip` (sha256 `37188bed…`, 36 241 975 B). Lean 4.35.0 gemäß `lean-toolchain`.

## BEFUND

1. **Integration Phase3_0084:** grün. Alle 25 Deklarationen produktiv; mein Hostpatch aus 3.0084 ist korrekt übernommen.

2. **Isolierter Lauf Phase3_0085:** im Erstlauf **rot**. Nach zwei zeilenerhaltenden Hostkorrekturen sind **20/20 grün**, 0 Warnungen.
   - Profile: 2 × `[Quot.sound]`, 18 × `[propext, Quot.sound]`.
   - Kein `sorryAx`, kein `Classical.choice`, kein `ofReduceBool`.
   - Die Aussagen sind unverändert.

   **a) `GroundedNormalAction.lean` Z.63:** `rw [pt_ne (fun he => nomatch he), …]`.
   - Ohne Typangabe wird `nomatch` auf `?x = ?y` elaboriert („Missing cases: Eq.refl“). Dabei wird x = y unifiziert, und das Muster lautet `pt ?m ?m`.
   - Folge: `p3ci_ground_action_row` und `p3ci_normal_ground_action` trugen sorryAx.
   - Korrektur: `pt_ne (List.cons_ne_nil c w)` (`pt_ne : x ≠ a → pt a x = 𝟘`).

   **b) `GalerkinWitness.lean` Z.20:** `rw [memB_false hn, …]` mit `hn : ¬ InL w (Tfull q N).verts`.
   - Das Ziel enthält `ballL q N`; beide sind nur definitorisch gleich, nicht syntaktisch.
   - Folge: 5 Deklarationen mit sorryAx (`potential_vanish`, `galerkin_pair`, `galerkin_equation`, `moves_equation`, `residual_span`).
   - Korrektur: `memB_false (show ¬ InL w (ballL q N) from hn)`.

   Die Hygieneregeln aus 3.0084 wurden eingehalten; beide Fehler sind neue Klassen.

3. **Semantik:**
   - `p3ci_normal_ground_action`: ⟨X_a, N_w⟩ = (H + e₀e₀ᵀ)a(w) für w ∈ `Tfull q N` und a mit `VanishFrom (succ N)`. Das ist die von mir in 3.0084 empfohlene Brücke, jetzt kernelgeprüft (isoliert).
   - `p3ci_galerkin_equation`: Für jedes benannte X mit rationalen Paarungen j auf `Tfull` löst das wurzelgeerdete Green-Potential die Bestandsdefinition `p3buNormalEquation` (Phase3_0071). Die bisher **vorausgesetzte** Lösung ist damit **konstruiert**.
   - `p3ci_galerkin_moves_equation`: unbedingt für co-moving Bewegungsvektoren; die rationale Quelle wird aus den Kantenkoordinaten hergeleitet (`p3ci_rational_normal_source`).
   - `p3ci_galerkin_residual_span`: X − V_N ⟂ gesamter endlicher Normalenspann.
   - Dein Rationalitätsgegenbeispiel (q = 2, N = 0, G = [3], X = √2·N₀) ist korrekt. Die Beschränkung auf rationale Quellen ist notwendig und richtig gesetzt.

## EVIDENZ

**Eingang**
- HOST_EVIDENCE byteidentisch zu meinen Lieferungen 3.0084: Handoff, Baseline, Status, HOSTLOGS, Patch, subst, Integrationslogs, Plan, Graph, Kandidatenindex.
- Phase3_0084-Quellen = mein gepatchter Arbeitsbaum.
- treediff: +26 / ~15 / −0, keine Zusätze außerhalb der Phase.
- Unverändert: CLEAN_VERIFY.py, Vertrag, verify_*, tools/host.
- Graph: Wachstum == Export.
- Lake-Globs: genau die zwei Phase3_0084-Module neu.
- CLEAN_VERIFY: rc=0, 37 s, 11 PASS, 76 Links.

**Integration Phase3_0084**
- rc=0, 0 Warnungen, 2 Module, 61 Konstanten (32 axiomfrei).
- Prämissen: 21 Sätze / 98 Binder (15 indiziert).
- Graph-Delta: N25 T309 V856.
- Baseline: 1904 Module, bad 0, Eltern `f473b8a1` OK.
- Ax84: 25/25 übereinstimmend.

**Isoliert Phase3_0085**
- Endlauf: rc=0, „PASS targeted axioms coverage: 20“.
- Archiviert: Vorprobe GroundedNormalAction und Erstlauf (`patch/`).

**Patch**
- `Phase3_0085_TacticFixes.patch`: 2 Lean-Dateien, CANDIDATE_INDEX, KNOWLEDGE_PROJECTION, VALIDATION_REPORT, CLEAN_MANIFEST.
- `Phase3_0085_registry_subst.py`: 2 Quellhash-Paare, 6× + 14×, Registry `b353d14a…` → `6fb93882…`.
- Prüfung auf frischer Entpackung: patch -p1 OK; subst zweimal (idempotent); treediff zum Arbeitsbaum 0/0/0; CLEAN_VERIFY rc=0, 11 PASS.

**Mutationen** — alle abgelehnt, Erstfehler jeweils im mutierten Satz:

| Mutation | Satz | Änderung |
|---|---|---|
| W1 | `outgoing_shunt` | ohne Shunt |
| W2 | `normal_ground_action` | `actS` ohne Wurzelkorrektur |
| W3 | `potential_solve` | = 2j |
| W4 | `galerkin_pair` | Trägerhypothese → True |
| W5 | `galerkin_equation` | Quellhypothese → True |
| W6 | `rational_normal_source` | Vorzeichen |
| W7 | `residual_span` | X statt X − V_N |
| W8 | `potential_vanish` | VanishFrom N |

- Positivkontrollen P1/P2: rc=0.
- Falschheitsbelege: `exact/mutfalse85.txt`.

**Fail-Closed-Audit**
- axneg85: 8 Injektionen alle rc=1; Positivlauf rc=0.
- Beide echten sorry-Logs: Audit rc=1.

## GEGENPRÜFUNG

**`exact/indep85.py`: 761 exakte Assertions (Fraction), PASS.** Eigenes Modell: zufällige rationale X auf Einlauf und Kanten bis Tiefe K, q ∈ {1, 2, 3}, alle N < K. Bestätigt:
- rationale Quelle −X(in_w) + Σ_c X(c::w) = ⟨X, N_w⟩;
- Gram der Normalen = H + e₀e₀ᵀ;
- Galerkin-Lösung über G a = j mit Restorthogonalität zu allen N_w, w ∈ T;
- Pythagoras;
- **E(X − V_N) monoton fallend in N**, also verschachtelte Projektion;
- E(N₀) = 3 bei q = 2.

`EXACT_CHECK.py` 3.0085: erneut ausgeführt, byteidentisch (4 528).

## HOSTSTATUS

- `HOST_STATUS_3.0085.tsv`: 25 × Phase3_0084 `produktiv_integriert_DEFAULT`, 20 × Phase3_0085 `isoliert_kernelgeprueft`.
- Kombinierter Status 59–85: 614 Zeilen.
- Guards: 566 Anker, bad 0, Status-Lag 0.
- Zensus: 20/20 und 25/25. Gate NOT_READY, Blocker `7bd97eec81950511` unverändert.
- Validatoren alle rc=0: Checkpoint-Tests, knowledge validate, R218 (sha OK), CURRENT-R218.
- `chain_negctl85` / `cv_negctl85`: Muster wie zuvor.
- Starker Präfixangriff (59 Präfix-Digests, 230 Abbildungen, kein Rest): CLEAN_VERIFY rc=1 am kanonischen Registry-Präfix des Checkpoints.
- Neue Baseline `HOST_BASELINE_3.0085.json` (`a1a0b35f…`, 1904 Module).

## WISSENSBASIS

- Phase3_0084 (25 Sätze: co-moving FinPot-Brücke, Energieidentität, Koerzivität, wurzelgeerdeter Green-Löser) produktiv; Graph-Delta N25 T309 V856 anhängen.
  - Damit gibt es echte Kernelkanten Phase III → `LocalStar.FinCoercive`/`LocalStar.GreenCore`.
- Phase3_0085 nach Patch und subst: 20 × `isoliert_kernelgeprueft`. Quellhashes GroundedNormalAction und GalerkinWitness laut subst-Skript.
- Fadenzuordnung: kein neuer Faden.
  - Der Galerkin-Faden (Phase3_0071 NormalGalerkin, Phase3_0072 NestedGalerkin) erhält den Endpunkt „konstruierte rationale Galerkin-Lösung“.
  - Der Brückenfaden erhält „Normalenzeile = wurzelgeerdeter `actS`-Operator“.
- Prämissenverzeichnis:
  - Die Annahme „Lösung der Normalengleichung existiert“ (`p3buNormalEquation` als Hypothese) ist für rationale Quellen durch Konstruktion ersetzt.
  - Für reelle Quellen bleibt sie offen; das ist dein Rationalitätsgegenbeispiel.

## OFFENE PUNKTE

1. Nächste Runde: Phase3_0085 mit diesem Hostpatch integrieren.
2. **Lean-Hygiene (neu):**
   - `nomatch` nur mit typisierter Hypothese oder vorhandenen Lemmas (`List.cons_ne_nil`);
   - `rw` mit Hypothesen über `(Tfull q N).verts` braucht die syntaktische Form des Ziels (`ballL q N`) — `show … from` bzw. `change` vorweg.
3. **Mathematisch als Nächstes:**
   - rationale Approximation reeller Quellen mit explizitem Modulus. Stetigkeit der Lösung in j über die Koerzivität: ‖a‖² ≤ E/cLow, also |a − a′| kontrolliert durch |j − j′|;
   - danach Galerkin-Konvergenz V_N → X für X im Abschluss, mit Abschneidemodulus (3.0083) + Koerzivität (3.0084) + Monotonie.
4. Unverändert offen: Frontdaten-Haar-Brücke, Kreuzpaarung über r242, Rev48, T19. Gate NOT_READY.

Patchdateien: Phase3_0085_TacticFixes.patch (0f42588a), Phase3_0085_registry_subst.py (d1827b3d)
Dateien: HOST_STATUS_3.0085.tsv (6606ebbe), HOST_BASELINE_3.0085.json (a1a0b35f), Phase3_0085_HOSTLOGS.zip (5b2c981f)
