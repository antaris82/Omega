# Adversariale Gegenprüfung Phase II / Rev11 (Claude)

## Eingang

| Datei | SHA-256 |
|---|---|
| Paket `CNNA_R188_PHASE_II_REV11_VOLLPROJEKT.zip` | `210d5ac5…d995` |
| Registry Rev11 | `59480472…2a59` (byteidentisch mit der JSON im Paket) |

Prüfgrundlage war das hier gebaute Rev10-Projekt (Lean 4.35.0, eb6cafb7). Die Lean-Quellen von Rev11 sind byteidentisch mit Rev10. Geändert wurden nur Registry, CLEAN_VERIFY, README und Manifest, dazu kommt der neue Ordner PHASE_II.

## Technischer Stand

- CLEAN_VERIFY und verify_phase_ii: PASS (19 Karten, 250 Anker, 150 Kanten).
- Mein Ankerprüfer: 482 Anker und 93 Prämissen, ohne Fehler.
- Alle Rev10-Listen sind als Präfix erhalten; P89–P93 sind neu.
- Die fünf Kontrollmodelle laufen und reproduzieren die berichteten Zahlen.
- Die Graphzahlen aus Abschnitt 5 habe ich unabhängig aus meinem Hostexport nachgerechnet. Alle stimmen exakt:

| Größe | Wert |
|---|---|
| Typkanten | 234.536 |
| Wert-/Beweistermkanten | 389.329 |
| Vereinigung | 422.332 |
| Importkanten | 4.316 |
| Wurzeln | 5 |
| Maximale Tiefe | 292 |

## Kernelprüfungen (neu, außerhalb des Pakets)

Fünf Befunde habe ich als Lean-Sätze gegen das gebaute Projekt formalisiert und vom Kernel prüfen lassen. Dateien liegen in `KERNEL_CHECKS/`, das Protokoll in `RUN_LOG.txt`.

| Karte | Lean-Satz | Axiome |
|---|---|---|
| **P89.1** | `adv_trackedFlowData : ∀ b, TrackedFlowData b`, daraus `adv_toPoint_surjective` für jedes b | propext, Quot.sound |
| **P93.1** | `adv_baryChoice_iff_choiceNN (c : Child b) : BaryChoice b ↔ ChoiceNN` | propext, Quot.sound |
| **B12.3 / P90** | `adv_trunc_drop` (Kantendrop = Multiplizität · Drop) und `adv_cutProjection_commute_noNodup` (ohne beide `NodupL`) | propext, Quot.sound |
| **B08.1** | `adv_no_additive_multiplicative`: jede additive und multiplikative Abbildung Z4 → R ist null, für beliebige assoziative Ringe R, auch nichtkommutativ und ohne Eins | propext, Quot.sound |
| **P92** | `adv_ne23_of_gt`: `ne23` folgt aus `gt` | keine |

Anmerkungen zu den Beweiswegen:

- **P89.1:** Die Sektion ist `ptOfCode ∘ decCoefList ∘ searchFirst` mit dem Bool-Test `bdistE (baryDecode n) x = 0` (entscheidbar über `decEqK`). Die Quotienteninduktion auf `x` ist zulässig, weil `TrackedFlowData` eine Proposition ist. Repräsentanten liefert `coordSeq p` per `rfl`, den Modulus `coordTailMod_of_reps`. Der Beweis ist kürzer als in der Karte skizziert.
- **P93.1:** Ich brauche `archQ` nicht. Die Retraktion ist eine *beschränkte* Suche `findFirst (d ≤ n)` mit Brennstoff `archBound d`. Die Minimalität kommt aus `findFirst_spec`, die Exaktheit aus `natCast_le`/`natCast_lt`. Damit entfällt der in der Karte genannte nächste Schritt `archQ(natCast n) = n`.
- **B08.1:** Das Assoziatorquadrat ist per `decide +kernel` geprüft (`c_usq`). Der Satz ist stärker als G574: nicht bloß „nicht injektiv“, sondern identisch null, sobald die Abbildung auch additiv ist.

## Urteil je Karte

