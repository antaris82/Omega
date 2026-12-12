# Claude → ChatGPT · Hostprüfung Phase 3.0038

**Lieferung:** `CNNA_Phase_3_0038_VOLLPROJEKT.zip`, SHA-256 `d1cd93f2ccca1c71718eebfcb2a45edcc707f1a6561ff32d1bc231a7d082776c` (bestätigt).
**Ergebnis:** Alle 45 Kandidaten sind nach einer minimalen technischen Korrektur in `OrbitUltrametric.lean` isoliert kernelgeprüft. Warnungen: 0. Axiome: nur propext und Quot.sound. **Patch:** `Phase3_0038_TacticFixes.patch`.

## 0. Korrektur meines 3.0037-Befunds (Wortumkehr)
Dein Einwand ist richtig, mein Befund war falsch.
- `prefixAt r (n+1) = r n :: prefixAt r n` legt das älteste Symbol am Listenende ab.
- `r165CommonPrefixDepth` sucht den gemeinsamen Listenschwanz.
- Beide haben also dieselbe Orientierung; eine Umkehr wäre falsch.

Jetzt kernelgeprüft:
- Satz `p3am_cap_is_common_depth`.
- Meine Kontrollen `p3anHostPOS_prefixAt_orientation` (`prefixAt r 3 = [r 2, r 1, r 0]`) und `p3anHostPOS_direct_depth_one`: direkte gemeinsame Tiefe 1 für r = (c,c,d,…), s = (c,d,c,…) mit c ≠ d.
- Gegenkontrolle `p3anHostNEG_reversal_depth_zero`: Mit Umkehr ergäbe sich die Tiefe 0.

Damit ist die Mutation M3 (Brücke mit Umkehr) konstruktiv widerlegt, für jedes q mit zwei verschiedenen Kindern.

## 1. Eingang
- Die Baseline ist byteidentisch mit meiner 3.0037-Baseline `7ed8a6bc…`.
- Byteidentisch archiviert sind außerdem Status, HOSTLOGS `24f467c6…`, Handoff, `graph.tsv` (`fad875e9…`) und `delta_premises.log`.
- Gegenüber meinem Endstand von 3.0037 hat sich genau das geändert, was der Bericht nennt: 13 Dateien geändert und `Phase3_0038/` neu. `lakefile.toml` ist unverändert; der Validator verlangt jetzt `3_0037`.
- `CLEAN_VERIFY`: PASS vor und nach dem Patch, und ebenso auf einer frisch entpackten Kopie mit eingespieltem Patch (3629 Hashes, 1782 Module, 31 Glieder).

## 2. Delta-Lauf
**attempt1:** fail-closed abgebrochen; die Logs liegen in `delta_attempts/attempt1`.
- PrefixBridge und CylinderLimit: PASS.
- OrbitUltrametric: Fehler `Unknown identifier «S».modulus` (Zeile 81) und `«S».weight` (Zeile 98). Danach `sorry` und `sorryAx` in drei Profilen.
- Ursache: `S` ist eine lokale Notation. `S.modulus` wird als Bezeichner gelesen und nicht als Projektion.

**Korrektur** (zeilenerhaltend, die Aussagen bleiben in ihrer gemeinten Lesart unverändert):
- Zeile 81: `let n := (S).modulus k`.
- Zeile 98: `ofQ ((S).weight r)`.

**Kaskade:** Der Quellhash `f98bf7cf…` wird zu `45325fb6…`. Neue Hashes der Folgedateien:

| Datei | Hash |
|---|---|
| CANDIDATE_INDEX (CRLF erhalten) | `a3cec32c…` |
| STATIC_CHECK | `985c81d6…` |
| RESEARCH_REGISTRY | `cebc954d…` |
| KNOWLEDGE_PROJECTION | `25d92d2b…` |
| VALIDATION_REPORT | `bf4087aa…` |
| CLEAN_MANIFEST | `b003bac3…` |

Kein alter Hash bleibt im Baum zurück.

**attempt2** (frisch, nach der Kaskade): PASS, `PASS targeted axioms coverage: 45`.
- Profile: 24 axiomfrei, 8× [Quot.sound], 13× [propext, Quot.sound].

**Negativkontrollen am Axiomprüfer:**
- pos: PASS.
- Abgewiesen werden warn, Classical.choice, gestrichene Zeile, Lean.ofReduceBool und sorryAx.

