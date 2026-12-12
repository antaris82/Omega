# R92 — Exakte Modellrechnung und Ableitung

**Trägerstatus:** Eigenständiges, rationales harmonisches Wortmodell. Keine behauptete Identifikation mit `OmegaHaarBalancedStage`, `omegaHaarRealLift` oder dem globalen Operator `P_d` ohne zusätzliche Lean-Sätze.

Für ternäre Wörter `w∈{0,1,2}^n` sei `m(w)` der Index vor dem ersten Buchstaben `2` (oder `n`, falls keiner vorkommt). Setze

`B_m = 2 − (1/2)·2^(−m)` und `δ_n = (1/4)·3^(−n)`.

Das aus dem vorhandenen binären Haarprofil abgelesene Modell ist `U(w)=B_{m(w)}`. Der ternäre harmonische Kandidat lautet **für jedes Wort**

`H(w) = U(w) + δ_n`.

Die universellen harmonischen Bedingungen folgen per zwei Fallunterscheidungen:

1. Ohne `2`: Die zwei binären Kinder vergrößern `B_n` jeweils um `2^(−n−2)`; das dritte Kind friert `B_n` ein. Der radiale Term besitzt an allen drei Kindern den Wert `δ_n/3`. Am Wurzelknoten ergibt die Summe der drei Sprünge null; bei `n>0` stimmt ihre Summe mit dem eingehenden Sprung überein.
2. Nach dem ersten `2`: `U` ist konstant, und `δ_{n−1}=3δ_n=9δ_{n+1}` erzwingt unmittelbar die Kirchhoff-Gleichung.

Die Schichtenergie, einschließlich ALLER zuvor ausgetretenen ternären Wörter, ist **exakt**

`E_n = (1/8)·2^(−n) − (1/12)·3^(−n)`.

Denn es gibt `2^n` noch rein binäre Wörter und `3^n−2^n` ausgetretene. Damit

`E = Σ E_n = 1/8`,

`Σ_{n≥N} E_n = (1/4)·2^(−N) − (1/8)·3^(−N) ≤ 2^(−N−2)`.

Dies ist der **auswahlfreie konkrete Energiemodulus** für das Modell und ein sinnvoller Ansatz zur Konstruktion einer `MC`-Folge aus endlichen Trunkierungen. Die Konstruktion selbst ist noch nicht im Kernel geprüft.

Auf der binären Zielstufe (Wurzel `o`) sind die Modellwerte von `P_d U` mit globalem Pinning `0` und der Zielstufe `omegaHaarRootModeStage` mit Konstante `1/8` punktweise verschieden, aber der Residualbetrag auf jeder ausgewählten binären Ebene ist `≤ 2^(−n)`. Die Zielstufe hat die Werte `(1/4,0)` an den beiden Randhälften. Die Eigenmode entsteht damit aus der **lokalen Stufenspur**, nicht aus einer falschen punktweisen Gleichung.

`P55_WordModel_Exact.py` prüft die universellen symbolischen Identitäten und enumeriert die ersten 9.841 ternären bzw. 511 binären Wörter mit exakten Brüchen. **Endliche Enumeration ist kein universeller Lean-Beweis.**

## Explizite Cauchy-Trunkierungen im Modell

Definiere `H_N(w) = H(w[:min(N,|w|)])`, also konstante Fortsetzung ab Worttiefe `N`. Die Gradienten jedes `H_N` besitzen **endlichen Träger**. Aus der Schichtidentität folgt exakt für `N≤M`:

`E(H_N−H_M) = Σ_{n=N}^{M−1} E_n = (1/4)(2^(−N)−2^(−M)) − (1/8)(3^(−N)−3^(−M)) ≤ 2^(−N−2)`.

Die konkrete Modulusfunktion `μ(k)=k` erfüllt damit die Energie-Cauchy-Anforderung im **rationalen Wortmodell**; die Gleichheit wurde für 45 Paare `0≤N≤M≤8` nochmals mit exakten Brüchen geprüft.

**Noch fehlende Lean-Brücke:** `H_N` muss als explizite `FinPot`-/`MC`-Folge in **dem vorhandenen** `omegaHaarStageForm TreeN.one` nachgewiesen werden; reine Existenzaussagen einer Stufe für jedes `N` liefern ohne Auswahl nicht automatisch die benannte Cauchy-Folge. Die zugehörige globale Liftpotential-Gleichheit und die Trace-Bedingungen müssen aus G476/G508/G526/G534 hergeleitet werden.
