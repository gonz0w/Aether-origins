#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Compare two fictional, separately reviewed release selections offline."""
import json
import re
import sys

import advisory_snapshots as feeds
from package_choices import require
from source_coverage import digest, fixture, token
from source_store import StoreError

HELP = """Compare fictional releases without changing any pin.
Usage: python3 -B tools/version_review.py DIRECTORY VERSIONS_SHA256 AS_OF
Arguments:
  DIRECTORY        Absolute physical directory of inert review fixtures.
  VERSIONS_SHA256  Separately pinned digest of versions.json.
  AS_OF            Simulated assessment time in Unix seconds.
Options:
  --help           Show usage.
  --version        Show version.
Example:
  python3 -B tools/version_review.py "$directory" "$versions_sha256" 100
Authorization stays on hold. See docs/contracts/VERSION-REVIEW.md.
"""


def validate(row):
    flags = {'stable', 'vanilla', 'provenance', 'closure_reviewed'}
    require(type(row) is dict and row.keys() == flags | {'input', 'branch', 'authority',
            'observed_sha256', 'first_seen', 'supported_until', 'sequence', 'dependencies'},
            'Invalid selection fields.')
    require(all(type(row[k]) is bool for k in flags)
            and all(token(row[k]) for k in ('input', 'branch', 'authority'))
            and all(feeds.timestamp(row[k]) for k in ('first_seen', 'supported_until', 'sequence'))
            and digest(row['observed_sha256']), 'Invalid selection.')
    deps = row['dependencies']
    require(type(deps) is list and len(deps) <= 32 and all(token(k) for k in deps)
            and len(set(deps)) == len(deps), 'Invalid dependency list.')


def compare(directory, pin, now):
    versions = feeds.load(directory + '/versions.json', 16384, pin,
                          {'schema', 'review_sha256', 'authority', 'urgent',
                           'wait_seconds', 'pinned', 'candidate'})
    wait = versions['wait_seconds']
    require(versions['schema'] == 'origins-versions-fixture-v1'
            and token(versions['authority']) and type(versions['urgent']) is bool
            and type(wait) is int and 1 <= wait <= 31536000
            and feeds.timestamp(now), 'Invalid comparison.')
    old, new = versions['pinned'], versions['candidate']
    validate(old)
    validate(new)
    coverage = fixture(directory, versions['review_sha256'], now)
    inputs = coverage['review']['inputs']
    roots = {old['input'], new['input']}
    before, after = set(old['dependencies']), set(new['dependencies'])
    holds = []
    if coverage['gaps']:
        holds.append('coverage-incomplete')
    if roots | before | after != inputs.keys() or roots & (before | after):
        holds.append('closure-mismatch')
    reasons = {'pinned': [], 'candidate': []}
    for side, issues in reasons.items():
        row = versions[side]
        source = inputs.get(row['input'])
        if not source or row['observed_sha256'] != source['sha256']:
            holds.append(side + '-identity')
        if not row['provenance'] or row['authority'] != versions['authority']:
            holds.append(side + '-provenance')
        if not row['closure_reviewed']:
            holds.append(side + '-closure')
        if row['first_seen'] > now:
            holds.append(side + '-future-observation')
        elif now - row['first_seen'] < wait:
            issues.append('too-recent')
        if row['supported_until'] <= now:
            issues.append('unsupported')
        if not row['stable']:
            issues.append('unstable')
        if not row['vanilla']:
            issues.append('modified')
        for key in [row['input'], *row['dependencies']]:
            state = coverage['status'].get(key)
            if state == 'affected':
                issues.append('affected-' + key)
            elif state not in ('no-known-match', 'supported-exclusion'):
                holds.append('unresolved-' + key)

    if roots <= inputs.keys():
        a, b = inputs[old['input']], inputs[new['input']]
        if any(a[k] != b[k] for k in ('name', 'ecosystem', 'scope', 'consumers')):
            holds.append('subject-changed')
        if a['version'] == b['version'] and (len(roots) != 1 or old != new):
            holds.append('conflicting-release')
        if old['branch'] != new['branch']:
            reasons['candidate'].append('different-branch')
        elif len(roots) == 2 and old['sequence'] == new['sequence']:
            holds.append('conflicting-order')
        elif new['sequence'] <= old['sequence']:
            reasons['candidate'].append('no-advance')

    recommendation = 'hold'
    if not holds:
        if not reasons['candidate']:
            recommendation = 'propose'
        elif not reasons['pinned']:
            recommendation = 'retain'
    return dict(schema='origins-version-review-v1', decision='hold', as_of=now,
                versions_sha256=pin, versions=versions, coverage=coverage,
                priority='urgent' if versions['urgent'] else 'routine',
                recommendation=recommendation, holds=holds, reasons=reasons,
                added=sorted(after - before), removed=sorted(before - after))


def main(args):
    if args == ['--help']:
        print(HELP, end='')
    elif args == ['--version']:
        print('Origins version review 0.1.0')
    elif len(args) != 3 or not re.fullmatch('[1-9][0-9]{0,9}', args[-1]):
        print('[FAILED] Unexpected arguments. See --help.', file=sys.stderr)
        return 64
    else:
        try:
            result = compare(args[0], args[1], int(args[2]))
        except (ValueError, StoreError, RecursionError, FileNotFoundError) as error:
            print('[BLOCKED]', ascii(str(error)), 'Check the pinned inputs.', file=sys.stderr)
            return 2
        except OSError as error:
            print('[FAILED]', ascii(str(error)), 'Check paths and permissions.', file=sys.stderr)
            return 1
        print(json.dumps(result, sort_keys=True, separators=(',', ':')))
        if result['recommendation'] == 'hold':
            print('[BLOCKED] Review the comparison holds and reasons.', file=sys.stderr)
            return 2
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv[1:]))
    except KeyboardInterrupt:
        print('[CANCELLED] Discard incomplete output and retry.', file=sys.stderr)
        sys.exit(130)
