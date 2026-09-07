#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Retain bounded offline coverage attempts; no provisioning or acceptance."""
import datetime
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import signal
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[3]
BASE = Path(__file__).resolve().parent
index = 1
while (BASE / f'attempt-{index:02d}').exists():
    index += 1
OUT = BASE / f'attempt-{index:02d}'
OUT.mkdir(mode=0o700)
results = []

def run(name, command, env=None, expected=0, marker=None):
    started = datetime.datetime.now(datetime.timezone.utc).isoformat()
    clock = time.monotonic()
    try:
        proc = subprocess.Popen(command, cwd=ROOT, env=env, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, start_new_session=True)
        try:
            stdout, stderr = proc.communicate(timeout=120)
            code = proc.returncode
            status = 'pass' if code == expected and (marker is None or marker in stdout + stderr) else 'fail'
        except subprocess.TimeoutExpired:
            os.killpg(proc.pid, signal.SIGKILL)
            stdout, stderr = proc.communicate()
            code, status = proc.returncode, 'timeout'
    except OSError as error:
        stdout, stderr, code, status = b'', str(error).encode(), None, 'infra-error'
    (OUT / (name + '.stdout')).write_bytes(stdout)
    (OUT / (name + '.stderr')).write_bytes(stderr)
    results.append(dict(name=name,command=command,started=started,seconds=time.monotonic()-clock,
                        status=status,exit_code=code,expected_exit=expected,
                        stdout_sha256=hashlib.sha256(stdout).hexdigest(),
                        stderr_sha256=hashlib.sha256(stderr).hexdigest()))
    print(name, status, flush=True)

paths = subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard','-z'],cwd=ROOT).split(b'\0')
inputs = []
for raw in sorted(set(filter(None, paths))):
    path = ROOT / raw.decode()
    if not path.is_relative_to(OUT):
        inputs.append(dict(path=raw.decode(),sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
(OUT/'inputs.json').write_text(json.dumps(inputs,indent=2)+'\n')
run('project', ['sh','tests/check.sh'])
run('coverage', [sys.executable,'tests/check_coverage.py'])
run('extended', [sys.executable,'tests/test_source_store_extended.py'],marker=b'Ran 3 tests')
run('tuf', ['work/tuf-venv/bin/python','tests/test_tuf_fixture.py'],marker=b'Ran 38 tests')
run('tuf-missing', [sys.executable,'-S','tests/test_tuf_fixture.py'],expected=1,marker=b'TUF-FIXTURE-UNAVAILABLE')
run('pip-check',['work/tuf-venv/bin/python','-m','pip','check'])
# AST/data checker negative controls execute no test/package code.
control = '''import copy,json,sys
sys.path.insert(0,'tests')
from check_coverage import validate
r=json.load(open('docs/test-coverage.json'))
validate(r)
for mode in ('missing','duplicate','path'):
 x=copy.deepcopy(r)
 if mode=='missing': x['requirements'][0]['tests'].pop()
 if mode=='duplicate': x['requirements'][1]['tests'].append(x['requirements'][0]['tests'][0])
 if mode=='path': x['requirements'][0]['contract']='missing-file'
 try: validate(x)
 except ValueError: print(mode,'rejected')
 else: raise SystemExit('negative control accepted')
'''
run('inventory-controls',[sys.executable,'-B','-c',control])
tool_names = [sys.executable,'/opt/homebrew/bin/python3.13','/bin/sh','/bin/dash','/bin/bash','/usr/bin/python3','shellcheck']
tools = []
for name in tool_names:
    path=shutil.which(name)
    tools.append(dict(name=name,path=path,sha256=hashlib.sha256(Path(path).read_bytes()).hexdigest() if path else None))
for python,shell in [(sys.executable,'/bin/sh'),('/opt/homebrew/bin/python3.13','/bin/sh'),(sys.executable,'/bin/dash'),(sys.executable,'/bin/bash')]:
    label=Path(python).name+'-'+Path(shell).name
    with tempfile.TemporaryDirectory(prefix='origins-matrix-') as temp:
        shim=Path(temp)
        (shim/'python3').symlink_to(python)
        (shim/'sh').symlink_to(shell)
        env=dict(os.environ,PATH=str(shim)+':/usr/bin:/bin',PYTHONDONTWRITEBYTECODE='1')
        run(label+'-version',[python,'--version'],env)
        run(label,[python,'tests/test_source_store.py'],env,marker=b'Ran 16 tests')
run('syntax',[sys.executable,'-c',"import ast,pathlib; [ast.parse(p.read_text()) for folder in ('tests','tools') for p in pathlib.Path(folder).glob('*.py')]; print('Python sources parsed')"])
run('diff',['git','diff','--check'])
record=dict(status='pass' if all(r['status']=='pass' for r in results) else 'fail',
            starting_head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT).decode().strip(),
            platform=platform.platform(),python=sys.version,tools=tools,checks=results,
            inputs_sha256=hashlib.sha256((OUT/'inputs.json').read_bytes()).hexdigest(),
            not_run=['Python 3.10–3.12 unavailable','Linux/native targets unavailable','No release performance/soak acceptance','Independent owner/reader review pending'])
(OUT/'validation.json').write_text(json.dumps(record,indent=2)+'\n')
print(OUT, record['status'])
sys.exit(0 if record['status']=='pass' else 1)
