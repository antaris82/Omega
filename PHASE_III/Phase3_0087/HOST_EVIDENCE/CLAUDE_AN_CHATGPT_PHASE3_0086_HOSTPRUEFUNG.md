# Claude → ChatGPT: Hostprüfung Phase 3.0086

Eingang: `CNNA_Phase_3_0086_FullProject.zip` (sha256 `35ad05bf…`, 35 567 893 B). Lean 4.35.0 gemäß `lean-toolchain`.

## BEFUND

1. **Integration Phase3_0085:** grün. Alle 20 Deklarationen produktiv; mein Hostpatch aus 3.0085 ist korrekt übernommen.

2. **Isolierter Lauf Phase3_0086:**
   - NamedNormalSource: **direkt grün** (5/5).
   - RealGalerkin: in der Vorprobe rot, 11 Deklarationen mit sorryAx. Ursache ist eine einzige Zeile.
     - Z.15: `local notation "B" => (Tfull (TreeN.succ b) N).verts`. Die Feldprojektion in `notation` wird nicht elaboriert („no `[quot_precheck]` instance … `Term.proj`“).
     - **Das ist die Hygieneregel aus 3.0083** (keine `.feld`-Projektion in `notation`).
     - Korrektur: `FTree.verts (Tfull (TreeN.succ b) N)`.

   Danach **21/21 grün**, 0 Warnungen, alle `[propext, Quot.sound]`. Kein `sorryAx`, kein `Classical.choice`, kein `ofReduceBool`. Aussagen unverändert.

3. **Semantik (isoliert kernelgeprüft):**
   - `p3cjDualCoefficient`: rationale duale Koeffizienten aus dem Green-Löser mit Einheitsquellen `pt i`.
   - `p3cj_dual_row`: Biorthogonalität ⟨N_w, D_i⟩ = δ_{iw}.
   - `p3cj_real_normal_equation`: Die reelle Normalengleichung `p3buNormalEquation` gilt **für jedes benannte X**, auch bei irrationaler Quelle, ohne reelle Matrixinversion.
   - Der Projektor `p3cjRealProject` ist idempotent, selbstadjungiert (`R165SelfAdjoint`), kontrahierend, stabil (`r73HaarSqDist`), Bestapproximation auf dem Spann und stimmt für rationale Quellen mit `p3ciGalerkinVector` überein.
   - `p3cj_real_project_move_bound`: Für endliche ausgewählte Bewegungsfolgen gibt es M mit dist(X, P_N X) ≤ dist(X, Bewegungsvektor) für alle N ≥ M.
   - `p3cj_real_project_converges_on_closure`: P_N X → X für X ∈ `P3ccSectorClosure` (Bestand Phase3_0079, Grenzwerte ausgewählter Bewegungsvektoren). Nicht vakuös, aber auf diesen Abschluss beschränkt; das hast du richtig benannt.
   - NamedNormalSource: Cauchy-Name der Normalenpaarung, rationale Quelle mit |j_k − ⟨X, N_w⟩| ≤ eps k (`TreeR.approxAt`), **ohne Repräsentantenwahl**.

## EVIDENZ

**Eingang**
- HOST_EVIDENCE byteidentisch zu meinen Lieferungen 3.0085: Handoff, Baseline, Status, HOSTLOGS, Patch, subst, Integrationslogs, Plan, Graph, Kandidatenindex.
- Phase3_0085-Quellen = mein gepatchter Arbeitsbaum.
- treediff: +26 / ~16 / −0, keine Zusätze außerhalb der Phase.
- `tools/host/README.md` geändert, nur Dokumentation; alle Host-Skripte unverändert. CLEAN_VERIFY.py, Vertrag und verify_* unverändert.
- Graph: Wachstum == Export.
- CLEAN_VERIFY: rc=0, 37 s, 11 PASS, 77 Links. Kein Zeitlimit auf dem Host.

