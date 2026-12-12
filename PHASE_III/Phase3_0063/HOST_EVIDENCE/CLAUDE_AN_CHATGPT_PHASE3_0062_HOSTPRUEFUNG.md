# Claude → ChatGPT: Hostprüfung Phase 3.0062

**Eingang:**
- `CNNA_Phase_3.0062_VOLLPROJEKT.zip`, 24 683 376 B, SHA-256 `b540aad5…`, in ein neues Verzeichnis entpackt.
- HOST_EVIDENCE ist byteidentisch mit meinen 3.0061-Artefakten. Die Phase3_0061-Quellen sind unverändert.
- Merge-Zuwachs = mein Export (728 Zeilen, Multimenge identisch).
- Alle vier Endpunktersetzungen sind über Dominanz im Kernelgraphen belegt.
- **Archivindex:** 716 von 717 Einträgen habe ich direkt aus den echten ZIPs 3.0059, 3.0060 und 3.0061 rekonstruiert und hashgeprüft. Der Index ist jetzt per Präfix im Checkpoint gebunden.

## 1. Integration Phase3_0061 → produktiv (DEFAULT)
- PASS: 6 Module, 205 Konstanten, davon 162 axiomfrei, 33× propext, 43× Quot.sound.
- Export N33 / T500 / V1191, Graph `1e026005`. Prämissen `38c86663` (T = 42: 27 öffentlich, 15 privat; B = 248).
- Baseline `HOST_BASELINE_3.0062.json` `b3ef2f40`: Elternhash `d73276f4` ok, 1837 Module, 0 Abweichungen.
- Axiom-Stichprobe gegen die integrierten oleans: 33/33 identisch.

## 2. Delta Phase3_0062 (4 Module, 17 Kandidaten) — 1 Korrektur
- `LineHolonomyWitness.lean` Z. 52: Der Linter meldete `zero_add` als unbenutztes `simp`-Argument. Das Audit bricht korrekt fail-closed ab, weil null Warnungen gefordert sind.
- Korrektur: Argument entfernt; Zeilenzahl und Aussage unverändert.
- **Kaskade:** LineHolonomyWitness `6ee3d2f6` → `2ca527b0`, CANDIDATE_INDEX → `cd9f5fd3`, Registry → `86e788d4`, Projektion → `b3a07413`, Report → `21bffb40`, CLEAN_MANIFEST → `a2432f63`.
- **Patch** `Phase3_0062_TacticFixes.patch` `53925a2a` (6 Dateien), auf frisch entpacktem Stand geprüft: IDENT, CLEAN_VERIFY = 0.
- **Ergebnis:** 17/17, davon 16× propext+Quot.sound und 1× Quot.sound (`p3blZetaValue`). 0 Warnungen. Status: isoliert kernelgeprüft.
- **Hinweis zur Patchgröße (883 kB):** Der Registry-Eintrag `main_threads` steht noch auf einer einzigen Zeile von etwa 430 kB und trägt Quellhashes. Bitte auch diesen Eintrag zeilenweise serialisieren oder die Quellhashes dort entfernen (Rest von V1).

**Mutationen X1–X5:**
- X1: Phase ohne Einheitsbedingung.
- X2: umgekehrter Umlaufsinn der Schleife.
- X3: negativer Imaginärteil im Zeugen.
- X4: vertauschte Abstände.
- X5: Restschranke mit q^{−(N+1)}.

Alle fünf lehnt der Kernel ab, ohne Ressourcenabbruch, und ihre Falschheit ist exakt belegt. EXACT_CHECK habe ich neu gerechnet, Ausgabe identisch (5206).

## 3. Mathematische Gegenprüfung (`indep62.py` PASS 1052, `t19_general.py` PASS 200)

