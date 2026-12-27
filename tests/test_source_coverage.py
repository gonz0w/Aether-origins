# SPDX-License-Identifier: BSD-2-Clause
"""Private source graph and fictional review cases. No external data."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


def run(*args):
    return subprocess.run([sys.executable, '-B', 'tools/source_coverage.py', *args],
                          cwd=ROOT, capture_output=True, timeout=10)


def digest(data):
    return hashlib.sha256(data).hexdigest()


class CoverageTests(unittest.TestCase):
    def test_catalog(self):
        result = run()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, run().stdout)
        report = json.loads(result.stdout)
        self.assertEqual(report['decision'], 'hold')
        self.assertEqual(report['advisories'], 'not-run')
        self.assertEqual(len(report['sources']), 172)
        self.assertEqual(len(report['archives']), 170)
        for key in ('base/llvm-project/23.1.8', 'base/rustc-src/1.100.1',
                    'base/bash/5.3', 'base/coreutils/9.12',
                    'base/rust-bootstrap-src/1.99.0', 'base/go-bootstrap-src/1.26.12',
                    'base/python-build/1.6.1', 'base/python-installer/1.1.0',
                    'base/python-setuptools/84.2.1', 'base/python-packaging/26.4',
                    'base/python-pyproject-hooks/1.3.3', 'base/python-flit-core/4.2.0'):
            self.assertEqual(report['sources'][key]['coverage'], 'unknown')
            self.assertNotIn(key, report['consumers'].values())
            self.assertEqual(report['sources'][key]['role'], 'build-tool')
            self.assertEqual(report['sources'][key]['vendored'], 'unknown')
        for key in ('base/mpdecimal/4.0.1', 'base/libgit2/1.9.8', 'base/libssh2/1.11.1',
                    'base/jsoncpp/1.9.8', 'base/rhash/1.4.7'):
            row = report['sources'][key]
            self.assertEqual(row['role'], 'build-library')
            self.assertEqual(row['coverage'], 'unknown')
            self.assertEqual(row['vendored'], 'unknown')
            self.assertEqual(row['verification_result'], 'defer')
            self.assertNotIn(key, report['consumers'].values())
        admin = {key for key, row in report['sources'].items()
                 if row['role'] == 'administration-input'}
        self.assertEqual(admin, {
            'base/gdbm/1.26', 'base/gnutls/3.8.14',
            'base/hwdata/0.414', 'base/libcbor/0.15.2',
            'base/libfido2/1.17.0', 'base/libgcrypt/1.12.5',
            'base/libgpg-error/1.62', 'base/librelp/1.15.0',
            'base/libtasn1/4.21.0', 'base/libzip/1.12.1',
            'base/nettle/4.0', 'base/tzcode/2026f',
            'base/tzdata/2026f', 'base/openzfs/2.4.4',
            'base/dhcpcd/10.5.3', 'base/wpa_supplicant/2.12.2',
            'base/iperf3/3.22.2', 'base/ldns/1.9.2',
            'base/ngtcp2/1.27.0', 'base/p11-kit/0.26.6',
        })
        for key in admin:
            row = report['sources'][key]
            self.assertEqual(row['coverage'], 'unknown')
            self.assertEqual(row['vendored'], 'unknown')
            self.assertEqual(row['verification_result'], 'defer')
            self.assertNotIn(key, report['consumers'].values())
        grouped = [ids for ids in report['archives'].values() if len(ids) > 1]
        self.assertEqual(grouped, [['base/toybox/0.8.14', 'base/toybox-dev/0.8.14',
                                    'base/wc/0.8.14']])
        self.assertEqual(len(report['crates']), 1680)
        self.assertEqual(len(report['modules']), 329)
        self.assertEqual(len(report['checksum_history']), 233)
        self.assertEqual(len(report['grammars']), 243)
        self.assertEqual(sum(len(r['selected']) for r in report['grammars']), 245)
        self.assertEqual(sum(len(r['grammars']) for r in report['grammars']), 247)
        self.assertEqual(sum(len(r['locks']) for r in report['crates']), 2899)
        self.assertEqual(sum(len(r['required_by']) for r in report['modules']), 344)
        self.assertEqual(sum(len(r['checksums_in']) for r in report['checksum_history']), 279)
        self.assertEqual(report['consumers']['rust-bootstrap'], 'base/rust/1.100.1')
        self.assertEqual(len(report['toolchains']['go']['possible_users']), 6)
        fork = report['embedded']['src/llvm-project']
        self.assertEqual(fork['state'], 'recorded')
        self.assertEqual(fork['users'], ['base/rust/1.100.1'])
        self.assertEqual(fork['revision'], '0a5579eb649d3634a9c30ac873300cc2944fa070')
        self.assertEqual(fork['record'], 'base/rust-llvm/' + fork['revision'])
        source = report['sources'][fork['record']]
        self.assertEqual(source['role'], 'build-tool')
        self.assertEqual(source['source_uri'],
                         'https://codeload.github.com/rust-lang/llvm-project/tar.gz/' + fork['revision'])
        self.assertEqual(source['source_hash'],
                         '7091936a040073d4ac7d9a150f558c1e488eadd8ae3565b654fed3b7be17a576')
        self.assertEqual(report['sources']['base/dash/0.5.13.5']['vendored'], 'unknown')
        self.assertEqual(report['sources']['base/make/4.4.1']['role'], 'build-tool')
        req, = [r for r in report['modules'] if r['module'] == 'github.com/rivo/uniseg']
        self.assertEqual(req['version'], 'v0.4.7')
        self.assertEqual(req['users'], ['base/duf/0.9.1', 'base/fzf/0.74.3', 'base/rclone/1.76.1'])
        self.assertTrue(any(r['module'] == req['module'] and r['version'] == 'v0.2.0'
                            and 'users' not in r for r in report['checksum_history']))

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.providers = {}
        for name in ('osv', 'upstream', 'malicious', 'distribution', 'go', 'rustsec'):
            notices = {'notice-a': 'active'} if name == 'osv' else {}
            if name == 'upstream':
                notices = {'alias-a': 'active'}
            self.feed(name, notices)
        self.review = dict(schema='origins-coverage-fixture-v1', aliases={'alias-a': 'notice-a'},
                           inputs={}, observations={}, exclusions={})
        for key, version, outcome in [('before', '1.9', 'outside'), ('start', '2.0', 'affected'),
                                      ('end', '2.1', 'outside')]:
            self.review['inputs'][key] = dict(name='fixture-tool', ecosystem='native',
                version=version, sha256=digest(version.encode()), scope='default',
                consumers=['client-a', 'client-b'])
            self.review['observations'][key] = {'notice-a': outcome}

    def write(self, filename, row):
        data = json.dumps(row).encode()
        (self.root / filename).write_bytes(data)
        return digest(data)

    def feed(self, name, notices):
        row = dict(provider=name, published=90, expires=120, complete=True,
                   coverage=['native', 'rust', 'go', 'git'], notices=notices)
        self.providers[name] = dict(sha256=self.write(name + '.json', row), retrieved=95,
                                    previous_published=80, previous_sha256='0'*64, max_age=20)

    def check(self, code=0, pin=None):
        self.review['manifest_sha256'] = self.write('manifest.json', dict(
            schema='origins-feed-set-fixture-v1', providers=self.providers))
        current = self.write('review.json', self.review)
        result = run('fixture', str(self.root), pin or current, '100')
        self.assertEqual(result.returncode, code, result.stderr)
        self.assertNotIn(b'Traceback', result.stderr)
        if code == 2:
            self.assertIn(b'[BLOCKED]', result.stderr)
        if not result.stdout:
            return None
        report = json.loads(result.stdout)
        self.assertEqual(report['decision'], 'hold')
        self.assertEqual(report['review_sha256'], current)
        return report

    def test_review_boundaries_and_aliases(self):
        r = self.check()
        self.assertEqual(len(r['notices']['notice-a']), 2)
        self.assertEqual(r['status'], dict(before='no-known-match', start='affected',
                                           end='no-known-match'))
        self.assertEqual(r['affected_users']['notice-a'], ['client-a', 'client-b'])
        self.assertEqual(r['feeds']['as_of'], 100)
        self.assertEqual(r['review'], self.review)

    def test_missing_identity_and_decisions(self):
        self.review['inputs']['before'].update(ecosystem='git', version='unknown')
        self.review['observations']['end'] = {}
        self.review['observations']['absent'] = {'orphan': 'outside'}
        r = self.check(2)
        self.assertEqual(r['status']['before'], 'unresolved')
        self.assertEqual(r['status']['end'], 'unresolved')
        self.assertIn('absent', r['gaps']['orphan-inputs'])
        self.assertIn('orphan', r['gaps']['orphan-notices'])
        self.assertEqual(r['status']['start'], 'affected')

    def test_conflicts_and_missing_feed(self):
        self.feed('upstream', {'alias-a': 'withdrawn'})
        r = self.check(2)
        self.assertIn('notice-a', r['gaps']['conflicts'])
        self.assertEqual(r['status']['end'], 'unresolved')
        self.assertEqual(r['status']['start'], 'affected')
        self.feed('upstream', {'alias-a': 'active'})
        self.providers['rustsec']['max_age'] = 10
        self.assertEqual(self.check(2)['status']['before'], 'unresolved')
        (self.root / 'go.json').unlink()
        self.assertIn('go', self.check(2)['feeds']['gaps'])

    def test_exclusion(self):
        evidence = self.root / 'review-a.txt'
        evidence.write_bytes(b'fictional witness')
        row = dict(input='start', notice='notice-a', scope='default',
                   sha256=self.review['inputs']['start']['sha256'], reviewer='fixture-reviewer',
                   expires=101, evidence_sha256=digest(evidence.read_bytes()),
                   subject_sha256=digest((json.dumps(self.review['inputs']['start'], sort_keys=True,
                                                      separators=(',', ':')) + '\n').encode()))
        self.review['exclusions']['review-a'] = row
        self.assertEqual(self.check()['status']['start'], 'supported-exclusion')
        for key, value in [('scope', 'lean'), ('expires', 100), ('sha256', '0'*64)]:
            old, row[key] = row[key], value
            self.assertEqual(self.check(2)['status']['start'], 'affected')
            row[key] = old
        evidence.write_bytes(b'drift')
        self.assertEqual(self.check(2)['status']['start'], 'affected')
        evidence.write_bytes(b'fictional witness')
        self.feed('malicious', {'alias-a': 'active'})
        self.assertEqual(self.check(2)['status']['start'], 'affected')

    def test_rejected_inputs(self):
        self.assertIsNone(self.check(2, pin='0'*64))
        self.review['aliases']['notice-a'] = 'alias-a'
        self.assertIsNone(self.check(2))
        self.review['aliases'] = {}
        self.review['inputs']['start']['version'] = '2.0'
        self.review['inputs']['start']['ecosystem'] = 'git'
        self.assertIsNone(self.check(2))

    def test_identity_collision_and_missing_row(self):
        original = self.review['inputs']['start']
        self.review['inputs']['duplicate'] = dict(original)
        self.review['observations']['duplicate'] = {'notice-a': 'outside'}
        self.assertIsNone(self.check(2))
        self.review['inputs']['duplicate']['scope'] = 'minimal'
        self.review['observations'].pop('duplicate')
        report = self.check(2)
        self.assertEqual(report['status']['duplicate'], 'unresolved')
        self.assertIn('duplicate', report['gaps']['missing-row'])

    def test_explicit_git_and_multiple_affected_inputs(self):
        self.review['inputs']['end'].update(ecosystem='git', version='a' * 40,
                                             consumers=['client-b', 'client-c'])
        self.review['observations']['end'] = {'notice-a': 'affected'}
        self.review['inputs']['before'].update(ecosystem='rust', version='0.5.0')
        self.review['observations']['before'] = {'notice-a': 'unknown'}
        report = self.check(2)
        self.assertEqual(report['status']['before'], 'unresolved')
        self.assertEqual(report['affected_users']['notice-a'], ['client-a', 'client-b', 'client-c'])

    def test_exclusion_scope_cannot_be_reused(self):
        evidence = self.root / 'review-a.txt'
        evidence.write_bytes(b'only variant one')
        source = self.review['inputs']['start']
        self.review['exclusions']['review-a'] = dict(
            input='start', notice='notice-a', scope=source['scope'], sha256=source['sha256'],
            reviewer='fixture-reviewer', expires=101, evidence_sha256=digest(evidence.read_bytes()),
            subject_sha256=digest((json.dumps(source, sort_keys=True, separators=(',', ':'))
                                   + '\n').encode()))
        self.assertEqual(self.check()['status']['start'], 'supported-exclusion')
        source['consumers'].append('client-new')
        self.assertEqual(self.check(2)['status']['start'], 'affected')

    def test_commands(self):
        for option, code in [('--help', 0), ('--version', 0), ('--apply', 64)]:
            r = run(option)
            self.assertEqual(r.returncode, code)
            self.assertEqual(bool(r.stderr), code != 0)
            self.assertEqual(bool(r.stdout), code == 0)


if __name__ == '__main__':
    unittest.main()
