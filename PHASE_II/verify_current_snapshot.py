#!/usr/bin/env python3
"""Validate the latest registered host evidence and current graph without replaying history."""
from collections import Counter
from pathlib import Path
import csv
import hashlib
import json
import re
import subprocess
import sys
import zipfile

if not __debug__:
    raise RuntimeError('Assertions required')
ROOT = Path(__file__).resolve().parent.parent

def digest(data):
    return hashlib.sha256(data).hexdigest()

def sha(path):
    return digest(path.read_bytes())

def load(path):
    return json.loads(path.read_text())

def rows(path):
    with path.open() as f:
        return list(csv.DictReader(f, delimiter='\t'))

def check_candidate_index(path, source_dir, hygiene=None):
    edits = {e["file"]: e for e in (hygiene or [])}
    assert len(edits) == len(hygiene or [])
    assert set(edits) <= {x["file"] for x in rows(path)}
    records = rows(path)
    assert records and len({x['declaration'] for x in records}) == len(records), path
    for row in records:
        source = source_dir / row['file']
        assert source.is_file(), source
        if row['file'] in edits:
            edit = edits[row['file']]
            assert edit['old_sha256'] == row['sha256'] and sha(source) == edit['new_sha256']
            lines = source.read_text().splitlines(keepends=True)
            seen = set()
            for change in edit['removed']:
                i = change['line'] - 1
                assert i not in seen and 0 <= i < len(lines) and lines[i] == '\n'
                assert (re.fullmatch(r'set_option (maxRecDepth|maxHeartbeats) \d+', change['text']) or
                        (row['file'] == 'IntrinsicLaneRead.lean' and i == 1 and change['text'] == 'import Init.Omega'
                         and not re.search(r'\bomega\b', source.read_text())))
                lines[i] = change['text'] + '\n'
                seen.add(i)
            assert seen and digest(''.join(lines).encode()) == row['sha256'], source
        else:
            assert sha(source) == row['sha256'], source
        line = source.read_text().splitlines()[int(row['line']) - 1]
        short = row['declaration'].rsplit('.', 1)[-1]
        assert re.match(r'^\s*(?:theorem|lemma|def|abbrev|structure|inductive)\s+' + re.escape(short) + r'(?=\s|:|\()', line), row
    return records

