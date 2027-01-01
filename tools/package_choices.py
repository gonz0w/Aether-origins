#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Inspect local draft choices. No recipe evaluation or package operations."""
from contextlib import ExitStack
import errno
import hashlib
import json
import os
from pathlib import Path
import re
import sys

import source_store as store

PACKAGES = Path(__file__).resolve().parents[1] / 'packages'
CATALOG = '1c2f6c721fd8b504ab45d4853e3305e58e1ef6d661950c9a2110fe4b9e1b1e0b'
TOKEN = re.compile('[a-z0-9][a-z0-9._-]{0,63}')
SHA = re.compile('[0-9a-f]{64}')
HELP = """Preview one Origins package and an optional ordered patch series.
Usage: python3 -B tools/package_choices.py PACKAGE [OPTIONS]
       python3 -B tools/package_choices.py --help | --version
Packages: base/dash, base/make, base/toybox, base/toybox-dev, base/wc, base/lz4, base/xxhash,
          base/bzip2, base/gzip, base/xz, base/zstd,
          base/patch, base/diffutils, base/sed, base/m4,
          base/grep, base/findutils, base/gawk, base/less, base/tree, base/coreutils, base/bash,
          base/tar, base/libarchive, base/libzip,
          base/pkgconf, base/ninja, base/autoconf, base/automake, base/libtool,
          base/flex, base/bison, base/gperf, base/re2c,
          base/expat, base/jsoncpp, base/libyaml, base/utf8proc,
          base/jq, base/oniguruma, base/time, base/which,
          base/ncurses, base/zsh, base/mawk,
          base/brotli, base/nghttp2, base/nghttp3,
          base/pcre2, base/sqlite, base/libxml2, base/libevent, base/libuv,
          base/libffi, base/mpdecimal,
          base/gmp, base/mpfr, base/libmpc,
          base/libiconv, base/libunistring,
          base/libidn2,
          base/libpsl, base/libxslt,
          base/popt, base/logrotate, base/libpipeline,
          base/libmd, base/libbsd,
          base/libestr, base/libfastjson, base/libgpg-error, base/librelp, base/nettle,
          base/attr, base/acl,
          base/tmux, base/libedit,
          base/bc,
          base/parallel, base/zsh-completions,
          base/gdbm, base/libb2,
          base/libtasn1, base/libcbor,
          base/hwdata, base/smartmontools,
          base/python-packaging, base/python-pyproject-hooks,
          base/python-build, base/python-installer,
          base/python-flit-core, base/meson,
          base/python-setuptools,
          base/tzcode, base/tzdata,
          base/ngtcp2,
          base/rhash,
          base/fzf, base/shfmt,
          base/direnv, base/yq,
          base/ripgrep, base/fd,
          base/bat, base/eza,
          base/hyperfine, base/procs, base/bottom, base/dust,
          base/duf, base/rclone,
          desktop/xorg-server, desktop/xtrans
Options:
  --profile default|lean     Lean omits optional docs. Default keeps them.
  --use=+FLAG,-FLAG          Override supported flags once, comma-separated.
  --overlay FILE SHA256      Absolute series file and independently pinned hash.
Examples:
  python3 -B tools/package_choices.py base/make --use=-docs,+grep-status
  python3 -B tools/package_choices.py base/dash --profile lean --use=+docs
Output: origins-choices-v1 JSON. Vanilla by default. No apply or install.
See packages/CHOICES.md for flags, series format and recovery.
"""


class Usage(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise ValueError(message)


def identity(value):
    encoded = json.dumps(value, sort_keys=True, separators=(',', ':')) + '\n'
    return hashlib.sha256(encoded.encode('ascii')).hexdigest()


def read(path, limit, expected):
    with ExitStack() as stack:
        parent, name = store.parent_dir(stack, str(path))
        fd = store.regular(stack, name, parent)
        with os.fdopen(fd, 'rb', closefd=False) as stream:
            data = stream.read(limit + 1)
    require(0 < len(data) <= limit, 'Empty or oversized input ' + Path(path).name)
    require(hashlib.sha256(data).hexdigest() == expected,
            'SHA-256 mismatch for ' + Path(path).name)
    return data


def unique(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), 'Duplicate JSON field.')
    return obj


def series(path, pin, base, base_hash):
    raw = read(path, 8192, pin)
    record = json.loads(raw.decode('ascii'), object_pairs_hook=unique)
    fields = {'schema', 'owner', 'name', 'package', 'version', 'base_sha256', 'patches'}
    require(isinstance(record, dict) and set(record) == fields and
            record['schema'] == 'origins-overlay-v1', 'Invalid overlay fields or version.')
    require(record['package'] == base['package'] and record['version'] == base['version']
            and record['base_sha256'] == base_hash, 'Overlay requires a different base.')
    for key in ('owner', 'name'):
        require(isinstance(record[key], str) and TOKEN.fullmatch(record[key]),
                'Invalid overlay owner or name.')
    require(record['owner'] != 'base', 'Reserved overlay owner.')
    patches = record['patches']
    require(isinstance(patches, list) and 1 <= len(patches) <= 16,
            'An overlay requires 1 to 16 ordered patches.')
    names, hashes = set(), set()
    for row in patches:
        require(isinstance(row, dict) and set(row) == {'file', 'sha256', 'license'}
                and all(isinstance(value, str) for value in row.values()), 'Invalid patch fields.')
        name, digest = row['file'], row['sha256']
        require(TOKEN.fullmatch(name) and name.endswith('.patch') and SHA.fullmatch(digest)
                and re.fullmatch('[A-Za-z0-9][A-Za-z0-9.+-]{0,63}', row['license']),
                'Invalid patch filename, digest or license label.')
        require(name not in names and digest not in hashes, 'Repeated patch name or bytes.')
        names.add(name)
        hashes.add(digest)
        read(Path(path).with_name(name), 1048576, digest)
    return dict(owner=record['owner'], name=record['name'], sha256=pin), patches


