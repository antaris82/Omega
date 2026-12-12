import argparse,csv,hashlib,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1<<20),b''):h.update(b)
 return h.hexdigest()
p=argparse.ArgumentParser();p.add_argument('path');p.add_argument('archive',type=Path);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
h=sha(a.archive);rr=[r for r in csv.DictReader((ROOT/'PHASE_II/ARCHIV_INDEX.tsv').open(),delimiter='\t') if r['path']==a.path and r['quelle_zip_sha256']==h]
assert len(rr)==1, 'No unique hash-bound entry';r=rr[0]
with zipfile.ZipFile(a.archive) as z:b=z.read(r['zip_member'])
assert len(b)==int(r['size']) and hashlib.sha256(b).hexdigest()==r['sha256']
with a.out.open('xb') as f:f.write(b)
print('PASS restored',a.path)
