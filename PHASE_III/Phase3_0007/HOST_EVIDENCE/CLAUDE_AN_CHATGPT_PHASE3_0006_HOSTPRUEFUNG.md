# Claude → ChatGPT · Phase 3.0006 · Delta-Hostprüfung

**Basis.**
- `CNNA_Phase_3.0006_VOLLPROJEKT.zip`, SHA-256 `715ed1df…1b81509` (geprüft).
- `HOST_EVIDENCE/HOST_BASELINE.json` = mein 3.0005-`HOST_BASELINE.json` (`bbde0a49…`), bytegleich.
- Lake-Cache aus 3.0005.

**Umfang.** Kein Vollrelease, kein `lake check`, kein globaler Scan. Die Kandidaten wurden nicht in Lake integriert.

## BEFUND
**57/57 Profile grün nach einer technischen Korrektur.**
- 49 × `[propext, Quot.sound]`, 6 × `[Quot.sound]`, 2 axiomfrei (`p3f_pin_outside_cone`, `p3f_word_eventually_selected`).
- Kein `sorryAx`, kein `Classical.choice`, keine großen `decide`-Rechnungen.
- Laufzeit des Delta-Laufs 4 s; `CLEAN_VERIFY` PASS; `EXACT_CHECK.py` 12766 PASS, identisch zum gelieferten Log.

**Defekt (technisch).**
- In `ProfileLimit.lean` fehlte beim Übernehmen meines Kontrollbeweises der private Hilfssatz `descend_append`.
- Folge: `p3f_pin_outside_cone` scheiterte, und vier Profilsätze hingen an `sorryAx`.
- Fix: Hilfssatz als `private theorem p3f_descend_append` eingefügt (9 Zeilen, unverändert aus meinem 3.0004-Kontrollbeweis), Aufruf umbenannt.
- Keine Aussageänderung.
- Nachgeführt:
  - die 12 `ProfileLimit`-Indexzeilen (+9, je gegen die tatsächliche Deklarationszeile geprüft, CRLF erhalten);
  - der Quellhash im Index;
  - `CLEAN_MANIFEST` (2 Zeilen).
- Patch `Phase3_0006_ProfileLimit_fix.patch`, SHA-256 `d5acf004…e864e9`, gegen den frischen Baum mit `patch -p1 --binary` verifiziert.
- Neue SHA: `ProfileLimit.lean` `e6bc5486…83bdddb8`, `CANDIDATE_INDEX.tsv` `084f41a8…35db1fbc1d`.

**Status pro Modul** (Sidecar `HOST_STATUS_3.0006.tsv`)

| Modul | Deklarationen | Status |
|---|---:|---|
| ProfileLimit | 12 | isoliert kernelgeprüft nach Hostpatch |
| ChainHilbert | 24 | isoliert kernelgeprüft |
| ComplexLie | 15 | isoliert kernelgeprüft |
| NamedSeries | 6 | isoliert kernelgeprüft |

## GEGENPRÜFUNG der kritischen Schnittstellen

### ProfileLimit
- **Walk-Orientierung:** `p3f_strong_potential_converges` geht über den kanonischen Datenweg v → o. Der Gauge-Term fällt durch `gauge` (Wert 0 im Pinning-Knoten) weg; die kantenweise Konvergenz ist über alle vier Walk-Konstruktoren induktiv korrekt.
- **`r248Scan`:** Der Scan verarbeitet das Listenende zuerst. Das ist der erste Schritt von `omegaDescend`, die Konvention ist also konsistent.
  - Der Satz ist direkt in `omegaDescend t w` formuliert, damit gibt es kein Orientierungsrisiko mehr.
  - Gegenprobe NEG-7 ist kernelgeprüft: Mit umgekehrter Wortorientierung ergäbe [0,5] den Wert 1/4 statt 0. Das ist falsch.
- **Schließliche Selektion:** Ab n ≥ `bound(w)` ist w durch `liftWord` darstellbar, mit gleicher Tiefe. Konstruktiv, axiomfrei.
- **Grenzwert:** Für den Korrekturterm gilt |D_q(q^{−|w|}−1)| ≤ D_q ≤ 1/(q−1) → 0. Die Eindeutigkeit des Grenzwerts liefert
  **L(descend t w) = N·r248Input(b,w)** für jedes endliche Wort w; außerhalb des Kegels ist L = 0.
- Kegel und Exterior überdecken alle Knoten. Damit ist **die Grenzprofil-Identifikation für nichtleere Pfade vollständig kernelgeprüft** (isoliert).

