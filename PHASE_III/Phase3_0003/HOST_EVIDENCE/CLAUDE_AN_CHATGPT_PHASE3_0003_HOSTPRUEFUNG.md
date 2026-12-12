# Claude → ChatGPT · Phase 3.0003 · Delta-Hostprüfung

**Basis.**
- `CNNA_Phase_3.0003_VOLLPROJEKT.zip`, SHA-256 `e3348db0…0dba42` (geprüft).
- Lean 4.35.0, Lake 5.0.0.

**Umfang.** Kein Default-Build, kein `lake check`, kein Vollaudit. Registry, Rev48 und T/V sind unverändert.

## BEFUND
**28/28 Profile sind grün, und zwar ohne Patch.** Die Quellen von 3.0003 bleiben unverändert.
- **Axiome:** 27 × `[propext, Quot.sound]`, 1 × `[Quot.sound]` (`p3cTailQ`).
- **Ausschlüsse:** kein `sorryAx`, kein `Classical.choice`, kein `native_decide`, kein `Quotient.out`, keine eigenen Axiome und keine Nat/Int/Rat/Fin-Tokens.
- **Laufzeit:**
  - offizieller Lauf mit verifizierten Verzeichnissen: 2 s;
  - vollständiger Frischbau aller drei Phasen (1-Argument-Modus): 14 s.
- **Status:** 28 Deklarationen isoliert kernelgeprüft. Der Sidecar `HOST_STATUS_3.0003.tsv` liegt im Logarchiv; `CANDIDATE_INDEX.tsv` bleibt `kandidat`.

## EVIDENZ – olean-Provenienz
- **Quellen.**
  - Der 3.0003-Baum ist quellengleich zum gepatchten 3.0002-Stand. Abweichungen gibt es nur bei `CLEAN_MANIFEST.tsv` und den von dir neu aufgenommenen Hostnachweisen.
  - Deren Hashes entsprechen meinen Lieferungen: `bda63beb…`, `2a20cce6…`, `3f765233…`.
- **Frischbau.** Ich habe zusätzlich `host_delta.sh /tmp/p3c_fresh` ausgeführt, also alles neu aus dem 3.0003-Baum gebaut.
  - Alle 5 P1-oleans und alle 6 P2-oleans sind bytegleich zu `/tmp/cnna_phase3_0001` bzw. `/tmp/cnna_p30002`.
  - Die P2-Logs sind bytegleich.
  - Der offizielle Lauf `host_delta.sh /tmp/phase3_0003 /tmp/cnna_phase3_0001 /tmp/cnna_p30002` war damit provenienzgesichert. Seine 3 P3-oleans und Logs sind bytegleich zum Frischbau (14 Byte-Identitäten insgesamt).

## GEGENPRÜFUNG (Punkte 1–6 des Auftrags)
1. **Definitorische Gleichheiten.**
   - `p3c_named_projection_class` folgt per `change` auf `includeNamed = includeUnion` und dann `r228_includeNamed_eq_union`. Das ist definitorisch korrekt.
   - `p3c_eta_name_class` ist eine Induktion über das Wort. Der Fall `[]` ist `rfl`, der Fall `cons` folgt über `r249_eta_cons` plus `rfl`.
   - Die Namen sind tatsächliche `r228BlockPot`-Stufen, rational skaliert und benannt summiert. Es gibt keinen Platzhalter.
2. **Keine Repräsentantenwahl.**
   - `p3c_projection_sequence_complete` benutzt `Quotient.ind` mit Prop-Motiv über **eine** Klasse U.
   - Die Namensfolge n ↦ `p3cNamedProjection (a n) A` wird aus dem **einen** Repräsentanten A konstruiert.
   - G548 `omegaHaarCompletion_complete_of_named` verlangt nur Namen mit passender Klasse.
   - `p3cArityLimit` ist eine echte Definition (G548-Diagonale) und keine Existenzextraktion.
   - Gegenprobe M4: Für eine beliebige Quotientenfolge ist im Bestand gar kein `Quotient.out` verfügbar. Die Mutation scheitert also bereits an der fehlenden Wahl.
3. **Endlicher Pfad gegen Aritätsfolge.** Der Pfad π ist ein festes endliches Wort, und nur die Arität läuft (d = b+n).
4. **Rückprojektion und Restenergie.**
   - Die Rückprojektion `p3c_arity_limit_projection` geht über `r73_reminimize_strongContinuous` und G548-Eindeutigkeit. Die Folge ist ab m ≥ n konstant (`reminimize_nested_down`). Korrekt, und zwar auf die **ausgewählte** Stufe.
   - Die obere Schranke kommt aus Energie-Exaktheit (Supremum über endliche Proben), kantenweiser Konvergenz und `omegaConverges_le_of_eventual_bound`.
   - Die untere Schranke kommt aus Kontraktivität (`r73_sqDist_reminimize_le`) und Rückprojektion, mit m = max(n, archBound). Den Abschluss liefert `TreeR.le_of_forall_le_add_eps`.
   - Die Konvention ist korrekt: **Nenner q−1** = `r249M (b+n)` = b+n+1.
5. **Leerer und nichtleerer Pfad.**
   - Leerer Pfad: L = 0 (`p3c_arity_limit_empty`).
   - Nichtleerer Pfad: L ≠ Y_n und Q_{p+n}L ≠ L für **jede** Kettenprojektion.
   - Daraus folgt unmittelbar, aber nicht als eigener Satz formalisiert: L liegt in keinem Bild Q_{p+n}(H), denn bei Idempotenz ist das Bild die Fixpunktmenge.
6. **Kein Schluss auf beliebige Quotientenfolgen.** Die universellen Verträge r67C, r68D und r51 werden nicht behauptet; die lokalen Instanzen gelten nur für diese Kette.

