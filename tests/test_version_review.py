# SPDX-License-Identifier: BSD-2-Clause
"""Two synthetic release choices. No actual catalog or package actions."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


def sha(data):
    return hashlib.sha256(data).hexdigest()


class VersionTests(unittest.TestCase):
    def write(self, name, row):
        data = json.dumps(row).encode()
        (self.root / name).write_bytes(data)
        return sha(data)

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        sources = {}
        for name in ('osv', 'upstream', 'malicious', 'distribution', 'go', 'rustsec'):
            data = dict(provider=name, published=90, expires=110, complete=True,
                        coverage=['go', 'rust', 'native', 'git'], notices={'example': 'active'})
            sources[name] = dict(sha256=self.write(name + '.json', data), previous_published=70,
                                 previous_sha256='0'*64, retrieved=96, max_age=20)
        manifest = self.write('manifest.json', dict(schema='origins-feed-set-fixture-v1',
                                                    providers=sources))
        self.review = dict(schema='origins-coverage-fixture-v1', manifest_sha256=manifest,
                           aliases={}, inputs={}, observations={}, exclusions={})
        for key, name, version in [('old', 'tool', '2.9'), ('new', 'tool', '2.10'),
                                   ('lib', 'library', '1.0')]:
            self.review['inputs'][key] = dict(name='fixture-' + name, version=version,
                    ecosystem='native', consumers=['client'], scope='default', sha256=sha(key.encode()))
            self.review['observations'][key] = {'example': 'outside'}
        self.old = dict(input='old', branch='stable-2', authority='owner', sequence=9,
                        observed_sha256=sha(b'old'), first_seen=10, supported_until=200,
                        stable=True, vanilla=True, provenance=True, closure_reviewed=True,
                        dependencies=[])
        self.new = dict(self.old, input='new', sequence=10, first_seen=80,
                        observed_sha256=sha(b'new'), dependencies=['lib'])
        self.versions = dict(schema='origins-versions-fixture-v1', authority='owner',
                             urgent=False, wait_seconds=20, pinned=self.old, candidate=self.new)

    def check(self, outcome):
        self.versions['review_sha256'] = self.write('review.json', self.review)
        pin = self.write('versions.json', self.versions)
        r = subprocess.run([sys.executable, '-B', 'tools/version_review.py',
                            str(self.root), pin, '100'], cwd=ROOT, capture_output=True, timeout=10)
        self.assertEqual(r.returncode, 2 if outcome in ('hold', 'invalid') else 0, r.stderr)
        self.assertNotIn(b'Traceback', r.stderr)
        if outcome == 'invalid':
            self.assertEqual(r.stdout, b'')
            return
        report = json.loads(r.stdout)
        self.assertEqual(report['recommendation'], outcome)
        self.assertEqual(report['decision'], 'hold')
        self.assertEqual(report['versions_sha256'], pin)
        return report

    def test_supported_line_and_dependencies(self):
        self.assertEqual(self.check('propose')['added'], ['lib'])
        self.new['branch'] = 'stable-3'
        self.assertIn('different-branch', self.check('retain')['reasons']['candidate'])
        self.old['supported_until'] = 100
        self.check('hold')

    def test_integrity_and_freshness(self):
        for key, value in [('authority', 'changed'), ('provenance', False),
                           ('observed_sha256', '0'*64), ('first_seen', 101),
                           ('closure_reviewed', False), ('sequence', 9)]:
            with self.subTest(key=key):
                old, self.new[key] = self.new[key], value
                self.check('hold')
                self.new[key] = old
        (self.root / 'osv.json').unlink()
        self.check('hold')

    def test_urgency_is_only_priority(self):
        self.versions['urgent'] = True
        self.review['observations']['old']['example'] = 'affected'
        self.assertEqual(self.check('propose')['priority'], 'urgent')
        self.new['first_seen'] = 81
        self.check('hold')
        self.new['first_seen'] = 80
        self.review['observations']['lib']['example'] = 'affected'
        self.check('hold')
        self.review['observations']['old']['example'] = 'outside'
        self.check('retain')

    def test_replacement_and_downgrade(self):
        self.new['sequence'] = 8
        self.check('retain')
        self.new.update(input='old', sequence=9)
        self.review['inputs'].pop('new')
        self.review['observations'].pop('new')
        self.check('hold')

    def test_no_implicit_evidence(self):
        self.new['dependencies'] = []
        self.check('hold')
        self.new['dependencies'] = ['absent']
        self.check('hold')
        self.new['dependencies'] = ['lib', 'lib']
        self.check('invalid')
        self.new['dependencies'] = ['lib']
        self.versions['wait_seconds'] = True
        self.check('invalid')

    def test_subject_and_dependency_scope(self):
        self.old['dependencies'] = ['new']
        self.check('hold')
        self.old['dependencies'] = ['lib']
        self.new['dependencies'] = []
        self.assertEqual(self.check('propose')['removed'], ['lib'])
        self.review['inputs']['new']['scope'] = 'other'
        self.check('hold')

    def test_vanilla_and_unchanged_selection(self):
        for key in ('stable', 'vanilla'):
            self.new[key] = False
            self.check('retain')
            self.new[key] = True
        self.new['supported_until'] = 100
        self.check('retain')
        self.old['dependencies'] = ['lib']
        self.versions['candidate'] = self.old.copy()
        self.review['inputs'].pop('new')
        self.review['observations'].pop('new')
        self.check('retain')
        self.old['sequence'] += 1
        self.check('hold')

    def test_commands(self):
        for option, code in [('--version', 0), ('--help', 0), ('--install', 64)]:
            r = subprocess.run([sys.executable, '-B', 'tools/version_review.py', option],
                               cwd=ROOT, capture_output=True, timeout=10)
            self.assertEqual(r.returncode, code)
            self.assertEqual(bool(r.stdout), code == 0)
            self.assertEqual(bool(r.stderr), code != 0)


if __name__ == '__main__':
    unittest.main()
