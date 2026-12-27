#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Check local synthetic feed evidence. Never query or match a package."""
import json
import re
import sys

from package_choices import SHA, TOKEN, read, require, unique
from source_store import StoreError

ALL = {'native', 'rust', 'go', 'git'}
REQUIRED = {'upstream': ALL, 'distribution': {'native'}, 'osv': ALL,
            'rustsec': {'rust'}, 'go': {'go'}, 'malicious': ALL}
HELP = """Check the completeness and dates of a synthetic advisory snapshot set.
Usage: python3 -B tools/advisory_snapshots.py DIRECTORY MANIFEST_SHA256 AS_OF
Arguments:
  DIRECTORY        Absolute physical directory containing the fixture.
  MANIFEST_SHA256  Separately supplied pin for manifest.json.
  AS_OF            Simulated assessment time in Unix seconds.
Options:
  --help           Show usage.
  --version        Show version.
Example:
  python3 -B tools/advisory_snapshots.py "$directory" "$pin" 100
Output stays on hold. See docs/contracts/ADVISORY-SNAPSHOTS.md for gaps.
"""


def timestamp(value):
    return type(value) is int and 0 < value < 10**10


def load(path, limit, pin, fields):
    require(type(pin) is str and SHA.fullmatch(pin), 'Invalid digest.')
    value = json.loads(read(path, limit, pin).decode('ascii'), object_pairs_hook=unique)
    require(type(value) is dict and value.keys() == fields, 'Invalid snapshot fields.')
    return value


def manifest(directory, pin):
    record = load(directory + '/manifest.json', 16384, pin, {'schema', 'providers'})
    providers = record['providers']
    require(record['schema'] == 'origins-feed-set-fixture-v1'
            and type(providers) is dict and providers.keys() == REQUIRED.keys(),
            'Incomplete or unsupported provider set.')
    for row in providers.values():
        require(type(row) is dict and row.keys() == {'retrieved', 'max_age', 'sha256',
                'previous_published', 'previous_sha256'}, 'Invalid manifest entry.')
        for field in ('sha256', 'previous_sha256'):
            require(type(row[field]) is str and SHA.fullmatch(row[field]), 'Invalid provider pin.')
        require(timestamp(row['retrieved']) and timestamp(row['previous_published'])
                and type(row['max_age']) is int and 1 <= row['max_age'] <= 604800,
                'Invalid manifest time.')
    return providers


def snapshot(path, digest):
    row = load(path, 65536, digest, {'provider', 'published', 'expires',
                                     'coverage', 'complete', 'notices'})
    coverage = row['coverage']
    notices = row['notices']
    require(type(row['provider']) is str and row['provider'] in REQUIRED
            and timestamp(row['published']) and timestamp(row['expires'])
            and type(row['complete']) is bool, 'Invalid provider metadata.')
    require(type(coverage) is list and len(coverage) <= len(ALL)
            and all(type(s) is str and s in ALL for s in coverage)
            and len(coverage) == len(set(coverage)), 'Invalid coverage.')
    require(type(notices) is dict and len(notices) <= 256 and all(
            TOKEN.fullmatch(key) and value in ('active', 'withdrawn')
            for key, value in notices.items()), 'Invalid notices.')
    return row


def assess(name, row, entry, now):
    gaps = []
    published = row['published']
    if row['provider'] != name:
        gaps.append('provider-mismatch')
    if not row['complete']:
        gaps.append('incomplete')
    if not REQUIRED[name].issubset(row['coverage']):
        gaps.append('missing-scope')
    if not published <= entry['retrieved'] <= now or row['expires'] <= published:
        gaps.append('time-order')
    if now >= row['expires']:
        gaps.append('expired')
    if now - published >= entry['max_age']:
        gaps.append('stale')
    if published < entry['previous_published']:
        gaps.append('rollback')
    if published == entry['previous_published'] and entry['sha256'] != entry['previous_sha256']:
        gaps.append('conflicting-watermark')
    if 'withdrawn' in row['notices'].values():
        gaps.append('withdrawal')
    return gaps


def report(directory, pin, now):
    providers = manifest(directory, pin)
    gaps = {}
    notices = {}
    for name, entry in providers.items():
        try:
            row = snapshot(directory + '/' + name + '.json', entry['sha256'])
        except FileNotFoundError:
            gaps[name] = ['missing']
        except (OSError, StoreError):
            gaps[name] = ['unreadable']
        except (ValueError, RecursionError):
            gaps[name] = ['invalid']
        else:
            entry['snapshot'] = row
            gaps[name] = assess(name, row, entry, now)
            for key, status in row['notices'].items():
                notices.setdefault(key, {})[name] = status
    for observations in notices.values():
        if len(set(observations.values())) > 1:
            for name in observations:
                if 'conflicting-status' not in gaps[name]:
                    gaps[name].append('conflicting-status')
    return dict(schema='origins-feed-report-v1', decision='hold', as_of=now,
                manifest_sha256=pin, providers=providers,
                gaps={name: reasons for name, reasons in gaps.items() if reasons})


def main(args):
    if args == ['--help']:
        print(HELP, end='')
    elif args == ['--version']:
        print('Origins synthetic advisory snapshots 0.1.0')
    elif len(args) != 3 or not re.fullmatch('[1-9][0-9]{0,9}', args[-1]):
        print('[FAILED] Expected three arguments. See --help.', file=sys.stderr)
        return 64
    else:
        try:
            result = report(args[0], args[1], int(args[2]))
        except (FileNotFoundError, ValueError, RecursionError, StoreError) as error:
            print('[BLOCKED]', ascii(str(error)), 'Check the manifest and pin.', file=sys.stderr)
            return 2
        except OSError as error:
            print('[FAILED]', ascii(str(error)), 'Check permissions and paths.', file=sys.stderr)
            return 1
        print(json.dumps(result, sort_keys=True, indent=2))
        if result['gaps']:
            print('[BLOCKED] Review provider gaps. Keep prior evidence.', file=sys.stderr)
            return 2
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv[1:]))
    except KeyboardInterrupt:
        print('[CANCELLED] Discard incomplete output and retry.', file=sys.stderr)
        sys.exit(130)
