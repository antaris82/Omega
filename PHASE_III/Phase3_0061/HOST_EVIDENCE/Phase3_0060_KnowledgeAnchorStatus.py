#!/usr/bin/env python3
"""Phase3_0060 Hostkorrektur, Teil 3 (Wissensbasis, keine mathematische Änderung):
Die vier Guard-Anker zu Phase3_0058 (p3bh_*) stehen seit Host 3.0059 produktiv (HOST_STATUS_3.0059.tsv),
waren in RESEARCH_REGISTRY.json aber noch ISOLATED_KERNEL_CHECKED_INTEGRATION_PENDING. Zusätzlich wird
latest_host_evidence der Guard CNNA-PRIMITIVE-RESPONSE-METRIC-SEPARATION auf diese Statusdatei gesetzt.
Voraussetzung: Teil 2 (Phase3_0060_RegistryHashSubst.py) ist angewandt. Danach:
  python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/knowledge.py build   (deterministisch)
  Teil 4: CLEAN_MANIFEST.tsv per Textpatch Phase3_0060_KnowledgeAnchorStatus.patch."""
import hashlib, sys, os
IN_SHA  = 'e97b3d2eca83ec42a2ec3a96eca6454682453ee659847be9906dfd4f59b571ff'
OUT_SHA = '186ca813dc69e29c1fbf4b18832fbc38aa54a379e367d65cd122d4b3aa28e098'
P = 'ISOLATED_KERNEL_CHECKED_INTEGRATION_PENDING'; Q = 'PRODUCTIVE_HOST_CONFIRMED'
ANCH = [
 ('p3bh_finite_budget_bound','Phase3_0058.DedupBudget','PHASE_III/Phase3_0058/DedupBudget.lean',34,'5367a8996bac743a1972b37a6607b4ecc92f65a13edef13bed0c559ea07198d8'),
 ('p3bh_ambient_shift_not_surjective','Phase3_0058.AmbientShift','PHASE_III/Phase3_0058/AmbientShift.lean',74,'32324f1245fca4d5b4740c00cbdef93d2386205312680be2280a08c4f796583d'),
 ('p3bh_left_inverse_obstruction','Phase3_0058.LeftInverseObstruction','PHASE_III/Phase3_0058/LeftInverseObstruction.lean',132,'1ebe3fbaca3fe9627185eebb3b9c37b6c3c9a36c4a0ca4a8f6e4a1c8c5bc2341'),
 ('p3bh_left_inverse_budget_obstruction','Phase3_0058.LeftInverseObstruction','PHASE_III/Phase3_0058/LeftInverseObstruction.lean',151,'1ebe3fbaca3fe9627185eebb3b9c37b6c3c9a36c4a0ca4a8f6e4a1c8c5bc2341'),
]
GID = b'"id":"CNNA-PRIMITIVE-RESPONSE-METRIC-SEPARATION"'
OLD_LEH = b'"latest_host_evidence":{"host_run":"3.0054","path":"PHASE_III/Phase3_0055/HOST_EVIDENCE/HOST_STATUS_3.0054.tsv","sha256":"580498c6f17f806a41b6a8e0fe76b406566087af5bb6651a7c1ce9dd11b97432"}'
NEW_LEH = b'"latest_host_evidence":{"host_run":"3.0059","path":"PHASE_III/Phase3_0060/HOST_EVIDENCE/HOST_STATUS_3.0059.tsv","sha256":"dc51e049bcb385261f16a92f3eb9690f446dc5baead64da46e92038acca93b51"}'
p = sys.argv[1]; b = open(p, 'rb').read()
assert hashlib.sha256(b).hexdigest() == IN_SHA, 'Eingabe ist nicht die Registry nach Teil 2'
for d, m, path, line, sh in ANCH:
    old = ('{"declaration":"%s","module":"%s","path":"%s","line":%d,"source_sha256":"%s","status":"%s"}' % (d, m, path, line, sh, P)).encode()
    assert b.count(old) == 1, d
    b = b.replace(old, old.replace(P.encode(), Q.encode()))
i = b.find(GID); assert b.count(GID) == 1 and i > 0
j = b.find(OLD_LEH, i); assert j > i and b.find(b'"id":"', i + len(GID)) == -1 or b.find(b'"id":"', i + len(GID)) > j
b = b[:j] + NEW_LEH + b[j + len(OLD_LEH):]
h = hashlib.sha256(b).hexdigest(); assert h == OUT_SHA, h
os.remove(p); open(p, 'wb').write(b); print('PASS anchor status', IN_SHA[:8], '->', h[:8])
