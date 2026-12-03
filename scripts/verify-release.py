#!/usr/bin/env python3
"""Verify the exact source export, engine identities and reviewed privacy rules."""
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SECRET = re.compile(rb'-----BEGIN (?:[A-Z ]+)?PRIVATE KEY-----|\b(?:AKIA|ASIA)[A-Z0-9]{16}\b|\bgh[pousr]_[A-Za-z0-9]{30,}|\bsk-[A-Za-z0-9]{32,}')
PRIVATE_IP = re.compile(rb'\b(?:10(?:\.\d{1,3}){3}|192\.168(?:\.\d{1,3}){2}|172\.(?:1[6-9]|2\d|3[01])(?:\.\d{1,3}){2})\b')


def main():
    manifest = {}
    for line in (ROOT / 'MANIFEST.sha256').read_text().splitlines():
        digest, name = line.split('  ', 1)
        if name.startswith('/') or '..' in Path(name).parts or name in manifest:
            raise RuntimeError('Unsafe or duplicate manifest path')
        manifest[name] = digest
    actual = {str(p.relative_to(ROOT)): p for p in ROOT.rglob('*')
              if p.is_file() and '.git' not in p.relative_to(ROOT).parts
              and p.name != 'MANIFEST.sha256'}
    if set(manifest) != set(actual):
        raise RuntimeError('Export contains missing or unmanifested files')
    approved = json.loads((ROOT / 'provenance/privacy-exceptions.json').read_text())
    approved = {(r['path'], r['line_sha256']) for r in approved['upstream_network_literals']}
    for name, path in actual.items():
        if path.is_symlink():
            raise RuntimeError('Unexpected symlink: ' + name)
        data = path.read_bytes()
        if hashlib.sha256(data).hexdigest() != manifest[name]:
            raise RuntimeError('Checksum mismatch: ' + name)
        if SECRET.search(data):
            raise RuntimeError('Credential pattern: ' + name)
        for line in data.splitlines():
            if PRIVATE_IP.search(line) and (name, hashlib.sha256(line).hexdigest()) not in approved:
                raise RuntimeError('Unreviewed private-address literal: ' + name)
    for name, record in json.loads((ROOT / 'provenance/engine-files.json').read_text()).items():
        data = (ROOT / name).read_bytes()
        blob = hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()
        if blob != record['maintained_blob']:
            raise RuntimeError('Qualified engine drift: ' + name)
    print('PASS: exact manifest, qualified engine blobs and reviewed privacy rules; %d files' % len(actual))


if __name__ == '__main__':
    main()
