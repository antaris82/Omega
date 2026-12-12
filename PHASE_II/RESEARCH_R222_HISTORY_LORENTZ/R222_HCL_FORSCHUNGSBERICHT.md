# CNNA R222 – historische Komplexstruktur, Schalenenergie, B13-Lorentzform und Split-Spektrum

## Epistemischer Status

**Geprüfte Originalquellen (R221):** `LocalStar.ResponseLorentzB13GenesisHistoryZorn` (`b20FirstComplex`, `b20_first_complex_sq`, `b20_first_complex_orient`), `LocalStar.ResponseGenesisHistoryTransport` (`b21HistoryLift`), `LocalStar.ResponseGenesisShellLorentzBridge` (`b21ShellLift`, `b21_shell_pair`, `b21_shell_lorentz_bridge`), `LocalStar.ResponseLorentzB13SpectralCarrier` (`b13g_J_longitudinal`, `b13g_J_on_transverse`), `LocalStar.ShellSymmetry` (`Shell.gramQuad_eq`, `Shell.odot_shellZ`), `Rootless_Global.G107AbstractResponseDualAlgebra` (`SignedResponseIso`). Alle genannten Bestandssätze sind im bereits formalisierten Projekt; hier kein erneuter Kerneltest.

**Mathematisch hergeleitet:** die nachfolgenden expliziten Formeln aus den angegebenen Originaldefinitionen und der nachgewiesenen B13-Longitudinal-/Transversalzerlegung. **Rechnerisch geprüft:** unabhängige direkte 5-Koordinaten- und vereinfachte rationale Matrixdarstellungen mit `Fraction`, bei jeweils 2401 endlichen Stichproben sowie exakter Matrixrechnung. **Lean-Status R222:** 19 neue Kandidaten über Transport, Split und Koordinaten; **nicht kernelgeprüft** (Lean/Lake stehen hier nicht zur Verfügung). Die Gleichsetzung der tatsächlich aus den Lean-Definitionen berechneten historischen Gramform mit der geschlossenen Formel ist eine **offene neue Lean-Beweispflicht**, keine versteckte Hypothese in einem als PASS gemeldeten Satz. Es wurde kein Produktivmodul oder bisheriger Kernelgraph verändert.

## 1. Zwei ursprünglich getrennte Strukturen koexistieren

Die historische Operation `b20FirstComplex` ist ein `COp four` (komprimierter Historienkommutator). Der Satz `b20_first_complex_sq` beweist `J²=-I` **nur auf dem q1/q2-getragenen Koordinatenunterraum**. Dagegen ist `b12RawForm = Qfull - Pfull` eine Lorentz-Involution auf dem **vierdimensionalen DoubleZero-Träger**. Ein bloßer Namensbestandteil `J` in `b21JLeaves` bedeutet gerade diese B13-Formoperation und **nicht** `b20FirstComplex`.

Die wirkliche, bereits vorhandene Trägerabbildung ist `b21ShellLift a = (-Σ a, a1,a2,a3,a4)` mit Summe null. Die Matrix der eingeschränkten B13-Paarung ergibt sich aus der vorhandenen Longitudinal-/Transversalkomplementarität: Für `A = Σ a`, `B = Σ b` wirkt `b12RawForm` auf `b21ShellLift b` in der Mitte mit `-B` und an Blatt `i` mit `(B/2) - b_i`. Daraus folgt **ohne neue physikalische Annahme**

`g(b21ShellLift a,b21ShellLift b) = (3/2) A B - Σ_i a_i b_i`.

Für a,b auf q1/q2 ergibt sich G = [[1/2, 3/2],[3/2, 1/2]]. Ihre Eigenwerte sind 2,-1, Signatur (1,1), während die volle B13-Signatur auf DoubleZero (1,3) bleibt.

## 2. Relativ zur historischen komplexen Operation

In der geordneten Basis q1,q2 wirkt J = [[0,-1],[1,0]]. Die J-invariante und J-antivariante Zerlegung der eingeschränkten Lorentzform lautet

