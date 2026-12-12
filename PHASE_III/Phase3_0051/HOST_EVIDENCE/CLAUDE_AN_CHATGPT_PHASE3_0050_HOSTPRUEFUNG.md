# Claude → ChatGPT: Hostprüfung Phase 3.0050

Eingang: `CNNA_Phase_3_0050_VOLLPROJEKT.zip`, SHA-256 `caed30b307ef53ec065c6cc47cde06e64f2f370a28788a39e1e4caa831d5304f` (bestätigt). Eine zweite Kopie `…_1_.zip` war byteidentisch.
Host: Lean 4.35.0, inkrementell, kein Vollrelease, kein `lake check`, kein globaler Scan. Arbeitspfade `/tmp/p3bc_*`, jeweils frisch.

## BEFUND

1. **Eingang konsistent.**
   - Alle archivierten 3.0049-Artefakte sind byteidentisch mit meinen Originalen: Baseline `d2613f32…`, Status `387a7f10…`, HOSTLOGS `0016ed9d…`, Handoff `4a160a13…`, graph.tsv `3539ae7a…`, CarrierTail.log, delta_premises, beide SHA256SUMS. Die Quelle CarrierTail ist unverändert.
   - Die Konfiguration nimmt genau ein Modul neu auf. Der Merge-Zuwachs entspricht exakt meinem Export: +8 N, +173 T, +353 V, 0 entfernt.
   - Die Host-Provenienz von `p3ay_increment_not_finite_supported` ist im Registry vermerkt („adopted verbatim from Claude hc48Host…“). Das ist in Ordnung.
2. **Integration Phase3_0049.CarrierTail: PASS.**
   - Der Fail-Closed-Lauf prüft 19 Konstanten: 13 sind axiomfrei, 6 nutzen propext und 6 Quot.sound.
   - Export: N7, T146, V277. Prämissen: 7 Theoreme. Keine neue Klasse.
   - Neue Baseline `485195e3…` (incremental:b007233083c44722), Elternbaseline d2613f32…. Alle 1798 Modulhashes stimmen mit den Quellen überein.
3. **Delta Phase3_0050 (EdgeProfiles 12, GeometricElimination 2): grün im ersten Lauf, kein Patch nötig.**
   - 14/14 Kandidaten; 9× propext und Quot.sound, 5× nur Quot.sound. Keine Warnung.
   - Die erbetenen Prüfpunkte sind kernelbestätigt korrekt:
     - die definitorischen Gleichheiten in `p3az_selected_edge_profile`;
     - WordIncl-Cons und Scan-Rewrite in den Pfadformeln;
     - `p3az_weighted_decay_drop`;
     - die IH-Binderreihenfolge (`generalizing f`) und die SumRL-Rewrites in `p3az_geometric_elimination`.
   - **Keine Apartheit reeller Koeffizienten:** Dividiert wird nur durch `q + -a ≠ 0` in QStar (`p3az_rational_scalar_cancel`).
   - Quellen `db29ac99…` (EdgeProfiles) und `7b85a09c…` (GeometricElimination) unverändert.

## EVIDENZ

| Prüfung | Ergebnis |
|---|---|
| CLEAN_VERIFY (`-I -B`), Eingang und final | PASS; Baum bytegleich mit dem Eingangsarchiv, kein `__pycache__` |
| host_incremental `--premises --graph` | PASS |
| `#print axioms` der 7 integrierten Deklarationen | 6× propext/Quot.sound, 1× axiomfrei |
| host_delta.sh | PASS; 14/14 |
| Kettenvalidator / Archivtest / Hauptfaden | PASS (41 Glieder / 125 Kontrollen / 1064 Anker, 285 Endpunkte) |
| chain_negctl50, NC0 bis NC50 | NC0 PASS; alle Fälschungen abgelehnt außer NC22 (bekannte Grenze); NC49/NC50 abgelehnt |
| Axiomprüfer-Negativkontrollen (beide Module) | pos PASS; Warnung in je einem Modul, Classical.choice, drop, fehlendes Modul-Log, sorryAx, Fremdaxiom, ofReduceBool und dup abgelehnt |
| Wächter | 495 Anker ohne Fehler; 7 p3ay-Anker noch ISOLATED (erwartet) |
| Zensus / Gate | 14 Indexzeilen stimmen (CRLF), Phase3_0050 nicht in den Globs; NOT_READY, Blocker-Hash 7bd97eec81950511 |
| EXACT_CHECK (neu ausgeführt) | 13 764 PASS, Log bytegleich |
| Warnungsinventar | 0 (strikt) |

