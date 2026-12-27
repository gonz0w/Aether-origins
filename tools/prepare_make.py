#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Prepare the fixed Make archive without running package code."""
import sys

import research_intake

HELP = '''Prepare GNU Make 4.4.1 in a new private directory for inspection.
Usage: python3 tools/prepare_make.py ARCHIVE PRIVATE_PARENT
       python3 tools/prepare_make.py --help | --version
Use absolute physical paths and an existing owned mode 0700 private parent.
Checks the archive size and SHA-256. Rejects links. Prints a JSON receipt.
No network, signer enrollment or execution. Retain failed partial trees.
See packages/base/make/4.4.1/README.md for the separate build gates.
'''


if __name__ == '__main__':
    sys.exit(research_intake.main(sys.argv[1:], research_intake.MAKE, HELP))
