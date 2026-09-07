#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Fictional, read-only documentation example; not an Aether runtime command."""
import argparse
import json
import sys


class Parser(argparse.ArgumentParser):
    def error(self, message):
        self.print_usage(sys.stderr)
        self.exit(64, f"{self.prog}: error: {message}\n")


def unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate key")
        result[key] = value
    return result


def reject_constant(value):
    raise ValueError("nonstandard JSON constant")


def main():
    parser = Parser(prog="doc-sample.py", description="Print a validated pilot message.", add_help=False)
    parser.add_argument("--help", action="help", help="show this help message and exit")
    parser.add_argument("--version", action="version", version="doc-sample.py 0.1.0 (fictional pilot)")
    parser.add_argument("config", help="path to a configuration described by doc-sample.conf(5)")
    args = parser.parse_args()
    try:
        with open(args.config, "rb") as stream:
            raw = stream.read(4097)
    except OSError:
        print("FAILED: cannot read configuration.", file=sys.stderr)
        return 1
    try:
        if len(raw) > 4096:
            raise ValueError("input too large")
        obj = json.loads(raw.decode("utf-8"), object_pairs_hook=unique_pairs,
                         parse_constant=reject_constant)
        if not isinstance(obj, dict) or set(obj) != {"message"}:
            raise ValueError("keys")
        message = obj["message"]
        if (not isinstance(message, str) or not 1 <= len(message) <= 80
                or not all(32 <= ord(char) <= 126 for char in message)):
            raise ValueError("message")
    except (ValueError, RecursionError):
        print("FAILED: invalid configuration; see doc-sample.conf(5).", file=sys.stderr)
        return 1
    print(message)
    return 0


if __name__ == "__main__":
    sys.exit(main())
