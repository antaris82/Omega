# P55 R96 – tatsächliche Formnorm und Trace-Schnittstelle

## Behauptungsstatus

- **Host-kernelgeprüft, isoliert:** die 10 korrigierten R94-Profile und 22 neuen R95C-Profile (vereint im produktiven Quellmodul). Die neue R217-Integration ist nicht hostgeprüft.
- **R96 Lean-Kandidat:** `p55I_ternary_word_split`; aus `Child.decomp` folgt die Zerlegung jedes ternären Wortes. Statisch untersucht, nicht kernelgeprüft.
- **EXAKT im endlichen Koeffizientenmodell:** der Formnormbeitrag der Schicht `m` und geometrische Restsummen.
- **NICHT BEWIESEN IN LEAN:** `P55HFormTailBound`; deshalb ist `p55H_stage ht` weiterhin ausdrücklich von `ht` abhängig.

## T2: Formnorm statt primitive Energie (keine Vermischung)

`omegaHaarStageForm TreeN.one` = `omegaHaarFormNorm 3` = gewichtete Paarung + endliche Energieform.

Für jeden binären Basiswortknoten der Tiefe `m` ist `t_m = eps (m+3)` und der Vektor der Amplituden `(t_m,t_m,-2t_m)` mit Quadratsumme `6 t_m²`. Es gibt `2^m` solche Wörter. Die Energiegewichtung ist `2/3`, die Basisgewichtung je Koeffizient `3^{-(m+1)}`. Daher (Modell; die formale Diagonalisierung steht aus):

```
formSq(layer m) = (1/16)·2^(-m) + (1/32)·6^(-m)
```

Die Schichten haben disjunkte Tiefen und müssen in *beiden* Formanteilen als orthogonal bewiesen werden. Dann gilt für `i ≤ j`:

```
formSq(trunc j - trunc i)
= Σ_{m=i}^{j-1} formSq(layer m)
= tail(i) - tail(j)
≤ tail(i)
= (1/8)·2^(-i) + (3/80)·6^(-i)
≤ (13/80)·2^(-i) ≤ eps i.
```

Dies ist der exakt richtige Eingang für `P55HFormTailBound`.

Zu lesen: `G449FiniteHaarEnergyOperator.omegaHaarWeightedPair_block_test` und `omegaHaarFiniteEnergyPair_block_test`, `G455HaarFormDomain.omegaHaarFormNorm`, `G586TernaryCorrectionLayers.omegaBinaryIntoTernary_injective`, `G526HaarDirectedStages.omegaHaarStageForm`, `G446FiniteHaarBlockDecomposition.omegaHaarBlockPotSum`.

**Verbleibende T2-Lemmas:** (i) exakte Block-Formpaarung; (ii) Null-Kreuzterme verschiedener Blöcke/Tiefen; (iii) Identität der Trunkierungsdifferenz mit der Schichtsumme in `FinPot.Eqv`; (iv) endliche arithmetische Summe/Schranke. Keine verdeckte Zielvoraussetzung.

## T7/T8

Die Wortzerlegung ist der konstruktive nächste Schritt; dann den aus G561 stammenden binären Witness-Wert (nach `omegaPinnedRealRebase` und dem `omegaSectorScan`-Austritt) auf beide Fälle auswerten. Mit R95C `r95C_stage_pureBinary` und `_exit` folgt die *punktweise* Differenz `-(1/4)·3^(-depth w)`. `p55C_ternarySectorStage_eq_of_geometricSquareBound` identifiziert erst dann `sectorStage` mit `p55H_stage ht`. Schließlich über `omegaHaarCompletion_reminimize_pinned` und den 1/8-Zieltrace die `P55BinaryGeometricEstimate` und mittels `r93C_mode_of_geometricEstimate` die Eigenmode. Die Kette benötigt derzeit weiter das unbewiesene `ht`.
