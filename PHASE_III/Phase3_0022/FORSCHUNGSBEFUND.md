# CNNA Phase 3.0022 — Vorzeichenfreiheit und Response-Kovarianz

## Erkenntnisziel
Die Genesisordnung zeichnet eine Referenzorientierung aus, verbietet aber die inverse Wirkung nicht. Kein physikalisches Vorzeichengesetz, keine physikalische Zeit und kein sofortiger Geburtsabschluss werden als notwendig angenommen. Die bisherige Suche nach einem zwingend positiven Vorzeichen wird nicht als offene Pflicht fortgeführt. Die früheste Paarung bleibt eine explizite Konstruktionsregel bzw. eine durch kofinale Optimalität charakterisierte Struktur.

## Hostbasis
3.0021: 1019 produktiv integrierte und 24 isoliert kernelgeprüfte öffentliche Phase-III-Deklarationen. 0 Warnungen. Patch und Hostbaseline übernommen; 24 isolierte Deklarationen für Integration registriert. ZIP-Hash 3.0021: e0a861e59473f59e7de7830e407b8661ed3e8105d8facc3e22cbeb030492b5de. Die zuvor falsch weitergereichte Textbeilage wird durch diesen tatsächlichen Forschungsbefund ersetzt.

## Mathematische Konstruktion
Auf dem vorhandenen V sei M_s die Koeffizientenmaske. D_s=2M_s-I wirkt diagonal mit Zeichen +/-1, ist linear, selbstadjungiert, involutiv und energiepaarungserhaltend. Für jede vorgegebene Bool-Folge sigma auf den Paarblöcken wird die Maske auf geraden Indizes auf true, auf ungeraden auf sigma gesetzt. T_sigma=D_sigma J D_sigma. Daraus folgen die Koeffizienten (-s_k x_(2k+1), s_k x_(2k)), s_k=+/-1, und damit dieselben Transfers wie J, kofinale Optimalität, Schiefadjungiertheit, T_sigma²=-I, bilineare Isometrie. Die Bool-Folgen parametrisieren verschiedene Operatoren injektiv; alle true gibt J, alle false -J. Die Klassifikation von T mit vorgegebener Bool-Darstellung seiner ausgelesenen Blockzeichen ist bedingt; eine konstruktive gemeinsame Bool-Auswahl aus beliebigen reellen Blockzeichen ist nicht neu bewiesen.

Die endlichen Response-Ausdrücke verwenden die bereits vorhandene Kompression auf gerade Präfixe. Sie konvergieren stark auf V zu T_sigma, nicht nachgewiesen auf ganz H. Bei verschiedenem Blockzeichen ist die quadrierte Energiedistanz der Bilder der geraden Einheit genau 4.

## Kovarianz und Grenzen
D_s kommutiert mit allen Koeffizientenmasken. D_s M_ji D_s=s_j s_i M_ji auf V. Dies ist eine Kovarianz der Matrixeinheiten, keine Invarianz sämtlicher gerichteter Response-Daten. Der bereits konstruierte Grenzvektor L=p3cArityLimit hat in der normierten Inkrementbasis lauter von null verschiedene Koeffizienten (p3j_limit_scaled_increment, p3f_incrementQ_pos). Eine diagonale Zeicheninvolution, die L fixiert, ist deshalb die Identität. Das ist keine dynamische Einschränkung zulässiger T_sigma.

## Kontinuierliche Umkehr (mathematische Ableitung, keine neuen Lean-Sätze)
Auf dem vorhandenen vierdimensionalen Quaternionrahmen sind J4 und I4 schief, antikommutierend und quadrieren zu -Id. aJ4+bI4 ist für a²+b²=1 wieder schief, komplex und isometrisch. Für t in [0,1], r=1-t, a=(r²-t²)/(r²+t²), b=2rt/(r²+t²) entsteht ein stetiger Weg von J4 zu -J4. H_22=2a²; im Inneren ist der erste gerade Schnitt nicht invariant. Der Weg verlässt die feste optimale Paarblockklasse, aber nicht die komplexen Isometrien. Ein Wechsel innerhalb der festen Paarblockklasse ist bei stetiger Wirkung auf den Einheitsvektor unmöglich (quadrierte Distanz 4). Kein Zeitparameter der Physik wird daraus abgeleitet. Die Quaternionrahmenidentitäten sind vorhandener Bestand, der Weg selbst ist hier nur mathematisch und im endlichen exakten Modell geprüft.

## Evidenz
40 neue öffentliche Kandidaten in SignActions (24), SignCovariance (6), SignedResponse (10). Statische Quellenprüfung und 51208 exakte rationale Modellassertionen; keine lokale Lean-Ausführung. Rev48 und 196/289 bleiben offen. Allgemeine Komponentendomäne und ApproxData für beliebige Kontraktionen bleiben offen. BESTANDSSUCHE.json ist lexikalische Quellrecherche ohne semantische Vollständigkeitsgarantie.
