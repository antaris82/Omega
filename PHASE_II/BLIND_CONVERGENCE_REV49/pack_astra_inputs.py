#!/usr/bin/env python3
"""Stage1 data isolator, commitment gate, and Stage2 taxonomy bundle generator."""
from pathlib import Path
import argparse,csv,hashlib,json,zipfile,sys,collections
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
sha=lambda b:hashlib.sha256(b).hexdigest()
SCHEMA=json.loads((HERE/'FORMAL_EVIDENCE_SCHEMAS.json').read_text())
OUTCOMES=set(SCHEMA['outcomes_equal_status'])
STATUSES=set(SCHEMA['proof_status'])
FORBIDDEN={'RESEARCH_REGISTRY.json','KNOWLEDGE_PROJECTION.json','FUTURE_TASKS.json','FUTURE_PROJECTS.json','ASTRA_PREMISE_SCOPE.json'}
FORMAL=['graph.tsv','binders.tsv','defheads.tsv','discharge.tsv','theorem_types.tsv','environment_export.log','declaration_identity.tsv','binder_identity.tsv','theorem_identity.tsv']

def fail(cond,msg):
    if not cond:raise ValueError(msg)

def attest(out):
    p=out/'HOST_ATTESTATION.json'
    fail(p.is_file(),'No genuine, complete Rev49 host attestation. Kernel/export gate NOT READY.')
    a=json.loads(p.read_text())
    fail(a.get('schema')=='cnna.rev49.host-attestation.v1' and a.get('result')=='PASS','Host integration not attested')
    fail(a.get('lake_modules')==1478 and a.get('new_theorems')==23,'Not exact current project environment')
    for k,path in [('root_source_inventory_sha256',ROOT/'tools/export/PROJECT_MODULES.tsv'),('root_registry_sha256',ROOT/'RESEARCH_REGISTRY.json'),('root_lakefile_sha256',ROOT/'lakefile.toml')]:
        fail(sha(path.read_bytes())==a[k],'Stale host attestation: '+k)
    expected_tools=['tools/export/ExportDeps_All.lean','tools/fadenkarte/gen_lean.py','PHASE_II/BLIND_CONVERGENCE_REV49/generate_full_types.py',
                    'PHASE_II/BLIND_CONVERGENCE_REV49/check_host_inputs.py',
                    'PHASE_II/BLIND_CONVERGENCE_REV49/check_declaration_identity.py',
                    'PHASE_II/BLIND_CONVERGENCE_REV49/verify_stage1_package.py']
    fail(set(a.get('exporter_sources_sha256',{}))==set(expected_tools),
         'Host attestation does not identify the current verified exporter version')
    for rel in expected_tools:
        fail(a['exporter_sources_sha256'][rel]==sha((ROOT/rel).read_bytes()),
             'Stale host exporter version: '+rel)
    for name,digest in a['files'].items():
        p=(out/name).resolve()
        fail(p.is_relative_to(out.resolve()) and p.is_file() and sha(p.read_bytes())==digest,'Host evidence missing/mismatched: '+name)
    return a

def zipwrite(z,name,data):
    info=zipfile.ZipInfo(name,date_time=(2026,11,21,9,0,0));info.compress_type=zipfile.ZIP_DEFLATED
    z.writestr(info,data,compress_type=zipfile.ZIP_DEFLATED,compresslevel=6)

