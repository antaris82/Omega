#!/usr/bin/env python3
"""Negative controls for reconstruction of archived historical graph appends."""
from collections import Counter
from unittest.mock import patch
import json
import verify_knowledge_delta_chain as chain

if not __debug__:
    raise RuntimeError('Assertions required')
r = json.loads(chain.REG.read_text())
g = chain.GRAPH.read_bytes()
h = chain.digest(g)
counts = dict(Counter(line.split(b'\t', 1)[0].decode() for line in g.splitlines()))
root = chain.ROOT
cp = json.loads((root / chain.CP).read_text())
index = json.loads((root / chain.INDEX).read_text())['records']
archive_path = root / 'PHASE_II/ARCHIV_INDEX.tsv'
original_rows = chain.rows
archived = original_rows(archive_path)
# Select an actual missing historical export after the frozen checkpoint.
position = cp['graph_bytes']
for row in index[cp['links']:]:
    p, digest = row['host_export_path'], row['host_export_sha256']
    if not (root / p).is_file():
        matches = [a for a in archived if a['path'] == p and a['sha256'] == digest]
        assert matches
        size = int(matches[0]['size'])
        assert size > 1 and chain.digest(g[position:position + size]) == digest
        break
    position += (root / p).stat().st_size
else:
    raise AssertionError('No reconstructed post-checkpoint export: control would be vacuous')

def reject(fn):
    try:
        fn()
    except (AssertionError, KeyError):
        return
    raise AssertionError('Invalid reconstructed archive binding accepted')

def changed_rows(transform):
    def read(path):
        rows = original_rows(path)
        return transform(rows) if path == archive_path else rows
    return read

def selected(a):
    return a['path'] == p and a['sha256'] == digest

assert chain.check(r, h, counts, graph=g)
for transform in (
    lambda rows: [a for a in rows if not selected(a)],
    lambda rows: [dict(a, size=str(int(a['size']) + 1)) if selected(a) else a for a in rows],
    lambda rows: [dict(a, sha256='0' * 64) if selected(a) else a for a in rows],
):
    with patch.object(chain, 'rows', changed_rows(transform)):
        reject(lambda: chain.check(r, h, counts, graph=g))
# Modify a byte in the actual reconstructed append, not the frozen prefix.
offset = position + size // 2
bad = g[:offset] + bytes([g[offset] ^ 1]) + g[offset + 1:]
reject(lambda: chain.check(r, chain.digest(bad), counts, graph=bad))
assert chain.check(r, h, counts, graph=g)
print('PASS 4 nonvacuous compact-chain mutation controls and unchanged positive control')
