#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Fixed source research entry point."""
import gzip
import json
import sys
import tarfile
import zlib

import wc_preflight
import research_intake

HELP = '''Prepare the pinned Toybox archive in a fresh private research directory.
Usage: python3 tools/prepare_toybox.py ARCHIVE PRIVATE_PARENT
       python3 tools/prepare_toybox.py --wc-preflight ARCHIVE
       python3 tools/prepare_toybox.py --help | --version
Requires an existing owned mode0700 physical absolute parent, without links.
Accepts only Toybox 0.8.14's existing SHA256/size. No network or source execution.
Success prints a research-only JSON receipt; failure retains owned partial output.
--wc-preflight reads fixed recipe/source facts and prints an extraction plan only.
No signer enrollment, safe hostile-writer sandbox, build or native SDK claim.
See packages/base/wc/0.8.14/README.md.
'''


def main(arguments):
    if not arguments or arguments[0] != '--wc-preflight':
        return research_intake.main(arguments, research_intake.TOYBOX, HELP)
    if len(arguments) != 2 or arguments[1].startswith('--'):
        print('[BLOCKED] ORIGINS-USAGE: See --help.', file=sys.stderr)
        return 64
    try:
        print(json.dumps(wc_preflight.check(arguments[1]), sort_keys=True, separators=(',', ':')))
        return 0
    except (ValueError, research_intake.store.StoreError, tarfile.TarError,
            gzip.BadGzipFile, EOFError, zlib.error) as error:
        print('[BLOCKED] ORIGINS-WC-PREFLIGHT: ' + ascii(str(error)), file=sys.stderr)
        return 2
    except OSError as error:
        print('[FAILED] ORIGINS-IO-ERROR: ' + ascii(str(error)), file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print('[CANCELLED] ORIGINS-INTERRUPTED: Inspect retained state.', file=sys.stderr)
        return 130


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
