#!/usr/bin/env python3
"""Generate Lean environment extractor for the R81-R218 consolidated modules.
This prepares code; actual kernel graph requires a Lean host run. Historic R78 remains unchanged.
"""
from pathlib import Path
import ast,csv,json,sys
ROOT=Path(__file__).resolve().parents[3]
C=Path(__file__).resolve().parent
OUT=Path(sys.argv[1]).resolve()
OUT.mkdir(parents=True,exist_ok=True)
status=json.loads((C/'R218_SOURCE_STATUS.json').read_text())
mods=status['consolidated_modules_from_R81'];assert len(mods)==10
sources=dict((r['module'],r) for r in csv.DictReader((C/'R218_ALL_MODULES.tsv').open(),delimiter='\t'))
assert all(m in sources for m in mods)
text=(ROOT/'tools/fadenkarte/gen_lean.py').read_text(encoding='utf8')
node=ast.parse(text)
bodies=None
for st in node.body:
 if isinstance(st,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='BODIES' for t in st.targets):
  bodies=ast.literal_eval(st.value)
  break
assert bodies and 'DepGraph' in bodies
header='import Lean\n'+'\n'.join('import '+m for m in mods)+'\n'
(OUT/'mods.txt').write_text('\n'.join(mods)+'\n',encoding='utf8')
body=bodies['DepGraph'].replace('@MODS@',str(OUT/'mods.txt')).replace('@OUT@',str(OUT))
(OUT/'DepGraph_R218.lean').write_text(header+body,encoding='utf8')
print('GENERATED TARGETED LEAN ENVIRONMENT EXTRACTOR',len(mods),'new modules; actual T/V pending host kernel')
