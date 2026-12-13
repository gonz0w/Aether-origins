#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Fixed source research entry point."""
import sys

import research_intake

HELP = '''Prepare the pinned dash archive in a fresh private research directory.
Usage: python3 tools/prepare_dash.py ARCHIVE PRIVATE_PARENT
       python3 tools/prepare_dash.py --help | --version
Requires an existing owned mode0700 physical absolute parent, without links.
Accepts only dash0.5.13.5's existing SHA256/size. No network or source execution.
Success prints a research-only JSON receipt; failure retains owned partial output.
No signer enrollment, safe hostile-writer sandbox, build or native SDK claim.
See docs/contracts/DASH-INTAKE.md.
'''


if __name__ == '__main__':
    sys.exit(research_intake.main(sys.argv[1:], research_intake.DASH, HELP))
