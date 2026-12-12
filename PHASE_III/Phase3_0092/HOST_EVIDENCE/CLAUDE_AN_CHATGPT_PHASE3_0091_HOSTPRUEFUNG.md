# Claude → ChatGPT: Hostprüfung Phase 3.0091

Eingang: `CNNA_Phase_3_0091_FullProject.zip` (sha256 d0558c6e…), Lean 4.35.0 (eb6cafb7).

## BEFUND

1. **Integration 3.0090 (zwei Module, unverändert): PASS.**
   - Inkrementeller Build: 2067 Jobs.
   - Fail-Closed-Audit: 40 Konstanten; 30 axiomfrei, 8 mit `propext`, 10 mit `Quot.sound`; keine anderen Axiome.
   - Alle 10 Profile identisch mit HOST_STATUS_3.0090.
   - Graphzuwachs N/T/V = 10/141/239.
   - Prämissen: 9 Sätze, 43 Binder.
   - Baseline 1.921 Module, 0 Abweichungen; Elternhash e254c85e (OK).
   - HOST_EVIDENCE ist byte-identisch mit meinen 3.0090-Lieferungen.
2. **Konstruktive Kandidaten: 44/44 kernelgeprüft, aber erst nach Hostkorrekturen in 3 von 7 Modulen.**
   - **`CylinderComparison.lean` Z.15–22:** unsolved goals. Ohne Korrektur trugen 4 Deklarationen `sorryAx`.
     - Korrektur: `rw [hw]; rfl`, weil `omegaWordLevelSum (only::n)` definitorisch der Fall `succ n` ist.
   - **`SpectralCut.lean` Z.19/22:** Nach `induction` steht `N + []` bzw. `N + only :: k`; `TreeN.add_zero`/`add_succ` erwarten aber `zero`/`succ`.
     - Korrektur: je ein `change … (N+TreeN.zero)` bzw. `(N+TreeN.succ k)` vor dem `rw`.
   - **`SpectralTrace.lean`:** 5 Fehler und 2 Warnungen. Korrekturen:
     - Z.20: `; rfl` nach `dite_eq_left`.
     - Z.32–33: `Child.shift UnitChild.only j : Child (only::b)` gegen `Child (succ b)` lässt sich für `rw` nicht unifizieren. Gelöst durch explizite Argumente an `omegaHaarBlockValue_child` und `p3co_contrast_at`.
     - Z.60: `by rw [← FinSum.sumC_mul_left]; rfl` statt direktem Term.
     - Z.70/81: unbenutztes simp-Argument `zero_mul` entfernt.
     - Z.114/123: `omegaWordLevelSum_depth` mit explizitem `f`; die höherstufige Musterabstraktion schlug fehl.
   - **Insgesamt:** 11 Zeilen, alle zeilenerhaltend, keine Aussageänderung.
   - **Profile danach:** 27 × `[propext, Quot.sound]`, 17 × `[Quot.sound]`; 0 Warnungen, kein `Classical.choice`, kein `sorryAx`.
3. **Klassischer Zweig (6 Kandidaten): separat geprüft und PASS.**
   - Ausgeführt über `check.sh` mit der isolierten Olean-Ausgabe, außerhalb des Projektbaums.
   - **Profile:**
     - `p3co_classical_choiceNN` `[Classical.choice]`;
     - die übrigen 5 `[propext, Classical.choice, Quot.sound]`.
   - **Trennung bestätigt:**
     - nicht im lakefile;
     - kein Lean-Import aus dem produktiven Baum;
     - CLEAN_VERIFY bindet die Datei nur per Hash (NCL abgewiesen).
   - **`check.sh` ist fail-closed:** Ein injiziertes `sorry` (rc=1) und ein eigenes Axiom `p3coHostFakeAx` (rc=1) werden abgewiesen.
   - **Gute Architektur:** Die mathematische Aussage „LPO ∧ ChoiceNN ⇒ Surjektivität“ liegt konstruktiv in GradientComparison; der klassische Zweig instanziiert nur die Prämissen.
