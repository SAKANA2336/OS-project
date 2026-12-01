#!/usr/bin/env python3
"""Verify the final integration inventory without changing any file."""
import hashlib
import json
from pathlib import Path,PurePosixPath

def main():
    root=Path(__file__).resolve().parent
    manifest=json.loads((root/'manifest.json').read_text())
    seen=set()
    for entry in manifest['files']:
        logical=entry['path'];p=PurePosixPath(logical)
        if p.is_absolute() or '..' in p.parts or p.as_posix()!=logical or logical.casefold() in seen:
            raise ValueError('Unsafe or duplicate integration path')
        seen.add(logical.casefold());target=root/p
        cursor=root
        for part in p.parts:
            cursor=cursor/part
            if cursor.is_symlink():raise ValueError('Symlink in integration data')
        if not target.is_file() or target.stat().st_size!=entry['bytes'] or hashlib.sha256(target.read_bytes()).hexdigest()!=entry['sha256']:
            raise ValueError('Integration member differs: '+logical)
    print(json.dumps({'status':'verified','files':len(seen),'language':'English',
        'evidence_model':'english_derived','new_measurements':0},indent=2))

if __name__=='__main__':main()
