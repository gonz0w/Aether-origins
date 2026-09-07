#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Retain an attempt for the explicit source-store manual validation plan."""
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
BASE = Path(__file__).resolve().parent
index = 2
while (BASE / f'attempt-{index:02d}').exists():
    index += 1
OUT = BASE / f'attempt-{index:02d}'
OUT.mkdir(mode=0o700)
results = []

def run(label, command, env=None):
    try:
        result = subprocess.run(command, cwd=ROOT, capture_output=True, timeout=120, env=env)
        stdout, stderr, code = result.stdout, result.stderr, result.returncode
    except (OSError, subprocess.TimeoutExpired) as error:
        stdout, stderr, code = b'', str(error).encode(), None
    (OUT / (label + '.stdout')).write_bytes(stdout)
    (OUT / (label + '.stderr')).write_bytes(stderr)
    results.append({'name': label, 'command': command, 'exit_code': code,
                    'stdout_sha256': hashlib.sha256(stdout).hexdigest(),
                    'stderr_sha256': hashlib.sha256(stderr).hexdigest()})
    return stdout, code

inputs = []
for raw in subprocess.check_output(['git', 'ls-files', '--cached', '--others', '--exclude-standard', '-z'], cwd=ROOT).split(b'\0'):
    if not raw:
        continue
    path = ROOT / raw.decode()
    if path.is_relative_to(OUT):
        continue
    inputs.append({'path': raw.decode(), 'sha256': hashlib.sha256(path.read_bytes()).hexdigest()})
(OUT / 'inputs.json').write_text(json.dumps(inputs, indent=2) + '\n')
tools = []
for name in ('mandoc', 'man', 'sh', 'python3', 'shellcheck', 'cmp', 'mktemp'):
    path = shutil.which(name)
    tools.append({'name': name, 'path': path,
                  'sha256': hashlib.sha256(Path(path).read_bytes()).hexdigest() if path else None})
manual = 'docs/man/man1/source-store.1'
run('host-build', ['sw_vers'])  # Apple mandoc has no -V; bind its binary hash and OS build.
run('python-version', ['python3', '--version'])
run('shellcheck-version', ['shellcheck', '--version'])
run('lint', ['mandoc', '-T', 'lint', '-W', 'warning', manual])
for width in (80, 60):
    output, _ = run(f'terminal-{width}', ['mandoc', '-T', 'ascii', '-O', f'width={width}', manual])
    plain = re.sub('.\x08', '', output.decode())
    (OUT / f'terminal-{width}.txt').write_text(plain)
run('html', ['mandoc', '-T', 'html', manual])
env = dict(os.environ, MANPAGER='cat', PAGER='cat', MANWIDTH='60')
run('host-lookup', ['man', '-M', str(ROOT / 'docs/man'), '1', 'source-store'], env)
for name in ('man', 'sh'):
    run('reference-' + name, ['man', '-w', '1', name], env)
# Only the two explicitly selected EXAMPLES blocks are run, never other docs or metadata.
source = (ROOT / manual).read_text().split('.Sh EXAMPLES\n', 1)[1].split('.Sh DIAGNOSTICS\n', 1)[0]
blocks = re.findall(r'\.Bd -literal -offset left\n(.*?)\.Ed', source, re.S)
blocks = [block.replace(r'\e', chr(92)) for block in blocks]
if len(blocks) != 2:
    raise SystemExit('Expected two reviewed example blocks')
script = 'set -eu\n' + blocks[0] + '\nprintf "Retained root: %s\\n" "$scratch"\nset +e\n' + blocks[1] + '''
result=$?
set -e
[ "$result" -eq 2 ]
[ ! -e "$store/objects/$wrong" ]
sh tools/source-store.sh verify "$store" "$sha" 3
'''
(OUT / 'selected-example.sh').write_text(script)
run('example-lint', ['shellcheck', '-s', 'sh', str(OUT / 'selected-example.sh')])
run('examples', ['sh', str(OUT / 'selected-example.sh')])
run('project-check', ['sh', 'tests/check.sh'])
run('diff-check', ['git', 'diff', '--check'])
record = {'status': 'pass' if all(r['exit_code'] == 0 for r in results) and all(t['path'] for t in tools) else 'fail',
          'starting_head': subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT).decode().strip(),
          'mandoc_version': 'Not exposed by Apple mandoc; exact binary SHA-256 and host-build log retained',
          'platform': platform.platform(), 'python': sys.version, 'tools': tools,
          'inputs_sha256': hashlib.sha256((OUT / 'inputs.json').read_bytes()).hexdigest(),
          'checks': results, 'scope': 'host author checks; independent reader and packaged-target review pending'}
(OUT / 'validation.json').write_text(json.dumps(record, indent=2) + '\n')
print(str(OUT) + ': ' + record['status'])
for row in results:
    print(row['name'], row['exit_code'])
sys.exit(0 if record['status'] == 'pass' else 1)
