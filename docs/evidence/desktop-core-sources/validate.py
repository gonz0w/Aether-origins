#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Retain documentation validation; never execute package or sibling code."""
import datetime
import hashlib
import gzip
import json
from pathlib import Path
import platform
import re
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
BASE = Path(__file__).resolve().parent
index = 1
while (BASE / f'validation-{index:02d}').exists():
    index += 1
OUT = BASE / f'validation-{index:02d}'
OUT.mkdir(mode=0o700)

def digest(data):
    return hashlib.sha256(data).hexdigest()

def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT)

head = git('rev-parse', 'HEAD').decode().strip()
references = json.loads((BASE / 'references.json').read_text())
for reference in references.values():
    compressed = (ROOT / reference['path']).read_bytes()
    assert digest(compressed) == reference['sha256'], reference['id']
    decoded = gzip.decompress(compressed)
    assert digest(decoded) == reference['content_sha256'], reference['id']
    assert len(decoded) == reference['bytes'], reference['id']
    if 'redaction' in reference:
        assert reference['original_content_sha256'] != reference['content_sha256']
        assert reference['redacted_lines']

packages = json.loads((ROOT / 'docs/research/desktop-poc.json').read_text())['packages']
roadmap = (ROOT / '.planning/ROADMAP.md').read_text()
rows = [line.split(' | ') for line in roadmap.splitlines() if line.startswith('| OR-08-P')]
assert len(rows) == len(packages) == 58
for i, (row, package) in enumerate(zip(rows, packages), 1):
    assert row[0] == f'| OR-08-P{i:02d}'
    assert row[1] == f"[{package['id']}]({package['upstream_home']})"
    assert row[3] == (package['reference_id'] or 'none; deferred research')
    assert row[2] and len(row[4]) > 20
assert len(re.findall(r'^\| OR-08-D\d{2} \|', roadmap, re.M)) == 12
protected = git('ls-tree', '-r', '--name-only', head, 'tools', 'tests', 'docs/vendor',
                'docs/standards.lock', 'docs/experience.lock', 'docs/distribution.lock',
                'docs/evidence', 'docs/research', 'docs/man',
                'docs/contracts/SOURCE-RECORDS.md').decode().splitlines()
for name in protected:
    # Subsequent validation may start after this evidence directory is committed.
    if name.startswith('docs/evidence/desktop-core-sources/'):
        continue
    assert (ROOT / name).read_bytes() == git('show', head + ':' + name), name
files = git('ls-files', '--cached', '--others', '--exclude-standard', '-z').split(b'\0')
inputs = []
for raw in sorted(set(filter(None, files))):
    name = raw.decode()
    if not (ROOT / name).is_relative_to(OUT):
        inputs.append({'path': name, 'sha256': digest((ROOT / name).read_bytes())})
(OUT / 'inputs.json').write_text(json.dumps(inputs, indent=2) + '\n')
(OUT / 'validation.json').write_text('{"status":"running"}\n')
commands = [['sh', 'tests/check.sh'],
            [sys.executable, 'docs/research/render-desktop-matrix.py', '--check'],
            ['git', 'diff', '--check']]
checks = []
for i, command in enumerate(commands):
    try:
        result = subprocess.run(command, cwd=ROOT, capture_output=True, timeout=120)
        code, stdout, stderr = result.returncode, result.stdout, result.stderr
        status = 'pass' if code == 0 else 'fail'
    except (OSError, subprocess.TimeoutExpired) as error:
        code, stdout, stderr = None, b'', str(error).encode()
        status = 'infra-error' if isinstance(error, OSError) else 'timeout'
    (OUT / f'check-{i}.stdout').write_bytes(stdout)
    (OUT / f'check-{i}.stderr').write_bytes(stderr)
    checks.append(dict(command=command, status=status, exit_code=code,
                       stdout=f'check-{i}.stdout', stderr=f'check-{i}.stderr',
                       stdout_sha256=digest(stdout), stderr_sha256=digest(stderr)))
    print(command, status, flush=True)
tools = []
for name, args in [('python3', ['--version']), ('git', ['--version']),
                   ('shellcheck', ['--version']), ('sh', [])]:
    path = shutil.which(name)
    tools.append(dict(name=name, path=path,
                      sha256=digest(Path(path).read_bytes()) if path else None,
                      version=subprocess.check_output([path, *args]).decode()
                      if path and args else None))
summary = dict(date=datetime.datetime.now(datetime.timezone.utc).isoformat(),
               status='pass' if all(c['status'] == 'pass' for c in checks) else 'fail',
               starting_head=head, platform=platform.platform(), tools=tools,
               input_manifest_sha256=digest((OUT / 'inputs.json').read_bytes()),
               package_story_mapping='58 of 58 exact upstream and donor IDs matched',
               shared_stories=12, protected_paths_checked=len(protected), checks=checks,
               references_checked=len(references),
               scope='Research text and existing host checks only; native tests NOT RUN')
(OUT / 'validation.json').write_text(json.dumps(summary, indent=2) + '\n')
print(OUT, summary['status'])
sys.exit(0 if summary['status'] == 'pass' else 1)