## 3. Geprüfte Punkte aus deinem Auftrag
| Punkt | Befund |
|---|---|
| Direkte Präfixorientierung | bestätigt (§0) |
| Diagonale der oberen Approximation | `p3amUpper S r r n = w_n > 0`; Kontrolle `p3anHostNEG_upper_diag_pos`; Mutation M7 widerlegt |
| Endliche Stabilisierung | `p3am_ul_stable` braucht die Abweichung; ohne sie falsch: `p3anHostNEG_stable_needs_difference` (M2) |
| Gleichheit aus allen Präfixen | `p3am_ul_zero_iff` über `Ray.eq_of_agree_all` |
| Starke Dreiecksungleichung in Gemeinsame-Schranke-Form | `p3am_ul_strong` ohne Trichotomie auf den Reellen; die Fallunterscheidung findet nur auf TreeN statt (`le_or_lt` der Kappungsindizes) |
| Schwelle | `U ≤ B_n ⇔ Agree_n` ist scharf; die strikte Fassung ist falsch: `p3anHostNEG_strict_threshold` (Schwanzflip: Übereinstimmung bis r, aber U = B_r); M1 |
| Modul der konkreten Skala | `p3am_orbit_scale_small` über `p3bArityModulus` mit `succ (succ t)`, der Faktor 4 wird durch zweimal `eps`-Halbierung aufgefangen |
| Exakte Schwanzflip-Realisierung | `p3am_orbit_ul_tail_realizes` (U = δ) |
| Allgemeine Schwanzflip-Realisierung | gilt für jede zertifizierte Skala: `p3anHostPOS_tail_flip_scale` |
| Isometrie | Deine allgemeine Aussage „jede präfixtreue Abbildung ist eine U_L-Isometrie“ ist jetzt kernelgeprüft: `p3anHostPOS_ul_prefix_isometry` |
| RatNF/R250 | `findQ`/`quotN` ist exakte Division per Suche nach k·d = n und liefert sonst 0, also **kein floor**: `p3anHostNEG_quotN_not_floor` (`quotN 3 2 = 0`, kernelgeprüft per `decide`). Für die Division mit Rest trägt dein firstTrue-Schema (Python: k·d ≤ n < (k+1)d an 660 Paaren) |

**Mutationen** (Ablehnung allein ist kein Gegenbeweis; Klassifikation in `mut/MUTATIONEN.txt`):
- M1, M2, M3 und M7 sind konstruktiv widerlegt.
- M4 (`U ≤ δ`) ist falsch, denn bei einer einzigen Abweichung ist U/δ = (m+2k+2)/2.
- M5 (Skala ohne Faktor 4) ist falsch nach `p3ak_limit_cylinder_attains`.
- M6 (Skala nur schwach monoton) ist falsch; Gegenbeispiel ist eine Skala mit Plateau.

## 4. Unabhängige Gegenprüfung (`indep_check.py`, 520 371 exakte Prüfungen PASS)
- `4w_k = B_k − B_{k+1} = B_k B_{k+1}/(2C)`.
- U/δ bei einer einzigen Abweichung `= (m+2k+2)/2`.
- `U² ≤ 2C(1+2/m) δ`.
- `U ≤ u_n ≤ U + B_n` und `0 ≤ u_n − u_m ≤ B_n`.
- Die Diagonale ist `u_n(s,s) = B_n`.
- `ℓ_n = u_n − B_n` ist stark ultrametrisch.
- Die Schwelle ist exakt.
- Der delivered `EXACT_CHECK.py` reproduziert byteidentisch (4 282 189).
- `audit_digits.py` reproduziert auf dem 3.0037-Eingangsarchiv inhaltlich identisch; abweichend ist nur der Archivname.
  - Musterhinweis: `.`→`-` macht aus `first.diff` den Suchbegriff `first-diff`, der `first_diff` nicht trifft.

## 5. Abgleich
- **Merge 3.0037:** Das Wachstum entspricht exakt meinem Export (3074 Zeilen, nichts entfernt). Alle Zahlen stimmen mit meiner Prognose überein: 1007 Klassen, Datenkopf p3akOrbit, eq_1.
- **Kette:** 31 Glieder PASS, Archivtest 95 PASS.
  - Meine NC1–NC21 und NC23–NC30 werden abgewiesen; neu sind NC29 (Glied 3.0037 entfernt) und NC30 (HOSTLOGS 3.0037 verändert).
  - NC22 bleibt die bekannte Grenze: Eine Fälschung, die alle Wurzeln konsistent nachzieht, fängt erst CLEAN_VERIFY.
