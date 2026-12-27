#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Host research only. Fixed source profiles, no source execution."""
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
from typing import NamedTuple

import source_store as store

VERSION = '0.1.0'

class Profile(NamedTuple):
    name: str
    root: str
    size: int
    digest: str


DASH = Profile('dash', 'dash-0.5.13.5', 261540,
               '40090101a2a491f13e901d3d48e90414f26634628b9bfff35ff540363c227a7d')
MAKE = Profile('make', 'make-4.4.1', 2348200,
               'dd16fb1d67bfab79a72f5e8390735c49e3e8e70b4945a15ab1f81ddb78658fb3')
TOYBOX = Profile('toybox', 'toybox-0.8.14', 3618474,
                 '827e4cdfd69f5da973e00e2a59b30b3c9857fb7fae74c362fd0b4f96be7929b0')
TOYBOX_PAX = {'comment': 'b7ec52ac35e075caffca5d330995d44e8dbfc8c3'}
TOYBOX_LINKS = {
    'tests/sha224sum.test': 'sha1sum.test',
    'tests/sha256sum.test': 'sha1sum.test',
    'tests/sha384sum.test': 'sha1sum.test',
    'tests/sha3sum.test': 'sha1sum.test',
    'tests/sha512sum.test': 'sha1sum.test',
    'www/index.html': 'about.html',
}
MAX_EXPANDED = 16 * 1024 * 1024
MAX_MEMBERS = 1024
MAX_FILE = 1024 * 1024


class IntakeError(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise IntakeError(message)


def read_archive(path, profile=DASH):
    with contextlib.ExitStack() as stack:
        parent, name = store.parent_dir(stack, path)
        fd = store.regular(stack, name, parent)
        require(os.fstat(fd).st_size == profile.size, 'Archive size mismatch.')
        chunks, total = [], 0
        while True:
            data = os.read(fd, min(store.CHUNK, profile.size - total + 1))
            if not data:
                break
            total += len(data)
            require(total <= profile.size, 'Archive grew beyond its pin.')
            chunks.append(data)
        data = b''.join(chunks)
        require(len(data) == profile.size and
                hashlib.sha256(data).hexdigest() == profile.digest,
                'Archive SHA256 or size mismatch.')
        return data


def archive_plan(compressed, profile=DASH):
    """Stdlib parses the format; this profile supplies strict intake policy."""
    with gzip.GzipFile(fileobj=io.BytesIO(compressed)) as stream:
        expanded = stream.read(MAX_EXPANDED + 1)
    require(len(expanded) <= MAX_EXPANDED, 'Gzip expansion exceeds budget.')
    return tar_plan(expanded, profile)


def tar_plan(expanded, profile=DASH):
    require(len(expanded) <= MAX_EXPANDED, 'Tar bytes exceed budget.')
    entries, names, folded, total = [], {}, set(), 0
    expected_links = TOYBOX_LINKS if profile is TOYBOX else {}
    expected_pax = TOYBOX_PAX if profile is TOYBOX else {}
    links = {}
    with tarfile.open(fileobj=io.BytesIO(expanded), mode='r:') as archive:
        for member in archive:
            require(len(entries) + len(links) < MAX_MEMBERS, 'Member count exceeds budget.')
            require(member.type in (tarfile.REGTYPE, tarfile.AREGTYPE,
                                    tarfile.DIRTYPE, tarfile.SYMTYPE), 'Unsupported member type.')
            require(member.pax_headers == expected_pax and member.sparse is None,
                    'Extended or sparse member rejects.')
            require(not member.mode & 0o7000, 'Special permission bits reject.')
            name = member.name
            if member.isdir() and name.endswith('/'):
                name = name[:-1]
            require(0 < len(name) <= 240 and
                    all(32 <= ord(c) < 127 for c in name) and '\\' not in name,
                    'Invalid member name.')
            parts = name.split('/')
            require(len(parts) <= 16 and parts[0] == profile.root and
                    all(p not in ('', '.', '..') and len(p) <= 64
                        for p in parts), 'Invalid member path.')
            require(name not in names and name.casefold() not in folded,
                    'Duplicate or case-colliding member.')
            relative = '/'.join(parts[1:])
            limit = MAX_FILE
            if profile is TOYBOX and relative == 'www/toycans.png':
                limit = 1273196
            require(0 <= member.size <= limit,
                    'Member size exceeds budget.')
            total += member.size
            require(total <= MAX_EXPANDED, 'Total content exceeds budget.')
            names[name] = member.isdir()
            folded.add(name.casefold())
            if member.issym():
                require(member.size == 0 and expected_links.get(relative) == member.linkname,
                        'Unexpected symbolic link.')
                links[relative] = member.linkname
                continue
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
    require(names.get(profile.root) is True, 'Missing root directory.')
    for name in names:
        parts = name.split('/')
        for count in range(1, len(parts)):
            require(names.get('/'.join(parts[:count])) is True,
                    'Missing directory or file ancestor.')
    require(links == expected_links, 'Missing symbolic link.')
    for path, target in links.items():
        sibling = path.rsplit('/', 1)[0] + '/' + target
        require(sibling not in links and names.get(profile.root + '/' + sibling) is False,
                'Link target must be a regular sibling.')
    return entries, links


def entry_parent(stack, root, parts):
    fd = root
    for part in parts[:-1]:
        fd = store.directory(stack, part, fd, private=True)
    return fd, parts[-1]


def materialize(plan, private_parent, profile=DASH):
    entries, links = plan
    # The caller must have obtained a complete validated plan before this point.
    with contextlib.ExitStack() as stack:
        parent, name = store.parent_dir(stack, private_parent)
        parent = store.directory(stack, name, parent, private=True)
        child = profile.name + '-intake-' + secrets.token_hex(8)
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
            # Links are last. Never descend into or open an archive link.
            for path, target in sorted(links.items()):
                with contextlib.ExitStack() as entry_stack:
                    parent_fd, leaf = entry_parent(entry_stack, source, path.split('/'))
                    os.symlink(target, leaf, dir_fd=parent_fd)
                rows.append({'path': path, 'link': target})
            receipt = {'schema': 'origins-' + profile.name + '-research-intake-v1',
                       'status': 'research-only', 'directory': destination,
                       'archive_sha256': profile.digest,
                       'archive_size': profile.size, 'members': rows,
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


def prepare(archive, private_parent, profile=DASH):
    data = read_archive(archive, profile)
    return materialize(archive_plan(data, profile), private_parent, profile)


def main(arguments, profile, help_text):
    if arguments == ['--help']:
        print(help_text, end='')
        return 0
    if arguments == ['--version']:
        print('origins-prepare-' + profile.name + ' ' + VERSION + ' (host research)')
        return 0
    if len(arguments) != 2 or any(a.startswith('--') for a in arguments):
        print('[BLOCKED] ORIGINS-USAGE: See --help.', file=sys.stderr)
        return 64
    try:
        os.umask(0o077)
        receipt = prepare(*arguments, profile=profile)
        print(json.dumps(receipt, sort_keys=True, separators=(',', ':')))
        return 0
    except (IntakeError, store.StoreError, tarfile.TarError,
            gzip.BadGzipFile, EOFError, zlib.error) as error:
        print('[BLOCKED] ORIGINS-' + profile.name.upper() + '-INTAKE: ' + ascii(str(error)),
              file=sys.stderr)
        return 2
    except OSError as error:
        print('[FAILED] ORIGINS-IO-ERROR: ' + ascii(str(error)), file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print('[CANCELLED] ORIGINS-INTERRUPTED: Inspect retained state.',
              file=sys.stderr)
        return 130
