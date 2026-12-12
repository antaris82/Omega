import csv, sys, pathlib, hashlib, re
D=pathlib.Path(__file__).resolve().parent
expected={}
for i in range(1,4):
 p=D.parent/f'Phase3_000{i}'
 for r in csv.DictReader((p/'CANDIDATE_INDEX.tsv').open(),delimiter='\t'):
  f=p/r['file'];assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256'];name=r['declaration'];assert name not in expected
  line=f.read_text().splitlines()[int(r['line'])-1];kind=re.match(r'(theorem|def|abbrev)\s+',line)[1];expected[name]=(p.name+'.'+f.stem,'theorem' if kind=='theorem' else 'def')
assert len(expected)==121
found={}
for l in pathlib.Path(sys.argv[1]).open():
 if l.startswith('C\t'):
  _,n,k,m,*_=l.rstrip('\n').split('\t');
  if n in expected:assert n not in found;found[n]=(m,k)
assert found==expected,('missing or wrong public declarations',[(n,expected[n],found.get(n)) for n in expected if found.get(n)!=expected[n]])
print('PASS actual environment: all 121 public Phase III declarations, module and kind checked')
