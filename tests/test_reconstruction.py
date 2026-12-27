# SPDX-License-Identifier: BSD-2-Clause
"""Synthetic regular trees. Git IDs generated independently by git hash-object."""
import gzip
import hashlib
import io
from pathlib import Path
import sys
import tarfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
import reconstruction as rec

ROOT = 'sample'
REV = '1' * 40
TREE = '685462925a1a94aa2038ca6f1fc8e7045563a4e4'
FILES = [('', None), ('a', None), ('a/run', b'abc'), ('a.c', b'hello\n')]


def fixture(rows=FILES, revision=None, mode=0o755):
    out = io.BytesIO()
    with tarfile.open(fileobj=out, mode='w', format=tarfile.PAX_FORMAT,
                      pax_headers={'comment': revision} if revision else None) as t:
        for name, data in rows:
            item = tarfile.TarInfo(ROOT + ('/' + name if name else ''))
            item.mode = mode if name == 'a/run' else 0o644
            if data is None:
                item.type, item.mode = tarfile.DIRTYPE, 0o755
            elif type(data) is str:
                item.type, item.linkname = tarfile.SYMTYPE, data
            else:
                item.size = len(data)
            if revision:
                item.mode |= 0o020
            t.addfile(item, io.BytesIO(data) if type(data) is bytes else None)
    return out.getvalue()


def scan(raw, revision=None):
    compressed = gzip.compress(raw)
    return rec.inspect(compressed, hashlib.sha256(compressed).hexdigest(),
                       ROOT, revision)


class ReconstructionTests(unittest.TestCase):
    def test_tree_object_order_and_modes(self):
        ref = scan(fixture(revision=REV), REV)
        self.assertEqual(rec.tree_id(ref), TREE)
        self.assertEqual(ref['a/run'].mode, 0o775)
        self.assertEqual(rec.tree_id(scan(fixture())), TREE)
        self.assertNotEqual(rec.tree_id(scan(fixture(mode=0o644))), TREE)

    def test_report_preserves_differences_and_hold(self):
        ref = scan(fixture(revision=REV), REV)
        rows = FILES[:2] + [('a/run', b'xyz'), ('extra', b'')]
        result = rec.compare(ref, scan(fixture(rows, mode=0o644)), TREE)
        self.assertEqual(result['decision'], 'hold')
        self.assertEqual(result['reference_only'], ['a.c'])
        self.assertEqual(result['release_only'], ['extra'])
        self.assertEqual(result['changed'], ['a/run'])
        self.assertEqual(result['same'], 0)
        self.assertEqual(result['reference']['a/run']['mode'], '0775')
        self.assertEqual(result['release']['a/run']['mode'], '0644')
        self.assertEqual(result['release']['a/run']['sha256'],
                         hashlib.sha256(b'xyz').hexdigest())
        self.assertEqual(rec.compare(ref, scan(fixture()), TREE)['same'], 2)

    def test_wrong_archive_commit_or_tree(self):
        with self.assertRaisesRegex(ValueError, 'archive digest'):
            rec.inspect(gzip.compress(fixture()), '0' * 64, ROOT)
        with self.assertRaisesRegex(ValueError, 'revision'):
            scan(fixture(revision=REV), '2' * 40)
        with self.assertRaisesRegex(ValueError, 'revision'):
            scan(fixture(), REV)
        with self.assertRaisesRegex(ValueError, 'tree identity'):
            rec.compare(scan(fixture(revision=REV), REV), scan(fixture()), '0' * 40)
        with self.assertRaisesRegex(ValueError, 'Git export then release'):
            rec.compare(scan(fixture()), scan(fixture()), TREE)

    def test_unexpected_names_and_links(self):
        for name, data, error in [('a/run', b'', 'duplicate'),
                                  ('A/RUN', b'', 'duplicate'),
                                  ('a/../b', b'', 'path'),
                                  ('a//b', b'', 'path'),
                                  ('a/jump', 'run', 'type'),
                                  ('a.c/more', b'', 'ancestor')]:
            with self.subTest(name=name), self.assertRaisesRegex(ValueError, error):
                scan(fixture(FILES + [(name, data)]))
        with self.assertRaisesRegex(ValueError, 'mode'):
            scan(fixture(mode=0o4755))

    def test_no_silent_tar_name_normalization(self):
        for old, new in [(b'sample/a/', b'sample/a//'),
                         (b'sample/a/run', b'sample/a/run\0suffix')]:
            raw = bytearray(fixture())
            start = raw.index(old)
            raw[start:start+len(new)] = new
            raw[start+148:start+156] = b' ' * 8
            checksum = sum(raw[start:start+512])
            raw[start+148:start+156] = ('%06o\0 ' % checksum).encode()
            with self.assertRaisesRegex(ValueError, 'ambiguous header'):
                scan(bytes(raw))

    def test_limits_and_ambiguous_streams(self):
        for data, error in [(fixture()[:512], 'terminator'),
                            (fixture() + b'x' * 512, 'trailing'),
                            (fixture()[:1024] + b'x' * 512, 'header'),
                            (fixture(FILES + [('big', bytes(rec.MAX_FILE + 1))]), 'size'),
                            (bytes(rec.MAX_EXPANDED + 1), 'expansion'),
                            (fixture([('', None)] + [(str(i), b'')
                                     for i in range(rec.MAX_MEMBERS)]), 'count')]:
            with self.subTest(error=error), self.assertRaisesRegex(ValueError, error):
                scan(data)
        extra = gzip.compress(fixture()) + gzip.compress(b'')
        with self.assertRaisesRegex(ValueError, 'gzip'):
            rec.inspect(extra, hashlib.sha256(extra).hexdigest(), ROOT)


if __name__ == '__main__':
    unittest.main()