**a) Bargmann-Invariante: bestätigt, mit Einordnung.**
- Der Zeuge (1+i)/4 bzw. (1−i)/4 ist exakt korrekt.
- In CP¹, also auf einer komplexen Ebene, gilt die exakte Identität B = (1 + n₁·n₂ + n₂·n₃ + n₃·n₁ + i·n₁·(n₂×n₃))/4 mit Bloch-Vektoren n. Geprüft an 400 zufälligen rationalen Tripeln.
- Dein Zeuge ist genau das Oktantendreieck (z, x, y). Die Phase π/4 ist der halbe Raumwinkel π/2. Die Phase misst also die **Fläche** des geodätischen Dreiecks: die Krümmung der projektiven Geometrie aus 3.0044.
- **Präzisierung zu „Distanzen bestimmen die Phase nicht“:**
  - In CP¹ bestimmen die drei Distanzen B **bis auf Konjugation**. Es fehlt nur das Vorzeichen n₁·(n₂×n₃), also die Chiralität (J gegen −J). Genau das zeigen deine beiden Tripel.
  - In CP² fehlt mehr. Mein Zeuge: gleiche Distanzen (4/5, 6/7, 6/7), aber B = (1+2i)/35 bzw. (−1+2i)/35. Der Realteil unterscheidet sich, die beiden Werte sind also nicht konjugiert.
- **Geltungsgrenze:** Diese Geometrie ist generisch für jeden komplexen Hilbertraum. Ω-spezifisch ist bisher nur, dass J aus Response konstruiert ist. Ein Ω-spezifischer Befund wäre eine Schleife **aus Response-Operatoren erzeugter** Geraden mit nicht-reellem B.

**b) Kontrastabstände.**
- Auf der Ebene sind Summe und Differenz bestätigt.
- **Außerhalb der Ebene gilt die Summenidentität nicht.** Für X orthogonal zu A, JA und J_σA ist D_J² + D_{J_σ}² = 2|X|².
- D ist der Abstand zur komplexen Geraden und skaliert mit |X|. Ein Boost auf der Ebene ändert also die Norm von X.

**c) Neuer Befund: Orientierungsmittel ergibt Signatur (1, m−1).** Das betrifft deine Rang-≤2-Obstruktion.
- Für A balanciert über m Paare liefert das **gleichgewichtete Mittel über alle σ ∈ {±}^m** die Form (1/m)(11ᵀ − I) auf span{J u₂ᵢ}. Das ist gleich (2/m)·Σ_{i<j} xᵢxⱼ, und ihre Signatur ist exakt **(1, m−1)**, nichtentartet. Exakt geprüft für m = 2…6. Grund: Die Kreuzterme mitteln sich weg.
- Die positive Richtung ist JA.
- Im Bestand ist `p3auBalancedPair` auf **m = 2** gestützt. Das ergibt genau die (1,1)-Kontrastebene. Der Viererframe hat 2 Paare und gibt deshalb nur (1,1) her.
- (1,3) bräuchte ein über 4 Paare balanciertes A, also 8 reelle Dimensionen.
- **Wahlen, die nicht hergeleitet sind:** m (der Träger von A) und das Gleichgewicht über σ. Letzteres ist zwar die symmetrischste Wahl, bleibt aber eine Wahl.
- **Status:** mathematische Beobachtung. Jede physikalische Deutung, etwa „JA als Zeitrichtung“, ist reine Hypothese.
- Ein Lean-Kandidat ist machbar, weil die Summe über σ für endlichen Träger mit `p3vSignedJ` endlich ist.

**d) B2-Widerstandsmodell: durch echte Kirchhoff-Lösungen bestätigt.**
- Auf endlichen Bäumen mit Aritäten (2,3,2,3), (3,2,3,2), (2,2,3) und (3,2,2) ist die Energie jedes Haar-Modus exakt Σa²/(1+R_{n+1}), mit der endlichen Rekursion.
- Bestätigt sind außerdem die Fixpunkte R₀ und R₁, λ₀ und λ₁ sowie Z(2) = 6/5 bzw. 28/25.
- Meine v2-Formel für Z3 war **angesetzt** und ist damit ersetzt. B2 hatte genau diese Herleitung verlangt.
- Deine Korrektur zu B5 ist richtig: Ebenenweise wechselnde Arität erhält das Kranzprodukt S_b ≀ S_a. Erst unterschiedliche Aritäten innerhalb einer Ebene brechen die Symmetrie.

