#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Small offline Git checks. Inspect the index, never modify staged content."""
import pathlib
import re
import subprocess
import sys


def git(*args):
    return subprocess.check_output(['git', *args])


def check_index():
    errors = []
    if git('ls-files', '-u', '-z'):
        errors.append('unmerged index entries')
    names = git('diff', '--cached', '--name-only', '--diff-filter=ACMR', '-z').split(b'\0')
    batch = subprocess.Popen(['git', 'cat-file', '--batch', '-z'], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    for raw in filter(None, names):
        name = raw.decode('utf-8', 'surrogateescape')
        # Report paths only: never print suspected secret contents.
        batch.stdin.write(b':' + raw + b'\0')
        batch.stdin.flush()
        header = batch.stdout.readline().split()
        if len(header) != 3 or header[1] != b'blob':
            errors.append(f'{name!r}: unsupported staged object')
            continue
        data = batch.stdout.read(int(header[2]))
        batch.stdout.read(1)
        if len(data) > 10 * 1024 * 1024:
            errors.append(f'{name!r}: staged file exceeds 10 MiB; review artifact storage')
        if re.search(rb'-----BEGIN (?:RSA |EC |OPENSSH |DSA |ENCRYPTED )?PRIVATE KEY-----', data):
            errors.append(f'{name!r}: private-key marker; review before committing')
        if re.search(rb'(?:gh[pousr]_[A-Za-z0-9]{36,}|AKIA[A-Z0-9]{16})', data):
            errors.append(f'{name!r}: credential-like token; review before committing')
        if pathlib.PurePosixPath(name).name in {'.env', 'id_rsa', 'id_ed25519', '.DS_Store'}:
            errors.append(f'{name!r}: local credential/metadata filename')
    batch.stdin.close()
    batch.stdout.close()
    if batch.wait() != 0:
        errors.append('Git object reader failed')
    for error in errors:
        print('Git check:', error, file=sys.stderr)
    return bool(errors)


def check_message(path):
    lines = pathlib.Path(path).read_text().splitlines()
    lines = [line for line in lines if not line.startswith('#')]
    subject = lines[0] if lines else ''
    pattern = r'(feat|fix|docs|test|refactor|perf|build|ci|chore|revert)(\([a-zA-Z0-9_./-]+\))?!?: \S.*'
    valid = bool(re.fullmatch(pattern, subject)) and len(subject) <= 72
    valid = valid and (len(lines) < 2 or lines[1] == '')
    # Git's generated merge and revert messages are intentional exceptions.
    valid = valid or subject.startswith(('Merge ', 'Revert "'))
    if not valid:
        print('Use type(scope): summary (<=72 characters), then a blank line and body.', file=sys.stderr)
    return not valid


if __name__ == '__main__':
    if sys.argv[1:] == ['index']:
        sys.exit(check_index())
    if len(sys.argv) == 3 and sys.argv[1] == 'message':
        sys.exit(check_message(sys.argv[2]))
    sys.exit('usage: check.py index | message FILE')
