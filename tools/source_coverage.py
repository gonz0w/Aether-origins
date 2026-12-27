#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Read the pinned source graph or exercise isolated fictional review records."""
import json
import re
import sys

import advisory_snapshots as feeds
from package_choices import SHA, TOKEN, identity, read, require
import source_review
from source_store import StoreError

HELP = """Trace source consumers or exercise a fictional review offline.
Usage: python3 -B tools/source_coverage.py [fixture DIRECTORY REVIEW_SHA256 AS_OF]
Arguments:
  No arguments     Print the private pinned catalog index as JSON.
  fixture          Use synthetic records only. Never read the catalog.
  DIRECTORY        Absolute physical directory of review and feed fixtures.
  REVIEW_SHA256    Separately pinned digest of review.json.
  AS_OF            Simulated assessment time in Unix seconds.
Options:
  --help           Show usage.
  --version        Show version.
Example:
  python3 -B tools/source_coverage.py
Every decision stays on hold. See docs/contracts/SOURCE-COVERAGE.md.
"""


def catalog():
    sources, receipt, consumers, crates, modules, history, grammar = source_review.catalog()
    archives = {}
    build_tools = {'cargo', 'go', 'rust', 'clang', 'llvm', 'lld', 'make', 'ninja',
                   'cmake', 'meson', 'pkgconf', 'automake', 'autoconf', 'libtool',
                   'llvm-cmake', 'llvm-runtimes', 'llvm-project', 'rustc-src', 'rust-llvm',
                   'rust-bootstrap-src', 'go-bootstrap-src', 'python-build', 'python-installer',
                   'python-flit-core', 'python-packaging', 'python-pyproject-hooks',
                   'python-setuptools', 'bash', 'coreutils'}
    build_libraries = {'mpdecimal', 'libgit2', 'libssh2', 'jsoncpp', 'rhash'}
    admin_inputs = {'gnutls', 'nettle', 'libtasn1', 'tzcode', 'tzdata', 'libgcrypt',
                    'libgpg-error', 'librelp', 'libfido2', 'libcbor', 'gdbm', 'libzip', 'hwdata',
                    'dhcpcd', 'wpa_supplicant', 'iperf3', 'ldns', 'ngtcp2', 'p11-kit', 'openzfs'}
    for key, row in sources.items():
        name = key.split('/')[1]
        archives.setdefault(row['source_hash'], []).append(key)
        role = 'build-tool' if name in build_tools else 'unclassified'
        if name in build_libraries:
            role = 'build-library'
        elif name in admin_inputs:
            role = 'administration-input'
        row.update(vendored='unknown', role=role)
        tool = receipt['tools'].get(name)
        if tool and tool['comparison'] == 'commit':
            row['revision'] = tool['expected']

    def users(names):
        return sorted({consumers[n] for n in names})

    for row in crates:
        row['users'] = users(row['locks'])
    for row in modules:
        row['users'] = users(row['required_by'])
    for row in history:
        row['observed_in'] = users(row['checksums_in'])
    for row in grammar['archives']:
        row['selected'] = sorted(row['grammars'].keys() - set(grammar['selection']['except']))
        row['users'] = [grammar['package']] if row['selected'] else []
        row['declared_by'] = grammar['package']

    rust_users = users(name for row in crates for name in row['locks'])
    go_users = users(name for row in modules for name in row['required_by'])
    tools = {name: dict(source=consumers[name], possible_users=go_users if name == 'go'
                       else rust_users, selection='unknown') for name in receipt['tools']}
    embedded = {
        'library/backtrace': dict(receipt['rust_backtrace'], users=[consumers['rust']],
                                  state='recorded'),
        'src/llvm-project': dict(revision=receipt['rust_llvm_uncollected'],
                                 record=source_review.rust_llvm(receipt),
                                 users=[consumers['rust']], state='recorded'),
        'src/tools/cargo': dict(receipt['tools']['cargo'], users=[consumers['rust']],
                                state='recorded'),
    }
    return dict(schema='origins-consumers-v1', decision='hold', advisories='not-run',
                catalog_sha256=source_review.CATALOG, receipt_sha256=source_review.OBSERVATIONS,
                index_sha256=receipt['indices'], observed=receipt['date'], sources=sources,
                archives=archives, consumers=consumers, crates=crates, modules=modules,
                checksum_history=history, grammars=grammar['archives'], toolchains=tools,
                embedded=embedded, helix_requested_rust='1.82.0',
                gaps=['native-edges', 'vendor-closure', 'bootstrap', 'toolchain-selection',
                      'git-coverage', 'target-selection', 'advisories-unassessed'])


