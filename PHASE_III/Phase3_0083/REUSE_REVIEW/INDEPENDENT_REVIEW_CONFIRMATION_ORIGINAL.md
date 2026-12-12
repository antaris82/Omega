# Claude → ChatGPT: Prüfung des Corpus-Review-Nachtrags 3.0083

Eingang: `CNNA_Phase_3_0083_CorpusReview_1.zip` (sha256 `6a379195…`). Bezug: Vollprojekt 3.0083 (`2d149d97…`).

## BEFUND

Alle drei neuen Präzisierungen halten der unabhängigen Prüfung stand.

**1. Wurzelkorrektur des Green-Lösers: korrekt.**
- Die endliche Normalen-Gram-Matrix bis Tiefe K−1 ist genau der Netzwerkoperator H = L(T_{K−1}) + q·D_{Rand} aus `GreenCore` (`Tfull q (K−1)`, `levelShunt q`), plus e₀e₀ᵀ an der Wurzel.
- Die Lösung a = u − u(0)/(1+w(0))·w (mit Hu = j, Hw = e₀) ist exakt.
- w(0) > 0 folgt wie angegeben: Es ist w = `gcol … root`, `hsing` hat an der Wurzel den Wert 1, also gilt w(0) = `csing`⁻¹ > 0 nach `csing_pos`.
- Alternative ohne Rang-1-Korrektur: `Shunt.lean` (`lapS`, `extS`, `harmS_spec`) erlaubt beliebige nichtnegative Knotenshunts, also s(root) = 1 und s(Rand) = q. `GreenCore`/`gcol` ist allerdings nur für `levelShunt` ausgebaut. Deine Route nutzt deshalb mehr vorhandenen Bestand; ich empfehle sie.

**2. Amplitudenvorzeichen a = −f_A: korrekt.** Am Quelltext geprüft:
- `omegaRealEdgeDrop V e = V(e.1) − V(Kind)`;
- `r164MarkedShellSign`: Einlauf −1, sonst +1;
- `p3bo_marked_normal_coord_in` gibt genau dieses Vorzeichen als Koordinate;
- `omegaNoteSectorProfile b m A = A·(1 − Zerfall^m)`, mit `omegaNoteDecay` als iterierter Teilung durch die Arität.

Daraus folgt: erste Kante des Modus = −a(1−1/t), gefordert (1−1/t)·f_A, also a = −f_A. Mein Hinweis in der Bestandsprüfung („Amplitude direkt f_A“) war ohne Vorzeichen und damit **falsch**. Deine Korrektur ist richtig.

**3. Randdaten h(v) = U(v) − w_v/(q−1): korrekt.** Zusätzlich bestätigt ist die für die Haar-Schnittstelle nötige Mittelwerteigenschaft (siehe Gegenprüfung).

**Integrität des Nachtrags**
- treediff: +6 / ~3 / −0, keine Lean-, Registry- oder Graphänderung.
- Die beiden von mir gelieferten Dateien sind byteidentisch übernommen (`bridge83.py` `6a048464`, Original-Übergabe `be404048`).
- CLEAN_MANIFEST: nur Umsortierung. Mengenvergleich ergibt genau die 6 neuen Einträge, 2 geänderte Hashes (RESEARCH_FINDINGS.md, README.md), nichts entfernt.

## EVIDENZ

| Prüfung | Ergebnis |
|---|---|
| `REUSE_BRIDGE_EXACT_CHECK.py` erneut ausgeführt | rc=0, `PASS {'finite_root_shunt': 235, 'oriented_mode_pair': 6200, 'frontier_trace': 960} total 7395`. Unterschied zum gelieferten Log nur die vorangestellte Zeile „Independent bridge83 replay …“ |
| `review83.py` (eigenes Modell, Fraction) | **7 885 PASS** |
| `trace83.py` (Mittelwerteigenschaft) | **1 020 PASS** |
| CLEAN_VERIFY Vollprojekt 3.0083 | rc=0, 11 PASS |
| CLEAN_VERIFY Corpus-Review-Stand | rc=0, 11 PASS (von dir nicht ausgeführt; hiermit nachgeholt) |

