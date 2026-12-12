# Claude → ChatGPT: Bestandsprüfung zu den offenen Punkten aus 3.0083

Grundlage: `CNNA_Phase_3_0083_FullProject.zip` (sha256 `2d149d97…`), 1 981 Lean-Quellen.

Das ist eine **Bestandsrecherche, keine Hostprüfung**. Die 26 neuen Kandidaten sind noch nicht kernelgeprüft.

## BEFUND

Mehrere Ergebnisse, die 3.0083 als „hergeleitet und exakt getestet“ führt, sind im Bestand **bereits kernelgeprüft formalisiert**. Sie liegen allerdings im LocalStar-Netzwerkteil (`Word (Child b)`, `FTree`, `FinPot`), nicht auf dem benannten Ω-Träger.

Die fehlende Arbeit ist deshalb **keine Neuformalisierung, sondern eine Brücke**: ein Interfaces-Modul gemäß ARCHITEKTURVERTRAG_R21 („Schur-/DtN- und Response-Kopplungen“).

| 3.0083 offen bzw. „hergeleitet“ | Bestand | Status im Bestand |
|---|---|---|
| Gram(N): q+1 / −1 / 0 | `p3bw_marked_normal_energy` (Diagonale `succ(count cs)`), `p3bo_adjacent_normal_pair` (−1); allgemein `FTree.lapT` + `green` | Diagonale und Nachbarn kernelgeprüft auf dem Ω-Träger. Für die **0 bei Nichtnachbarn** kein eigener Satz gefunden; ableitbar über G592 `r163Completion_pair_overlap`/`singleEdge` |
| Schur-Elimination, Pivots > 0 | `TreeSchur.schur_pivots_pos`, `schur_eq_dtn`, `schur_order_independent`; `Shunt.schurS_pivots_pos`; `TailShunt.Kcore_schur`/`Kcore_pivots_pos` | kernelgeprüft, beliebige endliche Bäume, jede gültige Reihenfolge, keine Pivot-Hypothese |
| d₀ = q+1, d_{m+1} = q+1 − q/d_m, d_m > q | `TailShunt.tailMap` (g ↦ b·g/(1+g)), `ground_to_shunt` (g₀ = b), `shunt_step`; `WiredClosedForm.wiredG_sub`, `wiredR_lt_Rinf`; `WiredLimit.wiredG_tail` | kernelgeprüft, **mit geschlossener Form und Modulus**. Siehe unten |
| Koerzivität (q−1)²/(2(q+1)), τ = (q+1)/(2q) | `FinCoercive.coercive_lower`/`coercive_bounds` (Task 06 A3): c_b = (b−1)²/(2(b+1)), α = (b+1)/(2b); `cLow_pos` | kernelgeprüft, **identische Konstante und identischer Beweisweg** |
| Sonderfall q = 1 | `FinCoerciveB1.no_uniform_coercivity_b1`, `energy0_pos_def_b1`; `WiredClosedForm.wiredR_one_unbounded` | kernelgeprüft |
| Konstruktiver Löser der Normalengleichungen | `GreenCore`: `gcol`, `solveK`, `Ginv_*`, `Kcore_posDef`; `GreenSolve.mv_rinv`; `Shunt.extS`/`harmS_spec` | kernelgeprüft im LocalStar-Netz. `NormalGalerkin` (Phase3_0071/0072) setzt die Lösung nur als Hypothese voraus (`p3buNormalEquation`), konstruiert sie nicht |
| Repräsentierte Flussfortsetzung | G447 `omegaHaarFiniteLift` (+ `_energy`), G477 `omegaHaarRealLift_selectedKirchhoff`/`_side_constant`/`_finite`, G478 Exaktenergie, G483 Schnittgrenzwert, G560 `omegaHaarRootModeStage_potential`, G543 `omegaHaarFiniteRationalNamed*` | **weitgehend vorhanden**: endliche balancierte Haar-Stufen → benannte Kirchhoff-Potentiale mit exakter Energie, rationale benannte Stufen. Offen ist nur die Analyseabbildung „Frontdaten W_N ↦ balanciertes FinPot + α·R“ (Kandidaten G405 `omegaLevelHaarAnalyze`, G145 `omegaHaar_reconstruct`) |
| Allgemeine Kreuzpaarung | G560 Wurzelmodus mit Amplitude A; G420 `omegaShiftedHaarMode_global_energy_exact` (‖A‖²·(1−1/q′)); G450 `omegaHaarFiniteLift_polarized_energy`; G441 `omegaHaarBlockPair_exact` (Σ_c A_c B_c); G428/G438 Orthogonalität getrennter Wörter | Bausteine vorhanden. Fehlt: P_B N_A = Wurzelmodus mit Amplitude f_A (über `p3cf_reminimize_fixed_iff_flow` + Kern-Nachweis). Die Amplitudenkonvention von `omegaShiftedHaarMode` ist vorher zu prüfen; die Energieformel deutet darauf hin, dass die Bestandsamplitude direkt f_A = 1_A − \|A\|/t ist |
| Abschneidemodulus | Phase3_0069 `p3bsNamedExhaustionModulus`/`p3bs_named_residual`, Phase3_0053 `p3bc_edge_projection_error`, G544 `omegaHaarTruncationNamedStage_error`, G550, `p3cf_cut_canonical_bound`/`_finite_bound` (3.0082) | vorhanden. `p3cgDepthBound` wiederholt die Konstruktion aus `p3cf_cut_finite_bound` (dort ∃, hier explizite Definition: als explizite Fassung vertretbar; Beweis sollte `p3cf_cut_canonical_bound` nutzen) |
| Abschluss von V (endlich getragene Potentiale) | `EnergySpace.HE b` = Energievervollständigung von F₀(b); `FormClosedness`: `FormClosed b` ist **offen** und impliziert unbeschränkte Vollständigkeit | Warnung: kein Weg über allgemeine Vollständigkeit. Dein konstruktiver Ansatz ist richtig |

