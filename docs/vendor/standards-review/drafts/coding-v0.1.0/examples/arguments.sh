#!/bin/sh
# SPDX-License-Identifier: BSD-2-Clause
# Human-readable argument display, not an unambiguous serialization format.
# Quoting preserves each argument; embedded newlines remain embedded newlines.
[ "$#" -gt 0 ] || exit 0
printf '%s\n' "$@"
