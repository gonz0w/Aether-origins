# SPDX-License-Identifier: BSD-2-Clause
#!/usr/bin/env python3
"""Installed as docs/check-standards.py; validate bytes before executing them."""
import hashlib
from pathlib import Path
import re
import subprocess
import sys


def main():
    here = Path(__file__).resolve().parent
    rows = (here / 'distribution.lock').read_text().splitlines()
    lock = {}
    for row in rows:
        key, value = row.split('=', 1)
        if key in lock:
            raise ValueError('duplicate pin field')
        lock[key] = value
    fixed = {'format': 'aether-distribution-pin-v1', 'source_project': 'Aether-standards'}
    if set(lock) != set(fixed) | {'version', 'source_release', 'manifest_sha256'}:
        raise ValueError('unexpected pin fields')
    if any(lock[k] != v for k, v in fixed.items()):
        raise ValueError('unsupported pin format/source')
    if not re.fullmatch(r'v[0-9]+\.[0-9]+\.[0-9]+', lock['version']):
        raise ValueError('unsafe version')
    if lock['source_release'] != 'distribution/' + lock['version'] or not re.fullmatch(r'[0-9a-f]{64}', lock['manifest_sha256']):
        raise ValueError('invalid release or digest')
    root = here / 'vendor/aether-distribution' / lock['version']
    for path in [root, *root.parents]:
        if path.is_symlink():
            raise ValueError('symlink release root')
        if path == here:
            break
    manifest = root / 'SHA256SUMS'
    inventory = list(root.rglob('*'))
    if any(p.is_symlink() for p in inventory):
        raise ValueError('symlink in release')
    raw = manifest.read_bytes()
    if hashlib.sha256(raw).hexdigest() != lock['manifest_sha256']:
        raise ValueError('standards manifest pin mismatch')
    seen = set()
    for row in raw.decode('ascii').splitlines():
        if not re.fullmatch(r'[0-9a-f]{64}  [A-Za-z0-9_./-]+', row):
            raise ValueError('malformed manifest')
        digest, name = row.split('  ', 1)
        rel = Path(name)
        if rel.is_absolute() or '..' in rel.parts or rel.as_posix() != name or name in seen or name == 'SHA256SUMS':
            raise ValueError('unsafe or duplicate release path')
        seen.add(name)
        if hashlib.sha256((root / rel).read_bytes()).hexdigest() != digest:
            raise ValueError('standards file mismatch: ' + name)
    actual = {p.relative_to(root).as_posix() for p in inventory if p.is_file() and p != manifest}
    if not seen or actual != seen or 'conformance/check.py' not in seen:
        raise ValueError('release inventory mismatch')
    subprocess.run([sys.executable, str(root / 'conformance/check.py')], check=True)


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, KeyError) as error:
        sys.exit(str(error))
