"""Exaktes endliches Kontrollmodell zur Multiplizität primitiver Cut-Trunkierungen.

Der gerichtete Baum hat die Kanten 0→1, 1→2 und 0→3. Der zu einer Kante
gehörige Schnitt ist die Komponente unterhalb ihres Kindes. Für jede
Kantenliste wird das Trunkat direkt als Summe von Schnittpotentialen mit
Ankerkorrektur berechnet. Die gesondert ermittelten Kantenmultiplizitäten
liefern den Vergleichswert. Alle Rechnungen verwenden ganze Zahlen.

Der Test deckt alle vier Anker, Listen der Längen 0 bis 3 und Potentiale
mit Knotenwerten aus {-1, 0, 1} auf diesem Baum ab. Er prüft keine
Aussage über sämtliche Ω-Bäume oder Listen und führt keinen Lean-Beweis aus.
Start mit: python3 cuts.py
"""

from collections import Counter
from itertools import product
import json


EDGES = ((0, 1), (1, 2), (0, 3))
CHILD_COMPONENTS = ({1, 2}, {2}, {3})
VERTICES = tuple(range(4))
EDGE_INDICES = tuple(range(len(EDGES)))


def edge_drops(potential):
    """Spannungsabfall in der Konvention des Projekts: Eltern minus Kind."""
    return tuple(potential[parent] - potential[child] for parent, child in EDGES)


def truncate(anchor, edge_list, potential):
    """Werte der verankerten Summe. Jeder Listeneintrag trägt einmal bei."""
    drops = edge_drops(potential)
    cut_sum = tuple(
        sum(-drops[edge] for edge in edge_list if vertex in CHILD_COMPONENTS[edge])
        for vertex in VERTICES
    )
    return tuple(potential[anchor] + value - cut_sum[anchor] for value in cut_sum)


def verify(condition, property_name, **inputs):
    if not condition:
        raise AssertionError(f'{property_name}: {inputs!r}')


def test_cut_model():
    lists = [
        seq
        for length in range(4)
        for seq in product(EDGE_INDICES, repeat=length)
    ]
    potentials = tuple(product((-1, 0, 1), repeat=len(VERTICES)))
    # Vor dem Schnitt ist der Wert 1, dahinter 0. So wird jede Kante einzeln geprüft.
    unit_probes = [
        tuple(int(vertex not in component) for vertex in VERTICES)
        for component in CHILD_COMPONENTS
    ]
    stats = {
        'vertices': len(VERTICES),
        'edges': len(EDGES),
        'anchors': len(VERTICES),
        'lists': len(lists),
        'potentials': len(potentials),
        'edge_formula_equalities': 0,
        'list_idempotence_profiles': 0,
        'operator_equality_profiles': 0,
        'commutation_probes': 0,
        'orthogonality_profiles': 0,
    }
    for anchor in VERTICES:
        for first in lists:
            multiplicity = Counter(first)
            idempotent_on_all_potentials = True
            for potential in potentials:
                result = truncate(anchor, first, potential)
                verify(result[anchor] == potential[anchor], 'Ankerwert', anchor=anchor, first=first)
                expected = tuple(
                    multiplicity[edge] * drop for edge, drop in enumerate(edge_drops(potential))
                )
                verify(edge_drops(result) == expected, 'Kantenabfall', anchor=anchor, first=first, potential=potential)
                stats['edge_formula_equalities'] += len(EDGES)
                if truncate(anchor, first, result) != result:
                    idempotent_on_all_potentials = False
            duplicate_free = len(set(first)) == len(first)
            verify(idempotent_on_all_potentials == duplicate_free, 'Idempotenz', anchor=anchor, first=first)
            stats['list_idempotence_profiles'] += 1
            for second in lists:
                identical_on_unit_probes = all(
                    truncate(anchor, first, probe) == truncate(anchor, second, probe)
                    for probe in unit_probes
                )
                verify(identical_on_unit_probes == (multiplicity == Counter(second)), 'Kantenvielfachheiten',
                       anchor=anchor, first=first, second=second)
                stats['operator_equality_profiles'] += 1
                for probe in unit_probes:
                    forward = truncate(anchor, first, truncate(anchor, second, probe))
                    reverse = truncate(anchor, second, truncate(anchor, first, probe))
                    verify(forward == reverse, 'Kommutation', anchor=anchor, first=first, second=second, probe=probe)
                    stats['commutation_probes'] += 1
                zero_on_single_edge_tests = all(
                    edge_drops(truncate(anchor, first, probe))[edge]
                    * edge_drops(truncate(anchor, second, probe))[edge] == 0
                    for edge, probe in enumerate(unit_probes)
                )
                verify(zero_on_single_edge_tests == set(first).isdisjoint(second), 'Orthogonalität',
                       anchor=anchor, first=first, second=second)
                stats['orthogonality_profiles'] += 1
    return {**stats, 'all_assertions': True}


if __name__ == '__main__':
    print(json.dumps(test_cut_model(), ensure_ascii=False, indent=2))
