#!/usr/bin/env python3
"""R21 ongoing boundary check; source import graph only (not a Lean proof)."""
from pathlib import Path
import re, tomllib

ROOT = Path(__file__).resolve().parents[3]
CONF = tomllib.loads((ROOT / 'lakefile.toml').read_text())
LIBS = CONF['lean_lib']
DEFAULT = set(CONF['defaultTargets'])
assert len(set(l['name'] for l in LIBS)) == len(LIBS), 'duplicate Lake library'
assert DEFAULT <= {x['name'] for x in LIBS}
locations = {}
for lib in LIBS:
    for name in lib['globs']:
        path = ROOT / lib['srcDir'] / (name.replace('.', '/') + '.lean')
        assert name not in locations, ('duplicate module', name)
        assert path.is_file(), ('missing module source', name, str(path))
        locations[name] = (path, lib['srcDir'])
assert locations, 'empty module graph'
# Always classify by actual physical source layer, not by a historical module prefix.
local = {n for n, (_, src) in locations.items() if n.startswith('LocalStar.') and not src.startswith('Foundation/')} | {n for n, (_, src) in locations.items() if src.startswith('LocalStars/') or src.startswith('LocalStar/')}
primitive = {n for n, (_, src) in locations.items() if src.startswith('GlobalOmega/')}
foundation = {n for n, (_, src) in locations.items() if src.startswith('Foundation/')}
bridges = {n for n, (_, src) in locations.items() if src.startswith('Interfaces/')}
assert local and primitive and foundation and bridges, 'required layers missing'
assert all(src.startswith(('Interfaces/LocalGlobalBridge', 'GlobalOmega/')) for n, (_, src) in locations.items() if n.startswith('Rootless_Global.')), 'all rootless-global modules must belong to a declared construction or bridge layer'
imports = {}
for name, (path, _) in locations.items():
    src = path.read_text()
    imps = re.findall(r'^(?:public\s+|private\s+)?import\s+([A-Za-z_][\w.]*)\b', src, re.M)
    unresolved = set(imps) - set(locations) - {'Lean', 'Init'}
    assert not unresolved, (name, 'unmapped imports', sorted(unresolved))
    imports[name] = [x for x in imps if x in locations]
cache, visiting = {}, set()
def reach(n):
    if n in cache:
        return cache[n]
    assert n not in visiting, ('import cycle', n)
    visiting.add(n)
    result = {n}
    for dep in imports[n]:
        result.update(reach(dep))
    visiting.remove(n)
    cache[n] = result
    return result
for n in locations:
    reach(n)
# Only shared Foundation sources may be used by either primitive branch.
for n in sorted(local):
    bad = cache[n] & (primitive | bridges)
    assert not bad, ('LocalStar depends on GlobalOmega or bridge', n, sorted(bad)[:12])
for n in sorted(primitive):
    bad = cache[n] & (local | bridges)
    assert not bad, ('GlobalOmega depends on LocalStar or bridge', n, sorted(bad)[:12])
for n in sorted(foundation):
    bad = cache[n] & (local | primitive | bridges)
    assert not bad, ('Foundation depends on constructed branches', n, sorted(bad)[:12])
assert not (local & primitive or primitive & bridges or local & bridges)
assert all(not (cache[n] & local and cache[n] & primitive) for n in locations if n.startswith('Rootless_Global.') and n not in bridges), 'mixed global name outside bridge'
print('PASS R21 LAYER BOUNDARY: total', len(locations), 'LocalStar', len(local),
      'GlobalOmega independent', len(primitive), 'Foundation', len(foundation),
      'Interfaces/Bridges', len(bridges))
print('PASS: zero transitive LocalStar→GlobalOmega/Interfaces, GlobalOmega→LocalStar/Interfaces, Foundation→either')
print('NOTE: import separation is a syntactic architecture invariant, NOT a theorem about tree/response equivalence')
