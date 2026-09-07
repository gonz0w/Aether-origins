#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Validate one target/profile gate summary; never authorize publication."""
import argparse
from datetime import date, datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import sys

GATES = tuple(f'RG-{i:02}' for i in range(1, 11))
CRITICAL_GATES = {'RG-01', 'RG-03', 'RG-05', 'RG-06'}
TARGET_GATES = {'RG-03', 'RG-04', 'RG-05', 'RG-06'}
TARGET_LAYERS = {'target-vm', 'target-hardware'}
LAYERS = {'model', 'host', 'manual'} | TARGET_LAYERS
STATUSES = {'pass', 'fail', 'skipped', 'not-run', 'timeout', 'infra-error', 'unknown'}
FAMILIES = {'unit-property', 'contract-integration', 'system-workflow', 'static-build',
            'memory', 'fuzz', 'security', 'fault-recovery', 'concurrency', 'stress-soak',
            'compatibility', 'performance', 'hardware', 'usability-accessibility',
            'documentation-package'}


def need(ok, message):
    if not ok:
        raise ValueError(message)


def text(value):
    return isinstance(value, str) and bool(value.strip())


def shape(obj, keys, name):
    need(isinstance(obj, dict) and set(obj) == set(keys.split()), name + ': fields')


def digest(value):
    return isinstance(value, str) and re.fullmatch('[0-9a-f]{64}', value) is not None


def day(value):
    need(isinstance(value, str) and re.fullmatch(r'\d{4}-\d{2}-\d{2}', value), 'date format')
    return date.fromisoformat(value)


def enum(value, choices, name):
    need(isinstance(value, str) and value in choices, name)


def unique_pairs(pairs):
    obj = {}
    for key, value in pairs:
        need(key not in obj, 'duplicate JSON key: ' + key)
        obj[key] = value
    return obj


def reject_constant(value):
    raise ValueError('nonstandard JSON constant: ' + value)


def load(path):
    with Path(path).open('rb') as stream:
        raw = stream.read(4 * 1024 * 1024 + 1)
    need(len(raw) <= 4 * 1024 * 1024, 'record exceeds 4 MiB')
    obj = json.loads(raw.decode('utf-8'), object_pairs_hook=unique_pairs,
                     parse_constant=reject_constant)
    return obj, hashlib.sha256(raw).hexdigest()


def validate_plan(plan):
    shape(plan, 'schema purpose owner target profile review max_age_days gates', 'plan')
    need(plan['schema'] == 'aether-test-plan-v1', 'plan schema')
    enum(plan['purpose'], {'synthetic', 'candidate'}, 'plan purpose')
    need(all(text(plan[k]) for k in ('owner', 'target', 'profile')), 'plan identity')
    need(type(plan['max_age_days']) is int and plan['max_age_days'] >= 0, 'evidence age')
    review = plan['review']
    shape(review, 'status reviewer evidence_sha256', 'plan review')
    enum(review['status'], {'pending', 'accepted', 'changes-requested'}, 'review status')
    need(review['reviewer'] is None or text(review['reviewer']), 'reviewer')
    need(review['evidence_sha256'] is None or digest(review['evidence_sha256']), 'review digest')
    if review['status'] == 'accepted':
        need(text(review['reviewer']) and digest(review['evidence_sha256']), 'accepted plan review incomplete')
    need(isinstance(plan['gates'], list) and len(plan['gates']) == len(GATES), 'all ten gates required')
    seen_gates, cases = set(), {}
    for gate in plan['gates']:
        shape(gate, 'id cases', 'gate')
        enum(gate['id'], set(GATES), 'gate id')
        need(gate['id'] not in seen_gates, 'duplicate gate')
        seen_gates.add(gate['id'])
        need(isinstance(gate['cases'], list) and gate['cases'], 'empty gate')
        target_case = False
        for case in gate['cases']:
            shape(case, 'id requirement family accepted_layers expected critical', 'case')
            need(all(text(case[k]) for k in ('id', 'requirement', 'expected')), 'case identity/oracle')
            need(case['id'] not in cases, 'duplicate case id')
            enum(case['family'], FAMILIES, 'case family')
            need(type(case['critical']) is bool, 'critical must be boolean')
            need(isinstance(case['accepted_layers'], list) and case['accepted_layers'], 'case layers')
            for layer in case['accepted_layers']:
                enum(layer, LAYERS, 'case layer')
            need(len(set(case['accepted_layers'])) == len(case['accepted_layers']), 'duplicate layer')
            target_case |= set(case['accepted_layers']).issubset(TARGET_LAYERS)
            if gate['id'] in CRITICAL_GATES:
                need(case['critical'], 'critical gate case cannot be waivable')
            cases[case['id']] = (gate['id'], case)
        if gate['id'] in TARGET_GATES:
            need(target_case, 'gate needs a target-only case: ' + gate['id'])
    return cases


