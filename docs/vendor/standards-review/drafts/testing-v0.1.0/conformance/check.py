#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Exercise synthetic release gate decisions, never real product readiness."""
from copy import deepcopy
from datetime import date
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from evaluate import evaluate, load, validate_plan

ROOT = Path(__file__).resolve().parents[1]
TODAY = date(2026, 9, 5)
CANDIDATE = '1' * 64


def main():
    plan, pin = load(ROOT / 'examples/synthetic-plan.json')
    report, _ = load(ROOT / 'examples/synthetic-complete.json')
    blocked, _ = load(ROOT / 'examples/synthetic-blocked.json')
    template, _ = load(ROOT / 'templates/plan.json')
    validate_plan(template)
    count = 0

    def check(name, observation=report, policy=plan, when=TODAY, expected='blocked', malformed=False):
        nonlocal count
        try:
            result = evaluate(policy, pin, observation, when, CANDIDATE)
        except ValueError:
            if not malformed:
                raise AssertionError(name + ': unexpected malformed record')
        else:
            assert not malformed, name + ': malformed record accepted'
            assert result['state'] == expected, (name, result)
            assert result['publication_authorized'] is False, name + ': publication authorized'
            assert result['required_cases'] == 20, name + ': required coverage changed'
            if expected == 'blocked':
                assert result['blockers'], name + ': missing blocker explanation'
        count += 1

    check('complete synthetic evidence', expected='evidence-complete')
    check('saved infrastructure failure', blocked)
    check('inclusive freshness boundary', when=date(2026, 9, 12), expected='evidence-complete')
    check('stale evidence', when=date(2026, 9, 13))
    check('future evidence', when=date(2026, 9, 4))
    policy = deepcopy(plan)
    policy['review'] = {'status': 'pending', 'reviewer': None, 'evidence_sha256': None}
    check('pending review', policy=policy)
    policy['review']['status'] = 'changes-requested'
    check('changes requested', policy=policy)

    for field, value in [('plan_sha256', '2' * 64), ('target', 'different-target'),
                         ('profile', 'different-profile'), ('purpose', 'candidate')]:
        data = deepcopy(report)
        data[field] = value
        check('mismatched ' + field, data)
    data = deepcopy(report)
    data['candidate_sha256'] = '2' * 64
    for result in data['results']:
        result['attempts'][0]['candidate_sha256'] = '2' * 64
    check('whole report rewritten to a different image', data)
    data = deepcopy(report)
    data['results'].pop()
    check('missing required case', data)
    data = deepcopy(report)
    data['results'] = []
    check('zero discovered cases', data)
    data = deepcopy(report)
    data['results'][0]['attempts'] = []
    check('zero attempts', data)

    for status in ('fail', 'skipped', 'not-run', 'timeout', 'infra-error', 'unknown'):
        data = deepcopy(report)
        data['results'][0]['attempts'][0]['status'] = status
        check('required status ' + status, data)
    for field, value in [('layer', 'host'), ('candidate_sha256', '3' * 64),
                         ('evidence_sha256', None), ('cleanup', 'fail'), ('cleanup', 'unknown'),
                         ('observed', 'generic-nonzero-exit'), ('observed', None)]:
        data = deepcopy(report)
        # RG-03-negative is a target-only, semantic rejection case.
        data['results'][5]['attempts'][0][field] = value
        check('negative oracle boundary ' + field + '=' + str(value), data)
    data = deepcopy(report)
    first = data['results'][0]['attempts'][0]
    data['results'][0]['attempts'].append(deepcopy(first))
    first.update(status='timeout', observed='watchdog expired')
    check('retry cannot erase timeout', data)
    data = deepcopy(report)
    first = data['results'][0]['attempts'][0]
    previous = deepcopy(first)
    previous['date'] = '2026-09-04'
    data['results'][0]['attempts'].append(previous)
    check('attempt date ordering', data)

    data = deepcopy(report)
    case_id = 'RG-07-positive'
    data['results'][12]['attempts'][0].update(status='fail', observed='synthetic workload failed')
    exception = {'case_id': case_id, 'reason': 'Synthetic exception demonstration',
                 'risk': 'Fictional noncritical limitation', 'reviewer': 'Synthetic reviewer',
                 'issue': 'SYNTHETIC-1', 'compensating_control': 'Fictional alternative evidence',
                 'evidence_sha256': '4' * 64, 'expires': '2026-09-05'}
    data['exceptions'] = [exception]
    check('scoped noncritical exception on expiry date', data, expected='evidence-complete-with-exceptions')
    for field, value in [('expires', '2026-09-04'), ('case_id', 'RG-01-positive')]:
        mutant = deepcopy(data)
        mutant['exceptions'][0][field] = value
        check('forbidden exception ' + field, mutant)
    for field, value in [('candidate_sha256', '8' * 64), ('cleanup', 'fail'),
                         ('cleanup', 'unknown'), ('evidence_sha256', None),
                         ('date', '2026-08-01'), ('layer', 'host')]:
        mutant = deepcopy(data)
        mutant['results'][12]['attempts'][0][field] = value
        check('exception cannot waive ' + field + '=' + str(value), mutant)
    mutant = deepcopy(data)
    mutant['results'][12]['attempts'] = []
    check('exception cannot waive zero attempts', mutant)
    mutant = deepcopy(data)
    mutant['results'][12]['attempts'][0].update(status='pass', observed='wrong result')
    check('exception cannot waive wrong pass oracle', mutant)
    mutant = deepcopy(report)
    mutant['exceptions'] = [exception]
    check('unnecessary exception', mutant)
    mutant = deepcopy(report)
    mutant['results'][0]['attempts'][0].update(status='fail', observed='critical invariant violated')
    critical_exception = deepcopy(exception)
    critical_exception['case_id'] = 'RG-01-positive'
    mutant['exceptions'] = [critical_exception]
    check('critical failure cannot use an otherwise valid exception', mutant)

    malformed = []
    for field, value in [('status', 'PASS'), ('date', '2026-02-30'),
                         ('evidence_sha256', 'not-a-digest'), ('layer', []), ('cleanup', True)]:
        mutant = deepcopy(report)
        mutant['results'][0]['attempts'][0][field] = value
        malformed.append(('malformed attempt ' + field, mutant, plan))
    mutant = deepcopy(report)
    mutant['results'].append(deepcopy(mutant['results'][0]))
    malformed.append(('duplicate result', mutant, plan))
    mutant = deepcopy(report)
    mutant['results'][0]['case_id'] = 'unplanned-case'
    malformed.append(('unplanned result', mutant, plan))
    mutant = deepcopy(report)
    mutant['publication_authorized'] = True
    malformed.append(('injected approval field', mutant, plan))
    mutant = deepcopy(data)
    mutant['exceptions'].append(deepcopy(exception))
    malformed.append(('duplicate exception', mutant, plan))
    mutant = deepcopy(data)
    mutant['exceptions'][0]['reviewer'] = ''
    malformed.append(('missing exception reviewer', mutant, plan))
    for name, mutate in [
        ('missing gate', lambda p: p['gates'].pop()),
        ('empty gate', lambda p: p['gates'][0].update(cases=[])),
        ('duplicate gate', lambda p: p['gates'].__setitem__(1, deepcopy(p['gates'][0]))),
        ('duplicate case', lambda p: p['gates'][0]['cases'].append(deepcopy(p['gates'][0]['cases'][0]))),
        ('waivable critical gate', lambda p: p['gates'][0]['cases'][0].update(critical=False)),
        ('missing target requirement', lambda p: [c.update(accepted_layers=['host']) for c in p['gates'][2]['cases']]),
        ('boolean age', lambda p: p.update(max_age_days=True)),
        ('accepted reviewer missing', lambda p: p['review'].update(reviewer=None)),
        ('unknown plan field', lambda p: p.update(allow_all=True)),
    ]:
        policy = deepcopy(plan)
        mutate(policy)
        malformed.append((name, report, policy))
    for name, observation, policy in malformed:
        check(name, observation, policy, malformed=True)

    with tempfile.TemporaryDirectory(prefix='aether-test-gates-') as directory:
        path = Path(directory) / 'invalid.json'
        for raw in (b'{"x":1,"x":2}', b'{"x":NaN}', b'\xff', b' ' * (4 * 1024 * 1024 + 1)):
            path.write_bytes(raw)
            try:
                load(path)
            except ValueError:
                count += 1
            else:
                raise AssertionError('invalid JSON accepted')
        base = [sys.executable, '-B', str(ROOT / 'conformance/evaluate.py'), '--plan',
                str(ROOT / 'examples/synthetic-plan.json'), '--candidate-sha256', CANDIDATE,
                '--as-of', TODAY.isoformat(), '--report']
        for name, code, state in [('synthetic-complete.json', 0, 'evidence-complete'),
                                  ('synthetic-blocked.json', 1, 'blocked')]:
            result = subprocess.run(base + [str(ROOT / 'examples' / name)], capture_output=True,
                                    text=True, timeout=10, env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'))
            assert result.returncode == code and not result.stderr, result
            output = json.loads(result.stdout)
            assert output['state'] == state and output['publication_authorized'] is False
            count += 1
        path.write_text('{"broken":true}\n')
        result = subprocess.run(base + [str(path)], capture_output=True, text=True, timeout=10)
        assert result.returncode == 64 and not result.stdout and result.stderr.startswith('INVALID:')
        count += 1
        result = subprocess.run([sys.executable, '-B', str(ROOT / 'conformance/evaluate.py')],
                                capture_output=True, text=True, timeout=10)
        assert result.returncode == 64 and not result.stdout and result.stderr
        count += 1
    print(f'PASS: {count} synthetic testing/release policy checks; 10 gates and 20 illustrative cases')
    print('PASS: pending plan template; no runtime execution, reviewer authentication or publication approval')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, AssertionError, subprocess.TimeoutExpired) as error:
        sys.exit('FAIL: ' + str(error))
