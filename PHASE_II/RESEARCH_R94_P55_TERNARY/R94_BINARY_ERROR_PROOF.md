# P55: Universelle Modellfehlerschranke (kein neuer Lean-Satz)

Die Modellformel hat **zwei Ebenen**: Das unten abgeleitete Fehlerprofil gilt für das explizite Modell `H`; die Aussage über den tatsächlichen Projektor `P_d` folgt **nicht** allein daraus.

Setze `λ=1/8` und für `k≥1`

    h_(k-1) = 2 - 2^(-k) + (3/4) 3^(-k).

Der Modellwert des bei der ternären Wurzel gepinnten `P_d U` ist auf ausgewählten **binären** Wörtern der Tiefe `k` im ersten Zweig `h_(k-1)-7/4`, im zweiten Zweig `0`. Die Zielstufe (G560, R93C) ist im ersten Zweig `λ(1-2^(-k))+λ`, im zweiten Zweig `-λ(1-2^(-k))+λ`, am Wurzelwort `λ`.

Damit gilt für den Fehler `e_k`:

    k=0:             e_0 = -1/8;
    k≥1, Zweig 0:    e_k = -(7/8)·2^(-k)+(3/4)·3^(-k);
    k≥1, Zweig 1:    e_k = -(1/8)·2^(-k).

Für `k≥1` ist `(3/4)·3^(-k) ≤ (7/8)·2^(-k)`, weil `(6/7)(2/3)^k ≤ 4/7 < 1`. Also liegt der Fehler auf Zweig 0 zwischen `-(7/8)·2^(-k)` und `0`. Auf Zweig 1 gilt die Schranke direkt, ebenso am Wurzelwort. Daher **für alle k** im rationalen Modell:

    |e_k| ≤ (7/8)·2^(-k),
    e_k² ≤ (49/64)·4^(-k) ≤ 4^(-k).

Letzte Zeile ist genau die im Lean-Begriff `P55BinaryGeometricEstimate` verlangte Größenordnung. Es bleibt **eine einzige entscheidende semantische Beweispflicht**: Identifiziere den durch den echten Operator `omegaHaarCompletion_reminimize o d U` gewonnenen **gepinnten Potenzialwert** auf den ausgewählten Binärwörtern mit dem angenommenen Modellwert. Die nichtnegative Reserve 1/8 pro Tiefenschritt erlaubt auch eine fehlerbehaftete Approximation, wenn sie quantitativ kontrolliert ist.

## Gauging, Träger und Quantoren

`p55F_binaryInput` pinnt das wahre ternäre Projektionspotential an `o` (binäre Wurzel). Die für die **ternäre Spur** nötige Rebasierung erfolgt hingegen an `d.root`. Beim Vergleich der Formel `H=U+(1/4)3^{-n}` mit dem **ternär** gepinnten Eingang ist `H` um den Ursprungswert des *unverschobenen* `U` an `d.root` zu verschieben; der Stufenträger darf einen von null verschiedenen Wurzelwert haben. Eine voreilige Verschiebung um `H(d.root)` würde einen konstanten Trace-Fehler `-1/4` hinterlassen.

Die Wortformel und die Energiesumme beziehen sich auf das exakte harmonische Modell, nicht auf ein bereits identifiziertes `OmegaHaarBalancedStage`-Element. Die finale Existenz der Nichtnull-G571-Mode ist **nicht** kernelgeprüft. R93C schließt nur den Skalierungsteil.
