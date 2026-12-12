#!/usr/bin/env python3
"""Hash-guarded bookkeeping for the 3.0127 host patch (apply AFTER Phase3_0127_hostpatch.diff, run in the project root).
Rebinds PHASE_III/Phase3_0127/CANDIDATE_INDEX.tsv (4 rows) and two CLEAN_MANIFEST.tsv rows.
DELIVERY_DELTA.json keeps the delivered (non-compiling) output hash ca6141a3 as a historical delivery record."""
import hashlib,os,sys
R=sys.argv[1] if len(sys.argv)>1 else '.'
sha=lambda p:hashlib.sha256(open(os.path.join(R,p),'rb').read()).hexdigest()
D='PHASE_III/Phase3_0127/'
SRC=('ca6141a339cc85e8fb1dbcafd5fe35d1f9650d872a80cb021a60b45bc8a9cfe1','8c1a6deb4308da7498877a623b775a4217445fd28aacf84dee8de3616ade2f6b')
CI=('ef28ddf0e2f4b91145e05384000736f056bb283f74cf1b7da16cd61ae4c3ea59','b31faf1d2db3e0f13fa46dca9d46abd97d96b464c3fa3a0dd28e06fce7c84293')
MAN=('3a90094541805117599b97972225df1d6e7c2c10d9c40a5fab097231aad58962','3721ca23adb5a92ccfad371ff57c929763ec74c8b090a993adefe53b0f02f36e')
def rewrite(p,pairs,counts):
    b=open(os.path.join(R,p),'rb').read()
    for (o,n),c in zip(pairs,counts):
        assert b.count(o.encode())==c,(p,o[:8],b.count(o.encode()),c); b=b.replace(o.encode(),n.encode())
    os.remove(os.path.join(R,p)); open(os.path.join(R,p),'wb').write(b)
assert sha(D+'TransportedIncrement.lean')==SRC[1],'apply Phase3_0127_hostpatch.diff first'
assert sha(D+'CANDIDATE_INDEX.tsv')==CI[0] and sha('CLEAN_MANIFEST.tsv')==MAN[0],'unexpected input state'
rewrite(D+'CANDIDATE_INDEX.tsv',[SRC],[4]); assert sha(D+'CANDIDATE_INDEX.tsv')==CI[1]
rewrite('CLEAN_MANIFEST.tsv',[SRC,CI],[1,1]); assert sha('CLEAN_MANIFEST.tsv')==MAN[1]
print('PASS 3.0127 host bookkeeping: CANDIDATE_INDEX',CI[1][:16],'CLEAN_MANIFEST',MAN[1][:16])
