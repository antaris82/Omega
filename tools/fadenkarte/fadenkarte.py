#!/usr/bin/env python3
"""Fadenkarte: mathematische Fäden aus dem Kernel-Abhängigkeitsgraphen.

Eingaben : graph.tsv (DepGraph.lean), RESEARCH_REGISTRY.json, FAEDEN_KONFIG.json
Ausgaben : out/FADENGRAPH.tsv, out/FADEN_PROFIL.tsv, out/FADENKARTE.json, out/FADENKARTE.md,
           out/fadengraph.dot
Nur Mathematik: Knoten sind Lean-Konstanten, Kanten sind tatsächliche Verwendungen
(T = im Satz-/Definitionstyp, V = im Beweis/Rumpf). Keine Deutung.
"""
import json, sys, collections, os
from pathlib import Path

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('.')
REG = Path(sys.argv[2]) if len(sys.argv) > 2 else Path('RESEARCH_REGISTRY.json')
CFG = Path(sys.argv[3]) if len(sys.argv) > 3 else Path('FAEDEN_KONFIG.json')
OUT = Path(sys.argv[4]) if len(sys.argv) > 4 else Path('out')
OUT.mkdir(parents=True, exist_ok=True)
cfg = json.loads(CFG.read_text(encoding='utf-8'))

# ---------- Graph ----------
N = {}                       # name -> (modul, art, prop)
usesT = collections.defaultdict(set); usesV = collections.defaultdict(set)
for l in open(ROOT / 'graph.tsv', encoding='utf-8'):
    f = l.rstrip('\n').split('\t')
    if f[0] == 'N': N[f[1]] = (f[2], f[3], f[4] == '1')
    elif f[0] == 'T': usesT[f[1]].add(f[2])
    elif f[0] == 'V': usesV[f[1]].add(f[2])
reg = json.loads(REG.read_text(encoding='utf-8'))
mods = {m['id']: m for m in reg['modules']}
modByName = {m['m']: m for m in reg['modules']}
excl_layers = set(cfg.get('ausgeschlossene_schichten', []))
def inStory(n):
    m = modByName.get(N[n][0]);  return m is None or m['layer'] not in excl_layers
P = {n for n in N if inStory(n)}
uses = {n: ((usesT[n] | usesV[n]) & P) - {n} for n in P}
usedBy = collections.defaultdict(set)
for n, s in uses.items():
    for c in s: usedBy[c].add(n)
extern = {n: {c for c in (usesT[n] | usesV[n]) if c not in N} for n in P}

# ---------- Construction depth (constructions only: def/ind/ctor/rec) ----------
CONSTR = {n for n in P if N[n][1] in ('def', 'ind', 'ctor', 'rec')}
depth = {}
sys.setrecursionlimit(100000)
def d(n, stack=None):
    if n in depth: return depth[n]
    if stack is None: stack = set()
    if n in stack:
        raise SystemExit(f'FAIL CLOSED: construction dependency cycle at {n}; depth is not well-defined')
    stack.add(n)
    ds = [d(c, stack) for c in (uses[n] & CONSTR)]
    stack.discard(n)
    depth[n] = 1 + max(ds) if ds else 1     # 1 = unmittelbar über dem Substrat
    return depth[n]
for n in CONSTR: d(n)

# ---------- Registerfäden ----------
threads = {t['id']: t for t in reg['threads']}
thrOf = collections.defaultdict(set)          # Konstante -> Fäden
thrConst = collections.defaultdict(set)
for t in reg['threads']:
    ms = {mods[i]['m'] for i in t['modules'] if i in mods}
    for n in P:
        if N[n][0] in ms: thrOf[n].add(t['id']); thrConst[t['id']].add(n)
basis = {n for n in P if (modByName.get(N[n][0]) or {}).get('layer') in set(cfg.get('basisschichten', []))}

# ---------- Fadengraph (Registerfäden) ----------
W = collections.Counter()
for n in P:
    for c in uses[n]:
        for a in thrOf[n]:
            for b in thrOf[c]:
                if a != b: W[(a, b)] += 1          # a verwendet b
with open(OUT / 'FADENGRAPH.tsv', 'w', encoding='utf-8') as f:
    f.write('faden\tverwendet_faden\tkanten\n')
    for (a, b), w in sorted(W.items(), key=lambda x: (-x[1], x[0][0], x[0][1])): f.write(f'{a}\t{b}\t{w}\n')
prof = []
for tid, t in threads.items():
    out_ = {b for (a, b) in W if a == tid}; in_ = {a for (a, b) in W if b == tid}
    cs = thrConst[tid]
    prof.append(dict(faden=tid, titel=t['title'], ebene=t['level'], konstanten=len(cs),
        saetze=sum(1 for n in cs if N[n][1] == 'thm'),
        konstruktionen=sum(1 for n in cs if n in CONSTR),
        max_konstruktionstiefe=max([depth[n] for n in cs if n in CONSTR] or [0]),
        stuetzt_faeden=len(in_), stuetzt_sich_auf=len(out_)))
