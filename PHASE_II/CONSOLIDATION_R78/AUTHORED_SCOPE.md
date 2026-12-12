# R78 – Hilbertraumabschluss im vertretenen Sinn (Bishop)

Stand: 22.11.2026. R72 ist letzter vollständiger Release; R78 ist eine inkrementelle Integrationskandidatenfassung.

## Mathematischer Geltungsbereich

`r78C_haarComplete_withRepresentatives` beweist auswahlfrei den Grenzwert einer Folge mit gegebenen `OmegaHaarNamedEnergyCauchy`-Vertretern und Cauchy-Modulus.

`r78C_surjective_of_represented` konstruiert für eine *bereits* durch `R78RepresentedFamily` beschriebene kompatible Projektionsfamilie ein globales Urbild. `r78C_represented_preimage_unique` beweist dessen Eindeutigkeit.

**Keine Bijektion des rohen Datentyps** `R78RepresentedFamily`: dieselbe Familie kann viele verschiedene Vertreter, Zeitpläne und Moduli besitzen. Die beiden Sätze belegen Existenz und Eindeutigkeit des Urbilds der **zugrunde liegenden Projektionsfamilie**, keine bijektive Funktion zwischen den beiden Trägern. Ebenso fehlt der Nachweis, dass alle globalen Klassen mit `R78RepresentedFamily`-Daten ausgerüstet sind.

Bedingte `r67C_HaarClassComplete` sowie `r77C_conditional_surjective(_of_choice)` bleiben unverändert gültig, sind aber als **Grenze – bedingt; Future-ToDo Auswahl** markiert. Kein weiterer auswahlfreier Angriff als verpflichtendes Hilbert-Abschlussziel.

## Stufenfolge

G537: `OmegaHaarAnchorIndex = {root : OmegaNode TreeN.zero, b : TreeN}`; `OmegaHaarAnchorLE a d` fordert `a.b ≤ d.b` und ausgewählte Erreichbarkeit von `a.root` von `d.root` mit `d.b+2` Labels. G223 enthält eine explizite kofinale Liste von Ω-Knoten, **nicht** eine nachgewiesene monotone kofinale Folge von Ankerindizes. Die mögliche Kandidatenfolge `⟨OmegaNode.spine (-TreeZ.ofN n), n⟩` ist zu prüfen; Monotonie und Kofinalität hängen von konkreten Ω-Erreichbarkeits-/Labelgrenzen ab und sind hier nicht kernelgeprüft. Keine stillschweigende ChoiceNN- oder Existenz-Elimination in `Type`.

## Restfragen, außerhalb des beschlossenen Vollständigkeitsrahmens

Globale `TreeR`-Norm via Quadratwurzel, energieerhaltende Isometrie nach G425, Spurinvarianz `Trace(P_a A)=Trace(A)`, Existenz einer kanonischen kofinalen Stufenfolge. Redaktionelles Gate weiterhin `NOT_READY`.