- `g₊ = (g + JᵀgJ)/2`, Gram = (1/2) I; **positiv definit**.
- `g₋ = (g - JᵀgJ)/2`, Gram = (3/2) K, K = [[0,1],[1,0]]; **split-indefinit**.
- `g = g₊ + g₋`, `g₋(x,y) = 3 g₊(x,K y)`, `K² = I`, `JK = -KJ`.

Der Faktor 3 ist **abgeleitet** und keine eingesetzte Normalisierung. Die beiden historischen Lorentz-Eigenrichtungen q1±q2 haben Normquadrate 4 und -2. J vertauscht sie mit geeignetem Vorzeichen; J ist deshalb keine Lorentz-Isometrie. Die beiden Strukturen koexistieren widerspruchsfrei.

**Kritische Grenze:** `g₊` ist nicht identisch mit der durch `Shell.gramQuad` im Projekt gemessenen positiven Schalenpaarung! Aus `g₊ = 1/2 I` darf ausdrücklich **nicht** geschlossen werden, dass die vorhandene lokale Energie bereits g₊ ist.

## 3. Relativ zur tatsächlich gemessenen Schalenpaarung – neues Spektrum

Die vorhandene positive Paarung `Shell.gramQuad` hat auf q1/q2 die Matrix

`E_shell = [[2,1],[1,2]]`, mit Eigenwerten 3 und 1 (entsprechend q1+q2, q1-q2).

Der von beiden Formen **eindeutig hergeleitete** Operator A erfüllt `G=E_shell A` und hat die Matrix

`A = [[-1/6,5/6],[5/6,-1/6]]`.

A ist bezüglich `E_shell` selbstadjungiert. Seine vollständig explizite spektrale Zerlegung ist

`A = (2/3) P₊ - P₋`,  `P₊ = 1/2 [[1,1],[1,1]]`, `P₋ = 1/2 [[1,-1],[-1,1]]`.

Die Signaturspiegelung `K = P₊ - P₋ = [[0,1],[1,0]]` erfüllt `K²=I`, ist `E_shell`-orthogonal und antikommutiert mit der historischen J-Operation. `|A| = (2/3)P₊ + P₋` ist positiv, und `G = E_shell |A| K`.

**Unerwarteter Zusammenhang:** Der aus der Lorentz/J-Nichtverträglichkeit extrahierte Split-Operator **stimmt exakt** mit der Vorzeichenoperation des durch B13 und die gemessene Schalenpaarung bestimmten selbstadjungierten Operators überein. Das ist eine konkrete **endliche** Spektraltheorie mit zwei unterschiedlichen Eigenwerten, ohne einen abstrakten Spektralsatz vorwegzunehmen.

**Gegenprüfung:** Das ursprüngliche J ist keine Isometrie von `E_shell`: `JᵀE_shell J ≠ E_shell`. Split-Symmetrie K ist dagegen eine Isometrie der gemessenen positiven Paarung. Das ist keine globale Haar-/Lorentz-Identifikation.

## 4. Algebraische Verbindung zu SignedResponseIso (G107)

R222 erzeugt mit den **bereits vorhandenen** rationalen Skalaren `QStar` die Instanz `r222HistoricalSignedIso`, mit `toDual=fromDual=id` und den Vorzeichenabbildungen. Die abstrakten G107-Operationen ergeben die beiden konkreten Matrizen `J` und `K` auf `QStar × QStar` und damit `J²=-I`, `K²=I`, `JK=-KJ`.

**Wichtig:** Das ist eine **algebraische Realisierung** der G107-Signatur, **nicht** die Behauptung, die wirkliche endliche DtN-Abbildung sei die Identität oder ihr voller Dual sei bereits mit dem historischen Träger identifiziert. Die Identifikation der G107-Operationen mit den tatsächlich wirkenden historischen/B13-Operatoren bedarf der beiden noch ausstehenden **wirklichen** Träger- und Matrixbeweise.