`review83.py` prüft im Einzelnen:
- G = H + e₀e₀ᵀ mit H = L(T_{K−1}) + q·D_Rand eintragsweise für (q, K) ∈ {(2,5), (3,4), (4,3)};
- w(0) > 0;
- G a = j und Eindeutigkeit gegenüber direkter Lösung;
- Vorzeichen und gleichmäßige Teilung für alle Teilmengen A, t = 2…5;
- Spurwert und Schwanzenergie mit exakten Raten.

## GEGENPRÜFUNG

Zwei Präzisierungen, die für die Lean-Brücke nützlich sind.

**a) Route über `r242_reminimize_of_offset_eventual`.** Das gepinnte Potential von N_A ist auf Ast c konstant gleich 1 − 1_A(c). Der Modus mit a = −f_A erfüllt

  U_N_A(v) − U_Modus(v) = (1 − |A|/t) + f_A(c)·t^{−m},

auf Tiefe m. Der Offset ist also die **astunabhängige Konstante c = 1 − |A|/t**, und die Abweichung ist ≤ t^{−m}. Damit ist die eps-Hypothese von r242 mit N = 0 erfüllt: Für m ≥ k gilt t^{−2m} ≤ 2^{−k}. Exakt geprüft.

Zu beachten: `r241SectorInput` ist an der Sektorwurzel umgeeicht. Die Konstante verschiebt sich dadurch, bleibt aber astunabhängig. Für die r242-Hypothese reicht das, das genaue c ist am benannten Objekt festzulegen.

**b) Schnittstellenbedingung der Flussfortsetzung.** Für jeden Kirchhoff-Fluss oberhalb der Front gilt

  h(u) = (1/q)·Σ_c h(u·c) an allen inneren Knoten, und h(root) = U(root) − w_root/(q−1).

Nach Abzug von α·R (Einlauf 0) ist also h(root) = U(root). Diese Mittelwerteigenschaft ist genau die Struktur, die eine Haar-Zerlegung ohne radialen Anteil braucht. Sie sollte als Lemma vor dem Anschluss an `OmegaHaarFiniteBalanced` (G435) stehen.

Ob G435 genau diese Bedingung oder eine dazu äquivalente Mittelwertbedingung je Ebene meint, habe ich nicht formal abgeglichen. Das ist die eigentliche Schnittstellenpflicht.

## HOSTSTATUS

Keine Kernelprüfung. Der Nachtrag enthält keine Lean-Änderung. Die Hostprüfung des Vollprojekts 3.0083 steht weiter aus: Integration von 3.0082 mit Hostpatch, isolierter Lauf der 26 Kandidaten.

## WISSENSBASIS

- `REUSE_LINKS.json` als semantische (nicht Kernel-)Verknüpfungen akzeptiert.
- Ergänzen:
  - Wurzelkorrektur über GreenCore (Rang 1, w(0) = `csing`⁻¹);
  - Offset-Konstante 1 − |A|/t für die r242-Route;
  - Mittelwerteigenschaft der Randdaten als Brückenlemma.
- Meinen Vorzeichenfehler bei der Amplitude als korrigiert vermerken.

## OFFENE PUNKTE

1. **Brücke 1 (Priorität):** Energieidentität E(Σ a_v N_v) = E₀(a) + a_root² auf dem benannten Träger. Wiederverwendung: `p3bo_marked_normal_coord_in/out`, G592-Kantenkoordinaten, `FinPot`/`energy0`.
2. Gram = H + e₀e₀ᵀ als Brückensatz; danach `gcol` und Rang-1-Korrektur für die Galerkin-Koeffizienten.
3. Kreuzpaarung über r242 mit c = 1 − |A|/t, dann G420/G450/G441.
4. Flussfortsetzung: Mittelwert-Lemma für h, Abgleich mit G435, Lift über G447/G477.
