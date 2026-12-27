# SPDX-License-Identifier: BSD-2-Clause
"""Summarize reviewed source evidence. No trust, admission or execution operation."""
from itertools import combinations
import re

from advisory_snapshots import timestamp
from package_choices import require
from source_coverage import digest, token

GATES = ('tree', 'generated', 'ownership', 'support', 'license', 'closure',
         'advisories', 'withdrawal', 'selection')
CONFLICTS = {'conflict', 'revoked', 'withdrawn', 'bad-signature'}
FIELDS = {'role', 'controller', 'derivation', 'authority', 'evidence', 'subject',
          'status', 'issued', 'expires'}
GROUPS = ('controller', 'derivation', 'authority')


def subject(value):
    return (type(value) is tuple and len(value) == 4 and isinstance(value[0], str)
            and value[0].startswith('base/') and token(value[0][5:]) and token(value[1])
            and digest(value[2]) and isinstance(value[3], str)
            and re.fullmatch('[a-f0-9]{40}', value[3]))


def validate(row):
    require(type(row) is dict and row.keys() == FIELDS and subject(row['subject'])
            and row['role'] in ('creator', 'distribution')
            and token(row['status']) and row['status'] in CONFLICTS | {'copied', 'bytes', 'verified'}
            and digest(row['evidence']) and all(row[k] is None or token(row[k]) for k in GROUPS)
            and (row['issued'] is None or timestamp(row['issued']))
            and (row['expires'] is None or timestamp(row['expires'])), 'Invalid observation.')


def linked_groups(rows):
    """Collapse known overlap, including a common intermediary outside a proposed pair."""
    components = []
    for row in rows:
        group = {row[k] for k in GROUPS if row[k] is not None}
        for previous in components.copy():
            if group & previous:
                group.update(previous)
                components.remove(previous)
        components.append(group)
    return components


def assess(expected, observations, gates, now, creator, gap_reviewed=False):
    """Use pre-reviewed group assignments, never hostnames or signature counts."""
    require(subject(expected) and type(observations) in (list, tuple) and 1 <= len(observations) <= 32
            and type(gates) is dict and gates.keys() == set(GATES)
            and all(type(value) is bool for value in gates.values())
            and (now is None or timestamp(now)) and type(gap_reviewed) is bool
            and token(creator) and creator in CONFLICTS | {'verified', 'unsigned', 'legacy', 'unknown'},
            'Invalid review.')
    blockers = {creator} if creator in CONFLICTS else set()
    custody = []
    verified = []
    evidence = {}
    for row in observations:
        validate(row)
        if row['subject'] != expected:
            blockers.add('subject-conflict')
        if row['status'] in CONFLICTS:
            blockers.add(row['status'])
        if row['role'] == 'creator' and row['status'] == 'verified' and creator != 'verified':
            blockers.add('creator-conflict')
        if evidence.setdefault(row['evidence'], row) != row:
            blockers.add('inconsistent-evidence')
        if row['status'] in ('verified', 'bytes') and row['controller']:
            custody.append(row)
        if (row['status'] == 'verified' and all(row[k] for k in GROUPS)
                and now and row['issued'] and row['expires']
                and row['issued'] <= now < row['expires']):
            verified.append(row)

    holds = sorted(blockers)
    components = linked_groups(observations)
    if now is None:
        holds.append('trusted-time')
    route = None
    corroborated = any(a['controller'] != b['controller'] and a['evidence'] != b['evidence']
                       for a, b in combinations(custody, 2))
    for a, b in combinations(verified, 2):
        if blockers or a['evidence'] == b['evidence']:
            continue
        if any(a['controller'] in group and b['controller'] in group for group in components):
            continue
        roles = {a['role'], b['role']}
        if roles == {'creator', 'distribution'}:
            route = 'creator'
            break
        if roles == {'distribution'} and creator in ('legacy', 'unsigned') and gap_reviewed:
            route = 'distributions'

    if creator in ('legacy', 'unsigned') and not gap_reviewed:
        holds.append('creator-gap-review')
    if route is None:
        holds.append('independent-provenance')
    holds.extend(name for name in GATES if not gates[name])
    if blockers:
        level = 'conflict'
    elif route:
        level = 'provenance-supported' if holds else 'ready-for-owner-review'
    else:
        level = 'corroborated' if corroborated else 'observed'
    return dict(subject=expected, as_of=now, creator=creator, gap_reviewed=gap_reviewed,
                confidence=level, route=route, holds=holds, decision='hold', builds='not-assessed',
                observations=[dict(row) for row in observations], gates=dict(gates))