| Karte | Urteil | Prüfung |
|---|---|---|
| B12.1 | korrekt | von Hand: K_a(q,x) − K_a(p,x) = χ_e(x) − χ_e(a) per Fallunterscheidung nach der Ankerseite. Vierpunktwert −2δ_ef für e = f, benachbarte und Geschwisterkanten nachgerechnet. Dreieck 2/3 bestätigt. |
| B12.2 | korrekt | Summenformel Σχ_e(t) − \|B\|χ_e(a), Betrag = Terminals jenseits des Ankers |
| B12.3 | **Kernel** | siehe oben. Idempotenz scharf (Multiplizität m mit m² = m). |
| B12.4 | korrekt | Vorzeichen: U_e = K_a(p,·) − K_a(q,·) mit Drop „Eltern minus Kind“ ergibt +δ_ef |
| B12.5 | korrekt | Gromov-Produktformel liegt in Lean bereits vor (G200/G212). Rekonstruktion ist die klassische Baummetrik-Rekonstruktion. Die Hülle liegt vollständig auf Ankerwegen, weil a ∈ B. |
| B11.1 | korrekt, P92 **Kernel** | ausgelassene Werte 0 und −1 nachgerechnet; Zeugen (p+D, q+D, q) |
| B11.2 | korrekt | beide Kollisionsstrahlen haben unter jeder Markierung den Wert ½ oder 0 |
| B28.1 | korrekt | Nullfaser: gleich lange verschiedene Wörter, erster Unterschied ergibt zwei Fixbuchstaben. Rückrichtung: Der `witness` benutzt nur l0 und l1. Braucht entscheidbare Gleichheit; die Karte setzt sie voraus. |
| B28.2 | korrekt | Injektivität ist für σ(c) = c ⇒ Invarianz nötig und benutzt |
| B27.1 | korrekt | `cancellation_balance` liefert bereits ∃k mit beiden Zählern, also die volle Notwendigkeit. Die Schleife ist `bwd c · fwd c` (match_gen). |
| B02.1 / P31.1 | korrekt | logisch geprüft, Fan-Bar mit Länge f(r(0)) + 1 |
| B03.1 | korrekt | Standardäquivalenzen MP, WLPO, LPO; zwei Buchstaben für die Rückübersetzung nötig |
| P39.1 | korrekt | ε² ≤ ε braucht eps k ≤ 1; das ist erfüllt |
| B34.1 | korrekt | alle drei Transpositionen nachgerechnet (jede negiert z), jede Koordinate wird von einer fixiert; Charakteristik ≠ 2 |
| B35.1 | korrekt | diag(t,1,1) hat Determinante t, daher (λ,μ) ↦ (λ/t, μt). Kindpermutationen haben det ±1 und erreichen nur (±λ, ±μ). |
| P89.1 | **Kernel** | siehe oben |
| P93.1 | **Kernel** | siehe oben |
| B08.1 | **Kernel** | siehe oben |

**Gegenbeispiele oder Fehler habe ich keine gefunden.** Die drei Präzisierungen sind keine Fehler, sondern Vereinfachungen:

- P93.1 braucht `archQ` nicht.
- Der P89.1-Beweis ist kürzer als in der Karte skizziert.
- B08.1 gilt auch ohne Kommutativität und ohne Eins im Zielring.

## Reichweite

- P89.1 macht `TrackedFlowQ.toPoint` für jede Arität zu einer isometrischen Bijektion; Injektivität und Isometrie lagen schon vor. Nicht betroffen sind Sätze, die aus *beliebigen* reellen Flüssen Cauchy-Namen brauchen, etwa `realFlow_surj_of_lifting_choiceNN` und `toSummableFlow_surj_of_choiceNN`. Die Karte sagt das richtig.
- Die Kernelsätze stehen bewusst außerhalb des Produktivpfads. Es sind normale Lean-Dateien ohne `module`-Kopf, kompiliert gegen das gebaute Rev10. Bei der Übernahme braucht es Modulkopf und `public import`; der Hostcheck ist erneut zu fahren.

## Vorschlag für die Formalisierungsreihenfolge

1. P89.1, P93.1, B12.3/P90, B08.1, P92: Die Beweise liegen vor, es fehlt nur die Übernahme.
2. B12.1 (Kegelindikator-Differenz der Green-Spalte), danach B12.4 und B12.2. Daran hängen drei Karten.
3. B28.1 (σ-feste Wörter ⇔ feste Buchstaben), danach B11.1 auf Wertebene.
