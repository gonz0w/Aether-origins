# SPDX-License-Identifier: BSD-2-Clause
"""Offline CPython 3.14.11 content derivation. No extraction or authority."""
import hashlib
import io
import json
from pathlib import Path
import re
import sys
import tarfile
import textwrap
import zlib

from package_choices import read, require, unique
from reconstruction import git_tree, header as original_header, object_id, sha

REV = '28de0e370c679378fe11ef1de8aecc6df1329e99'
TREE = '2e127be9b656f3c0e3181a9b3fd4a46a3153df0b'
TAG = '6420fbb94085c287032273048a8894732872529b'
TIME = 1796732655
ROOT = 'Python-3.14.11'
SOURCE = 'f5ef0f2eee3292c1f4bc08318f5325fa1fbb050d1f1182ec44f261492281a1c4'
MIRROR = 'b59a5053f0153f70c0f04b2a720311a667b00f356f3d4ecd37bbeb5426e7a715'
EXPORT = '5b3c84ef1a7e36365dfefcd5fb3ef330f5d33817c46cf1059d62940db9267945'
LINKS = {'Misc/mypy/' + n: '../../Lib/' + n
         for n in ('_colorize.py', '_pyrepl', 'token.py', 'tomllib')}


def expand(data, size):
    stream = zlib.decompressobj(31)
    raw = stream.decompress(data, size + 1)
    require(len(raw) == size and stream.eof and not stream.unused_data, 'gzip framing or size')
    return raw


def members(raw, github):
    """Only for the two individually pinned exports. Never resolve a link."""
    prefix = 'cpython-' + REV
    result, folded = {}, set()
    modes = ({0o664: '100644', 0o775: '100755'} if github
             else {0o100644: '100644', 0o100755: '100755'})
    root_seen = False
    with tarfile.open(fileobj=io.BytesIO(raw), mode='r:') as stream:
        for item in stream:
            block = raw[item.offset_data - 512:item.offset_data]
            base = original_header(block)
            end = item.offset_data + item.size
            require(base.name == item.name and base.type == item.type and base.size == item.size
                    and block[157:257].rstrip(b'\0') == item.linkname.encode('ascii')
                    and not any(raw[end:end + (-end % 512)]), 'ambiguous member')
            path = item.name
            require(len(result) < 5800 and 0 <= item.size <= 4289021 and not item.sparse,
                    'member bounds')
            if github:
                require(item.pax_headers == {'comment': REV} and path.partition('/')[0] == prefix,
                        'unexpected Git export')
                path = path.partition('/')[2]
                if not path:
                    require(not root_seen and not result and item.isdir() and not item.linkname
                            and item.mode == 0o775 and not item.size and item.offset == 1024, 'Git root')
                    root_seen = True
                    continue
                require(root_seen, 'missing Git root')
            else:
                require(item.pax_headers.keys() <= {'mtime'}, 'mirror metadata')
            require(re.fullmatch(r'[a-zA-Z0-9_ .+~/@-]{1,99}', path)
                    and all(p not in ('', '.', '..') for p in path.split('/'))
                    and path.lower() not in folded, 'unsafe or duplicate path')
            folded.add(path.lower())
            parent = path.rpartition('/')[0]
            require(not parent or result.get(parent) == ('040000', None), 'missing ancestor')
            if item.issym():
                require(LINKS.get(path) == item.linkname and not item.size
                        and item.mode == (0o777 if github else 0o100644), 'unexpected link')
                result[path] = ('120000', item.linkname.encode())
            elif item.isdir():
                require(item.mode == (0o775 if github else 0o40755)
                        and not item.size and not item.linkname, 'directory')
                result[path] = ('040000', None)
            else:
                require(item.type == tarfile.REGTYPE and item.mode in modes
                        and not item.linkname, 'unexpected file')
                data = stream.extractfile(item).read(item.size + 1)
                require(len(data) == item.size, 'short member')
                result[path] = (modes[item.mode], data)
        require(len(raw) % 512 == 0 and len(raw) - stream.offset >= 1024
                and not any(raw[stream.offset:]), 'tar terminator')
    require(result, 'empty export')
    return result


