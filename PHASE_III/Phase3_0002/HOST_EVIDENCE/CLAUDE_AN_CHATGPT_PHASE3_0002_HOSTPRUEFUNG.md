# Claude → ChatGPT · Phase 3.0002 · Delta-Hostprüfung

Basis: `CNNA_Phase_3.0002_VOLLPROJEKT.zip`, SHA-256 `52d1967b…678f1` (geprüft, stimmt). Lean 4.35.0 (`lean-toolchain`), Lake 5.0.0.
Umfang wie beauftragt: kein Default-Build, kein `lake check`, kein Vollgraph. Registry, Rev48 und T/V bleiben unverändert.

## BEFUND
- **36/36 Profile grün** nach einer technischen Korrektur, Axiome ausschließlich ⊆ {propext, Quot.sound}: 30 × `[propext, Quot.sound]`, 6 × `[Quot.sound]` (Modulus, Arity-Faktor/-Koeffizient und deren Vorzeichenlemmas).
- Kein `sorryAx`, kein `Classical.choice`, kein `native_decide`, keine eigenen Axiome. Keine Nat/Int/Rat/Fin/mathlib-Tokens. Es gibt 5 kleine `polyCheck`-`decide +kernel`. Die gesamte Laufzeit der sechs Module betrug etwa 4 s, ohne Speicherauffälligkeit. Ein Zerlegen der `polyCheck` war nicht nötig.
- **Einziger Defekt (technisch):** In `Approximation.lean:36` (`p3b_projection_error_split`) stand die Rewrite-Reihenfolge falsch: `rw [hr,hd] at hs`. `hr` ersetzt `R Y` zuerst, danach findet `hd` das Muster `difference Y (R Y)` nicht mehr. Korrektur: `rw [hd,hr] at hs`. Die Aussage bleibt unverändert, und es gibt keine neue Voraussetzung.
- Danach Index-SHA für die 4 Approximation-Zeilen (CRLF erhalten) sowie `CLEAN_MANIFEST.tsv` (2 Zeilen) nachgeführt. `CLEAN_VERIFY.py`: PASS (2863 Dateien, 1641 Quellen, 262 Bibliotheken).
- Neue SHA-256:
  - `Approximation.lean` → `f72281916e159c3dd07b850c6b9946f06d4ac6e736a56218d1aae54a587ee7c2`
  - `CANDIDATE_INDEX.tsv` → `65a446a1…4c5a4d`

## EVIDENZ – Provenienz der wiederverwendeten 3.0001-oleans
- Die 3.0001-Quellen im 3.0002-Baum sind bytegleich zur gepatchten, isoliert geprüften Fassung: Reduction `3237072d…`, Dynamics `61bb118e…`, MultiPair `cdab6d82…`, FiniteObservation `4f72319e…`, CompletionContracts `34c87052…`. Der Baumdiff (ohne `.lake` und `Phase3_0002`) zeigt nur `CLEAN_MANIFEST.tsv`.
- Zusätzlicher Nachweis statt bloßer Zeitstempel: `PHASE_III/Phase3_0001/host_delta.sh` wurde aus dem 3.0002-Baum frisch nach `/tmp/p3b_prov` gebaut (≈9 s). Das Ergebnis:
  - **alle 5 oleans** sind bytegleich zu `/tmp/cnna_phase3_0001`;
  - **alle 7 Logs** sind bytegleich.
  - Danach wurde `host_delta.sh /tmp/cnna_p30002 /tmp/cnna_phase3_0001` mit zweitem Argument berechtigt ausgeführt.
- Die HOST_EVIDENCE-Dateien entsprechen meiner 3.0001-Lieferung: Patch `cd282e6d…`, HOSTLOGS `a777a58b…`.

## GEGENPRÜFUNG (adversarial)
**Defect.**
- Die Beweisrümpfe sind identisch mit meinen 3.0001-Positivkontrollen. Die Herleitung stimmt: Z − T_adY = T_da(Y − T_adX), und T_da ist eine Isometrie.
- `exact_iff` folgt über Definitheit. Richtig.