with open(OUT / 'FADEN_PROFIL.tsv', 'w', encoding='utf-8') as f:
    ks = list(prof[0].keys()); f.write('\t'.join(ks) + '\n')
    for p in prof: f.write('\t'.join(str(p[k]) for k in ks) + '\n')

# ---------- Prämissenstatus (optional: binders.tsv aus Klass.lean) ----------
NKH = {k for k, v in reg.get('praemissen_klassen', {}).items() if v.get('kanonizitaet') == 'nicht_kanonisch'}
nkUse = collections.defaultdict(set)
bpath = Path(cfg.get('binderexport', 'binders.tsv'))
if not bpath.is_absolute(): bpath = ROOT / bpath
if bpath.is_file():
    for l in open(bpath, encoding='utf-8'):
        f = l.rstrip('\n').split('\t')
        if len(f) > 5 and f[4] == 'prop' and f[5] in NKH: nkUse[f[1]].add(f[5])

# ---------- Hauptfäden ----------
def closure(start, nbr):
    seen, st = set(start), list(start)
    while st:
        x = st.pop()
        for y in nbr(x):
            if y not in seen: seen.add(y); st.append(y)
    return seen
def targets_of(h):
    tg = set(h.get('ziele', []))
    for tid in h.get('ziel_faeden', []):
        cs = thrConst[tid]
        # Thread endpoints: declarations not used by any other declaration in the thread
        tg |= {n for n in cs if N[n][1] == 'thm' and not (usedBy[n] & cs)}
    return {n for n in tg if n in P}
H = cfg.get('hauptfaeden', [])
unknown_threads = sorted({t for h in H for t in h.get('ziel_faeden', []) if t not in threads})
unknown_targets = sorted({n for h in H for n in h.get('ziele', []) if n not in P})
if unknown_threads or unknown_targets:
    raise SystemExit(f'FAIL CLOSED: missing target threads {unknown_threads}, nonexistent/excluded target theorems {unknown_targets[:20]}')
if not H or any(not targets_of(h) for h in H):
    raise SystemExit('FAIL CLOSED: no main threads or empty target theorem set')
res = {'hauptfaeden': [], 'kreuzungen': [], 'unabhaengige_faeden': [], 'hinweis': cfg.get('hinweis', '')}
traeger = {}
for h in H:
    tg = targets_of(h)
    tr = closure(tg, lambda x: uses.get(x, ()))
    traeger[h['id']] = (tg, tr)
allTr = set().union(*[v[1] for v in traeger.values()]) if traeger else set()
for h in H:
    tg, tr = traeger[h['id']]
    tr_nonbase = tr - basis
    kette = sorted((n for n in tr if n in CONSTR and n not in basis), key=lambda n: (depth[n], n))
    tragend = collections.Counter(t for n in tr for t in thrOf[n])
    # Nebenfäden: Konstanten außerhalb aller Träger, die diesen Träger verwenden
    neben = collections.defaultdict(set)
    for n in P - allTr:
        if uses[n] & tr_nonbase:
            for t in (thrOf[n] or {'unzugeordnet:' + N[n][0].split('.')[0]}): neben[t].add(n)
    nb = []
    for t, cs in sorted(neben.items(), key=lambda x: (-len(x[1]), x[0])):
        att = collections.Counter(c for n in cs for c in (uses[n] & tr_nonbase))
        # spezifischste Ansatzpunkte zuerst: hohe Konstruktionstiefe bzw. Sätze, dann Häufigkeit
        att = collections.Counter({c: (depth.get(c, 0 if N[c][1] != 'thm' else 99), k) for c, k in att.items()})
        nb.append(dict(faden=t, titel=threads[t]['title'] if t in threads else t, konstanten=len(cs),
                       saetze=sum(1 for n in cs if N[n][1] == 'thm'),
                       ansatzpunkte=[c for c, _ in sorted(att.items(), key=lambda x: (-x[1][0], -x[1][1], x[0]))[:5]]))
    nk_ziele = sorted({n for n in tg if nkUse[n]})
    nk_tr = collections.Counter(p for n in tr for p in nkUse[n])
    res['hauptfaeden'].append(dict(id=h['id'], name=h['name'], ziele=sorted(tg), ziele_anzahl=len(tg),
        ziele_mit_nichtkanonischer_praemisse=len(nk_ziele),
        nichtkanonische_koepfe_im_traeger=sorted(nk_tr.items(), key=lambda x: (-x[1], x[0])),
        traeger_konstanten=len(tr), traeger_saetze=sum(1 for n in tr if N[n][1] == 'thm'),
        konstruktionskette_tiefe=max([depth[n] for n in kette] or [0]),
        konstruktionskette_auszug=[dict(name=n, tiefe=depth[n], modul=N[n][0]) for n in kette if depth[n] >= 2][-40:],
        tragende_faeden=[dict(faden=t, titel=threads[t]['title'], anteil=c) for t, c in sorted(tragend.items(), key=lambda x: (-x[1], x[0]))],
        nebenfaeden=nb))
