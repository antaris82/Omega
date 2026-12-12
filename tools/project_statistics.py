#!/usr/bin/env python3
"""Deterministic source census and graph-coverage view; no Lean execution or new research status.
Run from anywhere. Default prints the Markdown report; --write updates the two views;
--check compares them byte for byte; --json prints the aggregate machine-readable data.
"""
import argparse
import collections
import csv
import hashlib
import json
from pathlib import Path
import re
import tomllib
import zipfile

ROOT = Path(__file__).resolve().parents[1]
E = ROOT / 'CURRENT_RELEASE_EVIDENCE'
BRIDGE = ROOT / 'CONTINUUM_RESEARCH/MATHLIB_BRIDGE'
REPORT = ROOT / 'docs/PROJECT_STATISTICS.md'
BEGIN = '<!-- BEGIN GENERATED PROJECT STATISTICS -->'
END = '<!-- END GENERATED PROJECT STATISTICS -->'
EXCLUDE = {'.git', '.lake', '__pycache__', 'CLEAN_HOST_LOGS'}
AUDIT_LIBS = {'Audit', 'ReleaseAudit', 'LocalStarAudit', 'ResearchAudit'}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def load(path):
    return json.loads(path.read_text(encoding='utf-8'))


def rows(path):
    with path.open(encoding='utf-8', newline='') as f:
        yield from csv.DictReader(f, delimiter='\t')


def lines(text):
    # Physical lines (including a final unterminated line), not statements or SLOC.
    a = text.splitlines()
    return len(a), sum(bool(s.strip()) for s in a)


def metric(paths, measures):
    return dict(files=len(paths), loc=sum(measures[p][0] for p in paths),
                nonblank=sum(measures[p][1] for p in paths))


def grouped(paths, key, measures):
    groups = collections.defaultdict(set)
    for p in paths:
        groups[key(p)].add(p)
    return {k: metric(v, measures) for k, v in sorted(groups.items())}