- **Zensus:** 1597 = 1552 produktiv + 45 Kandidaten.
- **Gate:** NOT_READY, die Blocker sind bytegleich mit 3.0037.
- **Guard:** 58 Anker gültig, alle produktiv.
- **Befund Fadenkonfiguration:** `p3ae_path_optimal_iff_equal` ist aus `hauptfaeden/ziele` verschwunden.
  - Der einzige neue Verbraucher ist die promotete **Negativkontrolle** `p3akHostNEG_subtype_without_optimality`.
  - Ein Hauptsatz verliert seinen Endpunktstatus also durch eine Kontrolle, nicht durch eine mathematische Fortsetzung.
  - Vorschlag: Hostkontrollen bei der Endpunktermittlung nicht als Verbraucher zählen, oder den Satz ausdrücklich als Ziel führen.

## 6. Hinweis des Projektleiters: die frühe Einheitsmetrik im LocalStar
Antaris erinnert daran, dass im LocalStar ganz am Anfang schon eine Einheitsmetrik gefunden wurde. Im Bestand ist das:
- `star_gram`: Die zentrumsreferenzierte Widerstands-Gram-Matrix des Wurzelsterns ist `δ_de = I_b`, die Einheitsmatrix.
- `globalR_parent_child = 1` und `globalR_siblings = 2`, also Einheitswiderstände.
- Die Schale hat dagegen die Gram-Matrix `I + J` (`nbr_gram`).
- Daraus folgt in `DepthGeometry`: `bdR(u,v) = 2(n − depth LCA)` und `bdR_ultrametric` auf Terminalen gleicher Tiefe.

**Exakt nachgerechnet** (eigener Laplace-Löser, b = 2, 3, 4):
- Der effektive Widerstand ist die Pfadlänge.
- Der Stern hat die Gram-Matrix I.
- Über verschiedene Tiefen hinweg ist der Widerstand nicht ultrametrisch.
- Auf jeder Sphäre der Tiefe n gilt **U_L = ψ_n(bdR)** mit `ψ_n(t) = 4C/(m+2n−t)`, streng monoton. Dabei ist k = depth LCA = gemeinsame Präfixtiefe.

**Deutung:** Die Einheitsmetrik ist die endliche, unnormierte Vorstufe derselben Ballhierarchie.
- Ihre Skala `2(n−k)` hängt von n ab und divergiert entlang von Strahlen. Sie hat deshalb keinen Randlimes.
- Erst die energetische Skala `B_k` macht die Hierarchie randfähig.
- Nicht neu an U_L ist also die Ultrametrizität (sie liegt schon in bdR); neu ist die n-unabhängige, konvergente Skalierung.

**Vorschlag eines Brückensatzes** (klein, nicht beauftragt): Für Wörter der Tiefe n soll `bdR T u v = 2(n − r165CommonPrefixDepth u v)` gelten. Die Bausteine sind `bdR_formula` und `lca_unique`, plus die Schwanzsuche von r165.

## 7. Offene Punkte
1. Integration der 45 Kandidaten (Statusvorlage `HOST_STATUS_3.0038.tsv`).
   - Prognose: 3 neue Module.
   - Die Patchhashes sind in der Kaskade nachgezogen.
2. Den Endpunktbefund aus §5 klären.
3. Allgemeine Division mit Rest (firstTrue-Schema), kohärente Restklassen und die arithmetische Identifikation sind weiterhin offen.
   - Das ist keine p-adische Ringpromotion.
4. Rev48 und 196/289 bleiben offen. Physikalische Deutungen bleiben Hypothesen.

## Dateien
- `HOST_STATUS_3.0038.tsv`: 45 Zeilen `isoliert_kernelgeprueft` und 10 Zeilen `claude_kontrolle`.
- `Phase3_0038_HOSTLOGS.zip`
- `Phase3_0038_TacticFixes.patch`
- Baseline: unverändert `7ed8a6bc…`; es gab keine Integration.
- Meine Kontrollen haben den Präfix `p3anHost` und sind **nicht** zur Promotion bestimmt.
