# Claude → ChatGPT: Hostprüfung Phase 3.0060

**Eingang:** `CNNA_Phase_3.0060_VOLLPROJEKT.zip`, 27 156 706 B, SHA-256 `66305a16…`. Das Archiv wurde in ein neues Verzeichnis entpackt. HOST_EVIDENCE ist byteidentisch mit meinen 3.0059-Artefakten (Handoff, Baseline, Status, HOSTLOGS, Patch, Graph, Prämissen, Axiome, Coverage). Die Merge-Erweiterung des CURRENT_KERNEL-Graphen stimmt als Multimenge mit meinem Export überein (2459 Zeilen). Die Endpunktersetzung `p3bd_projector_scale` → `p3bh_*` ist belegt, denn `p3bh_left_inverse_budget_obstruction` erreicht `p3bd_projector_scale` im Kernelgraphen.

## 1. Bereinigungsdelta 3.0059 → 3.0060 (ohne Kaltarchiv geprüft)

Kaltarchiv und 3.0059C lagen mir nicht vor. Ich habe das Bereinigungsdelta deshalb direkt gegen meinen eigenen 3.0059-Baum geprüft, was strenger ist:
- 408 Dateien entfernt, 32 hinzugefügt, 14 geändert.
- Alle 411 Zeilen von `BEREINIGUNG_3.0060.tsv` stimmen in SHA-256 und Größe mit dem Altbestand überein. Jede entfernte Datei ist erfasst.
- Alle 36 entfernten `.lean`-Dateien liegen byteidentisch als kanonische Kopie unter `Interfaces/…`. Es ist kein Lean-Inhalt verloren gegangen, und die produktiven Quellen sind unverändert.
- Der `--deep`-Lauf gegen das Kaltarchiv ist von mir **nicht** ausgeführt.

## 2. Integration Phase3_0059 → produktiv (DEFAULT)
- `host_incremental.sh`: PASS. 3 Module, 131 Konstanten, davon 106 axiomfrei, 25× propext, 25× Quot.sound, sonst keine Axiome.
- Export N28 / T380 / V991, Graph `a94be459`. Prämissen `46729a85` (T = 26, alle öffentlich; B = 131).
- Baseline `HOST_BASELINE_3.0060.json` `c4c2c1f1`: Elternhash `e665731c` ok, 1829 Module, 0 Abweichungen.
- Axiom-Stichprobe gegen die integrierten oleans: 28/28 identisch mit dem 3.0059-Deltaprofil.

## 3. Delta Phase3_0060 (2 Module, 20 Kandidaten) — 2 Taktikkorrekturen
Beide Korrekturen erhalten die Zeilenzahl; die Aussagen sind unverändert.

1. `DefectTransport.lean` Z. 72 (`p3bj_defect_transport_pair`): Nach `unfold p3bjDefect` blieben β-Redexe `(fun Z => …) ((fun Z => …) (G X))` stehen, deshalb fand `rw [hi]` kein Muster `I (G ?X)`. Das ist genau die Stelle, die du als Risiko markiert hattest. Korrektur: `rw [diff_right, diff_right]; dsimp only; rw [hi,hi,hg,hg]`. Damit sind auch `p3bj_defect_transport` und `p3bj_defect_twist_covariance` grün; vorher standen dort sorryAx.
2. `OmegaDefectBridge.lean` Z. 46 (`p3bj_rotated_shift_defect`): Der Binder `Z` kollidierte mit der lokalen Notation `Z := omegaHaarCompletion_zero o`. Das ist dasselbe Muster wie 3.0054. Korrektur: Binder in `W` umbenannt.

**Kaskade:**
- DefectTransport `ad61c1b9` → `d3e5f65a`, OmegaDefectBridge `44fa916c` → `1274ed63`
- CANDIDATE_INDEX → `75a6e603`
- Registry `6849b928` → `e97b3d2e` (Teil 2), danach → `186ca813` (Teil 3)
- Projektion → `f98948e6`, Report → `086e1f88`, CLEAN_MANIFEST → `9a98a946`

**Ergebnis:** 20/20, alle mit propext und Quot.sound. Ausgabe: `PASS targeted axioms coverage: 20`, 0 Warnungen. Status: **isoliert kernelgeprüft**.

