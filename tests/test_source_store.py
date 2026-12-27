#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Independent byte/effect oracles for the private host fixture."""
import errno
import hashlib
import importlib.util
import os
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('source_store', ROOT / 'tools/source_store.py')
STORE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(STORE)


class StoreTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='origins-test-')
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name).resolve()
        self.root = self.base / 'store'
        self.source = self.base / 'input'
        self.data = b'\x00\xffexact bytes\n$(touch NEVER)\n'
        self.source.write_bytes(self.data)
        self.digest = hashlib.sha256(self.data).hexdigest()
        self.run_cli('init', str(self.root))

    def run_cli(self, *args, code=0, error=None, env=None):
        result = subprocess.run(['sh', str(ROOT / 'tools/source-store.sh'), *args],
                                capture_output=True, timeout=10, env=env)
        self.assertEqual(result.returncode, code, result.stderr)
        if error:
            self.assertIn(('ORIGINS-' + error + ':').encode(), result.stderr)
            self.assertEqual(result.stdout, b'')
        return result

    def put(self, code=0, error=None):
        return self.run_cli('put', str(self.root), self.digest,
                            str(len(self.data)), str(self.source),
                            code=code, error=error)

    def object_path(self):
        return self.root / 'objects' / self.digest

    def test_exact_bytes_retry_verify_get(self):
        self.put()
        inode = self.object_path().stat().st_ino
        self.put()
        self.assertEqual(self.object_path().stat().st_ino, inode)
        self.assertEqual(self.object_path().read_bytes(), self.data)
        self.run_cli('verify', str(self.root), self.digest, str(len(self.data)))
        result = self.run_cli('get', str(self.root), self.digest, str(len(self.data)))
        self.assertEqual(result.stdout, self.data)
        self.assertEqual(list((self.root / 'tmp').iterdir()), [])
        self.assertEqual(self.object_path().stat().st_mode & 0o777, 0o400)
        self.assertFalse((self.base / 'NEVER').exists())

    def test_empty_and_exact_limit(self):
        # Exercise the upper bound without allocating a GiB in every run.
        self.assertEqual(STORE.identity(self.digest, '1073741824'), 1 << 30)
        for size in (0, 16777216, 83886081):
            with self.subTest(size=size):
                with self.source.open('wb') as source:
                    source.truncate(size)
                digest = hashlib.sha256()
                for _ in range(size // 65536):
                    digest.update(bytes(65536))
                digest.update(bytes(size % 65536))
                self.digest = digest.hexdigest()
                self.run_cli('put', str(self.root), self.digest, str(size), str(self.source))
                self.run_cli('verify', str(self.root), self.digest, str(size))
                self.assertEqual(self.object_path().stat().st_size, size)
                self.assertEqual(list((self.root / 'tmp').iterdir()), [])

    def test_over_limit_and_invalid_identity(self):
        for digest, size, error in [('a'*64, '1073741825', 'LIMIT-EXCEEDED'),
                                    ('../escape', '1', 'IDENTITY-INVALID'),
                                    ('A'*64, '1', 'IDENTITY-INVALID'),
                                    ('a'*64, '01', 'IDENTITY-INVALID'),
                                    ('a'*64, '-1', 'IDENTITY-INVALID')]:
            self.run_cli('put', str(self.root), digest, size, str(self.source),
                         code=2, error=error)
        for command in ('verify', 'get'):
            self.run_cli(command, str(self.root), self.digest, '1073741825',
                         code=2, error='LIMIT-EXCEEDED')
        self.assertEqual(list((self.root / 'tmp').iterdir()), [])
        self.assertEqual(list((self.root / 'objects').iterdir()), [])

    def test_hash_and_size_mismatch(self):
        self.source.write_bytes(b'X' * len(self.data))
        self.put(code=2, error='IDENTITY-MISMATCH')
        self.source.write_bytes(b'x')
        self.put(code=2, error='IDENTITY-MISMATCH')
        self.assertFalse(self.object_path().exists())
        self.assertEqual(len(list((self.root / 'tmp').iterdir())), 2)

    def test_corruption_no_overwrite_or_output(self):
        self.put()
        self.object_path().chmod(0o600)
        damaged = b'!' * len(self.data)
        self.object_path().write_bytes(damaged)
        self.put(code=2, error='IDENTITY-MISMATCH')
        self.run_cli('get', str(self.root), self.digest, str(len(self.data)),
                     code=2, error='IDENTITY-MISMATCH')
        self.assertEqual(self.object_path().read_bytes(), damaged)

    def test_paths_and_root_reuse(self):
        self.run_cli('init', str(self.root), code=1, error='IO-ERROR')
        for path in ('relative', str(self.base) + '/../store',
                     str(self.base) + '//store', str(self.base) + '/bad\npath'):
            self.run_cli('init', path, code=2, error='PATH-INVALID')
        self.root.chmod(0o755)
        self.put(code=2, error='ROOT-INVALID')
        self.root.chmod(0o700)
        (self.root / '.origins-store').write_bytes(b'invalid')
        self.put(code=2, error='ROOT-INVALID')

    def test_symlink_root_ancestor_input_and_object(self):
        link = self.base / 'alias'
        link.symlink_to(self.root, target_is_directory=True)
        self.run_cli('verify', str(link), self.digest, str(len(self.data)),
                     code=1, error='IO-ERROR')
        self.run_cli('init', str(link / 'nested'), code=1, error='IO-ERROR')
        original = self.base / 'original'
        self.source.rename(original)
        self.source.symlink_to(original)
        self.put(code=1, error='IO-ERROR')
        self.source.unlink()
        original.rename(self.source)
        self.object_path().symlink_to(self.source)
        self.put(code=1, error='IO-ERROR')
        self.assertEqual(self.source.read_bytes(), self.data)

    def test_fifo_directory_and_input_hardlink(self):
        self.source.unlink()
        os.mkfifo(self.source)
        self.put(code=2, error='TYPE-INVALID')
        self.source.unlink()
        self.source.mkdir()
        self.put(code=2, error='TYPE-INVALID')
        self.source.rmdir()
        self.source.write_bytes(self.data)
        os.link(self.source, self.base / 'extra')
        self.put(code=2, error='TYPE-INVALID')

    def test_missing_object(self):
        self.run_cli('get', str(self.root), self.digest, str(len(self.data)),
                     code=1, error='IO-ERROR')

    def test_concurrent_puts(self):
        command = [sys.executable, str(ROOT / 'tools/source_store.py'), 'put',
                   str(self.root), self.digest, str(len(self.data)), str(self.source)]
        children = [subprocess.Popen(command, stdout=subprocess.PIPE,
                                     stderr=subprocess.PIPE) for _ in range(4)]
        for child in children:
            out, err = child.communicate(timeout=10)
            self.assertEqual(child.returncode, 0, (out, err))
        self.assertEqual(self.object_path().read_bytes(), self.data)

    def test_actual_interruption_before_and_after_link(self):
        # A child patches its I/O boundary, announces arrival, then waits for
        # SIGKILL. No production hooks, sleeps or guessed scheduling are used.
        code = '''
import importlib.util, os, signal, sys
spec = importlib.util.spec_from_file_location('s', sys.argv[1])
s = importlib.util.module_from_spec(spec); spec.loader.exec_module(s)
real_link = s.os.link
phase = sys.argv[2]
def link(*args, **kwargs):
    if phase == 'after': real_link(*args, **kwargs)
    print('AT-LINK', flush=True)
    signal.pause()
s.os.link = link
sys.exit(s.main(sys.argv[3:]))
'''
        for phase in ('before', 'after'):
            child = subprocess.Popen([sys.executable, '-c', code,
                                      str(ROOT / 'tools/source_store.py'), phase,
                                      'put', str(self.root), self.digest,
                                      str(len(self.data)), str(self.source)],
                                     stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            try:
                import selectors
                with selectors.DefaultSelector() as selector:
                    selector.register(child.stdout, selectors.EVENT_READ)
                    self.assertTrue(selector.select(timeout=10), 'missing handshake')
                self.assertEqual(child.stdout.readline(), b'AT-LINK\n')
                child.kill()
                child.communicate(timeout=10)
                self.assertEqual(child.returncode, -signal.SIGKILL)
                self.assertEqual(self.object_path().exists(), phase == 'after')
            finally:
                if child.poll() is None:
                    child.kill()
                    child.communicate(timeout=10)
        self.put()
        self.assertEqual(self.object_path().read_bytes(), self.data)
        self.assertGreaterEqual(len(list((self.root / 'tmp').iterdir())), 2)

    def test_short_writes_and_full_storage(self):
        real_write = STORE.os.write
        with mock.patch.object(STORE.os, 'write',
                               side_effect=lambda fd, data: real_write(fd, data[:3])):
            STORE.operate('put', str(self.root), self.digest,
                          str(len(self.data)), str(self.source))
        self.assertEqual(self.object_path().read_bytes(), self.data)
        with mock.patch.object(STORE.os, 'write',
                               side_effect=OSError(errno.ENOSPC, 'fixture disk full')):
            self.assertEqual(STORE.main(['put', str(self.root), self.digest,
                                        str(len(self.data)), str(self.source)]), 1)
        self.assertEqual(self.object_path().read_bytes(), self.data)

    def test_publish_failure_preserves_prior_objects(self):
        self.put()
        new_data = b'new bytes'
        self.source.write_bytes(new_data)
        new_digest = hashlib.sha256(new_data).hexdigest()
        with mock.patch.object(STORE.os, 'link',
                               side_effect=OSError(errno.ENOSPC, 'fixture full')):
            self.assertEqual(STORE.main(['put', str(self.root), new_digest,
                                        str(len(new_data)), str(self.source)]), 1)
        self.assertFalse((self.root / 'objects' / new_digest).exists())
        self.assertEqual(self.object_path().read_bytes(), self.data)

    def test_input_changes_during_copy(self):
        real_read = STORE.os.read
        changed = False

        def change_then_read(fd, count):
            nonlocal changed
            if os.fstat(fd).st_ino == self.source.stat().st_ino and not changed:
                changed = True
                self.source.write_bytes(b'changed size')
            return real_read(fd, count)

        with mock.patch.object(STORE.os, 'read', side_effect=change_then_read):
            with self.assertRaises(STORE.StoreError) as caught:
                STORE.operate('put', str(self.root), self.digest,
                              str(len(self.data)), str(self.source))
        self.assertEqual(caught.exception.code, 'IDENTITY-MISMATCH')
        self.assertFalse(self.object_path().exists())

    def test_object_directory_and_scratch_symlink(self):
        self.object_path().mkdir()
        self.put(code=2, error='TYPE-INVALID')
        self.object_path().rmdir()
        (self.root / 'tmp').rename(self.root / 'retained-test-scratch')
        (self.root / 'tmp').symlink_to(self.base)
        self.put(code=1, error='IO-ERROR')
        self.assertEqual(list(self.base.glob('attempt-*')), [])

    def test_help_version_usage_and_missing_python(self):
        self.assertIn(b'Usage:', self.run_cli('--help').stdout)
        self.assertIn(b'0.1.0', self.run_cli('--version').stdout)
        self.run_cli('put', code=64, error='USAGE')
        empty = self.base / 'empty-bin'
        empty.mkdir()
        result = subprocess.run(['/bin/sh', str(ROOT / 'tools/source-store.sh'), '--help'],
                                env={'PATH': str(empty)}, capture_output=True, timeout=10)
        self.assertEqual(result.returncode, 2)
        self.assertIn(b'ORIGINS-TOOL-UNAVAILABLE:', result.stderr)


if __name__ == '__main__':
    unittest.main(verbosity=2)