def collect():
    paths = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*')
             if p.is_file() and not EXCLUDE.intersection(p.relative_to(ROOT).parts)}
    code = {p for p in paths if Path(p).suffix in {'.lean', '.py', '.sh', '.ipynb'}}
    measures = {}
    for p in sorted(code):
        text = (ROOT / p).read_text(encoding='utf-8')
        if p.endswith('.ipynb'):
            book = json.loads(text)
            lang = book.get('metadata', {}).get('language_info', {}).get('name')
            require(lang == 'python', f'Unclassified notebook language: {p}: {lang}')
            cells = [lines(''.join(c['source'])) for c in book['cells'] if c['cell_type'] == 'code']
            measures[p] = tuple(sum(c[i] for c in cells) for i in range(2))
        else:
            measures[p] = lines(text)
    reg = load(ROOT / 'RESEARCH_REGISTRY.json')
    mods = reg['modules']
    byname = {m['m']: m for m in mods}
    bypath = {m['p']: m for m in mods}
    native = {m['p'] for m in mods}
    require(len(native) == len(byname) == len(mods), 'Duplicate registered modules')
    inv = list(rows(ROOT / 'tools/export/PROJECT_MODULES.tsv'))
    require({(m['m'], m['p']) for m in mods} == {(r['module'], r['source']) for r in inv}
            and len(inv) == len(mods), 'Registry/export inventory mismatch')
    for r in inv:
        require(sha(ROOT / r['source']) == r['sha256'], f'Native source mismatch: {r["source"]}')
    cfg = tomllib.loads((ROOT / 'lakefile.toml').read_text())
    require({(name, (Path(lib['srcDir']) / (name.replace('.', '/') + '.lean')).as_posix())
             for lib in cfg['lean_lib'] for name in lib['globs']} == {(m['m'], m['p']) for m in mods},
            'Lake/registry inventory mismatch')
    audit = {m['p'] for m in mods if m['lib'] in AUDIT_LIBS}
    verification = {m['p'] for m in mods if m['layer'] == 'Verification'}
    pending = {m['p'] for m in mods if m['layer'] == 'Pending'}
    require(audit <= verification, 'Audit library outside verification layer')
    snap = load(ROOT / 'RECOVERY_EVIDENCE/HOST_0200b/HOST_COMPARISON_SNAPSHOT.json')
    cp = BRIDGE.relative_to(ROOT).as_posix() + '/'
    comparison = {cp + p for p in snap['comparison_sources']}
    for p, h in snap['comparison_sources'].items():
        require(sha(BRIDGE / p) == h, f'Comparison source mismatch: {p}')
    bc = tomllib.loads((BRIDGE / 'lakefile.toml').read_text())
    require(all(lib['globs'] == [lib['name'] + '.+'] for lib in bc['lean_lib']), 'Comparison glob policy changed')
    actual_comparison = {p for p in code if p.endswith('.lean') and
                         any(p.startswith(cp + lib['name'] + '/') for lib in bc['lean_lib'])}
    require(actual_comparison == comparison, 'Comparison inventory mismatch')
    lean = {p for p in code if p.endswith('.lean')}
    require(native <= lean and comparison <= lean and not native & comparison, 'Lean source partition')
    other = lean - native - comparison
    py = {p for p in code if p.endswith('.py')}
    shell = {p for p in code if p.endswith('.sh')}
    notebook = {p for p in code if p.endswith('.ipynb')}
    phase_exact = {p for p in py if re.fullmatch(r'PHASE_III/Phase3_\d+/EXACT_CHECK\.py', p)}
    verification_by_lib = grouped(verification, lambda p: bypath[p]['lib'], measures)
    native_by_layer = grouped(native, lambda p: bypath[p]['layer'], measures)
    result = {
        'source': {'native_registered': metric(native, measures),
                   'native_mathematical_layers': metric(native - verification - pending, measures),
                   'native_audit_libraries': metric(audit, measures),
                   'native_verification_other': metric(verification - audit, measures),
                   'native_pending': metric(pending, measures),
                   'comparison': metric(comparison, measures),
                   'other_lean': metric(other, measures),
                   'all_lean': metric(lean, measures),
                   'python': metric(py, measures), 'shell': metric(shell, measures),
                   'python_notebooks': metric(notebook, measures),
                   'phase_iii_exact_regression_files': metric(phase_exact, measures)},
        'native_by_layer': native_by_layer,
        'verification_by_library': verification_by_lib,
        'comparison_by_library': grouped(comparison, lambda p: p[len(cp):].split('/')[0], measures),
        'other_lean_by_root': grouped(other, lambda p: p.split('/')[0], measures),
        'python_by_root': grouped(py, lambda p: p.split('/')[0], measures),
        'notebooks_by_root': grouped(notebook, lambda p: p.split('/')[0], measures),
        'shell_by_root': grouped(shell, lambda p: p.split('/')[0], measures),
        'libraries': len(cfg['lean_lib']),
        'registry_entries': len(reg['satzindex']),
        'registered_modules': len(mods),
        'premise_classes': dict(sorted(collections.Counter(v['kanonizitaet'] for v in reg['praemissen_klassen'].values()).items())),
        'premise_watch_entries': len(reg['premise_watchlist']),
    }
    result['all_source_files'] = metric(code, measures)
    status = load(E / 'STATUS.json')
    for fname, key in [('environment.tsv', 'global_environment_sha256'), ('graph.tsv', 'global_graph_sha256'),
                       ('premises.tsv', 'global_premises_sha256')]:
        require(sha(E / fname) == status[key], f'Stale host export: {fname}')
    env_kinds = collections.Counter()
    env_modules = set()
    env_names = set()
    theorem_names = set()
    for r in rows(E / 'environment.tsv'):
        if r['record'] == 'M':
            env_modules.add(r['module'])
        elif r['record'] == 'C':
            require(r['name'] not in env_names, f'Duplicate environment constant {r["name"]}')
            env_names.add(r['name'])
            env_kinds[r['kind']] += 1
            if r['kind'] == 'theorem':
                theorem_names.add(r['name'])
    require(env_modules == set(byname), 'Environment module coverage')
    require(len(env_names) == status['constants'] and len(theorem_names) == status['theorems'], 'Environment counts')
    require(theorem_names <= set(reg['satzindex']), 'Registry theorem coverage')
    result['environment_kinds'] = dict(sorted(env_kinds.items()))
    result['environment_total'] = len(env_names)
    result['registry_other_anchors'] = len(set(reg['satzindex']) - theorem_names)
    with (E / 'premises.tsv').open(encoding='utf-8') as f:
        prem = collections.Counter(l.split('\t', 1)[0] for l in f)
    require(prem['B'] == status['binder_records'], 'Premise binder count')
    result['binder_records'] = prem['B']
    # Same graph semantics as tools/fadenkarte/fadenkarte.py; union sets, never sum overlapping cones.
    fc = load(E / 'FADEN_CONFIG_CURRENT.json')
    fm = load(E / 'FADENKARTE/FADENKARTE.json')
    fp = fm['provenienz']
    for p, key in [(E/'graph.tsv','graph_sha256'), (ROOT/'RESEARCH_REGISTRY.json','registry_sha256'),
                   (E/'FADEN_CONFIG_CURRENT.json','config_sha256'), (E/'binders.tsv','binder_sha256')]:
        require(sha(p) == fp[key], f'Stale thread map binding: {p.name}')
    N = {}
    refs = collections.defaultdict(set)
    counts = collections.Counter()
    with (E/'graph.tsv').open(encoding='utf-8') as f:
        for l in f:
            a = l.rstrip('\n').split('\t'); k = a[0]
            if k == 'N':
                require(a[1] not in N, f'Duplicate graph node {a[1]}')
                N[a[1]] = (a[2], a[3])
            elif k in ('T', 'V'):
                refs[a[1]].add(a[2])
            else:
                continue
            counts[k] += 1
    require(dict(counts) == status['graph_counts'] and set(N) <= env_names, 'Graph identity/count coverage')
    P = {n for n, (m, _) in N.items() if byname[m]['layer'] not in fc['ausgeschlossene_schichten']}
    uses = {n: (refs[n] & P) - {n} for n in P}
    def closure(start):
        seen = set(start); todo = list(start)
        while todo:
            for y in uses[todo.pop()] - seen:
                seen.add(y); todo.append(y)
        return seen
    targets = set(); support = set(); main = []
    for h in fm['hauptfaeden']:
        t = set(h['ziele']); require(t <= P and len(t) == h['ziele_anzahl'], 'Target coverage')
        cone = closure(t); targets |= t; support |= cone
        thms = sum(N[n][1] == 'thm' for n in cone)
        require(len(cone) == h['traeger_konstanten'] and thms == h['traeger_saetze'], f'Cone mismatch: {h["id"]}')
        main.append(dict(id=h['id'], targets=len(t), support_nodes=len(cone), support_theorems=thms))
    ids = {i for t in reg['threads'] for i in t['modules']}
    member = {n for n in P if byname[N[n][0]]['id'] in ids}
    basis = {n for n in P if byname[N[n][0]]['layer'] in fc['basisschichten']}
    outside = P - support
    side = {n for n in outside if uses[n] & (support - basis)}
    def scope(nodes):
        return dict(nodes=len(nodes), theorems=sum(N[n][1]=='thm' for n in nodes),
                    modules=len({N[n][0] for n in nodes}))
    require(len(P) == fp['included_nodes'] and len(mods)-len(ids) == fp['unassigned_modules'], 'Thread coverage count')
    require(round(len(member)/len(P),3) == load(E/'FADENKARTE/ABDECKUNG.json')['fadenabdeckung'], 'Membership fraction')
    result['graph'] = dict(counts=dict(counts), all=scope(set(N)), narrative=scope(P),
        excluded=scope(set(N)-P), selected_targets=scope(targets), support_union=scope(support),
        outside_support=scope(outside), direct_side_nodes=scope(side),
        remaining_outside=scope(outside-side), member=scope(member), nonmember=scope(P-member),
        member_inside_support=scope(member & support), member_outside_support=scope(member-support),
        registry_threads=len(reg['threads']), member_modules=len(ids), unassigned_modules=len(mods)-len(ids),
        main_threads=main)
    reconstruction = load(E/'THREAD_RECONSTRUCTION/SUMMARY.json')
    for rel,h in reconstruction['input_sha256'].items():
        require(sha(ROOT/rel)==h, 'Stale current reconstruction input: '+rel)
    require(reconstruction['narrative_nodes']==len(P) and reconstruction['prior_member_nodes']==len(member) and reconstruction['selected_main_union_nodes']==len(support), 'Reconstructed scope mismatch')
    result['thread_reconstruction'] = {k:v for k,v in reconstruction.items() if isinstance(v,int)}
    # Host-reported audit scopes are different, overlapping denominators.
    summary = re.fullmatch(r'FULL PROJECT AXIOMS PASS: (\d+) non-audit constants; (\d+) audit constants; (\d+) audit constants with Classical.choice', status['global_axiom_summary'])
    require(summary is not None, 'Unrecognized host axiom summary')
    non_audit, audit_constants, classical_probes = map(int, summary.groups())
    require(non_audit + audit_constants == len(env_names), 'Axiom coverage total')
    result['host_evidence'] = dict(non_audit_constants=non_audit, audit_constants=audit_constants,
        audit_classical_probes=classical_probes, comparison_audited_declarations=status['comparison_audit_declarations'],
        comparison_scoped_endpoints=status['classical_endpoints'], reproduction=status['reproduction_0200c']['host'],
        comparison_full_environment=status['full_comparison_brotkasten_0200d']['result'])
    hostzip = ROOT/'RECOVERY_EVIDENCE/HOST_0200c/Phase3_0200c_HOSTLOGS.zip'
    require(sha(hostzip) == status['reproduction_0200c']['incoming_sha256'][hostzip.name], 'Host log archive binding')
    with zipfile.ZipFile(hostzip) as z:
        def native_log(name):
            hits = [n for n in z.namelist() if '/CNNA_0200b_NATIVE_' in n and n.endswith('/'+name)]
            require(len(hits) == 1, f'Missing or ambiguous host log: {name}')
            return z.read(hits[0]).decode('utf-8')
        def audit_count(pattern, log):
            hits = re.findall(pattern, log)
            require(len(hits) == 1, f'Host audit count mismatch: {pattern}')
            return dict(zip(('modules','constants'), map(int, hits[0])))
        result['host_evidence']['phase_iii_audit'] = audit_count(r'INCREMENTAL FAIL-CLOSED PASS: (\d+) modules, (\d+) constants', native_log('scope_audit.log'))
        result['host_evidence']['research_audit'] = audit_count(r'RESEARCH FAIL-CLOSED PASS: (\d+) modules, (\d+) constants', native_log('audits.log'))
        result['host_evidence']['sector_audit'] = audit_count(r'R253 SECTOR FAIL-CLOSED PASS: (\d+) modules, (\d+) constants', native_log('sector_audit.log'))
        executed = re.findall(r'^=== (PHASE_III/Phase3_\d+/EXACT_CHECK\.py) ===$', native_log('exact_regressions.log'), re.M)
        require(len(executed) == len(phase_exact) and set(executed) == phase_exact, 'Host regression inventory mismatch')
        timings = [n for n in z.namelist() if re.search(r'/CNNA_0200b_NATIVE_[^/]+/TIMINGS\.tsv$', n)]
        require(len(timings) == 1, 'Native host timings missing')
        exitcodes = {r['step']: int(r['exit']) for r in csv.DictReader(z.read(timings[0]).decode().splitlines(), delimiter='\t')}
        require(all(exitcodes[k] == 0 for k in ('scope_audit','audits','sector_audit','exact_regressions')), 'Host audit/regression nonzero exit')
        result['host_evidence']['phase_iii_regression_files_passed'] = len(executed)
    result['source_bindings'] = {p.relative_to(ROOT).as_posix(): sha(p) for p in (
        ROOT/'RESEARCH_REGISTRY.json', ROOT/'tools/export/PROJECT_MODULES.tsv',
        ROOT/'RECOVERY_EVIDENCE/HOST_0200b/HOST_COMPARISON_SNAPSHOT.json', E/'environment.tsv',
        E/'premises.tsv', E/'graph.tsv', E/'FADEN_CONFIG_CURRENT.json', E/'FADENKARTE/FADENKARTE.json', hostzip)}
    return result