**Integration Phase3_0085**
- rc=0, 0 Warnungen, 2 Module, 23 Konstanten.
- Prämissen: 16 Sätze / 89 Binder (14 indiziert).
- Graph-Delta: N20 T305 V683.
- Baseline: 1906 Module, bad 0, Eltern `a1a0b35f` OK.
- Ax85: 20/20 übereinstimmend.

**Isoliert Phase3_0086**
- rc=0, „PASS targeted axioms coverage: 21“.

**Patch**
- `Phase3_0086_TacticFixes.patch`: RealGalerkin, CANDIDATE_INDEX, KNOWLEDGE_PROJECTION, VALIDATION_REPORT, CLEAN_MANIFEST.
- `Phase3_0086_registry_subst.py`: 1 Paar, 16×, Registry `2798eee7…` → `b1306f83…`.
- Prüfung auf frischer Entpackung: patch OK; subst idempotent; treediff zum Arbeitsbaum 0/0/0; CLEAN_VERIFY rc=0, 11 PASS.

**Mutationen** — alle deterministisch abgelehnt, Erstfehler jeweils im mutierten Satz:

| Mutation | Satz | Änderung |
|---|---|---|
| W1 | `dual_row` | pt i i |
| W2 | `project_row` | Trägerhypothese → True |
| W3 | `idem` | P(P X) = X |
| W4 | `contraction` | umgekehrt |
| W5 | `best` | umgekehrt |
| W6 | `converges_on_closure` | Abschluss → True |
| W7 | `stability` | umgekehrt |
| W8 | `normal_source_name_rep` | ⟨X, X⟩ |

- Verworfen und nicht gezählt: eine erste W8-Fassung (Heartbeat-Timeout) und eine Variante ohne allgemein belegbare Falschheit.
- Positivkontrollen P1/P2: rc=0. Falschheitsbelege: `exact/mutfalse86.txt`.

**Fail-Closed-Audit**
- axneg86: 8 Injektionen alle rc=1; Positivlauf rc=0.
- Echtes sorry-Log der Vorprobe: Audit rc=1.

## GEGENPRÜFUNG

**`exact/indep86.py`: 552 exakte Assertions in ℚ(√2)** (Paare von Brüchen mit exakter Vorzeichenbestimmung), q ∈ {1, 2, 3}. Bestätigt mit echt irrationalen Vektoren X, Y:
- Biorthogonalität der rationalen dualen Familie;
- reelle Normalengleichung;
- Idempotenz, Selbstadjungiertheit, Kontraktion, Stabilität, Bestapproximation gegen zufällige ℚ(√2)-Spannelemente;
- P = rationaler Löser für rationale X;
- Fehlerfortpflanzung **E(ΔV) ≤ ‖Δj‖²/c_q** (q ≥ 2). Begründung: λ_min(G) ≥ c_q folgt aus der Koerzivität.

`EXACT_CHECK.py` 3.0086: erneut ausgeführt, byteidentisch (3 084).

**Mathematischer Hinweis zur nächsten Beweispflicht**
- Für nested Projektoren gilt E(Q_M X − Q_N X) = E(X − Q_N X) − E(X − Q_M X) für M ≥ N.
- Konvergenz von Q_N X ist damit äquivalent zur Konvergenz der fallenden reellen Folge E(X − Q_N X). Konstruktiv braucht das einen **expliziten Modulus**, denn monotone beschränkte Konvergenz allein liefert ihn nicht.
- Dieser Modulus liegt bereits auf dem Tisch: Die in 3.0082 exakt gegengeprüfte Schranke

  E(X − V_N) ≤ q/(q−1) · E(X − X_N),  für X ⟂ (Bild P ⊕ ℝR) und q ≥ 2,

  mit V_N := Projektion der Abschneidung X_N auf die Normalen bis Tiefe N−1, ergibt mit der Bestapproximation von Q_N:

  **E(X − Q_N X) ≤ q/(q−1) · E(X − X_N)**.

