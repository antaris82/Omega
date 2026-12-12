#!/usr/bin/env python3
from pathlib import Path
import csv,hashlib,json
R=Path(__file__).resolve().parents[2]; P=Path(__file__).resolve().parent
rs=list(csv.DictReader((P/'INPUTS/SOURCE_ANCHORS_ORIGINAL.tsv').open(encoding='utf8',newline=''),delimiter='\t'))
assert len(rs)==89,len(rs)
for r in rs:
 path=R/r['source_file']
 assert path.is_file(),path
 assert hashlib.sha256(path.read_bytes()).hexdigest()==r['sha256'],r['source_file']
 lines=path.read_text().splitlines();i=int(r['line'])
 assert 1<=i<=len(lines) and r['declaration'].strip() in lines[i-1],(r['source_file'],i)
print('PASS all 89 AB-01 source anchors byte-identical, declaration and line verified')
