import collections,csv,json,re,sys
from pathlib import Path
w,folder,out=map(Path,sys.argv[1:4]); mode=sys.argv[4]
assert __debug__ and mode in ('Premise','Axiom')
md=json.loads((folder/'SHARDS.json').read_text())
with (w/'tools/export/PROJECT_MODULES.tsv').open() as f:
    target={x['module'] for x in csv.DictReader(f,delimiter='\t')}
assert target
assert len([m for d in md.values() for m in d['modules']])==len(target)
assert {m for d in md.values() for m in d['modules']}==target
written=set(); totals=[0,0,0]; binder_count=0; observed_modules=set()
tmp=out.with_suffix(out.suffix+'.tmp')
header='record\tname\tkind\tmodule\tinternal\tlevelParams\ttypeHash\tvalueHash\ttypeDeps\tvalueDeps\tallTypeDeps\tallValueDeps'
audit_re=r'FULL PROJECT AXIOMS PASS: (\d+) non-audit constants; (\d+) audit constants; (\d+) audit constants with Classical.choice'
with tmp.open('w') as dst:
    if mode=='Axiom':dst.write(header+'\n')
    for s,plan in sorted(md.items()):
        prefix=folder/f'{mode}{s}'
        assert prefix.with_suffix('.exit').read_text().strip()=='0',(mode,s)
        want=set(plan['modules']);got=set();seen=set();ordinal={};summary=None;headers=0
        with prefix.with_suffix('.log').open() as f:
            for l in f:
                l=l.rstrip('\n')
                if l==header:
                    headers+=1
                elif l.startswith('M\t'):
                    row=l.split('\t');assert len(row)==(2 if mode=='Premise' else 12),s
                    m=row[1];assert m in want and m not in got
                    if mode=='Axiom':assert row[3]==m
                    got.add(m);dst.write(l+'\n')
                elif l.startswith('T\t') and mode=='Premise':
                    row=l.split('\t');assert len(row)==6 and row[3] in ('true','false')
                    n,m=row[1:3];assert m in want and n not in written
                    written.add(n);seen.add(n);ordinal[n]=0;dst.write(l+'\n')
                elif l.startswith('B\t') and mode=='Premise':
                    row=l.split('\t');assert len(row)==8 and row[3] in ('hyp','inst','data')
                    n=row[1];ordinal[n]+=1;assert int(row[2])==ordinal[n]
                    binder_count+=1;dst.write(l+'\n')
                elif l.startswith('C\t') and mode=='Axiom':
                    row=l.split('\t');assert len(row)==12
                    n,m=row[1],row[3];assert m in want and n not in written
                    written.add(n);seen.add(n);dst.write(l+'\n')
                elif mode=='Axiom' and (mat:=re.fullmatch(audit_re,l)):
                    assert summary is None;summary=list(map(int,mat.groups()))
                elif mode=='Premise' and l.startswith('THEOREMS '):
                    assert summary is None;summary=int(l.split()[1])
                elif l.startswith(('error:','error(')) or 'sorryAx' in l:
                    raise RuntimeError(l)
        assert got==want and not(observed_modules & got),(s,'module census')
        observed_modules.update(got)
        if mode=='Axiom':
            assert headers==1 and summary is not None and sum(summary[:2])==len(seen) and summary[2]<=summary[1],s
            for i,v in enumerate(summary):totals[i]+=v
        else:assert summary==len(seen) and headers==0,s
    assert observed_modules==target
    if mode=='Premise':dst.write(f'THEOREMS {len(written)}\n')
    else:
        dst.write(f'FULL PROJECT AXIOMS PASS: {totals[0]} non-audit constants; {totals[1]} audit constants; {totals[2]} audit constants with Classical.choice\n')
tmp.replace(out)
print(f'Validated {mode} union: {len(observed_modules)} modules, {len(written)} declarations, {binder_count} binder records.')
