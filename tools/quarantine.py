#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Offline, synthetic source comparison. No trust or promotion operation."""
from contextlib import ExitStack
import gzip
import hashlib
import json
import os
import re
import sys
import tarfile
import zlib

from package_choices import SHA, TOKEN, read, require, unique
import research_intake as intake
import source_store as store

HELP = """Preserve synthetic inputs and compare release and tag contents.
Usage: python3 -B tools/quarantine.py NEW_ROOT BUNDLE REVIEW_SHA256 AS_OF
Arguments:
  NEW_ROOT       New private quarantine directory, physical absolute path.
  BUNDLE         Absolute directory of fixture inputs.
  REVIEW_SHA256  Separately pinned review.json digest.
  AS_OF          Simulated assessment time in Unix seconds.
Options:
  --help         Show usage.
  --version      Show version.
Example:
  python3 -B tools/quarantine.py "$root" "$bundle" "$pin" 100
Every receipt stays on hold. See docs/contracts/QUARANTINE.md for recovery.
"""
LIMITS = {'review.json': 16384, 'retrieval.json': 16384, 'proof.json': 16384,
          'source.kv': 4096, 'release.tar.gz': 16 << 20, 'reference.tar.gz': 16 << 20}
HEX40 = re.compile('[a-f0-9]{40}')
URL = re.compile(r'https://[a-z0-9-]{1,63}\.invalid(?:/[A-Za-z0-9_-][A-Za-z0-9._-]{0,63})+')


def location(value):
    return type(value) is str and len(value) <= 512 and URL.fullmatch(value)


def route(value):
    return (type(value) is list and 1 <= len(value) <= 4
            and all(location(url) for url in value))


def timestamp(value):
    return type(value) is int and 0 < value < 10**10


def load_record(data, fields):
    record = json.loads(data.decode('ascii'), object_pairs_hook=unique)
    require(type(record) is dict and record.keys() == fields.keys(), 'Unexpected fields.')
    for key, check in fields.items():
        value = record[key]
        if check not in (route, timestamp):
            require(type(value) is str, 'Expected text for ' + key)
        require(check(value), 'Invalid field ' + key)
    return record


def review_record(data):
    return load_record(data, dict(
        schema=lambda s: s == 'origins-fixture-review-v1', reviewer=TOKEN.fullmatch,
        route=route, release_owner=TOKEN.fullmatch, reference_owner=TOKEN.fullmatch,
        reference_url=location, revision=HEX40.fullmatch, signer=HEX40.fullmatch,
        state=lambda s: s in ('active', 'rotating', 'revoked'), expires=timestamp,
        release_sha256=SHA.fullmatch, reference_sha256=SHA.fullmatch, proof_sha256=SHA.fullmatch))


def observations(data, objects, review, now):
    retrieval = load_record(data['retrieval.json'], dict(
        route=route, first_seen=timestamp, retrieved=timestamp, tag=TOKEN.fullmatch,
        revision=HEX40.fullmatch))
    require(retrieval['first_seen'] <= retrieval['retrieved'] <= now, 'Observation time conflict.')
    proof = load_record(data['proof.json'], dict(
        reference_url=location, tag=TOKEN.fullmatch, revision=HEX40.fullmatch,
        signer=lambda s: s == 'none' or HEX40.fullmatch(s), expires=timestamp,
        status=lambda s: s in ('signed', 'unsigned', 'revoked'), reference_sha256=SHA.fullmatch))
    require((proof['status'] == 'unsigned') == (proof['signer'] == 'none'), 'Signer conflict.')
    raw = data['source.kv']
    require(re.fullmatch(rb'(?:[ -~]+\n)+', raw), 'Invalid source record framing.')
    source = unique([line.split('=', 1) for line in raw.decode('ascii').splitlines()])
    release = objects['release.tar.gz']
    require(source == dict(record_type='source', source_uri=retrieval['route'][0],
                           source_kind='release-archive', source_hash_alg='sha256',
                           source_hash=release['sha256'], source_size=str(release['size']),
                           verification_result='defer', result_label='source-authenticity-not-proven'),
            'Source record mismatch.')
    for name, field in [('proof.json', 'proof_sha256'), ('release.tar.gz', 'release_sha256'),
                        ('reference.tar.gz', 'reference_sha256')]:
        require(objects[name]['sha256'] == review[field], 'Reviewed pin mismatch for ' + name)
    return retrieval, proof


