# SPDX-License-Identifier: BSD-2-Clause
"""In-memory discussion examples. Never accept an external decision."""
from copy import deepcopy
import json
import sys
import unittest

import test_version_review as examples

sys.path.insert(0, str(examples.ROOT / 'tools'))
from advisory_snapshots import timestamp
from package_choices import identity, read
from source_coverage import digest
from source_store import StoreError
from version_review import compare


def rehearse(directory, record, pin, current, state, now):
    """Only the fixed synthetic example below. No admission or state changes."""
    hold = dict(matches=False, decision='hold')
    issued = record['issued']
    if (identity(record) != pin or identity(current) != identity(record['selection'])
            or record['disposition'] != 'reviewed' or not record['reason'].strip()
            or record['reviewer'] != state['reviewer']
            or not digest(state['previous']) or record['previous'] != state['previous']
            or not timestamp(state['generation']) or not timestamp(record['generation'])
            or record['generation'] != state['generation'] + 1
            or not all(map(timestamp, (issued, now, record['expires'])))
            or not issued <= now < record['expires']):
        return hold

    objects = current['objects']
    if (current['repository'] != 'fixture-origin' or current['package'] != 'base/fixture-tool'
            or current['replace'] is not False or current['provider'] != 'original'
            or current['overlay'] != 'none' or current['patches'] != []
            or current['choices'].keys() != {'profile', 'docs', 'cflags'}
            or objects.keys() != {'release', 'record', 'mapping', 'sdk', 'target', 'recipe',
                                  'helpers', 'closure', 'license', 'provenance', 'policy'}
            or objects['policy'] != state['policy'] or objects['mapping'] != state['mapping']):
        return hold
    try:
        for key, expected in objects.items():
            read(directory + '/' + key + '.json', 4096, expected)
        for when in (issued, now):
            comparison = compare(directory, current['versions'], when)
            candidate = comparison['versions']['candidate']['input']
            source = comparison['coverage']['review']['inputs'][candidate]
            if (comparison['recommendation'] != 'propose' or source['ecosystem'] != 'native'
                    or source['name'] != 'fixture-tool'
                    or source['scope'] != current['choices']['profile']):
                return hold
    except (ValueError, OSError, StoreError, RecursionError):
        return hold
    return dict(matches=True, decision='hold')


def consumer_example(root):
    """Produce one fixed OC-H3 example, with a separate local policy."""
    objects = root / 'objects'
    objects.mkdir(mode=0o700)
    pins = {}

    def put(value, label=None):
        data = value if isinstance(value, bytes) else (
            json.dumps(value, sort_keys=True, separators=(',', ':')) + '\n').encode('ascii')
        pin = examples.sha(data)
        (objects / pin).write_bytes(data)
        if label:
            (root / (label + '.json')).write_bytes(data)
            pins[label] = pin
        return dict(sha256=pin, size=len(data))

    purpose = 'synthetic-host-fixture'
    target = dict(build='fixture', host='fixture', target='fixture')
    profile = put(dict(schema='pkg-origins-review-profile-v1', name='fixture',
                       purpose=purpose, **target), 'target')
    sdk = put(dict(schema='pkg-origins-review-sdk-v1', purpose=purpose, profile=profile,
                   inputs=[dict(name='compiler', object=put(b'fixture compiler'))]), 'sdk')
    evidence = put(dict(schema='pkg-origins-review-evidence-v1', kind='synthetic',
                        objects=[put(b'fixture observation', 'provenance')]))
    recipe = put(b'fixture recipe', 'recipe')
    license_text = put(b'fixture license', 'license')

    def record(package, version, raw, dependencies, options, label):
        inputs = [dict(kind=kind, path=name, object=ref, origin='fixture:' + kind,
                       upstream_revision='') for kind, name, ref in
                  [('recipe', 'package.mk', recipe), ('source', 'source.tar', put(raw))]]
        return put(dict(schema='origins-source-v1', package=package, version=version,
                        revision=1, required_features=[], inputs=inputs, recipe='package.mk',
                        helpers=[], patches=[], dependencies=dependencies, options=options,
                        licenses=[dict(expression='BSD-2-Clause', text=license_text)],
                        sdk=sdk, evidence=[evidence], **target), label)

    library, tool = 'base/fixture-library', 'base/fixture-tool'
    leaf = record(library, '1.0', b'lib', [], [], 'closure')
    app = record(tool, '2.10', b'new', [dict(package=library, role='target', record=leaf)],
                 [dict(name='cflags', value='-O2'), dict(name='docs', value='yes'),
                  dict(name='profile', value='default')], 'record')
    release = put(dict(schema='pkg-origins-review-release-v1', profile=profile,
                       repository=examples.sha(b'fixture-origin'),
                       packages=[dict(package=library, record=leaf),
                                 dict(package=tool, record=app)]), 'release')
    # Local selection and policy never enter the release or its object store.
    selection = dict(schema='pkg-origins-review-selection-v1', roots=[tool], release=release,
                     mapping=[dict(package=library, local_name='fixture-library'),
                              dict(package=tool, local_name='fixture-tool')])
    for key, value in [('mapping', selection), ('policy', dict(fixture='policy')), ('helpers', [])]:
        (root / (key + '.json')).write_bytes(
            (json.dumps(value, sort_keys=True, separators=(',', ':')) + '\n').encode('ascii'))
        pins[key] = identity(value)
    return pins


