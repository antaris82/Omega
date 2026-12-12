# R21/P15 – Architekturvertrag: LocalStar, GlobalOmega, LocalGlobalBridge

**Status:** verbindliche Regel für die **zukünftige Modulentwicklung**; physische Trennung im R21-Quellstand statisch geprüft, Lean-Hostbuild offen. 2026-11-12.

**Ziel:** Die mathematische Beziehung der lokalen Sternkonstruktion und des homogenen wurzellosen Ω-Baums ist **ein Forschungsergebnis, keine Voraussetzung**. Beide Konstruktionswege sollen unabhängig formalisiert werden können. Keine Äquivalenz wird vorausgesetzt, aber auch keine grundsätzlich ausgeschlossen.

## 1. Drei Schichten, getrennte logische Abhängigkeiten

| Schicht | Rolle | Darf importieren | Darf NICHT voraussetzen |
| --- | --- | --- | --- |
| `Foundation` | Allgemeine primitive Zahl-, Wort-, Listen- und Algebraobjekte | Andere primitive Grundlagen | LocalStar, GlobalOmega, LocalGlobalBridge |
| `LocalStar` | Lokale Sterne, ihre endlichen Rechnungen, lokale Kompositionen, mögliche globale Fortsetzungen aus Sternen | Foundation, lokale Vorgänger | GlobalOmega, LocalGlobalBridge |
| `GlobalOmega` | Wurzelloser homogener Ω-Baum, intrinsische Wörter, Enden und global hergeleitete primitive Aussagen | Foundation, globale Vorgänger | LocalStar, LocalGlobalBridge |
| `Interfaces/LocalGlobalBridge` und übrige `Interfaces` | Vergleiche, Charts, Restriktionen, Transporte, Schur-/DtN- und Response-Kopplungen | Beide Seiten und Foundation | Gleichheit ohne Beweis |

Die optionale **Verifikation/Audit** darf sämtliche Schichten importieren, ist aber keine primitive mathematische Voraussetzung.

Die Quellschicht wird durch `srcDir` in `lakefile.toml` bestimmt, **nicht** allein durch einen historisch überlieferten Modulpräfix wie `Rootless_Global`. Die 70 nun unter `Interfaces/LocalGlobalBridge/Rootless_Global/` liegenden Dateien behalten ihre historischen Lean-Modulnamen und Beweise; ihre neue **physische Zuordnung** ist ausdrücklich *kein* mathematischer Isomorphismus.

**R21-Zuordnung:** 655 Lean-Module insgesamt. 30 physisch eigenständige `GlobalOmega`-Module; 70 byteidentisch ausgelagerte gemischte `Rootless_Global`-Module in `LocalGlobalBridge`; neun bereits bestehende Interfaces-Module. Die übrigen Module sind insbesondere lokale Konstruktionen, Grundlagen, Tests und Verifikationsmodule. Das ist eine organisatorische Trennung; eine Zerlegung der historischen 70 gemischten Beweisketten in **inhaltlich unabhängige** Theoreme bleibt offen.

## 2. Zwei voneinander unabhängige Forschungswege

**Lokal-kompositioneller Weg:**

`lokaler Stern → kompatible Zusammensetzung lokaler Sterne → möglicher globaler b-ärer Baum L_b`.

Ob die Zusammensetzung einen zusammenhängenden, homogenen, wurzellosen Baum ergibt, welche Markierungen erforderlich sind und ob sie unabhängig von Zusammensetzungsreihenfolge ist, sind **offene mathematische Aussagen** und nicht Teil der Definition von `LocalStar`.

**Global-restriktiver Weg:**

`Ω → [zu definierende b-Familie / b→∞-Struktur] → Ω_b → im Untersuchungsfall Ω_4`.

Die in eckigen Klammern stehende Konstruktion ist bislang **keine als Grenzwert bewiesene Struktur**. Eine Familie endlicher Verzweigungsgrade, ein Kolimes und ein abzählbar unendlich verzweigter Baum sind nicht ohne Beweis gleichzusetzen. Auch die Pfeile aus Ω zu den entsprechenden Ausschnitten sind noch durch konkrete Definitionen und Eigenschaften zu begründen. Die Schreibweise `Ω_4` steht nur für den Spezialfall `b = 4` *nach* Definition eines allgemeinen `Ω_b`.

Jeder Weg muss seine **eigenen** Objekte und Voraussetzungen durch explizite Definitionen und Beweise rechtfertigen; die bloße Existenz des anderen Wegs darf nicht als Hilfsaxiom dienen.

