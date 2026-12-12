# Rev28 – Kantenintegration und approximative Wertebereichsalternative

Basis: Rev27, hostbestätigt (1565 Jobs, 17 Hauptsätze, 18 Konstanten im neuen Modul). Kein Patch. Alle 1450 bisherigen Lake-Quellen bleiben unverändert. G746 von Claude wird byteidentisch übernommen; der externe Kerneltest gegen Rev27 ist durch SHA-256 und sechs Axiomabfragen belegt. Die produktive Integration bleibt bis zum Rev28-Hostschritt offen. Zwei weitere öffentliche Hilfssätze sind im externen Log nicht einzeln abgefragt; die gesamte Datei wurde dort erfolgreich elaboriert.

## G747 – Unbeschränkte Kantenintegration

Kandidaten: Die endlichen Erschöpfungsintegrale besitzen für jede feste Kante schließlich exakt die vorgegebenen Werte. Die vorhandene endliche Wegformel aus G0j56 rekonstruiert daher ein eindeutig gepinntes Potential mit beliebiger reeller Kantenbelegung, ohne globale Energie- oder Auswahlannahme. Die globale Subtypbedingung `OmegaPinnedRealEnergyCarrier` ist exakt die uniforme Schranke der endlichen Quadratsummen (keine behauptete Existenz einer unendlichen Summe). Energieproben werden erhalten. Die universelle Restenergiebedingung ist äquivalent zur Cauchy-Eigenschaft der Erschöpfungsquadratsummen aller solchen Belegungen; universelle Haar-Repräsentierbarkeit ist ankerunabhängig und entspricht dem Vertrag aus simultanen Kantennamen und SupData. Der primitive Baum ist wesentlich; Zyklen würden Integrabilitätsbedingungen benötigen.

## G748 – Wertebereich

Kandidaten: Für eine nach oben beschränkte reelle Folge ist die approximative Alternative `(∃ i, a < f i) ∨ (∀ n, f n ≤ a + eps k)` für jede Schwelle und Präzision äquivalent zu beliebig gut approximierenden Folgengliedern nahe der oberen Grenze. Die Alternativen dürfen überlappen. Die Rasterargumentation ist endlich und benötigt keine Auswahl für unendlich viele Präzisionen gleichzeitig. Über G745/G747 entspricht der Wertebereichsvertrag der universellen Restenergiebedingung für quadratisch beschränkte Kantenbelegungen. LPO allein für unbenannte reelle Folgen bleibt offen. Keine Unabhängigkeit und keine Gültigkeit von LPO oder ChoiceNN behauptet.

## Prämissen

13 frühere ungeklärte Kopfklassen relativ klassifiziert, 484 ungeklärt. 7 Vertragsaktualisierungen vorgesehen; tatsächlich auf die vorhandenen Kopfklassen aufgelöste Anzahl siehe Registry. 2746 Bindervorkommen mit Vertragsreferenz. Keine automatische Satzfreigabe durch Kopfklassifikation. Rev23/24 ist die letzte vollständige mechanische Bindererfassung; neue Satzköpfe sind vorläufig manuell erfasst. Nach neuem Hostbuild den vorhandenen mechanischen Export aktualisieren; kein erneuter Vollcheck notwendig.

## Prüfung

G746 extern kernelgeprüft; G747/G748 statisch/informell geprüft, Kerneltest offen. Das endliche rationale Modell dient nur als Gegenrechnung, nicht als Nachweis für beliebige reelle Familien. Host: `bash PHASE_II/REV28/check_host.sh`. Keine Hostlogs im Archiv. Kein `lake check` für diesen inkrementellen Schritt.
