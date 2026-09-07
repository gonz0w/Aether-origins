#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Optional real-signature host experiment, not production eligibility."""
import copy
import os
import json
from datetime import datetime, timedelta, timezone
import importlib.metadata
from pathlib import Path
import tempfile
import unittest

try:
    from securesystemslib.signer import CryptoSigner
    from tuf.api.metadata import Metadata, Root, Targets, Snapshot, Timestamp
    from tuf.api.metadata import MetaFile, TargetFile
    from tuf.api import exceptions
    from tuf.ngclient import Updater
    from tuf.ngclient.config import UpdaterConfig
    from tuf.ngclient.fetcher import FetcherInterface
except ImportError as error:
    raise SystemExit('TUF-FIXTURE-UNAVAILABLE: explicitly provision pinned dependencies') from error

EXPECTED = {'tuf':'7.0.0', 'securesystemslib':'1.5.1', 'cryptography':'50.0.1',
            'urllib3':'2.7.0', 'cffi':'2.1.1', 'pycparser':'3.0'}
for package, version in EXPECTED.items():
    if importlib.metadata.version(package) != version:
        raise SystemExit('TUF-FIXTURE-VERSION-MISMATCH: ' + package)


class MemoryFetcher(FetcherInterface):
    """Only exact entries are served; no socket or fallback implementation."""
    def __init__(self, files):
        self.files = files

    def _fetch(self, url):
        if url not in self.files:
            raise exceptions.DownloadHTTPError('Fixture entry absent', 404)
        return iter([self.files[url]])


class SignatureTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='origins-tuf-')
        self.addCleanup(self.temp.cleanup)
        self.directory = Path(self.temp.name)
        self.cache = self.directory / 'metadata'
        self.targets_dir = self.directory / 'targets'
        self.cache.mkdir()
        self.targets_dir.mkdir()
        self.expiry = datetime.now(timezone.utc) + timedelta(days=1)
        self.keys = {name:CryptoSigner.generate_ed25519()
                     for name in ('root', 'targets', 'snapshot', 'timestamp')}
        self.root = Metadata(Root(expires=self.expiry, consistent_snapshot=False))
        for name, signer in self.keys.items():
            self.root.signed.add_key(signer.public_key, name)
        self.root.sign(self.keys['root'])
        self.bootstrap = self.root.to_bytes()
        self.payload = b'synthetic source bytes\n'
        self.targets = Metadata(Targets(expires=self.expiry, targets={
            'fixture.txt':TargetFile.from_data('fixture.txt', self.payload)}))
        self.files = {'https://fixture.invalid/targets/fixture.txt':self.payload}
        self.publish()

    def tearDown(self):
        # Only public test metadata/payload/cache is serialized. Signing keys
        # remain ephemeral objects in memory and are never included.
        destination = os.environ.get('ORIGINS_TUF_EVIDENCE')
        if destination and hasattr(self, 'files'):
            parent = Path(destination)
            parent.mkdir(parents=True, exist_ok=True)
            folder = Path(tempfile.mkdtemp(prefix=self._testMethodName + '-', dir=parent))
            record = {'bootstrap':self.bootstrap.hex(),
                      'repository':{k:v.hex() for k, v in self.files.items()},
                      'cache':{p.name:p.read_bytes().hex() for p in self.cache.iterdir()
                               if p.is_file()}}
            (folder / 'public-metadata.json').write_text(json.dumps(record, indent=2) + '\n')

    def publish(self, version=1, target_signer=None, expiry=None, wrong_snapshot=False):
        self.targets.sign(target_signer or self.keys['targets'])
        target_bytes = self.targets.to_bytes()
        snapshot = Metadata(Snapshot(version=version, expires=self.expiry, meta={
            'targets.json':MetaFile.from_data(self.targets.signed.version, target_bytes, ["sha256"])}))
        snapshot.sign(self.keys['snapshot'])
        snapshot_bytes = snapshot.to_bytes()
        timestamp = Metadata(Timestamp(version=version, expires=expiry or self.expiry,
            snapshot_meta=MetaFile.from_data(version + int(wrong_snapshot), snapshot_bytes, ["sha256"])))
        timestamp.sign(self.keys['timestamp'])
        self.files.update({'https://fixture.invalid/metadata/targets.json':target_bytes,
                           'https://fixture.invalid/metadata/snapshot.json':snapshot_bytes,
                           'https://fixture.invalid/metadata/timestamp.json':timestamp.to_bytes()})

    def client(self, config=None):
        return Updater(str(self.cache), 'https://fixture.invalid/metadata/',
                       target_dir=str(self.targets_dir),
                       target_base_url='https://fixture.invalid/targets/',
                       fetcher=MemoryFetcher(self.files), bootstrap=self.bootstrap,
                       config=config)

    def read_target(self, client):
        client.refresh()
        info = client.get_targetinfo('fixture.txt')
        self.assertIsNotNone(info)
        return Path(client.download_target(info)).read_bytes()

    def test_valid_real_ed25519(self):
        self.assertEqual(self.read_target(self.client()), self.payload)

    def test_same_size_target_tampering(self):
        self.files['https://fixture.invalid/targets/fixture.txt'] = b'!' * len(self.payload)
        with self.assertRaises(exceptions.LengthOrHashMismatchError):
            self.read_target(self.client())
        self.assertEqual(list(self.targets_dir.iterdir()), [])

    def test_valid_unauthorized_signer(self):
        self.publish(target_signer=CryptoSigner.generate_ed25519())
        with self.assertRaises(exceptions.UnsignedMetadataError):
            self.read_target(self.client())
        self.assertEqual(list(self.targets_dir.iterdir()), [])

    def test_threshold_shortfall(self):
        second = CryptoSigner.generate_ed25519()
        self.root.signed.add_key(second.public_key, 'targets')
        self.root.signed.roles['targets'].threshold = 2
        self.root.sign(self.keys['root'])
        self.bootstrap = self.root.to_bytes()
        with self.assertRaises(exceptions.UnsignedMetadataError):
            self.read_target(self.client())

    def test_expired_timestamp(self):
        self.publish(expiry=datetime.now(timezone.utc) - timedelta(days=1))
        with self.assertRaises(exceptions.ExpiredMetadataError):
            self.read_target(self.client())
        self.assertEqual(list(self.targets_dir.iterdir()), [])

    def test_mixed_snapshot_version(self):
        self.publish(wrong_snapshot=True)
        with self.assertRaises(exceptions.BadVersionNumberError):
            self.read_target(self.client())

    def test_new_client_preserves_rollback_floor(self):
        self.publish(version=2)
        self.assertEqual(self.read_target(self.client()), self.payload)
        before = (self.cache / 'timestamp.json').read_bytes()
        self.publish(version=1)
        with self.assertRaises(exceptions.BadVersionNumberError):
            self.client().refresh()
        self.assertEqual((self.cache / 'timestamp.json').read_bytes(), before)

    def test_authorized_root_rotation(self):
        new_key = CryptoSigner.generate_ed25519()
        rotated = copy.deepcopy(self.root)
        rotated.signed.version = 2
        rotated.signed.revoke_key(self.keys['root'].public_key.keyid, 'root')
        rotated.signed.add_key(new_key.public_key, 'root')
        rotated.sign(self.keys['root'])
        rotated.sign(new_key, append=True)
        self.files['https://fixture.invalid/metadata/2.root.json'] = rotated.to_bytes()
        self.assertEqual(self.read_target(self.client()), self.payload)
        self.assertEqual(Metadata.from_file(str(self.cache / 'root.json')).signed.version, 2)

    def test_unauthorized_root_rotation(self):
        rotated = copy.deepcopy(self.root)
        rotated.signed.version = 2
        rotated.sign(CryptoSigner.generate_ed25519())
        self.files['https://fixture.invalid/metadata/2.root.json'] = rotated.to_bytes()
        with self.assertRaises(exceptions.UnsignedMetadataError):
            self.client().refresh()

    def test_metadata_length_limit(self):
        with self.assertRaises(exceptions.DownloadLengthMismatchError):
            self.client(UpdaterConfig(timestamp_max_length=8)).refresh()


if __name__ == '__main__':
    unittest.main(verbosity=2)