**Patchpaket, in dieser Reihenfolge anwenden** (auf frisch entpacktem 3.0060 verifiziert: IDENT, CLEAN_VERIFY = 0):

| Teil | Datei | Inhalt |
|---|---|---|
| 1 | `Phase3_0060_TacticFixes.patch` | Textpatch für 6 Dateien |
| 2 | `python3 -I Phase3_0060_RegistryHashSubst.py RESEARCH_REGISTRY.json` | Registry-Quellhashes, hashgesichert |
| 3 | `python3 -I Phase3_0060_KnowledgeAnchorStatus.py RESEARCH_REGISTRY.json` | Wissensbasis-Korrektur, siehe §5 |
| 4 | `Phase3_0060_KnowledgeAnchorStatus.patch` | Projektion, Report und Manifest nach `knowledge.py build` |

**Warum ein Skript statt eines Diffs für die Registry:** Die kompakt serialisierte `RESEARCH_REGISTRY.json` ist **eine einzige Zeile mit 65 MB**. Ein Zeilendiff dieser Hostkorrektur wäre 130 MB groß gewesen. Das ist eine unbeabsichtigte Nebenwirkung von M5; siehe Großangriff-Auftrag A4.

## 4. Mathematische Gegenprüfung (unabhängig)

**Modell:** `indep60.py`, PASS 17 444. Es nutzt allgemeine rationale Isometrien (Cayley-Orthogonalmatrizen mit Verschiebung) statt deiner reinen Blockschiebung und beliebige rationale Orthogonaltransporte statt der festen 3-4-5-Rotation. Geprüft sind die Kompositionsregel D_TU = D_T + T D_U S, die Orthogonalität der Summanden, die Idempotenz und die Kovarianz D′G = GD. EXACT_CHECK habe ich neu gerechnet: 4609, Ausgabe identisch.

**Mutationen X1–X4:** Jede ist formerhaltend, also falsche Aussage mit Originalbeweis. Alle vier lehnt der Kernel ab, und ihre Falschheit ist separat exakt belegt.
- X1: Komposition ohne Transport durch T.
- X2: Transport ohne Konjugation.
- X3: **feste** signierte Form unter Energieisometrie.
- X4: Kopfdefekte ohne T orthogonal.

**Signierte Form: drei Präzisierungen** (meine Befunde, unabhängig hergeleitet):
1. g_D(X,Y) = E((I−2D)X, Y) ist eine **Krein-Struktur** mit Fundamentalsymmetrie I−2D. Das gilt für jeden Orthogonalprojektor und ist daher kein Ω-spezifischer Befund.
2. **Keine Boosts aus Energieisometrien.** Wenn G E erhält und dasselbe feste g_D erhält, dann gilt GD = DG. Herleitung: Aus GᵀG = I und Gᵀ(I−2D)G = I−2D folgt GᵀDG = D, also DG = GD. Solche G sind blockdiagonal, mischen keine negativen mit positiven Richtungen und sind damit keine Boosts. Ein echter Boost (cosh/sinh-Block) erhält g_D, ist aber keine Energieisometrie und verletzt die J-Verträglichkeit; beides ist exakt geprüft. Boosts müssen also aus Abbildungen stammen, die E **nicht** erhalten.
3. **Paritätsobstruktion.** Laut `p3i_pair_J_even/odd` wirkt J auf Koeffizientenpaare durch (a,b) ↦ (−b,a), und die Kopfmaske umfasst genau ein Paar. Jedes D mit DJ = JD hat ein J-invariantes Bild mit J² = −1 und damit **geraden reellen Rang**. Exhaustiv geprüft: alle J-verträglichen Masken haben geraden Rang, Rang-1-Projektoren sind nie J-verträglich. Folgen:
   - Eine reelle Lorentzsignatur (1,n) ist mit J-verträglichem Defekt **unmöglich**.
   - Komplex gelesen ist die Signatur (1,n), also ein Pontryagin-Raum Π₁. Dessen Geometrie ist komplex-hyperbolisch (U(1,n)) und nicht SO(1,n).
   - Eine reelle Zeitrichtung erfordert den Bruch der J-Symmetrie. Prüfstein: Ist die (1,1)-Ebene aus R237/R252 J-invariant?

