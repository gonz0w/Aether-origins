#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Prepare only the pinned dash source for host research; never executes it."""
import contextlib
import gzip
import hashlib
import io
import json
import os
import secrets
import sys
import tarfile
import zlib

import source_store as store

VERSION = '0.1.0'
ARCHIVE_SHA256 = '40090101a2a491f13e901d3d48e90414f26634628b9bfff35ff540363c227a7d'
ARCHIVE_SIZE = 261540
ARCHIVE_ROOT = 'dash-0.5.13.5'
MAX_EXPANDED = 16 * 1024 * 1024
MAX_MEMBERS = 1024
MAX_FILE = 1024 * 1024
HELP = '''Prepare the pinned dash archive in a fresh private research directory.
Usage: python3 tools/prepare_dash.py ARCHIVE PRIVATE_PARENT
       python3 tools/prepare_dash.py --help | --version
Requires an existing owned mode0700 physical absolute parent, without links.
Accepts only dash0.5.13.5's existing SHA256/size. No network or source execution.
Success prints a research-only JSON receipt; failure retains owned partial output.
No signer enrollment, safe hostile-writer sandbox, build or native SDK claim.
See docs/contracts/DASH-INTAKE.md.
'''


class IntakeError(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise IntakeError(message)


def read_archive(path):
    with contextlib.ExitStack() as stack:
        parent, name = store.parent_dir(stack, path)
        fd = store.regular(stack, name, parent)
        require(os.fstat(fd).st_size == ARCHIVE_SIZE, 'Archive size mismatch.')
        chunks, total = [], 0
        while True:
            data = os.read(fd, min(store.CHUNK, ARCHIVE_SIZE - total + 1))
            if not data:
                break
            total += len(data)
            require(total <= ARCHIVE_SIZE, 'Archive grew beyond its pin.')
            chunks.append(data)
        data = b''.join(chunks)
        require(len(data) == ARCHIVE_SIZE and
                hashlib.sha256(data).hexdigest() == ARCHIVE_SHA256,
                'Archive SHA256 or size mismatch.')
        return data


def archive_plan(compressed):
    """Stdlib parses the format; this profile supplies strict intake policy."""
    with gzip.GzipFile(fileobj=io.BytesIO(compressed)) as stream:
        expanded = stream.read(MAX_EXPANDED + 1)
    require(len(expanded) <= MAX_EXPANDED, 'Gzip expansion exceeds budget.')
    return tar_plan(expanded)


def tar_plan(expanded):
    require(len(expanded) <= MAX_EXPANDED, 'Tar bytes exceed budget.')
    entries, names, folded, total = [], {}, set(), 0
    with tarfile.open(fileobj=io.BytesIO(expanded), mode='r:') as archive:
        for member in archive:
            require(len(entries) < MAX_MEMBERS, 'Member count exceeds budget.')
            require(member.type in (tarfile.REGTYPE, tarfile.AREGTYPE,
                                    tarfile.DIRTYPE), 'Unsupported member type.')
            require(not member.pax_headers and member.sparse is None,
                    'Extended or sparse member rejects.')
            require(not member.mode & 0o7000, 'Special permission bits reject.')
            name = member.name
            if member.isdir() and name.endswith('/'):
                name = name[:-1]
            require(0 < len(name) <= 240 and
                    all(32 <= ord(c) < 127 for c in name) and '\\' not in name,
                    'Invalid member name.')
            parts = name.split('/')
            require(len(parts) <= 16 and parts[0] == ARCHIVE_ROOT and
                    all(p not in ('', '.', '..') and len(p) <= 64
                        for p in parts), 'Invalid member path.')
            require(name not in names and name.casefold() not in folded,
                    'Duplicate or case-colliding member.')
            require(member.size >= 0 and member.size <= MAX_FILE,
                    'Member size exceeds budget.')
            total += member.size
            require(total <= MAX_EXPANDED, 'Total content exceeds budget.')
            names[name] = member.isdir()
            folded.add(name.casefold())
            if member.isdir():
                require(member.size == 0, 'Directory with data rejects.')
                data, mode = b'', 0o700
            else:
                stream = archive.extractfile(member)
                require(stream is not None, 'Missing member content.')
                with stream:
                    data = stream.read(member.size + 1)
                require(len(data) == member.size, 'Truncated member content.')
                mode = 0o700 if member.mode & 0o100 else 0o600
            entries.append((parts[1:], data, mode, member.isdir()))
        require(not any(expanded[archive.offset:]),
                'Nonzero unconsumed tar data rejects.')
    require(names.get(ARCHIVE_ROOT) is True, 'Missing root directory.')
    for name in names:
        parts = name.split('/')
        for count in range(1, len(parts)):
            require(names.get('/'.join(parts[:count])) is True,
                    'Missing directory or file ancestor.')
    return entries


def entry_parent(stack, root, parts):
    fd = root
    for part in parts[:-1]:
        fd = store.directory(stack, part, fd, private=True)
    return fd, parts[-1]


def materialize(entries, private_parent):
    # The caller must have obtained a complete validated plan before this point.
    with contextlib.ExitStack() as stack:
        parent, name = store.parent_dir(stack, private_parent)
        parent = store.directory(stack, name, parent, private=True)
        child = 'dash-intake-' + secrets.token_hex(8)
        os.mkdir(child, 0o700, dir_fd=parent)
        destination = private_parent + '/' + child
        try:
            root = store.directory(stack, child, parent, private=True)
            os.mkdir('source', 0o700, dir_fd=root)
            source = store.directory(stack, 'source', root, private=True)
            rows = []
            for parts, data, mode, is_directory in sorted(
                    entries, key=lambda row: (not row[3], len(row[0]), row[0])):
                if not parts:
                    continue  # Archive root maps to the private source directory.
                with contextlib.ExitStack() as entry_stack:
                    parent_fd, leaf = entry_parent(entry_stack, source, parts)
                    if is_directory:
                        os.mkdir(leaf, 0o700, dir_fd=parent_fd)
                    else:
                        fd = store.hold(entry_stack, os.open(
                            leaf, os.O_WRONLY | os.O_CREAT | os.O_EXCL |
                            os.O_NOFOLLOW, 0o600, dir_fd=parent_fd))
                        store.write_all(fd, data)
                        os.fchmod(fd, mode)
                rows.append({'path': '/'.join(parts), 'directory': is_directory,
                             'mode': oct(mode), 'size': len(data),
                             'sha256': hashlib.sha256(data).hexdigest()})
            receipt = {'schema': 'origins-dash-research-intake-v1',
                       'status': 'research-only', 'directory': destination,
                       'archive_sha256': ARCHIVE_SHA256,
                       'archive_size': ARCHIVE_SIZE, 'members': rows,
                       'source_authority': 'not-enrolled', 'sdk': 'unbound'}
            payload = (json.dumps(receipt, sort_keys=True,
                                  separators=(',', ':')) + '\n').encode('ascii')
            with contextlib.ExitStack() as receipt_stack:
                fd = store.hold(receipt_stack, os.open(
                    'receipt.pending', os.O_WRONLY | os.O_CREAT | os.O_EXCL |
                    os.O_NOFOLLOW, 0o600, dir_fd=root))
                store.write_all(fd, payload)
            # Fresh owned root: no existing destination and no untrusted writer.
            os.rename('receipt.pending', 'receipt.json',
                      src_dir_fd=root, dst_dir_fd=root)
            return receipt
        except BaseException:
            print('[RETAINED] ' + ascii(destination), file=sys.stderr)
            raise


def prepare(archive, private_parent):
    return materialize(archive_plan(read_archive(archive)), private_parent)


def main(arguments):
    if arguments == ['--help']:
        print(HELP, end='')
        return 0
    if arguments == ['--version']:
        print('origins-prepare-dash ' + VERSION + ' (host research)')
        return 0
    if len(arguments) != 2 or any(a.startswith('--') for a in arguments):
        print('[BLOCKED] ORIGINS-USAGE: See --help.', file=sys.stderr)
        return 64
    try:
        os.umask(0o077)
        receipt = prepare(*arguments)
        print(json.dumps(receipt, sort_keys=True, separators=(',', ':')))
        return 0
    except (IntakeError, store.StoreError, tarfile.TarError,
            gzip.BadGzipFile, EOFError, zlib.error) as error:
        print('[BLOCKED] ORIGINS-DASH-INTAKE: ' + ascii(str(error)),
              file=sys.stderr)
        return 2
    except OSError as error:
        print('[FAILED] ORIGINS-IO-ERROR: ' + ascii(str(error)), file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print('[CANCELLED] ORIGINS-INTERRUPTED: Inspect retained state.',
              file=sys.stderr)
        return 130


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