def fmt(x):
    return f'{x:,}'


def pct(a,b):
    return f'{100*a/b:.1f}%'


def table(entries):
    a = ['| Scope | Files | Physical LOC | Nonblank LOC |', '|---|---:|---:|---:|']
    for label, m in entries:
        a.append(f'| {label} | {fmt(m["files"])} | {fmt(m["loc"])} | {fmt(m["nonblank"])} |')
    return '\n'.join(a)


def graph_table(entries):
    a = ['| Scope | Graph nodes | Theorem nodes | Modules with nodes |', '|---|---:|---:|---:|']
    for label, m in entries:
        a.append(f'| {label} | {fmt(m["nodes"])} | {fmt(m["theorems"])} | {fmt(m["modules"])} |')
    return '\n'.join(a)


def render(s):
    a = s['source']; g = s['graph']; h = s['host_evidence']; e = s['environment_kinds']; tr=s['thread_reconstruction']
    # These are disjoint top-level categories; subdivisions are explicitly labeled.
    t = [('Registered native mathematics/research layers', a['native_mathematical_layers']),
         ('Registered native audit libraries', a['native_audit_libraries']),
         ('Other registered native verification modules', a['native_verification_other']),
         ('Registered Pending layer', a['native_pending']),
         ('Separate Mathlib comparison sources', a['comparison']),
         ('Other retained Lean sources (outside both inventories)', a['other_lean']),
         ('Python scripts', a['python']), ('Python notebook code cells', a['python_notebooks']),
         ('Shell scripts', a['shell'])]
    require(sum(v['files'] for _,v in t)==s['all_source_files']['files'], 'Source partition count')
    require(sum(v['loc'] for _,v in t)==s['all_source_files']['loc'], 'Source partition LOC')
    src = table(t + [('Total counted source artefacts',s['all_source_files'])])
    named = [('All exported graph nodes',g['all']), ('Narrative graph (excludes Verification/Pending)',g['narrative']),
             ('Union of three main-thread dependency cones',g['support_union']),
             ('Outside that union',g['outside_support']), ('Of which direct side nodes',g['direct_side_nodes']),
             ('Remaining outside nodes',g['remaining_outside']), ('With registry module-level thread membership',g['member']),
             ('Without such membership',g['nonmember'])]
    native = a['native_registered']; alllean = a['all_lean']; ns=g['narrative']['nodes']; outside=g['outside_support']['nodes']
    report = f'''# Project statistics — compact Provenance distribution

Generated by [`tools/project_statistics.py`](../tools/project_statistics.py). Mathematical baseline: {h['reproduction']}. This is a descriptive source census and export-derived graph analysis, not a second research registry or an estimate of correctness, complexity, novelty, or readiness.

## Counting method

A file means a retained ordinary source file in the project tree, excluding `.lake`, `.git`, `__pycache__`, and `CLEAN_HOST_LOGS`. Nested archives, detached cold storage, external Mathlib and Lean packages, generated JSON/TSV, documentation, build logs, and binary files are not expanded or counted as code. Physical LOC counts lines including blank and comment lines (Python `splitlines()`); nonblank LOC removes only whitespace-only lines. Neither is comment-free SLOC, a proof-step count, nor a count of independent algorithms. For Python notebooks only code cells are counted, excluding markdown, output and notebook serialization. Language shares use this explicitly defined denominator; files are counted by path, not deduplicated by content. The statistics script itself is included. Registry and host source inventories, not filename heuristics, distinguish the two registered Lean packages. Other Lean sources include retained probes, tooling and historical/candidate sources; they are not promoted to current mathematics.

## Source inventory

{src}

The native registry contains **{fmt(native['files'])} modules, {fmt(native['loc'])} physical LOC** across {fmt(s['libraries'])} Lake libraries. All retained Lean files total {fmt(alllean['files'])} files and {fmt(alllean['loc'])} LOC. Python scripts plus notebook code contain {fmt(a['python']['loc']+a['python_notebooks']['loc'])} physical lines, {pct(a['python']['loc']+a['python_notebooks']['loc'],s['all_source_files']['loc'])} of the counted source LOC. Python is supporting research, experiments, data processing and infrastructure, not an alternative foundation or a measure of proved mathematics. The path groupings below are descriptive, not an automated semantic classification of every script.

### Native registered modules by architectural layer

{table(s['native_by_layer'].items())}

### Native Verification layer by library

{table(s['verification_by_library'].items())}

The four audit libraries form a subset of the Verification layer. Audit source LOC is not the number of constants audited; a small audit may inspect a large dependency closure. The Pending layer is registered for technical coverage, not a positive research result. The remaining architectural layers include definitions, constructions, proofs, counterexamples and conditional research; the count does not classify the content as canonically closed.

### Separate Mathlib comparison package (vendored project sources only)

{table(s['comparison_by_library'].items())}

### Other retained Lean sources by top-level path

{table(s['other_lean_by_root'].items())}

### Python, notebooks and shell by path

{table(s['python_by_root'].items())}

Notebook code:

{table(s['notebooks_by_root'].items())}

Shell:

{table(s['shell_by_root'].items())}

There are {fmt(a['phase_iii_exact_regression_files']['files'])} top-level `PHASE_III/Phase3_*/EXACT_CHECK.py` files ({fmt(a['phase_iii_exact_regression_files']['loc'])} physical LOC). This is a specific filename-based regression inventory, not the number of distinct tests or all numerical experiments. The retained HOST_0200c regression log contains exactly these {h['phase_iii_regression_files_passed']} file names and its runner step exited 0. This does not turn finite-model tests into universal proofs.

## Mathematical inventory and audit scope

| Measure | Count |
|---|---:|
| Native environment constants (all exported kinds) | {fmt(s['environment_total'])} |
| Theorem declarations | {fmt(e['theorem'])} |
| Definitions (export kind `def`, including generated definitions) | {fmt(e['def'])} |
| Inductive types / constructors / recursors | {fmt(e['inductive'])} / {fmt(e['ctor'])} / {fmt(e['rec'])} |
| Registry statement entries (including {s['registry_other_anchors']} non-theorem anchors) | {fmt(s['registry_entries'])} |
| Outer theorem binders | {fmt(s['binder_records'])} |
| Premise classes | {fmt(sum(s['premise_classes'].values()))} |
| Curated premise watch entries | {fmt(s['premise_watch_entries'])} |
| Contracted dependency graph N / T / V | {fmt(g['counts']['N'])} / {fmt(g['counts']['T'])} / {fmt(g['counts']['V'])} |
| Non-audit constants in native global axiom audit | {fmt(h['non_audit_constants'])} |
| Audit constants (including {h['audit_classical_probes']} deliberate classical probes) | {fmt(h['audit_constants'])} |
| Phase III fail-closed audit (modules / constants) | {fmt(h['phase_iii_audit']['modules'])} / {fmt(h['phase_iii_audit']['constants'])} |
| Research fail-closed audit (modules / constants) | {fmt(h['research_audit']['modules'])} / {fmt(h['research_audit']['constants'])} |
| R253 sector audit (modules / constants) | {fmt(h['sector_audit']['modules'])} / {fmt(h['sector_audit']['constants'])} |
| Comparison declarations in vendor axiom audit | {fmt(h['comparison_audited_declarations'])} |
| Independently replayed comparison endpoints | {fmt(h['comparison_scoped_endpoints'])} |

The host audit/replay rows describe overlapping scopes, not additive proof counts. Native global axiom allowlist: `propext`, `Quot.sound` outside audit probes. Comparison uses the separate classical allowlist. Full downstream environment replay: **{h['comparison_full_environment']}** on Brotkasten (HOST_BROTKASTEN_0200d). The [local report](../CURRENT_RELEASE_EVIDENCE/LOCAL_COMPARISON_REPORT.md) binds the source and retained log evidence; the raw NDJSON is not included. See [current evidence](../CURRENT_RELEASE_EVIDENCE/STATUS.json) and [validation policy](../VALIDATION_POLICY.md) for precise acceptance conditions.

## What the selected threads do and do not cover

The full environment, contracted graph and narrative graph have different denominators. The narrative configuration excludes the Verification and Pending layers; paths through them are not contracted. Reachability follows T and V edges within that induced graph, using the current generated map's selected targets, and matches each reported main-thread carrier size. Counts below are unique declarations, not sums of overlapping threads.

{graph_table(named)}

| Main thread | Selected targets | Dependency-cone nodes | Theorem nodes |
|---|---:|---:|---:|
'''
    for m in g['main_threads']:
        report += f'| {m["id"]} | {fmt(m["targets"])} | {fmt(m["support_nodes"])} | {fmt(m["support_theorems"])} |\n'
    report += f'''
The distinct target union contains {fmt(g['selected_targets']['nodes'])} declarations. **{fmt(outside)} narrative nodes ({pct(outside,ns)}) lie outside all three selected dependency cones.** Of those, {fmt(g['direct_side_nodes']['nodes'])} directly reference a cone above its configured Foundation base; the rest need not be unrelated (e.g. indirect relations or other targets). Historical registry module-level membership covers {fmt(g['member']['nodes'])}/{fmt(ns)} narrative nodes ({pct(g['member']['nodes'],ns)}), from {fmt(g['member_modules'])} of {fmt(s['registered_modules'])} registered modules and {g['registry_threads']} registry threads. These coverage notions are independent: {fmt(g['member_outside_support']['nodes'])} member nodes lie outside the selected cones. Neither absence from a cone nor absence of a membership means an unproved, failed or irrelevant result. Conversely, membership or reachability does not certify canonical closure. The map is extendible; it does not exhaust the mathematical content.

The [current thread reconstruction](../CURRENT_RELEASE_EVIDENCE/THREAD_RECONSTRUCTION/README.md) independently revisits the {tr['historical_threads']} ordinary lineages, proposes {tr['new_proposed_threads']} additional ordinary threads, and provides {tr['branches']} branch and {tr['disciplines']} discipline/infrastructure views. Direct subject/source-name matches cover {fmt(tr['matched_nodes'])} nodes ({pct(tr['matched_nodes'],ns)}); candidate membership including inherited-only links covers {fmt(tr['current_member_nodes'])} ({pct(tr['current_member_nodes'],ns)}). {tr['unassigned_modules']} eligible modules remain unassigned. Expanded candidate main cones cover {fmt(tr['expanded_main_union_nodes'])} nodes, separate from the retained selected routes. See the [interactive explorer](THREAD_EXPLORER.html); these are candidate associations, not a semantic review or a proof completion percentage.

Premise ratings are separate: {s['premise_classes']['kanonisch_im_geltungsbereich']} classes canonical in the documented scope, {s['premise_classes']['nicht_kanonisch']} noncanonical and {s['premise_classes']['ungeklaert']} unresolved. A class count is not a count of independent open problems. See [premise index](PREMISE_INDEX.md), [open points](OPEN_POINTS.md) and [thread map](THREAD_MAP.md).

## Reproduction

From the project root (Python 3.11+ standard library):

```bash
python3 -B tools/project_statistics.py --check
python3 -B tools/project_statistics.py --json
```

`--write` refreshes this generated Markdown and the bounded summary in the README. After an intentional refresh regenerate the PDF with `python3 -B docs/render_entrypoint.py` and update the clean manifest using the release workflow. The command does not change mathematical sources or the registry. It checks all registered native and comparison source hashes, current export bindings, graph identity counts, and each selected cone count. No Lean compilation or kernel replay is performed. The JSON output includes the input bindings and exact counts; historical snapshots should not be mixed with a newer graph.
'''
    summary = f'''{BEGIN}
## Project in figures

The mathematical inventory is larger than the three selected main-thread routes. The following counts are derived from the retained compact tree and the reproduced HOST_0200c exports, not a count of completed research questions.

| Source scope | Files | Physical LOC |
|---|---:|---:|
| Registered native construction/research layers | {fmt(a['native_mathematical_layers']['files'])} | {fmt(a['native_mathematical_layers']['loc'])} |
| Native audit libraries | {fmt(a['native_audit_libraries']['files'])} | {fmt(a['native_audit_libraries']['loc'])} |
| Other native verification and Pending | {fmt(a['native_verification_other']['files']+a['native_pending']['files'])} | {fmt(a['native_verification_other']['loc']+a['native_pending']['loc'])} |
| Separate Mathlib comparison sources | {fmt(a['comparison']['files'])} | {fmt(a['comparison']['loc'])} |
| Other retained Lean sources | {fmt(a['other_lean']['files'])} | {fmt(a['other_lean']['loc'])} |
| Python scripts / notebooks | {fmt(a['python']['files'])} / {fmt(a['python_notebooks']['files'])} | {fmt(a['python']['loc']+a['python_notebooks']['loc'])} |
| Shell scripts | {fmt(a['shell']['files'])} | {fmt(a['shell']['loc'])} |

**Total:** {fmt(s['all_source_files']['loc'])} LOC across the counted sources, including {pct(a['all_lean']['loc'],s['all_source_files']['loc'])} Lean, {pct(a['python']['loc']+a['python_notebooks']['loc'],s['all_source_files']['loc'])} Python (including notebook code) and {pct(a['shell']['loc'],s['all_source_files']['loc'])} shell.\n\n**Native scope:** {fmt(native['files'])} registered modules in {s['libraries']} libraries ({fmt(native['loc'])} LOC); {fmt(s['environment_total'])} environment constants, including {fmt(e['theorem'])} theorems. Global native axiom audit: {fmt(h['non_audit_constants'])} non-audit constants; Phase III audit: {fmt(h['phase_iii_audit']['modules'])} modules; comparison audit: {fmt(h['comparison_audited_declarations'])} declarations. {h['phase_iii_regression_files_passed']} Phase III regression scripts passed in HOST_0200c.

**Research inventory:** {fmt(s['binder_records'])} outer theorem binders, {fmt(sum(s['premise_classes'].values()))} premise classes, {fmt(s['premise_watch_entries'])} watch entries; {fmt(g['counts']['N'])} graph nodes, {fmt(g['counts']['T'])} type and {fmt(g['counts']['V'])} value references.\n\n**Thread scope:** {g['registry_threads']} registered threads, three selected main threads. Their combined dependency cones contain {fmt(g['support_union']['nodes'])} of {fmt(ns)} narrative nodes ({pct(g['support_union']['nodes'],ns)}); {fmt(outside)} nodes, including {fmt(g['outside_support']['theorems'])} theorem nodes, lie outside these cones. The current reconstruction includes {tr['historical_threads']} ordinary lineages, {tr['new_proposed_threads']} new proposals and {tr['branches']} branches. Candidate membership covers {pct(tr['current_member_nodes'],ns)} (historical snapshot: {pct(g['member']['nodes'],ns)}); {tr['unassigned_modules']} eligible modules remain unassigned. These are navigation scopes, not proof-completion percentages.

LOC includes comments and blank lines; notebook counts use code cells only. External dependencies, archive contents and generated data are excluded. [Full statistics and reproduction](docs/PROJECT_STATISTICS.md).
{END}'''
    return report, summary


