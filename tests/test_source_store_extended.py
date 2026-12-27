#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Bounded host exploration; independent byte/effect oracles, not release soak."""
import hashlib
import os
from pathlib import Path
import random
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]

class ExtendedStoreTests(unittest.TestCase):
    def setUp(self):
        self.base = Path(tempfile.mkdtemp(prefix='origins-extended-')).resolve()
        self.store = self.base / 'store'
        self.input = self.base / 'input'
        self.passed = False
        self.cli('init', self.store)

    def tearDown(self):
        if self.passed:
            shutil.rmtree(self.base)  # Only this test's allocated private root.
        else:
            print('Retained failed root:', self.base, file=sys.stderr)

    def cli(self, *args, code=0, error=None):
        result = subprocess.run([sys.executable, str(ROOT / 'tools/source_store.py'),
                                 *map(str, args)], capture_output=True, timeout=10)
        self.assertEqual(result.returncode, code, result.stderr)
        if error:
            self.assertIn(('ORIGINS-' + error + ':').encode(), result.stderr)
            self.assertEqual(result.stdout, b'')
        return result

    def test_seeded_payload_roundtrips(self):
        rng = random.Random(20260906)
        for size in [0, 1, 65535, 65536] + [rng.randrange(65537) for _ in range(28)]:
            payload = bytes(rng.randrange(256) for _ in range(size))
            self.input.write_bytes(payload)
            digest = hashlib.sha256(payload).hexdigest()
            self.cli('put', self.store, digest, size, self.input)
            obj = self.store / 'objects' / digest
            inode = obj.stat().st_ino
            self.cli('put', self.store, digest, size, self.input)
            self.assertEqual(obj.stat().st_ino, inode)
            self.assertEqual(self.cli('get', self.store, digest, size).stdout, payload)
            self.assertEqual(list((self.store / 'tmp').iterdir()), [])
        self.passed = True

    def test_malformed_identity_corpus(self):
        self.input.write_bytes(b'abc')
        good = hashlib.sha256(b'abc').hexdigest()
        self.cli('put', self.store, good, 3, self.input)
        for digest in ['', 'a'*63, 'a'*65, good.upper(), '../x', 'g'*64, '\n'*64]:
            self.cli('put', self.store, digest, 3, self.input, code=2, error='IDENTITY-INVALID')
        for size in ['', '+3', '03', '-0', ' 3', '3 ', '3.0', '٣', '1'*11]:
            self.cli('put', self.store, good, size, self.input, code=2, error='IDENTITY-INVALID')
        self.cli('put', self.store, good, 1073741825, self.input, code=2, error='LIMIT-EXCEEDED')
        self.assertEqual([p.name for p in (self.store / 'objects').iterdir()], [good])
        self.assertEqual((self.store / 'objects' / good).read_bytes(), b'abc')
        self.assertEqual(list((self.store / 'tmp').iterdir()), [])
        self.passed = True

    def test_repeated_cooperating_writers(self):
        for index in range(12):
            payload = ('round-%d\n' % index).encode() * 128
            self.input.write_bytes(payload)
            digest = hashlib.sha256(payload).hexdigest()
            command = [sys.executable, str(ROOT / 'tools/source_store.py'), 'put',
                       str(self.store), digest, str(len(payload)), str(self.input)]
            children = []
            try:
                for _ in range(4):
                    children.append(subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE))
                for child in children:
                    stdout, stderr = child.communicate(timeout=10)
                    self.assertEqual(child.returncode, 0, (stdout, stderr))
            finally:
                for child in children:
                    if child.poll() is None:
                        child.kill()
                    child.communicate(timeout=10)
            self.assertEqual((self.store / 'objects' / digest).read_bytes(), payload)
            self.assertEqual(list((self.store / 'tmp').iterdir()), [])
        self.assertEqual(len(list((self.store / 'objects').iterdir())), 12)
        self.passed = True

if __name__ == '__main__':
    unittest.main(verbosity=2)
