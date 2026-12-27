# SPDX-License-Identifier: BSD-2-Clause
"""Inert archives only. Never invoke a recipe or read a sibling checkout."""
from contextlib import redirect_stderr, redirect_stdout
import hashlib
import io
from pathlib import Path
import sys
import tarfile
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
import check_puff as puff


def fixture(root, extra=None):
    stream = io.BytesIO()
    with tarfile.open(fileobj=stream, mode='w:gz') as archive:
        for path in ('', '/contrib', '/contrib/puff'):
            entry = tarfile.TarInfo(root + path)
            entry.type = tarfile.DIRTYPE
            archive.addfile(entry)
        items = [('puff.h', b'h'), ('pufftest.c', b'main'), ('puff.c', b'core'),
                 ('README', b'info'), ('LICENSE', b'terms')]
        if extra:
            items.append(extra)
        for name, data in items:
            prefix = '/' if name == 'LICENSE' else '/contrib/puff/'
            entry = tarfile.TarInfo(root + prefix + name)
            entry.size = len(data)
            archive.addfile(entry, io.BytesIO(data))
    return stream.getvalue()


class PuffTests(unittest.TestCase):
    def setUp(self):
        parent = tempfile.TemporaryDirectory()
        self.addCleanup(parent.cleanup)
        self.root = Path(parent.name).resolve()

    def select(self, extra=None):
        data = fixture('zlib-test', extra)
        path = self.root / 'test.tar.gz'
        path.write_bytes(data)
        profile = puff.ORIGINS._replace(root='zlib-test', size=len(data),
                                        digest=hashlib.sha256(data).hexdigest())
        return puff.select(str(path), profile)

    def test_order_and_notice(self):
        self.assertEqual(self.select(), (b'core', b'h', b'main', b'info', b'terms'))
        self.assertEqual(list(self.root.iterdir()), [self.root / 'test.tar.gz'])

    def test_duplicate_and_escape(self):
        for name in ('puff.h', '../puff.h'):
            with self.subTest(name=name), self.assertRaises(ValueError):
                self.select((name, b'changed'))

    def test_wrong_archive_and_link(self):
        path = self.root / 'archive'
        path.write_bytes(b'x' * puff.ORIGINS.size)
        with self.assertRaisesRegex(ValueError, 'SHA256'):
            puff.select(str(path), puff.ORIGINS)
        link = self.root / 'link'
        link.symlink_to(path)
        with self.assertRaises(OSError):
            puff.select(str(link), puff.ORIGINS)

    def test_payload_and_notice_drift(self):
        original = self.select()
        with patch.object(puff, 'SIZES', (4, 1, 4)), patch.object(
                puff, 'PAYLOAD', hashlib.sha256(b'corehmain').hexdigest()):
            self.assertEqual(puff.compare(original, original), b'corehmain')
            for i in range(5):
                changed = list(original)
                changed[i] = b'X' * len(changed[i])
                with self.subTest(i=i), self.assertRaises(ValueError):
                    puff.compare(original, tuple(changed))
            wrong = (*original[:2], b'xxxx', *original[3:])
            with self.assertRaises(ValueError):
                puff.compare(wrong, wrong)
            with self.assertRaises(ValueError):
                puff.compare((b'cor', b'eh', *original[2:]), (b'cor', b'eh', *original[2:]))

    def test_cli_rejects_invalid_inputs(self):
        for args, expected in (([], 64), (['x', 'y', str(self.root)], 2)):
            stdout, stderr = io.StringIO(), io.StringIO()
            with redirect_stdout(stdout), redirect_stderr(stderr):
                self.assertEqual(puff.main(args), expected)
            self.assertFalse(stdout.getvalue())
            self.assertTrue(stderr.getvalue().startswith('[BLOCKED]'))

    def test_writer_selection(self):
        path = self.root / 'zlib.tar.gz'
        data = fixture('zlib-test', ('bin-writer.c', b'writer'))
        path.write_bytes(data)
        profile = puff.ORIGINS._replace(root='zlib-test', size=len(data),
                                        digest=hashlib.sha256(data).hexdigest())
        selected = puff.select(str(path), profile, puff.WRITER_FILES)
        self.assertEqual(selected, (b'writer', b'h', b'info', b'terms'))
        with self.assertRaises(ValueError):
            puff.compare_writer(selected, selected)
        with patch.object(puff, 'WRITER_SHA', hashlib.sha256(b'writer').hexdigest()):
            self.assertEqual(puff.compare_writer(selected, selected), b'writer')
            for i in range(len(selected)):
                changed = list(selected)
                changed[i] += b'!'
                with self.subTest(i=i), self.assertRaises(ValueError):
                    puff.compare_writer(selected, tuple(changed))

    def test_writer_recipe_and_cli(self):
        rule = self.root / 'pkg-mgr/recipes/bin-writer/Makefile'
        rule.parent.mkdir(parents=True)
        rule.write_bytes(b'changed')
        with self.assertRaisesRegex(ValueError, 'SHA-256 mismatch for Makefile'):
            puff.check_consumer(self.root, writer=True)
        recipe = self.root / 'bin-writer/Makefile.cc'
        recipe.parent.mkdir()
        recipe.write_bytes(b'changed')
        with patch.object(puff, 'RECIPE', self.root / 'puff'):
            with self.assertRaisesRegex(ValueError, 'SHA-256 mismatch for Makefile.cc'):
                puff.check_consumer(self.root, writer=True)

        # Exercise the full command with inert data and independent archive roots.
        rule.write_bytes((puff.RECIPE.parent / 'bin-writer/Makefile.cc').read_bytes())
        record = self.root / 'pkg-mgr/recipes/zlib/source.kv'
        record.parent.mkdir()
        record.write_text('fixture')
        paths = []
        profiles = []
        for root in ('zlib-a', 'zlib-b'):
            data = fixture(root, ('bin-writer.c', b'writer'))
            path = self.root / (root + '.tar.gz')
            path.write_bytes(data)
            paths.append(str(path))
            profiles.append(puff.ORIGINS._replace(root=root, size=len(data),
                                                  digest=hashlib.sha256(data).hexdigest()))
        digest = hashlib.sha256(b'writer').hexdigest()
        with patch.multiple(puff, ORIGINS=profiles[0], AETHER=profiles[1],
                            WRITER_SHA=digest, AETHER_RECORD=hashlib.sha256(b'fixture').hexdigest()):
            args = ['--bin-writer', *paths, str(self.root)]
            output = io.StringIO()
            with redirect_stdout(output):
                self.assertEqual(puff.main(args), 0)
            self.assertEqual(output.getvalue(), digest + '\n')
            record.write_text('changed')
            with redirect_stderr(io.StringIO()), redirect_stdout(io.StringIO()):
                self.assertEqual(puff.main(args), 2)

    def test_recipe_drift(self):
        with patch.object(puff, 'RECIPE', self.root):
            (self.root / 'Makefile.cc').write_bytes(b'changed')
            with self.assertRaisesRegex(ValueError, 'SHA-256 mismatch for Makefile.cc'):
                puff.check_consumer(self.root)
        path = self.root / 'pkg-mgr/recipes/puff/Makefile'
        path.parent.mkdir(parents=True)
        path.write_bytes(b'puff:\n\tfalse\n')
        with self.assertRaisesRegex(ValueError, 'SHA-256 mismatch for Makefile'):
            puff.check_consumer(self.root)


if __name__ == '__main__':
    unittest.main(verbosity=2)