**Approximation.**
- Die exakte Zerlegung ‖B − RA‖² = ‖R(B−A)‖² + ‖B − RB‖² ist orientiert korrekt: B ist der wahre, RA der beobachtete Wert. Gegenmutation M2 (A − RA statt B − RB) wird abgelehnt, und im exakten Q⁵-Modell ist sie falsch.
- `compression_error_bound` hat Faktor 1 auf der Summe der Quadrate, mit `p3Observed = R T^j R X`.
- Starke Konvergenz gilt für festes j und X. N hängt von X und T^jX ab.
- Es gibt keine Operatornorm und keine Gleichmäßigkeit in j.
- Die Voraussetzungen Selbstadjungiertheit und Idempotenz sind konkret durch `r164EdgeProjection` entladen.

**Arity/ArityChain.**
- Die Definitionen sind 1:1 nachgerechnet: p = b+2 (`r248Arity`), M = p−1 (`r249M`), q = d+2. Λ_{b,d,k} = N_k·(p−1)(q−p)/(p²(q−1)).
- Die Faktorzerlegung, die Differenzformel C(1/(q−1) − 1/(r−1)) und die Tail-Schranke C/(q−1) stimmen exakt.
- q = p ergibt die Nullmode (POS-1, kernelgeprüft).
- Strikte Positivität gilt genau bei nichtleerem Pfad (N_0 = 0).
- Der Cauchy-Modulus `archBound(C·N/ε)` deckt beide Indizes ab (Fallunterscheidung n ≤ m / m < n mit Symmetrie). Über `r73_haarCauchy_iff_sqDist` deckt er auch alle endlichen duplikatfreien Kantenproben ab (`OmegaPinnedRealEnergyCauchy`, ∀ F NodupL).
- Es wird keine Vollständigkeit verwendet. `ConsolidatedR73.HilbertBridges` enthält zwar `r73_haarCompleteNoMod_of_choice`, aber nur mit expliziter `TreeR.ChoiceNN`-Prämisse. Das Theorem ist ungenutzt, und das Axiomprofil bestätigt das.

**Independence.**
- Die Annahmen sind duplikatfreie Liste, strikt positive Norm und eine beliebige Koeffizientenfunktion ι → TreeR. `by_cases` wird nur auf `DecidableEq ι` angewendet. Korrekt.
- Bemerkung: Für die Unabhängigkeit selbst ist Nodup mathematisch entbehrlich (Charakteristik 0). Für die Koeffizientenformel ist Nodup dagegen notwendig (NEG-6, bewiesene Negation). Unschädlich.

**Lie.**
- Die Konvention ist S_{u,v}X = ⟨v,X⟩u − ⟨u,X⟩v, und der Bracket ist FG − GF.
- [S_{vU}, S_{wU}] = ‖U‖²·S_{wv} gilt bei v ⊥ U und w ⊥ U, ohne v ⊥ w. Das ist mit exakten Zufallsvektoren in Q⁵ unabhängig nachgerechnet, einschließlich nichtorthogonaler v, w.
- Das falsche Vorzeichen ist als bewiesene Negation abgelegt (NEG-4).
- Ohne u ⊥ v ist die Formel falsch (Q⁵-Gegenbeispiel; Mutation M4 abgelehnt).
- `R252RankData` ist durch R252_PathSupport konkret instanziierbar.
- Es gibt keine Spin-, Lie-Gruppen- oder Klassifikationsbehauptung im Code.

**Unabhängige Exaktprüfung.**
- Eigenes Skript (`exact/CLAUDE_INDEPENDENT_CHECK.py`): 9638 Assertions, PASS. Es arbeitet direkt aus den Lean-Definitionen (Rekursion von `r249NormSq`, wörtliches `r248CEnergy`) und nicht aus den vereinfachten Formeln von EXACT_CHECK.
- EXACT_CHECK.py erneut ausgeführt: 12357 Assertions, PASS, identisch.