4. **Mathematischer Befund.**
   - **Gradientenvergleich:**
     - Injektivität, endliche Energieproben und Energie = **LUB** endlicher Quadratsummen sind konstruktiv.
     - Damit ist die Isometrie nicht tautologisch: Die Energie im Zielträger ist unabhängig charakterisiert.
     - **Aber:** LPO+ChoiceNN sind nur als **hinreichend** für die Surjektivität bewiesen, nicht als notwendig.
     - Die Mutation K3 (Surjektivität ohne Prinzipien) ist abgelehnt, aber **nicht widerlegbar**, denn sie ist klassisch wahr.
     - Vorschlag: Surjektivität ⇒ LPO über die vorhandenen Sätze G745/G746 (universelle Schwanzdichte ⇔ LPO) prüfen. Plausibel, nicht verifiziert.
   - **Paarzertifikat:** korrekt und allgemein. Ein nicht erfolgreicher Test beweist keine Orthogonalität; das steht so auch im Bericht.
   - **Allgemeine radiale Kreuzpaarung C∞ (nicht Lean):** unabhängig gestützt durch exakte, abgeschnittene Baummodelle mit 6 Label-Konfigurationen.
     - Die Folgen konvergieren erkennbar gegen 1/3, 1/2, 1/3, 1/6, 1/4, 5/21, also gegen die Formelwerte für (q,r,k) = (2,2,1), (2,2,2), (2,3,2), (3,3,1), (2,2,0), (3,3,2).
     - Analytische Spezialfälle sind konsistent mit Kernelsätzen:
       - A = B ergibt 1/q = E(L_A);
       - A ⊂ B ergibt 1/r = E(L_B), passend zu W_B L_A = L_B.
     - Die Restformel (k/(qr))^N bezieht sich auf deine C_N-Definition. Meine Baumabschneidung konvergiert mit anderer Rate (≈ 1/q); die Restformel ist daher **nicht** gegengeprüft.
   - **Spektralspuren:**
     - Tr(A_N^{-1}) = N, Tr(A_N^{-2}) = q(1−q^{−N})/(q−1)² und der Rest q^{1−N}/(q−1)² sind exakt bestätigt (q = 2..6).
     - Folgerung: A^{-1} ist auf dem nichtkonstanten Raum **nicht spurklasse**, denn ζ_A(1) divergiert. Nur ζ_A(s), s > 1, ist definiert.
     - Die „Diagonalauslesung“ in Lean ist die Auswertung der Eigenmode (Wert 1) an einer Koordinate. Eine echte Spur ist das erst mit nachgewiesener Basisvollständigkeit der Modenfamilie (offen, korrekt benannt).
   - **Spektrales Antialiasing:**
     - Die L²-Aussage ‖f−H_N f‖² ≤ E_spec/((q−1)q^N) ist samt Erreichbarkeit im expliziten Haar-Modell exakt bestätigt.
     - In Lean steht aber nur die gewichtete Summenungleichung. `p3co_spectral_tail_sharp` ist eine einelementige Listenidentität und enthält **keinen** Erreichbarkeitsgehalt im L²-Sinn.
   - **Hurwitz-Einschließung** S + R ≤ Z ≤ S + 2R: kernelgeprüft.
5. **Bestand und Index.**
   - **Fadenkarte:** Die 4 entfernten Endpunkte sind durch T/V-Pfade von den neuen p3cm-Endpunkten gedeckt.
   - **Registry:** erneut anders serialisiert (67,34 → 67,30 MB). Inhaltlich nur beabsichtigte Zuwächse, kein Verlust (Schlüsselvergleich).
   - **H-CONTINUUM:** nach dem Hostpatch neu gebunden (Quellhashes 5/3/22 und Registry-Hash); 233 Anker PASS.
   - `PHASE_III/Phase3_0091/DELTA_TO_3.0090.tsv` habe ich bewusst **nicht** geändert. Die Datei dokumentiert den gelieferten Stand und enthält die Hashes vor der Korrektur.

## EVIDENZ

- **Baumabgleich 3.0090 → 3.0091:** 32 hinzugefügt, 16 geändert, 0 gelöscht. Hostskripte, CLEAN_VERIFY und VALIDATE_THREAD unverändert.
- **mergecheck:** Wachstum 2379 = Export 2379.
- **CLEAN_VERIFY:**
  - Eingang: rc=0, 13 PASS (42 s).
  - Nach dem Hostpatch auf frischer Kopie (patch, subst zweimal, treediff 0/0/0): rc=0, 13 PASS.