def token(value):
    return isinstance(value, str) and TOKEN.fullmatch(value)


def digest(value):
    return isinstance(value, str) and SHA.fullmatch(value)


def mapping(row):
    return type(row) is dict and len(row) <= 128 and all(token(k) for k in row)


def validate(review):
    require(review['schema'] == 'origins-coverage-fixture-v1', 'Unsupported review.')
    for name in ('inputs', 'aliases', 'observations', 'exclusions'):
        require(mapping(review[name]), 'Invalid collection ' + name)
    aliases = review['aliases']
    require(all(token(v) and v not in aliases for v in aliases.values()), 'Ambiguous alias.')
    require(review['inputs'], 'Empty input set.')
    subjects = set()
    for row in review['inputs'].values():
        require(type(row) is dict and row.keys() == {'name', 'ecosystem', 'version',
                'scope', 'sha256', 'consumers'}, 'Invalid input fields.')
        require(token(row['name']) and row['name'].startswith('fixture-')
                and row['ecosystem'] in ('native', 'rust', 'go', 'git')
                and token(row['scope']) and digest(row['sha256']), 'Invalid input.')
        version = row['version']
        require(token(version) and (row['ecosystem'] != 'git' or version == 'unknown'
                or re.fullmatch('[0-9a-f]{40}', version)), 'Invalid version or commit.')
        subject = row['ecosystem'], row['name'], version, row['scope']
        require(subject not in subjects, 'Duplicate input identity and scope.')
        subjects.add(subject)
        users = row['consumers']
        require(type(users) is list and 1 <= len(users) <= 32 and all(map(token, users))
                and len(set(users)) == len(users), 'Invalid consumer list.')
    for row in review['observations'].values():
        require(mapping(row) and all(v in ('affected', 'outside', 'unknown')
                                    for v in row.values()), 'Invalid observations.')
    seen = set()
    for row in review['exclusions'].values():
        require(type(row) is dict and row.keys() == {'input', 'notice', 'scope', 'sha256',
                'reviewer', 'expires', 'evidence_sha256', 'subject_sha256'}, 'Invalid exclusion fields.')
        require(all(token(row[key]) for key in ('input', 'notice', 'scope', 'reviewer'))
                and feeds.timestamp(row['expires']) and digest(row['sha256'])
                and digest(row['subject_sha256'])
                and digest(row['evidence_sha256']), 'Invalid exclusion.')
        pair = row['input'], row['notice']
        require(pair not in seen, 'Duplicate exclusion.')
        seen.add(pair)


def group(aliases, snapshots):
    notices, seen = {}, set()
    for provider, entry in snapshots['providers'].items():
        for key, status in entry.get('snapshot', {}).get('notices', {}).items():
            seen.add(key)
            notices.setdefault(aliases.get(key, key), []).append(
                dict(provider=provider, id=key, status=status))
    return notices, seen


