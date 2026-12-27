#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Optional real-signature host experiment, not production eligibility."""
import copy
import os
import json
from itertools import repeat
from datetime import datetime, timedelta, timezone
import importlib.metadata
from pathlib import Path
import tempfile
import subprocess
import signal
import sys
import unittest
from unittest import mock

try:
    from securesystemslib.signer import CryptoSigner
    from tuf.api.metadata import Metadata, Root, Targets, Snapshot, Timestamp
    from tuf.api.metadata import MetaFile, TargetFile, Delegations, DelegatedRole
    from tuf.api import exceptions
    from tuf.ngclient import Updater
    from tuf.ngclient.config import UpdaterConfig
    from tuf.ngclient.fetcher import FetcherInterface
except ImportError as error:
    raise SystemExit('TUF-FIXTURE-UNAVAILABLE: explicitly provision pinned dependencies') from error

from tuf_bounded_profile import TransferBudget, download_reference
from tuf_bounded_profile import ProfileRejected, download_top_level

EXPECTED = {'tuf':'7.0.0', 'securesystemslib':'1.5.1', 'cryptography':'50.0.1',
            'urllib3':'2.7.0', 'cffi':'2.1.1', 'pycparser':'3.0'}
for package, version in EXPECTED.items():
    if importlib.metadata.version(package) != version:
        raise SystemExit('TUF-FIXTURE-VERSION-MISMATCH: ' + package)