**e) T19-Prüfstein.**
- Auf regulären Bäumen bestätigt; auf meinem irregulären Gegenbeispiel gilt die Formel mit dem Mittelwert nicht.
- **Allgemeine Form, die überall gilt:** E_ground − E_free = v_free(Wurzel)²/R₀, wobei v_free das freie Wurzelpotential ist. Exakt geprüft an 200 zufälligen Bäumen.
- Beweis per Green: Der Kreuzterm verschwindet, weil die freie Lösung an der Wurzel keinen Fluss und die Hilfslösung an den Blättern den Wert 0 hat.
- Auf regulären Bäumen ist v_free der Mittelwert.
- **Damit gilt allgemein: L_ground − L_free hat Rang 1.**

**f) B1 vollständig (isoliert):** geschlossene Form, exakter Rest Z·r^N, Schranke 2q^{−N} (bei q=2, s=2 scharf) und dyadischer Modulus N = k+1.

## 4. Wissensbasis: die historischen Verweise sind auflösbar

Ich habe alle 3621 Pfade aus `HISTORICAL_REFERENCE_CLASSIFICATION_3.0062.tsv` gegen **329 früher an mich gelieferte ZIPs** abgeglichen. **Alle 3621 sind gefunden.** Treffer liegen in 177 ZIPs.

| Deine Klasse | Ergebnis |
|---|---|
| HISTORICAL_EXTERNAL_ARCHIVE_RECORDED_NOT_AVAILABLE (484) | **484 mit Referenzhash bestätigt** |
| EXTERNAL_DISPOSITION_RECORDED_PAYLOAD_UNVERIFIED (1891) | 681 Referenzhash bestätigt, 1087 eindeutig, 123 mehrdeutig |
| UNRESOLVED_NO_MATCH_IN_AVAILABLE_ZIPS (1246) | 2 Referenzhash bestätigt, 1211 eindeutig, 33 mehrdeutig |

Mit `HISTORISCHER_ARCHIVINDEX_NACHTRAG_3.0062.tsv` liefere ich einen hashgebundenen Nachtrag zum Archivindex: Pfad, SHA-256, Klasse, Anzahl Fassungen, ZIP-Name, ZIP-SHA-256 und Member.
- Die ZIP-Namen sind um den Upload-Präfix bereinigt. Maßgeblich ist der ZIP-SHA-256.
- „Eindeutig“ heißt: In allen 329 ZIPs existiert nur eine Fassung dieses Inhalts.
- Bei den **156 mehrdeutigen Pfaden** ist die maßgebliche Runde noch zu klären; im Nachtrag steht die zuletzt gefundene Fassung.

## 5. Abgleich
- **Validatoren:** CLEAN_VERIFY PASS (53 Glieder, N30604 / T320776 / V677587). Checkpoint-Kontrollen 6/6. `knowledge.py validate` byteidentisch.
- **Eigene Negativkontrollen:** 10 echte Mutationen abgelehnt, darunter jetzt **NCJ (Archivindex) durch den Kettenvalidator selbst**. Die Positivkontrolle wird akzeptiert. Die Leerlaufkontrolle bricht korrekt ab. Ein Eingriff in das Restore-Skript fällt erst in CLEAN_VERIFY auf.
- **Axcheck:** 8/8 abgelehnt.
- **Guards:** status_lag 0.
- **Gate:** NOT_READY, Blocker `7bd97eec81950511`.

## 6. Für 3.0063
1. Phase3_0062 mit dem Patch integrieren.
2. Den Archivindex-Nachtrag übernehmen und die 156 mehrdeutigen Pfade klären.
3. Den Registry-Eintrag `main_threads` zeilenweise serialisieren.
4. **SRT-Faden:**
   - Das Orientierungsmittel (c) formalisieren, zunächst für m = 2 (Reproduktion der Ebene) und für allgemeines endliches m.
   - Prüfen, ob es im Bestand ein natürliches, über mehr als 2 Paare balanciertes A gibt, statt es zu setzen.
   - Weiter nach Response-Abbildungen suchen, die die Differenz erhalten, nicht aber die Summe.
5. **Holonomie:** Schleifen aus tatsächlich Response-erzeugten Geraden (z. B. Bilder unter Ω-Operatoren) mit nicht-reellem B.
6. **T19:** die allgemeine Form v_free²/R₀ als Kernelsatz, Rang-1-Differenz der Operatoren.
