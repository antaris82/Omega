#!/usr/bin/env python3
"""Deterministic read-only views of the current registry and actual graph.
No inference of canonicity, premise discharge or formal independence.
"""
import argparse
import collections
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REG = ROOT / 'RESEARCH_REGISTRY.json'
EV = ROOT / 'CURRENT_RELEASE_EVIDENCE'
CLOSED = 'kanonisch_im_geltungsbereich'


def cell(value):
    return str(value).replace('|', r'\|').replace('\r', '').replace('\n', '<br>')


def table(headers, rows):
    return '\n'.join(['| ' + ' | '.join(headers) + ' |',
                      '| ' + ' | '.join('---' for _ in headers) + ' |'] +
                     ['| ' + ' | '.join(cell(v) for v in row) + ' |' for row in rows])


def tsv(path, headers, rows):
    with path.open('w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(headers)
        w.writerows(rows)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output', type=Path, help='Fresh external output directory for machine-readable extracts')
    p.add_argument('--check', action='store_true', help='Compare generated Markdown view to committed view')
    p.add_argument('--write-view', action='store_true', help='Editorial operation: regenerate docs/OPEN_PREMISES.md; requires subsequent manifest refresh')
    p.add_argument('--class-head', help='Exact registry class key: print direct occurrences')
    p.add_argument('--theorem', help='Exact graph declaration: list dependency cone in TSV when --output is used')
    a = p.parse_args()
    r = json.loads(REG.read_text())
    classes = r['praemissen_klassen']
    records = {n:t for n,t in r['satzindex'].items() if t.get('binder_erfassung') == 'alle_aeusseren_binder'}
    math = {n:t for n,t in records.items() if t.get('rolle') == 'mathematik'}
    occ = collections.defaultdict(list)
    for n,t in sorted(records.items()):
        for b in t['binder']:
            h = b['klasse']
            if h not in classes: raise ValueError(f'Unregistered class: {h}')
            occ[h].append((n,t,b))
    # Match the raw theorem and binder inventory; these are not the semantic graph subset.
    raw_theorems = set(); raw_binders = 0; raw_mods = set(); footer = []
    seen_positions = collections.Counter()
    with (EV/'premises.tsv').open() as f:
        for line in f:
            row = line.rstrip('\n').split('\t')
            if row[0] == 'M':
                _, m = row
                if m in raw_mods: raise ValueError(f'Duplicate module: {m}')
                raw_mods.add(m)
            elif row[0] == 'T':
                _, n, m, internal, typ, cs = row
                if n in raw_theorems or n not in records: raise ValueError(f'Unexpected theorem: {n}')
                t = records[n]
                if (m, internal, typ, cs.split(',') if cs else []) != (t['modul'], str(t['intern']).lower(), t['typ'], t['typ_konstanten']):
                    raise ValueError(f'Theorem metadata differs: {n}')
                raw_theorems.add(n)
            elif row[0] == 'B':
                _, n, i, kind, binder, head, cs, typ = row
                i = int(i)
                if n not in raw_theorems or i != seen_positions[n] + 1 or i > len(records[n]['binder']):
                    raise ValueError(f'Unexpected binder: {n}/{i}')
                b = records[n]['binder'][i-1]
                key = 'data:' + head if kind == 'data' else head
                if (i,kind,binder,head,key,cs.split(',') if cs else [],typ) != (b['position'],b['art'],b['binder'],b['kopf'],b['klasse'],b['konstanten'],b['typ']):
                    raise ValueError(f'Binder metadata differs: {n}/{i}')
                seen_positions[n] += 1
                raw_binders += 1
            elif line.startswith('THEOREMS '): footer.append(int(line.split()[1]))
            else: raise ValueError('Unexpected raw premise record: '+line[:150])
    total = sum(map(len,occ.values()))
    if raw_theorems != set(records) or raw_binders != total or raw_mods != {m['m'] for m in r['modules']} or footer != [len(records)] or any(seen_positions[n] != len(t['binder']) for n,t in records.items()):
        raise ValueError('Raw premise inventory differs from registry')
    class_counts = collections.Counter(c.get('kanonizitaet','unreviewed') for c in classes.values())
    current_counts = collections.Counter(classes[h].get('kanonizitaet','unreviewed') for h in occ)
    categories = collections.Counter(c.get('klasse','unreviewed') for c in classes.values())
    category_occ = collections.Counter()
    for h, rows in occ.items():
        category_occ[classes[h].get('klasse','unreviewed')] += len(rows)
    art = collections.Counter(b['art'] for t in records.values() for b in t['binder'])
    status = collections.Counter(t.get('kanonizitaet','unreviewed') for t in math.values())
    watch = collections.Counter(w.get('kanonizitaet','unreviewed') for w in r['premise_watchlist'])
    summary = dict(registry_sha256=hashlib.sha256(REG.read_bytes()).hexdigest(),
                   theorems=len(records), mathematical_theorems=len(math),
                   non_theorem_anchors=len(r['satzindex'])-len(records), binders=total,
                   binder_kinds=dict(art), registered_classes=dict(class_counts),
                   categories=dict(categories), category_occurrences=dict(category_occ),
                   observed_classes=dict(current_counts), mathematical_theorem_status=dict(status),
                   watch_status=dict(watch))
    text = ['# Premise review inventory — generated view', '',
            'Generated by `python3 -B tools/premise_report.py --write-view`. Check with `--check`. Source: [registry](../RESEARCH_REGISTRY.json.zip) and [raw premises](../CURRENT_RELEASE_EVIDENCE/premises.tsv). See [premise guide](PREMISE_INDEX.md) for interpretation and [open points](OPEN_POINTS.md) for research priorities. Never edit this view to change a review status.', '',
            'Registry SHA-256: `'+summary['registry_sha256']+'`.', '',
            '## Current scope and review counts', '',
            f"{len(records):,} actual theorems, {len(math):,} mathematical theorems by registry role, {summary['non_theorem_anchors']} retained non-theorem anchors (excluded here), {total:,} outer binders, {len(classes):,} registered classes, {len(occ):,} observed classes.", '',
            table(['Binder kind','Occurrences'], sorted(art.items())), '',
            table(['Recorded class status','All registered classes','Observed in current theorem signatures'], [(k,class_counts[k],current_counts[k]) for k in sorted(class_counts)]), '',
            table(['Mathematical theorem review status','Theorems'],sorted(status.items())), '',
            table(['Watch record status','Records'],sorted(watch.items())), '',
            'Class-head status is triage, not a proof of fulfillment. Counts of recorded review status are not counts of independent open mathematical problems. Unreviewed data parameters, internal generated declarations and concrete hypotheses require context. A canonical-in-scope record is not a universal discharge certificate.', '',
            '## Premise categories (all registered classes)', '',
            table(['Category key','Registered classes','Current binder occurrences'],[(k,categories[k],category_occ[k]) for k in sorted(categories)]), '',
            '## All recorded noncanonical or unresolved classes', '',
            'Class keys and category/status values below are verbatim registry identifiers. The occurrence counts are recomputed from actual theorem binder records; zero means no occurrence in this current theorem export, not that the historical question is solved. For exact binder types, individual judgments and full class reasons, run `--output` or `--class-head` (see guide).', '',
            table(['Class key','Category','Recorded class status','Binder occurrences','Distinct theorems','Example theorem'],
              [(f'`{h}`',c.get('klasse',''),c.get('kanonizitaet','unreviewed'),len(occ.get(h,[])),len({n for n,_,_ in occ.get(h,[])}),f'`{occ[h][0][0]}`' if occ.get(h) else '—') for h,c in sorted(classes.items()) if c.get('kanonizitaet') != CLOSED]), '',
            '## All premise watch records', '',
            'The following is a generated navigation index, including scoped closures and unresolved records. It deliberately retains original machine keys. Open requirements and next-step descriptions are quoted verbatim from the registry (historical German text may remain); they are not newly asserted conclusions. A later supersession must be inspected in the registry and knowledge base.', '']
    for w in sorted(r['premise_watchlist'],key=lambda x:x['id']):
        path=w['quellpfad']; refs=', '.join('`'+n+'`' for n in w.get('satzindex_refs',[])) or 'No exact theorem link recorded'
        text += [f"### {w['id']} — `{w['decl']}`", '', f"**Recorded status:** `{w.get('kanonizitaet')}`; formal: `{w.get('formal_status')}`. **Threads:** {', '.join(w.get('threads',[]))}. [Source](../{path}#L{w['line']}).", '', f'**Exact index references:** {refs}.', '', '**Recorded remaining requirements (source text):** '+str(w.get('offene_voraussetzungen','')), '', '**Recorded next step (source text):** '+str(w.get('naechster_schritt','')), '']
    view='\n'.join(text).rstrip()+'\n'
    dest=ROOT/'docs/OPEN_PREMISES.md'
    if a.write_view: dest.write_text(view,encoding='utf-8')
    if a.check:
        if dest.read_text()!=view: raise SystemExit('FAIL stale generated premise view')
        print('PASS generated premise view matches current registry and raw inventory')
    if a.class_head:
        if a.class_head not in classes: p.error('Unknown exact class key')
        print(json.dumps({'class':classes[a.class_head],'occurrences':[{'theorem':n,'module':t['modul'],'binder':b} for n,t,b in occ.get(a.class_head,[])]},ensure_ascii=False,indent=2))
    else: print(json.dumps(summary,ensure_ascii=False,indent=2,sort_keys=True))
    if a.output:
        out=a.output.resolve()
        if out==ROOT or ROOT in out.parents: p.error('Output directory must be outside project')
        out.mkdir(parents=True,exist_ok=False)
        (out/'summary.json').write_text(json.dumps(summary,indent=2,sort_keys=True)+'\n')
        (out/'OPEN_PREMISES.md').write_text(view)
        tsv(out/'classes.tsv',['class','category','status','occurrences','distinct_theorems','reason'],[(h,c.get('klasse',''),c.get('kanonizitaet',''),len(occ.get(h,[])),len({n for n,_,_ in occ.get(h,[])}),c.get('begruendung','')) for h,c in sorted(classes.items())])
        tsv(out/'binders.tsv',['theorem','module','role','position','kind','class','class_status','binder_status','type'],[(n,t['modul'],t.get('rolle',''),b['position'],b['art'],h,classes[h].get('kanonizitaet',''),b.get('kanonizitaet','unreviewed'),b['typ']) for h,rows in sorted(occ.items()) for n,t,b in rows])
        tsv(out/'watch.tsv',['id','status','threads','module','declaration','requirements','next_step'],[(w['id'],w.get('kanonizitaet',''),','.join(w.get('threads',[])),w['modulname'],w['decl'],w.get('offene_voraussetzungen',''),w.get('naechster_schritt','')) for w in sorted(r['premise_watchlist'],key=lambda x:x['id'])])
        tsv(out/'theorems.tsv',['theorem','module','role','formal_status','review_status','type'],[(n,t['modul'],t.get('rolle',''),t.get('formal_status',''),t.get('kanonizitaet',''),t['typ']) for n,t in sorted(records.items())])
        if a.theorem:
            adj=collections.defaultdict(set); nodes=set()
            with (EV/'graph.tsv').open() as f:
                for line in f:
                    parts=line.rstrip('\n').split('\t')
                    if parts[0]=='N': nodes.add(parts[1])
                    elif parts[0] in ('T','V'): adj[parts[1]].add(parts[2])
            if a.theorem not in nodes: p.error('Declaration is not in the current graph scope')
            todo=[a.theorem]; seen=set()
            while todo:
                n=todo.pop()
                if n in seen: continue
                seen.add(n);todo.extend(adj[n]-seen)
            tsv(out/'dependency_cone.tsv',['declaration','in_graph','theorem_review_status','direct_class_heads'],[(n,n in nodes,records.get(n,{}).get('kanonizitaet',''),','.join(sorted({b['klasse'] for b in records.get(n,{}).get('binder',[])}))) for n in sorted(seen)])
    elif a.theorem: p.error('--theorem requires --output')

if __name__=='__main__': main()