def evaluate(plan, plan_sha256, report, as_of, candidate_sha256):
    """as_of is an explicit UTC evaluation date, supplied by the trusted caller."""
    cases = validate_plan(plan)
    need(digest(plan_sha256) and digest(candidate_sha256), 'trusted identity digests')
    need(type(as_of) is date, 'evaluation date type')
    shape(report, 'schema purpose candidate_sha256 plan_sha256 target profile results exceptions', 'report')
    need(report['schema'] == 'aether-release-gate-report-v1', 'report schema')
    enum(report['purpose'], {'synthetic', 'candidate'}, 'report purpose')
    need(digest(report['candidate_sha256']) and digest(report['plan_sha256']), 'report digests')
    need(text(report['target']) and text(report['profile']), 'report identity')
    need(isinstance(report['results'], list) and isinstance(report['exceptions'], list), 'report lists')
    blockers, waived = [], []
    if report['candidate_sha256'] != candidate_sha256:
        blockers.append('candidate differs from independently supplied identity')
    if plan['review']['status'] != 'accepted':
        blockers.append('plan review not accepted')
    if report['plan_sha256'] != plan_sha256:
        blockers.append('plan digest mismatch')
    for key in ('purpose', 'target', 'profile'):
        if report[key] != plan[key]:
            blockers.append(key + ' mismatch')
    results = {}
    for result in report['results']:
        shape(result, 'case_id attempts', 'result')
        need(text(result['case_id']) and result['case_id'] in cases, 'unknown result case')
        need(result['case_id'] not in results, 'duplicate result case')
        need(isinstance(result['attempts'], list), 'attempts list')
        for attempt in result['attempts']:
            shape(attempt, 'status layer candidate_sha256 evidence_sha256 observed date cleanup', 'attempt')
            enum(attempt['status'], STATUSES, 'attempt status')
            enum(attempt['layer'], LAYERS, 'attempt layer')
            enum(attempt['cleanup'], {'pass', 'fail', 'unknown'}, 'cleanup status')
            need(digest(attempt['candidate_sha256']), 'attempt candidate digest')
            need(attempt['evidence_sha256'] is None or digest(attempt['evidence_sha256']), 'attempt evidence digest')
            need(attempt['observed'] is None or text(attempt['observed']), 'observed value')
            day(attempt['date'])
        results[result['case_id']] = result['attempts']
    exceptions = {}
    for exception in report['exceptions']:
        shape(exception, 'case_id reason risk reviewer issue compensating_control evidence_sha256 expires', 'exception')
        need(text(exception['case_id']) and exception['case_id'] in cases, 'unknown exception case')
        need(exception['case_id'] not in exceptions, 'duplicate exception')
        need(all(text(exception[k]) for k in ('reason', 'risk', 'reviewer', 'issue', 'compensating_control')), 'incomplete exception')
        need(digest(exception['evidence_sha256']), 'exception evidence digest')
        day(exception['expires'])
        exceptions[exception['case_id']] = exception
    for case_id, (_, case) in cases.items():
        attempts = results.get(case_id, [])
        hard, soft = [], []
        if not attempts:
            hard.append('missing/zero attempts')
        previous = None
        for attempt in attempts:
            executed = day(attempt['date'])
            if previous is not None and executed < previous:
                hard.append('attempt dates out of order')
            previous = executed
            if executed > as_of or (as_of - executed).days > plan['max_age_days']:
                hard.append('future/stale evidence')
            if attempt['candidate_sha256'] != report['candidate_sha256']:
                hard.append('candidate digest mismatch')
            if attempt['layer'] not in case['accepted_layers']:
                hard.append('wrong execution layer')
            if not digest(attempt['evidence_sha256']):
                hard.append('missing retained evidence')
            if attempt['cleanup'] != 'pass':
                hard.append('cleanup failed/unknown')
            if attempt['status'] != 'pass':
                soft.append(attempt['status'])
            elif attempt['observed'] != case['expected']:
                hard.append('pass does not match semantic oracle')
        exception = exceptions.get(case_id)
        if exception:
            if case['critical']:
                hard.append('critical case exception forbidden')
            if day(exception['expires']) < as_of:
                hard.append('expired exception')
            if not soft:
                hard.append('exception has no qualifying incomplete/failed attempt')
        if hard:
            blockers.append(case_id + ': ' + ', '.join(sorted(set(hard + soft))))
        elif soft and exception:
            waived.append(case_id)
        elif soft:
            blockers.append(case_id + ': ' + ', '.join(sorted(set(soft))))
    state = 'blocked' if blockers else ('evidence-complete-with-exceptions' if waived else 'evidence-complete')
    return {'state': state, 'purpose': report['purpose'], 'candidate_sha256': report['candidate_sha256'],
            'plan_sha256': plan_sha256, 'target': report['target'], 'profile': report['profile'],
            'evaluated_on': as_of.isoformat(), 'required_cases': len(cases),
            'exceptions_used': waived, 'blockers': blockers, 'publication_authorized': False}


class Parser(argparse.ArgumentParser):
    def error(self, message):
        self.print_usage(sys.stderr)
        self.exit(64, f'error: {message}\n')


def main():
    parser = Parser(description=__doc__)
    parser.add_argument('--plan', required=True, type=Path)
    parser.add_argument('--report', required=True, type=Path)
    parser.add_argument('--candidate-sha256', required=True, help='independently verified release image digest')
    parser.add_argument('--as-of', help='trusted UTC date YYYY-MM-DD; defaults to current UTC date')
    args = parser.parse_args()
    try:
        plan, pin = load(args.plan)
        report, _ = load(args.report)
        result = evaluate(plan, pin, report, day(args.as_of) if args.as_of else datetime.now(timezone.utc).date(), args.candidate_sha256)
    except (OSError, ValueError, RecursionError) as error:
        print('INVALID: ' + str(error), file=sys.stderr)
        return 64
    print(json.dumps(result, indent=2))
    return 1 if result['state'] == 'blocked' else 0


if __name__ == '__main__':
    sys.exit(main())
