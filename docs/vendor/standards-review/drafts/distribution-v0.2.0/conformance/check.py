#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Validate draft fixtures/templates and counterexamples without sibling access."""
import copy
import json
import re
from pathlib import Path
import sys
sys.dont_write_bytecode = True
from rules import observation, record

ROOT = Path(__file__).resolve().parents[3]
DRAFT = Path(__file__).resolve().parents[1]


def read(path):
    def pairs(items):
        out = {}
        for k, v in items:
            if k in out:
                raise ValueError('duplicate JSON key')
            out[k] = v
        return out
    return json.loads(path.read_text(), object_pairs_hook=pairs)


def reject(call):
    try:
        call()
    except ValueError:
        return
    raise RuntimeError('contradictory record accepted')


cases = read(DRAFT / 'examples/cases.json')
if not isinstance(cases, list) or not cases or len({c['name'] for c in cases}) != len(cases):
    raise RuntimeError('empty/duplicate cases')
clauses = set(re.findall(r'\b(?:CT|MR)-\d{2}\b', (DRAFT / 'CONSOLE-TTY.md').read_text() + (DRAFT / 'MEMORY-REVIEW.md').read_text()))
for case in cases:
    if case['clause'] not in clauses:
        raise RuntimeError('unknown case clause')
    if set(case) != {'name', 'clause', 'valid', 'observation'} or type(case['valid']) is not bool:
        raise RuntimeError('case shape')
    if case['valid']:
        observation(case['observation'])
    else:
        reject(lambda: observation(case['observation']))
if not any(not c['valid'] for c in cases):
    raise RuntimeError('no rejection controls')
base = read(DRAFT / 'examples/compatibility.json')
record(base)
checks = 1
for template in sorted((ROOT / 'templates').glob('*.json')):
    obj = read(template)
    record(obj)
    checks += 1
    bad = copy.deepcopy(obj)
    if 'status' in bad:
        bad['status'] = 'accepted' if 'reviews' in bad else 'complete'
        reject(lambda: record(bad)); checks += 1
for key, value in [('evidence', []), ('verification', 'target-faked'), ('limits', [])]:
    bad = copy.deepcopy(base); bad['interfaces'][0][key] = value
    reject(lambda: record(bad)); checks += 1
bad = copy.deepcopy(base); bad['interfaces'][0].update(behavior='proposed', verification='target-tested')
reject(lambda: record(bad)); checks += 1
bad = copy.deepcopy(base); bad['interfaces'].append(copy.deepcopy(bad['interfaces'][0]))
reject(lambda: record(bad)); checks += 1
bad = read(ROOT / 'templates/adoption.json')
bad['to_release'] = {'path': 'drafts/distribution-v0.2.0', 'manifest_sha256': '0' * 64}
reject(lambda: record(bad)); checks += 1
# Entirely synthetic in-memory evidence tests; not a review/runtime record.
proof = dict(schema='aether-evidence-draft-v1', status='complete', scope='model', subject='synthetic', sources=[dict(path='fixture', sha256='0'*64)], artifacts=[dict(path='result', sha256='1'*64)], environment={'runner':'synthetic'}, exclusions=['No target execution.'], cases=[dict(id='positive', expectation='pass', execution='passed', command=['example'], oracle='accepted', observed='accepted'), dict(id='negative', expectation='reject', execution='passed', command=['example'], oracle='denied-before-mutation', observed='denied-before-mutation')])
record(proof); checks += 1
for execution, observed in [('not-run', 'denied-before-mutation'), ('infrastructure-failed', 'denied-before-mutation'), ('passed', 'nonzero-exit-only')]:
    bad = copy.deepcopy(proof); bad['cases'][1].update(execution=execution, observed=observed)
    reject(lambda: record(bad)); checks += 1
print(f'{len(cases)} synthetic observation cases and {checks} record/template checks pass; no runtime or reviewer verification')