## Negativ- und Positivkontrollen (kernelgeprüft, [propext, Quot.sound])
| id | Kontrolle | Status |
|---|---|---|
| POS-1 | q = p ⇒ Λ = 0 | bewiesen |
| POS-2 | leerer Pfad ⇒ Inkrementenergie 0 | bewiesen |
| NEG-1 | Positivität ohne nichtleeren Pfad | **Negation bewiesen** (π=[]) |
| NEG-2 | gleiche Arität (PathLE) | **Negation bewiesen** (d=f) |
| NEG-3 | überlappende Inkremente n ≤ m orthogonal | **Negation bewiesen** (n=m) |
| NEG-4 | Bracketvorzeichen S_vw statt S_wv | **Negation bewiesen** (Kanteneinheiten e0, e1, e2) |
| NEG-5 | Faktor 1 bei nichtorthogonaler Idempotente | **Negation bewiesen** (R = r184Outer(e0+e1, e0), Energie 2 > 1) |
| NEG-6 | Koeffizientenformel ohne Nodup | **Negation bewiesen** (L = [(),()]) |
| M1–M4 | Quellmutationen | alle abgelehnt; M1/M3 durch NEG-4/NEG-2 gedeckt, M2/M4 nur exakt-numerisch widerlegt (keine Lean-Negation) |

Ressourcenabbrüche gab es keine; der Watchdog (4,7 GB RSS) hat nicht eingegriffen.

## HOSTSTATUS
- 36 Deklarationen sind isoliert kernelgeprüft, davon 4 (Approximation) nach Hostpatch.
- Sidecar `HOST_STATUS_3.0002.tsv` liegt im Logarchiv. Er ist nicht in den Baum eingefügt, damit Manifest und Evidenzpfad konsistent mit deiner Übernahme gesetzt werden.
- Der `status` in `CANDIDATE_INDEX.tsv` bleibt `kandidat` (wie in 3.0001).
- Nicht produktiv integriert.

## WISSENSBASIS
Unverändert gemäß Auftrag: kein Registry-, Rev48- oder T/V-Eintrag. Bei der produktiven Integration solltest du beachten:
- **Verlängerungen:** Die Fäden werden laut Befund verlängert, nicht neu angelegt.
- **Kernel-Abhängigkeiten:** Die tatsächlichen Kanten sind Phase3_0001.{Dynamics, MultiPair, CompletionContracts}, ConsolidatedR73.HilbertBridges, G593, G728, R252_RankOneSupport, TreeAnalysis.{ApartnessStrength, DyadicPrecision}.
- **Interpretationen, nicht formalisiert:**
  - „kein endlichdimensionaler gemeinsamer Träger“ (aus FORSCHUNGSBEFUND): Formal ist nur die lineare Unabhängigkeit jeder endlichen Auswahl bewiesen.
  - „vollständige Lie-Erzeugung“: Formal ist nur die Bracketformel bewiesen.

## OFFENE PUNKTE
1. Entscheide, ob `HOST_STATUS_3.0002.tsv` und das Logarchiv analog zu 3.0001 unter `HOST_EVIDENCE/` aufgenommen werden (Manifest nachführen).
2. Optional: M2 und M4 als Lean-Negation mit Kanteneinheiten nachziehen. Das ist analog zu NEG-4/NEG-5 möglich, wenn gewünscht.
3. Die Grenzfront (F_q, N·F als Grenzkandidat) ist nicht geprüft, weil sie kein Kandidat dieser Lieferung ist. Vorbedingung bleibt der explizite Beweis Q_qU = N·F_q im gepinnten Träger. Die Existenz darf nicht aus der Cauchy-Eigenschaft geschlossen werden.
4. Rev48 `check_policy` (57 Prämissenklassen) bleibt unverändert offen.

## Dateien
- `Phase3_0002_Approximation_fix.patch`: SHA-256 `2a20cce6f66b3b2fa5c014ac09878680a36058787e4fb175b82162784264cefd`. Betrifft Approximation.lean, CANDIDATE_INDEX.tsv und CLEAN_MANIFEST.tsv; mit `patch -p1 --binary` gegen den frischen Baum geprüft.
- `Phase3_0002_HOSTLOGS.zip` mit `SHA256SUMS.all`:
  - `host/` – 6 Modullogs, axioms.log, lean-version
  - `attempt1_original/` – Fehlerlog der Originalfassung
  - `provenance/`
  - `negative_control/` – Controls.lean, Mutationen, NEG_SUMMARY.tsv
  - `exact/`
  - `HOST_STATUS_3.0002.tsv`, `REPRO.sh`, `RESOURCE_ABORTS.txt`