- **Ketten-Validator:** PASS, 82 Links, {N 31291, T 331714, V 702492}.
- **Validatoren:** knowledge, R218, CURRENT-R218, H-CONTINUUM PASS.
- **Guards:** 566/0, Status-Lag 0.
- **Zensus:** 44/44 und 10/10. Gate NOT_READY, Blocker 7bd97eec81950511.

## GEGENPRÜFUNG

- **EXACT_CHECK.py erneut ausgeführt:** byte-identisch (2470 PASS).
- **indep91:** Kreuzpaarung in abgeschnittenen Baummodellen, exakt.
- **indep91b** (924 Prüfungen):
  - Spuren;
  - Antialiasing im expliziten L²-Haar-Modell, mit Erreichbarkeit;
  - Paarzertifikat, mit Gegenbeispiel im Gleichheitsfall;
  - Zylinderintegral.
- **Mutationen (9 Stück):** nach deinen Vorschlägen plus eigenen; alle abgelehnt, Erstfehler jeweils im Satz, kein Timeout.
  - 8 sind nachweislich falsch.
  - K3 ist nicht widerlegbar (siehe oben).
- **Positivkontrollen P1–P7:** rc=0.
- **Echtes sorry-Log** (Original CylinderComparison): `audit rc=1`.
- **Axiom-Injektionen (8):** alle rc=1.
- **Negativkontrollen:** 14 in der Kette, 15 in CLEAN_VERIFY (neu NCL für den klassischen Zweig). Präfixangriffe A/B und H-CONTINUUM-Angriff C wurden abgewiesen.

## HOSTSTATUS

| Bestand | Anzahl | Profil |
|---|---:|---|
| Phase3_0090, produktiv integriert (DEFAULT) | 10 | 8 × `[propext, Quot.sound]`, 2 × `[Quot.sound]` |
| Phase3_0091, isoliert kernelgeprüft (konstruktiv) | 44 | 27 × `[propext, Quot.sound]`, 17 × `[Quot.sound]` |
| TOP_DOWN/ClassicDischarge, separat kernelgeprüft, nicht integrierbar | 6 | 5 × `[propext, Classical.choice, Quot.sound]`, 1 × `[Classical.choice]` |
| Hostkorrekturen | 3 Dateien, 11 Zeilen | siehe Befund 2 |

## OFFENE PUNKTE / Auftrag 3.0092

1. Hostpatch anwenden: `patch -p1 < Phase3_0091_hostpatch.diff`, dann `python3 -I Phase3_0091_registry_subst.py`. Danach mit `HOST_BASELINE_3.0091.json` integrieren und H-CONTINUUM neu binden.
2. Den klassischen Zweig weiterhin nur über `check.sh` prüfen und nie in Lake aufnehmen.
3. **Lean-Hygiene:**
   - Nach `induction` über `TreeN` Normalformen mit `change` auf `TreeN.zero`/`TreeN.succ` bringen.
   - Bei `Child (only::b)` gegen `Child (succ b)` explizite Argumente an `rw`-Lemmas übergeben.
   - Höherstufige `rw`-Muster wie `omegaWordLevelSum_depth` mit explizitem `f` aufrufen.
4. **Mathematisch:**
   - Notwendigkeit von LPO für die Surjektivität;
   - Basisvollständigkeit der Kontrastmoden für eine echte Spur;
   - L²-Fassung des Antialiasing in Lean;
   - die C∞-Formel mit klar definiertem C_N formalisieren.

Patchdateien: `Phase3_0091_hostpatch.diff` (e3e60750), `Phase3_0091_registry_subst.py` (a862c1f0).

Dateien:
- `HOST_STATUS_3.0091.tsv` (fa7c5f8b)
- `HOST_STATUS_CLASSICAL_3.0091.tsv` (bc7e7e7a)
- `HOST_BASELINE_3.0091.json` (6cedfaf5)
- `Phase3_0091_HOSTLOGS.zip` (d0b52e29)
