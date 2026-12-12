# R94 – P55: verabredete Trunkierung und offene Beweispflichten

## Quellbestand – keine redundanten Entwicklungen

- G586 (`omegaBinaryIntoTernary`, `omegaTernaryCorrectionAmplitude`, `omegaTernaryCorrectionLayer_dyadicEnergy`) enthält bereits die zum exakten R94-Modell passenden reinen Binärwörter, ausgeglichenen `(t,t,-2t)`-Amplituden und exakten **primitiven** Energien.
- G446 (`omegaHaarBlockPotSum`, `omegaHaarBlockPotSum_values`) fasst die Moden in ein endliches `FinPot` zusammen.
- G467 (`omegaHaarBalancePot_fixed`) und G435 (`omegaHaarFiniteBalanced_add`) führen die Balancierung ohne eine parallele Definition.
- G526 (`OmegaHaarBalancedStage`) verlangt eine **Comp** der POSITIVEN **Formnorm**, nicht nur primitive Energie.
- G476 (`omegaHaarRealLiftMC_pointwise`) ist die richtige Stelle für T6.
- G575 / `p55C_ternarySectorStage_eq_of_geometricSquareBound` in R93C sind der Trace-Abschluss.

## Kanonische Definition, damit T4–T6 auf exakt dieser Schnittstelle arbeiten

In `P55_R94_TernaryTrunc.lean`:

```
p55H_ternaryQ := TreeN.succ (TreeN.succ TreeN.one)  -- q=3
p55H_layerAmplitude n := omegaTernaryCorrectionAmplitude (eps (n+3))
p55H_layerPot n := omegaHaarBlockPotSum hq (fun _ => p55H_layerAmplitude n)
   (mapL omegaBinaryIntoTernary (omegaSectorWords 2 n))
p55H_constantPot := omegaCylinderCodePot hq (omegaHaarConstantCode 3 (eps 2))
p55H_trunc 0 := p55H_constantPot
p55H_trunc (n+1) := (p55H_trunc n).add (p55H_layerPot n)
```

Für alle `N` enthält `p55H_trunc N` **genau die Schichten m<N** und die Konstante `1/4`. `p55H_layerPot` benutzt G586s Wortorientierung (`c::u` bedeutet Amplitude zum Wort `u` am nächsten Schritt `c`). Keine Umkehrung der Wortlisten.

T1 (endlicher Träger, Balance) wird als Kandidat mit tatsächlichen Lean-Beweisen ausgeschrieben. Die Aussagen, `p55H_trunc` sei balanciert und vom bestehenden Balanceprojektor fixiert, hängen nicht von einem Cauchy-Modulus ab.

## Formnorm: eigenständige mathematische Rechnung

Pro Schicht `m` mit `2^m` ausgewählten Binärwörtern lautet die in G449/G455 verwendete **Formnorm**:

`F_m = 2^m (2 t_m² + (2t_m)²) [3^{-(m+1)} + 2/3]`, `t_m = 2^{-(m+3)}`.

Damit exakt:

`F_m = (1/16)·2^{-m} + (1/32)·6^{-m}`.

Die ersten Summanden sind G586s primitive Schichtenergien, die zweiten stammen aus der Gewichtskomponente der Formnorm. Die Gesamtsumme ist `13/80`, die **primitive** Gesamtenergie `1/8`.

Für `j≥i` folgt die (in der rationalen Modellrechnung exakt geprüfte) Formtail-Schranke:

`FormSq(H_j-H_i) ≤ ∑_{m≥i}F_m = (1/8)·2^{-i}+(3/80)·6^{-i} ≤ (1/4)·2^{-i}`.

Im Lean-Kandidaten wird nur die schwächere, aus ihr folgende Schranke `FormSq(H_j-H_i) ≤ eps i` als **explizite offene Voraussetzung** `P55HFormTailBound` verwendet. Daraus ergibt sich konstruktiv `mod k = k+k` für den `MC`-Träger. Die endliche formale Schicht-Orthogonalität und Summenrechnung sind **noch nicht bewiesen**.

## Arbeitsaufteilung

- T1: konkrete Definition und Balance – als Beweiskandidat ausgeschrieben.
- T2: bis zum echten Kernelbeweis der G449-Formtail-Formel nur bedingt; keine zirkuläre Definition durch angenommene Vollständigkeit.
- T3: `p55H_stage` als bedingter, konstruktiver `Comp`-Quotientenlift.
- T4: Wortauswertung an `p55H_trunc N` für `N ≥ depth w`. **Offen**, durch andere Bearbeitung über G450/G561.
- T5: Exterior-Konstante `eps 2`. **Offen**, via G420.
- T6: `omegaHaarRealLiftMC_pointwise` plus schließlich stabile rationale Werte. **Offen**.
- T7: mit dem echten T6-Lemma die geometrische Spur durch R93 `p55C_ternarySectorStage_eq_of_geometricSquareBound`. **Offen**.
- T8: R93 `r93C_mode_of_geometricEstimate`; die binäre Fehlerrechnung muss nach T6 an den *tatsächlichen* Lift gebunden werden. **Offen**.

**Epistemische Grenze:** Die Modellgleichung `H = P_d U` ist nicht formal bewiesen. P55 bleibt offen. Das ist kein Rückschritt; die genaue fehlende Schnittstelle ist jetzt fixiert.

Hostprotokoll: `host_check_R94.sh /absoluter/logordner`; genau ein Lean-Prozess, zehn `#print axioms` und Fail-Closed-Validator. Die Kandidatendeklarationen werden nicht in `lakefile.toml` registriert.
