#!/usr/bin/env python3
"""Phase3_0060 Hostkorrektur, Teil 2: RESEARCH_REGISTRY.json (einzeilig, daher kein Zeilendiff).
Ersetzt ausschließlich die Quellhashes der zwei korrigierten Module. Ein- und Ausgabe sind hashgesichert.
Aufruf (aus dem Projektwurzelverzeichnis): python3 -I Phase3_0060_RegistryHashSubst.py RESEARCH_REGISTRY.json"""
import hashlib, sys, os
IN_SHA  = '6849b928f38557d9bd5c10a48059a95423fa18c81b436320e833b2cfe0d70554'

SUBST = [  # (alt, neu, erwartete Anzahl)
 ('ad61c1b9322dd31f4003fc50e03159e61de08d16732c75c7c76903b051464bd6','d3e5f65a7fcb690ad74fda5144e554f6da426c58dce8a5ee0a3fdcd5fbaeaa8f',15),  # DefectTransport.lean
 ('44fa916cae840da15b325df85434f60e26eeb8583d94f2df8b690046f54f6423','1274ed633d20e5db9497e8588184588bebc5223f9f6ddebd00d6477337198d7d',5),   # OmegaDefectBridge.lean
]
OUT_FULL = 'e97b3d2eca83ec42a2ec3a96eca6454682453ee659847be9906dfd4f59b571ff'
p = sys.argv[1]; b = open(p, 'rb').read()
assert hashlib.sha256(b).hexdigest() == IN_SHA, 'Eingabe ist nicht die gelieferte 3.0060-Registry'
for old, new, n in SUBST:
    assert b.count(old.encode()) == n, (old[:8], b.count(old.encode()))
    b = b.replace(old.encode(), new.encode())
h = hashlib.sha256(b).hexdigest(); assert h == OUT_FULL, h
os.remove(p); open(p, 'wb').write(b); print('PASS registry', IN_SHA[:8], '->', h[:8])
