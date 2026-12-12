#!/usr/bin/env python3
import hashlib, json, re
from pathlib import Path
P=Path(__file__).resolve().parents[2]
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
source=P/'Interfaces/LocalGlobalBridge/ConsolidatedR67/HaarCompletenessSandwich.lean'
code=source.read_text()
reg=json.loads((P/'RESEARCH_REGISTRY.json').read_text())
m=next(x for x in reg['modules'] if x['m']=='ConsolidatedR67.HaarCompletenessSandwich')
assert m['source_sha256_rev31']==sha(source)==m['source_sha256_r72']
assert m['source_sha256_r67']=='f54537fc683d491426b5bea1050e499b71eb9328d5528cacac03c030404b9032'
manifest=json.loads((P/'PHASE_II/RESEARCH_R72/EVIDENCE/R67C_PUBLIC_SIGNATURES.json').read_text())
pattern=re.compile(r'^(?:def|theorem)\s+(\w+)(.*?)\s*:=',re.M|re.S)
signatures={v.group(1):hashlib.sha256(re.sub(r'\s+',' ',v.group(0).strip()).encode()).hexdigest() for v in pattern.finditer(code)}
assert signatures==manifest['signatures'] and len(signatures)==35
assert reg['research_r72_g282_refactor']['status'].startswith('UNTESTED')
assert len(reg['modules'])==1542
assert len(reg['threads'])==70
assert sum(len(x['modules']) for x in reg['threads'])==1481
assert code.count('def r67C_U0 (')==1
assert '  r28PinnedIntegral p r67C_g r67C_g_squareBound' not in code.split('def r67C_U0 (',1)[1].split('theorem r67C_U0_drop',1)[0]
frag=code.split('def r67C_U0 (',1)[1].split('theorem r67C_U0_drop',1)[0]
assert 'omegaPinnedRealRebase' in frag and 'omegaOneEdgeReal' in frag and '(-TreeR.ofQ 𝟙)' in frag
assert 'omegaOneEdgeReal_drop_outside' in code
assert 'omegaRealEnergyOn_eq_of_drops' in code
for name in ['r67C_U0_drop','r67C_U0_energy_le','r67C_U0_haarRep','r67C_haarClassComplete_sandwich']:
    assert re.search(r'\btheorem '+name+r'\b',code)
for x in ('sorry','admit','native_decide','Classical.choice','import Mathlib'):
    assert x not in code
p=P/'Interfaces/LocalGlobalBridge/ConsolidatedR69/PinnedCompleteLowerBound.lean'
assert sha(p)==reg['modules'][next(i for i,x in enumerate(reg['modules']) if x['m']=='ConsolidatedR69.PinnedCompleteLowerBound')]['source_sha256_rev31']
checks=P/'PHASE_II/CONSOLIDATION_R72/R72_OneAudit.lean'
s=checks.read_text()
names=re.findall(r'^#print axioms LocalStar.Rootless\.(\w+)$',s,re.M)
assert len(names)==7 and len(set(names))==7
print('PASS R72 static interface/source/hash verification; 1 changed mathematical source; 7 targeted axiom profiles; 1542 unchanged module inventory')
