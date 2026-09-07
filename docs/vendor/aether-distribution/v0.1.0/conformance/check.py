#!/usr/bin/env python3
"""Verify immutable release and run independent offline format/policy examples."""
from pathlib import Path
import copy
import hashlib
import importlib.util
import json
import re
import sys

root = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
manifest = root / 'SHA256SUMS'
if manifest.exists():
    seen = set()
    for row in manifest.read_text().splitlines():
        digest, name = row.split('  ', 1)
        p = Path(name)
        if p.is_absolute() or '..' in p.parts or name in seen or not re.fullmatch('[0-9a-f]{64}', digest):
            raise SystemExit('invalid manifest')
        seen.add(name)
        if hashlib.sha256((root / p).read_bytes()).hexdigest() != digest:
            raise SystemExit('release mismatch: ' + name)
    inventory = list(root.rglob('*'))
    if any(p.is_symlink() for p in inventory) or seen != {p.relative_to(root).as_posix() for p in inventory if p.is_file() and p != manifest}:
        raise SystemExit('release inventory mismatch')
else:
    raise SystemExit('missing release manifest')

spec = importlib.util.spec_from_file_location('policy', root / 'examples/policy.py')
policy = importlib.util.module_from_spec(spec)
spec.loader.exec_module(policy)
base = json.loads((root / 'examples/service.json').read_text())
passed = 0

def reject(call):
    global passed
    try:
        call()
    except (ValueError, TypeError, UnicodeError, RecursionError):
        passed += 1
        return
    raise SystemExit('expected rejection')


def parse(obj):
    return policy.descriptor(json.dumps(obj).encode())

valid = parse(base)
policy.graph([valid]); passed += 1
for key, value in [('schema', 'unknown'), ('id', '../escape'), ('executable_sha256', 'bad'), ('argv', []), ('environment', {'BAD-NAME': 'x'}), ('kind', 'daemon'), ('requires', {'missing': 'ready'}), ('after', ['demo']), ('authority_requests', ['x', 'x']), ('restart', {'mode': 'never', 'retries': 1, 'delay_ms': 0})]:
    obj = copy.deepcopy(base); obj[key] = value
    reject(lambda: parse(obj))
obj = copy.deepcopy(base); obj['unknown'] = 1
reject(lambda: parse(obj))
reject(lambda: policy.descriptor(b'{"id":1,"id":2}'))
reject(lambda: policy.descriptor(b' ' * 65537))
reject(lambda: policy.descriptor(b'\xff'))
obj = copy.deepcopy(base); obj['argv'] = ['demo', '$(touch SHOULD-NOT-EXIST)']
assert parse(obj)['argv'][1] == '$(touch SHOULD-NOT-EXIST)'; passed += 1
reject(lambda: policy.graph([valid, valid]))
obj = copy.deepcopy(base); obj['after'] = ['missing']
reject(lambda: policy.graph([parse(obj)]))
a = copy.deepcopy(base); a['after'] = ['other']
b = copy.deepcopy(base); b['id'] = 'other'; b['after'] = ['demo']
reject(lambda: policy.graph([parse(a), parse(b)]))
a = copy.deepcopy(base); a['requires'] = {'other': 'notified-ready'}
b = copy.deepcopy(base); b['id'] = 'other'
reject(lambda: policy.graph([parse(a), parse(b)]))
evidence = dict.fromkeys(['integrity','authenticity','freshness','target','authority'], True)
assert policy.eligibility(evidence) == {'eligible': True, 'failed': []}; passed += 1
for key in evidence:
    bad = evidence.copy(); bad[key] = False
    assert policy.eligibility(bad) == {'eligible': False, 'failed': [key]}; passed += 1
bad = evidence.copy(); bad['authenticity'] = 'tool-unavailable'
reject(lambda: policy.eligibility(bad))
assert policy.summarize(list(range(1, 21))) == {'count':20, 'median':10.5, 'p95':19, 'max':20, 'exploratory':False}; passed += 1
reject(lambda: policy.summarize([]))
reject(lambda: policy.summarize([float('nan')]))
for path in root.glob('*.md'):
    for link in re.findall(r'\[[^\]]*\]\(([^\s)]+)\)', path.read_text()):
        if '://' not in link and not (path.parent / link.split('#')[0]).is_file():
            raise SystemExit('broken document link: ' + link)
print(f'{passed} offline descriptor/graph/trust/measurement cases pass; no native runtime or cryptographic enforcement claim')
