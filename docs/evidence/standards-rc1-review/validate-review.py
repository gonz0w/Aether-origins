#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Non-mutating review checks; output is retained under this evidence directory."""
import ast
import hashlib
import json
from pathlib import Path
import platform
import re
import shutil
import subprocess
import sys
import datetime

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
START = 'b1a35c3'
source = json.loads((OUT / 'source-identities.json').read_text())
content = Path(source['private_review_root']) / 'content'
clauses = json.loads((OUT / 'clauses.json').read_text())['entries']
seen = set()
for row in clauses:
    if row['id'] in seen:
        raise SystemExit('Duplicate qualified clause')
    seen.add(row['id'])
    raw = (content / row['candidate_path']).read_bytes()
    if hashlib.sha256(raw).hexdigest() != row['candidate_file_sha256']:
        raise SystemExit('Candidate clause file drift')
    for name in row['implementation_paths'] + row['evidence']:
        if not (ROOT / name).is_file():
            raise SystemExit('Missing local reference: ' + name)
    for test in row['test_ids']:
        cls, method = test.split('.')
        path = ROOT / 'tests' / ('test_source_store.py' if cls == 'StoreTests' else 'test_tuf_fixture.py')
        tree = ast.parse(path.read_text())
        if not any(isinstance(c, ast.ClassDef) and c.name == cls and
                   any(isinstance(f, ast.FunctionDef) and f.name == method for f in c.body)
                   for c in tree.body):
            raise SystemExit('Missing test: ' + test)
expected = set()
for base, label in [('drafts/documentation-v0.1.0','documentation-v0.1.0'),
                    ('drafts/testing-v0.1.0','testing-v0.1.0'),
                    ('drafts/coding-v0.1.0','coding-v0.1.0'),
                    ('drafts/distribution-v0.2.0','distribution-v0.2.0'),
                    ('distribution/v0.1.0','distribution-v0.1.0')]:
    for path in (content / base).rglob('*.md'):
        if any(p in path.relative_to(content / base).parts for p in ('examples','templates')):
            continue
        for clause in re.findall(r'^(?:## |\| )?([A-Z]{1,4}-\d{2})(?:[. —|])',path.read_text(),re.M):
            expected.add(label + '/' + clause)
if seen != expected:
    raise SystemExit('Clause inventory differs: ' + repr(seen ^ expected))
# Compare all previously tracked pin/vendor bytes, not just the three pin labels.
names = subprocess.check_output(['git','ls-tree','-r','--name-only',START,'docs/vendor','docs/standards.lock','docs/experience.lock','docs/distribution.lock','docs/standards-review.json'],cwd=ROOT).decode().splitlines()
for name in names:
    old = subprocess.check_output(['git','show',START + ':' + name],cwd=ROOT)
    if (ROOT / name).read_bytes() != old:
        raise SystemExit('Pin/vendor drift: ' + name)
inputs = []
tracked = subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard','-z'],cwd=ROOT).split(b'\0')
for raw in sorted(set(filter(None, tracked))):
    name = raw.decode();path = ROOT / name
    if path.parent == OUT and (path.name == 'validation.json' or path.name.startswith('check-') or path.name == 'review-inputs.json'):
        continue
    inputs.append({'path':name,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
(OUT / 'review-inputs.json').write_text(json.dumps(inputs,indent=2)+'\n')
commands = [['sh','tests/check.sh'],['work/tuf-venv/bin/python','tests/test_tuf_fixture.py'],
            ['shellcheck','tests/check.sh','tools/source-store.sh','.githooks/pre-commit','.githooks/commit-msg'],
            ['git','diff','--check']]
results = []
for index, command in enumerate(commands):
    try:
        run = subprocess.run(command,cwd=ROOT,capture_output=True,text=True,timeout=300)
        output = run.stdout + run.stderr
        status = 'pass' if run.returncode == 0 else 'fail'
        code = run.returncode
    except (OSError, subprocess.TimeoutExpired) as error:
        output = str(error); code = None
        status = 'infra-error' if isinstance(error,OSError) else 'timeout'
    name = 'check-' + str(index) + '.txt'
    (OUT / name).write_text(output)
    results.append({'command':command,'status':status,'exit_code':code,'log':name,'sha256':hashlib.sha256((OUT/name).read_bytes()).hexdigest()})
    print(' '.join(command) + ': ' + status, flush=True)
    if status != 'pass': print(output)
# Syntax inspection without changing tracked implementation or emitting bytecode.
for directory in ('tests','tools'):
    for path in (ROOT / directory).glob('*.py'):
        ast.parse(path.read_text(),filename=str(path))
tools=[]
for name,args in [('python3',['--version']),('shellcheck',['--version']),('git',['--version']),('sh',[])]:
    path=shutil.which(name)
    tools.append({'name':name,'path':path,'sha256':hashlib.sha256(Path(path).read_bytes()).hexdigest() if path else None,
                  'version':subprocess.run([path,*args],capture_output=True,text=True).stdout if path and args else None})
(OUT/'validation.json').write_text(json.dumps({'date':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'status':'pass' if all(r['status']=='pass' for r in results) else 'incomplete',
 'scope':'ADP-07 documentation review only; no adoption, native or independent acceptance',
 'starting_head':subprocess.check_output(['git','rev-parse',START],cwd=ROOT).decode().strip(),
 'platform':platform.platform(),'python':sys.version,'tools':tools,
 'input_manifest':'review-inputs.json','manifest_sha256':hashlib.sha256((OUT/'review-inputs.json').read_bytes()).hexdigest(),
 'clauses_checked':len(seen),'pin_vendor_files_unchanged':len(names),
 'candidate_check':{'command':'python3 -B <private-copy>/tools/check-candidate.py --run','exit_code':0,'log':'candidate-check.txt','sha256':hashlib.sha256((OUT/'candidate-check.txt').read_bytes()).hexdigest()},
 'checks':results,'syntax':'All current tests/tools Python files parsed',
 'not_run':['Origins manual/diagram render: none exist; coverage remains missing/conditional',
 'Strict all-language candidate release qualification: not an origins adoption claim',
 'Native/post-R1 implementation workloads: no affected implementation',
 'Independent technical/reader and publication approval: pending']},indent=2)+'\n')
if any(r['status']!='pass' for r in results): sys.exit(1)