def stage1(out,dest):
    a=attest(out)
    source=list(csv.DictReader((ROOT/'tools/export/PROJECT_MODULES.tsv').open(),delimiter='\t'))
    fail(len(source)==1478,'Missing Lake module')
    files={}
    def add(path,data):
        fail(path not in files,'duplicate output path')
        fail(not any(x in path for x in FORBIDDEN),'research taxonomy leak')
        files[path]=data
    for row in source:
        p=ROOT/row['source']
        fail(p.is_file() and p.suffix=='.lean' and sha(p.read_bytes())==row['sha256'],'Source hash mismatch '+row['module'])
        add('sources/'+row['source'],p.read_bytes())
    for file in FORMAL:
        p=out/('formal_extract/'+file if file in {'graph.tsv','binders.tsv','defheads.tsv','discharge.tsv','declaration_identity.tsv','binder_identity.tsv'} else file)
        fail(p.exists() and p.stat().st_size>50,'Current Lean export missing '+file)
        add('formal/'+file,p.read_bytes())
    add('meta/PROJECT_MODULES.tsv',(ROOT/'tools/export/PROJECT_MODULES.tsv').read_bytes())
    add('meta/HOST_ATTESTATION.json',(out/'HOST_ATTESTATION.json').read_bytes())
    add('meta/FORMAL_EVIDENCE_SCHEMAS.json',(HERE/'FORMAL_EVIDENCE_SCHEMAS.json').read_bytes())
    # Dedicated full Stage-1 prompt; never expose Stage-2 policy/taxonomy to a blind runner.
    prompt=(HERE/'STAGE1_PROMPT_EN.md').read_bytes()
    fail(b'K-PHYS' not in prompt and b'Born' not in prompt and b'POVM' not in prompt,'Stage1 target-seeding prompt')
    add('STAGE1_PROMPT_EN.md',prompt)
    dest.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(dest,'w',allowZip64=True) as z:
        for name,content in sorted(files.items()):zipwrite(z,name,content)
    with zipfile.ZipFile(dest) as z:
        fail(z.testzip() is None,'Bad output ZIP')
        fail(not any(x in m for m in z.namelist() for x in FORBIDDEN),'Stage1 taxonomy leakage')
        fail(len([x for x in z.namelist() if x.startswith('sources/')])==1478,'Not all formal sources present')
    from verify_stage1_package import run as verify_standalone_stage1
    verify_standalone_stage1(dest)
    print('PASS STAGE1 code-only package',dest,len(files),'SHA256',sha(dest.read_bytes()))

def check_stage1_output(result,stage1zip):
    obj=json.loads(result.read_text())
    fail(obj.get('schema')=='cnna.blind-convergence.stage1.v1','Bad Stage1 output schema')
    fail(obj.get('stage1_status')=='completed','Stage 1 stopped or not completed; cannot seal for Stage 2')
    fail(obj.get('stage1_bundle_sha256')==sha(stage1zip.read_bytes()),'Stage1 output bound to wrong source bundle')
    fail(obj.get('protocol_acknowledged') is True and isinstance(obj.get('findings'),list),'Stage1 invalid record')
    fail(isinstance(obj.get('coverage_note'),str) and obj['coverage_note'],'Missing coverage note')
    with zipfile.ZipFile(stage1zip) as z:
        files=set(z.namelist())
        rows=list(csv.reader(z.read('formal/theorem_types.tsv').decode().splitlines(),delimiter='\t'))
        theorem_types={r[0]:r[2] for r in rows if len(r)>=3}
    ids=set()
    for f in obj['findings']:
        fail(all(k in f for k in SCHEMA['stage1']['finding_required']),'Missing finding field')
        fail(isinstance(f['id'],str) and f['id'] not in ids,'Bad/duplicate finding ID')
        ids.add(f['id']);fail(f['outcome'] in OUTCOMES and f['status'] in STATUSES,'Non-neutral outcome or status')
        fail(isinstance(f['formal_declarations'],list),'Bad formal declarations')
        if f['outcome']!='no_finding':fail(f['formal_declarations'],'Supported relation needs at least one formal declaration')
        if f['outcome'] in ('independence','inconsistency'):
            fail(f['status'] not in ('unknown','hypothesis'),'Independence/inconsistency cannot be unsupported speculation')
        for t in f['formal_declarations']:
            fail(all(k in t for k in SCHEMA['stage1']['formal_declaration_required']),'Missing formal link')
            fail(t['name'] in theorem_types and t['exact_type']==theorem_types[t['name']],'Satztyp nicht im aktuellen Hostexport')
            p='sources/'+t['source_path']
            fail(p in files,'Foreign source path')
            with zipfile.ZipFile(stage1zip) as z:fail(sha(z.read(p))==t['source_sha256'],'Source digest mismatch')
    return obj