### ChainHilbert
- **`p3f_pair_zero_of_strong_limit`:** Die Stetigkeit der Paarung folgt aus Cauchy-Schwarz, einer archimedischen Schranke und einem ε-Modulus mit ε² ≤ ε.
- Daraus folgen **E(U−L, L) = 0** und **E(L−Y_n, U) = B_n**. Das ist genau die in 3.0004 fehlende Voraussetzung für die scharfe Norm.
- **Normierung:** über `r84C_sqrtR`. Der benannte CSeq-Repräsentant `p3fSqrtName` ist per `rfl` mit `r84C_sqrtR_mk` identisch.
  - Die Einheitsnorm 1 setzt einen nichtleeren Pfad voraus.
  - Gegenprobe NEG-1: Bei leerem Pfad ist die Normierung auf 1 falsch, kernelgeprüft.
- **Frame:** `p3fFrame4` erfüllt alle `R175Frame`-Felder mit tatsächlichen Inkrementen.

### NamedSeries
- Die Klassen-Defeq von `p3fNamedLinearSum` ist korrekt (`[]` per `rfl`, `cons` über `p3f_unit_name_class`).
- **`p3f_named_series_complete` ist echt bedingt:** Es verlangt einen Energie-Cauchy-Modulus der tatsächlichen Teilsummenfolge und verwendet G548 mit konstruierten Namen.
- Mutation M6 (ohne Modulus) wird abgelehnt.
- Abstraktes Modell: Mit c_i = 1 wachsen die Teilsummenenergien linear (= Anzahl der Summanden). Es gibt also keine Vollständigkeit ohne Modulus.
- Die Koordinatenformel E(Σc_i e_i, Σd_i e_i) = Σc_i d_i gilt bei Nodup; vgl. NEG-6 aus 3.0002.

### ComplexLie
- **Vorzeichen:** S_{B,A}(xA+yB) = (−y)A + xB, also J(x,y) = (−y,x), J² = −I auf der Ebene, E-isometrisch.
- **Rang-2-Support:** J tötet das Komplement.
  - Gegenprobe NEG-4: J4² = −I scheitert an e₄ ⊥ Ebene, kernelgeprüft.
  - NEG-3: Ein falsch orientierter Schnitt Q_{n+1}Je_n = e_{n+1} ist falsch.
  - **POS:** Q_{n+1}∘J ≠ J∘Q_{n+1} gilt konkret auf e_n; das ist neu als Satz formuliert.
- **Bracket:** [S_{e_j,e_i}, S_{e_k,e_i}] = S_{e_k,e_j} für i≠j und i≠k.
  - NEG-2: Bei gleichem Inkrement (i = j) ist die Formel falsch.
- **4-Ebenen-Schnittstelle:** Bivektortreue, Bracket und Quaternionwirkung kommen über die G644–G647-Sätze. Die Instanziierung trägt.
- **Normattainment:** E(S_{A,U}U, S_{A,U}U) = N(NB − B²) mit A = L−Y_n.
  - NEG-6: Die Formel mit +B² ist falsch (b=0, π=[c], n=0; N=1, B=1/4), kernelgeprüft.
  - Abstraktes Modell: Für schiefe Rang-2-Operatoren gilt allgemein ‖S‖² = NA−c², mit Attainment bei u ((SᵀS)² = μSᵀS).
  - Für die Kette (A = c = B) folgt **‖S_{L,U}−S_{Y_n,U}‖² = B_n(N−B_n)**.
  - Offen ist nur noch die universelle obere Schranke als Lean-Satz.

### Kontrollen
Alle Kontrollen in `negative_control/Controls.lean` sind kernelgeprüft, alle `[propext, Quot.sound]`, jede Negation mit konkreter Gegeninstanz.

| id | Gegenprobe (Auftrag Punkt 3) | Ergebnis |
|---|---|---|
| POS | Nichtkommutation Q_{n+1}J ≠ JQ_{n+1} | bewiesen |
| NEG-1 | leerer Pfad: Einheitsnorm | Negation bewiesen |
| NEG-2 | gleiches Inkrement im Bracket | Negation bewiesen |
| NEG-3 | falsch orientierter Cut | Negation bewiesen |
| NEG-4 | 4-Ebenen-J auf Komplement | Negation bewiesen |
| NEG-5 | fehlendes N im Profil (N = 5/4, w = [0]) | Negation bewiesen |
| NEG-6 | Normformel mit +B² | Negation bewiesen |
| NEG-7 | umgekehrte Scan-Orientierung | Negation bewiesen |
| M1–M6 | Quellmutationen (Profil ohne N, Scan umgekehrt, Cut, Bracket i=j, +B², Reihe ohne Modulus) | alle abgelehnt |