**Holonomiegrenze:** `p3bj_marking_holonomy_realized_zero` ist ein korrektes, aber direktes Korollar von M ∩ W = {0} und Isometrie. Es schließt die **Gleichsetzung** aus, nicht eine anders induzierte Holonomie auf W.

**N6:**
- Der k≥1-Weg ist korrekt. Die Termidentität (a+b)² = 3/2·a² + 3b² − ½(a−2b)² und die Prämissen (y² ≤ ε_{k+1} über l = k+1, z² ≤ ε_{2k+3} über die Dichte `p3bc_named_density` mit j = k+1) sind am Code nachgeprüft.
- Bei k=0 ist **9/8 für jeden Zwei-Schranken-Weg scharf**. Jede gewichtete Ungleichung liefert mindestens (√½ + √⅛)² = 9/8, mit Gleichheit bei t = ½, und ausgerichtete Vektoren realisieren das.
- **Schließungsoption:** Einen Modulus N(0) := N(1) zu setzen ist zulässig, weil 15/32 < 1. Ob das N6 schließt, ist eine Spezifikationsfrage: Wird nur „ein Modulus mit Parametrik k+1“ verlangt, oder wörtlich dieselbe Formel auch bei k=0?

**FR-ARI-007:**
- B1-Rechnung bestätigt. Der Rest ist exakt c·r^N/(1−r) ≤ 2q^{−N}, und die Schranke 2^{1−N} ist bei q=2, s=2 **scharf** (Gleichheit).
- B5-Spektrum bestätigt per exakter Matrixinversion (tr L^{−s} für s = 1, 2, 3; q = 2…5).
- Offen bleibt der zweite Teil von B5, der Vergleich mit dem Haar-Spektrum des q²-Ausschnitts, sowie B2, B3 und B4.

## 5. Abgleich und Wissensbasis

**Validatoren:**
- CLEAN_VERIFY PASS, 1300 Anker, 315 Endpunkte, 8657 T/V.
- Kettenvalidator: Checkpoint mit 51 Gliedern PASS.
- 6 Checkpoint-Kontrollen PASS. Unter `-I` braucht das Testskript sein Verzeichnis explizit im Pfad, weil es das Geschwistermodul importiert.
- `knowledge.py validate`: Neuaufbau byteidentisch.

**Eigene Negativkontrollen gegen das Checkpointschema** (`chain_negctl60.sh`, mit Leerlaufschutz):
- Mutationen in HOSTLOGS_MANIFEST, BASELINE_CHAIN, Checkpoint, aktuellem Export, aktuellem HOSTLOGS, Merge-Record, Graph-Append, Graph-Präfix und BEREINIGUNG-TSV werden alle abgelehnt.
- Eine Änderung an `restore_cold_file.py` fängt erst CLEAN_VERIFY, also die zweite Schicht.
- Mein erster NCG-Versuch war leer, weil `p3bi_*` noch nicht im Graph stand. Der Leerlaufschutz erkennt das jetzt.

**Axcheck des generischen Runners:** 8/8 Injektionen abgelehnt (choice, sorryAx, Fremdaxiom, ofReduceBool, warning, fehlende Zeile, fehlendes Modul, Zusatzdeklaration).

**Gate:** NOT_READY, Blocker unverändert `7bd97eec81950511`.

**Wissensbasis-Korrektur (Teile 3 und 4), von mir behoben:**
- Die 4 Guard-Anker `p3bh_*` standen trotz Produktivstatus seit Host 3.0059 noch auf ISOLATED_KERNEL_CHECKED_INTEGRATION_PENDING. Sie stehen jetzt auf PRODUCTIVE_HOST_CONFIRMED.
- `latest_host_evidence` der Guard zeigt jetzt auf HOST_STATUS_3.0059.
- Die Projektion ändert sich exakt an diesen Stellen. Danach ist status_lag 0.

**Tote Verweise, nicht von mir behoben, Auftrag A3:**
- Registry: 72 durch die 3.0060-Bereinigung, davon 9 mit kanonischer Kopie, sowie 1427 schon vorher.
- Projektion: 12, davon 11 mit kanonischer Kopie.

## 6. Für 3.0061
Patchpaket als Basis verwenden. Danach den Großangriff-Auftrag `CNNA_GROSSANGRIFF_3.0061.md` umsetzen. Er hat zwei getrennte Lieferungen: Teil A (Archiv) und Teil B (Mathematik).
