#!/usr/bin/env python3
"""Independent, no-Lean preflight for the actual isolated Stage-1 ZIP."""
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import csv,hashlib,io,json,sys
from check_declaration_identity import run as check_id

def sha(b):return hashlib.sha256(b).hexdigest()

def run(path):
    path=Path(path)
    with ZipFile(path) as z:
        members=z.namelist()
        assert len(members)==len(set(members)),('duplicate ZIP entries',path)
        assert z.testzip() is None,'damaged ZIP'
        need=['graph.tsv','binders.tsv','defheads.tsv','discharge.tsv','declaration_identity.tsv','binder_identity.tsv','theorem_types.tsv','theorem_identity.tsv','environment_export.log']
        assert all('formal/'+n in members for n in need),('missing formal identity evidence', [n for n in need if 'formal/'+n not in members])
        assert 'meta/HOST_ATTESTATION.json' in members and 'meta/PROJECT_MODULES.tsv' in members
        att=json.loads(z.read('meta/HOST_ATTESTATION.json'))
        assert att['schema']=='cnna.rev49.host-attestation.v1' and att['result']=='PASS'
        assert att['lake_modules']==1478 and att['new_theorems']==23
        inv=z.read('meta/PROJECT_MODULES.tsv')
        assert sha(inv)==att['root_source_inventory_sha256']
        rows=list(csv.DictReader(io.StringIO(inv.decode()),delimiter='\t'))
        assert len(rows)==1478
        for row in rows:
            target='sources/'+row['source']
            assert target in members,('source missing',row['module'])
            assert sha(z.read(target))==row['sha256'],('source hash changed',row['module'])
        assert len([n for n in members if n.startswith('sources/')])==1478,'additional source files'
        for n in need:
            rel=('formal_extract/'+n) if n in {'graph.tsv','binders.tsv','defheads.tsv','discharge.tsv','declaration_identity.tsv','binder_identity.tsv'} else n
            assert rel in att['files'],('unattested required export',rel)
            assert sha(z.read('formal/'+n))==att['files'][rel],('formal export attestation mismatch',n)
        assert not any(t in n for n in members for t in ('RESEARCH_REGISTRY.json','KNOWLEDGE_PROJECTION.json','FUTURE_PROJECTS.json')),'taxonomy leaked'
        with TemporaryDirectory() as td:
            tmp=Path(td)
            for n in need:
                rel=tmp/('formal_extract/'+n if n in {'graph.tsv','binders.tsv','defheads.tsv','discharge.tsv','declaration_identity.tsv','binder_identity.tsv'} else n)
                rel.parent.mkdir(parents=True,exist_ok=True)
                rel.write_bytes(z.read('formal/'+n))
            count=check_id(tmp)
        print('PASS isolated Stage-1 preflight',count,'declaration identities,',len(rows),'verified Lean sources, SHA256',sha(path.read_bytes()))
        return count

if __name__=='__main__':
    assert len(sys.argv)==2,'usage: verify_stage1_package.py ASTRA_STAGE1_CODE_ONLY_REV49D.zip'
    run(sys.argv[1])
