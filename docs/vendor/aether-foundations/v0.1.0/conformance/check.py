#!/usr/bin/env python3
"""Offline release verification; does not assert implementation conformance."""
import hashlib
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote


def verify(root, expected=None):
    manifest = root / 'SHA256SUMS'
    if manifest.is_symlink():
        raise ValueError('symlink manifest')
    raw = manifest.read_bytes()
    if expected is not None and hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError('manifest pin mismatch')
    seen = set()
    for line in raw.decode('ascii').splitlines():
        if not re.fullmatch(r'[0-9a-f]{64}  [A-Za-z0-9_./-]+', line):
            raise ValueError('malformed manifest row')
        digest, name = line.split('  ', 1)
        path = Path(name)
        if path.is_absolute() or '..' in path.parts or name != path.as_posix() or name in seen or name == 'SHA256SUMS':
            raise ValueError('unsafe or duplicate manifest path')
        seen.add(name)
        if hashlib.sha256((root / path).read_bytes()).hexdigest() != digest:
            raise ValueError('file mismatch: ' + name)
    actual = set()
    for path in root.rglob('*'):
        if path.is_symlink():
            raise ValueError('symlink in release: ' + str(path))
        if path.is_file() and path != manifest:
            actual.add(path.relative_to(root).as_posix())
    if not seen or actual != seen:
        raise ValueError('release inventory mismatch')
    return seen


def main():
    root = Path(__file__).resolve().parents[1]
    seen = verify(root)
    for name in seen:
        if not name.endswith('.md'):
            continue
        path = root / name
        for target in re.findall(r'\[[^\]]*\]\(([^\s)]+)\)', path.read_text()):
            if '://' in target or target.startswith('#'):
                continue
            resolved = (path.parent / unquote(target.split('#', 1)[0])).resolve()
            if not resolved.is_relative_to(root) or not resolved.is_file():
                raise ValueError(f'broken/nonlocal release link: {name}: {target}')
    for item in json.loads((root / 'sources.json').read_text())['files']:
        if hashlib.sha256((root / item['snapshot']).read_bytes()).hexdigest() != item['sha256']:
            raise ValueError('source snapshot mismatch: ' + item['path'])
    print(f'{len(seen)} foundation release files, source snapshots and local links verified; implementation conformance is separate')


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, KeyError) as error:
        sys.exit(str(error))
