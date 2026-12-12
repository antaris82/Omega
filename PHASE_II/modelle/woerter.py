"""Endliche exakte Gegenproben zu unären Tripeln und festen Buchstaben.

Unäre Wörter werden durch ihre Tiefen m, n, k dargestellt. Für drei verschiedene
Tiefen mit n > k hat das zugehörige Tripel den Rohbruch (m - n, n - k).
Die Konstruktion des Rückzeugen wird unabhängig durch die Suche nach einer
passenden dritten Tiefe kontrolliert.

Für endliche Alphabete prüft eine zweite Suche, welche Permutationen ein
festes Nulltripel mit leerem drittem Wort und Wortlängen bis zwei zulassen.
Sie untersucht die Nullfaser. Die Existenz einer Sektion auf sämtlichen
rationalen Werten und die universellen mathematischen Aussagen erfordern
eigenständige Beweise.

Aufruf mit Python 3, Standardbibliothek. Das Programm braucht keine Eingaben
oder Dateien und schreibt die Ergebnisse als eine JSON-Zeile.
"""

from collections import Counter
from fractions import Fraction
from itertools import permutations, product
import json


def pruefe_unaere_tripel():
    anzahl_tripel = 0
    anzahl_rohbrueche = 0
    anzahl_zeugen = 0

    for m, n, k in product(range(25), repeat=3):
        if n > k and len({m, n, k}) == 3:
            wert = Fraction(m - n, n - k)
            if wert in (0, -1):
                raise AssertionError(f"Ausgeschlossener Wert {wert} bei {(m, n, k)}")
            anzahl_tripel += 1

    for zaehler, nenner in product(range(-24, 25), range(1, 13)):
        positivteil = max(0, zaehler)
        negativteil = max(0, -zaehler)
        m, n, k = positivteil + nenner, negativteil + nenner, negativteil
        zeuge_gueltig = n > k and len({m, n, k}) == 3
        erwartet = zaehler != 0 and zaehler != -nenner

        # Für das geprüfte Intervall ist k = max(0, -zaehler) höchstens 24.
        treffer = False
        for dritte_tiefe in range(25):
            zweite_tiefe = dritte_tiefe + nenner
            erste_tiefe = zweite_tiefe + zaehler
            if erste_tiefe >= 0 and len({erste_tiefe, zweite_tiefe, dritte_tiefe}) == 3:
                treffer = True
                break

        if zeuge_gueltig != erwartet or treffer != erwartet:
            raise AssertionError(f"Widerspruch im Bildtest für {(zaehler, nenner)}")
        if zeuge_gueltig:
            if (m - n, n - k) != (zaehler, nenner):
                raise AssertionError(f"Rohbruch des Zeugen falsch für {(zaehler, nenner)}")
            anzahl_zeugen += 1
        anzahl_rohbrueche += 1

    return {
        "raw_fraction_tests": anzahl_rohbrueche,
        "explicit_witnesses": anzahl_zeugen,
        "valid_depth_triples": anzahl_tripel,
    }


def pruefe_feste_buchstaben():
    anzahl_nach_fixpunkten = Counter()
    for aritaet in range(2, 6):
        alphabet = tuple(range(aritaet))
        woerter = [
            wort
            for laenge in range(3)
            for wort in product(alphabet, repeat=laenge)
        ]
        for permutation in permutations(alphabet):
            fixe_woerter = [
                wort for wort in woerter
                if tuple(permutation[a] for a in wort) == wort
            ]
            anzahl_fixpunkte = sum(permutation[a] == a for a in alphabet)
            # Das dritte Wort ist leer. Damit genügen zwei verschiedene feste
            # Wörter derselben positiven Länge als erste und zweite Adresse.
            nulltripel = any(
                len(u) > 0 and len(u) == len(v) and u != v
                for u, v in product(fixe_woerter, repeat=2)
            )
            if nulltripel != (anzahl_fixpunkte >= 2):
                raise AssertionError(f"Widerspruch in der Nullfaser für {permutation}")
            anzahl_nach_fixpunkten[anzahl_fixpunkte] += 1

    return {
        "permutations": sum(anzahl_nach_fixpunkten.values()),
        "by_fixed_letters": dict(sorted(anzahl_nach_fixpunkten.items())),
        "scope": "Wortlängen bis 2, leeres drittes Wort, feste Nullfaser.",
    }


if __name__ == "__main__":
    ergebnisse = {
        "unary": pruefe_unaere_tripel(),
        "fixed_letters": pruefe_feste_buchstaben(),
    }
    print(json.dumps(ergebnisse, ensure_ascii=False, sort_keys=True))