## 3. Nur in der Bridge: mögliche Vergleichsergebnisse

Die späteren mathematischen Hypothesen sind **nicht** automatisch Sätze des Projekts:

- Vergleichsabbildungen `F_b : L_b → Ω_b` beziehungsweise `G_b : Ω_b → L_b`, zunächst nur wenn die Trägertypen und Abbildungen tatsächlich konstruiert sind.
- Einbettung, Surjektivität, Retraktion oder einseitige Umkehrbarkeit – jeweils **getrennt** prüfen.
- Isomorphismus nur mit strukturerhaltenden Abbildungen und nachgewiesenen Umkehrgesetzen `G_b ∘ F_b = id` und `F_b ∘ G_b = id`, gegebenenfalls relativ zu Markierungen, Quotienten und präziser Wahl der Baumstruktur.
- Separate Response-Verträglichkeit: Gegeben geeignete `R_lokal`, `R_global` und `H`, wäre `H ∘ R_lokal = R_global ∘ F_b` eine eigenständig zu beweisende Kommutativität. Eine Baumequivalenz alleine erzwingt sie **nicht**.
- Ein funktionierender downstream-Ansatz (z. B. Schur-/DtN-Reduktion, geometrische oder physikalische Interpretation) kann einen Vergleich **motivieren oder empirisch stützen**, aber keine nicht bewiesene Vergleichsabbildung ersetzen.

Die Unmöglichkeit einer solchen Beziehung darf ebenso wenig stillschweigend vorausgesetzt werden wie ihre Existenz. Negative Resultate müssen ihre konkreten Voraussetzungen enthalten.

## 4. Keine eingebaute aritätsbezogene Teleologie

`b=4` ist derzeit eine **anthropologisch motivierte, externe Fallauswahl**. Es ist **keine** als Theorem abgeleitete oder notwendige Wahl. Weder eine allgemeine mathematische Auswahlregel noch ihr Nichtbestehen wird als Voraussetzung verlangt. Bei möglicher zukünftiger Regel sind die Voraussetzungen und die Auswirkungen separat zu prüfen.

**Insbesondere bleibt `b > 4` mathematisch zulässig**, solange die jeweilige Konstruktion definiert ist. Ein auf `b=4` eingeschränkter Satz ist als solcher zu kennzeichnen und niemals stillschweigend auf Ω oder beliebiges `b` zu übertragen.

## 5. Primärebene ≠ effektive Response

Das primitive Wort-/Ω-Baumgerüst verwendet **Einheitskantengewichte 1**. Effektive rationale Kopplungen können durch Schur-/DtN-Reduktion entstehen und gehören dann zur Response- beziehungsweise Vergleichsebene. Diese Ebenen dürfen weder in Definitionen noch in Beweisinterpretationen vertauscht werden. Eine nachgelagerte Response kann nicht rückwirkend primitive Kantenparameter begründen.

## 6. Minimaler Kontrollmechanismus (keine großen Audits)

- `bash SOLL_REFACTOR/tools/p15/host_check.sh static` prüft exakt die R20→R21-Quelldateiverschiebung, Lake-Zuordnung und alle **transitiven** unerlaubten Importabhängigkeiten. Kein Lean-Aufruf.
- `bash SOLL_REFACTOR/tools/p15/host_check.sh build` ergänzt **drei gezielte** Lean-Buildziele für lokale Konstruktion, globales Ende und gemischte Bridge. Keine vollständige `lake build`-Pflicht, kein `lake check`, kein Environment-Export, keine umfangreichen Audits.
- Die laufende Grenzprüfung in `SOLL_REFACTOR/tools/p15/check_layers.py` gilt auch für künftige Module, sofern sie über die Lake-Globs erfasst sind. Neue reine GlobalOmega-Module dürfen nicht durch indirekte Imports in Bridges wechseln; solche Arbeit gehört zunächst in die Bridge.
- Prüfererfolg bestätigt nur **Quell- und Importstruktur** beziehungsweise nach Host-Build Lean-Typprüfung. Er bestätigt **keine** globale/lokale Äquivalenz und keine neue Physik.

**Erlaubte künftige Forschungsänderung:** Der Nachweis einer Äquivalenz, eine konstruktive Zusammensetzung von Sternen zu einem globalen Baum, eine begründete andere Arity-Auswahl oder eine weitergehende Entflechtung sind ausdrücklich zugelassen. Sie werden als neue Sätze unter ihren bewiesenen Voraussetzungen ergänzt, nicht als rückwirkend bestehende Axiome eingetragen.