def holds(review, retrieval, proof, now):
    reasons = ['synthetic-evidence']
    if review['route'] != retrieval['route'] or review['reference_url'] != proof['reference_url']:
        reasons.append('location')
    hosts = {url.split('/')[2] for url in review['route'] + retrieval['route']}
    if (review['release_owner'] == review['reference_owner']
            or any(r['reference_url'].split('/')[2] in hosts for r in (review, proof))):
        reasons.append('shared-control')
    if any(row['tag'] != 'v1' or row['revision'] != review['revision']
           for row in (retrieval, proof)):
        reasons.append('retag')
    if proof['reference_sha256'] != review['reference_sha256']:
        reasons.append('proof-subject')
    if proof['status'] == 'unsigned':
        reasons.append('unsigned')
    elif proof['signer'] != review['signer']:
        reasons.append('signer')
    if review['state'] == 'rotating':
        reasons.append('rotation')
    if review['state'] == 'revoked' or proof['status'] == 'revoked':
        reasons.append('revoked')
    if now >= review['expires']:
        reasons.append('expired-review')
    if now >= proof['expires']:
        reasons.append('expired-proof')
    return reasons


def tree(data):
    profile = intake.Profile('fixture', 'fixture-1', len(data), hashlib.sha256(data).hexdigest())
    entries, _ = intake.archive_plan(data, profile)
    return {'/'.join(parts): (dict(type='directory') if directory else
            dict(type='file', sha256=hashlib.sha256(content).hexdigest(),
                 executable=bool(mode & 0o100)))
            for parts, content, mode, directory in entries if parts}


def preserve(root, path, limit):
    # Measure once through a bounded descriptor. The store independently
    # rechecks the exact bytes during the no-replace copy.
    with ExitStack() as stack:
        parent, name = store.parent_dir(stack, path)
        fd = store.regular(stack, name, parent)
        with os.fdopen(fd, 'rb', closefd=False) as stream:
            data = stream.read(limit + 1)
    require(0 < len(data) <= limit, 'Empty or oversized ' + name)
    digest = hashlib.sha256(data).hexdigest()
    store.operate('put', root, digest, str(len(data)), path)
    return data, dict(sha256=digest, size=len(data))


def finish(root, receipt):
    data = (json.dumps(receipt, sort_keys=True, separators=(',', ':')) + '\n').encode('ascii')
    with ExitStack() as stack:
        parent, name = store.parent_dir(stack, root)
        directory = store.directory(stack, name, parent, private=True)
        scratch = store.directory(stack, 'tmp', directory, private=True)
        temp, fd = store.temporary(stack, scratch)
        store.write_all(fd, data)
        os.fchmod(fd, 0o400)
        os.link(temp, 'receipt.json', src_dir_fd=scratch, dst_dir_fd=directory,
                follow_symlinks=False)
        os.unlink(temp, dir_fd=scratch)
    return hashlib.sha256(data).hexdigest()


def quarantine(root, bundle, pin, now):
    require(SHA.fullmatch(pin), 'Invalid review digest.')
    raw = read(bundle + '/review.json', LIMITS['review.json'], pin)
    review = review_record(raw)
    store.initialize(root)
    data, objects = {}, {}
    for name, limit in LIMITS.items():
        data[name], objects[name] = preserve(root, bundle + '/' + name, limit)
    require(data['review.json'] == raw, 'Review changed during intake.')
    retrieval, proof = observations(data, objects, review, now)
    reasons = holds(review, retrieval, proof, now)
    release = tree(data['release.tar.gz'])
    reference = tree(data['reference.tar.gz'])
    differences = {path: dict(release=release.get(path), reference=reference.get(path))
                   for path in release.keys() | reference.keys()
                   if release.get(path) != reference.get(path)}
    if differences:
        reasons.append('tree-difference')
    return finish(root, dict(schema='origins-quarantine-v1', package='base/fixture/1',
                             decision='hold', as_of=now, objects=objects, retrieval=retrieval,
                             proof=proof, review=review, reasons=reasons, differences=differences))


def main(args):
    if args == ['--help']:
        print(HELP, end='')
    elif args == ['--version']:
        print('Origins synthetic quarantine 0.1.0')
    elif len(args) != 4 or not re.fullmatch('[1-9][0-9]{0,9}', args[-1]):
        print('[FAILED] Expected four arguments. See --help.', file=sys.stderr)
        return 64
    else:
        root, bundle, pin, now = args
        try:
            os.umask(0o077)
            store.components(root)
            print('[RUN] Private quarantine ' + ascii(root), file=sys.stderr)
            print(quarantine(root, bundle, pin, int(now)))
        except (ValueError, store.StoreError, EOFError, gzip.BadGzipFile, zlib.error,
                tarfile.TarError, RecursionError, OverflowError) as error:
            print('[BLOCKED]', ascii(str(error)), 'Inspect inputs and retained state.', file=sys.stderr)
            return 2
        except OSError as error:
            print('[FAILED]', ascii(str(error)), 'Inspect the private root before retry.', file=sys.stderr)
            return 1
        except KeyboardInterrupt:
            print('[CANCELLED] Inspect the private root before retry.', file=sys.stderr)
            return 130
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
