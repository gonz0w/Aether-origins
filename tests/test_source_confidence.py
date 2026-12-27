# SPDX-License-Identifier: BSD-2-Clause
"""Offline admission review. No real keys, feeds, or source execution."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from source_confidence import assess, GATES


class ConfidenceTests(unittest.TestCase):
    def setUp(self):
        self.subject = ('base/fixture', '1', 'a'*64, 'b'*40)
        self.gates = {name: True for name in GATES}
        self.a = self.witness('alpha', '1', 'creator')
        self.b = self.witness('bravo', '2')
        self.c = self.witness('charlie', '3')

    def witness(self, group, pin, role='distribution'):
        return dict(role=role, controller=group, derivation=group, authority=group,
                    evidence=pin*64, subject=self.subject, status='verified', issued=99, expires=101)

    def check(self, *rows, now=100, creator='verified', reviewed=False):
        result = assess(self.subject, rows, self.gates, now, creator, reviewed)
        self.assertEqual(result['decision'], 'hold')
        self.assertEqual(result['builds'], 'not-assessed')
        return result

    def test_creator_pair_only_recommends(self):
        result = self.check(self.a, self.b)
        self.assertEqual(result['confidence'], 'ready-for-owner-review')
        self.assertEqual(result['route'], 'creator')
        self.assertFalse(result['holds'])

    def test_independent_distribution_route(self):
        for gap in ('unsigned', 'legacy'):
            self.assertIn('creator-gap-review', self.check(self.b, self.c, creator=gap)['holds'])
            result = self.check(self.b, self.c, creator=gap, reviewed=True)
            self.assertEqual(result['route'], 'distributions')
            self.assertEqual(result['confidence'], 'ready-for-owner-review')
            self.assertEqual(result['creator'], gap)

    def test_control_derivation_authority_or_proof_overlap(self):
        for key in ('controller', 'derivation', 'authority', 'evidence'):
            result = self.check(self.a, dict(self.b, **{key: self.a[key]}))
            self.assertIsNone(result['route'])
            self.assertIn('independent-provenance', result['holds'])
        relabeled = dict(self.b, evidence=self.a['evidence'])
        self.assertIn('inconsistent-evidence', self.check(self.a, relabeled, self.c)['holds'])
        self.assertIsNone(self.check(self.a, self.a)['route'])
        bridge = dict(self.c, controller='alpha', authority='bravo', status='copied')
        self.assertIsNone(self.check(self.a, self.b, bridge)['route'])
        self.assertIsNone(self.check(bridge, self.b, self.a)['route'])

    def test_custody_does_not_bind_revision(self):
        copied = dict(self.b, status='copied')
        self.assertEqual(self.check(self.a, copied)['confidence'], 'observed')
        mirror = dict(self.b, controller=self.a['controller'])
        self.assertEqual(self.check(self.a, mirror)['confidence'], 'observed')
        byte_only = dict(self.b, status='bytes', expires=None, authority=None, derivation=None)
        self.assertEqual(self.check(self.a, byte_only)['confidence'], 'corroborated')

    def test_bad_news_overrides_matching_pair(self):
        for status in ('conflict', 'revoked', 'bad-signature', 'withdrawn'):
            result = self.check(self.a, self.b, dict(self.c, status=status))
            self.assertEqual(result['confidence'], 'conflict')
            self.assertIsNone(result['route'])
            self.assertIn(status, result['holds'])
            self.assertEqual(self.check(self.b, self.c, creator=status, reviewed=True)
                             ['confidence'], 'conflict')

    def test_wrong_subject_even_on_unused_record(self):
        for i, value in enumerate(('base/other', '2', 'f'*64, 'd'*40)):
            changed = list(self.subject)
            changed[i] = value
            result = self.check(self.a, self.b, dict(self.c, subject=tuple(changed)))
            self.assertIn('subject-conflict', result['holds'])
            self.assertEqual(result['confidence'], 'conflict')

    def test_time_and_unverified_paths(self):
        for now in (None, 98, 101):
            self.assertIsNone(self.check(self.a, self.b, now=now)['route'])
        for field in ('issued', 'expires', 'authority', 'controller', 'derivation'):
            self.assertIsNone(self.check(self.a, dict(self.b, **{field: None}))['route'])
        self.assertIsNone(self.check(self.a, self.b, self.c, creator='legacy', reviewed=True)['route'])
        self.assertIsNone(self.check(self.b, self.c, creator='unknown', reviewed=True)['route'])

    def test_no_missing_gate_can_be_outvoted(self):
        for key in GATES:
            self.gates[key] = False
            result = self.check(self.a, self.b, self.c)
            self.assertEqual(result['confidence'], 'provenance-supported')
            self.assertEqual(result['holds'], [key])
            self.gates[key] = True

    def test_shape_types_and_bounds(self):
        with self.assertRaises(ValueError):
            self.check()
        for row in (dict(self.b, status='pass'), dict(self.b, expires=True),
                    dict(self.b, evidence=''), dict(self.b, auto=True), dict(self.b, role='mirror')):
            with self.assertRaises(ValueError):
                self.check(self.a, row)
        with self.assertRaises(ValueError):
            self.check(*([self.a]*33))
        with self.assertRaises(ValueError):
            self.check(self.a, self.b, now=True)
        self.gates.pop('advisories')
        with self.assertRaises(ValueError):
            self.check(self.a, self.b)


if __name__ == '__main__':
    unittest.main()
