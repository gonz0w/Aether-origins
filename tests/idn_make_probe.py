# SPDX-License-Identifier: BSD-2-Clause
"""Manual GNU Make control for libidn2 and libpsl. Only first-party synthetic rules."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile


def main():
    if len(sys.argv) > 2 or (len(sys.argv) == 2 and not Path(sys.argv[1]).is_absolute()):
        raise SystemExit('usage: idn_make_probe.py [absolute-path-to-gnu-make]')
    tool = sys.argv[1] if len(sys.argv) == 2 else 'make'
    env = {'PATH': os.defpath, 'LC_ALL': 'C'}
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        lib = root / 'lib'
        lib.mkdir()

        def make(*args):
            return subprocess.run([tool, *args], cwd=root, env=env, check=True,
                                  capture_output=True, text=True, timeout=5).stdout

        version = make('--version').splitlines()[0]
        if not version.startswith('GNU Make '):
            raise RuntimeError('GNU Make required')
        print(version)
        # A missing input would run a fetch rule. A newer input would run
        # the other generator. Neither action is allowed in the guarded run.
        (lib / 'Makefile').write_text(
            'libidn2.la: data.c tr46map_data.c\n'
            '\t@echo library\n'
            'data.c: missing-input\n'
            '\t@echo regenerate-data\n'
            'missing-input:\n'
            '\t@echo fetch\n'
            'tr46map_data.c: newer-input\n'
            '\t@echo regenerate-map\n'
            'libpsl.la: suffixes_dafsa.h\n'
            '\t@echo library\n'
            'suffixes_dafsa.h: newer-input\n'
            '\t@echo regenerate-suffixes\n')
        for name, stamp in [('data.c', 1), ('tr46map_data.c', 1), ('suffixes_dafsa.h', 1),
                            ('newer-input', 10)]:
            path = lib / name
            path.write_text('fixture\n')
            os.utime(path, (stamp, stamp))
        common = ['-j1', '-C', 'lib', '--no-print-directory']
        for target, flags, expected in [
            ('libidn2.la', [], ['fetch', 'regenerate-data', 'regenerate-map', 'library']),
            ('libidn2.la', ['-o', 'data.c'], ['regenerate-map', 'library']),
            ('libidn2.la', ['-o', 'tr46map_data.c'], ['fetch', 'regenerate-data', 'library']),
            ('libidn2.la', ['-o', 'data.c', '-o', 'tr46map_data.c'], ['library']),
            ('libpsl.la', [], ['regenerate-suffixes', 'library']),
            ('libpsl.la', ['-o', 'suffixes_dafsa.h'], ['library']),
        ]:
            actual = make(*common, *flags, target).splitlines()
            if actual != expected:
                raise RuntimeError((flags, expected, actual))
            print(target, flags, actual)


if __name__ == '__main__':
    main()