def exclusions(directory, review, notices, now, gaps):
    supported = set()
    for label, row in review['exclusions'].items():
        key, notice = row['input'], row['notice']
        source = review['inputs'].get(key)
        valid = (source and source['version'] != 'unknown' and row['expires'] > now
                 and identity(source) == row['subject_sha256']
                 and source['scope'] == row['scope'] and source['sha256'] == row['sha256']
                 and review['observations'].get(key, {}).get(notice) == 'affected'
                 and notice in notices and all(entry['provider'] != 'malicious'
                     and entry['status'] == 'active' for entry in notices[notice]))
        if valid:
            try:
                read(directory + '/' + label + '.txt', 4096, row['evidence_sha256'])
            except (ValueError, OSError, StoreError):
                valid = False
        if valid:
            supported.add((key, notice))
        else:
            gaps.setdefault('invalid-exclusions', []).append(label)
    return supported


def fixture(directory, pin, now):
    review = feeds.load(directory + '/review.json', 65536, pin,
                        {'schema', 'manifest_sha256', 'inputs', 'observations',
                         'aliases', 'exclusions'})
    validate(review)
    snapshots = feeds.report(directory, review['manifest_sha256'], now)
    notices, seen = group(review['aliases'], snapshots)
    inputs, observations = review['inputs'], review['observations']
    gaps = {}
    if snapshots['gaps']:
        gaps['providers'] = sorted(snapshots['gaps'])
    for reason, keys in [
            ('unused-aliases', review['aliases'].keys() - seen),
            ('orphan-inputs', observations.keys() - inputs.keys()),
            ('orphan-notices', {k for row in observations.values() for k in row} - notices.keys()),
            ('conflicts', {k for k, rows in notices.items()
                           if len({r['status'] for r in rows}) > 1})]:
        if keys:
            gaps[reason] = sorted(keys)
    supported = exclusions(directory, review, notices, now, gaps)
    blocked = bool(gaps)
    status, affected = {}, {}
    for key, source in inputs.items():
        row = observations.get(key, {})
        unknown = sorted(n for n in notices if row.get(n, 'unknown') == 'unknown')
        if unknown:
            gaps.setdefault('unassessed', {})[key] = unknown
        if source['version'] == 'unknown':
            gaps.setdefault('missing-version', []).append(key)
        if key not in observations:
            gaps.setdefault('missing-row', []).append(key)
        hits = {n for n, result in row.items() if result == 'affected'}
        active = {n for n in hits if blocked or (key, n) not in supported}
        for notice in active:
            affected.setdefault(notice, set()).update(source['consumers'])
        if active:
            status[key] = 'affected'
        elif blocked or unknown or source['version'] == 'unknown' or key not in observations:
            status[key] = 'unresolved'
        elif hits:
            status[key] = 'supported-exclusion'
        else:
            status[key] = 'no-known-match'
    return dict(schema='origins-coverage-report-v1', decision='hold', review_sha256=pin,
                review=review, feeds=snapshots, notices=notices, status=status, gaps=gaps,
                affected_users={key: sorted(users) for key, users in affected.items()})


def main(args):
    if args == ['--help']:
        print(HELP, end='')
    elif args == ['--version']:
        print('Origins source coverage 0.1.0')
    elif args and (len(args) != 4 or args[0] != 'fixture'
                   or not re.fullmatch('[1-9][0-9]{0,9}', args[-1])):
        print('[FAILED] Unexpected arguments. See --help.', file=sys.stderr)
        return 64
    else:
        try:
            result = fixture(args[1], args[2], int(args[3])) if args else catalog()
        except (ValueError, KeyError, StoreError, RecursionError, FileNotFoundError) as error:
            print('[BLOCKED]', ascii(str(error)), 'Check the pinned inputs.', file=sys.stderr)
            return 2
        except OSError as error:
            print('[FAILED]', ascii(str(error)), 'Check paths and permissions.', file=sys.stderr)
            return 1
        print(json.dumps(result, sort_keys=True, separators=(',', ':')))
        if args and result['gaps']:
            print('[BLOCKED] Review unresolved fixture evidence.', file=sys.stderr)
            return 2
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv[1:]))
    except KeyboardInterrupt:
        print('[CANCELLED] Discard incomplete output and retry.', file=sys.stderr)
        sys.exit(130)