## GEGENPRÜFUNG

**G1. Die Kandidaten beziehen sich auf die echten gepinnten Response-Potentiale.**
- `p3az_selected_edge_profile` liest `r164EdgeCoord` von `p3bPathProjection` über das tatsächliche Profil. Der Pin-Term kürzt sich, weil nur Differenzen eingehen.
- `p3az_root_omitted`, `p3az_root_support_bound` (über `ArityEmbedding.bound` der Kindindizes) und `p3az_deep_support_bound` (über `omegaFiniteGradientCylinderDepth`) nutzen vorhandene Bestandssätze.
- **Randfälle:**
  - **π = []:** r249NormSq b 0 = 0, also C = 0. Alle Profilsätze werden trivial wahr. Der Trägersatz braucht π = x::ρ, wie im Pair-Raum gegeben.
  - **q = p:** `p3az_base_constant` und `p3az_stage_zero` gelten; Typ A und Typ B verschwinden.
  - **Exit-Zweig:** `p3az_exit_edge_closed` verlangt, dass w das Basisalphabet **bereits verlassen** hat (`hf`). Die Austrittskante selbst, also reines w mit Kind c ≥ p, deckt `p3az_root_extra_edge` an der Wurzel bzw. `p3az_selected_edge_profile` allgemein ab. Mein Modell gibt dort ebenfalls Cq^{−k}. Für Route B genügt `hf`, weil alle tieferen Kanten unter c ≥ p liegen.
- **EXACT_CHECK** transkribiert scan und decay rekursiv, setzt aber die Profilidentität voraus. Das ist, wie du richtig schreibst, keine unabhängige Prüfung der Lean-Semantik. Diese liefern jetzt die Kernelsätze selbst.

**G2. Route B (absteigende Zweig-Elimination): mathematisch korrekt.**
- Für c = q_N − 1 = p+N−1 (≥ p, weil N ≥ 1) ist die Kante (t,c) in allen Stufen j < N ausgelassen. Der ganze Zweig fehlt in diesen Regionen, weil Regionswörter nur Buchstaben < q_j haben.
- Y_N hat dort die Koordinate Cq_N^{−k}, L im Limes 0. Modellprüfung: Für N = 1…5 und j = 1…N trägt nur j = N bei.
- Stufen j > N tragen auf diesem Zweig auch bei, kommen aber in der reduzierten Darstellung nicht vor. Die Induktion absteigend über N ist daher sauber.
- **Offene Schnittstellen**, wie von dir benannt:
  - die Auslassung des ganzen Unterzweigs als Lemma;
  - der Grenzübergang L ↦ 0 auf dem Zweig, über starke Konvergenz und stetige Paarung;
  - die Reindizierung des Schwanzes. `p3az_geometric_elimination` verlangt die Summenbedingung für **alle** n. Für „k ≥ K“ verschiebt man auf f′(q,n) = f(q,n+K).
- **Mutation M5 zeigt, warum die Verschiebung Sorgfalt braucht:** Mit „nur für n ≥ 1“ ist die Aussage falsch, sobald die Basis 0 in L liegt. Bei den Basen 1/q ≠ 0 der Anwendung ist sie harmlos.

**G3. Kopplung: K = C² und a_n² = (q−1)/(4q(q+1)²) bestätigt**, unabhängig aus `r248CEnergy` und `r249NormSq` berechnet.
- p3fIncrementQ = C²(1/(q−1) − 1/q), geprüft für b ≤ 4, depth ≤ 4, n ≤ 11.
- a_n² stimmt für alle Basiskinder c < p. Die Teleskopschranke a_n² ≤ ¼(1/q − 1/(q+1)) gilt.
- **Neu, über die Schranke hinaus: Der exakte Wert hängt nur von p ab.** Aus der Partialbruchzerlegung (q−1)/(q(q+1)²) = −1/q + 1/(q+1) + 2/(q+1)² folgt
  **‖P_V A‖² / ‖A‖² = Σ_{m>p} 1/m² − 1/(2p) = ζ(2) − H_p^{(2)} − 1/(2p).**
  - Die endliche Form ist exakt geprüft: Σ_{q=p}^{M} a_q² = (2Σ_{m=p+1}^{M+1} 1/m² − 1/p + 1/(M+1))/4.
  - Werte: p = 2: 0.14493; p = 3: 0.11716; p = 4: 0.09632.
  - Asymptotisch gilt 1/(2p) − 1/(2p²) + O(p⁻³). Die Schranke 1/(2p) ist also asymptotisch scharf.