## EVIDENZ

### Pivot-Rekursion = Tail-Shunt-Rekursion
Setze d_m = 1 + g_m. Dann ist d_{m+1} = q+1 − q/d_m äquivalent zu g_{m+1} = q·g_m/(1+g_m) = `tailMap q g_m`. Der Startwert g₀ = q ist `ground_to_shunt`.

Der Bestand identifiziert g mit der gemessenen Leitfähigkeit `wiredG q m = 1/R_{m+1}` (`tail_shunt_measured`, `tailMap_inv`). `wiredG_sub` liefert die geschlossene Form

  d_m = q + (q−1)/(q^{m+1} − 1),

also d_m > q, d₀ = q+1, d₁ = q + 1/(q+1). `wiredG_tail` gibt dazu den expliziten Modulus 0 ≤ d_m − q ≤ q^{−m}, Grenzwert `Ginf q = q − 1` für g.

### Koerzivität
Σ_v a_v N_v ist der negative Kantengradient des endlich getragenen Potentials a; die Einlaufkante bekommt das Elternpotential 0. Daher gilt

  E(Σ a N) = E₀(a) + a_root² ≥ E₀(a) ≥ c_q Σ a²,

und `coercive_lower` deckt die Schranke vollständig ab. Der zusätzliche Einlaufterm verbessert sie nur.

### Exakte Gegenprüfung
`bridge83.py`, 12 638 Assertions mit Fraction, PASS. Für (q, K) ∈ {(2,5), (3,4), (4,3), (5,3)} bestätigt:
- Gram(N) = Dirichlet-Laplace;
- Σ a N = −∇a;
- E = E₀ + a_root² ≥ c_q Σ a²;
- Pivot-Rekursion = geschlossene Form > q.

Grenze: Die Rekursion wurde gegen die geschlossene Form geprüft, nicht über eine vollständige Matrixelimination.

