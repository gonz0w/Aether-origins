#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Prepare the opt-in Aether comm source set. Never invoke Make or a compiler."""
from contextlib import ExitStack
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile

import package_choices as choices
import research_intake as intake
import source_store as store

OVERLAY = choices.PACKAGES / 'overlays/aether-comm'
SERIES = '42b390f7b71c0987c21a820ace6982eb0fb23ee710192508668dce4c3077f5ac'
PATCH = Path('/usr/bin/patch')
PATCH_SHA = '66cbc7f30b7bd9469e1b7297c8423e78d3e2af7ca81e6a9bfc1bd65e4cbd9ce7'
APPLET = '9eee7c0964bfe5f73276bf33be0af53622756c466bc74fa894192770b9b191d5'
# Aether 450a49d3 pkg-mgr/recipes/comm, also pinned by run-development.py.
PORT = 'e96acf87d6187b8c29dbf7708723ff7437f4a56f338cde59ac868db72a8e435f'
LICENSE = '948039f91e7e23916019047a035c69214447323c5fc272aefc0fd21e505bf41d'
MAKEFILE = '26e793ee51535b017b87dd6b71c60543cc0945838ccb5d01a0a09a0cb4389a59'
HELP = """Prepare only the reviewed Toybox 0.8.14 comm overlay for offline research.
Usage: python3 -B tools/prepare_comm.py ARCHIVE PRIVATE_PARENT
       python3 -B tools/prepare_comm.py --help | --version
Use physical absolute paths and an existing owned mode 0700 parent.
Requires the pinned host patch tool. Prints the fresh source directory.
Keep partial output for review. No source approval, compilation or installation.
"""


def inputs():
    plan = choices.preview('base/toybox', ['--overlay', str(OVERLAY / 'series.json'), SERIES])
    if plan['source']['source_hash'] != intake.TOYBOX.digest:
        raise ValueError('Archive and selection disagree.')
    patch, = plan['selection']['patches']
    choices.read(OVERLAY / 'LICENSE.aether', 4096,
                 '904f4df177e4f135c1c39893a81db4c5199909a3bd9a2f5ad7c449fab7e92c1c')
    return (choices.read(OVERLAY / patch['file'], 8192, patch['sha256']),
            choices.read(OVERLAY / 'Makefile.cc', 1024, MAKEFILE))


def verify_port(root):
    choices.read(root / 'comm.c', 4096, PORT)
    choices.read(root / 'LICENSE', 1024, LICENSE)
    choices.read(root / 'Makefile', 1024, MAKEFILE)
    if {item.name for item in root.iterdir()} != {'comm.c', 'LICENSE', 'Makefile'}:
        raise ValueError('Unexpected patch output.')


def prepare(archive, parent):
    with ExitStack() as stack:
        directory, leaf = store.parent_dir(stack, parent)
        store.directory(stack, leaf, directory, private=True)
    patch, recipe = inputs()
    compressed = intake.read_archive(archive, intake.TOYBOX)
    entries, _ = intake.archive_plan(compressed, intake.TOYBOX)
    files = {'/'.join(parts): data for parts, data, _, directory in entries if not directory}
    applet = files.get('toys/posix/comm.c', b'')
    notice = files.get('LICENSE', b'')
    if hashlib.sha256(applet).hexdigest() != APPLET or hashlib.sha256(notice).hexdigest() != LICENSE:
        raise ValueError('Unexpected Toybox applet or notice.')
    choices.read(PATCH, 1024 * 1024, PATCH_SHA)
    root = Path(tempfile.mkdtemp(prefix='comm-', dir=parent))
    try:
        for name, data in [('comm.c', applet), ('LICENSE', notice), ('Makefile', recipe)]:
            with (root / name).open('xb') as output:
                output.write(data)
        # Strip a/toys/posix/. The guest consumes three flat files.
        proc = subprocess.run([str(PATCH), '-p3', '-F', '0', '-f'], cwd=root,
                              input=patch, capture_output=True, timeout=15,
                              env={'PATH': '/usr/bin:/bin', 'LC_ALL': 'C', 'TMPDIR': str(root)})
        log = proc.stdout + proc.stderr
        if proc.returncode or b'offset' in log.lower() or b'fuzz' in log.lower():
            raise ValueError('Patch failed or applied inexactly: ' + repr(log))
        verify_port(root)
    except BaseException:
        print('[RETAINED] ' + ascii(str(root)), file=sys.stderr)
        raise
    return root


def main(args):
    if args == ['--help']:
        print(HELP, end='')
        return 0
    if args == ['--version']:
        print('origins-prepare-comm 0.1.0 (host research)')
        return 0
    if len(args) != 2 or any(arg.startswith('--') for arg in args):
        print('[BLOCKED] ORIGINS-USAGE: See --help.', file=sys.stderr)
        return 64
    os.umask(0o077)
    try:
        print(prepare(*args))
    except (ValueError, store.StoreError, OSError, subprocess.TimeoutExpired) as error:
        print('[BLOCKED] ORIGINS-COMM: ' + ascii(str(error)), file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