def seal(result,stage1zip,commit):
    ob=check_stage1_output(result,stage1zip)
    stamp=dict(schema='cnna.blind-convergence.stage1-commit.v1',stage1_bundle_sha256=sha(stage1zip.read_bytes()),
               stage1_result_sha256=sha(result.read_bytes()),findings=len(ob['findings']),
               sealed_without_taxonomy=True)
    commit.write_text(json.dumps(stamp,sort_keys=True,indent=2)+'\n')
    print('SEALED STAGE1',stamp['stage1_result_sha256'],'findings',len(ob['findings']))

def stage2(out,result,stage1zip,commit,dest):
    c=json.loads(commit.read_text());check_stage1_output(result,stage1zip)
    fail(c.get('schema')=='cnna.blind-convergence.stage1-commit.v1' and c.get('sealed_without_taxonomy') is True,'No genuine Stage1 commit')
    fail(c.get('stage1_bundle_sha256')==sha(stage1zip.read_bytes()) and c.get('stage1_result_sha256')==sha(result.read_bytes()),'Stage1 modified after seal')
    attest(out)
    # Only Stage 2 is now allowed to see these files.
    inputs={
       'STAGE1_COMMIT.json':commit.read_bytes(),
       'STAGE1_FINDINGS.json':result.read_bytes(),
       'stage1/STAGE1_CODE_ONLY.zip':stage1zip.read_bytes(),
       'taxonomy/RESEARCH_REGISTRY.json':(ROOT/'RESEARCH_REGISTRY.json').read_bytes(),
       'taxonomy/KNOWLEDGE_PROJECTION.json':(ROOT/'PHASE_II/KNOWLEDGE_BASE_REV43/GENERATED/KNOWLEDGE_PROJECTION.json').read_bytes(),
       'taxonomy/ASTRA_TWO_STAGE_NEUTRAL_PROMPT_EN.md':(HERE/'ASTRA_TWO_STAGE_NEUTRAL_PROMPT_EN.md').read_bytes(),
       'taxonomy/FORMAL_EVIDENCE_SCHEMAS.json':(HERE/'FORMAL_EVIDENCE_SCHEMAS.json').read_bytes(),
       'taxonomy/validate_stage2_output.py':(HERE/'validate_stage2_output.py').read_bytes(),
       'taxonomy/REV49_RESEARCH_NEUTRALITY_DECISION.md':(HERE/'REV49_RESEARCH_NEUTRALITY_DECISION.md').read_bytes(),
    }
    # All 70 thread structures retained as hypotheses; old index is not a source for new theorem types.
    reg=json.loads(inputs['taxonomy/RESEARCH_REGISTRY.json'])
    kb=json.loads(inputs['taxonomy/KNOWLEDGE_PROJECTION.json'])
    fail(len(reg['threads'])==70 and len(kb['subthreads'])==61 and len(kb['module_memberships'])==1481,'Unexpected taxonomy population')
    fail(len(kb['thread_review_evidence'])==85,'Reviewer tranches missing')
    with zipfile.ZipFile(dest,'w',allowZip64=True) as z:
        for name,content in sorted(inputs.items()):zipwrite(z,name,content)
    print('PASS STAGE2 taxonomy as review target',dest,'SHA256',sha(dest.read_bytes()))

if __name__=='__main__':
    p=argparse.ArgumentParser();sub=p.add_subparsers(dest='cmd',required=True)
    q=sub.add_parser('stage1');q.add_argument('--host',type=Path,required=True);q.add_argument('--output',type=Path,required=True)
    q=sub.add_parser('seal');q.add_argument('--stage1',type=Path,required=True);q.add_argument('--result',type=Path,required=True);q.add_argument('--commit',type=Path,required=True)
    q=sub.add_parser('stage2');q.add_argument('--host',type=Path,required=True);q.add_argument('--stage1',type=Path,required=True);q.add_argument('--result',type=Path,required=True);q.add_argument('--commit',type=Path,required=True);q.add_argument('--output',type=Path,required=True)
    a=p.parse_args()
    if a.cmd=='stage1':stage1(a.host.resolve(),a.output.resolve())
    elif a.cmd=='seal':seal(a.result.resolve(),a.stage1.resolve(),a.commit.resolve())
    else:stage2(a.host.resolve(),a.result.resolve(),a.stage1.resolve(),a.commit.resolve(),a.output.resolve())
