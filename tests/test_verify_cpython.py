# SPDX-License-Identifier: BSD-2-Clause
"""Offline synthetic checks. No private evidence required."""
import gzip
import io
from pathlib import Path
import sys
import tarfile
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
import verify_cpython as cp
from reconstruction import sha


def archive(path='a', kind=tarfile.REGTYPE, target='', mode=0o100644):
    out = io.BytesIO()
    with tarfile.open(fileobj=out, mode='w') as stream:
        item = tarfile.TarInfo(path)
        item.mode, item.type, item.linkname = mode, kind, target
        stream.addfile(item)
    # Python strips file type bits. The mirror serializes them in the mode.
    raw = bytearray(out.getvalue())
    raw[100:108] = f'{mode:07o}\0'.encode()
    raw[148:156] = b'        '
    raw[148:156] = f'{sum(raw[:512]):06o}\0 '.encode()
    return bytes(raw)


class PythonSourceTests(unittest.TestCase):
    def test_archive_pin_before_parsing(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp).resolve() / 'cpython-30'
            folder.mkdir()
            (folder / 'mirror.gz').write_bytes(b'wrong')
            with self.assertRaisesRegex(ValueError, 'SHA-256 mismatch for mirror.gz'):
                cp.verify(folder.parent)

    def test_single_bounded_gzip(self):
        data = gzip.compress(b'abc')
        self.assertEqual(cp.expand(data, 3), b'abc')
        for invalid in (data[:-1], data + data, data + b'junk', gzip.compress(b'abcd')):
            with self.assertRaises(ValueError):
                cp.expand(invalid, 3)

    def test_export_path_mode_and_link_policy(self):
        self.assertEqual(cp.members(archive(), False), {'a': ('100644', b'')})
        for raw in (archive('../a'), archive('/a'), archive('a//b'), archive('a/./b'),
                    archive('a/b'), archive(mode=0o100664), archive(kind=tarfile.FIFOTYPE),
                    archive(kind=tarfile.SYMTYPE, target='../file'),
                    archive('Misc/mypy/tomllib', tarfile.SYMTYPE, '../../Lib/other'),
                    archive()[:512] + archive(), archive() + b'x'):
            with self.assertRaises(ValueError):
                cp.members(raw, False)

    def test_exact_link_without_following(self):
        parents = b''.join(archive(p, tarfile.DIRTYPE, mode=0o40755)[:512]
                           for p in ('Misc', 'Misc/mypy'))
        path = 'Misc/mypy/tomllib'
        link = '../../Lib/tomllib'
        raw = parents + archive(path, tarfile.SYMTYPE, link)
        rows = cp.members(raw, False)
        self.assertEqual(rows[path], ('120000', link.encode()))
        with self.assertRaisesRegex(ValueError, 'unexpected link'):
            cp.members(parents + archive(path, tarfile.SYMTYPE, '../../Lib/other'), False)
        with self.assertRaisesRegex(ValueError, 'ancestor'):
            cp.git_tree({path: rows[path]})

    def test_github_export_revision(self):
        def export(rev):
            stream = io.BytesIO()
            with tarfile.open(fileobj=stream, mode='w', pax_headers={'comment': rev}) as tar:
                root = 'cpython-' + cp.REV
                folder = tarfile.TarInfo(root)
                folder.type, folder.mode = tarfile.DIRTYPE, 0o775
                tar.addfile(folder)
                item = tarfile.TarInfo(root + '/file')
                item.mode = 0o664
                tar.addfile(item)
            return stream.getvalue()

        self.assertEqual(cp.members(export(cp.REV), True), {'file': ('100644', b'')})
        with self.assertRaisesRegex(ValueError, 'unexpected Git export'):
            cp.members(export('0' * 40), True)

    def test_tree_and_checkout(self):
        original = {'a.bat': ('100644', b'hello\n'), 'file': ('100755', b'line\n')}
        expected = {'a.bat': ('100644', b'hello\r\n'), 'file': ('100755', b'line\n')}
        tree = cp.git_tree(original)
        self.assertEqual(cp.checkout(original, tree), expected)
        for changed in ({}, dict(original, extra=('100644', b'')),
                        dict(original, file=('100644', b'line\n')),
                        dict(original, file=('100755', b'line!\n'))):
            with self.assertRaises(ValueError):
                cp.checkout(changed, tree)
        self.assertEqual(original['a.bat'][1], b'hello\n')

    def test_news_generation(self):
        record = b'.. release date: 2026-12-08\n.. section: Tests\n.. gh-issue: 42\n\nA test.\n'
        news = cp.news({'3.14.11': record, '3.14.9': record})
        self.assertIn(b'Tests\n-----\n\n- gh-42: A test.\n', news)
        self.assertLess(news.index(b'3.14.11'), news.index(b'3.14.9'))
        altered = {f'Misc/NEWS.d/3.14.{n}.rst': ('100644', record) for n in range(128)}
        with self.assertRaisesRegex(ValueError, 'generated NEWS mismatch'):
            cp.release(altered)
        for bad in (record.replace(b'section', b'bad'), record.replace(b'42', b'abc'),
                    record.replace(b'.. section:', b'.. section: Tests\n.. section:'), b''):
            with self.assertRaises(ValueError):
                cp.news({'3.14.11': bad})

    def test_normalized_release(self):
        path = 'x' * 90
        rows = {'': ('040000', None), path: ('100755', b'abc')}
        data = b''.join(cp.blocks(rows))
        self.assertEqual(len(data), 10240)
        with tarfile.open(fileobj=io.BytesIO(data)) as stream:
            item = stream.getmember('Python-3.14.11/' + path)
            self.assertEqual((item.mode, item.size, item.mtime), (0o755, 3, 1796732655))
            self.assertEqual(stream.extractfile(item).read(), b'abc')
        self.assertEqual(cp.match(rows, data), sha(data))
        for altered in (data[:-1], data + bytes(512), b'!' + data[1:], data.replace(b'abc', b'ab!')):
            with self.assertRaises(ValueError):
                cp.match(rows, altered)


if __name__ == '__main__':
    unittest.main()
