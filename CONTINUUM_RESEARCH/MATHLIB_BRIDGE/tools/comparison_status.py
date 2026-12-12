#!/usr/bin/env python3
"""Check whether the historical downstream build still covers current sources.

This is a static invalidation gate, not a Lean build or an axiom audit.
Core-only additions outside the imported closure do not invalidate it.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import tomllib

B = Path(__file__).resolve().parents[1]
R = B.parents[1]
LOCK = B / 'COMPARISON_BASELINE_0200b.json'
ROOTS = ('Kinematics', 'Dynamics', 'Bridge', 'FoilCandidate')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def imports(path):
    # Strip nested Lean block comments and line comments without interpreting
    # comment markers inside quoted strings. The source inventory uses one
    # module per import line; reject unfamiliar header syntax rather than
    # silently certify an incomplete closure.
    raw = path.read_text()
    tokens = re.compile(r'/\-|-\/|--|"(?:\\.|[^"\\])*"|\n')
    out = []
    i = 0
    depth = 0
    for m in tokens.finditer(raw):
        if m.start() < i:
            continue
        if depth == 0:
            out.append(raw[i:m.start()])
        token = m.group()
        i = m.end()
        if token == '/-':
            depth += 1
            out.append(' ')
        elif token == '-/' and depth:
            depth -= 1
        elif token == '--' and not depth:
            end = raw.find('\n', i)
            i = len(raw) if end < 0 else end
        elif token == '\n':
            out.append('\n')
        elif not depth:
            out.append(token)
    if depth:
        raise ValueError(f'Unterminated comment in {path}')
    out.append(raw[i:])
    text = ''.join(out)
    result = set()
    for line in text.splitlines():
        if re.match(r'^\s*(?:(?:public|private|meta)\s+)*import\b', line):
            match = re.fullmatch(r'\s*(?:(?:public|private|meta)\s+)*import\s+([\w.]+)\s*', line)
            if not match:
                raise ValueError(f'Unrecognised import syntax in {path}: {line}')
            result.add(match.group(1))
    return result



def snapshot():
    cfg = tomllib.loads((R / 'lakefile.toml').read_text())
    owners = {}
    for lib in cfg['lean_lib']:
        settings = {k: v for k, v in lib.items() if k != 'globs'}
        for mod in lib['globs']:
            if mod in owners:
                raise ValueError(f'Duplicate core module: {mod}')
            owners[mod] = (R / lib['srcDir'] / (mod.replace('.', '/') + '.lean'), settings)
    ext = {p.relative_to(B).with_suffix('').as_posix().replace('/', '.'): p
           for k in ROOTS for p in (B / k).rglob('*.lean')}
    collisions = set(ext) & set(owners)
    if collisions:
        raise ValueError(f'Duplicate core/comparison module: {sorted(collisions)}')
    todo = set().union(*(imports(p) for p in ext.values())) - ext.keys()
    seen = {}
    while todo:
        mod = todo.pop()
        if mod in seen:
            continue
        if mod not in owners:
            if mod.split('.')[0] not in {'Mathlib', 'Lean', 'Init', 'Std'}:
                raise ValueError(f'Unresolved import: {mod}')
            continue
        path, settings = owners[mod]
        seen[mod] = {'path': path.relative_to(R).as_posix(), 'sha256': sha(path), 'library': settings}
        todo.update(imports(path) - seen.keys())
    paths = [B / n for n in ('lakefile.toml', 'lake-manifest.json', 'lean-toolchain')]
    paths += [R / n for n in ('lean-toolchain', 'lake-manifest.json')]
    paths += [B / 'tools/vendor_axiom_audit.py']
    paths += [R / 'RECOVERY_EVIDENCE/HOST_0200' / n for n in ('Phase3_0200_HOSTLOGS.zip', 'HOST_BASELINE.json', 'ENDPOINTS.tsv', 'Phase3_0200_HOSTPATCH.zip')]
    return {'comparison_sources': {p.relative_to(B).as_posix(): sha(p) for p in sorted(ext.values())},
            'core_import_closure': dict(sorted(seen.items())),
            'core_package_settings': {k: v for k, v in cfg.items() if k not in {'lean_lib', 'defaultTargets'}},
            'configuration_and_evidence': {p.relative_to(R).as_posix(): sha(p) for p in paths},
            'candidate_copy_matches_core': (not (B / 'Phase3_0125/MarkedChart.lean').exists()) or
                                           (B / 'Phase3_0125/MarkedChart.lean').read_bytes() ==
                                           (R / 'PHASE_III/Phase3_0125/MarkedChart.lean').read_bytes()}


def status(expected, current):
    changes = []
    for k in sorted(expected.keys() | current.keys()):
        old, new = expected.get(k), current.get(k)
        if old == new:
            continue
        if isinstance(old, dict) and isinstance(new, dict):
            changes += [f'{k}: {name}' for name in sorted(old.keys() | new.keys()) if old.get(name) != new.get(name)]
        else:
            changes.append(k)
    return changes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--snapshot', action='store_true')
    args = parser.parse_args()
    if args.snapshot:
        print(json.dumps(snapshot(), sort_keys=True, indent=2))
        return 0
    try:
        expected = json.loads(LOCK.read_text())['snapshot']
        current = snapshot()
        changes = status(expected, current)
        if changes or not current['candidate_copy_matches_core']:
            print('COMPARISON_REVALIDATION_REQUIRED (core build remains independent)')
            for change in changes[:30]:
                print(change)
            if not current['candidate_copy_matches_core']:
                print('Temporary MarkedChart copy differs from core candidate')
            return 1
    except (OSError, ValueError, KeyError) as e:
        print(f'COMPARISON_REVALIDATION_REQUIRED: {e}')
        return 1
    print(f'COMPARISON_SNAPSHOT_MATCH: {len(current["comparison_sources"])} external Lean sources; '
          f'{len(current["core_import_closure"])} configured core dependencies. Static match; no new Lean run. HOST_0200b warning-free build/audit PASS; HOST_0200c scoped 78-endpoint replay PASS; full imported environment replay PASS on Brotkasten; source/log evidence bound, raw export digest retained.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
