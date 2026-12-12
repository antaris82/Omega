from pathlib import Path
import tempfile,subprocess,json,hashlib,csv,sys
root=Path(__file__).resolve().parents[2]
with tempfile.TemporaryDirectory(prefix='cnna_faden_test_') as d:
    d=Path(d);export=d/'export';export.mkdir()
    with (export/'graph.tsv').open('w') as f:
        for i in range(65):f.write(f'N\tExample.thm{i}\tExample\tthm\t1\n')
    (export/'binders.tsv').write_text('')
    (d/'reg.json').write_text(json.dumps({'modules':[{'id':1,'m':'Example','layer':'Research'}],
        'threads':[{'id':'T01','title':'Fixture','level':'Test','modules':[1]}], 'praemissen_klassen':{}}))
    (d/'cfg.json').write_text(json.dumps({'hauptfaeden':[{'id':'H','name':'Full targets','ziel_faeden':['T01']}],
        'ausgeschlossene_schichten':[],'basisschichten':[],'binderexport':'binders.tsv'}))
    p=subprocess.run([sys.executable,str(root/'tools/fadenkarte/fadenkarte.py'),str(export),
        str(d/'reg.json'),str(d/'cfg.json'),str(d/'out')],capture_output=True,text=True)
    assert p.returncode==0,(p.stdout,p.stderr)
    x=json.loads((d/'out/FADENKARTE.json').read_text())
    assert x['hauptfaeden'][0]['ziele_anzahl']==65
    assert len(x['hauptfaeden'][0]['ziele'])==65
    assert x['provenienz']['graph_sha256']==hashlib.sha256((export/'graph.tsv').read_bytes()).hexdigest()
    bad=json.loads((d/'cfg.json').read_text());bad['hauptfaeden'][0]['ziele']=['Unknown.const']
    (d/'cfg.json').write_text(json.dumps(bad))
    p=subprocess.run([sys.executable,str(root/'tools/fadenkarte/fadenkarte.py'),str(export),
        str(d/'reg.json'),str(d/'cfg.json'),str(d/'fail')],capture_output=True,text=True)
    assert p.returncode!=0
    print('PASS synthetic graph 65 full targets, provenance hash, fail-closed unknown target')
