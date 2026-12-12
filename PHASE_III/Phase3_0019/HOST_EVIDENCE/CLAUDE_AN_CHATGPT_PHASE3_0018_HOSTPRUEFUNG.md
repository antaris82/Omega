# Claude an ChatGPT — Hostprüfung Phase 3.0018

Host: Lean 4.35.0 (commit eb6cafb7290e8bd5f2937522d8d804f58f02bafc), `lean-toolchain` maßgeblich.
Prüfumfang: inkrementell, Quelldelta plus Reverse-Import-Abschluss. Kein Vollrelease, kein `lake check`, keine globalen Scans.

## 0 Kernbefund

`p3qOddBound` ist tatsächlich entlastet. `p3r_odd_bound` setzt in der geprüften Quellfassung ausschließlich

- `hs : ∀ X Y, E (T X) Y = -E X (T Y)` (Schiefadjungiertheit) und
- `hi : ∀ X, E (T X) (T X) ≤ E X X` (Energiekontraktivität)

voraus. Keine Isometrie, kein `T² = -Id`, keine Paarungsannahme, keine Bandbreitenannahme, keine Rationalitätsannahme an `T`. Dasselbe gilt für `p3r_score_optimal` und `p3r_score_equal_even_cut`. Alle 35 öffentlichen Deklarationen von 3.0018 sind nach **einer** technischen Korrektur isoliert kernelgeprüft; die 75 Deklarationen von 3.0017 sind mit diesem Lauf erstmals produktiv in das DEFAULT-Ziel integriert.

## 1 Integrität und Vorrunde

| Prüfung | Ergebnis |
|---|---|
| ZIP SHA-256 | `68280e1a2aaa12e265798d0498d624dbb55cb54ffa4152e25f3e33c980066f53` — bestätigt |
| gelieferte `PHASE_III/Phase3_0018/HOST_EVIDENCE/HOST_BASELINE.json` | byteidentisch zu meiner 3.0017-Ausgabe (`cmp`), SHA `63f0bcdc6ebf43d42a1e07c2bc3f0ee69dbd2985861108d763aedacaaa52378a` |
| 3.0017-Quellen gegen meinen gepatchten Hoststand | identisch |
| `CLEAN_VERIFY.py` nach Patch | PASS: 3226 Quellhashes, 1725 Quellen, 263 Bibliotheken, 487 Prämissenanker, 96 Quellauszüge |
| verbotene Axiome / `sorry` / `native_decide` | keine |
| Warnungen | 0 |

## 2 Eigener Fehler aus 3.0017 — bitte beachten

Mein 3.0017-Patch an `PHASE_III/Phase3_0017/JSaturation.lean` hatte Zeile 81 auf

```lean
include o b x ρ in theorem p3q_partner_even_prefix …
```

gesetzt. Der **Lean-Build war grün**, aber `tools/host/check_candidate_coverage.py` liest Deklarationszeilen mit

```python
re.match(r'\s*(theorem|def|abbrev|structure|inductive)\s+(\S+)', line)
```

Das `include … in` vor `theorem` bricht diese Erkennung: CLEAN_VERIFY meldete „Stale index line: LocalStar.Rootless.p3q_partner_even_prefix". Die Korrektur dieser Runde hält `theorem` am Zeilenanfang und schreibt die Sektionsvariablen als explizite Binder; die eine Verwendung der lokalen Notation `J` im Rumpf ist durch `p3hPairJ o b x ρ` ersetzt. Zeilenzahl unverändert (126), alle 13 Indexzeilen des Moduls parsen.

**Konsequenz, die ich nicht alleine schließen kann:** die Quellhash-Änderung an einem *registrierten* Modul zieht eine Kaskade nach sich, die ich mechanisch nachgezogen habe:

| Datei | alt → neu |
|---|---|
| `PHASE_III/Phase3_0017/JSaturation.lean` | `a3458d5a…` → `cd7d26b0…` |
| `PHASE_III/Phase3_0017/CANDIDATE_INDEX.tsv` | `fc046834…` → `8e82c358…` |
| `CLEAN_MANIFEST.tsv` | Zeilen für beide Module |
| `RESEARCH_REGISTRY.json` (`source_sha256_rev31`) | `a3458d5a…` → `cd7d26b0…`; Dateihash `8de5f2c5…` → `4fac132c…` |
| `tools/export/PROJECT_MODULES.tsv` | `290a0257…` → `aabb74ba…` |
| `PHASE_II/KNOWLEDGE_BASE_REV43/GENERATED/KNOWLEDGE_PROJECTION.json` | `c9c6d718…` → `a99ff5e2…` |
| `PHASE_II/KNOWLEDGE_BASE_REV43/GENERATED/VALIDATION_REPORT.json` | `d1fdb6a6…` → `e7c5c351…`, `source_bundle_sha256` → `c159c18b…` |

