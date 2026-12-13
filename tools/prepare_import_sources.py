#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Prepare upstream archives for Aether's native package import trial."""
from contextlib import ExitStack
import hashlib
import os
from pathlib import Path
import secrets
import sys

import source_store as store

BASE = Path(__file__).resolve().parents[1] / 'packages/base'
# Freeze the exact reviewed records (including deferred authenticity). The
# filenames are the consumer's literals. Never derive a path from a URI.
RECORDS = (
    ('musl/1.2.6', 'musl-1.2.6.tar.gz',
     '47fbd6cbba86c80c5624c7bde67ab1f33d25f11443ecbb843405c15429e95d1f'),
    ('ncurses/6.6', 'ncurses-6.6.tar.gz',
     'a9cd62c83b799febb9c5483a192f0b92f9be18a83492b258c780d733b437ce09'),
    ('zsh/5.9.2', 'zsh-5.9.2.tar.xz',
     '9cd3e2cd4bc0684ace62057915b725d41939c0d76dff9babdbd4dec7cad34687'),
    ('toybox/0.8.14', 'toybox-0.8.14.tar.gz',
     'b40a31adbd58ab5de30839e68f690c7b7ca31c98aa388adcaf77ef8beb5c7d5c'),
    ('mawk/1.3.4-20260302', 'mawk-1.3.4-20260302.tgz',
     '531a92ce2fd2a4bfe4496c6362a721b94d8d3f34a72bf1c57aa3177f851667b6'),
)
HELP = """Prepare five offline archives for Aether package import research.
Usage: python3 tools/prepare_import_sources.py INPUT_DIR MAWK_ARCHIVE PRIVATE_PARENT
       python3 tools/prepare_import_sources.py --help | --version
Use physical absolute paths and an owned mode 0700 parent.
INPUT_DIR supplies musl, ncurses, Zsh and Toybox. Supply mawk separately.
Print the fresh sources directory on success. Retain partial output on error.
Byte integrity only. No download, extraction, authorization, build or install.
See packages/README.md for exact names and recovery.
"""


def identity(path, expected):
    with ExitStack() as stack:
        parent, leaf = store.parent_dir(stack, path)
        fd = store.regular(stack, leaf, parent)
        with os.fdopen(fd, 'rb', closefd=False) as record:
            raw = record.read(8193)
    if len(raw) > 8192 or hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError('Unexpected source record: ' + path)
    # Only these five byte-exact records can reach this point.
    fields = dict(line.split('=', 1) for line in raw.decode('ascii').splitlines())
    digest = fields['source_hash']
    return digest, store.identity(digest, fields['source_size'])


def inputs(directory, mawk):
    plan = []
    for package, name, expected in RECORDS:
        path = mawk if package.startswith('mawk/') else directory + '/' + name
        pin = identity(str(BASE / package / 'source.kv'), expected)
        plan.append((path, name, *pin))
    return plan


def materialize(plan, private_parent):
    with ExitStack() as stack:
        parent, leaf = store.parent_dir(stack, private_parent)
        parent = store.directory(stack, leaf, parent, private=True)
        child = 'import-' + secrets.token_hex(8)
        result = private_parent + '/' + child
        os.mkdir(child, 0o700, dir_fd=parent)
        try:
            root = store.directory(stack, child, parent, private=True)
            os.mkdir('pending', 0o700, dir_fd=root)
            pending = store.directory(stack, 'pending', root, private=True)
            for path, name, digest, size in plan:
                with ExitStack() as item:
                    directory, leaf = store.parent_dir(item, path)
                    source = store.regular(item, leaf, directory)
                    dest = store.hold(item, os.open(
                        name, os.O_CREAT | os.O_EXCL | os.O_WRONLY |
                        os.O_NOFOLLOW, 0o600, dir_fd=pending))
                    store.copy_verified(source, dest, digest, size)
            os.rename('pending', 'sources', src_dir_fd=root, dst_dir_fd=root)
        except BaseException:
            print('[RETAINED] ' + ascii(result), file=sys.stderr)
            raise
    return result + '/sources'


def main(args):
    if args == ['--help']:
        print(HELP, end='')
        return 0
    if args == ['--version']:
        print('origins-prepare-import-sources 0.1.0 (host research)')
        return 0
    if len(args) != 3 or any(arg.startswith('--') for arg in args):
        print('[BLOCKED] ORIGINS-USAGE: See --help.', file=sys.stderr)
        return 64
    try:
        os.umask(0o077)
        print(materialize(inputs(args[0], args[1]), args[2]), flush=True)
        return 0
    except (ValueError, store.StoreError) as error:
        print('[BLOCKED] ORIGINS-IMPORT-SOURCES: ' + ascii(str(error)),
              file=sys.stderr)
        return 2
    except OSError as error:
        print('[FAILED] ORIGINS-IO-ERROR: ' + ascii(str(error)), file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print('[CANCELLED] ORIGINS-INTERRUPTED: Inspect retained state.',
              file=sys.stderr)
        return 130


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
