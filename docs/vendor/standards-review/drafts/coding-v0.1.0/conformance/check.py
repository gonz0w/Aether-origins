#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Offline host examples and negative controls, not code certification."""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
FLAGS = ['-std=c17', '-Wall', '-Wextra', '-Wpedantic', '-Wconversion',
         '-Wsign-conversion', '-Wshadow', '-Wstrict-prototypes',
         '-Wmissing-prototypes', '-Werror']
CASES = [(0, 0, 0, True), (8, 8, 0, True), (8, 9, 0, False),
         (8, 3, 5, True), (8, 3, 6, False), (4, 0xffffffff, 1, False),
         (0xffffffff, 0xffffffff, 0, True), (0xffffffff, 0, 0xffffffff, True),
         (0xffffffff, 1, 0xffffffff, False)]


def need(ok, message):
    if not ok:
        raise ValueError(message)


def say(message):
    print(message, flush=True)


def run(args, cwd, expected=0, env=None):
    result = subprocess.run(args, cwd=cwd, capture_output=True, text=True,
                            timeout=30, env=env)
    need(result.returncode == expected,
         f'command failed: {args[0]} (exit {result.returncode})\n'
         + result.stdout + result.stderr)
    return result


def find_tools():
    names = ('clang', 'clang-format', 'rustc', 'rustfmt', 'cargo',
             'cargo-clippy', 'zig', 'shellcheck', 'sh', 'make')
    tools = {name: shutil.which(name) for name in names}
    if not tools['clang-format'] and shutil.which('xcrun'):
        result = subprocess.run(['xcrun', '--find', 'clang-format'],
                                capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            path = Path(result.stdout.strip())
            if path.is_file() and os.access(path, os.X_OK):
                tools['clang-format'] = str(path)
    return tools


def python_cases():
    path = ROOT / 'examples/range.py'
    spec = importlib.util.spec_from_file_location('coding_range_example', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    for total, offset, count, expected in CASES:
        need(module.range_allowed(total, offset, count) is expected,
             'Python range oracle mismatch')
    invalid = [True, False, -1, 1 << 32, '1', 1.0, None]
    for field in range(3):
        for value in invalid:
            args = [8, 0, 1]
            args[field] = value
            try:
                module.range_allowed(*args)
            except ValueError:
                pass
            else:
                raise ValueError(
                    'Python field validation accepted ' + repr(args))
    say('PASS: Python 9 range and 21 invalid-field cases')


def check(tmp, tools, sanitizers):
    examples = tmp / 'examples'
    shutil.copytree(ROOT / 'examples', examples)
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1',
               CARGO_HOME=str(tmp / 'cargo-home'),
               CARGO_TARGET_DIR=str(tmp / 'cargo-target'))
    if tools['clang']:
        version = run([tools['clang'], '--version'], tmp).stdout
        version = version.splitlines()[0]
        binary = tmp / 'range-c'
        run([tools['clang'], *FLAGS, str(examples / 'range.c'),
             '-o', str(binary)], tmp)
        result = run([str(binary)], tmp)
        need(result.stdout == 'PASS: 9 C range cases\n' and not result.stderr,
             'C example output mismatch')
        mutant = tmp / 'range-mutant.c'
        source = (examples / 'range.c').read_text()
        safe = 'return offset <= total && count <= total - offset;'
        need(source.count(safe) == 1,
             'mutation target changed; review control')
        wrong = 'return (uint32_t)(offset + count) <= total;'
        mutant.write_text(source.replace(safe, wrong))
        run([tools['clang'], *FLAGS, str(mutant),
             '-o', str(tmp / 'mutant')], tmp)
        result = run([str(tmp / 'mutant')], tmp, expected=1)
        need('FAIL: range case ' in result.stderr and not result.stdout,
             'mutant failure was not a range rejection')
        say('PASS: C 9 cases and compiled arithmetic mutation rejected; '
            + version)
        if sanitizers:
            binary = tmp / 'range-sanitized'
            run([tools['clang'], *FLAGS, '-fsanitize=address,undefined',
                 '-fno-omit-frame-pointer', '-g', str(examples / 'range.c'),
                 '-o', str(binary)], tmp)
            result = run([str(binary)], tmp)
            need(result.stdout == 'PASS: 9 C range cases\n'
                 and not result.stderr,
                 'C sanitizer diagnostics/output')
            say('PASS: host C AddressSanitizer/UndefinedBehaviorSanitizer run')
    elif sanitizers:
        raise ValueError('--sanitizers requires clang and its host runtime')
    if tools['clang-format']:
        version = run([tools['clang-format'], '--version'], tmp).stdout.strip()
        config = str(ROOT / 'configs/clang-format.yaml')
        result = run([tools['clang-format'], '--style=file:' + config,
                      str(examples / 'range.c')], tmp)
        need(result.stdout == (examples / 'range.c').read_text(),
             'C formatting differs')
        say('PASS: C formatter configuration; ' + version)
    if tools['rustc']:
        run([tools['rustc'], '--edition=2021', '-D', 'warnings', '--test',
             str(examples / 'range.rs'), '-o', str(tmp / 'range-rust')],
            tmp, env=env)
        result = run([str(tmp / 'range-rust')], tmp, env=env)
        need('1 passed' in result.stdout, 'Rust test discovery/result')
        version = run([tools['rustc'], '--version'], tmp).stdout.strip()
        say('PASS: Rust test with 9 vectors; ' + version)
    if tools['rustfmt']:
        run([tools['rustfmt'], '--check', '--config-path',
             str(ROOT / 'configs/rustfmt.toml'),
             str(examples / 'range.rs')], tmp)
        version = run([tools['rustfmt'], '--version'], tmp).stdout.strip()
        say('PASS: Rust formatter configuration; ' + version)
    if tools['cargo'] and tools['cargo-clippy']:
        (examples / 'Cargo.toml').write_text(
            '[package]\nname = "aether-coding-pilot"\nversion = "0.0.0"\n'
            'edition = "2021"\n[lib]\npath = "range.rs"\n')
        version = run([tools['cargo'], 'clippy', '--version'],
                      tmp, env=env).stdout.strip()
        run([tools['cargo'], 'clippy', '--offline', '--tests',
             '--manifest-path',
             str(examples / 'Cargo.toml'), '--', '-D', 'warnings',
             '-W', 'clippy::undocumented_unsafe_blocks',
             '-W', 'clippy::unwrap_used',
             '-W', 'clippy::expect_used'], tmp, env=env)
        say('PASS: selected Rust Clippy checks with no dependencies; '
            + version)
    if tools['zig']:
        run([tools['zig'], 'fmt', '--check', str(examples / 'range.zig')], tmp)
        for mode in ('Debug', 'ReleaseSafe'):
            result = run([tools['zig'], 'test', str(examples / 'range.zig'),
                          '-O', mode,
                          '--cache-dir', str(tmp / 'zig-cache'),
                          '--global-cache-dir', str(tmp / 'zig-global')], tmp)
            need('All 1 tests passed' in result.stdout + result.stderr,
                 'Zig test discovery/result')
        version = run([tools['zig'], 'version'], tmp).stdout.strip()
        say('PASS: Zig format and 9 vectors in Debug/ReleaseSafe; ' + version)
    if tools['sh']:
        script = examples / 'arguments.sh'
        run([tools['sh'], '-n', str(script)], tmp)
        (tmp / 'literal.c').write_text('fixture\n')
        arguments = ['two words', '*.c', '-n', '%s', '$(touch CANARY)',
                     '`touch CANARY`', '', 'line one\nline two']
        result = run([tools['sh'], str(script), *arguments], tmp)
        need(result.stdout == ''.join(arg + '\n' for arg in arguments)
             and not result.stderr and not (tmp / 'CANARY').exists(),
             'shell argument boundary')
        need(run([tools['sh'], str(script)], tmp).stdout == '',
             'empty argv output')
        say('PASS: sh syntax, 8 literal arguments and empty argv')
    if tools['shellcheck']:
        config = '--rcfile=' + str(ROOT / 'configs/shellcheckrc')
        run([tools['shellcheck'], config, str(examples / 'arguments.sh')], tmp)
        bad = tmp / 'unquoted.sh'
        bad.write_text("#!/bin/sh\nprintf '%s\\n' $@\n")
        result = run([tools['shellcheck'], config, '--format=json', str(bad)],
                     tmp, expected=1)
        findings = json.loads(result.stdout)
        need(any(finding['code'] == 2068 for finding in findings),
             'ShellCheck quoting control not detected')
        say('PASS: ShellCheck profile and unquoted-argument control')
    if tools['make']:
        run([tools['make'], '-f', 'Makefile', 'check'], examples)
        say('PASS: host make explicit shell syntax phase')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--require-tools', action='store_true')
    parser.add_argument('--sanitizers', action='store_true')
    args = parser.parse_args()
    sys.dont_write_bytecode = True
    # Only this draft; never format upstream or pinned releases.
    for path in ROOT.rglob('*'):
        need(not path.is_symlink(), 'draft symlink: ' + str(path))
        if path.is_file() and '__pycache__' not in path.parts:
            raw = path.read_bytes()
            need(raw.endswith(b'\n') and b'\r' not in raw
                 and b'\x00' not in raw,
                 'non-text/LF/final-newline issue: ' + str(path))
            raw.decode('utf-8')
    python_cases()
    tools = find_tools()
    missing = [name for name, path in tools.items() if not path]
    for name in missing:
        say('NOT RUN: missing example tool ' + name)
    need(not args.require_tools or not missing,
         'required example tools missing: ' + ', '.join(missing))
    with tempfile.TemporaryDirectory(prefix='aether-coding-') as directory:
        check(Path(directory), tools, args.sanitizers)
    say('PASS: available coding draft host examples/checks; '
        'no native safety, full-rule conformance or adoption claim')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, subprocess.TimeoutExpired) as error:
        sys.exit('FAIL: ' + str(error))
