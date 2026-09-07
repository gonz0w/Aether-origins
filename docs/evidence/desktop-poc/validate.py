#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Validate research references and normal repository checks, never package code."""
import ast
import datetime
import gzip
import hashlib
import json
from pathlib import Path
import platform
import shutil
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[3]
BASE=Path(__file__).resolve().parent
index=1
while (BASE/f'validation-{index:02d}').exists(): index+=1
OUT=BASE/f'validation-{index:02d}';OUT.mkdir(mode=0o700)
refs=json.loads((BASE/'references.json').read_text())
for ref in refs.values():
    data=(ROOT/ref['path']).read_bytes()
    assert hashlib.sha256(data).hexdigest()==ref['sha256'],ref['id']
    if 'content_sha256' in ref:
        assert hashlib.sha256(gzip.decompress(data)).hexdigest()==ref['content_sha256']
# Verify donor snapshot mismatches are not silently converted to a selected release.
record=json.loads((ROOT/'docs/research/desktop-poc.json').read_text())
assert len(record['packages'])==58 and len(record['gates'])==16
assert record['builds_authorized'] is False
assert all(p['selected_version'] is None and not p['admitted'] and not p['build_ready'] for p in record['packages'])
head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT).decode().strip()
protected=subprocess.check_output(['git','ls-tree','-r','--name-only',head,'tools','tests','docs/vendor','docs/standards.lock','docs/experience.lock','docs/distribution.lock','docs/evidence','docs/man'],cwd=ROOT).decode().splitlines()
for name in protected:
    assert (ROOT/name).read_bytes()==subprocess.check_output(['git','show',head+':'+name],cwd=ROOT),name
files=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard','-z'],cwd=ROOT).split(b'\0')
inputs=[]
for raw in sorted(set(filter(None,files))):
    name=raw.decode();path=ROOT/name
    if not path.is_relative_to(OUT): inputs.append(dict(path=name,sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
(OUT/'inputs.json').write_text(json.dumps(inputs,indent=2)+'\n')
commands=[[sys.executable,'docs/research/render-desktop-matrix.py','--check'],['sh','tests/check.sh'],['git','diff','--check']]
checks=[]
for i,command in enumerate(commands):
    try:
        result=subprocess.run(command,cwd=ROOT,capture_output=True,timeout=120)
        code=result.returncode;out=result.stdout;err=result.stderr
        status='pass' if code==0 else 'fail'
    except (OSError,subprocess.TimeoutExpired) as error:
        code=None;out=b'';err=str(error).encode();status='infra-error' if isinstance(error,OSError) else 'timeout'
    (OUT/f'check-{i}.stdout').write_bytes(out);(OUT/f'check-{i}.stderr').write_bytes(err)
    checks.append(dict(command=command,status=status,exit_code=code,stdout=f'check-{i}.stdout',stderr=f'check-{i}.stderr',stdout_sha256=hashlib.sha256(out).hexdigest(),stderr_sha256=hashlib.sha256(err).hexdigest()))
    print(command,status,flush=True)
for path in (ROOT/'docs/research').glob('*.py'): ast.parse(path.read_text())
tools=[]
for name,args in [('python3',['--version']),('git',['--version']),('shellcheck',['--version']),('sh',[])]:
    path=shutil.which(name)
    tools.append(dict(name=name,path=path,sha256=hashlib.sha256(Path(path).read_bytes()).hexdigest() if path else None,version=subprocess.check_output([path,*args]).decode() if path and args else None))
summary=dict(date=datetime.datetime.now(datetime.timezone.utc).isoformat(),status='pass' if all(c['status']=='pass' for c in checks) else 'fail',starting_head=head,platform=platform.platform(),tools=tools,input_manifest_sha256=hashlib.sha256((OUT/'inputs.json').read_bytes()).hexdigest(),reference_count=len(refs),protected_files_unchanged=len(protected),checks=checks,scope='research only; no package build/configure/install, no runtime admission, no NVIDIA readiness or independent acceptance',native_tests='NOT RUN; user GPU gate and owner prerequisites remain pending')
(OUT/'validation.json').write_text(json.dumps(summary,indent=2)+'\n')
print(OUT,summary['status'])
sys.exit(0 if summary['status']=='pass' else 1)
