#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Retain each host validation attempt and its exact checkout inputs."""
import datetime
import hashlib
import json
from pathlib import Path
import platform
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
attempt = 1
while (OUT / ('attempt-%02d.json' % attempt)).exists():
    attempt += 1
stem = 'attempt-%02d' % attempt
files = []
for path in sorted(ROOT.rglob('*')):
    parts = path.relative_to(ROOT).parts
    if '.git' in parts or '__pycache__' in parts or not path.is_file():
        continue
    if path.parent == OUT and path.name.startswith('attempt-'):
        continue
    files.append({'path':str(path.relative_to(ROOT)),
                  'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
manifest = OUT / (stem + '-inputs.json')
manifest.write_text(json.dumps(files, indent=2) + '\n')
results = []
commands = [['sh', 'tests/check.sh'], ['python3', 'tests/test_source_store.py'],
            ['python3', '-m', 'py_compile', 'tools/source_store.py',
             'tests/test_source_store.py']]
for index, command in enumerate(commands):
    started = datetime.datetime.now(datetime.timezone.utc).isoformat()
    try:
        result = subprocess.run(command, cwd=ROOT, capture_output=True,
                                text=True, timeout=300)
        code = result.returncode
        output = result.stdout + result.stderr
        status = 'pass' if code == 0 else 'fail'
    except (OSError, subprocess.TimeoutExpired) as error:
        code = None
        output = str(error)
        status = 'infra-error' if isinstance(error, OSError) else 'timeout'
    log = OUT / (stem + '-%d.txt' % index)
    log.write_text(output)
    results.append({'command': command, 'started': started, 'status': status,
                    'exit_code':code, 'log':log.name,
                    'log_sha256':hashlib.sha256(log.read_bytes()).hexdigest()})
    print(' '.join(command) + ': ' + status)
    if status != 'pass':
        print(output)
tools = []
for name, args in [('python3', ['--version']), ('shellcheck', ['--version']),
                   ('sh', []), ('git', ['--version'])]:
    path = shutil.which(name)
    tools.append({'name':name, 'path':path,
                  'sha256':hashlib.sha256(Path(path).read_bytes()).hexdigest() if path else None,
                  'version':subprocess.run([path, *args], capture_output=True,
                                           text=True).stdout if path and args else None})
git = subprocess.run(['git', 'status', '--short'], cwd=ROOT,
                     capture_output=True, text=True)
(OUT / (stem + '.json')).write_text(json.dumps({
    'scope':'Host private-store fixture; no production/native/independent review claim',
    'environment':platform.platform(), 'tools':tools, 'git_status':git.stdout,
    'manifest':manifest.name,
    'manifest_sha256':hashlib.sha256(manifest.read_bytes()).hexdigest(),
    'results':results}, indent=2) + '\n')
sys.exit(0 if all(r['status'] == 'pass' for r in results) else 1)
