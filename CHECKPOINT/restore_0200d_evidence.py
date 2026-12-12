#!/usr/bin/env python3
"""Validate the companion evidence archive or restore the exact pre-compaction file tree."""
import argparse, csv, hashlib, io, json, shutil, tarfile, tempfile
from pathlib import Path
if not __debug__:
    raise RuntimeError('Assertions required')
ROOT = Path(__file__).resolve().parents[1]
Q = ROOT / 'CHECKPOINT'

def sha(data):
    return hashlib.sha256(data).hexdigest()

def file_sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()

def table(data):
    return list(csv.DictReader(io.StringIO(data.decode()), delimiter='\t'))

def safe_path(name):
    p = Path(name)
    assert name and not p.is_absolute() and '..' not in p.parts and p.as_posix() == name
    return p

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    parser.add_argument('--restore', type=Path, help='fresh external directory for the original 3.0200d tree')
    a = parser.parse_args()
    status = json.loads((Q/'ARCHIVE_STATUS_0200d.json').read_text())
    index = (Q/'ARCHIVE_INDEX_0200d.tsv').read_bytes()
    assert sha(index) == status['index_sha256']
    assert file_sha(a.archive) == status['cold_archive_sha256']
    records = table(index)
    by_path = {r['path']: r for r in records}
    assert len(by_path) == len(records)
    by_member = {}
    for r in records:
        safe_path(r['path'])
        assert r['member'] == 'objects/' + r['sha256']
        assert r['disposition'] in ('externalised','replaced')
        assert r['disposition'] != 'externalised' or not (ROOT/r['path']).exists(), r['path']
        by_member.setdefault(r['member'], []).append(r)
    assert len(by_member) == status['unique_cold_objects']
    assert sum(r['disposition']=='externalised' for r in records)==status['externalised_files']
    out = a.restore.resolve() if a.restore else None
    if out:
        assert out != ROOT and ROOT not in out.parents and not out.exists(), 'Restore only to a fresh external directory'
    manifest_bytes = None
    seen = set()
    # Validate the full archive and current retained original files before creating any output.
    with tarfile.open(a.archive, 'r|xz') as t:
        for m in t:
            assert m.isfile() and m.name not in seen, m.name
            seen.add(m.name)
            b = t.extractfile(m).read()
            if m.name == 'INDEX.tsv':
                assert b == index
            elif m.name == 'ORIGINAL_CLEAN_MANIFEST.tsv':
                manifest_bytes = b
                assert sha(b) == status['original_manifest_sha256']
            else:
                assert m.name in by_member
                assert all(sha(b) == r['sha256'] and len(b) == int(r['size']) for r in by_member[m.name]), m.name
    assert seen == {'INDEX.tsv','ORIGINAL_CLEAN_MANIFEST.tsv'} | set(by_member)
    assert manifest_bytes is not None
    manifest_rows = table(manifest_bytes)
    original = {r['path']: r['sha256'] for r in manifest_rows}
    assert len(original) == len(manifest_rows) == status['original_files']-1
    assert all(original[p] == r['sha256'] for p,r in by_path.items())
    # Later editorial views preserve the exact predecessor bytes for restoration.
    predecessor = {name: Q/'STATISTICS_PREDECESSOR'/(Path(name).name+'.original')
                   for name in ('README.md','ENTRYPOINT.pdf','docs/render_entrypoint.py')}
    for p in (Q/'THREAD_RECONSTRUCTION_PREDECESSOR').rglob('*.original'):
        predecessor[p.relative_to(Q/'THREAD_RECONSTRUCTION_PREDECESSOR').as_posix().removesuffix('.original')] = p
    retained = {}
    temporary = tempfile.TemporaryDirectory(prefix='cnna-restore-')
    # Reverse only the release-status block, then demand the original whole-file hash.
    if file_sha(ROOT/'RESEARCH_REGISTRY.json') != original['RESEARCH_REGISTRY.json']:
        old = json.loads((Q/'THREAD_RECONSTRUCTION_PREDECESSOR/CURRENT_RELEASE_EVIDENCE/STATUS.json.original').read_text())
        current = json.loads((ROOT/'CURRENT_RELEASE_EVIDENCE/STATUS.json').read_text())
        block = lambda x: json.dumps(x,ensure_ascii=False,indent=2,sort_keys=True).replace('\n','\n  ')
        content = (ROOT/'RESEARCH_REGISTRY.json').read_text()
        assert content.count(block(current)) == 1
        recovered = Path(temporary.name)/'RESEARCH_REGISTRY.json'
        recovered.write_text(content.replace(block(current),block(old),1))
        del content
        assert file_sha(recovered) == original['RESEARCH_REGISTRY.json']
        predecessor['RESEARCH_REGISTRY.json'] = recovered
    for name,h in original.items():
        p = safe_path(name)
        if name not in by_path:
            source = ROOT/p
            if name in predecessor and (not source.is_file() or file_sha(source)!=h):
                source = predecessor[name]
            assert source.is_file() and file_sha(source)==h, name
            retained[name] = source
    print('PASS historical archive:',len(records),'path records;',len(by_member),'unique objects; all retained original hashes verified')
    if out:
        out.mkdir(parents=True)
        try:
            for name in original.keys()-by_path.keys():
                dest=out/name;dest.parent.mkdir(parents=True,exist_ok=True)
                shutil.copyfile(retained[name],dest)
            with tarfile.open(a.archive,'r|xz') as t:
                for m in t:
                    if m.name not in by_member:continue
                    b=t.extractfile(m).read()
                    assert sha(b)==by_member[m.name][0]['sha256']
                    for r in by_member[m.name]:
                        dest=out/r['path'];dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(b)
            (out/'CLEAN_MANIFEST.tsv').write_bytes(manifest_bytes)
            actual={p.relative_to(out).as_posix():file_sha(p) for p in out.rglob('*') if p.is_file() and p!=out/'CLEAN_MANIFEST.tsv'}
            assert actual == original
            print('PASS exact original tree restored:',len(actual)+1,'files to',out)
        except BaseException:
            shutil.rmtree(out)
            raise

if __name__=='__main__':
    main()