def checkout(rows, tree):
    require(git_tree(rows) == tree, 'Git tree mismatch')
    # Exact DOS patterns reviewed in this tree's .gitattributes.
    result = dict(rows)
    for path, (mode, data) in rows.items():
        if path in ('PC/readme.txt', 'PCbuild/readme.txt') or re.search(
                r'\.(bat|proj|props|ps1|sln|vcxproj[^/]*)$', path):
            require(mode in ('100644', '100755') and b'\r\n' not in data, 'DOS input')
            result[path] = (mode, data.replace(b'\n', b'\r\n'))
    return result


def wrap(body, bullet=False):
    # Format the pinned records with stable 76-column paragraph wrapping.
    out = []
    literal = False
    for paragraph in body.rstrip().split('\n\n'):
        first = ('  ' if out else '- ') if bullet else ''
        rest = '  ' if bullet else ''
        if literal or paragraph.startswith(('* ', '- ', '1. ', '#. ')):
            paragraph = first + paragraph.replace('\n', '\n' + rest)
        else:
            for step in range(2):
                if step:
                    paragraph = paragraph.removeprefix('- ' if bullet else '')
                paragraph = textwrap.fill(paragraph.strip(), width=76, initial_indent=first,
                                          subsequent_indent=rest, break_on_hyphens=False,
                                          break_long_words=False)
        out.append(paragraph)
        literal = paragraph.endswith('::')
    return '\n\n'.join(out).rstrip() + '\n'


def version(name):
    match = re.fullmatch(r'(3\.\d+\.\d+)(?:(a|b|rc)(\d+))?', name)
    require(match, 'version')
    base, stage, index = match.groups()
    stages = ('a', 'b', 'rc', None)
    order = stages.index(stage)
    label = ('alpha', 'beta', 'release candidate', 'final')[order]
    return (*map(int, base.split('.')), order, int(index or 0)), (
        base + ' ' + label + (' ' + index if index else ''))


def news(sources):
    """Derive the historical news text solely from release fragments."""
    output = ['+++++++++++\nPython News\n+++++++++++']
    for _, label, data in sorted([(*version(n), v) for n, v in sources.items()], reverse=True):
        heading = f"What's New in Python {label}?"
        section = None
        records = re.split(r'^\.\.$', data.decode(), flags=re.M)
        for i, record in enumerate(records):
            header, _, body = record.strip().partition('\n\n')
            require(body, 'missing news body')
            meta = unique([line.removeprefix('.. ').split(': ', 1) for line in header.splitlines()])
            if not i:
                require('release date' in meta, 'missing news date')
                output.extend(['', heading, '=' * len(heading), '', '*Release date: ' +
                               meta['release date'] + '*', ''])
            body = wrap(body)
            if 'no changes' in meta:
                require(len(records) == 1, 'ambiguous news')
                output.extend([body, ''])
                continue
            require('section' in meta, 'missing news section')
            if section != meta['section']:
                section = meta['section']
                output.extend([section, '-' * len(section), ''])
            require(('gh-issue' in meta) != ('bpo' in meta), 'news issue')
            key = 'gh-issue' if 'gh-issue' in meta else 'bpo'
            number = int(meta[key])
            issue = ('gh-' if key == 'gh-issue' else 'bpo-') + str(number) if number else ''
            prefix = ', '.join(filter(None, [meta.get('cve'), issue]))
            output.append(wrap((prefix + ': ' if prefix else '') + body, True))
    output.extend(['', '**(For information about older versions, consult the HISTORY file.)**'])
    return '\n'.join(output).encode()


def release(rows):
    records = {path.split('/')[-1][:-4]: data for path, (_, data) in rows.items()
               if re.fullmatch(r'Misc/NEWS\.d/[^/]+\.rst', path)}
    require(len(records) == 128 and 'Misc/NEWS' not in rows, 'unexpected news inputs')
    generated = news(records)
    require(sha(generated) == '645dc367c70d8fcc3dd69e00d9795a48f1f710d178708f232f34330c6a1ce775',
            'generated NEWS mismatch')
    result = {'': ('040000', None), 'Misc/NEWS': ('100644', generated)}
    omitted = ('.azure-pipelines', '.github', 'Misc/NEWS.d', 'Misc/mypy')
    for path, item in rows.items():
        if path in ('.gitignore', '.gitattributes') or any(
                path == p or path.startswith(p + '/') for p in omitted):
            continue
        require(item[0] != '120000', 'link in release')
        result[path] = item
    require(len(result) == 5586, 'unexpected release size')
    return result