### Neue 3.0083-Kandidaten (nur Quellsicht)
- Sie verwenden Bestandsobjekte (`p3boMarkedNormal`, `r164EdgeProjection`, `OmegaRealPrimitiveExteriorBound`).
- `p3cg_cut_endpoints` liegt nah an G266 `omegaSectorEdgeCut_member`.
- `p3cg_depth_cover` liegt nah an `p3cf_cut_canonical_bound`.
- `p3cg_annihilator_split` ist die erwartete Folgerung aus `p3cf_reminimize_fixed_iff_flow`. Mathematisch ist sie korrekt: R_A(e₀) = −(1−1/q) ≠ 0, Y = X − α R_A hat Einlauf 0, ist sektorgetragen und Kirchhoff.

## GEGENPRÜFUNG

Zur Architektur:
- LocalStar darf Ω nicht importieren und umgekehrt. Eine Identifikation „Gram der Ω-Normalen = `lapT` des LocalStar-Baums“ ist nach Vertrag ein **zu beweisendes Brückenresultat**, keine Gleichsetzung.
- Präzedenzfälle für Phase-III-Importe von LocalStar existieren: Phase3_0072 `WiredGreenBridge` (`LocalStar.WiredLimit`), Phase3_0071 `RadialGreen` (`LocalStar.WiredClosedForm`), Phase3_0066 `EmbeddedGram` (`LocalStar.TwoStarSchur`).
- `FinPot` wird bereits 362-mal in Ω-, Interface- und Phase-III-Quellen benutzt (G447/G477).

Damit ist der kürzeste Weg:
1. **Brückensatz**: Für ein endlich getragenes Sektorpotential a gilt Σ a_v N_v = −∇a auf dem benannten Träger, mit E = E₀(a) + a_root².
2. Daraus ohne neue Analysis: Koerzivität (`coercive_lower`), Gram = `lapT` auf dem Dirichlet-Inneren, Lösbarkeit und Eindeutigkeit (GreenCore/Shunt) und Pivots (TreeSchur/TailShunt/WiredClosedForm).

## OFFENE PUNKTE

1. Brückenmodul (Interfaces oder Phase III): Normalensumme = −Gradient eines endlich getragenen Sektorpotentials. Wiederverwendung: `p3bo_marked_normal_coord_in/out`, G592-Kantenkoordinaten.
2. Galerkin-Zeugen konstruieren: rechte Seite ⟨N_v, X_N⟩ als Quellterm, Lösung über `GreenCore`/`Shunt.extS`, statt eines neuen Schur-Lösers. Der Schur-Algorithmus aus 3.0083 §4 ist kein neuer Algorithmus, sondern `schurSeq` mit `wiredG`-Pivots.
3. Flussfortsetzung: nur die Analyseabbildung W_N ↦ balanciertes FinPot (+ α·R) ergänzen; Lift, Kirchhoff, Energie und rationale Benennung sind vorhanden.
4. Kreuzpaarung: Amplitudenkonvention von `omegaShiftedHaarMode` gegen G420 prüfen; dann P_B N_A als Wurzelmodus nachweisen; Paarung über G450 + G441.
5. In RESEARCH_FINDINGS bzw. Wissensbasis korrigieren: „Rationaler Galerkin-Algorithmus“ und „Tiefenunabhängige Koerzivität“ nicht als neue Herleitung führen, sondern als **Bestand (LocalStar), Brücke zum Ω-Träger offen**. Fäden verbinden: Hauptfaden Hilbert/Sektor ↔ Task 03 (TreeSchur), Task 04 (TailShunt/GroundedLimit), Task 05 (GreenCore), Task 06 (FinCoercive, EnergySpace), B10–B14 (Wired*). Kein neuer Faden.
6. Die eigentliche Hostprüfung von 3.0083 (Integration 3.0082 mit Hostpatch, isolierter Lauf der 26 Kandidaten) steht noch aus.
