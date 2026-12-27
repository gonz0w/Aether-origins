# SPDX-License-Identifier: BSD-2-Clause
"""Compare two inert receipts for the fixed #10 example. No build or admission."""
from contextlib import ExitStack
from copy import deepcopy
import hashlib
import json
import os

import test_decision_draft as prior
from package_choices import identity, read, require
import source_store as store
from version_review import compare
from withdrawal import replacement_inputs


WORKERS = ('alpha', 'bravo')
OUTPUTS = ('fixture-tool', 'manual')


def inventory(root, names):
    """Fixed small, quiescent fixture directories only."""
    with ExitStack() as stack:
        parent, leaf = store.parent_dir(stack, str(root))
        fd = store.directory(stack, leaf, parent, private=True)
        remaining = set(names)
        with os.scandir(fd) as entries:
            for entry in entries:
                require(entry.name in remaining, 'Undeclared file.')
                remaining.remove(entry.name)
        require(not remaining, 'Incomplete inventory.')


def plan(case, now):
    directory = str(case.root)
    current = case.current
    require(prior.rehearse(directory, case.record, case.pin, current, case.state, now)['matches'],
            'Missing or stale selection review.')
    review = compare(directory, current['versions'], now)
    pins = current['objects']
    inputs = replacement_inputs(directory, current, review) - {
        pins['mapping'], pins['policy'], pins['helpers']}
    require(len(inputs) == 12, 'Incomplete example.')
    inventory(case.root / 'objects', inputs)

    def load(label):
        return json.loads(read(directory + '/' + label + '.json', 4096, pins[label]))

    app, library, sdk = load('record'), load('closure'), load('sdk')
    require(app['dependencies'][0]['record']['sha256'] == pins['closure']
            and app['sdk']['sha256'] == library['sdk']['sha256'] == pins['sdk']
            and app['patches'] == library['patches'] == [], 'Changed graph.')
    sbom = []
    for role, row in [('root', app), ('target', library)]:
        source, = [item['object'] for item in row['inputs'] if item['kind'] == 'source']
        sbom.append(dict(name=row['package'], version=row['version'], role=role,
                         sha256=source['sha256'], license=row['licenses'][0]['expression']))
    compiler, = sdk['inputs']
    sbom.append(dict(name=compiler['name'], role='build', sha256=compiler['object']['sha256']))
    return dict(review=case.pin, selection=identity(current), release=pins['release'],
                target=pins['target'], sdk=pins['sdk'], recipe=pins['recipe'],
                inputs=sorted(inputs), choices=deepcopy(current['choices']),
                patches=app['patches'], sbom=sbom, outputs=list(OUTPUTS))


def measure(root):
    inventory(root, OUTPUTS)
    outputs = {}
    with ExitStack() as stack:
        parent, leaf = store.parent_dir(stack, str(root))
        fd = store.directory(stack, leaf, parent, private=True)
        for name in OUTPUTS:
            file = store.regular(stack, name, fd)
            with os.fdopen(file, 'rb', closefd=False) as stream:
                data = stream.read(4097)
            require(0 < len(data) <= 4096, 'Invalid output size.')
            outputs[name] = dict(size=len(data), sha256=hashlib.sha256(data).hexdigest())
    return outputs


def compare_runs(case, now, plan_pin, runs, pins):
    """Expose disagreements even if the workers report identical output hashes."""
    gaps, measured, differences = [], {}, {}
    report = dict(decision='hold', matches=False, gaps=gaps, differences=differences,
                  plan_pin=plan_pin, receipt_pins=list(pins), receipts=deepcopy(runs),
                  measured=measured, as_of=now)
    try:
        expected = plan(case, now)
        require(identity(expected) == plan_pin, 'Plan drift.')
        report['plan'] = expected
    except (ValueError, OSError, store.StoreError, KeyError):
        gaps.append('plan-or-inputs')
        return report
    if len(runs) != 2 or len(pins) != 2:
        gaps.append('missing-or-extra-run')
        return report
    for worker, row, pin in zip(WORKERS, runs, pins):
        if identity(row) != pin:
            gaps.append(worker + '-receipt')
        if type(row) is not dict:
            gaps.append(worker + '-invalid')
            continue
        if identity(row.get('observed')) != plan_pin:
            gaps.append(worker + '-observed')
        required = dict(worker=worker, plan=plan_pin,
                        isolated=True, network=False, fetches=[], credentials=False,
                        elevated=False, shared_cache=False, exit_code=0)
        execution = {k: v for k, v in row.items() if k not in ('outputs', 'observed')}
        if identity(execution) != identity(required):
            gaps.append(worker + '-execution')
        try:
            staged = case.root / (worker + '-inputs')
            inventory(staged, expected['inputs'])
            for digest in expected['inputs']:
                read(staged / digest, 4096, digest)
        except (ValueError, OSError, store.StoreError):
            gaps.append(worker + '-inputs')
        try:
            measured[worker] = measure(case.root / worker)
        except (ValueError, OSError, store.StoreError):
            gaps.append(worker + '-inventory')
            continue
        if identity(row.get('outputs')) != identity(measured[worker]):
            gaps.append(worker + '-output-receipt')
    if len(measured) == 2:
        for name in OUTPUTS:
            pair = [measured[worker][name] for worker in WORKERS]
            if pair[0] != pair[1]:
                differences[name] = pair
        if differences:
            gaps.append('output-differences')
    report['matches'] = not gaps
    return report