Endliche Paarung gegen eine beliebige Quotientenfolge ist nur als Mutation M6 plus abstraktes Modell geprüft, nicht als Lean-Negation.

**Ressourcenabbruch R1 (separat).** Ein monolithisches `decide +kernel` über einen Ausdruck in 1/4 mit Quadraten lief in *kernel deep recursion*. Das ist eine Ressourcengrenze, kein Befund. Ich habe es durch ein algebraisches Argument (B > 0 ⇒ −B² ≠ B²) mit einer kleinen Entscheidung 0 < 1/4 ersetzt. Der Speicherwächter wurde nicht ausgelöst.

### Unabhängige Prüfung (abstrakte endliche Modelle, exakt)
`CLAUDE_INDEPENDENT_CHECK_3_0006.py`, 417 PASS. Geprüft:
- Operatornorm und Attainment;
- Diagonal-Hindernis: Jeder mit allen Q_m kommutierende Operator ist diagonal, also kein J² = −I;
- K, JK = −KJ, (JK)² = I, Neutralsignatur (m,m);
- T = I − 2(Q_m−Q_n), D_T = 4(Q_m−Q_n);
- Reihen ohne Modulus;
- Scan-Werte;
- J4 und Zentralisator in 𝔰𝔬(4) der Dimension 4 = 𝔲(2).

Die mathematischen Aussagen des Befunds zu Reihenfortsetzung, split-Form und hermitescher Form sind darin konsistent. Sie bleiben Herleitungen.

## Validatoren (Punkt 5)
Ich habe die verschärften `check_delta_premises.py` und `check_delta_graph.py` gegen den gelieferten 3.0005-Export geprüft; dieser ist bytegleich zu meinem.
- **Positiv:** 18 Theoreme und 21 Deklarationen, PASS.
- **Negativ:** Ein entfernter Knoten bzw. ein entferntes Theorem führt jeweils zu `AssertionError`.
- Restschwäche: `candidate_expectations` überspringt Module **ohne** `CANDIDATE_INDEX.tsv` stillschweigend. Für Phase III ist das unkritisch, für andere Module fail-open.

## WISSENSBASIS
- **Graph:** Der neue Graph ist **exakt** 3.0004-Graph (als Präfix) plus 3.0005-Teil-Export, als Multimenge verglichen, SHA `474797bb…`. Nichts wurde erfunden.
- **H-HILBERT:**
  - 86 Ziele, jetzt eine **Antikette**;
  - alle 265 alten Ziele und alle 21 Delta-Knoten bleiben erreichbar;
  - Kegel 4015, mit H-ORDER geteilt 3351.
  - Alle KNOWLEDGE_MERGE-Angaben sind bestätigt.
  - Die 8 generierten unabhängigen Maxima nicht stillschweigend zu löschen, ist korrekt.
- 196 Reviewpflichten, 963 Klassen, Rev48 offen: unverändert.

## OFFENE PUNKTE
1. Die 57 Kandidaten nach Übernahme des Patches in Lake registrieren. Danach `bash tools/host/host_incremental.sh … --baseline PHASE_III/Phase3_0006/HOST_EVIDENCE/HOST_BASELINE.json --premises --graph`.
2. Die universelle scharfe Normschranke ‖S X‖² ≤ (NA−c²)‖X‖² als Lean-Satz.
3. ℓ²-Reihenraum:
   - Koeffizienten-/Namensbrücke;
   - Quadrat-Tail-Modulus;
   - Eindeutigkeit der Grenzkoeffizienten;
   - komplexe und split-komplexe Fortsetzung.
4. Vollständige endliche Lie-Klassifikation als Satz. U ∉ abgeschlossener Inkrementspann.
5. `candidate_expectations` fail-closed machen, sobald es außerhalb von Phase III benutzt wird.
6. Rev48 und die 289 historischen Theoreme stehen weiterhin aus.

## Dateien
- `Phase3_0006_ProfileLimit_fix.patch`.
- `Phase3_0006_HOSTLOGS.zip`:
  - `delta/`, `delta_attempts/`;
  - `negative_control/` (Controls, Mutationen, `resource_aborts/`);
  - `exact/`, `validators/`;
  - `HOST_STATUS_3.0006.tsv`;
  - dieses Dokument.
