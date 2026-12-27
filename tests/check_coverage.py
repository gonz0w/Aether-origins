#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Validate declared coverage links/discovery, not semantic truth or acceptance."""
import ast
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
FILES = ('tests/test_desktop_inputs.py',
         'tests/test_source_store.py', 'tests/test_tuf_fixture.py',
         'tests/test_source_store_extended.py', 'tests/test_package_drafts.py',
         'tests/test_dash_intake.py', 'tests/test_toybox_intake.py', 'tests/test_puff.py',
         'tests/test_make_intake.py', 'tests/test_import_sources.py',
         'tests/test_choices.py', 'tests/test_source_review.py', 'tests/test_quarantine.py',
         'tests/test_source_confidence.py', 'tests/test_reconstruction.py',
         'tests/test_verify_cpython.py',
         'tests/test_advisory_snapshots.py', 'tests/test_source_coverage.py',
         'tests/test_version_review.py',
         'tests/test_decision_draft.py',
         'tests/test_recovery_policy.py', 'tests/test_withdrawal.py',
         'tests/test_build_evidence.py')

def validate(record):
    expected = set()
    for filename in FILES:
        for node in ast.parse((ROOT / filename).read_text()).body:
            if isinstance(node, ast.ClassDef):
                expected.update((filename, node.name + '.' + item.name) for item in node.body
                                if isinstance(item, ast.FunctionDef) and item.name.startswith('test_'))
    if record.get('schema') != 'origins-test-coverage-v1' or not expected:
        raise ValueError('Invalid schema or empty discovery')
    seen, ids = set(), set()
    for row in record['requirements']:
        if row['id'] in ids:
            raise ValueError('Duplicate requirement')
        ids.add(row['id'])
        for key in ('owner', 'requirement', 'forbidden', 'stage', 'layer', 'family', 'gap', 'milestone'):
            if not isinstance(row[key], str) or not row[key]:
                raise ValueError('Missing disposition: ' + key)
        if row['status'] not in ('covered-host','partial','characterization-gap','blocked'):
            raise ValueError('Unsupported status')
        for key in ('contract', 'evidence'):
            path = Path(row[key])
            if path.is_absolute() or '..' in path.parts or not (ROOT / path).is_file():
                raise ValueError('Missing/unsafe reference')
        for test in row['tests']:
            identity = (test['path'], test['id'])
            if identity in seen:
                raise ValueError('Duplicate test mapping')
            seen.add(identity)
    if seen != expected:
        raise ValueError('Discovery mismatch: ' + repr(seen ^ expected))
    return len(ids), len(expected)

if __name__ == '__main__':
    try:
        rows, tests = validate(json.loads((ROOT / 'docs/test-coverage.json').read_text()))
        print(f'PASS: {rows} requirements/gaps map {tests} discovered tests; semantic review remains separate')
    except (ValueError, KeyError, OSError) as error:
        sys.exit(str(error))
