#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Retained local candidate round-trip; never executes package code."""
import hashlib
import json
import platform
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
N = 1
while (OUT / ('attempt-%02d.json' % N)).exists():
    N += 1
stem = 'attempt-%02d' % N
sources = [
    '../Aether-userland/docs/research/PACKAGES.md',
    '../Aether-userland/docs/research/BASE-PROGRAMS.md',
    '../Aether-userland/experiments/dash-reference/source.lock.json',
    '../Aether-userland/experiments/dash-reference/README.md',
    '../Aether-userland/experiments/dash-reference/build.py',
    '../pkg-mgr/docs/BUILD-FIXTURE.md',
    '../pkg-mgr/docs/ARCHITECTURE.md',
    '../pkg-mgr/docs/DISTRIBUTION.md',
    '../Aether-standards/docs/CATALOG.md',
]
records = []
for name in sources:
    path = ROOT / name
    records.append({'path': name, 'sha256': hashlib.sha256(path.read_bytes()).hexdigest()})
for path in sorted(ROOT.rglob('*')):
    relative = path.relative_to(ROOT)
    if any(p in relative.parts for p in ('.git', '__pycache__', 'work')):
        continue
    if path.is_file() and not (path.parent == OUT and path.name.startswith('attempt-')):
        records.append({'path': str(relative), 'sha256': hashlib.sha256(path.read_bytes()).hexdigest()})
(OUT / (stem + '-inputs.json')).write_text(json.dumps(records, indent=2) + '\n')
lock = json.loads((ROOT / sources[2]).read_text())
archive = ROOT.parent / 'Aether-userland' / lock['archive']
original = archive.read_bytes()
digest = hashlib.sha256(original).hexdigest()
if digest != lock['sha256'] or len(original) > 16777216:
    raise SystemExit('Candidate input mismatch or unsupported fixture size')
work = Path(tempfile.mkdtemp(prefix='origins-dash-')).resolve()
local = work / 'candidate.tar.gz'
local.write_bytes(original)
store = work / 'store'
results = []

def run(args, expected=0, reason=None, payload=None):
    result = subprocess.run(args, cwd=ROOT, capture_output=True, timeout=300)
    index = len(results)
    (OUT / (stem + '-%02d.stdout' % index)).write_bytes(
        result.stdout if payload is None else b'Raw archive output retained in private root.\n')
    (OUT / (stem + '-%02d.stderr' % index)).write_bytes(result.stderr)
    ok = result.returncode == expected
    if reason:
        ok = ok and reason.encode() in result.stderr and not result.stdout
    if payload is not None:
        (work / 'roundtrip.tar.gz').write_bytes(result.stdout)
        ok = ok and result.stdout == payload
    results.append({'command':args, 'expected_exit':expected, 'exit_code':result.returncode,
                    'expected_reason':reason, 'status':'pass' if ok else 'fail',
                    'stdout_sha256':hashlib.sha256(result.stdout).hexdigest(),
                    'stderr_sha256':hashlib.sha256(result.stderr).hexdigest()})
    if not ok:
        raise RuntimeError('Failed command; see retained attempt logs')

cli = ['sh', 'tools/source-store.sh']
try:
    run(cli + ['init', str(store)])
    run(cli + ['put', str(store), digest, str(len(original)), str(local)])
    run(cli + ['get', str(store), digest, str(len(original))], payload=original)
    damaged = work / 'changed.tar.gz'
    damaged.write_bytes(bytes([original[0] ^ 1]) + original[1:])
    run(cli + ['put', str(store), digest, str(len(original)), str(damaged)],
        expected=2, reason='ORIGINS-IDENTITY-MISMATCH:')
    run(cli + ['put', str(store), digest, str(len(original) + 1), str(local)],
        expected=2, reason='ORIGINS-IDENTITY-MISMATCH:')
    run(cli + ['verify', str(store), digest, str(len(original))])
    if (store / 'objects' / digest).read_bytes() != original:
        raise RuntimeError('Prior object bytes changed')
    run(['sh', 'tests/check.sh'])
finally:
    tools = []
    for name in ('python3', 'sh', 'shellcheck'):
        path = shutil.which(name)
        tools.append({'name':name, 'path':path,
                      'sha256':hashlib.sha256(Path(path).read_bytes()).hexdigest() if path else None})
    (OUT / (stem + '.json')).write_text(json.dumps({
        'scope':'Candidate bytes only; not base admission, authentication or consumer acceptance',
        'platform':platform.platform(), 'python':sys.version, 'tools':tools,
        'source_path':str(archive), 'sha256':digest, 'size':len(original),
        'private_root':str(work), 'source_trust':lock['trust'],
        'input_manifest':stem + '-inputs.json', 'results':results}, indent=2) + '\n')
print('Candidate round-trip and two semantic rejections passed; retained root:', work)
