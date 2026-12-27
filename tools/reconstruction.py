# SPDX-License-Identifier: BSD-2-Clause
"""Offline regular-file tree comparison. See docs/contracts/SOURCE-CONFIDENCE.md."""
from collections import defaultdict
import hashlib
import re
import tarfile
from typing import NamedTuple
import zlib

from package_choices import require

MAX_COMPRESSED = 4 * 1024 * 1024
MAX_EXPANDED = 16 * 1024 * 1024
MAX_MEMBERS = 1024
MAX_FILE = 1024 * 1024
BLOCK = tarfile.BLOCKSIZE


class Entry(NamedTuple):
    mode: int
    data: bytes | None  # None denotes an explicit directory.


def sha(data):
    return hashlib.sha256(data).hexdigest()


def expand(data, digest):
    require(type(data) is bytes and 0 < len(data) <= MAX_COMPRESSED,
            'archive size')
    require(sha(data) == digest, 'archive digest')
    stream = zlib.decompressobj(16 + zlib.MAX_WBITS)
    try:
        raw = stream.decompress(data, MAX_EXPANDED + 1)
    except zlib.error as exc:
        raise ValueError('invalid gzip') from exc
    require(len(raw) <= MAX_EXPANDED, 'expansion limit')
    require(stream.eof and not stream.unused_data, 'incomplete or extra gzip')
    return raw


def header(block):
    try:
        member = tarfile.TarInfo.frombuf(block, 'ascii', 'strict')
    except (tarfile.HeaderError, UnicodeError) as exc:
        raise ValueError('invalid tar header') from exc
    # TarInfo may trim slashes, truncate at NUL or reinterpret a file
    # as a directory. Reject ambiguous encodings before comparing paths.
    name = block[:100].rstrip(b'\0')
    prefix = block[345:500].rstrip(b'\0')
    if prefix:
        name = prefix + b'/' + name
    suffix = b'/' if member.isdir() else b''
    require(block[257:265] in (tarfile.POSIX_MAGIC, bytes(8))
            and member.type == block[156:157]
            and name == member.name.encode('ascii') + suffix,
            'ambiguous header')
    return member


def inspect(data, digest, root, revision=None):
    """Inspect a single pinned tar stream in memory with explicit directories."""
    raw = expand(data, digest)
    require(re.fullmatch('[a-zA-Z0-9][a-zA-Z0-9._-]{0,95}', root),
            'invalid root')
    pos = 0
    if revision is not None:
        require(re.fullmatch('[0-9a-f]{40}', revision), 'invalid revision')
        marker = f'52 comment={revision}\n'.encode()
        first = header(raw[:BLOCK])
        require(first.type == tarfile.XGLTYPE and first.size == len(marker)
                and raw[BLOCK:2*BLOCK] == marker.ljust(BLOCK, b'\0'),
                'unexpected revision header')
        pos = 2 * BLOCK

    entries, folded = {}, set()
    while pos < len(raw) and any(raw[pos:pos+BLOCK]):
        require(len(entries) < MAX_MEMBERS, 'member count')
        member = header(raw[pos:pos+BLOCK])
        pos += BLOCK
        directory = member.type == tarfile.DIRTYPE
        require(directory or member.type in (tarfile.REGTYPE, tarfile.AREGTYPE),
                'unsupported type')
        require(not member.linkname and 0 <= member.size <= MAX_FILE
                and (not directory or member.size == 0), 'link or size')
        parts = member.name.split('/')
        require(len(member.name) <= 240 and len(parts) <= 16
                and parts[0] == root and all(
                    re.fullmatch('[A-Za-z0-9._~+-]{1,64}', p)
                    and p not in ('.', '..') for p in parts[1:]), 'invalid path')
        path = '/'.join(parts[1:])
        require(path.lower() not in folded, 'duplicate or case collision')
        folded.add(path.lower())
        modes = (0o755,) if directory else (0o644, 0o755)
        # Git archive sets group write. Require the whole profile exactly.
        extra = 0o020 if revision is not None else 0
        require(member.mode in {m | extra for m in modes}, 'unexpected mode')
        end = pos + member.size
        following = end + (-end % BLOCK)
        require(following <= len(raw) and not any(raw[end:following]),
                'truncated body or nonzero padding')
        entries[path] = Entry(member.mode, None if directory else raw[pos:end])
        pos = following

    require(len(raw) % BLOCK == 0 and len(raw) - pos >= 2 * BLOCK,
            'missing tar terminator')
    require(not any(raw[pos:]), 'trailing data')
    require('' in entries and entries[''].data is None, 'missing root')
    for path in entries:
        parent = path.rpartition('/')[0]
        require(parent in entries and entries[parent].data is None,
                'missing directory ancestor')
    return entries


def object_id(kind, data):
    # Legacy Git object addressing only. All evidence pins use SHA-256.
    prefix = f'{kind} {len(data)}\0'.encode('ascii')
    return hashlib.sha1(prefix + data, usedforsecurity=False).hexdigest()


def tree_id(entries):
    """Recreate Git tree serialization, including directory sort order."""
    return git_tree({path: ('040000' if data is None else
                            '100755' if mode & 0o100 else '100644', data)
                     for path, (mode, data) in entries.items() if path})


def git_tree(entries):
    """Hash reviewed Git-mode entries, including inert link text, without a root row."""
    children = defaultdict(list)
    for path, (mode, data) in entries.items():
        parent, _, name = path.rpartition('/')
        require(name and (not parent or entries.get(parent) == ('040000', None)), 'Git ancestor')
        require((mode == '040000' and data is None) or
                (mode in ('100644', '100755', '120000') and isinstance(data, bytes)), 'Git mode')
        children[parent].append((name, path))

    def visit(folder):
        records = []
        for name, path in children[folder]:
            mode, data = entries[path]
            if data is None:
                key, oid = name + '/', visit(path)
            else:
                key = name
                oid = object_id('blob', data)
            record = f"{mode.lstrip('0')} {name}\0".encode('ascii') + bytes.fromhex(oid)
            records.append((key, record))
        return object_id('tree', b''.join(r for _, r in sorted(records)))

    return visit('')


def inventory(entries):
    return {p: dict(mode=f'{mode:04o}', sha256=sha(data) if data is not None else None)
            for p, (mode, data) in entries.items()}


def compare(reference, release, expected_tree):
    """Compare inspected Git export and release, recording all original modes."""
    require(reference[''].mode == 0o775 and release[''].mode == 0o755,
            'expected Git export then release')
    root = tree_id(reference)
    require(root == expected_tree, 'reference tree identity')
    common = reference.keys() & release.keys()
    changed = sorted(p for p in common if
                     reference[p].mode != (release[p].mode | 0o020)
                     or reference[p].data != release[p].data)
    same = sum(release[p].data is not None for p in common - set(changed))
    return dict(decision='hold', tree=root, release_tree=tree_id(release),
                reference=inventory(reference), release=inventory(release),
                same=same, changed=changed,
                reference_only=sorted(reference.keys() - release.keys()),
                release_only=sorted(release.keys() - reference.keys()))