def options(args):
    profile, flags, overlay = None, None, None
    while args:
        arg, *args = args
        if arg == '--profile' and profile is None and args and args[0] in ('default', 'lean'):
            profile, *args = args
        elif arg.startswith('--use=') and flags is None and 6 < len(arg) <= 262:
            flags = arg[6:].split(',')
        elif arg == '--overlay' and overlay is None and len(args) >= 2:
            path, pin, *args = args
            if not path.startswith('/') or not SHA.fullmatch(pin):
                raise Usage('Expected an absolute overlay file and lowercase SHA-256.')
            overlay = path, pin
        else:
            raise Usage('Invalid or repeated option. See --help.')
    return profile or 'default', flags or [], overlay


def preview(package, args):
    profile, flags, overlay = options(args)
    catalog = json.loads(read(PACKAGES / 'choices.json', 128 * 1024, CATALOG), object_pairs_hook=unique)
    if package not in catalog:
        raise Usage('Unknown draft package. See --help.')
    row = catalog[package]
    directory = PACKAGES / package / row['version']
    for name, digest in row['inputs'].items():
        root = PACKAGES if name.startswith('base/') else directory
        data = read(root / name, 65536, digest)
        if name == 'source.kv':
            # Only the byte-pinned deferred records reach this point.
            source = dict(line.split('=', 1) for line in data.decode('ascii').splitlines())
    base = dict(package=package, version=row['version'], inputs=row['inputs'], fixed=row['fixed'])
    base_hash = identity(base)

    values = row['defaults'].copy()
    reasons = dict.fromkeys(values, 'default')
    if profile == 'lean' and 'docs' in values:
        values['docs'], reasons['docs'] = 'no', 'profile'
    for flag in flags:
        name = flag[1:]
        if flag[:1] not in ('+', '-') or name not in values:
            raise Usage('Unsupported flag for ' + package + '. Choices: ' +
                        (', '.join(values) or 'none') + '.')
        if reasons[name] == 'explicit':
            raise Usage('Repeated choice for ' + name + '.')
        values[name], reasons[name] = ('yes' if flag[0] == '+' else 'no'), 'explicit'

    env = {'ORIGINS_DOCS': values['docs']} if 'docs' in values else {}
    for feature in ('threads', 'dispatch', 'recover', 'small', 'merge', 'i18n', 'changeword', 'lint', 'secure', 'zlib', 'pselect', 'decnum', 'terminfo'):
        if feature in values:
            env['ORIGINS_' + feature.upper()] = values[feature]
    selected = dict(base, environment=env, options=values, patches=[])
    if 'correction' in row:
        patch = row['correction']
        if values[Path(patch['file']).stem] == 'yes':
            require(not overlay, 'Choose a single patch series or a named correction.')
            read(directory / patch['file'], 1048576, patch['sha256'])
            selected['patches'] = [patch]
    if overlay:
        selected['overlay'], selected['patches'] = series(*overlay, base, base_hash)
    decisions = {k: {'default': row['defaults'][k], 'value': v, 'from': reasons[k]}
                 for k, v in values.items()}
    return dict(schema='origins-choices-v1', status='preview-only', profile=profile,
                source=source, modification='patches-selected' if selected['patches'] else 'vanilla',
                base_sha256=base_hash, decisions=decisions, selection=selected,
                selection_sha256=identity(selected))


def main(args):
    if args == ['--help']:
        print(HELP, end='')
    elif args == ['--version']:
        print('Origins package choices 1.0')
    else:
        try:
            if not args:
                raise Usage('Expected a package. See --help.')
            result = preview(args[0], args[1:])
        except Usage as exc:
            print('[FAILED] ' + str(exc), file=sys.stderr)
            return 64
        except (ValueError, RecursionError, store.StoreError) as exc:
            print('[BLOCKED] ' + ascii(str(exc)) + ' Check the package and overlay pins.',
                  file=sys.stderr)
            return 2
        except OSError as exc:
            blocked = exc.errno in (errno.ENOENT, errno.ENOTDIR, errno.ELOOP, errno.ENAMETOOLONG)
            print('[BLOCKED]' if blocked else '[FAILED]', 'Cannot read a required input.',
                  ascii(str(exc)), 'Check the files and permissions.', file=sys.stderr)
            return 2 if blocked else 1
        print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv[1:]))
    except KeyboardInterrupt:
        print('[CANCELLED] Preview interrupted.', file=sys.stderr)
        sys.exit(130)