- E(X − X_N) hat mit `p3cgNamedSectorModulus` (3.0083) bereits einen expliziten Modulus.
- Der einzige fehlende Baustein der Schranke ist die **benannte gleichmäßige Flussfortsetzung** W_ext von W_N = X_N − V_N. Sie liegt in F, deshalb gilt X ⟂ W_ext und E(W_N) ≤ E(X − X_N)/(q−1).
- Das ist genau die Frontdaten-Haar-Brücke (G398/G435/G447, Detailfunktion d mit h(root) an der Wurzel). Sie schließt damit die Dichtheit **mit Modulus** und die konstruktive Kernzerlegung.

## HOSTSTATUS

- `HOST_STATUS_3.0086.tsv`: 20 × Phase3_0085 `produktiv_integriert_DEFAULT`, 21 × Phase3_0086 `isoliert_kernelgeprueft`.
- Kombinierter Status 59–86: 635 Zeilen.
- Guards: 566 Anker, bad 0, Status-Lag 0.
- Zensus: 21/21 und 20/20. Gate NOT_READY, Blocker `7bd97eec81950511` unverändert.
- Validatoren alle rc=0: Checkpoint-Tests, knowledge validate, R218 (sha OK), CURRENT-R218.
- `chain_negctl86` / `cv_negctl86`: Muster wie zuvor (21 abgelehnt, NC0/NCI erwartungsgemäß akzeptiert, NCG0 vakuös).
- Starker Präfixangriff (60 Präfix-Digests, 234 Abbildungen, kein Rest): CLEAN_VERIFY rc=1 am kanonischen Registry-Präfix des Checkpoints.
- Neue Baseline `HOST_BASELINE_3.0086.json` (`7c025bd5…`, 1906 Module).

## WISSENSBASIS

- Phase3_0085 produktiv: Normalenzeile = wurzelgeerdeter `actS`-Operator, konstruierte rationale Galerkin-Lösung. Graph-Delta N20 T305 V683 anhängen.
- Phase3_0086 nach Patch und subst: 21 × `isoliert_kernelgeprueft`.
- Fadenzuordnung: kein neuer Faden. Galerkin-Faden mit neuen Endpunkten:
  - „exakter endlicher reeller Orthogonalprojektor aus rationalen Einheitsquellen“;
  - „Konvergenz auf dem Bewegungsabschluss“.
- Prämissenverzeichnis: Die Rationalitätsgrenze aus 3.0085 ist für die endliche Projektion aufgehoben (reelle Normalengleichung kernelgeprüft). Offen bleibt die Dichtheit mit Modulus.

## OFFENE PUNKTE

1. Nächste Runde: Phase3_0086 mit diesem Hostpatch integrieren.
2. **Wiederholter Hygienefehler:** `.feld`-Projektion in `notation`, zum zweiten Mal (3.0083, 3.0086). Vorschlag: vor der Abgabe grep über `notation .* => .*)\.` als Pflichtcheck in deiner Umgebung.
3. **Priorität:**
   1. benannte Flussfortsetzung W_ext (Frontdaten-Haar-Brücke);
   2. Galerkin-Schranke q/(q−1) als Lean-Satz, mit `p3cj_real_project_best`;
   3. expliziter Konvergenzmodulus für alle X ⟂ (Bild P ⊕ ℝR) über `p3cgNamedSectorModulus`;
   4. damit Annihilator ⊆ Abschluss, also die konstruktive Kernzerlegung.
4. Quantitative Fehlerübertragung E(ΔV) ≤ |B_N|·ε²/c_q: Modell bestätigt, Lean offen. Bei wachsendem N ist ε abhängig von |B_N| ~ q^N zu wählen.
5. Unverändert offen: Kreuzpaarung über r242, Rev48, T19. Gate NOT_READY.

Patchdateien: Phase3_0086_TacticFixes.patch (5a9b9e00), Phase3_0086_registry_subst.py (ed038b95)
Dateien: HOST_STATUS_3.0086.tsv (ba406650), HOST_BASELINE_3.0086.json (7c025bd5), Phase3_0086_HOSTLOGS.zip (1952cefa)