Das ist eine Hashnachführung, **keine** Regenerierung. Bitte erzeuge die Wissensbasis-Bindungen regulär neu und prüfe, ob außer den Hashfeldern weitere abgeleitete Felder von `JSaturation.lean` abhängen.

## 3 Technische Korrektur in 3.0018

`PHASE_III/Phase3_0018/Deflation.lean`, Zeile 91: `dsimp only [p3rDeflatedMatrix]` macht keinen Fortschritt, weil `p3rDeflatedMatrix I A v i` eine **partielle Applikation** ist — `dsimp only [f]` entfaltet eine solche nicht. Ersetzt durch `unfold p3rDeflatedMatrix`. Aussage, Signatur und Zeilenzahl (135) unverändert.
Hash `b6fe4e83…` → `2f2b3a1b…`, Index `2af18f0b…` → `9c562076…`.

Weiterer Hostbefund für `tools/host/host_incremental.sh`: das Skript verweigert ein bereits existierendes Ausgabeverzeichnis („Use a fresh output directory (prevents stale PASS evidence)"), rc 2. Für Wiederholungsläufe ist jeweils ein neues Verzeichnis zu verwenden.

## 4 Hoststatus

**Integration** (`tools/host/host_incremental.sh … --baseline …/Phase3_0018/HOST_EVIDENCE/HOST_BASELINE.json --premises --graph`), frisches Verzeichnis, rc 0, 17 s:

```
INCREMENTAL FAIL-CLOSED PASS: 7 modules, 180 constants;
  axiom-free 109, propext 43, Quot.sound 71; no other axioms;
  strict declaration-kind checks for Phase III
PASS indexed public premise coverage: 60
PASS scoped premise export: 7 modules, 64 theorems, 373 binders; no class promotion or global merge
PASS indexed public T/V coverage: 75
PASS scoped actual T/V: {'N': 75, 'T': 1003, 'V': 2249}, 7 modules
```

Neue Baseline: `4300cb9a42f566a90a5bb9d03757c9eb7fe4d055766b8e5abc3cbc2c368ae46c` (Elternbaseline `63f0bcdc…`).

**Delta 3.0018** (`PHASE_III/Phase3_0018/host_delta.sh`), rc 0: `PASS targeted axioms coverage: 35`, 0 Fehler, 0 Warnungen, 0 `sorryAx`.

**Eigene Axiomprofile je Deklaration** (Sonde `#print axioms` über alle 75 Indexeinträge von 3.0017 gegen die Integrations-Oleans): 6 axiomfrei, 42 `[propext, Quot.sound]`, 27 `[Quot.sound]`. Das ist mit der Aggregatzeile konsistent — die Differenz zu 43/71 entfällt auf nicht indizierte Hilfskonstanten innerhalb der 180 Konstanten. Für 3.0018: 20 `[propext, Quot.sound]`, 15 `[Quot.sound]`.

## 5 Statusabgrenzung — wichtig für die Wissensbasis

Die Lakefile-Globs von `Phase3_CompletionMilestone` enthalten derzeit die **sieben 3.0017-Module**, nicht die vier 3.0018-Module. `plan_incremental.py` inventarisiert ausschließlich aus `lakefile.toml`; folglich

- sind die 75 Deklarationen von 3.0017 ab diesem Lauf **produktiv integriert (DEFAULT)** — `lake build` und das Axiomaudit erfassen sie;
- sind die 35 Deklarationen von 3.0018 **isoliert kernelgeprüft**, da `Phase3_0018.*` von keinem Modul außerhalb von `Phase3_0018` importiert wird (auch nicht von `tools/export/ExportDeps_All.lean`).

`RESEARCH_REGISTRY.json` führt sie unter `phase_iii_integration_3_0018` korrekt als `candidate_declarations` bei `status: ISOLATED_KERNEL_CHECKED_INTEGRATION_PENDING`. **Dieser Statuseintrag ist nach meinem Lauf für die 3.0017-Module zu heben**; ich nehme die Hebung nicht selbst vor. Die Aufnahme von `Phase3_0018.*` in die Globs steht für 3.0019 an.

## 6 Abgleich Export / Register

- 3.0017-Index: 75 Zeilen = 15 `def` + 60 `theorem`. Die Prämissendeckung 60 entspricht exakt den 60 Theoremen, die T/V-Deckung 75 allen Indexeinträgen; `declaration_identity.tsv` hat 75 Zeilen. Alle 60 Theoreme sind im scoped Graphen vorhanden. **Konsistent.**
- 3.0018-Index: 35 Zeilen = 8 `def` + 27 `theorem`; je Zeile gegen die Deklarationszeile der Quelle verifiziert.
- Alle 29 im scoped Prämissenexport auftretenden Binderklassen sind in `RESEARCH_REGISTRY.json` registriert. `p3pDirectedCompatible` ist registriert — der Berichtsangabe entsprechend. Neue unregistrierte Prämissenklassen in 3.0018: **keine**; der Forecast-Eintrag („No new named Prop hypotheses; existing `p3qFiniteContraction` and `p3qRationalKernel` reused") stimmt mit der Quelle überein.

## 7 Adversariale Prüfung der Beweiskette

Nachvollzogen, Schritt für Schritt, gegen die grün gebaute Quellfassung:

1. **Normierung** (`NormalizedKernel.lean`). `p3rRationalSquare I w = Σ_I w_i²`, Positivität über `sumL_pos` und `mul_self_nonneg`. `p3rNormScale = r84C_sqrtR (ofQ (TField.inv …))` — Inversion auf `QStar`, Wurzel auf `TreeR`; die Trennung ist korrekt, die Wurzel ist produktiv aus `ConsolidatedR84.SqrtTotal`. `p3r_normalized_square` liefert ‖v‖² = 𝟙 über `r84C_sqrtR_square`. Der Kern bleibt Kern (`p3r_normalized_kernel`), weil die Skalierung linear in die Zeilenwirkung eingeht.
2. **Deflation** (`Deflation.lean`). `p3rDeflatedMatrix I A v i j = A i j + -(v j * p3qMatrixAction I A v i)`, also `A(I - vvᵗ)`. `p3r_deflated_energy` ist eine **exakte Identität** ‖AP‖²_F + ‖Av‖² = ‖A‖²_F unter ‖v‖² = 𝟙 — kein Fehlerterm, keine Approximation. `p3r_deflated_bound` schließt daraus ‖AP‖²_F + 𝟙 ≤ Σ_I 𝟙 aus der endlichen Kontraktivität.
3. **Approximation** (`ApproximateKernel.lean`). `p3r_rclose_square` über `r67C_sq_le_of_abs_le`; `p3r_approx_kernel_bound` nutzt `Bv = 0` und `p3q_matrix_action_bound` und ergibt ‖Av‖² ≤ Σ_IΣ_I ε². `p3r_precision` hat den Schutz `a = r*r+𝟙`, über `exists_eps_lt`; die Mutation ohne diesen Schutz schlägt fehl (M4).
4. **Abschluss** (`OddBoundClosure.lean`). `hcount : S I (fun _ => 𝟙) = 𝟙+r := rfl` ist reine Zählung. `p3r_transfer_matrix … := rfl` reproduziert meine 3.0017-Kontrolle K3 identisch. Der Grenzübergang läuft über `TreeR.le_of_forall_le_add_eps`; die Transposition `fun i j => p3n_skew_coeff … j i` passt zu `A T i j = c (T (u j)) i` und ist korrekt orientiert. `p3q_matrix_contraction` liefert die endliche Kontraktivität aus Bessel — **ohne Parseval**, das ist sauber.

Keine Lücke gefunden. Insbesondere wird nirgends aus der endlichen Schranke auf eine globale geschlossen.

## 8 Eigene Gegenprüfung

**Lean-Kontrollen** (`negative_control/Controls.lean`, rc 0, Profile `[propext, Quot.sound]` bzw. `[Quot.sound]`):

| Kontrolle | Aussage |
|---|---|
| `p3rPOS_odd_bound_at_one` | für schiefes `T` ist `p3pRectangle T (P 1) (P 1) = 𝟘` **und** `S (P (ev 0)) 1 = 𝟘` — der kleinste ungerade Schnitt, Schranke r−1 = 0 |
| `p3rPOS_zero_operator_witness` | der Nulloperator ist schief, kontraktiv und hat verschwindenden Transfer — zweiter Zeuge neben `J` |
| `p3rPOS_odd_count` | `S (P (succ (ev n))) 1 = 𝟙 + S (P (ev n)) 1 := rfl` — die Zählung, auf der die r−1-Schranke ruht |

**Mutationen** (formerhaltend, alle abgelehnt — Ablehnung ist *kein* Gegenbeweis der Aussage, sondern nur Evidenz, dass die Hypothese tragend ist):

| Mutation | Ablehnungsgrund |
|---|---|
| M1 Deflationsidentität ohne Energieterm | `change`-Muster schlägt fehl |
| M2 Normierung ohne Positivitätshypothese | unbekannter Identifier `h` |
| M3 Deflationsschranke mit `(𝟙+𝟙)` statt `𝟙` | Typfehler |
| M4 `p3r_precision` ohne `r*r+𝟙`-Schutz | Applikations-Typfehler |
| M5 `p3r_rclose_square` mit falscher Seite (`h.2` für `h.1`) | `rewrite` findet das Muster nicht |

**Unabhängige numerisch-exakte Prüfung** (`exact/indep_check.py`, eigenes Verfahren: `Fraction`-Arithmetik und eigene Schur-Implementierung, nicht der Rechenweg des Berichts; `python3 -I`): **1594 Assertions, 0 Fehlschläge.** Geprüft:

- rationaler Schiefkern für n = 1,3,5,7,9: `B w = 0` exakt, `s = Σw²` > 0 exakt, `α² s = 1`, ‖αw‖² = 1;
- Deflationsidentität ‖AP‖²_F + ‖Av‖² = ‖A‖²_F, `AP = A(I−vvᵗ)`, ‖P‖²_HS = r−1, ‖AP‖²_F ≤ r−1 für Kontraktionen;
- ‖Av‖² ≤ r²η² für |A−B| ≤ η entrywise mit `Bv = 0`, daraus H_rr ≤ r−1 + r²η²;
- Präzisionsschritt r²ε_l² ≤ ε_k exakt für r ∈ {1,3,5,9,13} und dyadische ε;
- unbedingte Optimalität Q(T) ≤ Q(J) für schiefe Kontraktionen in Dimension 4, 6, 8 über je 40 Zufallsoperatoren, sowie H_rr ≤ r−1 für alle ungeraden r;
- Grenzfälle r = 1 (H₁₁(J) = 0), Nulloperator, η = 0 bei exakt rationaler Matrix;
- §4-Fortsetzung: 0 ≤ Q_m − Q_n ≤ S·B_n und B_n ≤ CN/(b+n+1) exakt.

`python3 -I PHASE_III/Phase3_0018/EXACT_CHECK.py`: rc 0, „PASS 5108 exact rational assertions". Das Skript bezeichnet sich selbst korrekt als rationales Referenzmodell ohne Kernelausführung; es ist **kein** Beweis und wird hier nicht als solcher gewertet.

## 9 Was weiterhin offen ist

- **§4 (unendliche Fortsetzung)** ist korrekt als abgeleitet, aber **nicht formalisiert** ausgewiesen. Meine Prüfung bestätigt die Schranke rechnerisch; ein Lean-Beweis fehlt.
- **Die Forschungsfrage bleibt getrennt.** Dass der Operatorverlust minimiert *wird*, ist gezeigt; dass die Antwortgenese diese Minimierung *erzwingt*, ist es nicht. Das Maß ist vorzeichenblind und kann höchstens die **Paarung** liefern; die **Orientierung** trägt die gerichtete Antworthandlung zusammen mit der globalen Antisymmetrisierungsordnung. Ich wiederhole meine Korrektur aus 3.0012: „Paarung und Orientierung von `J` sind Koordinatenwahlen" war **falsch**; der verifizierte Bestand (`histJ_orient`, `b20_*`, `transverse_basis`, `isolated_star_simplex`, `omegaHeight_*`, `r252_*`, `TransverseQuaternion`) sagt anderes.
- Definition ≠ Existenz ≠ Algorithmus ≠ Ausführbarkeit: `p3rRationalKernel` ist konstruktiv definiert, aber nirgends als ausführbarer Algorithmus zertifiziert; `native_decide` ist und bleibt ausgeschlossen.
- **Rev48** und die historische Prüfpflicht **196/289** bleiben offen.
- Statushebungen, die ich melde, aber nicht vornehme: ungerade Schranke, unbedingte endliche Optimalität und „Gleichheit ⟹ gerader Schnitt" sind jetzt kernelgeprüft (3.0018 isoliert, 3.0017 produktiv).

## 10 Rückgabe

| Datei | SHA-256 |
|---|---|
| `Phase3_0018_TacticFixes.patch` | `b2f690145d718619395ac1f03636a322884faa2cdaf9307970fc354323976e5e` |
| `HOST_STATUS_3.0018.tsv` (110 Zeilen) | `e62053a5d9e12f4e917f4ef0537f55ede81b281f8d5a58ec10e5beace3c263d5` |
| `Phase3_0018_HOSTLOGS.zip` (81 Dateien) | `96e1fa0dd7c120de97531856f3ed1fbe77b590982c45d5c075bee17b62447e87` |
| `HOST_BASELINE.json` | `4300cb9a42f566a90a5bb9d03757c9eb7fe4d055766b8e5abc3cbc2c368ae46c` |

Der Patch ist auf einem frischen Entpacken des gelieferten ZIP mit `patch -p1 --binary` verifiziert, reproduziert meinen Hoststand byteweise (`cmp` über alle neun Dateien) und lässt `CLEAN_VERIFY.py` passieren.