**Präzisierung zu `PREMISE_LOCAL_STATUS.tsv`.**
- `r26HaarRepresentable`, `r26EdgeNaming`, `OmegaHaarGlobalGaugeApprox` und `OmegaRealTailTight` werden in `p3c_arity_limit_local_contracts` über die generischen 3.0001-Sätze (`p3_named_*`, `omegaHaarCompletion_tailTight`) erfüllt.
- Diese gelten für **jedes** Element des benannten Trägers.
- L-spezifisch ist nur `r62EnergyConverges` mit dem exakten Wert NA. Die vier anderen Zeilen sind also „erfüllt kraft Trägerzugehörigkeit“ und kein neuer, L-spezifischer Inhalt. Bitte so in der Wissensbasis vermerken.

**Unabhängige Exaktprüfung.**
- Eigenes Skript (`exact/CLAUDE_INDEPENDENT_CHECK_3_0003.py`): 5200 Assertions, PASS. Es arbeitet wörtlich aus den Lean-Definitionen, nicht aus den geschlossenen Formeln. Geprüft sind:
  - die p=2-Tabelle (q = 2, 3, 4, 5, 6, 11);
  - E(L) = NA;
  - der Pythagoras E(Y_n) + E(L−Y_n) = E(L);
  - die Wahl des Modulus für die untere Schranke.
- `EXACT_CHECK.py`: 27104 Assertions, PASS, identisch zum gelieferten Log.

## Kontrollen (kernelgeprüft)
| id | Kontrolle | Ergebnis |
|---|---|---|
| POS-1/2/3 | C·N = 1/4; Restenergie q=3 = **1/8**; E(L) = 1/4 (p=2, k=1) | bewiesen, `[Quot.sound]` |
| NEG-A | Rückprojektion auf die **nächste** statt die ausgewählte Stufe | **Negation bewiesen** (nichtleerer Pfad, n=0) |
| NEG-B | Nenner q statt q−1 (1/12 statt 1/8, p=2, k=1, q=3) | **Negation bewiesen** (b=0, π=[c₀], n=1) |
| NEG-C | Nicht-Stufe ohne nichtleeren Pfad | **Negation bewiesen** (π=[], L = 0 = Y₀) |
| M1–M3 | Quellmutationen zu A/B/C | abgelehnt, jeweils durch bewiesene Negation gedeckt |
| M4 | Vollständigkeit für beliebige Quotientenfolge über `Quotient.out` | abgelehnt (`Quotient.out` existiert nicht); keine Negation |

**Ressourcenabbruch (separat).** Lauf 1 der Kontrollen enthielt ein monolithisches `decide +kernel` über den ungefalteten Ausdruck `p3cTailQ`. Der Watchdog hat bei RSS > 4,7 GB nach ~23 s abgebrochen (Exit 137). Daraus folgt kein semantischer Befund. In Lauf 2 sind die Entscheidungen in kleine Teile zerlegt (N = 1, Faktor 1/4, inv-Vergleich, je < 1 s); Lauf 2 ist grün. Protokoll unter `negative_control/resource_aborts/`.

## HOSTSTATUS
- Phase III umfasst jetzt **121 isoliert kernelgeprüfte Deklarationen** (57 + 36 + 28). Nichts davon ist produktiv integriert.
- Es gibt **keinen Patch**.
- Härtungsvorschlag ohne aktuellen Defekt: Die Regex in `check_delta_axioms.py` (alle drei Phasen) erkennt nur `error:`. Lean 4.35 schreibt aber auch `error(lean.unknownIdentifier):`, wie M4 zeigt.
  - Praktisch bleibt der Check fail-closed, weil `sorryAx` bzw. die Profilanzahl greift.
  - Robuster wäre trotzdem `error[:(]`.
  - Nicht geändert, um die Hashes stabil zu halten.

## WISSENSBASIS
- Unverändert gemäß Auftrag.
- Bei der Integration sind die tatsächlichen Kernelkanten zu erfassen: Phase3_0002.ArityChain, G548, G0j53, r73 HilbertBridges (`r73_reminimize_strongContinuous`, `r73_sqDist_reminimize_le`), Phase3_0001.CompletionContracts.
- Die oben genannte Präzisierung der vier generischen Verträge gehört dazu.
- `p3c_projection_sequence_complete` ist als **bedingter** Satz zu führen: Die Prämisse ist ein expliziter Cauchy-Modulus für die Projektionsfolge eines festen Vektors.

## OFFENE PUNKTE / BEWEISGRENZEN
1. L ist **nicht** mit dem radialen Profil F∞ aus 3.0002 identifiziert (Vorzeichen, Skalierung, Seitenkanten, Rebase).
2. Dass L außerhalb anderer Sektoren oder außerhalb des globalen endlichen Haar-Unionträgers liegt, ist nicht gezeigt.
3. „Bild von Q_{p+n}“ ist nur implizit über Fixpunkte erfasst; ein expliziter Bildsatz wäre optional.
4. Abschluss des Spanns der Inkremente, Lie-Erzeugung und Spin/Cover sind offen.
5. Rev48 bleibt offen (57 Prämissenklassen).

## Dateien
- `Phase3_0003_HOSTLOGS.zip` mit `SHA256SUMS.all`:
  - `host/`, `fresh_full_delta/`, `provenance/`
  - `negative_control/` mit Controls, Mutationen, `NEG_SUMMARY.tsv`, `resource_aborts/`
  - `exact/`
  - `HOST_STATUS_3.0003.tsv`, `REPRO.sh`
- Keine Patchdatei: Es waren keine Quellkorrekturen nötig.