def main():
    p=argparse.ArgumentParser(description=__doc__)
    g=p.add_mutually_exclusive_group()
    for opt in ('write','check','json'):
        g.add_argument('--'+opt, action='store_true')
    args=p.parse_args(); s=collect(); report, summary=render(s)
    if args.json:
        print(json.dumps(s, indent=2, sort_keys=True)); return
    if not (args.write or args.check):
        print(report,end=''); return
    readme=ROOT/'README.md'; text=readme.read_text(encoding='utf-8')
    pattern=re.escape(BEGIN)+r'.*?'+re.escape(END)
    if BEGIN in text:
        require(text.count(BEGIN)==text.count(END)==1, 'Ambiguous README statistics block')
        new=re.sub(pattern, lambda _:summary, text, flags=re.S)
    else:
        require(END not in text and text.count('## Read and verify\n')==1, 'README insertion boundary')
        new=text.replace('## Read and verify\n',summary+'\n\n## Read and verify\n')
    if args.write:
        REPORT.write_text(report,encoding='utf-8'); readme.write_text(new,encoding='utf-8')
        print('Updated statistics views; regenerate PDF and manifest.')
    else:
        require(REPORT.read_text(encoding='utf-8')==report and text==new, 'Stale statistics views')
        print('PASS source inventory, host bindings, graph coverage and both generated statistics views')


if __name__=='__main__':
    main()