def header(path, mode, size, kind):
    item = tarfile.TarInfo(path[:100])
    item.mode, item.size, item.mtime, item.type = mode, size, TIME, kind
    return item.tobuf(tarfile.USTAR_FORMAT, encoding='ascii')


def blocks(rows):
    """Emit the reviewed numeric-owner, name-sorted PAX layout in memory."""
    count = 0
    for path in sorted(rows, key=lambda p: p.split('/')):
        mode, data = rows[path]
        name = ROOT + '/' + path
        if data is None and path:
            name += '/'
        if len(name) > 100:
            parent, _, leaf = name.rpartition('/')
            # All twelve paths in this release have three-digit PAX lengths.
            payload = f'{len(name) + 10} path={name}\n'.encode('ascii')
            require(100 <= len(payload) < 512, 'PAX length')
            yield header(parent + '/PaxHeaders/' + leaf, 0o644, len(payload), tarfile.XHDTYPE)
            yield payload.ljust(512, b'\0')
            count += 1024
        body = data or b''
        kind = tarfile.DIRTYPE if data is None else tarfile.REGTYPE
        yield header(name, 0o644 if mode == '100644' else 0o755, len(body), kind)
        yield body
        padding = -len(body) % 512
        yield bytes(padding)
        count += 512 + len(body) + padding
    yield bytes(1024 + (-(count + 1024) % 10240))


def match(rows, expected):
    digest = hashlib.sha256()
    pos = 0
    for chunk in blocks(rows):
        require(expected.startswith(chunk, pos), f'release mismatch at block offset {pos}')
        digest.update(chunk)
        pos += len(chunk)
    require(pos == len(expected), 'trailing release data')
    return digest.hexdigest()


def verify(work):
    # Reconstruct the unsigned Git objects using the reviewed #29 metadata.
    person = 'Hugo van Kemenade <1324225+hugovk@users.noreply.github.com>'
    parent = '9518f1422be45d22c1e1fc364489d5abd74e303c'
    message = 'Python 3.14.11\n'
    commit = (f'tree {TREE}\nparent {parent}\nauthor {person} 1796732616 +0200\n'
              f'committer {person} {TIME} +0200\n\n{message}')
    tag = f'object {REV}\ntype commit\ntag v3.14.11\ntagger {person} {TIME} +0200\n\n{message}'
    require(object_id('commit', commit.encode()) == REV and object_id('tag', tag.encode()) == TAG,
            'revision binding')
    read(Path(__file__).resolve().parents[1] / 'packages/base/python/3.14.11/source.kv', 1024,
         'acc02deb7f933f4fe2d51efb2d154c149e35fd9a744fb9c41ee625a496a99ada')
    folder = work / 'cpython-30'
    original = members(expand(read(folder / 'mirror.gz', 32379451, MIRROR), 129759744), False)
    exported = checkout(original, TREE)
    require(len(original) == 5792 and exported == members(
        expand(read(folder / 'git.gz', 32162657, EXPORT), 123863040), True), 'export mismatch')
    rows = release(exported)
    tar = expand(read(work / 'build-source-29/pyarchive', 31546553, SOURCE), 122542080)
    return dict(decision='hold', authenticated_mappings=0, comparison='expanded-tar',
                package='base/python/3.14.11', archive_sha256=SOURCE,
                tag=TAG, commit=REV, tree=TREE, mirror_sha256=MIRROR, export_sha256=EXPORT,
                tar_sha256=match(rows, tar), news_sha256=sha(rows['Misc/NEWS'][1]),
                crlf=sorted(k for k in original if original[k] != exported[k]),
                omitted=sorted(original.keys() - rows.keys()),
                links={k: v[1].decode() for k, v in original.items() if v[0] == '120000'},
                generated=['Misc/NEWS'], files=sum(data is not None for _, data in rows.values()),
                directories=sum(data is None for _, data in rows.values()))


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit('Usage: python3 -B tools/verify_cpython.py /absolute/private/work')
    print(json.dumps(verify(Path(sys.argv[1])), indent=2, sort_keys=True))
