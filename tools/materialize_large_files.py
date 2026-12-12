#!/usr/bin/env python3
"""Verify packed distribution objects and restore their exact working files, without overwriting."""
import argparse
import csv
import hashlib
import os
from pathlib import Path, PurePosixPath
import shutil
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
LIMIT = 100 * 1024 * 1024
EXCLUDE = {'.git', '.lake', '__pycache__', 'CLEAN_HOST_LOGS'}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(stream):
    return hashlib.file_digest(stream, 'sha256').hexdigest()


def sha(path):
    with path.open('rb') as f:
        return digest(f)


def safe(root, rel):
    p = PurePosixPath(rel)
    require(rel and not p.is_absolute() and '..' not in p.parts and p.as_posix() == rel and '\\' not in rel,
            f'Unsafe path: {rel}')
    path = root / rel
    require(path.resolve() == path, f'Symlink or noncanonical path: {rel}')
    return path


def table(path):
    with path.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def verify(root, mode):
    root = root.resolve()
    manifest_path = root / 'CLEAN_MANIFEST.tsv'
    manifest_rows = table(manifest_path)
    manifest = {r['path']: r['sha256'] for r in manifest_rows}
    require(len(manifest) == len(manifest_rows), 'Duplicate manifest paths')
    index_path = root / 'CHECKPOINT/PACKED_FILES.tsv'
    require(manifest.get('CHECKPOINT/PACKED_FILES.tsv') == sha(index_path), 'Packed index hash mismatch')
    records = table(index_path)
    require(records, 'Empty packed-file index')
    raw_paths, archive_paths = set(), set()
    for r in records:
        raw, archive = safe(root, r['path']), safe(root, r['archive'])
        require(r['path'] not in raw_paths and r['archive'] not in archive_paths, 'Duplicate packed paths')
        raw_paths.add(r['path']); archive_paths.add(r['archive'])
        require(r['archive'] == r['path'] + '.zip' and r['member'] == raw.name, 'Unexpected archive/member mapping')
        require(int(r['size']) > LIMIT and manifest.get(r['path']) == r['sha256'], 'Raw size/hash contract mismatch')
        require(archive.is_file() and archive.stat().st_size <= LIMIT, f'Missing or oversized archive: {archive.name}')
        require(sha(archive) == r['archive_sha256'] == manifest.get(r['archive']), f'Archive hash mismatch: {archive.name}')
        with zipfile.ZipFile(archive) as z:
            entries = z.infolist()
            require(len(entries) == 1 and entries[0].filename == r['member'] and not entries[0].is_dir(), 'Unexpected ZIP contents')
            require(entries[0].file_size == int(r['size']), 'ZIP member size mismatch')
            with z.open(entries[0]) as f:
                require(digest(f) == r['sha256'], 'ZIP member hash mismatch')
        if raw.exists():
            require(raw.is_file() and raw.stat().st_size == int(r['size']) and sha(raw) == r['sha256'], f'Working file differs; refusing overwrite: {raw}')
    require(not raw_paths & archive_paths, 'Overlapping raw and archive paths')
    if mode == 'distribution':
        expected = set(manifest) - raw_paths | {'CLEAN_MANIFEST.tsv'}
        actual = {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and not EXCLUDE.intersection(p.relative_to(root).parts)}
        require(actual == expected, f'Distribution file-set mismatch: {sorted(actual ^ expected)[:10]}')
        for rel in sorted(actual):
            p = safe(root, rel)
            require(p.stat().st_size <= LIMIT, f'GitHub file size limit exceeded: {rel}')
            if p != manifest_path:
                require(sha(p) == manifest[rel], f'Distribution hash mismatch: {rel}')
        print(f'PASS distribution: {len(actual)} files; all <= 100 MiB; all packed members and manifest hashes verified')
        return
    if mode == 'materialize':
        for r in records:
            raw, archive = safe(root, r['path']), safe(root, r['archive'])
            if raw.exists():
                continue
            with tempfile.NamedTemporaryFile(dir=raw.parent, prefix='.packed-', delete=False) as tmp:
                temp = Path(tmp.name)
                try:
                    with zipfile.ZipFile(archive) as z, z.open(r['member']) as f:
                        shutil.copyfileobj(f, tmp, 1024 * 1024)
                    tmp.flush()
                    require(temp.stat().st_size == int(r['size']) and sha(temp) == r['sha256'], 'Restored bytes mismatch')
                    # No-clobber publication even if another process creates the destination meanwhile.
                    os.link(temp, raw)
                finally:
                    temp.unlink(missing_ok=True)
    print(f'PASS packed files: {len(records)} exact ZIP member(s); mode={mode}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--check', action='store_true', help='check packed objects, without restoring missing working files')
    group.add_argument('--check-distribution', action='store_true', help='verify the unmaterialised delivery, its full manifest and GitHub size limit')
    args = parser.parse_args()
    verify(ROOT, 'distribution' if args.check_distribution else 'check' if args.check else 'materialize')


if __name__ == '__main__':
    main()
