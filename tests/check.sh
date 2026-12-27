#!/bin/sh
# SPDX-License-Identifier: BSD-2-Clause
set -eu
cd "$(CDPATH='' cd -- "$(dirname -- "$0")/.." && pwd)"
exec python3 -B tools/run_retained.py offline -- python3 tests/check.py
