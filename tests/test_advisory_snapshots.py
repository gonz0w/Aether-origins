# SPDX-License-Identifier: BSD-2-Clause
"""Inert provider evidence. No actual advisories or catalog queries."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


def digest(data):
    return hashlib.sha256(data).hexdigest()


class FeedTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name).resolve()
        self.providers = {}
        self.feed = self.base / 'osv.json'
        for name in ('upstream', 'distribution', 'osv', 'rustsec', 'go', 'malicious'):
            self.snapshot = dict(provider=name, published=90, expires=110, complete=True,
                                 coverage=['native', 'rust', 'go', 'git'],
                                 notices={'notice-1': 'active'})
            self.write(name)
        self.snapshot['provider'] = 'osv'

    def write(self, name='osv'):
        data = json.dumps(self.snapshot).encode()
        (self.base / (name + '.json')).write_bytes(data)
        self.providers[name] = dict(sha256=digest(data), retrieved=99, previous_published=80,
                                    previous_sha256='0'*64, max_age=20)

    def invoke(self, code=2, bad_pin=False):
        manifest = dict(schema='origins-feed-set-fixture-v1', providers=self.providers)
        data = json.dumps(manifest).encode()
        (self.base / 'manifest.json').write_bytes(data)
        result = subprocess.run([sys.executable, '-B', str(ROOT / 'tools/advisory_snapshots.py'),
                                 str(self.base), '0'*64 if bad_pin else digest(data), '100'],
                                timeout=10, capture_output=True)
        self.assertEqual(result.returncode, code, result.stderr)
        self.assertNotIn(b'Traceback', result.stderr)
        if code == 2:
            self.assertIn(b'[BLOCKED]', result.stderr)
        if not result.stdout:
            return None
        report = json.loads(result.stdout)
        self.assertEqual(report['decision'], 'hold')
        self.assertEqual(report['manifest_sha256'], digest(data))
        self.assertEqual(len(report['providers']), 6)
        return report

    def test_consistent(self):
        report = self.invoke(0)
        self.assertEqual(report['gaps'], {})
        self.assertEqual(report['providers']['osv']['snapshot'], self.snapshot)
        self.assertEqual(report, self.invoke(0))
        self.providers['osv'].update(previous_published=90,
                                     previous_sha256=self.providers['osv']['sha256'])
        self.assertEqual(self.invoke(0)['gaps'], {})

    def test_watermarks(self):
        for changes, gap in [(dict(max_age=10, retrieved=100), 'stale'),
                             (dict(retrieved=101), 'time-order'),
                             (dict(retrieved=89), 'time-order'),
                             (dict(previous_published=91), 'rollback'),
                             (dict(previous_published=90), 'conflicting-watermark')]:
            self.write()
            self.providers['osv'].update(changes)
            self.assertIn(gap, self.invoke()['gaps']['osv'])

    def test_gaps(self):
        for key, value, gap in [('expires', 100, 'expired'), ('published', 101, 'time-order'),
                                ('complete', False, 'incomplete'), ('coverage', ['go'], 'missing-scope'),
                                ('provider', 'go', 'provider-mismatch'), ('complete', 1, 'invalid'),
                                ('coverage', ['git', 'git'], 'invalid'), ('notices', [], 'invalid')]:
            old = self.snapshot[key]
            self.snapshot[key] = value
            self.write()
            self.assertIn(gap, self.invoke()['gaps']['osv'])
            self.snapshot[key] = old

    def test_withdrawal_conflict(self):
        self.snapshot['notices'] = {'notice-1': 'withdrawn'}
        self.write()
        result = self.invoke()
        self.assertIn('withdrawal', result['gaps']['osv'])
        for name in self.providers:
            self.assertIn('conflicting-status', result['gaps'][name])
        self.assertEqual(result['providers']['osv']['snapshot']['notices'],
                         {'notice-1': 'withdrawn'})

    def test_missing_changed_linked_and_malformed(self):
        self.feed.rename(self.base / 'other')
        self.assertIn('missing', self.invoke()['gaps']['osv'])
        self.feed.symlink_to(self.base / 'other')
        self.assertIn('unreadable', self.invoke()['gaps']['osv'])
        self.feed.unlink()
        for data in [b'{}', b'{"a":1,"a":2}', b'x'*65537]:
            self.feed.write_bytes(data)
            self.assertIn('invalid', self.invoke()['gaps']['osv'])
            self.providers['osv']['sha256'] = digest(data)
            self.assertIn('invalid', self.invoke()['gaps']['osv'])

    def test_command(self):
        for args, expected in [(['--help'], 0), (['--version'], 0), (['--sync'], 64)]:
            result = subprocess.run([sys.executable, '-B', str(ROOT / 'tools/advisory_snapshots.py'),
                                     *args], capture_output=True, timeout=10)
            self.assertEqual(result.returncode, expected)
            self.assertEqual(bool(result.stdout), expected == 0)
            self.assertEqual(bool(result.stderr), expected != 0)

    def test_bad_manifest(self):
        self.assertIsNone(self.invoke(bad_pin=True))
        self.providers['go']['max_age'] = True
        self.assertIsNone(self.invoke())
        self.providers.pop('go')
        self.assertIsNone(self.invoke())


if __name__ == '__main__':
    unittest.main()
