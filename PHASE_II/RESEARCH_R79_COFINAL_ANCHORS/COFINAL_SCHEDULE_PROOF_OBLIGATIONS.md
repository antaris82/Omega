# R79 – Kofinale Haar-Ankerfolge: Beweispflichten, keine kernelgeprüfte Instanz

Quellen: `Rootless_Global/G537HaarAnchoredStageOrder.lean` Z.10–15; `Rootless_Global/G223ExplicitCofinalSchedule.lean` Z.93–174; `R78C_BishopCompleteness.lean` Definition `R77CofinalSchedule`.

## Kandidat

`stage(n).root := OmegaNode.spine (-TreeZ.ofN n)` und `stage(n).b := n` (Hypothese).

### Zu beweisen

(1) Für `n ≤ m` gilt `OmegaSelectedWordReach TreeN.zero (stage m).root (TreeN.succ (TreeN.succ m)) (stage n).root`. Das ist **nicht** die `omegaHaarAnchorLE_common`-Existenzaussage.

(2) Für jeden Anker `a=(root,b)` ist ein n konstruktiv zu finden mit `b≤n` und `OmegaSelectedWordReach TreeN.zero (stage n).root (TreeN.succ (TreeN.succ n)) root`. Beides muss mit den eingebetteten `TreeN`-Buchstaben der tatsächlichen Omega-Wortdarstellung vereinbar sein. G223 deckt Ω-Knoten durch *Listen*, nicht automatisch in dieser Ankerordnung.

(3) Die zwei Beweise müssen in `Prop` unabhängig von `ChoiceNN` erfolgen, sodass anschließend eine reale `R77CofinalSchedule`-Struktur ohne Auswahl konstruiert wird.

Bis dahin: `NOT_PROVED`, keine Behauptung einer kanonischen Stufenfolge.
