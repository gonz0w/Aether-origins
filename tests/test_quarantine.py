# SPDX-License-Identifier: BSD-2-Clause
"""Synthetic quarantine. No credentials, networking or package execution."""
import gzip
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
import quarantine as q  # noqa: E402


def digest(data):
    return hashlib.sha256(data).hexdigest()


def archive(files):
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode='w', format=tarfile.USTAR_FORMAT) as tar:
        root = tarfile.TarInfo('fixture-1')
        root.type = tarfile.DIRTYPE
        tar.addfile(root)
        for path, (data, mode) in files.items():
            item = tarfile.TarInfo('fixture-1/' + path)
            item.size, item.mode = len(data), mode
            tar.addfile(item, io.BytesIO(data))
    return gzip.compress(buffer.getvalue(), mtime=0)


class QuarantineTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name).resolve()
        self.bundle = self.base / 'bundle'
        self.bundle.mkdir()
        self.root = self.base / 'hold'
        self.route = ['https://project.invalid/src', 'https://mirror.invalid/release']
        self.files = {'configure': (b'touch EXECUTED\n', 0o755), 'main.c': (b'x', 0o644)}
        self.reference = self.release = archive(self.files)
        self.review = dict(schema='origins-fixture-review-v1', reviewer='reviewer',
                           route=self.route, release_owner='project', reference_owner='witness',
                           reference_url='https://witness.invalid/tag', revision='a'*40,
                           signer='b'*40, state='active', expires=200)
        self.retrieval = dict(route=self.route, first_seen=10, retrieved=15,
                              tag='v1', revision='a'*40)
        self.proof = dict(reference_url=self.review['reference_url'], tag='v1',
                          revision='a'*40, signer='b'*40, status='signed', expires=150,
                          reference_sha256=digest(self.reference))

    def prepare(self):
        def write(name, record):
            data = json.dumps(record).encode()
            (self.bundle / name).write_bytes(data)
            return digest(data)
        (self.bundle / 'release.tar.gz').write_bytes(self.release)
        (self.bundle / 'reference.tar.gz').write_bytes(self.reference)
        (self.bundle / 'source.kv').write_text(
            f'record_type=source\nsource_uri={self.route[0]}\nsource_kind=release-archive\n'
            f'source_hash_alg=sha256\nsource_hash={digest(self.release)}\n'
            f'source_size={len(self.release)}\nverification_result=defer\n'
            'result_label=source-authenticity-not-proven\n')
        write('retrieval.json', self.retrieval)
        self.review.update(release_sha256=digest(self.release),
                           reference_sha256=digest(self.reference),
                           proof_sha256=write('proof.json', self.proof))
        self.pin = write('review.json', self.review)

    def invoke(self, code=0):
        result = subprocess.run([sys.executable, '-B', str(ROOT / 'tools/quarantine.py'),
                                 str(self.root), str(self.bundle), self.pin, '100'],
                                cwd=self.base, capture_output=True, timeout=10)
        self.assertEqual(result.returncode, code, result.stderr)
        self.assertNotIn(b'Traceback', result.stderr)
        if code == 2:
            self.assertIn(b'[BLOCKED]', result.stderr)
        if code:
            self.assertFalse(result.stdout)
            return
        data = (self.root / 'receipt.json').read_bytes()
        self.assertEqual(result.stdout.decode().strip(), digest(data))
        receipt = json.loads(data)
        self.assertEqual(receipt['decision'], 'hold')
        return receipt

    def test_command(self):
        for option, expected in [('--help', 0), ('--version', 0), ('--approve', 64)]:
            result = subprocess.run([sys.executable, '-B', str(ROOT / 'tools/quarantine.py'),
                                     option], cwd=self.base, capture_output=True, timeout=10)
            self.assertEqual(result.returncode, expected, result.stderr)
            self.assertEqual(bool(result.stdout), expected == 0)
            self.assertEqual(bool(result.stderr), expected != 0)
        self.assertFalse(self.root.exists())

    def test_preserve_and_retry(self):
        self.prepare()
        receipt = self.invoke()
        self.assertEqual(receipt['reasons'], ['synthetic-evidence'])
        self.assertEqual(receipt['differences'], {})
        for item in self.bundle.iterdir():
            ref = receipt['objects'][item.name]
            data = item.read_bytes()
            self.assertEqual(ref, dict(sha256=digest(data), size=len(data)))
            self.assertEqual((self.root / 'objects' / ref['sha256']).read_bytes(), data)
        self.assertEqual(receipt['retrieval'], self.retrieval)
        self.assertEqual(receipt['schema'], 'origins-quarantine-v1')
        self.assertEqual(receipt['as_of'], 100)
        self.assertEqual(receipt['package'], 'base/fixture/1')
        self.assertEqual((self.root / 'receipt.json').stat().st_mode & 0o777, 0o400)
        self.assertEqual(receipt['review'], self.review)
        self.assertEqual(receipt['proof'], self.proof)
        self.invoke(1)
        self.assertEqual(json.loads((self.root / 'receipt.json').read_bytes()), receipt)
        self.assertFalse((self.base / 'EXECUTED').exists())

    def test_release_changes(self):
        self.release = archive({'configure': (b'changed', 0o755),
                                'Makefile': (b'new', 0o644), 'main.c': (b'x', 0o755)})
        self.prepare()
        receipt = self.invoke()
        self.assertIn('tree-difference', receipt['reasons'])
        diff = receipt['differences']
        self.assertEqual(set(diff), {'Makefile', 'main.c', 'configure'})
        self.assertIsNone(diff['Makefile']['reference'])
        self.assertEqual(diff['configure']['release']['sha256'], digest(b'changed'))
        self.assertFalse(diff['main.c']['reference']['executable'])
        self.assertTrue(diff['main.c']['release']['executable'])

    def test_identity_holds(self):
        for index, (target, changes, reason) in enumerate([
                ('review', dict(state='rotating'), 'rotation'),
                ('review', dict(state='revoked'), 'revoked'),
                ('review', dict(expires=100), 'expired-review'),
                ('review', dict(reference_owner='project'), 'shared-control'),
                ('retrieval', dict(route=[self.route[0], 'https://other.invalid/a']), 'location'),
                ('retrieval', dict(revision='d'*40), 'retag'),
                ('proof', dict(tag='v2'), 'retag'),
                ('proof', dict(status='unsigned', signer='none'), 'unsigned'),
                ('proof', dict(status='revoked'), 'revoked'),
                ('proof', dict(expires=100), 'expired-proof'),
                ('proof', dict(reference_url='https://other.invalid/a'), 'location'),
                ('proof', dict(signer='c'*40), 'signer'),
                ('proof', dict(reference_sha256='c'*64), 'proof-subject')]):
            with self.subTest(reason=reason):
                self.root = self.base / str(index)
                with mock.patch.dict(getattr(self, target), changes):
                    self.prepare()
                    self.assertIn(reason, self.invoke()['reasons'])

    def test_substitution_and_bounds(self):
        for name in ('review.json', 'release.tar.gz', 'reference.tar.gz', 'proof.json',
                     'source.kv', 'retrieval.json'):
            with self.subTest(name=name):
                self.root = self.base / name
                self.prepare()
                path = self.bundle / name
                data = path.read_bytes()
                if name == 'retrieval.json':
                    data = b'{"tag":"v1",' + data[1:]
                elif name == 'source.kv':
                    data += b'source_size=1\n'
                else:
                    data += b' '
                path.write_bytes(data)
                self.invoke(2)
                self.assertFalse((self.root / 'receipt.json').exists())
        self.root = self.base / 'oversize'
        self.prepare()
        with (self.bundle / 'release.tar.gz').open('wb') as out:
            out.truncate(16 * 1024 * 1024 + 1)
        self.invoke(2)
        self.assertFalse((self.root / 'receipt.json').exists())

    def test_reviewed_release_pin(self):
        self.prepare()
        review = (self.bundle / 'review.json').read_bytes()
        pin = self.pin
        self.release = archive({'configure': (b'other', 0o755)})
        self.prepare()
        (self.bundle / 'review.json').write_bytes(review)
        self.pin = pin
        self.invoke(2)
        self.assertFalse((self.root / 'receipt.json').exists())
        retained = self.root / 'objects' / digest(self.release)
        self.assertEqual(retained.read_bytes(), self.release)

    def test_invalid_inputs(self):
        for index, changes in enumerate([dict(tag='v1', extra='no'), dict(retrieved=True),
                                         dict(first_seen=20), dict(retrieved=101),
                                         dict(route=['https://user@x.invalid/file']),
                                         dict(route=['https://x.invalid/../a'])]):
            with mock.patch.dict(self.retrieval, changes):
                self.root = self.base / str(index)
                self.prepare()
                self.invoke(2)
                self.assertFalse((self.root / 'receipt.json').exists())
        self.release = archive({'../outside': (b'z', 0o644)})
        self.root = self.base / 'unsafe'
        self.prepare()
        self.invoke(2)
        self.assertFalse((self.base / 'outside').exists())
        self.assertFalse((self.root / 'receipt.json').exists())

    def test_source_record_and_link(self):
        for index, transform in enumerate([lambda b: b.rstrip(b'\n'),
                                           lambda b: b.replace(b'\n', b'\r\n'),
                                           lambda b: b.replace(b'defer', b'pass')]):
            self.root = self.base / str(index)
            self.prepare()
            path = self.bundle / 'source.kv'
            path.write_bytes(transform(path.read_bytes()))
            self.invoke(2)
            self.assertFalse((self.root / 'receipt.json').exists())
        self.root = self.base / 'linked'
        self.prepare()
        path = self.bundle / 'proof.json'
        path.rename(self.base / 'other')
        path.symlink_to(self.base / 'other')
        self.invoke(1)
        self.assertFalse((self.root / 'receipt.json').exists())

    def test_changed_observed_control(self):
        self.retrieval['route'] = [self.route[0], self.proof['reference_url']]
        self.prepare()
        reasons = self.invoke()['reasons']
        self.assertIn('location', reasons)
        self.assertIn('shared-control', reasons)

    def test_interrupt_before_receipt_link(self):
        self.prepare()
        real = q.os.link

        def stop(source, dest, **options):
            if dest == 'receipt.json':
                raise KeyboardInterrupt
            real(source, dest, **options)

        with mock.patch.object(q.os, 'link', stop):
            with self.assertRaises(KeyboardInterrupt):
                q.quarantine(str(self.root), str(self.bundle), self.pin, 100)
        self.assertFalse((self.root / 'receipt.json').exists())
        self.assertEqual(len(list((self.root / 'tmp').iterdir())), 1)
        self.invoke(1)

    def test_interruption(self):
        self.prepare()
        real = q.store.operate
        def interrupt(command, root, sha, size, path):
            real(command, root, sha, size, path)
            raise KeyboardInterrupt
        with mock.patch.object(q.store, 'operate', interrupt):
            with self.assertRaises(KeyboardInterrupt):
                q.quarantine(str(self.root), str(self.bundle), self.pin, 100)
        self.assertFalse((self.root / 'receipt.json').exists())
        self.assertEqual(len(list((self.root / 'objects').iterdir())), 1)
        self.invoke(1)


if __name__ == '__main__':
    unittest.main()
