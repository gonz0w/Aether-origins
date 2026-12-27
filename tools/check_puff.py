#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Check the unmodified puff or bin-writer selection against the offline Aether consumer."""
from pathlib import Path
import hashlib
import sys

from package_choices import PACKAGES, read, require
import research_intake as intake
import source_store as store

ORIGINS = intake.Profile('zlib', 'zlib-1.4', 1507140,
                         '02dd159783677a749c04adbdd02b55b8a2bcc7e054f51b76b549199a916ad584')
# Aether 450a49d3, pkg-mgr/development_bundle.py and sys-init/scripts/run-development.py
AETHER = intake.Profile('zlib', 'zlib-1.3.2', 1502830,
                        'bb329a0a2cd0274d05519d61c667c062e06990d72e125ee2dfa8de64f0119d16')
AETHER_RECORD = 'f7185a2a7afe3660dd122049cd52b9f320c8e6870bc2d105b0e3a48b600dce77'
RECIPE = PACKAGES / 'base/zlib/1.4/puff'
MAKEFILE = '74cf32d2e7acb288ff6732c753df6f77618c6fdd24cb4b13ecb83075ec15e9cc'
FILES = ('contrib/puff/puff.c', 'contrib/puff/puff.h', 'contrib/puff/pufftest.c',
         'contrib/puff/README', 'LICENSE')
SIZES = (37891, 1415, 4994)
PAYLOAD = 'c88ebc77d60094f6a1bf0f2a80dfb4e87cc12afa86a3b0822331524e6c92a550'
WRITER_FILES = ('contrib/puff/bin-writer.c', 'contrib/puff/puff.h', 'contrib/puff/README', 'LICENSE')
WRITER_SHA = '3e425db304213f97b268a5372b606224e3ea72f3728d277e640bdc1ec5315cd8'
WRITER_MAKEFILE = '2a606db9ed8dffd299c427abd6a73c31f568f7b3acead83285a981e2c3cb5efe'
HELP = """Compare puff or bin-writer offline without extraction or execution.
Usage: python3 -B tools/check_puff.py [--bin-writer] ORIGINS_ARCHIVE AETHER_ARCHIVE AETHER_ROOT
Default: puff. Use --bin-writer to select only the hex-to-binary utility.
Use physical absolute paths to the zlib 1.4 and 1.3.2 archives, in that order,
and the pinned Aether checkout. Prints the matching source payload SHA-256.
See packages/base/zlib/1.4/README.md. Success grants no build or release approval.
"""


def check_consumer(root, *, writer=False):
    if writer:
        read(RECIPE.parent / 'bin-writer/Makefile.cc', 87, WRITER_MAKEFILE)
        read(root / 'pkg-mgr/recipes/bin-writer/Makefile', 87, WRITER_MAKEFILE)
    else:
        read(RECIPE / 'Makefile.cc', 176, MAKEFILE)
        read(root / 'pkg-mgr/recipes/puff/Makefile', 176, MAKEFILE)
        read(root / 'sys-init/examples/puff/copy.c', 597,
             '1256bf5cd6f1308e65cf16f05395c8f91c4bcce94e89ae80490f445500384c9b')
    read(RECIPE / 'LICENSE.aether', 4096,
         '904f4df177e4f135c1c39893a81db4c5199909a3bd9a2f5ad7c449fab7e92c1c')
    read(root / 'pkg-mgr/recipes/zlib/source.kv', 4096, AETHER_RECORD)


def select(path, profile, names=FILES):
    entries, _ = intake.archive_plan(intake.read_archive(path, profile), profile)
    files = {'/'.join(parts): data for parts, data, _, directory in entries if not directory}
    require(all(files.get(name) for name in names), 'Missing source or notice.')
    return tuple(files[name] for name in names)


def compare(original, consumer):
    require(original == consumer, 'Different puff sources or notices.')
    sources = original[:3]
    require(tuple(map(len, sources)) == SIZES, 'Unexpected puff member sizes.')
    payload = b''.join(sources)
    require(hashlib.sha256(payload).hexdigest() == PAYLOAD, 'Unexpected puff payload.')
    return payload


def compare_writer(original, consumer):
    require(original == consumer, 'Different bin-writer sources or notices.')
    require(hashlib.sha256(original[0]).hexdigest() == WRITER_SHA, 'Unexpected bin-writer source.')
    return original[0]


def check(archive, reference, root, *, writer=False):
    read(PACKAGES / 'base/zlib/1.4/source.kv', 4096,
         '1530767d74c9591aaec8546bf546e9910774dc403a638670a75d5bb078729d7f')
    check_consumer(Path(root), writer=writer)
    if writer:
        return compare_writer(select(archive, ORIGINS, WRITER_FILES),
                              select(reference, AETHER, WRITER_FILES))
    return compare(select(archive, ORIGINS), select(reference, AETHER))


def main(args):
    if args == ['--help']:
        print(HELP, end='')
        return 0
    if args == ['--version']:
        print('origins-check-puff 0.1.0 (host research)')
        return 0
    writer = args[:1] == ['--bin-writer']
    if writer:
        args = args[1:]
    if len(args) != 3 or any(arg.startswith('--') for arg in args):
        print('[BLOCKED] ORIGINS-USAGE: See --help.', file=sys.stderr)
        return 64
    try:
        payload = check(*args, writer=writer)
    except (OSError, ValueError, store.StoreError) as error:
        print('[BLOCKED] ORIGINS-PUFF: ' + ascii(str(error)), file=sys.stderr)
        return 2
    print(hashlib.sha256(payload).hexdigest())
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