ids = [h['id'] for h in H]
for i in range(len(ids)):
    for j in range(i + 1, len(ids)):
        a, b = traeger[ids[i]][1], traeger[ids[j]][1]
        shared = (a & b) - basis
        front = [n for n in shared if not (usedBy[n] & shared)]      # höchste gemeinsame Konstanten
        res['kreuzungen'].append(dict(zwischen=[ids[i], ids[j]], gemeinsam=len(shared),
            knoten=sorted(front, key=lambda n: (-depth.get(n, 0), n))[:30]))
allTr_nonbase = allTr - basis
used_tr = allTr | {n for n in P if uses[n] & allTr_nonbase}
for tid, cs in thrConst.items():
    if cs and not (cs & used_tr): res['unabhaengige_faeden'].append(dict(faden=tid, titel=threads[tid]['title'], konstanten=len(cs)))
# Deterministic input provenance and completeness metadata. No mathematical theorem is inferred.
import hashlib
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
res['provenienz'] = {
    'graph_sha256': sha(ROOT / 'graph.tsv'),
    'registry_sha256': sha(REG),
    'config_sha256': sha(CFG),
    'binder_sha256': sha(bpath) if bpath.is_file() else None,
    'graph_nodes': len(N),
    'included_nodes': len(P),
    'type_edges': sum(len(x) for x in usesT.values()),
    'value_edges': sum(len(x) for x in usesV.values()),
    'unassigned_modules': sum(1 for m in reg['modules'] if m['id'] not in {i for t in reg['threads'] for i in t['modules']}),
    'demonstration': ('DEMO' in cfg.get('hinweis','').upper() or any(h['id'].startswith('H-DEMO') for h in H)),
    'excluded_layers': sorted(excl_layers),
}
res['provenienz']['graph_export_scope'] = 'lean environment declarations; auxiliary constants transitively expanded; excludes selected layers'
res['provenienz']['interpretation_boundary'] = 'syntactic type/body reference does not prove semantic equivalence or canonicity'
(OUT / 'FADENKARTE.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')

# ---------- Markdown-Gerüst ----------
L = ['# Thread map (generated from the kernel environment)', '', res['hinweis'], '',
     f'Nodes in the narrative graph: {len(P)} (excluding layers {sorted(excl_layers)}); Constructions: {len(CONSTR)}; Base: {len(basis)}.', '']
for h in res['hauptfaeden']:
    L += [f"## {h['id']} – {h['name']}", '',
          f"Target theorems: {h['ziele_anzahl']} · Carrier: {h['traeger_konstanten']} constants ({h['traeger_saetze']} theorems) · construction depth up to {h['konstruktionskette_tiefe']}", '',
          f"Target theorems with noncanonical premises: {h['ziele_mit_nichtkanonischer_praemisse']} · noncanonical heads in the carrier: {', '.join(f'{k} ({c})' for k, c in h['nichtkanonische_koepfe_im_traeger'][:6]) or 'none'}", '',
          '### Supported by (registry threads in carrier)', '']
    L += [f"- {t['faden']} {t['titel']}: {t['anteil']}" for t in h['tragende_faeden'][:15]] + ['', '### Side threads (use the carrier but are not required)', '']
    L += [f"- {n['faden']} {n['titel']}: {n['konstanten']} constants; entry points: {', '.join(n['ansatzpunkte'][:3])}" for n in h['nebenfaeden'][:20]] + ['']
L += ['## Main-thread intersections', '']
L += [f"- {k['zwischen'][0]} × {k['zwischen'][1]}: {k['gemeinsam']} shared constants above the base; highest: {', '.join(k['knoten'][:5])}" for k in res['kreuzungen']] + ['']
L += ['## Independent threads (no intersection with main threads above the base)', '']
L += [f"- {u['faden']} {u['titel']} ({u['konstanten']})" for u in res['unabhaengige_faeden']]
(OUT / 'FADENKARTE.md').write_text('\n'.join(L) + '\n', encoding='utf-8')
# ---------- DOT ----------
with open(OUT / 'fadengraph.dot', 'w', encoding='utf-8') as f:
    f.write('digraph Faeden { rankdir=BT; node [shape=box,fontsize=10];\n')
    for tid, t in threads.items(): f.write(f'  {tid} [label="{tid}\\n{t["title"][:28]}"];\n')
    thr = cfg.get('kantenschwelle', 50)
    for (a, b), w in sorted(W.items()):
        if w >= thr: f.write(f'  {a} -> {b} [penwidth={min(6, 1 + w / 500):.1f}];\n')
    f.write('}\n')
cov = sum(1 for n in P if thrOf[n]) / len(P)
stat = dict(knoten=len(P), konstruktionen=len(CONSTR), fadenabdeckung=round(cov, 3),
            unzugeordnet_nach_bibliothek=sorted(collections.Counter(N[n][0].split('.')[0] for n in P if not thrOf[n]).items(), key=lambda x: (-x[1], x[0]))[:15])
(OUT / 'ABDECKUNG.json').write_text(json.dumps(stat, ensure_ascii=False, indent=1), encoding='utf-8')
print('Thread coverage', stat['fadenabdeckung'])
print('Main threads', len(H), '| intersections', len(res['kreuzungen']), '| independent threads', len(res['unabhaengige_faeden']))
