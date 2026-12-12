# R72 – G282-Refactor und Regression

## Basis / Evidenz

- Quellbasis: `CNNA_R188_R71_HOSTCHECKED.zip` (SHA-256 `e0cb3022…`). Historischer R67-Release bleibt unverändert archiviert.
- Isolierte R71C-Hostprüfung: `r71G282Unit_edgeDrop`, `r71G282Unit_eq_r67C_U0`, beide `[propext, Quot.sound]`. Sie wurden **gegen die alte Definition** geprüft.
- Die Änderung in dieser Lieferung ist **nicht kernelgeprüft**.

## 1. Mathematische Identifikation

`r67C_U0 p` wird als `omegaPinnedRealRebase (omegaOneEdgeReal (OmegaNode.spine TreeZ.zeroZ) TreeN.zero (-TreeR.ofQ 𝟙)) p` definiert. Die Wahl `-1` ist notwendig, da G282 den Drop `-α` liefert und R67C den Gradienten `+1` braucht.

`r67C_U0_drop` reproduziert den R71C-Beweis: auf der ausgezeichneten Kante G282-Drop, außerhalb G324-Drop=0, Rebasierung G0j44. `r67C_U0_energy_le` folgt aus den gleichen Kantendrops via G0j45 und der vorhandenen R67C-Schranke für das Einheitsfeld.

`r67C_U0_haarRep` bleibt eigenständig und unverändert: G282 allein beweist keine Haar-Darstellbarkeit; R67C nutzt G508+G546.

## 2. Kompatibilität und Scope

Die Signaturen sämtlicher vorhandener R67C-Sätze sowie aller R68D-Sätze wurden nicht verändert. Das R68D-Quelldokument bleibt byteidentisch. Eine vollständige semantische-/Kernelkompatibilität ist **erst nach Delta-Build** bestätigt.

Die bisherige `r67C_g`-Definition bleibt als Kantenfeld und Energiezeuge erhalten. Entfernt ist die **doppelte Potentialkonstruktion** in `r67C_U0`, nicht die logische Kodierung oder der Nachweis seiner Darstellbarkeit.

## 3. Prüfdisziplin

`bash PHASE_II/CONSOLIDATION_R72/host_delta_R72.sh /tmp/cnna_r72_delta` führt exakt einen gezielten abhängigen Build (`R204_R70UniqueChoice`) und einen einzigen Axiomlauf (sieben Profile) aus; kein Vollbuild, kein `lake check`, kein Forschungs-DAG-Export.

Erkenntnisstatus: **Quellrefactor-Kandidat; Hostprüfung offen**. Die R71C-Hostlogs belegen nur das alte Referenzlemma. Falls Delta fehlgeht, bleibt die unveränderte R70/R71-Hostbasis Referenz.

## 4. Fadenkarte

Die 70 Fäden und 1.481 historischen Mitgliedschaften bleiben unverändert; der letzte vollständige R67-DAG wird nicht als neuer R72-Export ausgegeben. Redaktionsgate `NOT_READY`.
