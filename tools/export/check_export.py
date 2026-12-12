#!/usr/bin/env python3
"""Validate the generated export's actual module coverage, rows and uniqueness."""
import csv,sys,pathlib
root=pathlib.Path(__file__).resolve().parents[2]
manifest={x['module'] for x in csv.DictReader((root/'tools/export/PROJECT_MODULES.tsv').open(),delimiter='\t')}
HEADER='record\tname\tkind\tmodule\tinternal\tlevelParams\ttypeHash\tvalueHash\ttypeDeps\tvalueDeps\tallTypeDeps\tallValueDeps'
def parse(p):
 data=pathlib.Path(p).read_text().splitlines();assert data.count(HEADER)==1,'expected exactly one export header'
 mods=[];decls={}; rows=[]; thm=[0,0]
 for line in data:
  if not line.startswith(('C\t','M\t')):continue
  row=line.split('\t'); assert len(row)==12,('malformed TSV',line[:180]); kind,name,_,m=row[:4];assert m in manifest,(name,m)
  if kind=='M': assert name==m;mods.append(m)
  else: assert name not in decls,('duplicate constant',name);decls[name]=m
  rows.append(line)
  if kind=='C' and row[2]=='theorem': thm[0]+=1; thm[1]+=bool(row[11].strip())
 assert len(mods)==len(set(mods))==len(manifest) and set(mods)==manifest,('module coverage',len(mods),sorted(manifest-set(mods))[:20]);assert decls,'no constants exported'
 # Rev9-Claude: Quellen sind `module`-Dateien; sicherstellen, dass der Nicht-module-Export Beweisterme sieht.
 # (Ein Beweis wie `fun h => h` enthält keine Konstanten; daher nur der Totalausfall als Fehler.)
 assert thm[0] and thm[1],('theorem values missing in export',thm); print('theorems',thm[0],'with value constants',thm[1])
 return sorted(rows),len(decls)
a,n=parse(sys.argv[1]);print('PASS ENVIRONMENT EXPORT',len(manifest),'modules;',n,'constants (not a logical completeness claim)')
if len(sys.argv)>2:
 b,m=parse(sys.argv[2]);assert a==b,('baseline environment export differs',len(a),len(b));print('PASS exact TSV export comparison with R188 baseline')
