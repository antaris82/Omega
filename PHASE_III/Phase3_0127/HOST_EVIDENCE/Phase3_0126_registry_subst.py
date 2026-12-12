#!/usr/bin/env python3
"""Hash-guarded bookkeeping for the 3.0126 host patch (apply AFTER Phase3_0126_hostpatch.diff, run in the project root).
Rebinds PHASE_III/Phase3_0126/CANDIDATE_INDEX.tsv (7 rows per patched module) and the three affected CLEAN_MANIFEST.tsv rows.
Fails closed on any unexpected hash or count; no mathematical statement is changed."""
import hashlib,os,sys
R=sys.argv[1] if len(sys.argv)>1 else '.'
sha=lambda p:hashlib.sha256(open(os.path.join(R,p),'rb').read()).hexdigest()
D='PHASE_III/Phase3_0126/'
SUB={D+'SpinAction.lean':('a496f365e175d971893606aa2aa401064edd8c6c5a02ae1b20f5ffa888a22768','0b402ac7e91605c772089afb0341b3c6179b534e12a9b757238c58beb532c4f1'),
     D+'SpinHamilton.lean':('eff6d5f40f68c67073b2bf01067ca40b3b1fbf72cab3d01a09dd4145fa864c3b','c5f5cd3cf6f36f298d525284294df657453b52dff8b0fdaf878242076c3497ef')}
CI_OLD,CI_NEW='8e2f574a830bc862a5ce2b7a92b3640e95a09008c53111ab55542fd66714ae89','a03958a75516afa8c5c66ee3c5fa61a9ca64531d775fd877487cbbb46c5f639f'
MAN_OLD,MAN_NEW='a6d580869b81cc02c3a178ad0567b817112c4b50a8ca1d898a772be685973106','d1996253b98bedf8679b610ec2d6cef0e698385a9f2547f3bb26dd5d52038789'
def rewrite(p,pairs,counts):
    b=open(os.path.join(R,p),'rb').read()
    for (o,n),c in zip(pairs,counts):
        assert b.count(o.encode())==c,(p,o,b.count(o.encode()),c); b=b.replace(o.encode(),n.encode())
    os.remove(os.path.join(R,p)); open(os.path.join(R,p),'wb').write(b)
for f,(o,n) in SUB.items(): assert sha(f)==n,('patched source expected',f)
assert sha(D+'CANDIDATE_INDEX.tsv')==CI_OLD and sha('CLEAN_MANIFEST.tsv')==MAN_OLD,'unexpected input state'
rewrite(D+'CANDIDATE_INDEX.tsv',list(SUB.values()),[7,7]); assert sha(D+'CANDIDATE_INDEX.tsv')==CI_NEW
rewrite('CLEAN_MANIFEST.tsv',list(SUB.values())+[(CI_OLD,CI_NEW)],[1,1,1]); assert sha('CLEAN_MANIFEST.tsv')==MAN_NEW
print('PASS 3.0126 host bookkeeping: CANDIDATE_INDEX',CI_NEW[:16],'CLEAN_MANIFEST',MAN_NEW[:16])
