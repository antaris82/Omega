#!/usr/bin/env python3
"""Fail-closed draft narrative source validator; never certify binder semantics by prose."""
import argparse, hashlib, json, pathlib, re
ROOT=pathlib.Path(__file__).resolve().parents[2]
HERE=pathlib.Path(__file__).resolve().parent
hash_=lambda b:hashlib.sha256(b).hexdigest()
ALLOWED_AXIOMS={'propext','Quot.sound'}
def coverage(block,facts):
    """Compare the block's authored binder lists with the Lean-exported binders.
    Returns (status, problems). Status is computed, never authored."""
    if facts is None: return 'no_environment_export',['DECL_FACTS.json missing']
    if len(block['declarations'])!=1: return 'not_certifiable_multi_declaration',['coverage check defined for single-declaration blocks only']
    d=block['declarations'][0]; f=facts['declarations'].get(d['name'])
    if f is None: return 'no_environment_export',['declaration not in DECL_FACTS.json']
    src=ROOT/d['source_path']
    if f['source_sha256']!=hash_(src.read_bytes()): return 'stale_environment_export',['DECL_FACTS.json older than current source; rerun export_decl_facts.py']
    problems=[]
    lean_h={(b['position'],b['binder']) for b in f['binders'] if b['kind'] in ('hyp','inst')}
    lean_d={(b['position'],b['binder']) for b in f['binders'] if b['kind']=='data'}
    auth_h={(h['position'],h['binder']) for h in block['hypotheses']}
    auth_d={(o['position'],o['binder']) for o in block['objects']}
    if lean_h-auth_h: problems.append('hypotheses missing in prose: '+str(sorted(lean_h-auth_h)))
    if auth_h-lean_h: problems.append('prose names hypotheses that are not Lean hypotheses: '+str(sorted(auth_h-lean_h)))
    if lean_d-auth_d: problems.append('objects missing in prose: '+str(sorted(lean_d-auth_d)))
    if auth_d-lean_d: problems.append('prose names objects that are not Lean data binders: '+str(sorted(auth_d-lean_d)))
    ax=set(f['axioms'])
    if not ax<=ALLOWED_AXIOMS: problems.append('non-permitted axioms: '+str(sorted(ax-ALLOWED_AXIOMS)))
    rep=set(block.get('axiom_profile',{}).get('reported',[]))
    if rep!=ax: problems.append(f'reported axioms {sorted(rep)} differ from kernel {sorted(ax)}')
    return ('verified_from_current_environment' if not problems else 'coverage_mismatch'),problems
def validate(strict=False):
    registry=json.loads((ROOT/'RESEARCH_REGISTRY.json').read_text(encoding='utf-8'))
    blocks=json.loads((HERE/'NARRATIVE_BLOCKS.json').read_text(encoding='utf-8'))
    fp=HERE/'DECL_FACTS.json'
    facts=json.loads(fp.read_text(encoding='utf-8')) if fp.is_file() else None
    ids=set();total=0;covered=0
    for block in blocks:
        if block['id'] in ids:raise ValueError('Duplicate narrative ID')
        ids.add(block['id'])
        if block['semantic_approval'] and block['review_status'] != 'reviewed':
            raise ValueError('Approved semantics without reviewer status')
        for d in block['declarations']:
            name=d['name'];t=registry['satzindex'].get(name)
            if t is None:raise ValueError('Missing Lean declaration '+name)
            src=ROOT/d['source_path']
            if not src.is_file() or hash_(src.read_bytes()) != d['source_sha256']:
                raise ValueError('Stale source hash '+name)
            if hash_(t['typ'].encode()) != d['elaborated_type_sha256']:
                raise ValueError('Stale elaborated type '+name)
            if t['modul'] not in {m['m'] for m in registry['modules'] if m['p']==d['source_path']}:
                raise ValueError('Wrong formal source module '+name)
            lines=src.read_text().splitlines();line=d['source_line']
            if not 1<=line<=len(lines) or not re.search(r'\b(?:theorem|lemma)\s+'+re.escape(name.split('.')[-1])+r'(?![A-Za-z0-9_])',lines[line-1]):
                raise ValueError('Wrong source anchor '+name)
            total+=1
        binder_ids=[(x['position'],x['binder']) for k in ('objects','hypotheses') for x in block[k]]
        if len(binder_ids)!=len(set(binder_ids)) or len({i for i,_ in binder_ids})!=len(binder_ids):
            raise ValueError('Duplicated binder identity or position')
        if not block['claim'] or any(not h['prose'] for h in block['hypotheses']):
            raise ValueError('Empty mathematical content')
        if block['compositional_transitions']:
            raise ValueError('Narrative transitions require a separate witness-backed composition validator')
        status,problems=coverage(block,facts)
        if status=='coverage_mismatch':
            # A mismatch between prose and Lean binders is an error even in non-strict mode.
            raise ValueError(block['id']+': '+'; '.join(problems))
        if status=='verified_from_current_environment': covered+=1
        print(f"  {block['id']}: binder/axiom coverage = {status}")
        if strict:
            # Coverage is computed from the Lean export (never taken from an authored field); semantics needs a named reviewer.
            if status!='verified_from_current_environment' or not block.get('semantic_approval') or not block.get('reviewer'):
                raise ValueError('Not publication ready: '+block['id']+' coverage='+status+', semantic_approval='+str(block.get('semantic_approval')))
    print('PASS draft narrative checks:',len(blocks),'blocks,',total,'declarations;',covered,'with Lean-verified binder/axiom coverage; prose semantics NOT CERTIFIED without reviewer approval')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--strict',action='store_true');a=p.parse_args();validate(a.strict)