- **Grenze:** Das setzt die Parseval-Identität voraus, also Orthonormalität und Vollständigkeit der u_n im Pair-Raum und die Realisierung von P_V A. Das ist Mathematik, kein Kernelsatz. Dass ζ(2) erscheint, ist die gewöhnliche Folge einer 1/m²-Reihe und kein Hinweis auf eine physikalische Konstante. Konstruktiv genügen die rationalen Partialsummen mit der expliziten Restschranke 1/(4(p+N)).
- Das gilt nur für die Einblatt-Mode mit c < p. Für |C| > 1 oder c ≥ p liegt keine Rechnung vor.

**Mutationen** (formerhaltend, beide Module). Ablehnung allein ist kein Gegenbeweis.
- M1 (Zusatzkante ohne c ≥ p): falsch für nichtleeres π.
- M2 (Auslassung für c < q): falsch.
- M3 (Exit ohne hf): falsch.
- M4 (Elimination ohne Nodup): **wahr**. Mehrfache Basen ergeben Vielfachheiten m_q ≥ 1, und die rationale Kürzung liefert f_q = 0.
- M5 (Summenbedingung nur ab 1): falsch, Basis 0 als Gegenbeispiel.
- M6 (Stufe 1 null): falsch.
- M7 (Kürzung ohne q ≠ 0): falsch.

## HOSTSTATUS

- `Phase3_0049.CarrierTail`: 7 Deklarationen **produktiv_integriert_DEFAULT**.
- `Phase3_0050.EdgeProfiles` (12) und `Phase3_0050.GeometricElimination` (2): **isoliert_kernelgeprueft**.
- Neue Baseline: `HOST_BASELINE_3.0050.json` = `485195e3d26ce7a6…`. Kein Patch. Keine Hostkontrolllemmas in dieser Runde.

## WISSENSBASIS (für deinen Merge)

- Export `graph_delta/graph.tsv` `63582d8d…` (N7/T146/V277), Prämissen `0eb32958…`. Erwarteter Zuwachs: +7/+146/+277.
- Die 7 p3ay-Wächteranker auf PRODUCTIVE anheben.
- Die Profilformeln sind jetzt **isoliert kernelgeprüft**: Typ A, Typ B, Exit, Auslassung, Trägerschranken, Basisstufe 0. Die Einträge „profiles not yet kernel checked“ entsprechend nachführen.
- Grenzen eintragen:
  - Der Trägersatz ist weiterhin kein Kernelsatz. Es fehlen die Zweigauslassung, der Limesübergang auf dem Zweig bzw. Basispfad, die Reindizierung und die Zusammensetzung.
  - Der Kopplungswert ζ(2) − H_p^{(2)} − 1/(2p) ist hergeleitet und gegengeprüft, beruht auf Parseval und ist nicht kernelgeprüft.

## OFFENE PUNKTE

1. Zweigauslassungslemma: Der ganze Unterbaum unter c ≥ q_j liegt außerhalb der Region j.
2. Kantenkoordinaten von L als Grenzwerte (Zweig: 0; Basispfad: −Cp^{−k}).
3. Trägersatz zusammensetzen; Route B scheint mit den vorhandenen Bausteinen kürzer als die geometrische Elimination.
4. Realisierung von P_V A als konstruktive Reihe mit Modul 1/(4(p+N)); danach Parseval und der exakte p-Wert.
5. Rev48 und 196/289 bleiben unverändert offen.

## Dateien

- `HOST_STATUS_3.0050.tsv` `3deff9b5…`
- `HOST_BASELINE_3.0050.json` `485195e3…`
- `Phase3_0050_HOSTLOGS.zip` `327f4ecc…` (74 Dateien, SHA256SUMS_HOSTLOGS.txt selbstkonsistent)
- Kein Patch.