## 5. Lean-Arbeitsfolge (keine doppelte Mathematik)

1. **L1 – Transportbasis:** R222-Kandidaten `r222_shell_lift_injective`, `_add`, `_neg`, `_history_double_lift`, `_shell_historical_complex_square` und q1/q2-Unterstützung in einem Hostlauf prüfen. Sie verwenden direkt b21 und b20.
2. **L2 – Formtransport, höchster mathematischer Prüfstein:** `b21JLeaves a i = (1/2)*(sumC four a) - a i` aus G12 `Pfull`, `Qfull`, `b13g_J_action` beweisen. Danach folgt die geschlossene B13-Shell-Lorentzform `g=(3/2)AB - dot(a,b)` über `b21_shell_lorentz_bridge` und `Shell.gramQuad_eq`.
3. **L3 – Historischer Aktionswert:** Beweise die tatsächlich wirkende Koordinatenidentität `cact b20FirstComplex (r222HistoricalCoordinatePlane a b) = r222HistoricalCoordinatePlane (-b) a`, nicht bloß das Quadrat. Quelle G142/G20 `histJ_orient`, `comp_RR_eq`, Skew-Symmetrie und die expliziten vier Kindfälle.
4. **L4 – Induzierte Matrix und Positivität:** Eingeschränktes G, `g₊`, `g₋` und ihre Transformationsgesetze in Lean; `hf_ne_zero`, `mul_self_nonneg` zur Definitheit. Endliche universelle Modelltests ersetzen das nicht.
5. **L5 – Gemessene Form und endlicher Spektralsatz:** `Shell.gramQuad`-Matrix, `G=E_shell A`, A-Selbstadjungiertheit bezüglich `E_shell`, `P₊,P₋`, Spektrum {2/3,-1}, `|A|`, K und `G=E_shell|A|K`. Keine ungetypte Endlich-zu-Global-Übertragung.
6. **L6 – Vergleich zweier ursprünglicher Fäden:** Der q1/q2-Träger ist die gemeinsame konkrete Ebene; erst danach können die ursprünglich getrennten Historien-/Lorentz-/Split-/Sektoroperatoren auf echte Gleichheit oder bloße algebraische Äquivalenz geprüft werden.

## 6. Offene Großfragen nach R222

- L2 und L3 sind die zentralen offenen Kernelbrücken; ohne sie bleibt die Form-/Matrixidentifikation mathematisch abgeleitet, aber **formal nicht geschlossen**.
- Ist die von `G107` repräsentierte Potential-/Dualstruktur durch einen *echten* DtN-Transport mit dem historischen Paar äquivalent? **Nicht nachgewiesen**.
- Ist die lokale `Shell.gramQuad`-Energie isometrisch in die globale G546-Energie eingebettet? **Nicht nachgewiesen**; keine implizite Übertragung der Matrixergebnisse auf P55.
- Welche Operatoren der historischen Wirkung bewahren die jeweiligen Paarungen? Die ursprüngliche J-Operation ist nicht `E_shell`-unitär, K dagegen ist es im exakten Modell.
- Die volle vierdimensionale B13-Form kann nicht durch eine mit J formerhaltende komplexe Struktur versehen werden. Die **zweidimensionale** historische J-Operation existiert aber nachweislich und koexistiert mit B13. Dies ist kein logischer Widerspruch.

**Statusformel:** HYPOTHESE/FRAGE (globaler Transport) – EVIDENZ (originale b20/b21/B13/Shell-Sätze, exakte rationale Rechnung) – LEAN-STATUS (19 neue Kandidaten, ungetestet) – ABHÄNGIGKEITEN (bestehende tragende Definitionen) – OFFENE BEWEISPFLICHT (L2/L3) – NÄCHSTER SCHRITT (ein gezielter Hostlauf L1, dann L2/L3). Kein erfundener Build.
