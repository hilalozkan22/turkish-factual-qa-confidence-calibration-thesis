#!/usr/bin/env python3
"""Rebuild SHA-256 snapshot after intentional changes to the release contents."""
import hashlib, json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def checksum(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for block in iter(lambda:f.read(1024*1024),b''):
            h.update(block)
    return h.hexdigest()
paths=sorted(p for p in ROOT.rglob('*') if p.is_file() and p.name != 'release_checksums.json' and '.git' not in p.parts and '__pycache__' not in p.parts)
entries={p.relative_to(ROOT).as_posix():checksum(p) for p in paths}
(ROOT/'release_checksums.json').write_text(json.dumps({'algorithm':'SHA-256','sha256':entries},indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(f'Refreshed checksums for {len(entries)} files.')
