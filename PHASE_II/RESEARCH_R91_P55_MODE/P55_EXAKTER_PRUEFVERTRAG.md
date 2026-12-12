# R91 — P55: nichttrivialer globaler Winkel-Eigenmodus

## Evidenz (aus tatsächlichen Lean-Quellen, Stand R90)

- **G569**, `omegaHaarAngle p a d U = P_a(P_d(P_a U))`.
- **G570**, `OmegaHaarAngleMode p a d l U := P_a U = U ∧ omegaHaarAngle p a d U = l·U`.
- **G575**, `omegaHaarBinarySpectralVector_fixed`: `P_a U = U` (a binär); `omegaHaarBinarySpectralVector_nonzero`: `U ≠ 0`; `omegaHaarBinarySpectralLambda` mit G590 `λ = 1/8`.
- **G590**, `r163BinaryNormalizer_normalizes`: `r²·λ(1−λ)=1` für `r162SevenNormalizer`. Die spektroskopischen Sätze `r163BinaryComplex_square` usw. besitzen **eine zusätzliche Hypothese** `h : OmegaHaarAngleMode ... U`. Die Normierung ist kein Beweis von h.
- **G771**, `r42AngleMode_zero`: `U=0` erfüllt alle Winkelmodenbedingungen; deshalb ist eine rein existentielle Aussage ohne `U ≠ 0` nicht aussagekräftig.
- **Historische Primärdokumentation**, `PHASE_II/PUBLICATION_PREP_REV42/P55_SPECTRAL_MODE_FUTURE_TASK.md`: P55 schon ausdrücklich offen.

## Exakter noch nicht bewiesener Übergang

Fixiere `o : OmegaNode TreeN.zero` und setze

```
a = omegaHaarWitnessBinaryIndex o
b = omegaHaarWitnessTernaryIndex o
U = omegaHaarBinarySpectralVector o
λ = omegaHaarBinarySpectralLambda
```

Bereits bewiesen: `P_a U=U` und `U≠0`. Zu zeigen (oder für diesen konkreten Vektor zu widerlegen):

```
omegaHaarCompletion_reminimize o a
 (omegaHaarCompletion_reminimize o b U)
 = omegaHaarCompletion_scale o λ U
```

Genau diese Gleichung mit `P_a U=U` ergibt die `OmegaHaarAngleMode`-Hypothese.
Sie ist **nicht** aus dem Nichtnullnachweis oder der Normalisierungsidentität ableitbar.

## Belastbarer Proof-Engineering-Weg

1. `omegaHaarCompletion_sectorStage o a (P_b U)` auf der binären Stufe konkret bestimmen. Dies benötigt echte Trace-Daten, nicht nur ein abstraktes `∃ x`.
2. Die resultierende globale `omegaHaarCompletion_includeUnion` mit `lambda · U` vergleichen. Bestehender Ausgangspunkt: G551/G575 `omegaHaarAngleMode_of_selectedTrace`.
3. Erst nach einem erfolgreichen Lean-Test kann G590 mit dem tatsächlich konstruierten `h` spezialisiert und P55 für diese Indizes geschlossen werden.
4. Falls die konkrete Skalar-Gleichung falsch ist, statt stillschweigender Anpassung einen **exakten Gegenbeweis** auf einer unterscheidenden Energiekanten- oder Stufenprobe führen. Dann kann ggf. ein anderer Eigenwert bzw. Vektor geprüft werden; er ist nicht zu erfinden.
5. G771-Nullmodus, G590-Normalisierung und G575-Nichtnullmodus stets getrennt halten.

**Status R91:** Keine neue Behauptung über P55 kernelgeprüft; kein `sorry`, `admit` oder neues Axiom eingeführt.
