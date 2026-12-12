import csv,re,sys
if not __debug__: raise SystemExit("Refusing optimized Python: asserts required")
from pathlib import Path
D=Path(__file__).resolve().parent; OUT=Path(sys.argv[1])
rows=list(csv.DictReader((D/'CANDIDATE_INDEX.tsv').open(),delimiter='\t'))
assert len(rows)==28
for module in sorted({r['file'] for r in rows}):
    s=(OUT/(Path(module).stem+'.log')).read_text()
    assert not re.search(r'\b(?:warning:|error[:(]|sorryAx|Classical\.choice|ofReduceBool|uses .sorry.)',s),module
    expected={r['declaration'] for r in rows if r['file']==module}
    matches=re.findall(r"^'([^']+)' (does not depend on any axioms|depends on axioms: \[([^\]]*)\])",s,re.M)
    assert len(matches)==len(expected) and {m[0] for m in matches}==expected,(module,matches)
    for name,_,ax in matches:
        assert set(filter(None,(a.strip() for a in ax.split(','))))<={'propext','Quot.sound'},(name,ax)
print('PASS targeted axioms coverage:',len(rows))