class DecisionTests(unittest.TestCase):
    def setUp(self):
        case = examples.VersionTests()
        self.addCleanup(case.doCleanups)
        case.setUp()
        self.case = case
        self.root = case.root
        objects = consumer_example(self.root)
        self.current = dict(package='base/fixture-tool', repository='fixture-origin',
                            provider='original', versions=self.snapshot(), objects=objects,
                            choices=dict(profile='default', docs=True, cflags=['-O2']),
                            overlay='none', patches=[], replace=False)
        self.state = dict(previous=examples.sha(b'last'), generation=4, reviewer='fixture-human',
                          policy=objects['policy'], mapping=objects['mapping'])
        self.record = dict(selection=deepcopy(self.current), reviewer='fixture-human',
                           generation=5, previous=self.state['previous'], disposition='reviewed',
                           reason='fixture maintenance', issued=100, expires=108)
        self.pin = identity(self.record)

    def snapshot(self):
        self.case.versions['review_sha256'] = self.case.write('review.json', self.case.review)
        return self.case.write('versions.json', self.case.versions)

    def check(self, expected=False, now=101):
        result = rehearse(str(self.root), self.record, self.pin, self.current, self.state, now)
        self.assertEqual(result, dict(matches=expected, decision='hold'))

    def test_exact_match_and_expiry(self):
        self.check(True, 100)
        self.check(True, 107)
        self.check(now=108)
        self.check(now=99)

    def test_consumer_selection(self):
        selection = json.loads((self.root / 'mapping.json').read_bytes())
        self.assertEqual(selection['schema'], 'pkg-origins-review-selection-v1')
        self.assertEqual(selection['roots'], ['base/fixture-tool'])
        self.assertEqual(selection['mapping'], [
            dict(package='base/fixture-library', local_name='fixture-library'),
            dict(package='base/fixture-tool', local_name='fixture-tool')])
        objects = self.current['objects']
        # Exact bytes checked by the public OC-H3 consumer. Review drift before repinning.
        self.assertEqual(objects['mapping'],
                         '7295be17dc8c57e99a3a57cf9f9e5075fdd4bdc7fdd5d4c0bc8dbf649aa13857')
        self.assertEqual(selection['release']['sha256'], objects['release'])
        release = json.loads((self.root / 'release.json').read_bytes())
        self.assertEqual([entry['record']['sha256'] for entry in release['packages']],
                         [objects['closure'], objects['record']])
        record = json.loads((self.root / 'record.json').read_bytes())
        self.assertEqual(record['package'], self.current['package'])
        self.assertEqual(record['dependencies'][0]['record']['sha256'], objects['closure'])
        library = json.loads((self.root / 'closure.json').read_bytes())
        for name, source in [('new', record), ('lib', library)]:
            reviewed = self.case.review['inputs'][name]
            self.assertEqual(source['version'], reviewed['version'])
            self.assertEqual(source['inputs'][1]['object']['sha256'], reviewed['sha256'])
        choices = self.current['choices']
        self.assertEqual({row['name']: row['value'] for row in record['options']},
                         dict(cflags=' '.join(choices['cflags']), profile=choices['profile'],
                              docs='yes' if choices['docs'] else 'no'))
        self.assertEqual(record['inputs'][1]['object']['sha256'], self.case.new['observed_sha256'])
        self.check(True)
        selection['mapping'][1]['local_name'] = 'other-provider'
        self.current['objects']['mapping'] = self.case.write('mapping.json', selection)
        self.record['selection'] = deepcopy(self.current)
        self.pin = identity(self.record)
        self.check()

    def test_changed_selection(self):
        for key in self.current['objects']:
            with self.subTest(key=key):
                path = self.root / (key + '.json')
                original = path.read_bytes()
                self.current['objects'][key] = self.case.write(key + '.json', {'new': key})
                self.check()
                path.write_bytes(original)
                self.current['objects'][key] = examples.sha(original)
        for key, value in [('docs', False), ('profile', 'lean'), ('cflags', ['-Os'])]:
            self.current['choices'][key] = value
            self.check()
            self.current = deepcopy(self.record['selection'])
        self.case.review['inputs']['lib']['sha256'] = examples.sha(b'other')
        self.current['versions'] = self.snapshot()
        self.check()
        self.case.review['inputs']['new']['sha256'] = examples.sha(b'replacement')
        self.current['versions'] = self.snapshot()
        self.check()

    def test_missing_or_stale_evidence(self):
        self.record['expires'] = 120
        self.pin = identity(self.record)
        self.check(now=110)
        self.record['issued'] = 99
        self.pin = identity(self.record)
        self.check()
        self.record['issued'] = 100
        self.pin = identity(self.record)
        for name in ['recipe', 'closure', 'osv', 'manifest', 'review', 'versions']:
            path = self.root / (name + '.json')
            data = path.read_bytes()
            path.unlink()
            self.check()
            path.write_bytes(data)

    def test_replay_and_mutation(self):
        for key, value in [('reason', 'changed'), ('reviewer', 'someone-else'),
                           ('expires', 109), ('disposition', 'rejected')]:
            record = self.record.copy()
            self.record[key] = value
            self.check()
            self.record = record
        for key, value in [('generation', 5), ('generation', 3), ('previous', '0'*64),
                           ('reviewer', 'other'), ('policy', '0'*64), ('mapping', '0'*64)]:
            state = self.state.copy()
            self.state[key] = value
            self.check()
            self.state = state

    def test_exclusion_expires(self):
        manifest = json.loads((self.root / 'manifest.json').read_bytes())
        feed = json.loads((self.root / 'malicious.json').read_bytes())
        feed['notices'] = {}
        manifest['providers']['malicious']['sha256'] = self.case.write('malicious.json', feed)
        review = self.case.review
        review['manifest_sha256'] = self.case.write('manifest.json', manifest)
        witness = self.root / 'witness.txt'
        witness.write_bytes(b'fictional reason')
        source = review['inputs']['lib']
        review['observations']['lib']['example'] = 'affected'
        review['exclusions']['witness'] = dict(input='lib', notice='example', scope='default',
                sha256=source['sha256'], reviewer='fixture-reviewer', expires=103,
                evidence_sha256=examples.sha(witness.read_bytes()), subject_sha256=identity(source))
        self.current['versions'] = self.snapshot()
        self.check()
        self.record['selection'] = deepcopy(self.current)
        self.pin = identity(self.record)
        self.check(True)
        self.check(now=103)
        witness.write_bytes(b'changed')
        self.check()

    def test_incomplete_record(self):
        for change in [dict(reason=' '), dict(disposition='rejected'), dict(generation=5.0)]:
            original = self.record.copy()
            self.record.update(change)
            self.pin = identity(self.record)
            self.check()
            self.record = original
        del self.current['choices']['cflags']
        self.record['selection'] = deepcopy(self.current)
        self.pin = identity(self.record)
        self.check()
        self.current['choices']['cflags'] = ['-O2']
        del self.current['objects']['recipe']
        self.record['selection'] = deepcopy(self.current)
        self.pin = identity(self.record)
        self.check()

    def test_derived_selection(self):
        patches = [examples.sha(b'first'), examples.sha(b'second')]
        original = deepcopy(self.current)
        for changes in [dict(overlay='local', patches=patches), dict(patches=patches),
                        dict(replace=True), dict(provider='other'), dict(repository='other'),
                        dict(package='other/fixture-tool')]:
            self.current.update(changes)
            self.record['selection'] = deepcopy(self.current)
            self.pin = identity(self.record)
            self.check()
            self.current = deepcopy(original)
        self.assertNotEqual(identity(dict(self.current, patches=patches)),
                            identity(dict(self.current, patches=patches[::-1])))


if __name__ == '__main__':
    unittest.main()