def verify(r):
    status = r['phase_iii_current_status']
    latest = status['last_incremental_host']
    key = 'phase_iii_integration_' + latest.replace('.', '_')
    integrated = r[key]
    delta = integrated['knowledge_delta']
    assert delta['host_run'] == latest, 'latest graph record does not match latest host'
    evidence = ROOT / integrated['host_evidence']
    baseline_file = evidence / ('HOST_BASELINE_' + latest + '.json')
    baseline = load(baseline_file)
    assert sha(baseline_file) == integrated['host_baseline_sha256']
    assert baseline['baseline_kind'] in ('INCREMENTAL_HOST_CONFIRMED', 'FULL_RELEASE_HOST_CONFIRMED')
    assert baseline['toolchain'] == (ROOT / 'lean-toolchain').read_text().strip()
    assert baseline['lake_manifest_sha256'] == sha(ROOT / 'lake-manifest.json')
    assert baseline['last_full_release'] == status['last_full_release']
    inventory = {row['module']: row for row in rows(ROOT / 'tools/export/PROJECT_MODULES.tsv')}
    for module, record in baseline['modules'].items():
        row = inventory[module]
        assert row['source'] == record['source'] and row['scope'] == record['scope']
        assert row['sha256'] == record['sha256'] == sha(ROOT / record['source']), module
    extra = set(inventory) - baseline['modules'].keys()
    assert extra == set(integrated['pending_integration_modules']), ('unexpected module difference', extra)
    assert set(integrated['host_integrated_modules']) <= baseline['modules'].keys()
    assert (evidence / 'HOST_PASS.txt').read_text().startswith('PASS ')
    print('PASS latest host baseline', latest, len(baseline['modules']), 'modules;', len(extra), 'pending integration modules')

    graph_path = ROOT / 'PHASE_II/HAUPTFADEN_HILBERT_R79/CURRENT_KERNEL/graph.tsv'
    provenance = load(graph_path.with_name('PROVENANCE.json'))
    graph = graph_path.read_bytes()
    assert provenance['project_revision'] == latest and provenance['export_integrated_as'] == delta['delivery']
    assert digest(graph) == delta['new_hash'] == provenance['merged_graph_sha256']
    counts = dict(Counter(line.split(b'\t', 1)[0].decode() for line in graph.splitlines()))
    assert counts == delta['nodes'] == {'N': provenance['node_count'], 'T': provenance['kernel_T_edges'], 'V': provenance['kernel_V_edges']}
    host_export = ROOT / delta['host_export_path']
    append = host_export.read_bytes()
    assert append and digest(append) == delta['host_export_sha256'] == provenance['incremental_delta']['delta_sha256']
    assert graph.endswith(append) and digest(graph[:-len(append)]) == delta['old_hash'] == provenance['incremental_delta']['base_sha256']
    assert dict(Counter(line.split(b'\t', 1)[0].decode() for line in append.splitlines())) == delta['actual_delta'] == provenance['incremental_delta']['counts']
    assert sha(ROOT / delta['record_path']) == delta['record_sha256']
    merge = load(ROOT / delta['record_path'])
    assert all(merge[k] == delta[k] for k in ('old_hash', 'new_hash', 'nodes', 'actual_delta', 'host_run'))
    latest_log = ROOT / delta['host_log_path']
    assert sha(latest_log) == delta['host_log_sha256']
    with zipfile.ZipFile(latest_log) as z:
        matching = ([integrated['host_graph_zip_member']] if 'host_graph_zip_member' in integrated else [n for n in z.namelist() if n.endswith('/integration/graph_delta/graph.tsv')])
        assert len(matching) == 1 and z.read(matching[0]) == append
    assert provenance['incremental_delta']['host_baseline_sha256'] == sha(baseline_file)
    print('PASS current graph and latest exact append', counts, '; no historical chain replay')

    isolated_phase = status['last_isolated_host']
    assert isolated_phase == latest, 'separate latest isolated host requires an explicitly registered evidence location'
    source_dir = ROOT / 'PHASE_III' / ('Phase3_' + isolated_phase.split('.')[1])
    isolated_index = evidence / ('ISOLATED_CANDIDATE_INDEX_' + isolated_phase + '.tsv')
    hygiene = None
    if 'source_hygiene' in integrated:
        h = integrated['source_hygiene']
        hp = ROOT / h['path']
        assert sha(hp) == h['sha256']
        hygiene = load(hp)['edits']
        assert len(hygiene) == h['modules']
        print('PASS explicit resource-option / unused tactic-import source transformation;', len(hygiene), 'modules require integration recheck')
    isolated = check_candidate_index(isolated_index, source_dir, hygiene)
    assert len(isolated) == integrated['isolated_declarations']
    host_status = rows(evidence / ('HOST_STATUS_' + latest + '.tsv'))
    assert len({x['declaration'] for x in host_status}) == len(host_status)
    host = {x['declaration']: x for x in host_status}
    for x in isolated:
        rec = host[x['declaration']]
        assert rec['module'] == source_dir.name + '.' + Path(x['file']).stem
        assert rec['status'].startswith('isoliert_kernelgeprueft')
    # Reconcile the latest isolated profiles with the actual retained Lean logs.
    profiles = {}
    with zipfile.ZipFile(latest_log) as z:
        for file in sorted({x['file'] for x in isolated}):
            suffix = '/delta/' + Path(file).stem + '.log'
            members = ([integrated['host_delta_log_prefix'] + Path(file).stem + '.log'] if 'host_delta_log_prefix' in integrated else [n for n in z.namelist() if n.endswith(suffix)])
            assert len(members) == 1, suffix
            text = z.read(members[0]).decode()
            assert not re.search(r'\b(?:warning:|error[:(]|sorryAx|Classical\.choice|ofReduceBool)', text), suffix
            for name, _, axioms in re.findall(r"^'([^']+)' (does not depend on any axioms|depends on axioms: \[([^\]]*)\])", text, re.M):
                assert name not in profiles, name
                profiles[name] = {a.strip() for a in axioms.split(',') if a.strip()}
    assert profiles.keys() == {x['declaration'] for x in isolated}
    for x in host_status:
        ax = x['axiom_profile'].strip()
        assert ax.startswith('[') and ax.endswith(']')
        aset = {a.strip() for a in ax[1:-1].split(',') if a.strip()}
        assert aset <= {'propext', 'Quot.sound'}, x
        if x['declaration'] in profiles:
            assert aset == profiles[x['declaration']], x
    current_phase = delta['delivery']
    phase = 'Phase3_' + current_phase.split('.')[1]
    candidates = check_candidate_index(ROOT / 'PHASE_III' / phase / 'CANDIDATE_INDEX.tsv', ROOT / 'PHASE_III' / phase)
    assert len(candidates) == status['candidate_public_declarations']
    current_entry = r['phase_iii_integration_' + current_phase.replace('.', '_')]
    assert {x['declaration'] for x in candidates} == set(current_entry['candidate_declarations'])
    assert not (set(current_entry['candidate_modules']) & inventory.keys())
    subprocess.run([sys.executable, '-B', str(ROOT / 'tools/host/isolated_delta.py'), 'order', phase], check=True)
    print('PASS latest host status and current candidate census', len(isolated), 'isolated;', len(candidates), 'static candidates; no new kernel claim')

if __name__ == '__main__':
    registry = load(ROOT / 'RESEARCH_REGISTRY.json')
    if 'current_release_0200' in registry or 'current_release_0199r' in registry:
        del registry
        import gc; gc.collect()
        sys.path.insert(0,str(ROOT/'CHECKPOINT'))
        from verify_current_evidence import verify as verify_current
        verify_current()
    elif 'phase_iii_compact_recovery' in registry:
        from verify_compact_snapshot import verify as verify_compact
        verify_compact(registry)
    else:
        verify(registry)