class MemoryFetcher(FetcherInterface):
    """Only exact entries are served; no socket or fallback implementation."""
    def __init__(self, files):
        self.files = files
        self.requests = []

    def _fetch(self, url):
        self.requests.append(url)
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
        self.delegated = {}
        self.child_results = []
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
                      'child_results':self.child_results,
                      'repository':{k:v.hex() for k, v in self.files.items()},
                      'cache':{p.name:p.read_bytes().hex() for p in self.cache.iterdir()
                               if p.is_file()}}
            (folder / 'public-metadata.json').write_text(json.dumps(record, indent=2) + '\n')

    def publish(self, version=1, target_signer=None, expiry=None, wrong_snapshot=False):
        self.targets.sign(target_signer or self.keys['targets'])
        target_bytes = self.targets.to_bytes()
        snapshot = Metadata(Snapshot(version=version, expires=self.expiry, meta={
            'targets.json':MetaFile.from_data(self.targets.signed.version, target_bytes, ["sha256"])}))
        for name, data in self.delegated.items():
            snapshot.signed.meta[name + '.json'] = MetaFile.from_data(1, data, ['sha256'])
            self.files['https://fixture.invalid/metadata/' + name + '.json'] = data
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

    def delegate(self):
        signer = CryptoSigner.generate_ed25519()
        role = DelegatedRole('packages', [signer.public_key.keyid], 1,
                             False, paths=['allowed/*'])
        self.targets.signed.targets = {}
        self.targets.signed.delegations = Delegations(
            {signer.public_key.keyid:signer.public_key}, {'packages':role})
        paths = ['allowed/item.txt', 'Allowed/item.txt', 'other/item.txt']
        delegated = Metadata(Targets(expires=self.expiry, targets={
            path:TargetFile.from_data(path, self.payload) for path in paths}))
        delegated.sign(signer)
        self.delegated['packages'] = delegated.to_bytes()
        for path in paths:
            self.files['https://fixture.invalid/targets/' + path] = self.payload
        self.publish()

    def test_delegated_authorized_target(self):
        self.delegate()
        client = self.client()
        client.refresh()
        info = client.get_targetinfo('allowed/item.txt')
        self.assertIsNotNone(info)
        self.assertEqual(Path(client.download_target(info)).read_bytes(), self.payload)

    def test_delegated_outside_and_case_changed_paths(self):
        self.delegate()
        client = self.client()
        client.refresh()
        for path in ('Allowed/item.txt', 'other/item.txt'):
            self.assertIsNone(client.get_targetinfo(path))
        self.assertEqual(list(self.targets_dir.iterdir()), [])
        self.assertFalse((self.cache / 'packages.json').exists())

    def test_delegation_limit_returns_no_target_observation(self):
        self.delegate()
        client = self.client(UpdaterConfig(max_delegations=0))
        client.refresh()
        self.assertIsNone(client.get_targetinfo('allowed/item.txt'))
        self.assertFalse((self.cache / 'packages.json').exists())
        self.assertEqual(list(self.targets_dir.iterdir()), [])
        # Library None is not a named origins exhaustion error. Positive control
        # proves the same signed repository is reachable with adequate budget.
        client = self.client(UpdaterConfig(max_delegations=1))
        self.assertIsNotNone(client.get_targetinfo('allowed/item.txt'))

    def test_rotation_limit_partial_success_observation(self):
        for version in (2, 3):
            rotated = copy.deepcopy(self.root)
            rotated.signed.version = version
            rotated.sign(self.keys['root'])
            self.files['https://fixture.invalid/metadata/' + str(version) + '.root.json'] = rotated.to_bytes()
        client = self.client(UpdaterConfig(max_root_rotations=1))
        self.assertEqual(self.read_target(client), self.payload)
        self.assertEqual(Metadata.from_file(str(self.cache / 'root.json')).signed.version, 2)
        # Observation only: upstream may succeed without reaching available v3.
        # This cannot satisfy origins' proposed explicit exhaustion contract.
        client = self.client(UpdaterConfig(max_root_rotations=3))
        self.assertEqual(self.read_target(client), self.payload)
        self.assertEqual(Metadata.from_file(str(self.cache / 'root.json')).signed.version, 3)

    def test_separate_process_restart_rejects_rollback(self):
        def invoke():
            fixture = self.directory / 'child-input.json'
            fixture.write_text(json.dumps({'bootstrap':self.bootstrap.hex(),
                'files':{k:v.hex() for k, v in self.files.items()},
                'cache':str(self.cache), 'targets':str(self.targets_dir)}))
            result = subprocess.run([sys.executable,
                str(Path(__file__).with_name('tuf_client_worker.py')), str(fixture)],
                capture_output=True, text=True, timeout=10)
            self.child_results.append({'input':json.loads(fixture.read_text()),
                'exit_code':result.returncode, 'stdout':result.stdout,
                'stderr':result.stderr})
            return result
        self.publish(version=2)
        first = invoke()
        self.assertEqual(first.returncode, 0, first.stderr)
        self.assertEqual(first.stdout, self.payload.hex() + '\n')
        before = (self.cache / 'timestamp.json').read_bytes()
        target = self.targets_dir / 'fixture.txt'
        self.assertEqual(target.read_bytes(), self.payload)
        self.publish(version=1)
        second = invoke()
        self.assertEqual(second.returncode, 2, second.stderr)
        self.assertEqual(second.stdout, '')
        self.assertEqual(second.stderr, 'BadVersionNumberError\n')
        self.assertEqual((self.cache / 'timestamp.json').read_bytes(), before)
        self.assertEqual(target.read_bytes(), self.payload)

    def profile(self, budget=2, name='fixture.txt'):
        now = datetime.now(timezone.utc)
        return download_top_level(self.bootstrap, self.cache, self.targets_dir,
                                  MemoryFetcher(self.files), name, budget,
                                  time_window=(now - timedelta(minutes=1), now + timedelta(minutes=1)),
                                  previous_time_floor=now - timedelta(minutes=2))

    def add_roots(self, versions):
        for version in versions:
            rotated = copy.deepcopy(self.root)
            rotated.signed.version = version
            rotated.sign(self.keys['root'])
            self.files['https://fixture.invalid/metadata/' + str(version) + '.root.json'] = rotated.to_bytes()

    def consistent_repository(self):
        self.root.signed.consistent_snapshot = True
        self.root.sign(self.keys['root'])
        self.bootstrap = self.root.to_bytes()
        base = 'https://fixture.invalid/metadata/'
        for role in ('snapshot.json', 'targets.json'):
            self.files[base + '1.' + role] = self.files.pop(base + role)
        digest = self.targets.signed.targets['fixture.txt'].hashes['sha256']
        return 'https://fixture.invalid/targets/' + digest + '.fixture.txt'

    def reference(self):
        now = datetime.now(timezone.utc)
        self.source = MemoryFetcher(self.files)
        return download_reference(self.bootstrap, self.cache, self.targets_dir,
            self.source, 'fixture.txt', time_window=(now - timedelta(minutes=1),
            now + timedelta(minutes=1)), previous_time_floor=now - timedelta(minutes=2))

    def test_reference_rotation(self):
        url = self.consistent_repository()
        self.files[url] = self.payload
        self.add_roots([2, 3, 4])
        self.assertEqual(self.reference().read_bytes(), self.payload)
        self.assertEqual(len(self.source.requests), 8)
        self.assertEqual(self.source.requests[-1], url)
        self.assertTrue(self.source.requests[3].endswith('/5.root.json'))

        with self.assertRaisesRegex(ProfileRejected, 'STAGING'):
            self.reference()
        self.assertEqual(self.source.requests, [])

    def test_reference_rotation_disables_consistency(self):
        self.consistent_repository()
        self.root.signed.consistent_snapshot = False
        self.add_roots([2])
        with self.assertRaisesRegex(ProfileRejected, 'CONSISTENT'):
            self.reference()
        self.assertFalse(any(u.endswith('/snapshot.json') for u in self.source.requests))
        self.assertEqual(list(self.targets_dir.iterdir()), [])

    def test_reference_plain_and_exhausted(self):
        with self.assertRaisesRegex(ProfileRejected, 'CONSISTENT'):
            self.reference()
        self.assertEqual(self.source.requests, [])
        self.consistent_repository()
        self.add_roots([2, 3, 4, 5])
        with self.assertRaisesRegex(ProfileRejected, 'ROOT-BUDGET'):
            self.reference()
        self.assertFalse(any('/targets/' in u for u in self.source.requests))

    def test_reference_signed_role_overflow(self):
        # A signed snapshot length overrides Updater's fallback.
        self.consistent_repository()
        url = 'https://fixture.invalid/metadata/timestamp.json'
        stamp = Metadata.from_bytes(self.files[url])
        stamp.signed.snapshot_meta.length = (1 << 20) + 1
        stamp.sign(self.keys['timestamp'])
        self.files[url] = stamp.to_bytes()
        with self.assertRaisesRegex(ProfileRejected, 'ROLE-LIMIT'):
            self.reference()
        self.assertEqual(self.source.requests[-1], url)
        self.assertFalse((self.cache / 'snapshot.json').exists())

    def test_reference_targets_overflow(self):
        self.targets.signed.unrecognized_fields['padding'] = 'x' * (1 << 20)
        self.publish()
        self.consistent_repository()
        with self.assertRaisesRegex(ProfileRejected, 'ROLE-LIMIT'):
            self.reference()
        self.assertTrue(self.source.requests[-1].endswith('/1.snapshot.json'))
        self.assertFalse((self.cache / 'targets.json').exists())

    def test_transfer_reservations(self):
        base = 'https://fixture.invalid/metadata/'
        mib = 1 << 20
        for extra in (0, 1):
            source = MemoryFetcher({})
            guard = TransferBudget(source)
            for name, size in [(f'{v}.root.json', mib) for v in range(2, 6)] + [
                    ('timestamp.json', 16384), ('1.snapshot.json', mib)]:
                with self.assertRaises(exceptions.DownloadHTTPError):
                    guard.download_bytes(base + name, size)
            target = base + '1.targets.json'
            source.files[target] = b'ok'
            if extra:
                with self.assertRaisesRegex(ProfileRejected, 'TOTAL'):
                    guard.download_bytes(target, mib - 16384 + extra)
                self.assertNotIn(target, source.requests)
            else:
                self.assertEqual(guard.download_bytes(target, mib - 16384), b'ok')
                self.assertEqual(guard.reserved, 6 * mib)
                with self.assertRaisesRegex(ProfileRejected, 'REQUEST'):
                    guard.download_bytes(base + '2.targets.json', 1)
                self.assertEqual(len(source.requests), 7)

    def test_transfer_scope(self):
        source = MemoryFetcher({})
        guard = TransferBudget(source)
        base = 'https://fixture.invalid/metadata/'
        for name, size in [('timestamp.json', 16385), ('1.root.json', 1048577),
                           ('1.other.json', 1), ('targets.json', 1)]:
            with self.assertRaises(ProfileRejected):
                guard.download_bytes(base + name, size)
        self.assertEqual(source.requests, [])
        for v in range(2, 6):
            with self.assertRaises(exceptions.DownloadHTTPError):
                guard.download_bytes(base + f'{v}.root.json', 1)
        for v in (2, 6):
            with self.assertRaises(ProfileRejected):
                guard.download_bytes(base + f'{v}.root.json', 1)
        url = 'https://fixture.invalid/targets/' + 'a' * 64 + '.fixture.txt'
        with self.assertRaises(ProfileRejected):
            guard.download_file(url, (1 << 30) + 1)
        with self.assertRaises(exceptions.DownloadHTTPError):
            with guard.download_file(url, 1 << 30):
                pass
        with self.assertRaises(ProfileRejected):
            guard.download_file(url, 1)
        self.assertEqual(source.requests.count(url), 1)

    def test_profile_consistent_snapshot(self):
        path = self.consistent_repository()
        self.files[path] = self.files.pop('https://fixture.invalid/targets/fixture.txt')
        self.assertEqual(self.profile().read_bytes(), self.payload)

    def test_profile_no_unprefixed_fallback(self):
        path = self.consistent_repository()
        fetcher = MemoryFetcher(self.files)
        now = datetime.now(timezone.utc)
        with self.assertRaises(exceptions.DownloadHTTPError) as error:
            self.timed_profile((now - timedelta(minutes=1), now + timedelta(minutes=1)),
                               now - timedelta(minutes=2), fetcher)
        self.assertEqual(error.exception.status_code, 404)
        self.assertEqual([url for url in fetcher.requests if '/targets/' in url], [path])
        self.assertEqual(list(self.targets_dir.iterdir()), [])

    def test_profile_top_level_and_below_budget(self):
        self.assertEqual(self.profile().read_bytes(), self.payload)
        self.add_roots([2])
        self.assertEqual(self.profile().read_bytes(), self.payload)
        self.assertEqual(Metadata.from_file(str(self.cache / 'root.json')).signed.version, 2)

    def test_profile_exact_budget_rejects_and_retains_floor(self):
        self.add_roots([2, 3])
        with self.assertRaisesRegex(ProfileRejected, '^PROFILE-ROOT-BUDGET-REACHED$'):
            self.profile()
        self.assertEqual(list(self.targets_dir.iterdir()), [])
        self.assertEqual(Metadata.from_file(str(self.cache / 'root.json')).signed.version, 3)
        # Retrying with cached history cannot silently reset the count/floor.
        with self.assertRaisesRegex(ProfileRejected, '^PROFILE-ROOT-BUDGET-REACHED$'):
            self.profile()
        self.assertEqual(list(self.targets_dir.iterdir()), [])

    def test_profile_over_budget_rejects(self):
        self.add_roots([2, 3, 4])
        with self.assertRaisesRegex(ProfileRejected, '^PROFILE-ROOT-BUDGET-REACHED$'):
            self.profile()
        self.assertEqual(list(self.targets_dir.iterdir()), [])
        self.assertEqual(Metadata.from_file(str(self.cache / 'root.json')).signed.version, 3)

    def test_profile_delegated_repository_rejects(self):
        self.delegate()
        with self.assertRaisesRegex(ProfileRejected, '^PROFILE-DELEGATIONS-UNSUPPORTED$'):
            self.profile(name='allowed/item.txt')
        self.assertEqual(list(self.targets_dir.iterdir()), [])
        self.assertFalse((self.cache / 'packages.json').exists())

    def test_profile_empty_delegations_rejects(self):
        self.targets.signed.delegations = Delegations({}, {})
        self.publish()
        with self.assertRaisesRegex(ProfileRejected, '^PROFILE-DELEGATIONS-UNSUPPORTED$'):
            self.profile()
        self.assertEqual(list(self.targets_dir.iterdir()), [])

    def test_profile_absence_is_distinct(self):
        with self.assertRaisesRegex(ProfileRejected, '^PROFILE-TARGET-ABSENT$'):
            self.profile(name='absent.txt')
        self.assertEqual(list(self.targets_dir.iterdir()), [])

    def test_profile_invalid_budget_has_no_effect(self):
        for budget in (0, 33, -1, True, '2'):
            with self.assertRaisesRegex(ProfileRejected, '^PROFILE-ROOT-BUDGET-INVALID$'):
                self.profile(budget=budget)
        self.assertEqual(list(self.cache.iterdir()), [])
        self.assertEqual(list(self.targets_dir.iterdir()), [])

    def cache_worker(self, phase=None):
        data = {'bootstrap':self.bootstrap.hex(),
                'files':{k:v.hex() for k, v in self.files.items()},
                'cache':str(self.cache), 'targets':str(self.targets_dir)}
        if phase:
            data['interrupt_timestamp'] = phase
        fixture = self.directory / 'cache-worker.json'
        fixture.write_text(json.dumps(data))
        result = subprocess.run([sys.executable,
            str(Path(__file__).with_name('tuf_client_worker.py')), str(fixture)],
            capture_output=True, text=True, timeout=10)
        self.child_results.append({'input':data, 'exit_code':result.returncode,
            'stdout':result.stdout, 'stderr':result.stderr,
            'cache_after':{p.name:p.read_bytes().hex() for p in self.cache.iterdir()
                           if p.is_file()}})
        return result

    def interrupted_timestamp(self, phase):
        self.assertEqual(self.read_target(self.client()), self.payload)
        old = (self.cache / 'timestamp.json').read_bytes()
        self.publish(version=2)
        new = self.files['https://fixture.invalid/metadata/timestamp.json']
        result = self.cache_worker(phase)
        self.assertEqual(result.returncode, -signal.SIGKILL, result.stderr)
        self.assertEqual(result.stdout, '')
        self.assertEqual(result.stderr, 'TIMESTAMP-' + phase + '\n')
        self.assertEqual((self.cache / 'timestamp.json').read_bytes(),
                         old if phase == 'before' else new)
        self.publish(version=1)
        result = self.cache_worker()
        if phase == 'after':
            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertEqual(result.stderr, 'BadVersionNumberError\n')
            self.assertEqual(result.stdout, '')
            self.assertEqual((self.cache / 'timestamp.json').read_bytes(), new)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout, self.payload.hex() + '\n')
            self.assertEqual((self.cache / 'timestamp.json').read_bytes(), old)
        self.publish(version=2)
        retry = self.cache_worker()
        self.assertEqual(retry.returncode, 0, retry.stderr)
        self.assertEqual(retry.stdout, self.payload.hex() + '\n')
        self.assertEqual((self.cache / 'timestamp.json').read_bytes(), new)

    def test_kill_before_timestamp_publish(self):
        self.interrupted_timestamp('before')

    def test_kill_after_timestamp_publish(self):
        self.interrupted_timestamp('after')

    def test_stale_backup_restoration_loses_floor_observation(self):
        self.assertEqual(self.read_target(self.client()), self.payload)
        names = ('timestamp.json', 'snapshot.json', 'targets.json')
        backup = {name:(self.cache / name).read_bytes() for name in names}
        self.publish(version=2)
        self.assertEqual(self.read_target(self.client()), self.payload)
        for name, data in backup.items():
            (self.cache / name).write_bytes(data)
        self.publish(version=1)
        result = self.cache_worker()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, self.payload.hex() + '\n')
        self.assertEqual((self.cache / 'timestamp.json').read_bytes(), backup['timestamp.json'])
        # This passing observation demonstrates missing rollback-resistant
        # backup recovery, not acceptable origins freshness behavior.

    def test_invalid_history_fallback_loses_floor_observation(self):
        self.publish(version=2)
        self.assertEqual(self.read_target(self.client()), self.payload)
        for name in ('timestamp.json', 'snapshot.json'):
            (self.cache / name).write_bytes(b'invalid cached metadata')
        self.publish(version=1)
        result = self.cache_worker()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, self.payload.hex() + '\n')
        self.assertEqual(Metadata.from_file(str(self.cache / 'timestamp.json')).signed.version, 1)

    def timed_profile(self, window, floor, fetcher=None):
        return download_top_level(self.bootstrap, self.cache, self.targets_dir,
            fetcher or MemoryFetcher(self.files), 'fixture.txt',
            time_window=window, previous_time_floor=floor)

    def test_time_missing_inputs_have_no_effect(self):
        now = datetime.now(timezone.utc)
        fetcher = MemoryFetcher(self.files)
        for window, floor in ((None, now), ((now, now), None)):
            with self.assertRaisesRegex(ProfileRejected, '^PROFILE-TIME-UNKNOWN$'):
                self.timed_profile(window, floor, fetcher)
        self.assertEqual(fetcher.requests, [])
        self.assertEqual(list(self.cache.iterdir()), [])

    def test_time_invalid_inputs_have_no_effect(self):
        now = datetime.now(timezone.utc)
        for window in ((now + timedelta(seconds=1), now),
                       (now.replace(tzinfo=None), now), [now, now]):
            with self.assertRaisesRegex(ProfileRejected, '^PROFILE-TIME-INVALID$'):
                self.timed_profile(window, now - timedelta(minutes=1))
        self.assertEqual(list(self.cache.iterdir()), [])

    def test_time_floor_regression(self):
        now = datetime.now(timezone.utc)
        with self.assertRaisesRegex(ProfileRejected, '^PROFILE-TIME-REGRESSION$'):
            self.timed_profile((now - timedelta(seconds=5), now + timedelta(minutes=1)), now)
        self.assertEqual(list(self.cache.iterdir()), [])

    def test_time_clock_outside_window_before_fetch(self):
        now = datetime.now(timezone.utc)
        fetcher = MemoryFetcher(self.files)
        with self.assertRaisesRegex(ProfileRejected, '^PROFILE-TIME-OUTSIDE-WINDOW$'):
            self.timed_profile((now + timedelta(minutes=1), now + timedelta(minutes=2)),
                               now, fetcher)
        self.assertEqual(fetcher.requests, [])
        self.assertEqual(list(self.cache.iterdir()), [])

    def test_time_interval_reaches_metadata_expiry(self):
        now = datetime.now(timezone.utc)
        # Metadata expires at second precision; use the serialized expiry.
        expiry = Metadata.from_bytes(self.files['https://fixture.invalid/metadata/timestamp.json']).signed.expires
        for upper in (expiry, expiry + timedelta(seconds=1)):
            with self.assertRaisesRegex(ProfileRejected, '^PROFILE-TIME-EXPIRY$'):
                self.timed_profile((now - timedelta(minutes=1), upper),
                                   now - timedelta(minutes=2))
        self.assertEqual(list(self.targets_dir.iterdir()), [])
        self.assertEqual(self.read_target(self.client()), self.payload)

    def test_time_escapes_after_refresh(self):
        now = datetime.now(timezone.utc)
        window = (now - timedelta(seconds=1), now + timedelta(seconds=1))
        with mock.patch('tuf_bounded_profile.now_utc',
                        side_effect=[now, now + timedelta(seconds=2)]):
            with self.assertRaisesRegex(ProfileRejected, '^PROFILE-TIME-OUTSIDE-WINDOW$'):
                self.timed_profile(window, window[0])
        self.assertEqual(list(self.targets_dir.iterdir()), [])
        self.assertTrue((self.cache / 'timestamp.json').exists())

    def test_time_escapes_after_download_retains_cache(self):
        now = datetime.now(timezone.utc)
        window = (now - timedelta(seconds=1), now + timedelta(seconds=1))
        with mock.patch('tuf_bounded_profile.now_utc',
                        side_effect=[now, now, now + timedelta(seconds=2)]):
            with self.assertRaisesRegex(ProfileRejected, '^PROFILE-TIME-OUTSIDE-WINDOW$'):
                self.timed_profile(window, window[0])
        self.assertEqual((self.targets_dir / 'fixture.txt').read_bytes(), self.payload)

    def store_command(self, *arguments):
        script = Path(__file__).resolve().parents[1] / 'tools/source-store.sh'
        result = subprocess.run(['sh', str(script), *map(str, arguments)],
                                capture_output=True, timeout=10)
        self.child_results.append({'command':['sh', str(script), *map(str, arguments)],
                                  'exit_code':result.returncode,
                                  'stdout_hex':result.stdout.hex(),
                                  'stderr_hex':result.stderr.hex()})
        return result

    def signed_reference(self):
        info = Metadata.from_file(str(self.cache / 'targets.json')).signed.targets['fixture.txt']
        return info.hashes['sha256'], info.length

    def test_signed_target_roundtrip_into_origins_store(self):
        downloaded = self.profile().resolve()
        digest, size = self.signed_reference()
        store = self.directory.resolve() / 'origins-store'
        self.assertEqual(self.store_command('init', store).returncode, 0)
        for _ in range(2):
            result = self.store_command('put', store, digest, size, downloaded)
            self.assertEqual(result.returncode, 0, result.stderr)
            current_inode = (store / 'objects' / digest).stat().st_ino
            if _ == 0:
                first_inode = current_inode
            else:
                self.assertEqual(current_inode, first_inode)
        self.assertEqual(self.store_command('verify', store, digest, size).returncode, 0)
        result = self.store_command('get', store, digest, size)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, self.payload)
        self.assertEqual((store / 'objects' / digest).read_bytes(), self.payload)

    def test_changed_download_rejects_store_admission(self):
        downloaded = self.profile().resolve()
        digest, size = self.signed_reference()
        downloaded.write_bytes(b'!' * size)
        store = self.directory.resolve() / 'origins-store'
        self.assertEqual(self.store_command('init', store).returncode, 0)
        result = self.store_command('put', store, digest, size, downloaded)
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn(b'ORIGINS-IDENTITY-MISMATCH:', result.stderr)
        self.assertEqual(result.stdout, b'')
        self.assertEqual(list((store / 'objects').iterdir()), [])

    def test_profile_full_gib_to_store(self):
        # SHA-256 of exactly 1 GiB of zero bytes. Keep the stream out of
        # the in-memory repository and its hex-encoded evidence records.
        digest = '49bc20df15e412a64472421e13fe86ff1c5165e18b2afccf160d4dc19fe68a14'
        self.targets.signed.targets['fixture.txt'] = TargetFile(
            1 << 30, {'sha256': digest}, 'fixture.txt')
        self.publish()
        url = self.consistent_repository()
        del self.files['https://fixture.invalid/targets/fixture.txt']

        class StreamingFetcher(MemoryFetcher):
            def _fetch(self, requested):
                if requested == url:
                    self.requests.append(requested)
                    return repeat(bytes(65536), 16384)
                return super()._fetch(requested)

        now = datetime.now(timezone.utc)
        fetcher = StreamingFetcher(self.files)
        path = download_reference(self.bootstrap, self.cache, self.targets_dir,
            fetcher, 'fixture.txt', time_window=(now - timedelta(minutes=1),
            now + timedelta(minutes=1)), previous_time_floor=now - timedelta(minutes=2)).resolve()
        self.assertEqual(fetcher.requests.count(url), 1)
        self.assertEqual(self.signed_reference(), (digest, 1 << 30))
        self.assertEqual(path.stat().st_size, 1 << 30)
        store = self.directory.resolve() / 'origins-store'
        for command in [('init', store), ('put', store, digest, 1 << 30, path),
                        ('verify', store, digest, 1 << 30)]:
            result = self.store_command(*command)
            self.assertEqual(result.returncode, 0, result.stderr)

    def test_profile_excess_payload_rejected(self):
        self.files['https://fixture.invalid/targets/fixture.txt'] += b'!'
        with self.assertRaises(exceptions.DownloadLengthMismatchError):
            self.profile()
        self.assertEqual(list(self.targets_dir.iterdir()), [])

    def test_profile_oversized_signed_target_not_fetched(self):
        self.targets.signed.targets['fixture.txt'].length = (1 << 30) + 1
        self.publish()
        now = datetime.now(timezone.utc)
        fetcher = MemoryFetcher(self.files)
        with self.assertRaisesRegex(ProfileRejected, '^PROFILE-TARGET-LIMIT$'):
            self.timed_profile((now - timedelta(minutes=1), now + timedelta(minutes=1)),
                               now - timedelta(minutes=2), fetcher)
        self.assertNotIn('https://fixture.invalid/targets/fixture.txt', fetcher.requests)
        self.assertEqual(list(self.targets_dir.iterdir()), [])

    def test_profile_exact_size_limit_reaches_payload_verification(self):
        self.targets.signed.targets['fixture.txt'].length = 1 << 30
        self.publish()
        now = datetime.now(timezone.utc)
        fetcher = MemoryFetcher(self.files)
        with self.assertRaises(exceptions.LengthOrHashMismatchError):
            self.timed_profile((now - timedelta(minutes=1), now + timedelta(minutes=1)),
                               now - timedelta(minutes=2), fetcher)
        self.assertIn('https://fixture.invalid/targets/fixture.txt', fetcher.requests)
        self.assertEqual(list(self.targets_dir.iterdir()), [])

    def test_profile_requires_store_compatible_sha256(self):
        self.targets.signed.targets['fixture.txt'] = TargetFile.from_data(
            'fixture.txt', self.payload, ['sha512'])
        self.publish()
        now = datetime.now(timezone.utc)
        fetcher = MemoryFetcher(self.files)
        with self.assertRaisesRegex(ProfileRejected, '^PROFILE-TARGET-SHA256-REQUIRED$'):
            self.timed_profile((now - timedelta(minutes=1), now + timedelta(minutes=1)),
                               now - timedelta(minutes=2), fetcher)
        self.assertNotIn('https://fixture.invalid/targets/fixture.txt', fetcher.requests)
        self.assertEqual(list(self.targets_dir.iterdir()), [])

    def test_metadata_length_limit(self):
        with self.assertRaises(exceptions.DownloadLengthMismatchError):
            self.client(UpdaterConfig(timestamp_max_length=8)).refresh()


if __name__ == '__main__':
    unittest.main(verbosity=2)
