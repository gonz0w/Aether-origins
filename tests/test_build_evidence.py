# SPDX-License-Identifier: BSD-2-Clause
"""Rehearse one offline pair with inert source and output files."""
from copy import deepcopy
import unittest

import test_decision_draft as prior
from package_choices import identity
from build_evidence import compare_runs, plan


class BatchTests(unittest.TestCase):
    def setUp(self):
        self.case = prior.DecisionTests()
        self.addCleanup(self.case.doCleanups)
        self.case.setUp()
        self.expected = plan(self.case, 101)
        self.plan_pin = identity(self.expected)
        self.runs = []
        for worker in ('alpha', 'bravo'):
            root = self.case.root / worker
            root.mkdir(mode=0o700)
            staged = self.case.root / (worker + '-inputs')
            staged.mkdir(mode=0o700)
            for pin in self.expected['inputs']:
                (staged / pin).write_bytes((self.case.root / 'objects' / pin).read_bytes())
            outputs = {}
            for name in ('fixture-tool', 'manual'):
                data = ('inert ' + name).encode()
                (root / name).write_bytes(data)
                outputs[name] = dict(size=len(data), sha256=prior.examples.sha(data))
            self.runs.append(dict(worker=worker, plan=self.plan_pin,
                                  observed=deepcopy(self.expected), outputs=outputs,
                                  isolated=True, network=False, fetches=[], credentials=False,
                                  elevated=False, shared_cache=False, exit_code=0))
        self.pins = list(map(identity, self.runs))

    def check(self, match=False, now=102, repin=False):
        pins = list(map(identity, self.runs)) if repin else self.pins
        original = deepcopy(self.runs)
        result = compare_runs(self.case, now, self.plan_pin, self.runs, pins)
        self.assertEqual(self.runs, original)
        self.assertEqual(result['decision'], 'hold')
        self.assertEqual(result['matches'], match, result['gaps'])
        self.assertEqual(bool(result['gaps']), not match)
        return result

    def test_matching_inert_outputs(self):
        report = self.check(True)
        self.assertEqual(report['differences'], {})
        self.assertEqual(report['receipts'], self.runs)
        sbom = report['plan']['sbom']
        self.assertEqual([item['name'] for item in sbom],
                         ['base/fixture-tool', 'base/fixture-library', 'compiler'])
        self.assertEqual([item['role'] for item in sbom], ['root', 'target', 'build'])
        self.assertEqual([item['sha256'] for item in sbom],
                         [prior.examples.sha(data) for data in (b'new', b'lib', b'fixture compiler')])
        self.assertEqual(self.expected['choices'], dict(profile='default', docs=True, cflags=['-O2']))
        self.assertEqual(self.expected['patches'], [])
        self.assertEqual(len(self.expected['inputs']), 12)

    def test_network_isolation_and_exit(self):
        for key, value in [('isolated', False), ('isolated', 1), ('network', None),
                           ('network', True), ('fetches', ['mirror']), ('credentials', True),
                           ('elevated', True), ('shared_cache', True),
                           ('exit_code', False), ('exit_code', 1)]:
            with self.subTest(key=key):
                row = self.runs[1]
                old, row[key] = row[key], value
                self.check(repin=True)
                row[key] = old
        del self.runs[1]['network']
        self.check(repin=True)

    def test_two_distinct_receipts(self):
        self.runs[1]['worker'] = self.runs[0]['worker']
        self.check(repin=True)
        self.runs.pop()
        self.check(repin=True)

    def test_observations_do_not_define_the_plan(self):
        for key, value in [('inputs', []), ('sbom', []), ('choices', {}),
                           ('patches', ['local']), ('review', '0'*64), ('target', '0'*64)]:
            with self.subTest(key=key):
                for row in self.runs:
                    row['observed'][key] = value
                self.check(repin=True)
                for row in self.runs:
                    row['observed'] = deepcopy(self.expected)
        self.runs[0]['observed']['sbom'][-1]['sha256'] = '0'*64
        self.check(repin=True)
        self.runs[0]['observed'] = deepcopy(self.expected)
        self.runs[1]['observed']['inputs'].append('0'*64)
        self.check(repin=True)

    def test_expired_review_and_missing_leaf(self):
        self.check(now=108)
        (self.case.root / 'objects' / prior.examples.sha(b'lib')).unlink()
        self.check()

    def test_receipt_or_plan_substitution(self):
        self.pins.reverse()
        self.check()
        self.pins.reverse()
        self.plan_pin = '0'*64
        self.check()

    def test_output_difference_preserves_both_identities(self):
        data = b'inert fixture-Tool'
        (self.case.root / 'bravo' / 'fixture-tool').write_bytes(data)
        self.check()
        self.runs[1]['outputs']['fixture-tool'] = dict(size=len(data), sha256=prior.examples.sha(data))
        diff = self.check(repin=True)['differences']
        self.assertEqual(diff, {'fixture-tool': [r['outputs']['fixture-tool'] for r in self.runs]})

    def test_extra_missing_and_linked_output(self):
        root = self.case.root / 'alpha'
        extra = root / 'unexpected'
        extra.write_bytes(b'ignored?')
        self.check()
        extra.unlink()
        manual = root / 'manual'
        manual.unlink()
        self.check()
        manual.symlink_to(self.case.root / 'bravo' / 'manual')
        self.check()

    def test_both_receipts_omit_same_output(self):
        for row in self.runs:
            (self.case.root / row['worker'] / 'manual').unlink()
            del row['outputs']['manual']
        self.check(repin=True)

    def test_worker_input_evidence(self):
        root = self.case.root / 'bravo-inputs'
        tool = root / prior.examples.sha(b'fixture compiler')
        tool.unlink()
        self.assertIn('bravo-inputs', self.check()['gaps'])
        tool.write_bytes(b'another compiler')
        self.assertIn('bravo-inputs', self.check()['gaps'])
        tool.write_bytes(b'fixture compiler')
        self.check(True)
        (root / 'undeclared').write_bytes(b'extra')
        self.assertIn('bravo-inputs', self.check()['gaps'])

    def test_output_links_and_size(self):
        manual = self.case.root / 'alpha' / 'manual'
        manual.unlink()
        manual.hardlink_to(self.case.root / 'bravo' / 'manual')
        self.check()
        manual.unlink()
        manual.write_bytes(b'x' * 4097)
        self.check()

    def test_both_workers_cannot_change_settings(self):
        for row in self.runs:
            row['observed']['choices']['docs'] = False
        gaps = self.check(repin=True)['gaps']
        self.assertIn('alpha-observed', gaps)
        self.assertIn('bravo-observed', gaps)

    def test_source_drift_after_plan(self):
        (self.case.root / 'objects' / prior.examples.sha(b'fixture compiler')).write_bytes(b'changed')
        self.check()


if __name__ == '__main__':
    unittest.main()
