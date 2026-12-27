# SPDX-License-Identifier: BSD-2-Clause
"""In-memory withdrawal rehearsal. No external parser, publisher or client."""
from copy import deepcopy
import json

import test_decision_draft as prior
from advisory_snapshots import timestamp
from package_choices import identity, read, require
from source_coverage import digest, token
from source_store import StoreError
from version_review import compare


def downstream(builds, seeds):
    reached = set(seeds)
    while True:
        more = {key for key, row in builds.items() if reached.intersection(row['parents'] + row['inputs'])}
        if more <= reached:
            return reached
        reached.update(more)


def assess(event, builds):
    """Trace exact fictional outputs. Never infer that an omitted input was safe."""
    require(event['trigger'] in ('advisory-refresh', 'evidence-change', 'decision-expiry',
                                 'revocation', 'tool-recall')
            and all(digest(event[k]) for k in ('subject', 'prior', 'selection', 'evidence', 'history'))
            and all(timestamp(event[k]) for k in ('start', 'end', 'withdrawn', 'generation'))
            and event['start'] < event['end'] <= event['withdrawn'], 'Invalid withdrawal.')
    require(len(builds) <= 64 and all(map(digest, builds)), 'Invalid history.')
    direct, unknown = set(), set()
    for key, row in builds.items():
        require(token(row['consumer']), 'Invalid consumer.')
        for field in ('inputs', 'parents'):
            values = row[field]
            require(type(values) is list and len(values) <= 32 and all(map(digest, values))
                    and len(values) == len(set(values)), 'Invalid build edges.')
        start, end = row['start'], row['end']
        if not (timestamp(start) and timestamp(end) and start < end <= event['withdrawn']):
            unknown.add(key)
            continue
        if not row['inputs'] or builds.keys() & set(row['inputs']):
            unknown.add(key)
        for parent in row['parents']:
            if parent not in builds or not timestamp(builds[parent]['end']) or builds[parent]['end'] > start:
                unknown.add(key)
        if (event['subject'] in row['inputs'] + row['parents'] and start < event['end']
                and event['start'] < end):
            direct.add(key)

    affected = downstream(builds, direct)
    unresolved = downstream(builds, unknown)
    matches = identity(builds) == event['history']
    return dict(decision='hold', event=deepcopy(event), builds=deepcopy(builds),
                direct=sorted(direct), affected=sorted(affected), unresolved=sorted(unresolved),
                consumers=sorted({builds[k]['consumer'] for k in affected | unresolved}),
                history_matches=matches, complete=bool(direct) and not unresolved and matches)


def replacement_inputs(directory, current, check):
    """Read just the fixed #10 graph, including raw leaves, under its known pin."""
    objects = current['objects']
    require(objects['mapping'] == '7295be17dc8c57e99a3a57cf9f9e5075fdd4bdc7fdd5d4c0bc8dbf649aa13857',
            'Outside the agreed example.')
    seen = set()

    def visit(value):
        if isinstance(value, list):
            for item in value:
                visit(item)
        elif isinstance(value, dict):
            if value.keys() == {'sha256', 'size'}:
                pin = value['sha256']
                data = read(directory + '/objects/' + pin, 4096, pin)
                require(len(data) == value['size'], 'Object size mismatch.')
                seen.add(pin)
                if data.startswith(b'{'):
                    visit(json.loads(data))
            else:
                for item in value.values():
                    visit(item)

    visit(json.loads(read(directory + '/mapping.json', 4096, objects['mapping'])))
    require(len(seen) == 12 and all(objects[k] in seen for k in
            ('release', 'record', 'sdk', 'target', 'recipe', 'closure', 'license', 'provenance')),
            'Missing replacement object.')
    # Only these two reviewed subjects and these options belong to the agreed example.
    candidate = check['versions']['candidate']
    require(candidate['input'] == 'new' and candidate['dependencies'] == ['lib']
            and identity(current['choices']) == identity(dict(profile='default', docs=True, cflags=['-O2']))
            and objects['helpers'] == identity([]), 'Different selection.')
    for key, label in [('new', 'record'), ('lib', 'closure')]:
        row = check['coverage']['review']['inputs'][key]
        source = json.loads(read(directory + '/' + label + '.json', 4096, objects[label]))
        require(row == dict(name=source['package'].split('/')[1], ecosystem='native',
                            consumers=['client'], scope='default', version=source['version'],
                            sha256=source['inputs'][1]['object']['sha256']),
                'Review and replacement differ.')
    return seen | set(objects.values())


def recovery(report, metadata, expected, floor, now, directory, record, pin, current, state):
    """Compare synthetic evidence with retained history. No state transition."""
    hold = dict(matches=False, decision='hold')
    event = report['event']
    if (not report['complete'] or identity(report) != identity(assess(event, report['builds']))
            or not all(map(timestamp, (floor, now, metadata['generation'], metadata['issued'],
                                       metadata['expires'], record['issued'])))
            or not event['withdrawn'] < record['issued'] <= metadata['issued'] <= now < metadata['expires']
            or not timestamp(state.get('time_floor')) or now < state['time_floor']
            or metadata['selection'] == event['selection']
            or floor != event['generation'] or metadata['generation'] != floor + 1
            or record['generation'] != metadata['generation']
            or not identity(report) == metadata['withdrawal'] == state['previous']
            or identity(metadata) != expected or metadata['review'] != pin
            or pin == event['prior'] or metadata['selection'] != identity(current)
            or not prior.rehearse(directory, record, pin, current, state, now)['matches']):
        return hold
    try:
        check = compare(directory, current['versions'], now)
        inputs = replacement_inputs(directory, current, check)
        if inputs.intersection([event['subject'], *report['affected']]):
            return hold
        if any(row['snapshot']['published'] <= event['withdrawn']
               for row in check['coverage']['feeds']['providers'].values()):
            return hold
    except (ValueError, OSError, StoreError, RecursionError, KeyError):
        return hold
    return dict(matches=True, decision='hold')
